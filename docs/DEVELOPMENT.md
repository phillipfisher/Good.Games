# Development standards

## Ownership

| Repository | Authority |
|---|---|
| Good.Games | Portfolio policy, brand, reference assets, editorial registry and agent guidance (no app runtime) |
| [Good.Frame](https://github.com/phillipfisher/Good.Frame) | Shared MAUI shell, controls, reusable profile/session integration, official runtime catalog |
| [Good.Family](https://github.com/phillipfisher/Good.Family) | Optional admin app; owns Good.Family.Client/Core/Storage, shared family DB and policy behavior |
| Individual game repo | Gameplay, input, rendering, content, progress, save formats, game-specific theme/frames/settings and releases |
| GoodPixel.Content / Good.Merge.Content | Their respective content delivery and authoring; follow engine/catalog contracts |

Good.Profiles was superseded by Good Family; do not create a parallel profile service. No circular dependencies. Good.Games must not introduce a mandatory runtime fetch or an app-code package. Consumer agents read this repo at a pinned commit.

## Implementation baseline

Prefer C# with .NET MAUI for app UI and SkiaSharp for high-performance 2D where useful. Align compatible SDK, MAUI workload and packages with the actual Good.Frame/Good.Family projects; respect each repo's `global.json`, package props and CI. Good Gulp is an existing Godot .NET 3D PoC; do not port it just to conform. Choose justified platform-specific implementations when necessary. Document exceptions and test actual targets.

Separate deterministic rules, rendering, storage, platform services and UI. Keep gameplay logic independently testable, avoid premature abstraction, store progress locally and atomically. Use stable IDs and versioned data formats; preserve existing saves through upgrades and interrupted writes. Keep content data separate from player progress. Do not introduce a backend just to avoid client work.

## Work sequence

1. Read approved product brief, target code, reference SHA/version, relevant platform contracts.
2. Define scope, acceptance criteria and unresolved decisions. Use minimal reversible defaults when safe.
3. Implement playable vertical slices with tests; finish requested scope without treating every phase as a PoC.
4. Verify actual gameplay, interruption/relaunch, navigation, accessibility, screen sizes and performance. Record evidence per platform, not speculative claims.
5. Run repository tests and builds, review changes, update documentation with limitations and migration implications.
6. Package release only on explicit request. Credentials/signing and store changes belong in authorized infrastructure.

## Tests and quality

Test rule edge cases, seeded reproducibility where useful, invalid/corrupt input, no duplicate rewards, save/load migrations, profile switching, blocked/exhausted sessions, orientation/resize, gesture conflicts and touch-up behavior, memory/performance under realistic boards/assets. Validate offline and after network failure. Test UI on target small phone/tablet and landscape when supported; automated mocks alone do not establish device behavior. Never log PINs, photos, profile identifiers or secrets.

Keep app repos independently buildable; pin package dependencies and avoid referencing another repo's local paths in distributable packages. Use CI appropriate to each project, separate listing-only changes from build/release triggers where feasible. Do not add credentials or signed artifacts to this public repo.

For iOS applications adopt the [three standard Apple release actions](APPLE-WORKFLOWS.md), keeping callers in app repositories and reusable orchestration pinned to Good.Games. Each app owns build/signing, screen navigation, data fixtures and listing metadata; workflow reuse does not change the app's engine or create a runtime dependency.
