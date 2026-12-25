# Shared UI and UX standards

Familiar navigation, not identical screens. Game-specific gameplay should look and feel appropriate to its genre. Use Good.Frame's shared shell where supported; don't fork profile and policy screens. Follow existing game-specific approved design, and use [brand](BRAND.md) for identity.

## Standard application flow
- Launch to eligible remembered profile or profile picker according to Good Family; no account gate. In standalone state follow actual client contract.
- Main menu: game title/primary play action, continue or choose content when relevant, visible active profile, settings and About. No unsolicited store prompts. Provide a clear path back out of gameplay without losing work.
- Gameplay: prioritize board/canvas, legible controls, coherent undo/reset policy determined by game, pause or safe interruption, predictable touch-up and drag behavior. Keep non-gameplay overlays unobtrusive.
- Completion: show actual outcome/progress and appropriate replay/next/back actions; no forced countdown, ads, or daily pressure.
- Settings: group relevant options (Gameplay, Audio & Haptics, Appearance & Accessibility, Storage/Content, About). Only include supported functionality; show actual values. Good Family manages shared identities/rules; provide an appropriate CTA without making installation mandatory.
- Confirm destructive reset/deletion; identify affected scope and player. Prefer recoverable actions and atomic saves. Never reset or delete another game or player's data as a side effect.

## Visual and interaction design
- Use platform conventions, simple text hierarchy, meaningful labels, ample spacing, touch targets, visible focus and sensible adaptive layout.
- Use the [owner-approved native system typography](BRAND.md#approved-typography) in common navigation, menus, settings, dialogs and controls. Prefer bold headings, semibold section titles/button labels, regular body text and platform text scaling. Gameplay fonts may vary when readable, localizable, licensed and accessible; no shared custom UI font is required.
- Follow the [owner-approved shared UI palette](BRAND.md#approved-shared-ui-palette) for shared navigation, menus and settings; support light/dark modes with contrast-safe variants, and use non-color cues for semantic states. Allow game-specific approved themes and gameplay colors. Shared icons use the canonical Good Pixel background and gradients. Do not impose the dark icon gradient on gameplay surfaces. Follow actual Good.Frame shared-shell contracts rather than forking shared screens.
- Respect light/dark appearance, text scaling, reduced motion, orientation, safe areas, tablet/desktop resizing, keyboard and pointer where practical. Follow [accessibility](ACCESSIBILITY.md).
- Provide feedback without interrupting background media; see [FEEDBACK.md](FEEDBACK.md).
- English initial where applicable; separate localizable strings and use culture-safe formatting. Do not hardcode text in raster UI art.
- Verify actual screenshots in small and large viewport, safe areas, landscape when supported, longest strings and system large text. No clipping or unreachable controls. Use real content and accurate states in marketing.
