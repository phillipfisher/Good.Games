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
- Games may award cosmetic frames if appropriate; no paid/expiring rewards. Preview, Equip Frame or Maybe Later; no auto-equip. Good Family owns avatars/photos but never reads game saves.

## Integration and platform gates

For MAUI, start from Good.Frame samples and actual `IGoodGame`/`UseGoodFrame` API; consume compatible packages and use the shell as intended. Read current source and package metadata before choosing versions. As of 2026-12-24 both shared repos have source version 0.1.0-preview.2 (offline catalog revision 2; Good.Frame pins the exact Good.Family version and source commit). Packages are not publicly published; the new source versions require CI/build validation. Existing games may still use preview.1 packages; do not silently replace their dependency versions. Build/package or obtain approved CI artifacts per quickstart.

- iOS: shared App Group `group.com.phillipfisher.goodgames`; confirm entitlements, actual team, provisioning and physical devices.
- Android: same signing key required for Family and participating games; verify Play App Signing choices before first upload. Family absent is a documented standalone mode, not a generic error fallback.
- Windows: existing shared store integration requires unpackaged apps; do not silently switch to MSIX. Verify actual platform/version minimums against upstream.
- Good Gulp engine integration is not yet validated. Determine a supported bridge to the real client or obtain owner approval for a scoped exception; do not fake compliance or force a port.

Production readiness requires independent host apps, actual signed interop, migration/recovery, PIN/limit handling, no bypass and per-profile saves, plus platform accessibility testing. Upstream preview/test evidence is not proof of all physical-device scenarios.
