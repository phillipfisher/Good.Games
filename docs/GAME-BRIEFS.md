# Game brief routing

These are starting points for agents, not a requirement to build every game. Existing authoritative specs take precedence. For unimplemented games, scope suggestions below are **proposed**, not finalized mechanics or owner-approved feature lists.

## Good Pixel — released
Color by number. Read [GoodPixel](https://github.com/phillipfisher/GoodPixel) product/UX/architecture and format docs before changes. Existing PNG-based puzzle/progress, locked correct cells, Smart Fill, gestures, no undo, 60-second autosave and content pipeline are game-specific decisions, not global requirements. Preserve saves and visual identity.

## Good Gulp — playable PoC
Hole collection/growth. Read [Good.Gulp PoC spec and README](https://github.com/phillipfisher/Good.Gulp). Current C#/Godot 3D implementation and original toy trays are the baseline. Owner must choose production scope after physical-device validation; verify family integration feasibility without replacing the existing engine unnecessarily.

## Good Sort — concept
Sorting puzzles. Proposed starting slice: one clear grouping/sorting mechanic using original shapes/objects, small boards, deterministic solvable levels, restart, gradual difficulty, local progress. Decide whether sorting uses tubes, trays, queues, colors, categories or another rule before locking a design. Never depend on color alone.

## Good Match — concept
Matching puzzles. Proposed slice: accessible matching of visible original tiles by shape/pattern, predictable valid moves, completion and progression. Decide matching rules (pairs, triples, board swaps, memory or another approach), movement limits and difficulty with the owner. No replica of a specific commercial game.

## Good Stack — concept
Stacking puzzles. Proposed slice: place or arrange objects to reach a clear goal, readable placement preview, responsive touch/mouse, restart and deterministic success/failure. Decide whether spatial stability, timing or logical stacking is central; don't assume physics or a timer.

## Good Merge — approved design exists
Read [Good.Merge](https://github.com/phillipfisher/Good.Merge) game design, architecture, content formats, JSON schemas and fixtures. Merge-and-decorate with original content; keep content in Good.Merge.Content. Preserve design decisions and confirm engine/API versions from real repo. Do not replace the existing package format.

## Good Puzzles — initial scope confirmed
A single expandable app starting with **magic squares and jigsaw puzzles**. Proposed work: separate mode selection, difficulty and save/progress per mode. Magic squares should define sums, uniqueness, allowed values and verified solvability; jigsaw should define original/licensed images, piece cuts, snapping, board interaction and completion. Choose supported sizes, hint rules, gestures, accessibility alternatives and image sources with owner. Share shell/profile integration, not forced common puzzle rules.

## Good Draw — concept
Drawing/creative activities. Proposed slice: blank local canvas, selectable color/size and simple drawing tools, save/reopen/export artwork. Decide exact tool set, image/photo permissions, undo/redo, projects and accessibility before final product specification. No remote AI or account required. Good Draw's runtime catalog entry is owner-approved and listed in Good.Frame revision 2 under `good-draw`; integration and device validation remain separate.

## Good Family — existing companion
Read [Good.Family](https://github.com/phillipfisher/Good.Family) requirements, architecture, client contract and status. Not a game. Shared local profile administration, avatar photos, family PIN and policy controls, backup/restore; no game save access. Do not invent cloud sync, hardened credentials, or new security promises.

For any concept-stage game, write a standalone owner-reviewed brief in that game repo. Use [game brief template](../templates/GAME-BRIEF.md); do not turn the above suggestions into approved requirements without confirmation.
