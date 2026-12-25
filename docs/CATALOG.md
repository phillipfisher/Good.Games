# Catalog and identity ownership

There are deliberately two distinct documents:

| Location | Purpose | Owner |
|---|---|---|
| [Good.Games portfolio registry](../catalog/games.json) | All portfolio products (including companion), repo links, icon status, development stages, known store metadata | Good.Games |
| [Good.Frame runtime catalog](https://github.com/phillipfisher/Good.Frame/blob/main/catalog/games.json) | Stable restrictable game IDs and released/planned/retired statuses consumed by Good Family | Good.Frame |

Do **not** download this portfolio registry into app runtime, overwrite Good.Frame's schema, edit Good Family's bundled snapshot independently, automatically synchronize one document into the other, or create a new public runtime endpoint. Good.Frame's documented daily/manual fetch and validated offline snapshot/cache remain authoritative. Use versioned/pinned snapshots per the upstream contract.

## Identity

Portfolio IDs are immutable lowercase kebab-case. Names, store titles, assembly names, app IDs, bundle/package IDs and SKUs are separate. Keep `catalog/permanent-ids.txt` as a permanent portfolio ID record, not a replacement for Good.Frame's ID ledger. Retain IDs on retirement; never recycle. Only claim store metadata when verified; a registered record is not a public store link.

## Reconciliation (2026-12-25)

Good.Frame runtime catalog revision 3 lists eight games (Pixel, Gulp, Sort, Match, Stack, Merge, Puzzles, Draw). Revision 2 added planned Good Draw on December 24, 2026; revision 3 corrects Good Puzzles to sliding picture/number puzzles and traditional jigsaws at owner direction. IDs and statuses are unchanged, including planned `good-puzzles`. Good Family remains a non-game companion.

Good Family's bundled snapshot matches Good.Frame revision 3 at `26d85e4a6d8268f494adee5cffb8c75a09cb9afc`; the sync script, schema and exact snapshot checks passed. Good Family and Good.Frame source packages are now 0.1.0-preview.4, with an exact dependency/source pin; the preview.3 delete protection implementation is retained. New package builds and app/device refresh are unverified. Existing installed apps can receive the corrected catalog on successful daily/manual refresh. The portfolio property `frameCatalog` records the observed status, not implementation or release readiness. See [the upstream catalog contract](https://github.com/phillipfisher/Good.Frame/blob/main/docs/CATALOG.md).

## Maintenance

Edit only on owner direction, validate schema/semantic constraints, bump portfolio `revision` for intentional registry changes, update date and evidence. Keep unknown app IDs/links omitted; do not generate guessed values. Use `python3 tools/validate.py --frame-catalog /path/to/Good.Frame/catalog/games.json` for optional offline reconciliation.
