# Copy-paste handoff prompt for Claude Code

Use this when opening a **specific** Good Games project in Claude Code; replace the bracketed task. This is not a command to implement all games at once.

> You are working on [TARGET GAME / REPOSITORY]. My task for you is: [TASK].
>
> Use https://github.com/phillipfisher/Good.Games as the authoritative maintained portfolio reference. At the start, identify the exact current main commit and VERSION, record both, and read CLAUDE.md, AGENTS.md, README.md and every linked standard relevant to the assignment. Read this game's own existing specifications and implementation before editing. Good.Games is maintained separately; treat it as read-only and report any changes you need me to make. Do not modify unrelated repositories.
>
> Keep the game completely free, ad-free, without in-app purchases or predatory monetization, family-friendly, and offline-first whenever practical. Use C#/.NET MAUI and SkiaSharp where appropriate; preserve an established engine where justified. Use actual Good.Frame and Good.Family contracts, not guessed APIs. Do not bypass family restrictions or change player data improperly. All nine app icons in Good.Games are approved; use the assigned app's recorded icon sources without asking again, even when the source directory is named candidates. The portfolio wordmark and compact GG mark are approved for portfolio identity, not as game app icons. The shared store screenshot layout is approved; use real gameplay captures and validate platform exports. The shared UI palette is approved for common navigation, menus and settings, with flexible gameplay styling and accessible light/dark variants. Native system typography is approved for common interfaces, with flexibility for gameplay lettering. The shared component style is approved for common interfaces: rounded controls, generous touch targets, familiar native controls, minimal decoration and Good.Frame where supported; gameplay layouts remain flexible. Other proposed artwork is not approved.
>
> When assigned iOS release setup, adopt the standard three on-demand actions documented in docs/APPLE-WORKFLOWS.md and templates/workflows: iOS TestFlight, Screenshot Maker (iPhone and 13-inch iPad), and Apple App Store Connect Metadata Upload. Use a pinned reusable workflow revision, verified app-specific adapters and actual captures, never submit for review or release automatically; use the Good.Games.Website links.
>
> Make reasonable reversible implementation choices, document assumptions, and ask me only about material unresolved product decisions or external blockers. Implement the assigned scope, test it, show evidence, and report any limitations honestly. Do not publish, submit, change signing, or open unrelated PRs. Follow the target repository's workflow.
>
> In your final handoff list the Good.Games commit/version used, files changed, tests/builds and actual results, remaining blockers, and any requested changes to the reference. Avoid claiming release readiness on untested platforms.

See [templates/CLAUDE.md](templates/CLAUDE.md) for a durable reference block to include in app repos.
