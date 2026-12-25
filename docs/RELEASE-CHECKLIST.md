# Release readiness checklist

Use in assigned app repository. Mark Pass, Fail, Not Applicable (with reason), or Not Tested. Record date, commit, build number, target/device and actual evidence. A checklist cannot substitute for testing.

## Product and content
- [ ] Free/no ads/no IAP/no subscriptions, family-friendly and offline core.
- [ ] Original/authorized content and notices; production content validation and approved assets.
- [ ] Owner-approved app icon and real screenshots; store title and identifiers verified.
- [ ] Gameplay acceptance criteria complete; correct difficulty/progression and failure/recovery.
- [ ] No unintended data loss; save/load, restarts, upgrades and interruptions tested.

## Platform
- [ ] Unit/integration tests passed, actual build command and version recorded.
- [ ] Real device testing per target (phone/tablet/desktop as appropriate), installation, launch, suspend/resume, orientation and screen sizes.
- [ ] Accessibility: labels, screen readers, text scaling, contrast, motion, sound/haptics, focus.
- [ ] Offline launch/play and optional download errors; no tracking or unnecessary permissions.
- [ ] Performance under realistic content, battery/memory behavior, no crashes through normal use.
- [ ] Good Family integration where applicable, stable catalog ID and profile GUID; physical signed interoperability incl. migration, blocked/expired/PIN and loss/recovery behavior.
- [ ] Prevent In-Game Deletes uses compatible real FamilyDeleteGuard before every destructive action; visible controls, one-action PIN approval, denial/cancel unchanged and session-end behavior tested (see [Family integration](FAMILY-INTEGRATION.md)).
- [ ] App entitlements/key compatibility validated; no secrets committed.

## Store and distribution
- [ ] Three standard on-demand Apple actions installed and pinned; app-specific adapter tests and actual execution results recorded ([workflow standard](APPLE-WORKFLOWS.md)).
- [ ] Screenshot Maker captures both iPhone and 13-inch iPad for supported devices; actual current UI and final exports manually reviewed; store media verified after optional upload.
- [ ] Metadata preview and confirmed apply/readback on exact editable version; Good.Games.Website URLs verified; no rebuild or review submission triggered by listing update.
- [ ] Current official store metadata, privacy/age/permissions, URLs, asset dimensions and declarations verified.
- [ ] Release/test channel clearly distinguished; no broad rollout implied by test build.
- [ ] Owner authorization for publish/submit and signing changes documented.
- [ ] After live release, registry and Good.Frame roster updates proposed to authorized maintainers, actual store links verified.

## Report
List reference version/SHA, target repo SHA, actual commands/results, device matrix, known gaps, release blockers and whether release is authorized. Never conflate implementation complete with submitted or released.
