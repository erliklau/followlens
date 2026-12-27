#!/usr/bin/env python3
"""Build an isolated personal-validation ZIP, NOT a directory submission."""
import argparse
import json
import pathlib
import re
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
READ_ONLY_URL = "https://api.x.com/mcp?read_only=true"
SCOPES = ("tweet.read", "users.read", "follows.read")

def config(client_id, persistent=False, bookmarks=False):
    if not re.fullmatch(r"[A-Za-z0-9_.~-]{8,256}", client_id):
        raise ValueError("Enter the actual public OAuth 2.0 Client ID, not a URL, token, or placeholder.")
    if client_id.upper() in {"YOUR_CLIENT_ID", "YOUR_OAUTH2_CLIENT_ID", "PLACEHOLDER", "REPLACE_ME"}:
        raise ValueError("A registered OAuth client ID is required.")
    return {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {"x-readonly": {
            "type": "streamable-http",
            "url": READ_ONLY_URL,
            "extensions": {"com.openai": {"auth": {
                "type": "oauth",
                "authorizationUrl": "https://x.com/i/oauth2/authorize",
                "tokenUrl": "https://api.x.com/2/oauth2/token",
                "client": {"mode": "provided", "clientId": client_id, "tokenEndpointAuthMethod": "none"},
                "baseScopes": list(SCOPES) + (["bookmark.read"] if bookmarks else []) + (["offline.access"] if persistent else []),
                "defaultScopes": []
            }}}
        }}
    }

def build(client_id, output, persistent=False, bookmarks=False):
    output = pathlib.Path(output)
    payload = config(client_id, persistent, bookmarks)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "plugin.json", "plugin.json")
        z.write(ROOT / "skills/follow-research/SKILL.md", "skills/follow-research/SKILL.md")
        z.writestr("mcp.json", json.dumps(payload, indent=2) + "\n")
    return output

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--personal-validation", action="store_true", required=True,
                   help="Acknowledge this is not the public product or permission to call X")
    p.add_argument("--client-id", required=True, help="Public OAuth 2.0 Client ID, not client secret or app-only token")
    p.add_argument("--output", default="followlens-personal-validation-0.1.0.zip")
    p.add_argument("--bookmarks", action="store_true", help="Opt in to bookmark.read for bookmark research")
    p.add_argument("--persistent", action="store_true", help="Request offline.access for refresh tokens")
    a = p.parse_args()
    try:
        print(build(a.client_id, a.output, a.persistent, a.bookmarks))
    except ValueError as exc:
        p.error(str(exc))
