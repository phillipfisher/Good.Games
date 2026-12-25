# Claude Code — Good Games reference instructions

This repository is a **stable portfolio reference**, maintained at Phillip Fisher's direction (normally through ChatGPT). You are usually consuming it while implementing a separate application, not maintaining it.

## On every Good Games assignment

1. Identify the actual target repository and its local `AGENTS.md` / `CLAUDE.md`. Read them and their linked specs. Do not edit or scaffold unrelated games.
2. Resolve Good.Games from https://github.com/phillipfisher/Good.Games. Inspect current `main` at task start, record the exact commit SHA and [VERSION](VERSION), then use that immutable revision for this task. For offline work use a previously pinned copy; report its age. Do not silently change references in mid-task.
3. Read [PRODUCT-CHARTER.md](docs/PRODUCT-CHARTER.md), [DEVELOPMENT.md](docs/DEVELOPMENT.md), [UI-STANDARDS.md](docs/UI-STANDARDS.md), [BRAND.md](docs/BRAND.md), [PRIVACY.md](docs/PRIVACY.md) and the relevant game brief. Check [ROADMAP.md](docs/ROADMAP.md) and [catalog/games.json](catalog/games.json) for identity/status.
4. For participating games, read the **current** actual Good.Frame and Good.Family contracts referenced in [FAMILY-INTEGRATION.md](docs/FAMILY-INTEGRATION.md); verify APIs and package versions against implementation. Respect [CATALOG.md](docs/CATALOG.md).
5. For new apps prefer C#/.NET MAUI with SkiaSharp as appropriate; Good Gulp already uses Godot .NET. Never rewrite a working engine just for uniformity.
6. For iOS release setup, adopt the [three standard on-demand Apple workflows](docs/APPLE-WORKFLOWS.md) using the [caller templates](templates/workflows/README.md) and app-owned adapters. Generate real iPhone and 13-inch iPad screenshots, keep metadata independent of binary uploads, and leave final App Review submission/release to Phillip. Do not remove existing actions until replacements are validated.
7. Produce a practical implementation plan, tests and working changes only in the assigned app. Respect existing progress/save compatibility. Do not make release operations, signing changes, package publication, or app registration without approval. Follow that repo's workflow.
8. Before reporting done, run relevant automated tests, validate actual layouts and platform builds where available, and report exact gaps. Use [RELEASE-CHECKLIST.md](docs/RELEASE-CHECKLIST.md) for any release-ready claim.

## Authority and change requests

- Owner's current explicit instructions govern; Good.Games owns portfolio invariants, Good.Frame owns the framework/runtime roster, Good.Family owns profile/time/access mechanics, each game owns its detailed game design.
- All nine current app icons are explicitly owner-approved; use the registry's designated icon sources without requesting repeat icon approval. The legacy `assets/icons/candidates/` directory is retained for path compatibility. The portfolio wordmark and compact GG mark are owner-approved for portfolio identity; use their recorded assets in assets/brand/README.md. The shared store screenshot layout in assets/templates/README.md is owner-approved; use real game captures and verify exports. The shared UI palette is owner-approved for common menus, settings and navigation; follow assets/brand/tokens.json and docs/UI-STANDARDS.md, allowing flexible gameplay colors and accessible light/dark variants. The shared typography standard is owner-approved: native system fonts for common interfaces; readable, licensed game-specific fonts where appropriate. The shared component aesthetic is owner-approved: softly rounded controls/cards, generous touch targets, familiar native controls and minimal decoration; use Good.Frame's actual shared interfaces where supported and preserve flexible gameplay layouts. Do not infer approval of other proposed designs or suggested briefs. Ask before shipping other unapproved art or making an irreversible product decision. Use reasonable reversible defaults and document them.
- If standards conflict or information is absent, cite the exact document and the proposed resolution in your report to Phillip. Do not edit Good.Games, Good.Frame, or Good.Family without explicit assignment. Don't invent an API, a bundle ID, signing secret or store URL.
- If explicitly assigned Good.Games maintenance, follow [AGENTS.md](AGENTS.md): direct commits to main; no PRs by default.

## Handy entry points

[START-CLAUDE.md](START-CLAUDE.md) · [game briefs](docs/GAME-BRIEFS.md) · [approved app icons](assets/icons/candidates/README.md) · [templates](templates/README.md) · [change management](docs/CHANGE-MANAGEMENT.md).
