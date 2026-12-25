# Good Games

**Good games. No ads. No strings attached.**

A portfolio of completely free, ad-free, family-friendly casual games, built for enjoyment rather than monetization. Offline gameplay wherever possible. Cross-platform support wherever practical.

## For Claude Code and other coding agents

Read [CLAUDE.md](CLAUDE.md) first. Use [START-CLAUDE.md](START-CLAUDE.md) to begin work in an individual game repository. **Good.Games is a maintained reference dependency, not an application to build or an instruction to rewrite every game.** Phillip typically asks ChatGPT to maintain this repository; Claude consumes a pinned revision and reports gaps to the owner.

## Portfolio

| Product | Role | Repository |
|---|---|---|
| Good Pixel | Color by number | [GoodPixel](https://github.com/phillipfisher/GoodPixel) |
| Good Gulp | Hole and object collection | [Good.Gulp](https://github.com/phillipfisher/Good.Gulp) |
| Good Sort | Sorting puzzles | [Good.Sort](https://github.com/phillipfisher/Good.Sort) |
| Good Match | Matching puzzles | [Good.Match](https://github.com/phillipfisher/Good.Match) |
| Good Stack | Stacking puzzles | [Good.Stack](https://github.com/phillipfisher/Good.Stack) |
| Good Merge | Merging puzzles | [Good.Merge](https://github.com/phillipfisher/Good.Merge) |
| Good Puzzles | Sliding picture and numbered puzzles, and traditional jigsaws | [Good.Puzzles](https://github.com/phillipfisher/Good.Puzzles) |
| Good Draw | Drawing and creative activities | [Good.Draw](https://github.com/phillipfisher/Good.Draw) |
| Good Family | Family management companion | [Good.Family](https://github.com/phillipfisher/Good.Family) |

See [roadmap and evidence](docs/ROADMAP.md) and the [portfolio registry](catalog/games.json). Registration does not mean release.

## Reference library

- [Product charter](docs/PRODUCT-CHARTER.md) — non-negotiable rules and design philosophy.
- [Brand standards](docs/BRAND.md) · [icon family](assets/icons/candidates/README.md) · [brand tokens](assets/brand/tokens.json) — all nine app icons are owner-approved; Good Pixel is the icon canon. The [portfolio wordmark and compact GG mark](assets/brand/README.md) are also owner-approved; the [store screenshot layout](assets/templates/README.md) is owner-approved for use; the shared UI palette is owner-approved for common navigation, settings and menus, with flexible gameplay colors. Native system typography is owner-approved for common interfaces, with flexible gameplay lettering. Shared component styling is owner-approved for common interfaces, with flexible gameplay design.
- [UI standards](docs/UI-STANDARDS.md) · [accessibility](docs/ACCESSIBILITY.md) · [audio and haptics](docs/FEEDBACK.md).
- [Development](docs/DEVELOPMENT.md) · [family integration](docs/FAMILY-INTEGRATION.md) · [catalog ownership](docs/CATALOG.md).
- [Game briefs](docs/GAME-BRIEFS.md) — links to actual game specs and clearly provisional starting points for undefined games.
- [Content and asset standards](docs/CONTENT-STANDARDS.md) · [privacy and offline behavior](docs/PRIVACY.md).
- [Publishing](docs/PUBLISHING.md) · [standard Apple workflows](docs/APPLE-WORKFLOWS.md) · [release checklist](docs/RELEASE-CHECKLIST.md).
- [Change management](docs/CHANGE-MANAGEMENT.md) · [changelog](CHANGELOG.md) · [templates](templates/README.md).

## Validate

```sh
python3 tools/validate.py
python3 -m unittest discover -s tests -v
```

The validator checks registry consistency, local assets and source integrity with no network dependency. Good.Frame remains authoritative for the runtime game catalog; Good.Family remains authoritative for family behavior. No app code or personal information belongs here.

Reference version: see [VERSION](VERSION). License: see [LICENSE](LICENSE).
