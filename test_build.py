import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
import zipfile
from build import config, build, READ_ONLY_URL, SCOPES

class BuildTests(unittest.TestCase):
    def test_readonly_endpoint(self):
        server = config("example_client_123")["mcpServers"]["x-readonly"]
        self.assertEqual(server["url"], READ_ONLY_URL)
        self.assertEqual(server["type"], "streamable-http")

    def test_auth_public_client(self):
        auth = config("example_client_123")["mcpServers"]["x-readonly"]["extensions"]["com.openai"]["auth"]
        self.assertEqual(auth["client"]["tokenEndpointAuthMethod"], "none")
        self.assertEqual(auth["client"]["mode"], "provided")
        self.assertNotIn("clientSecret", auth["client"])
        self.assertEqual(auth["baseScopes"], ["tweet.read", "users.read", "follows.read"])
        self.assertEqual(auth["defaultScopes"], [])

    def test_persistent_is_opt_in(self):
        def scopes(p):
            return config("example_client_123", p)["mcpServers"]["x-readonly"]["extensions"]["com.openai"]["auth"]["baseScopes"]
        self.assertNotIn("offline.access", scopes(False))
        self.assertIn("offline.access", scopes(True))

    def test_bookmarks_are_opt_in(self):
        def scopes(bookmarks):
            return config("example_client_123", bookmarks=bookmarks)["mcpServers"]["x-readonly"]["extensions"]["com.openai"]["auth"]["baseScopes"]
        self.assertNotIn("bookmark.read", scopes(False))
        self.assertEqual(scopes(True), list(SCOPES) + ["bookmark.read"])

    def test_scope_combinations(self):
        for persistent in (False, True):
            for bookmarks in (False, True):
                with self.subTest(persistent=persistent, bookmarks=bookmarks):
                    auth = config("example_client_123", persistent, bookmarks)["mcpServers"]["x-readonly"]["extensions"]["com.openai"]["auth"]
                    expected = list(SCOPES) + (["bookmark.read"] if bookmarks else []) + (["offline.access"] if persistent else [])
                    self.assertEqual(auth["baseScopes"], expected)
                    self.assertEqual(auth["defaultScopes"], [])
                    self.assertFalse(any(s.endswith(".write") or s.startswith("dm.") for s in auth["baseScopes"]))


    def test_invalid_id(self):
        for invalid in ("", "YOUR_OAUTH2_CLIENT_ID", "https://example.com", "foo bar"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                config(invalid)

    def test_experiment_cli_requires_explicit_opt_in(self):
        script = pathlib.Path(__file__).with_name("build.py")
        with tempfile.TemporaryDirectory() as tmp:
            target = pathlib.Path(tmp) / "fixture.zip"
            args = [sys.executable, str(script), "--client-id", "example_client_123", "--output", str(target)]
            refused = subprocess.run(args, capture_output=True, text=True, check=False)
            self.assertNotEqual(refused.returncode, 0)
            self.assertFalse(target.exists())
            approved = subprocess.run(args + ["--personal-validation"], capture_output=True, text=True, check=False)
            self.assertEqual(approved.returncode, 0, approved.stderr)
            self.assertTrue(target.exists())

    def test_package(self):
        with tempfile.TemporaryDirectory() as temp:
            path = build("example_client_123", pathlib.Path(temp)/"test.zip")
            with zipfile.ZipFile(path) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(set(z.namelist()), {"plugin.json", "mcp.json", "skills/follow-research/SKILL.md"})
                self.assertEqual(json.loads(z.read("plugin.json"))["version"], "0.1.0")
                self.assertIn("mcpServers", json.loads(z.read("mcp.json")))

if __name__ == "__main__":
    unittest.main()
