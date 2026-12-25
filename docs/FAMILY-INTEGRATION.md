# Family integration — reference for app authors

**Authority remains with Good.Family and Good.Frame.** This is a routing guide, not an alternative family specification.

Read:
- [Good Family requirements](https://github.com/phillipfisher/Good.Family/blob/main/docs/REQUIREMENTS.md)
- [Client contract](https://github.com/phillipfisher/Good.Family/blob/main/docs/CLIENT-CONTRACT.md) and [architecture](https://github.com/phillipfisher/Good.Family/blob/main/docs/ARCHITECTURE.md)
- [Good.Frame quickstart](https://github.com/phillipfisher/Good.Frame/blob/main/docs/QUICKSTART.md), [integration](https://github.com/phillipfisher/Good.Frame/blob/main/docs/FAMILY-INTEGRATION.md), [status](https://github.com/phillipfisher/Good.Frame/blob/main/docs/STATUS.md).

## Behavioral summary
- Good Family is optional, local same-device administration; no accounts or cross-device sync. It owns identities and permanent profile/access/time rules. Games manage saves, game-specific preferences, cosmetic avatar frames, progress and last active profile. Never read/write the family database directly.
- Use permanent game ID from Good.Frame roster, and immutable profile GUID for save folders. Default Player only when no active identities exist; never create an identity to bypass protected/blocked/expired profiles.
- Apply eligibility and PIN via the client before loading gameplay. Show active profile and accessible switch action on the main menu; safely persist and end before switching. Save on expiry, archive, deletion, background and interruptions using actual contract behavior. Do not invent a fallback that bypasses restrictions.
- Use the profile PIN and Family PIN exactly as the owner-defined contract. They are household controls, not security credentials; never log, expose to game UI, upload, or require online recovery. Good Family alone manages permanent rules.
- **Prevent In-Game Deletes:** every participating game must call the actual `Good.Family.Client.Views.FamilyDeleteGuard.AllowAsync(page, action)` on the UI thread before each destructive reset, restart that loses progress, deletion, replacement/import or clear-progress action, then show its own confirmation. Keep controls visible and enabled; denial/cancel changes nothing, approval is one action, never cache approval or read the PIN/setting directly. Non-destructive moves, replay retaining results and cache-only eviction need no guard. Follow the [delete-protection contract](https://github.com/phillipfisher/Good.Family/blob/main/docs/DELETE-PROTECTION.md) and test cancel, wrong/right PIN, no PIN, re-asking and session end.
- Games may award cosmetic frames if appropriate; no paid/expiring rewards. Preview, Equip Frame or Maybe Later; no auto-equip. Good Family owns avatars/photos but never reads game saves.

## Integration and platform gates

For MAUI, start from Good.Frame samples and actual `IGoodGame`/`UseGoodFrame` API; consume compatible packages and use the shell as intended. Read current source and package metadata before choosing versions. As of 2026-12-25 both shared repos have source version 0.1.0-preview.4 (catalog revision 3; Good.Frame pins exact Good.Family.Client preview.4 at `d45deec868ee999091c69a3e3fbc90184ba8603e`; Good.Frame source `b15d4d1eb96bd12e53fe8b7fe9dbbcc52ae705f0`). Delete protection was introduced in preview.3 and remains registered through UseGoodFrame. Existing games using earlier packages need a deliberate compatible upgrade before implementing this feature. These packages are not publicly published; preview.4 build/device validation is pending. Use the exact source or approved CI package artifacts per quickstart; never overwrite a published/used package version or silently change existing game dependencies.

- iOS: shared App Group `group.com.phillipfisher.goodgames`; confirm entitlements, actual team, provisioning and physical devices.
- Android: same signing key required for Family and participating games; verify Play App Signing choices before first upload. Family absent is a documented standalone mode, not a generic error fallback.
- Windows: existing shared store integration requires unpackaged apps; do not silently switch to MSIX. Verify actual platform/version minimums against upstream.
- Good Gulp engine integration is not yet validated. Determine a supported bridge to the real client or obtain owner approval for a scoped exception; do not fake compliance or force a port.

Production readiness requires independent host apps, actual signed interop, migration/recovery, PIN/limit handling, no bypass and per-profile saves, plus platform accessibility testing. Upstream preview/test evidence is not proof of all physical-device scenarios.
