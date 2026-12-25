# Audio, haptics and feedback

Use a consistent restrained feedback language across games: gentle affirmative feedback for success, neutral understandable feedback for invalid action, distinct completion feedback where useful. Gameplay decides which events actually need sound or haptics.

- Sound effects and haptics independently configurable; respect system settings and platform capabilities. Stay usable with both disabled.
- Do not interrupt podcasts, music or other background audio for short effects. Verify mixing/audio-session behavior on real devices where available.
- No audible advertisements, forced music or notifications. Do not invent a universal soundtrack; each game can remain silent. No music is required by this repository.
- Keep effects short, normalized, unobtrusive, and avoid repetitive loud sounds. Never use sound alone to convey required state. Avoid constant vibration; use subtle platform-supported feedback.
- Use original/rights-cleared assets and record provenance/license. Existing game audio can remain in its own repo. Shared sounds may be introduced with owner approval only after review and licensing; no mandatory sound binaries are currently approved here.

Tests: independent toggles, respect mute, repeated inputs, background media, background/resume, no audio from backgrounded game, accessibility without sound or vibration.
