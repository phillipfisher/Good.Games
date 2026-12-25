#!/usr/bin/env python3
"""Offline Good.Games editorial registry and asset checks (standard library only)."""
import argparse
import datetime
import hashlib
import json
import re
import struct
import sys
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
VERSION = re.compile(r"^\d+\.\d+\.\d+$")
CANON = {
    "appicon.svg": "a0df676f15f6e31912f865646ae30dd2d4411cbb",
    "appiconfg.svg": "3be1f8b72db6dd6c66b2c4dd9a3cf73586d0f2b5",
}
STAGES = {"concept", "scaffold", "design", "proof-of-concept", "implementation", "preview", "released", "retired"}
STORE = {"unverified", "registered", "testing", "submitted", "released", "retired"}
SVG = "{http://www.w3.org/2000/svg}svg"

def git_blob_hash(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def safe_path(root, value):
    if not isinstance(value, str) or not value.startswith("assets/icons/"):
        raise ValueError("icon directory must be an assets/icons/ path")
    p = (root / value).resolve()
    if not p.is_relative_to((root / "assets/icons").resolve()):
        raise ValueError("icon directory escapes assets/icons")
    return p

def png_info(path):
    with path.open("rb") as f:
        header = f.read(33)
    if len(header) != 33 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError("invalid PNG header")
    width, height, depth, color_type = struct.unpack(">IIBB", header[16:26])
    return width, height, depth, color_type

def validate_registry(data, permanent_ids):
    issues = []
    if data.get("schemaVersion") != 1: issues.append("unsupported schemaVersion")
    if type(data.get("revision")) is not int or data.get("revision", 0) < 1: issues.append("bad revision")
    if data.get("brand") != "Good Games" or data.get("slogan") != "Good games. No ads. No strings attached.": issues.append("brand/slogan changed")
    try: datetime.date.fromisoformat(data["updated"])
    except (KeyError, ValueError, TypeError): issues.append("invalid updated date")
    runtime = data.get("runtimeCatalog", {})
    if runtime.get("repository") != "https://github.com/phillipfisher/Good.Frame" or runtime.get("path") != "catalog/games.json" or runtime.get("ownership") != "Good.Frame": issues.append("runtime catalog authority changed")
    if type(runtime.get("observedRevision")) is not int or runtime.get("observedRevision", 0) < 1: issues.append("invalid observed runtime revision")
    products = data.get("products")
    if not isinstance(products, list) or not products: return issues + ["empty or invalid products"]
    ids = []
    repos, bundle_ids, app_ids = set(), set(), set()
    for p in products:
        if not isinstance(p, dict):
            issues.append("product is not an object")
            continue
        pid = p.get("id", "")
        if not isinstance(pid, str) or not ID.fullmatch(pid): issues.append(f"invalid ID: {pid}")
        else: ids.append(pid)
        for key in ("name", "description"):
            if not isinstance(p.get(key), str) or not p[key].strip(): issues.append(f"{pid}: missing {key}")
        repo = p.get("repository", "")
        if not isinstance(repo, str) or not re.fullmatch(r"https://github\.com/phillipfisher/[A-Za-z0-9._-]+", repo): issues.append(f"{pid}: invalid repository")
        elif repo in repos: issues.append(f"{pid}: duplicate repository")
        else: repos.add(repo)
        if p.get("kind") not in {"game", "creative", "companion"}: issues.append(f"{pid}: invalid kind")
        if p.get("developmentStage") not in STAGES: issues.append(f"{pid}: invalid stage")
        frame = p.get("frameCatalog")
        if frame not in {"listed", "pending", "not-applicable"}: issues.append(f"{pid}: invalid frameCatalog")
        if (p.get("kind") == "companion") != (frame == "not-applicable"): issues.append(f"{pid}: incorrect companion catalog classification")
        icon = p.get("icon", {})
        if icon.get("status") not in {"canonical", "candidate", "approved", "pending"}: issues.append(f"{pid}: invalid icon status")
        if (pid == "good-pixel") != (icon.get("status") == "canonical"): issues.append(f"{pid}: current icon canon mismatch")
        for platform in ("ios", "android", "windows"):
            info = p.get(platform)
            if info is None and platform == "windows": continue
            if not isinstance(info, dict) or info.get("status") not in STORE:
                issues.append(f"{pid}: invalid {platform} status")
                continue
            state = info["status"]
            if state not in {"unverified", "retired"} and not info.get("evidence"): issues.append(f"{pid}: {platform} status needs evidence")
            if platform == "ios" and info.get("storeTitle") and len(info["storeTitle"]) > 30: issues.append(f"{pid}: iOS title exceeds current reference length")
            if state == "released" and not info.get("storeUrl"): issues.append(f"{pid}: released {platform} missing store URL")
            if info.get("storeUrl"):
                url = urlparse(info["storeUrl"])
                if state != "released" or url.scheme != "https" or (platform == "ios" and url.netloc != "apps.apple.com") or (platform == "android" and url.netloc != "play.google.com"): issues.append(f"{pid}: invalid/unverified {platform} store link")
            if platform == "ios" and info.get("bundleId"):
                b = info["bundleId"]
                if b in bundle_ids: issues.append(f"{pid}: duplicate bundle ID")
                bundle_ids.add(b)
            if platform == "ios" and info.get("appId"):
                aid = info["appId"]
                if aid in app_ids or not isinstance(aid, str) or not aid.isdigit(): issues.append(f"{pid}: duplicate/invalid app ID")
                app_ids.add(aid)
    if len(ids) != len(set(ids)): issues.append("duplicate product ID")
    if len(permanent_ids) != len(set(permanent_ids)) or set(ids) != set(permanent_ids): issues.append("permanent ID ledger differs from portfolio")
    return issues

def compare_frame(data, frame):
    errors = []
    if frame.get("schemaVersion") != 1 or not isinstance(frame.get("games"), list): return ["invalid Good.Frame catalog shape"]
    if frame.get("revision") != data["runtimeCatalog"]["observedRevision"]: errors.append("observed runtime revision differs; reconcile with upstream")
    ids = [g.get("id") for g in frame["games"]]
    if len(ids) != len(set(ids)): errors.append("duplicate Good.Frame IDs")
    expected = {p["id"] for p in data["products"] if p["frameCatalog"] == "listed"}
    if set(ids) != expected: errors.append(f"runtime roster mismatch: unexpected={sorted(set(ids)-expected)}, missing={sorted(expected-set(ids))}")
    return errors

def validate_assets(root, data):
    errors = []
    canon = root / "assets/icons/good-pixel"
    for name, expected in CANON.items():
        try:
            if git_blob_hash(canon / name) != expected: errors.append(f"Good Pixel canonical blob changed: {name}")
        except OSError as exc: errors.append(str(exc))
    for p in data["products"]:
        try:
            icon = p["icon"]
            folder = safe_path(root, icon["directory"])
            if icon["status"] == "pending": continue
            expected = canon if p["id"] == "good-pixel" else root / "assets/icons/candidates" / p["id"]
            if icon["status"] in {"canonical", "candidate", "approved"} and folder != expected.resolve(): errors.append(f"{p['id']}: unexpected icon source path")
            for name in ("appicon.svg", "appiconfg.svg"):
                if ElementTree.parse(folder / name).getroot().tag != SVG: errors.append(f"{p['id']}: not an SVG: {name}")
            if git_blob_hash(folder / "appicon.svg") != CANON["appicon.svg"]: errors.append(f"{p['id']}: not using canonical background")
            if p["id"] != "good-pixel":
                if ElementTree.parse(folder / "appicon-composite.svg").getroot().tag != SVG: errors.append(f"{p['id']}: invalid composite")
                if png_info(folder / "appicon-1024.png") != (1024, 1024, 8, 2): errors.append(f"{p['id']}: export must be opaque RGB8 1024 square")
        except (OSError, ValueError, KeyError, ElementTree.ParseError) as exc: errors.append(f"{p.get('id')}: {exc}")
    for name in ("family-preview.png", "small-preview.png"):
        try: png_info(root / "assets/icons/candidates" / name)
        except (OSError, ValueError) as exc: errors.append(str(exc))
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frame-catalog", type=Path, help="Optional local authoritative Good.Frame catalog for comparison")
    args = parser.parse_args()
    try:
        data = json.loads((ROOT / "catalog/games.json").read_text(encoding="utf-8"))
        permanent = (ROOT / "catalog/permanent-ids.txt").read_text().splitlines()
        errors = validate_registry(data, permanent)
        if not errors: errors += validate_assets(ROOT, data)
        if args.frame_catalog and not errors: errors += compare_frame(data, json.loads(args.frame_catalog.read_text(encoding="utf-8")))
        version = (ROOT / "VERSION").read_text().strip()
        if not VERSION.fullmatch(version): errors.append("invalid VERSION")
        if f"## {version} " not in (ROOT / "CHANGELOG.md").read_text(): errors.append("VERSION missing changelog entry")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc: errors = [str(exc)]
    if errors:
        for e in errors: print("ERROR:", e, file=sys.stderr)
        return 1
    pending = [p["name"] for p in data["products"] if p["frameCatalog"] == "pending"]
    print(f"PASS: Good.Games {version}; {len(data['products'])} products, registry and icon assets valid.")
    if pending: print("Known pending Good.Frame roster additions:", ", ".join(pending))
    if args.frame_catalog: print("PASS: local Good.Frame catalog matches observed roster.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
