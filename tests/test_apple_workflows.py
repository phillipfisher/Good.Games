"""Offline guardrails for the reusable Apple workflow reference."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("ios-testflight.yml", "ios-screenshots.yml", "app-store-metadata.yml")


class AppleWorkflowTests(unittest.TestCase):
    def reusable(self, name):
        return (ROOT / ".github/workflows" / name).read_text()

    def caller(self, name):
        return (ROOT / "templates/workflows" / name).read_text()

    def test_reusable_and_manual_callers(self):
        for name in NAMES:
            with self.subTest(name=name):
                reusable = self.reusable(name)
                caller = self.caller(name)
                self.assertIn("  workflow_call:", reusable)
                self.assertNotIn("  workflow_dispatch:", reusable)
                self.assertIn("  workflow_dispatch:", caller)
                for content in (reusable, caller):
                    self.assertNotIn("  push:", content)
                    self.assertNotIn("  pull_request:", content)
                    self.assertIn("contents: read", content)
                    self.assertNotIn("secrets: inherit", content)
                self.assertIn(f"Good.Games/.github/workflows/{name}@GOOD_GAMES_COMMIT_SHA", caller)

    def test_testflight_gate(self):
        workflow = self.reusable("ios-testflight.yml")
        self.assertIn("github.ref == 'refs/heads/main' && inputs.confirm_upload", workflow)
        self.assertIn("needs: tests", workflow)
        self.assertIn("ios-testflight-cleanup.sh", workflow)
        self.assertIn("if: always()", workflow)
        self.assertIn("artifacts/ios/delivery.json", workflow)

    def test_screenshot_is_independent(self):
        workflow = self.reusable("ios-screenshots.yml")
        self.assertIn("device: [iphone, ipad-13]", workflow)
        self.assertIn("capture.json", workflow)
        self.assertIn("actions/upload-artifact@", workflow)
        self.assertNotIn("secrets:", workflow)
        self.assertNotIn("APP_STORE_CONNECT_", workflow)
        self.assertNotIn("testflight-upload.sh", workflow)

    def test_metadata_never_builds_or_submits(self):
        workflow = self.reusable("app-store-metadata.yml")
        self.assertIn("github.ref == 'refs/heads/main'", workflow)
        self.assertIn("app-store-metadata-validate.sh", workflow)
        self.assertIn("app-store-metadata-sync.sh", workflow)
        self.assertIn(' "$UPLOAD_SCREENSHOTS" == "true" && "$APPLY_CHANGES" != "true" ', workflow)
        self.assertNotIn("APPLE_CERTIFICATE", workflow)
        self.assertNotIn("testflight-upload.sh", workflow)
        self.assertNotIn("submit_review", workflow)
        self.assertIn("default: false", self.caller("app-store-metadata.yml"))


if __name__ == "__main__":
    unittest.main()
