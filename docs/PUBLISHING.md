# Publishing standards

Keep a consistent Good Games identity and honest family-friendly descriptions. App store requirements evolve; verify current official documentation at release time rather than treating this reference as store policy.

- Short product name is used in-app; registered store title may include a gameplay descriptor or ad-free descriptor. Follow [registry](../catalog/games.json), verify app store record and title availability. Do not rename bundle IDs or app IDs based on display names.
- Claims: completely free, no ads, no IAP, no accounts when that is true; offline where supported. Describe only features actually shipped. Do not claim all platform availability, family integration or accessibility before verified.
- App icon: use owner-approved source; no words, slogans, fake badges or baked corners. Validate platform-generated dimensions and masks. See [brand](BRAND.md).
- Screenshots: actual shipped UI, real game content, correct screen sizes/orientation and current app version. No mockups presented as screenshots; avoid fictitious store ratings or unsupported claims. Use the [owner-approved store screenshot layout](../assets/templates/README.md) with readable headlines, actual captures, and the exact portfolio slogan. Reflow for platform requirements rather than imposing uniform gameplay.
- Use [listing template](../templates/STORE-LISTING.md) and [release checklist](RELEASE-CHECKLIST.md). Obtain current official limits/dimensions/privacy requirements from relevant store before uploading; do not assume one store's rules apply to another.
- Each app owns support/privacy links, metadata, signing and release workflows. Registration, TestFlight/internal testing, submission, approval and live release are distinct states. Automated listing-only updates should not trigger a binary rollout where architecture allows.
- No publication, package push, ad spending, store registration, signing edits or metadata submission without explicit owner authorization. Keep signing secrets out of git and public logs.

For actual releases verify store link before updating Good.Frame runtime status and Good.Games portfolio registry; coordinate owner-authorized changes separately.
