# Good Games — shared agent instructions

This repository is the portfolio-wide **source of truth** for brand, product principles, and cross-app conventions. For game-specific implementation follow that game's repository instructions. For reusable framework behavior use Good.Frame rather than copying implementations across apps.

## Rules
1. All games are free, ad-free, and without in-app purchases or predatory monetization.
2. Keep experiences family-friendly, with offline gameplay wherever practical.
3. Prefer cross-platform solutions where practical; no blanket requirement that every platform ship simultaneously.
4. Follow [docs/BRAND.md](docs/BRAND.md). The currently shipped Good Pixel app icon (exact source assets in `assets/icons/good-pixel/`) is the canonical reference for new portfolio icons. Do not replace or reinterpret these files without explicit approval.
5. New apps should be recognizable as Good Games siblings but individually distinct at small icon sizes. Do not paste the Good Pixel foreground artwork into other apps.
6. Commit changes directly to `main` in Good.Games. Do not create pull requests unless the owner explicitly requests one. Provide previews and rationale for proposed brand changes and obtain explicit approval before changing the canon. This workflow does not override the separate repository-specific workflows of other Good Games projects.
7. Keep this repository's standards and registry separate from app implementation and Good.Frame reusable code.
8. Document verified facts distinctly from plans. Do not claim App Store or Google Play availability without verification.

## Where information lives
- `README.md`: mission and portfolio overview.
- `docs/BRAND.md`: approved icon design and usage rules.
- `docs/UI-STANDARDS.md`: shared product interface principles.
- `docs/DEVELOPMENT.md`: technical and repository boundaries.
- `docs/PUBLISHING.md`: app listing and marketing conventions.
- `docs/ROADMAP.md`: planned apps and status.
- `catalog/games.json`: structured registry (unknown fields are intentionally omitted).

Individual game repositories should link to these documents in their own `AGENTS.md` and Copilot instructions. Their local instructions govern game-specific code, but may not weaken the Good Games product principles.
