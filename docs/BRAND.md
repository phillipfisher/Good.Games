# Good Games brand standards

**Slogan:** Good games. No ads. No strings attached.

## Canonical app icon — Good Pixel

The currently shipped Good Pixel icon is the **canonical starting point** for the family icon system, as approved on December 24, 2026. Preserve its actual original artwork; don't replace it with a generated approximation.

The production MAUI source is split into two SVG layers copied byte-for-byte from [GoodPixel](https://github.com/phillipfisher/GoodPixel/tree/main/src/GoodPixel.App/Resources/AppIcon):

- [`assets/icons/good-pixel/appicon.svg`](../assets/icons/good-pixel/appicon.svg): 1024×1024 navy-blue radial background with lower-right purple glow and upper-left blue glow.
- [`assets/icons/good-pixel/appiconfg.svg`](../assets/icons/good-pixel/appiconfg.svg): 885×885 multicolored, gradient-filled rounded pixel blocks on transparent background.

**Important:** These are the two original source layers, not a combined flattened PNG. The app's MAUI build composites them. Preserve the original viewboxes and layouts; verify a compiled output before asserting pixel-perfect identity to a store icon.

### Cross-app visual principles

1. **Family resemblance:** Maintain the dark navy-to-purple background treatment, bright playful multi-color focal artwork, clean geometric styling, and generous breathing room.
2. **Distinct silhouettes:** Each game must have a clear theme-specific foreground recognizable at small sizes; Good Pixel keeps its pixel mosaic, Good Gulp gets a hole/objects motif, Good Sort sorting items, Good Match paired items, Good Stack stacked objects, Good Merge merging forms, Good Puzzles interlocking pieces, Good Draw art/drawing imagery, and Good Family a family/profile motif.
3. **Don't over-standardize:** Individual apps may vary in arrangement and accent hues. Do not reuse the same foreground symbol across titles.
4. **Avoid clutter:** No words, badges, slogans, borders, tiny details, or advertising claims inside the actual app icon.
5. **Deliverables:** Each proposed icon must include editable source artwork and generated platform-ready assets. Include 1024×1024 previews, small-size previews, and a side-by-side family comparison for review.
6. **Approval:** The current Good Pixel icon remains canonical until an explicitly approved change updates this document and the canonical assets together.

### Current approved and proposed boundaries

Approved: exact Good Pixel production artwork as baseline; all eight coordinated app icons; the free/ad-free family brand; shared visual language described above. Phillip Fisher explicitly approved the entire nine-app icon set on December 24, 2026.

Also approved on December 24, 2026: the typography-first portfolio wordmark (option D) with six rainbow accents and the compact uppercase GG companion mark (option 2). Use the canonical files below rather than recreating the artwork.

Also approved on December 24, 2026: the shared store screenshot style with a signature navy-to-purple background, short truthful game-specific headline, prominent genuine game capture and portfolio slogan at the bottom. See the approved [editable marketing layout](../assets/templates/README.md).

Also approved on December 24, 2026: the shared application palette for common menus, navigation and settings, with flexible game-specific gameplay colors. See [the approved UI palette](#approved-shared-ui-palette).

Also approved on December 24, 2026: native system typography for shared application interfaces, with flexible game-specific lettering. See [approved typography](#approved-typography).

Also approved on December 24, 2026: the [shared component style](UI-STANDARDS.md#approved-shared-component-style) for common interfaces, with softly rounded controls/cards, generous touch targets, familiar native controls, minimal decoration and actual Good.Frame interfaces where supported. Gameplay interfaces remain flexible.

All portfolio identity and shared interface design decisions above are owner-approved. Concept illustrations in conversation are references only, not production assets; other product-specific designs and assets still require their applicable approval.

## Source provenance

Canonical originals from `phillipfisher/GoodPixel` at `main`, files:

- `src/GoodPixel.App/Resources/AppIcon/appicon.svg`
- `src/GoodPixel.App/Resources/AppIcon/appiconfg.svg`

The game repository remains the working source for Good Pixel. This repo contains a **versioned brand reference copy**, not a replacement for that app's icon pipeline.

## Approved family icon set

All eight coordinated icons for Good Gulp, Good Sort, Good Match, Good Stack, Good Merge, Good Puzzles, Good Draw and Good Family are **owner-approved** and ready for adoption in their assigned app repositories. Use the [approved family icon preview and source directories](../assets/icons/candidates/README.md) and [portfolio registry](../catalog/games.json). The `candidates` directory name is a legacy path retained for compatibility, not an indication of approval status. Good Pixel remains the original canon. No additional icon-design approval is needed; verify platform exports and obtain separate release authorization as normal.

## Approved shared UI palette

Phillip Fisher approved these six base colors for shared menus, settings and navigation, with flexible game-specific gameplay styling.

| Role | Color |
|---|---|
| Primary navy | `#101344` |
| Purple accent | `#9565F5` |
| Light surface | `#F6F7FB` |
| Success | `#32CE87` |
| Caution | `#FFAE35` |
| Error | `#FF5778` |

Support light and dark modes and use accessible contrast. These are brand/semantic base colors, not guaranteed accessible foreground/background combinations. Select or derive contrast-safe text, surface, disabled, focus and dark-mode variants as needed; document them as implementation choices, not additional owner-approved hex codes. Pair semantic colors with meaningful labels, icons or other non-color cues. Do not force the palette onto puzzles, artwork, drawing colors or game boards. Do not impose the icon gradient on gameplay. Follow the actual shared shell contract and [UI standards](UI-STANDARDS.md); adoption in existing apps is a separate implementation task.

## Approved typography

Phillip Fisher approved native platform/system sans-serif fonts for common menus, settings, navigation, dialogs and controls, with game-specific fonts allowed in gameplay when appropriate. Use the platform's normal font family and text-scaling behavior. Prefer bold headings, semibold section titles and button labels, and regular body text; preserve native semantics and readable hierarchy. Use platform-native equivalent weights if an exact weight is unavailable.

Game-specific typography may be playful but must be legible, localizable, licensed, and accessible. Do not bundle a shared custom UI font by default. Logo artwork is separate; retain its approved outlined source. Exact font sizes and adaptive scale values are implementation choices; respect system text size and verify layouts at large sizes. Approved typography does not require a forced redesign of existing games. Use the separately approved shared component style; it does not prescribe a universal custom component library.

## Supporting brand system

[Color tokens](../assets/brand/tokens.json) reproduce the approved Good Pixel source gradients and record the approved shared UI palette and typography separately from remaining proposed marketing tokens. [Approved portfolio identity](../assets/brand/README.md) provides the wordmark with optional slogan, light/dark variants, and compact GG mark for portfolio navigation, favicon and small placements. It is separate from the approved nine app icons. Logo colors and typography do not by themselves prescribe game UI styling; the shared UI palette above governs common navigation, menus and settings. Use the owner-approved native/system sans-serif typography standard for common interfaces; make game-specific font choices legible, localizable and licensed. No shared custom font or sound library has been approved. Use actual game-specific screens and assets in promotional layouts; [editable layout template](../assets/templates/README.md) is owner-approved as a reusable design, not as an individual store screenshot or authorization to publish.

Maintain short display names: Good Pixel, Good Gulp, Good Sort, Good Match, Good Stack, Good Merge, Good Puzzles, Good Draw, Good Family. The approved slogan is exactly **Good games. No ads. No strings attached.** Use in portfolio/About and marketing where helpful, never inside app icon art. Approved app icons, portfolio identity artwork and the store screenshot layout may be used for their designated purposes without repeat design approval; other proposed artwork requires owner approval. Provenance should state the source commit, file paths and actual platform export checks.
