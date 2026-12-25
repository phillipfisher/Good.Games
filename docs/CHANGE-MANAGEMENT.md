# Maintaining and consuming Good.Games

**Owner:** Phillip Fisher. Phillip normally directs ChatGPT to maintain Good.Games. Claude Code and other app developers consume this repo as a reference, read-only unless specifically assigned to maintain it.

## Consumer workflow
Inspect main once at the start of a task. Record immutable commit SHA and VERSION in the task/report; use that snapshot for the task. Refresh intentionally on a new assignment, read CHANGELOG and relevant diffs. Offline use the last pinned copy, noting its age. Don't silently incorporate newer standards during an ongoing task. Avoid runtime dependencies on this repo or vendoring a stale copy of the whole repository; a local reference checkout or GitHub browser at pinned commit is fine.

When consuming a shared asset in an app, record the source path, SHA and approval status; bundle the asset in the build, not a runtime URL. Follow the owning repo's package and version contracts. Existing releases are not automatically modified by reference changes.

## Maintainer workflow
1. Read existing docs, inspect affected contracts and real repo state; identify owner authorization. Product/brand policy changes, identity changes and release actions require explicit approval.
2. Keep changes scoped, check links and validation, document uncertainty, approval and decisions. Do not treat a proposed brief or icon as approved.
3. Bump VERSION using semantic-style reference versioning: patch = corrections, minor = additive guidance/assets, major = incompatible normative change. Bump catalog revision only for intentional registry change. Record details in CHANGELOG. Avoid accidental policy drift.
4. Run validator and tests. If relevant inspect actual assets and check upstream compatibility; verify direct main commit after push.
5. Commit directly to main, no PR unless requested. Do not publish tags/releases or edit other repos automatically. Share commit SHA and any follow-up needed.

Repository precedence: latest explicit owner direction > portfolio invariants for shared policy > owning repo's actual feature/contracts > provisional suggestions. When unclear stop material irreversible changes and report a focused question; proceed on reversible decisions that don't undermine known requirements.

## Adoption decisions outstanding
- The shared UI palette is approved for shared menus, navigation and settings, allowing flexible gameplay styling. Native system typography is approved for common interfaces, with flexible gameplay lettering. Shared component styling is approved for common interfaces, with flexible gameplay layouts and actual Good.Frame integration where supported. No portfolio-level brand or shared UI design approval remains outstanding. The shared store screenshot style is approved; production screenshots and release validation remain separate. All nine app icons are approved; Good Pixel remains icon canon. The portfolio wordmark and compact GG companion mark are approved. Platform builds and publishing are separate.
- Good Draw's runtime catalog addition is owner-approved and implemented in Good.Frame revision 2. Good Family's source snapshot is synchronized at revision 3, including the owner-corrected Good Puzzles description, so new builds include it offline; existing builds can discover it on a successful daily/manual refresh. Real device/build verification remains separate.
- Approval of detailed specifications for Sort, Match, Stack and Draw. Good Puzzles modes and signature mechanics are confirmed; the game-specific handoff records delegated design defaults and implementation/release gates.
- Production validation of shared Family/Frame and cross-engine integration in Gulp remains open.

These are not missing reference documentation; they are intentional product decisions or external validations. Consumers shouldn't guess them into existence.
