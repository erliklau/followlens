import json
import pathlib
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
        self.assertEqual(auth["baseScopes"], SCOPES)

    def test_persistent_is_opt_in(self):
        def scopes(p):
            return config("example_client_123", p)["mcpServers"]["x-readonly"]["extensions"]["com.openai"]["auth"]["baseScopes"]
        self.assertNotIn("offline.access", scopes(False))
        self.assertIn("offline.access", scopes(True))

    def test_no_write_scopes(self):
        self.assertFalse(any(s.endswith(".write") or s.startswith("dm.") for s in SCOPES))

    def test_invalid_id(self):
        for invalid in ("", "YOUR_OAUTH2_CLIENT_ID", "https://example.com", "foo bar"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                config(invalid)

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
