# Editorial portfolio registry

Read [catalog ownership](../docs/CATALOG.md). This is **not** the Good.Frame runtime schema. `games.json` lists all portfolio products, including Good Family, and tracks brand/development/confirmed store metadata. `games.schema.json` describes its versioned format; `permanent-ids.txt` records permanent IDs.

Unknown values are omitted (unverified platform status is explicit). Status and evidence are dated. `frameCatalog` reflects the last observed runtime roster, not a policy setting. Registration and TestFlight do not mean public release.

Validate with `python3 tools/validate.py` from root. Optionally provide a checked-out Good.Frame catalog to compare without fetching. Maintain revision and change log when changing records. Never include credentials or user data.
