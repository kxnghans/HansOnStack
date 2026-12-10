"""Exercise setup/recovery without launching a browser or reading real sessions."""

import argparse
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

spec = importlib.util.spec_from_file_location("launch_chrome", Path(__file__).parents[1] / "scripts/launch_chrome.py")
launcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(launcher)


class LauncherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="visualbrowser-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.browser = self.root / "browser with spaces.exe"
        self.browser.touch()
        self.args = argparse.Namespace(config=self.root / "state/browser.local.json", browser=str(self.browser), profile=str(self.root / "profile with spaces"), port=0, timeout=1, dry_run=False)

    def version(self, port=45678, name="fresh"):
        return {"Browser": "Chrome/Test", "webSocketDebuggerUrl": f"ws://127.0.0.1:{port}/devtools/browser/{name}"}

    def test_dry_run_has_no_side_effects(self):
        self.args.dry_run = True
        with patch.object(launcher.subprocess, "Popen") as start:
            result = launcher.launch(self.args)
        start.assert_not_called()
        self.assertEqual(result["status"], "planned")
        self.assertIn(f"--user-data-dir={self.args.profile}", result["command"])
        self.assertFalse(self.args.config.parent.exists())
        self.assertFalse(Path(self.args.profile).exists())

    def test_saved_relative_paths_are_relative_to_config(self):
        self.args.config = self.root / "browser.local.json"
        self.args.config.write_text(json.dumps({"browser": self.browser.name, "profile": "dedicated", "port": 9222}))
        self.args.browser = self.args.profile = self.args.port = None
        _, browser, profile, port = launcher.resolve_settings(self.args)
        self.assertEqual(browser, self.browser)
        self.assertEqual(profile, self.root / "dedicated")
        self.assertEqual(port, 9222)

    def test_default_profile_is_rejected(self):
        with patch.object(launcher.Path, "home", return_value=self.root):
            self.args.profile = str(self.root / "Library/Application Support/Google/Chrome/Default")
            with self.assertRaisesRegex(ValueError, "default Chrome"):
                launcher.resolve_settings(self.args)

    def test_available_fixed_endpoint_does_not_claim_profile_or_write(self):
        self.args.port = 9222
        with patch.object(launcher, "probe", return_value=self.version(9222)), patch.object(launcher.subprocess, "Popen") as start:
            result = launcher.launch(self.args)
        start.assert_not_called()
        self.assertFalse(result["profile_linked_by_active_port"])
        self.assertFalse(result["config_saved"])
        self.assertFalse(self.args.config.exists())

    def test_occupied_port_does_not_launch_or_create_profile(self):
        self.args.port = 9222
        with patch.object(launcher, "probe", return_value=None), patch.object(launcher, "occupied", return_value=True), patch.object(launcher.subprocess, "Popen") as start:
            with self.assertRaisesRegex(ValueError, "occupied"):
                launcher.launch(self.args)
        start.assert_not_called()
        self.assertFalse(Path(self.args.profile).exists())

    def test_fresh_dynamic_launch_saves_pointers_and_reuses_profile(self):
        def start(command, **options):
            (Path(self.args.profile) / "DevToolsActivePort").write_text("45678\n/devtools/browser/fresh\n")
            self.assertEqual(command[0], str(self.browser))
            self.assertIs(options["stdout"], options["stderr"])
            self.assertNotIn("shell", options)
            return Mock(pid=123, poll=Mock(return_value=None))

        with patch.object(launcher.subprocess, "Popen", side_effect=start), patch.object(launcher, "probe", return_value=self.version()):
            result = launcher.launch(self.args)
        self.assertTrue(result["profile_linked_by_active_port"])
        saved = json.loads(self.args.config.read_text())
        self.assertEqual(saved, {"browser": str(self.browser), "profile": self.args.profile, "port": 0})
        self.args.browser = self.args.profile = self.args.port = None
        with patch.object(launcher, "probe", return_value=self.version()), patch.object(launcher.subprocess, "Popen") as new_start:
            reused = launcher.launch(self.args)
        new_start.assert_not_called()
        self.assertEqual(reused["profile"], saved["profile"])
        self.assertTrue(reused["profile_linked_by_active_port"])

    def test_failed_start_does_not_save_config_or_echo_browser_output(self):
        with patch.object(launcher.subprocess, "Popen", return_value=Mock(poll=Mock(return_value=2))), patch.object(launcher, "probe", return_value=None):
            with self.assertRaisesRegex(ValueError, "exited before"):
                launcher.launch(self.args)
        self.assertFalse(self.args.config.exists())

    def test_stale_active_port_file_is_not_startup_success(self):
        profile = Path(self.args.profile)
        profile.mkdir()
        (profile / "DevToolsActivePort").write_text("45678\n/devtools/browser/stale\n")
        with patch.object(launcher, "probe", return_value=None), patch.object(launcher.subprocess, "Popen", return_value=Mock(poll=Mock(return_value=0))), patch.object(launcher.time, "monotonic", side_effect=[0, 2]):
            with self.assertRaisesRegex(ValueError, "did not become available"):
                launcher.launch(self.args)
        self.assertFalse(self.args.config.exists())

    def test_probe_rejects_remote_websocket_endpoint(self):
        response = Mock()
        response.__enter__ = Mock(return_value=response)
        response.__exit__ = Mock(return_value=False)
        response.read = Mock(return_value=b'{"webSocketDebuggerUrl":"ws://example.com:9222/devtools/browser/id"}')
        with patch.object(launcher, "build_opener", return_value=Mock(open=Mock(return_value=response))):
            self.assertIsNone(launcher.probe(9222))


if __name__ == "__main__":
    unittest.main()
