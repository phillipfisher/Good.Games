# Good Games app icon candidates

**Status:** proposed artwork for owner review. Good Pixel remains the only approved canonical icon. These eight new candidates have not been deployed to any app.

![Good Games family comparison](family-preview.png)

![64 px home-screen comparison](small-preview.png)

## Design rationale

Every candidate copies the actual Good Pixel production background byte-for-byte and uses bright gradients sampled directly from its foreground. The distinct gameplay motifs maintain recognition without reusing its pixel mosaic.

| App | Motif | Assets |
|---|---|---|
| Good Gulp | Collection hole with colorful pieces tumbling into it | [Source and export](good-gulp/) |
| Good Sort | Three clearly sorted color groups | [Source and export](good-sort/) |
| Good Match | Two pairs of matching shapes on colorful tiles | [Source and export](good-match/) |
| Good Stack | A tower of colorful increasingly narrow slabs | [Source and export](good-stack/) |
| Good Merge | Two identical tiles converge into one larger tile | [Source and export](good-merge/) |
| Good Puzzles | Four interlocking jigsaw pieces | [Source and export](good-puzzles/) |
| Good Draw | Sweeping rainbow paint strokes and a stylized brush | [Source and export](good-draw/) |
| Good Family | Two adults and a smaller child in a friendly family silhouette | [Source and export](good-family/) |

## Asset layout

Each directory contains:

- `appicon.svg` — exact shared 1024×1024 background source.
- `appiconfg.svg` — editable 885×885 foreground SVG with its own 100×100 viewBox.
- `appicon-composite.svg` — standalone square reference composite.
- `appicon-1024.png` — opaque 1024×1024 RGB preview/export with no baked-in corner rounding.

The source composition uses a centered foreground at 62% of the background width, matching Good Pixel's current MAUI project setting (`ForegroundScale="0.62"`). In app projects, use the two source layers and the equivalent MAUI configuration; verify generated assets on every target platform, including Android adaptive masks. Static composites are design previews, not verified output of the MAUI Resizetizer. iOS/Android build and store submission validation remain outstanding. The Good Pixel shown in the comparison is a composite made from its untouched canonical layers; no Good Pixel files were changed.

The family comparison displays platform-style rounded corners for illustration only. The standalone PNG exports are square and opaque. The artwork has been visually checked in the family comparison and at 64 px.
