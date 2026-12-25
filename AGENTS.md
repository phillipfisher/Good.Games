# Good.Games — maintained portfolio reference

Read [CLAUDE.md](CLAUDE.md), [README.md](README.md), and the relevant linked standards. These documents apply across the portfolio, but the owning repository's product requirements and implementation contracts govern its feature details.

- All games are free, without ads, subscriptions, in-app purchases, or predatory monetization; family-friendly, offline-first wherever possible, cross-platform where practical.
- This repository owns portfolio policy, branding, portfolio registry, guidance and shared asset sources. Good.Frame owns executable framework and official runtime game roster; Good.Family owns shared profile, policy, client and store semantics. Individual apps own gameplay, saves and releases.
- **Consumer agents (including Claude Code): treat Good.Games as read-only unless Phillip explicitly assigns maintenance of this repository.** Do not make changes merely to satisfy a game task. Report issues with precise paths and suggestions. Phillip normally uses ChatGPT to maintain it.
- For explicitly authorized maintenance here, commit directly to `main`; no PR unless requested. Other repositories retain their own workflows.
- Never silently change approved icon canon, app identifiers, runtime catalog ownership, privacy or family policies, or the free/ad-free promise. All nine current app icons are owner-approved and may be used in the assigned app without another design approval; see catalog/games.json and docs/BRAND.md. The legacy `assets/icons/candidates/` path is not an approval status. The portfolio wordmark and compact GG mark in `assets/brand/README.md` are also owner-approved for portfolio identity use. The store screenshot layout in `assets/templates/README.md` is owner-approved; individual production captures still require normal release validation. Use the owner-approved shared UI palette in `assets/brand/tokens.json` for common navigation, menus and settings, with accessible light/dark variants and flexible game-specific gameplay colors. Other unapproved asset proposals still require approval before shipping.
- Verify actual source, versions, and release evidence; distinguish proposals, registrations, previews, release status and tests.
- Do not publish/submit apps or packages, change signing, write secrets, or edit other repositories merely because this repo references them. Maintain independent app builds and avoid runtime dependency on Good.Games.
- Run `python3 tools/validate.py` and `python3 -m unittest discover -s tests -v` before changing the reference. Review changed files, update VERSION/CHANGELOG for intentional reference changes, and record observed compatibility gaps.

Start with [CHANGE-MANAGEMENT.md](docs/CHANGE-MANAGEMENT.md) and [CLAUDE.md](CLAUDE.md).
