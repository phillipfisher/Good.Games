# Standard iOS release action templates

Copy all three YAML files in this directory into the assigned application's .github/workflows/ directory. Replace GOOD_GAMES_COMMIT_SHA with the exact reviewed Good.Games commit SHA containing the reusable workflows and select actual available runner labels. These caller templates are intentionally not automatically installed into every repository. Do not leave the placeholder in an adopted workflow.

The three central workflow_call definitions live in ../../.github/workflows/; GitHub executes the selected app repository's code. No app builds or uploads run in Good.Games itself. See [the standard and adapter contracts](../../docs/APPLE-WORKFLOWS.md). The app must provide tested adapters under .github/scripts/good-games/ and verified signing/App Store configuration before dispatch. Do not delete working app-specific actions until replacement behavior is verified.

- iOS TestFlight: explicit upload confirmation, release tests, signed binary identity check, upload and cleanup.
- Screenshot Maker: fresh iPhone and 13-inch iPad simulator captures; no Apple signing credentials; artifacts only.
- Apple App Store Connect Metadata Upload: exact version, preview or explicit metadata apply, optional upload of reviewed assets; no build or submission.

All are manual/on demand. None submits for Apple review or releases an app. Keep app-specific adapter code in the app repository; do not create artificial capture hooks in production builds.
