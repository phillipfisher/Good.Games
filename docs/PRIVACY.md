# Privacy, offline and data boundaries

- No ad/analytics trackers, unnecessary accounts, remote identifiers, third-party advertising SDKs, or unnecessary network calls. No sale/sharing of player data.
- Core gameplay, downloaded content, local saves and ordinary family administration work offline where practical. Optional network features must be transparent, minimal and non-blocking; validate downloaded content, bound sizes/timeouts, preserve last known good state.
- Prefer local photo picking/import, process locally, strip unneeded metadata, avoid blanket storage access, never upload a child's photos or personal profile information. Request permissions only when needed and provide a useful denied-permission state.
- Good Family's local PIN policy is intentionally a household convenience, not strong security. Follow its authoritative contract, use OS boundaries; never log PINs, family data, real player IDs or backup contents in telemetry/diagnostics.
- Game progress belongs to its own repo/app and profile GUID. Family archive/deletion must not erase game saves. Do not introduce cloud sync or shared game storage without explicit requirements.
- Treat import/download formats as untrusted: reject path traversal, invalid sizes/types, corrupt/malformed packages, and unsafe content. Avoid destructive partial writes. Test backups and restore if offered.
- Each app maintains a privacy policy matching actual behavior, permission rationale and store declarations, including network requests and data handling. Do not copy Good Pixel's disclosure blindly if an app differs. Verify all SDKs and permissions before public submission.

This is a product standard, not legal compliance certification or a substitute for verifying current store policies.
