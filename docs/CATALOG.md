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

Good.Frame runtime catalog revision 2 lists eight games (Pixel, Gulp, Sort, Match, Stack, Merge, Puzzles, Draw). Phillip Fisher explicitly authorized adding Good Draw on December 24, 2026. Its permanent ID `good-draw` is now listed as `planned`; the upstream permanent ID ledger and roster revision were updated and verified on main. Good Family is a non-game admin companion and must not be added to the restrictable game roster.

Good Family can discover the planned Good Draw entry on its next successful daily/manual catalog refresh. The owner also approved updating Good Family's bundled snapshot: it now matches Good.Frame revision 2 at `1a6a0873def78717cfc76f21e3212a231c54664e`, and the sync script and schema checks passed. Good Family and Good.Frame source packages are version 0.1.0-preview.2, with an exact dependency/source pin; packages have not been published and app/device refresh has not been re-tested. The portfolio property `frameCatalog` records the observed status, not application integration or release readiness; refresh with evidence when needed. See [the upstream catalog contract](https://github.com/phillipfisher/Good.Frame/blob/main/docs/CATALOG.md).

## Maintenance

Edit only on owner direction, validate schema/semantic constraints, bump portfolio `revision` for intentional registry changes, update date and evidence. Keep unknown app IDs/links omitted; do not generate guessed values. Use `python3 tools/validate.py --frame-catalog /path/to/Good.Frame/catalog/games.json` for optional offline reconciliation.
