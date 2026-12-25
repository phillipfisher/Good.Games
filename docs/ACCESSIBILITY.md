# Accessibility and family usability

Treat these as product acceptance criteria; report deliberate exceptions and alternatives. Do not claim certification without an audit.

- Use accessible semantic names, hints for non-obvious actions, role/state announcements, logical navigation/focus order and keyboard/pointer support where practical. Test VoiceOver/TalkBack and desktop equivalents on actual targets.
- Aim for touch targets at least 44×44 logical iOS points / 48×48 Android dp or equivalent; use hit area expansion for dense controls where gameplay permits.
- Aim for WCAG AA contrast for ordinary text/UI (4.5:1 normal text, 3:1 large text and meaningful non-text controls). Color never carries essential information alone; use symbols, numbers, patterns, outlines or text as appropriate. Color-based puzzles need alternate distinguishability.
- Respect user text scaling, dynamic layout, reduced motion (nonessential animation), sound/haptics preferences. Avoid flashing transitions, time pressure by default unless essential to approved mechanics; explain accessible alternatives.
- Support hand/gesture variability: provide clear feedback and forgiving hit areas. Where game rules permit, offer tap alternatives to precision dragging. Avoid gesture conflicts with scrolling, pinch and OS navigation.
- Keep wording age-appropriate and plain; error messages identify problem and next action. Confirm destructive actions. Report inaccessible states and fixes before release readiness.
- Test smallest supported phone, tablet, landscape where supported, dark/light, large text, screen readers and reduced-motion modes. Record actual checks, not just automatic lint results.
