# Development conventions

- Prefer C#/.NET MAUI and SkiaSharp when appropriate to the game, reflecting the existing Good Pixel technical direction; justify exceptions based on platform and rendering needs.
- Keep each game independently buildable and releasable.
- Good.Games owns portfolio docs, icon canon, and shared design standards. Good.Frame owns code shared between applications. Each game owns its implementation, UI screens, and build/release pipelines.
- Use automated tests and CI and ensure platform-specific behavior is validated on relevant hardware/simulators.
- Changes to shared standards should be versioned and documented; do not automatically overwrite individual apps.
- Don't store secrets, signing materials, certificates, or private family information in this public repository.
