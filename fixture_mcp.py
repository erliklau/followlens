"""Local MCP protocol test factory. Never deploy or use with real X data.

Uses the official SDK's Streamable HTTP auth middleware; the token verifier,
account grants, data and ledger are deliberately synthetic, in-memory and
injected by tests. No serving CLI, X transport, real OAuth issuer, or live mode.
"""
from dataclasses import dataclass
from datetime import datetime
from threading import Lock
from typing import Annotated
from typing_extensions import TypedDict
from pydantic import Field
import re

from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations

from research import FixtureAccount, FixturePost, make_plan, research_fixture

RESOURCE = "https://followlens.example.invalid/mcp"
ISSUER = "https://issuer.example.invalid"
SCOPE = "followlens:research"
CENTS_TO_MICROS = 10_000


@dataclass(frozen=True)
class FixtureGrant:
    accounts: tuple[FixtureAccount, ...]
    posts: tuple[FixturePost, ...]
    approved_budget_cents: int = 0
    more_follows: bool = False
    more_posts: bool = False

    def __post_init__(self):
        if type(self.approved_budget_cents) is not int or self.approved_budget_cents < 0:
            raise ValueError("Fixture allowance must be nonnegative integer cents")


class Coverage(TypedDict):
    window_start: str
    window_end: str
    following_sample: int
    eligible_authors: int
    posts_received: int
    more_follows: bool
    more_posts: bool
    exhaustive: bool


class FixtureResult(TypedDict):
    mode: str
    post_ids: list[str]
    coverage: Coverage
    reserved_estimate_usd_micros: int
    actual_billing_verified: bool
    remaining_fixture_allowance_usd_micros: int


class FixtureService:
    """Server-controlled allowance, isolated by authenticated synthetic subject."""
    def __init__(self, grants, clock):
        if not all(re.fullmatch(r"fixture-subject-[a-z0-9-]+", subject)
                   and isinstance(grant, FixtureGrant) for subject, grant in grants.items()):
            raise ValueError("Only synthetic subjects and grants are supported")
        self._grants = dict(grants)
        self._remaining = {subject: g.approved_budget_cents * CENTS_TO_MICROS
                           for subject, g in grants.items()}
        self._clock = clock
        self._lock = Lock()

    def revoke(self, subject):
        """Simulate immediate operator-side disconnection. No MCP revoke tool."""
        with self._lock:
            self._grants.pop(subject, None)
            self._remaining.pop(subject, None)

    def connected(self, subject):
        with self._lock:
            return subject in self._grants

    def search(self, subject, terms, start, end, following_limit, post_limit):
        # Token subject is resolved by the server, never read from tool arguments.
        # Reserve the full cost before selecting any candidate fixture data.
        with self._lock:
            grant = self._grants.get(subject)
            if grant is None:
                raise ValueError("No authorized fixture connection")
            remaining = self._remaining[subject]
            plan = make_plan(terms, datetime.fromisoformat(start), datetime.fromisoformat(end),
                             now=self._clock(), following_limit=following_limit,
                             post_limit=post_limit, budget_cents=remaining // CENTS_TO_MICROS)
            self._remaining[subject] -= plan.estimated_max_micros
            # In-memory accounting is conservative: no auto-credit/retry/refund.
            result = research_fixture(
                plan, grant.accounts[:plan.following_limit], grant.posts[:plan.post_limit],
                more_follows=grant.more_follows or len(grant.accounts) > plan.following_limit,
                more_posts=grant.more_posts or len(grant.posts) > plan.post_limit,
            )
            result["remaining_fixture_allowance_usd_micros"] = self._remaining[subject]
            return result


class FixtureTokenVerifier:
    """Opaque, test-injected tokens, not a production JWT/OAuth implementation."""
    def __init__(self, tokens, service, epoch):
        self._tokens = dict(tokens)
        self._service = service
        self._epoch = epoch

    async def verify_token(self, token):
        access = self._tokens.get(token)
        if (not isinstance(access, AccessToken) or access.token != token
                or access.resource != RESOURCE or SCOPE not in access.scopes
                or access.expires_at is None or access.expires_at <= self._epoch()
                or not access.subject or not self._service.connected(access.subject)):
            return None
        return access


def create_fixture_server(service, verifier):
    """Return an SDK server object for in-process tests, not a deployable service."""
    if (not isinstance(service, FixtureService) or not isinstance(verifier, FixtureTokenVerifier)
            or verifier._service is not service):
        raise ValueError("Only the fixture implementation is supported")
    mcp = FastMCP(
        "FollowLens fixture protocol test",
        instructions="Synthetic fixture only. No real X data, no production OAuth or paid calls.",
        token_verifier=verifier,
        auth=AuthSettings(issuer_url=ISSUER, resource_server_url=RESOURCE, required_scopes=[SCOPE]),
        transport_security=TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=["followlens.example.invalid"],
            allowed_origins=["https://followlens.example.invalid"],
        ),
        stateless_http=True, json_response=True, log_level="WARNING",
    )

    @mcp.tool(
        name="search_followed_posts_fixture",
        description="Offline protocol test only: search synthetic followed-author posts "
                    "by literal topics and date window, reserving simulated allowance. "
                    "No X posts, no account credentials, no live research.",
        annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, openWorldHint=False),
        meta={"securitySchemes": [{"type": "oauth2", "scopes": [SCOPE]}]},
        structured_output=True,
    )
    def search_followed_posts_fixture(
        terms: Annotated[list[str], Field(min_length=1, max_length=4, description="Literal topics, e.g. AI or 开源")],
        start: Annotated[str, Field(max_length=40, description="ISO 8601 start with timezone")],
        end: Annotated[str, Field(max_length=40, description="ISO 8601 exclusive end with timezone")],
        following_limit: Annotated[int, Field(strict=True, ge=1, le=15, description="Maximum following sample")] = 10,
        post_limit: Annotated[int, Field(strict=True, ge=10, le=20, description="Maximum post sample")] = 20,
    ) -> FixtureResult:
        """Dates are ISO 8601 with timezone; no user ID, raw query, or budget input."""
        access = get_access_token()
        if not access or access.resource != RESOURCE or SCOPE not in access.scopes or not access.subject:
            raise ValueError("No authenticated fixture connection")
        return service.search(access.subject, terms, start, end, following_limit, post_limit)

    return mcp
