import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate import validate_registry, validate_assets, compare_frame, safe_path

class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "catalog/games.json").read_text())
        self.ids = (ROOT / "catalog/permanent-ids.txt").read_text().splitlines()

    def test_current_registry(self):
        self.assertEqual(validate_registry(self.data, self.ids), [])

    def test_duplicate(self):
        self.data["products"].append(copy.deepcopy(self.data["products"][0]))
        self.assertTrue(any("duplicate product ID" in e for e in validate_registry(self.data, self.ids)))

    def test_released_link_required(self):
        del self.data["products"][0]["ios"]["storeUrl"]
        self.assertTrue(any("missing store URL" in e for e in validate_registry(self.data, self.ids)))

    def test_id_ledger_protects_removal(self):
        self.data["products"].pop()
        self.assertTrue(any("ledger" in e for e in validate_registry(self.data, self.ids)))

    def test_path_escape(self):
        with self.assertRaises(ValueError):
            safe_path(ROOT, "assets/icons/../../docs")

    def test_all_current_icons_are_owner_approved(self):
        approved_ids = {"good-gulp", "good-sort", "good-match", "good-stack", "good-merge", "good-puzzles", "good-draw", "good-family"}
        statuses = {p["id"]: p["icon"]["status"] for p in self.data["products"]}
        self.assertEqual(statuses["good-pixel"], "canonical")
        self.assertTrue(all(statuses[pid] == "approved" for pid in approved_ids))

    def test_approved_portfolio_identity(self):
        from xml.etree import ElementTree as ET
        ns = '{http://www.w3.org/2000/svg}'
        folder = ROOT / 'assets/brand'
        tokens = json.loads((folder / 'tokens.json').read_text())
        self.assertEqual(tokens['portfolioLogo']['status'], 'approved')
        for filename in ('wordmark.svg', 'wordmark-dark.svg', 'wordmark-short.svg', 'wordmark-short-dark.svg', 'gg-mark.svg'):
            art = ET.parse(folder / filename).getroot()
            self.assertEqual(art.tag, ns + 'svg')
            self.assertFalse(list(art.iter(ns + 'text')), filename)
            self.assertTrue(list(art.iter(ns + 'path')), filename)
            self.assertTrue(list(ET.parse(folder / 'source' / filename).getroot().iter(ns + 'text')), filename)

    def test_approved_store_screenshot_layout(self):
        from xml.etree import ElementTree as ET
        tokens = json.loads((ROOT / 'assets/brand/tokens.json').read_text())
        screenshot = tokens['storeScreenshot']
        self.assertEqual(screenshot['status'], 'approved')
        root = ET.parse(ROOT / screenshot['template']).getroot()
        self.assertEqual(root.tag, '{http://www.w3.org/2000/svg}svg')
        self.assertIn('INSERT REAL APP CAPTURE', ''.join(root.itertext()))
        self.assertIn('Good games. No ads. No strings attached.', ''.join(root.itertext()))

    def test_approved_shared_ui_palette(self):
        tokens = json.loads((ROOT / 'assets/brand/tokens.json').read_text())
        ui = tokens['sharedUI']
        self.assertEqual(ui['status'], 'approved')
        self.assertEqual(ui['baseColors'], {'primaryNavy': '#101344', 'purpleAccent': '#9565F5', 'lightSurface': '#F6F7FB', 'success': '#32CE87', 'caution': '#FFAE35', 'error': '#FF5778'})
        self.assertTrue(ui['lightAndDarkModes'])

    def test_approved_shared_typography(self):
        tokens = json.loads((ROOT / 'assets/brand/tokens.json').read_text())
        typography = tokens['sharedTypography']
        self.assertEqual(typography['status'], 'approved')
        self.assertEqual(typography['family'], 'native platform/system sans-serif')
        self.assertEqual(typography['weights'], {'heading': 'bold', 'sectionTitle': 'semibold', 'body': 'regular', 'buttonLabel': 'semibold'})
        self.assertTrue(typography['respectSystemTextScaling'])

    def test_approved_shared_component_style(self):
        tokens = json.loads((ROOT / 'assets/brand/tokens.json').read_text())
        components = tokens['sharedComponents']
        self.assertEqual(components['status'], 'approved')
        self.assertEqual(components['style']['buttonsAndCards'], 'softly rounded')
        self.assertFalse(components['customComponentLibraryRequired'])
        self.assertIn('flexible gameplay interfaces', components['scope'])

    def test_canonical_and_approved_assets(self):
        self.assertEqual(validate_assets(ROOT, self.data), [])

    def test_good_draw_is_listed_in_observed_runtime_catalog(self):
        draw = next(p for p in self.data['products'] if p['id'] == 'good-draw')
        self.assertEqual(draw['frameCatalog'], 'listed')
        self.assertGreaterEqual(self.data['runtimeCatalog']['observedRevision'], 2)

    def test_good_puzzles_initial_modes(self):
        puzzles = next(p for p in self.data["products"] if p["id"] == "good-puzzles")
        self.assertIn("Sliding picture and numbered puzzles", puzzles["description"])
        self.assertIn("jigsaw", puzzles["description"])
        self.assertEqual(puzzles["frameCatalog"], "listed")
        self.assertGreaterEqual(self.data["runtimeCatalog"]["observedRevision"], 3)

    def test_runtime_catalog_not_companion(self):
        frame = {"schemaVersion": 1, "revision": self.data["runtimeCatalog"]["observedRevision"], "games": [{"id": p["id"]} for p in self.data["products"] if p["frameCatalog"] == "listed"]}
        self.assertEqual(compare_frame(self.data, frame), [])
        frame["games"].append({"id": "good-family"})
        self.assertTrue(compare_frame(self.data, frame))

    def test_runtime_catalog_revision(self):
        frame = {"schemaVersion": 1, "revision": 999, "games": [{"id": p["id"]} for p in self.data["products"] if p["frameCatalog"] == "listed"]}
        self.assertTrue(any("revision" in e for e in compare_frame(self.data, frame)))

if __name__ == "__main__":
    unittest.main()
