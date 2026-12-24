# Catalog and identity ownership

There are deliberately two distinct documents:

| Location | Purpose | Owner |
|---|---|---|
| [Good.Games portfolio registry](../catalog/games.json) | All portfolio products (including companion), repo links, icon status, development stages, known store metadata | Good.Games |
| [Good.Frame runtime catalog](https://github.com/phillipfisher/Good.Frame/blob/main/catalog/games.json) | Stable restrictable game IDs and released/planned/retired statuses consumed by Good Family | Good.Frame |

Do **not** download this portfolio registry into app runtime, overwrite Good.Frame's schema, edit Good Family's bundled snapshot independently, automatically synchronize one document into the other, or create a new public runtime endpoint. Good.Frame's documented daily/manual fetch and validated offline snapshot/cache remain authoritative. Use versioned/pinned snapshots per the upstream contract.

## Identity

Portfolio IDs are immutable lowercase kebab-case. Names, store titles, assembly names, app IDs, bundle/package IDs and SKUs are separate. Keep `catalog/permanent-ids.txt` as a permanent portfolio ID record, not a replacement for Good.Frame's ID ledger. Retain IDs on retirement; never recycle. Only claim store metadata when verified; a registered record is not a public store link.

## Reconciliation (2026-12-24)

Good.Frame runtime catalog revision 1 lists seven games (Pixel, Gulp, Sort, Match, Stack, Merge, Puzzles). **Good Draw is registered in the portfolio but missing from the runtime roster.** If it is to participate in family restrictions, Phillip must authorize a Good.Frame catalog change adding stable ID `good-draw`, updating the permanent ID ledger, bumping revision and testing Good Family refresh/bundled snapshot as appropriate. Good Family is a non-game admin companion and must not be added to the restrictable game roster.

This handoff does not modify Good.Frame or Good.Family. The portfolio property `frameCatalog` records the observed status; refresh with evidence when needed. See [the upstream catalog contract](https://github.com/phillipfisher/Good.Frame/blob/main/docs/CATALOG.md).

## Maintenance

Edit only on owner direction, validate schema/semantic constraints, bump portfolio `revision` for intentional registry changes, update date and evidence. Keep unknown app IDs/links omitted; do not generate guessed values. Use `python3 tools/validate.py --frame-catalog /path/to/Good.Frame/catalog/games.json` for optional offline reconciliation.
