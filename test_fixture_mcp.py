import asyncio
import secrets
import time
import unittest
from datetime import datetime, timedelta, timezone

import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from mcp.server.auth.provider import AccessToken

from fixture_mcp import (
    FixtureGrant, FixtureService, FixtureTokenVerifier, create_fixture_server,
    RESOURCE, SCOPE, ISSUER,
)
from research import FixtureAccount, FixturePost

NOW = datetime(2026, 12, 28, 0, 0, tzinfo=timezone.utc)
START = NOW - timedelta(days=1)
ROOT = "https://followlens.example.invalid"
ARGS = {"terms": ["AI"], "start": START.isoformat(), "end": NOW.isoformat()}
SUB_A = "fixture-subject-a"
SUB_B = "fixture-subject-b"
SUB_ZERO = "fixture-subject-zero"
HEADERS = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}
INIT = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                   "clientInfo": {"name": "followlens-fixture-test", "version": "0.0.0"}}}


class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        a = FixtureAccount("fixture-user-a", "fixture_a", False)
        b = FixtureAccount("fixture-user-b", "fixture_b", False)
        pa = FixturePost("fixture-post-a", a.id, "AI synthetic A", START)
        pb = FixturePost("fixture-post-b", b.id, "AI synthetic B", START)
        self.service = FixtureService({
            SUB_A: FixtureGrant((a,), (pa,), 21),
            SUB_B: FixtureGrant((b,), (pb,), 21),
            SUB_ZERO: FixtureGrant((a,), (pa,), 0),
        }, clock=lambda: NOW)
        tokens = {}
        def grant(subject, resource=RESOURCE, scopes=(SCOPE,), expires=None):
            t = secrets.token_urlsafe(32)
            tokens[t] = AccessToken(token=t, client_id="fixture-client", subject=subject,
                                    scopes=list(scopes), resource=resource,
                                    expires_at=int(time.time()) + 600 if expires is None else expires)
            return t
        self.a = grant(SUB_A)
        self.b = grant(SUB_B)
        self.zero = grant(SUB_ZERO)
        self.bad_resource = grant(SUB_A, resource="https://other.example.invalid/mcp")
        self.bad_scope = grant(SUB_A, scopes=("unrelated:read",))
        self.expired = grant(SUB_A, expires=int(time.time()) - 1)
        self.unknown = grant("fixture-subject-unknown")
        self.verifier = FixtureTokenVerifier(tokens, self.service, epoch=time.time)
        self.app = create_fixture_server(self.service, self.verifier).streamable_http_app()
        ready = asyncio.Event()
        stop = asyncio.Event()
        async def run_lifespan():
            async with self.app.router.lifespan_context(self.app):
                ready.set()
                await stop.wait()
        task = asyncio.create_task(run_lifespan())
        async def cleanup():
            stop.set()
            await task
        self.addAsyncCleanup(cleanup)
        await asyncio.wait_for(ready.wait(), 5)

    def client(self, token=None):
        headers = {} if token is None else {"Authorization": "Bearer " + token}
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url=ROOT, headers=headers)

    async def call(self, token, args=ARGS):
        async with self.client(token) as client:
            async with streamable_http_client(RESOURCE, http_client=client) as streams:
                async with ClientSession(streams[0], streams[1]) as session:
                    await session.initialize()
                    return await session.call_tool("search_followed_posts_fixture", args)

    async def test_discovery_and_denied_credentials(self):
        async with self.client() as client:
            metadata = await client.get("/.well-known/oauth-protected-resource/mcp")
            self.assertEqual(metadata.status_code, 200)
            self.assertEqual(metadata.json()["resource"], RESOURCE)
            self.assertIn(ISSUER + "/", metadata.json()["authorization_servers"])
            denied = await client.post("/mcp", headers=HEADERS, json=INIT)
            self.assertEqual(denied.status_code, 401)
            self.assertIn("resource_metadata", denied.headers.get("www-authenticate", ""))
        for token in ("random-invalid", self.expired, self.bad_resource, self.bad_scope, self.unknown):
            async with self.client(token) as client:
                denied = await client.post("/mcp", headers=HEADERS, json=INIT)
                self.assertEqual(denied.status_code, 401)

    async def test_real_mcp_list_and_call(self):
        async with self.client(self.a) as client:
            async with streamable_http_client(RESOURCE, http_client=client) as streams:
                async with ClientSession(streams[0], streams[1]) as session:
                    response = await session.initialize()
                    self.assertIn("fixture", response.serverInfo.name)
                    listing = await session.list_tools()
                    self.assertEqual([t.name for t in listing.tools], ["search_followed_posts_fixture"])
                    tool = listing.tools[0]
                    self.assertFalse(tool.annotations.readOnlyHint)
                    self.assertFalse(tool.annotations.destructiveHint)
                    self.assertFalse(tool.annotations.openWorldHint)
                    self.assertNotIn("subject", tool.inputSchema["properties"])
                    self.assertNotIn("budget_cents", tool.inputSchema["properties"])
                    result = await session.call_tool(tool.name, ARGS)
                    self.assertFalse(result.isError, result)
                    self.assertIsNotNone(result.structuredContent, result)
                    data = result.structuredContent
                    self.assertEqual(data["post_ids"], ["fixture-post-a"])
                    self.assertEqual(data["remaining_fixture_allowance_usd_micros"], 0)
                    self.assertNotIn("AI synthetic", str(data))

    async def test_isolation_and_exhaustion_across_sessions(self):
        a, b = await asyncio.gather(self.call(self.a), self.call(self.b))
        self.assertEqual(a.structuredContent["post_ids"], ["fixture-post-a"])
        self.assertEqual(b.structuredContent["post_ids"], ["fixture-post-b"])
        denied = await self.call(self.a)
        self.assertTrue(denied.isError)
        empty = await self.call(self.zero)
        self.assertTrue(empty.isError)
        self.assertNotIn("fixture-post-", str(denied))
        self.assertNotIn("fixture-post-", str(empty))

    async def test_concurrent_reservation_cannot_double_spend(self):
        a, b = await asyncio.gather(self.call(self.a), self.call(self.a))
        self.assertEqual(sum(not bool(x.isError) for x in (a, b)), 1)

    async def test_invalid_request_does_not_consume_and_revocation_stops(self):
        invalid = await self.call(self.a, {**ARGS, "terms": ["from:anyone"]})
        self.assertTrue(invalid.isError)
        coerced = await self.call(self.a, {**ARGS, "following_limit": True})
        self.assertTrue(coerced.isError)
        approved = await self.call(self.a)
        self.assertFalse(approved.isError)
        async with self.client(self.b) as client:
            initial = await client.post("/mcp", headers=HEADERS, json=INIT)
            self.assertEqual(initial.status_code, 200)
            self.service.revoke(SUB_B)
            denied = await client.post("/mcp", headers=HEADERS, json={
                "jsonrpc": "2.0", "id": 2, "method": "tools/call",
                "params": {"name": "search_followed_posts_fixture", "arguments": ARGS},
            })
            self.assertEqual(denied.status_code, 401)

    async def test_tool_arguments_cannot_select_other_account(self):
        result = await self.call(self.a, {**ARGS, "subject": SUB_B, "budget_cents": 99999})
        # SDK may discard an extra argument or reject it; it cannot authorize B.
        if not result.isError:
            self.assertEqual(result.structuredContent["post_ids"], ["fixture-post-a"])
            self.assertEqual(result.structuredContent["remaining_fixture_allowance_usd_micros"], 0)
        self.assertNotIn("fixture-post-b", str(result))
        self.assertNotIn(self.a, str(result))


if __name__ == "__main__":
    unittest.main()
