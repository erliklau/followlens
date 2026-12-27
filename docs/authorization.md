# Authorization and developer onboarding — V0.2.0

Public product; development only. The first independent accountability boundary is provider eligibility, before paid or user-data reads.

## Provider and publisher checklist

| Required evidence | Current state |
|---|---|
| X developer account/app and accurate binding use-case disclosure | Unverified |
| X permission/clarification covering intended commercial service, AI processing and exact disclosure to ChatGPT | Unverified; no actual X data calls or third-party disclosure |
| Applicable X access tier, endpoint pricing, credit limits and explicit spending approval | Unverified; default budget zero |
| OpenAI verified publishing identity and permission to submit plugin | Unverified |
| Hostname we control, challenge and HTTPS production URL | Not selected/verified |
| Local authenticated protocol, resource discovery and tool calls | Fixture tests implemented; CI evidence separate |
| Production OAuth issuer, resource token validation, X linkage, secrets management | Not implemented |

### User action — X developer account
Open [X Developer Console](https://console.x.com/) from the intended X account. The [official console docs](https://docs.x.com/fundamentals/developer-portal) explain registration and app creation. Check whether a developer account already exists, and whether the portal offers a use-case declaration or support path. If none exists, use the actual registration flow and review agreement personally. Do not accept terms, buy credits, save cards or enable auto-recharge merely to advance this prototype. No need to generate, share or paste secrets yet. Owner should provide only a screenshot of the nonsecret status/next step. Never publish raw provider approvals, private correspondence, account identifiers or auth artefacts in this public repo.

Use the truthful draft at [publication.md](publication.md#1-provider-feasibility--first-gate). Ensure the disclosure includes proposed commercial public ChatGPT distribution, AI inference/analysis, X-to-FollowLens processing, and the exact fields that may be sent to ChatGPT. A generic registration, OAuth consent, credit purchase or automatic app creation is not evidence that raw post text/derived answers may be sent to a third party. If the portal has no way to establish this permission, seek clarification from X through the official available developer support channel before live integration. Do not invent a form, approval, ticket or e-mail address. No external submission was made.

### Publisher account
Use the [OpenAI plugin submission guide](https://developers.openai.com/plugins/deploy/submission) to choose an actual individual/business developer identity in the OpenAI Platform Dashboard, confirm verification and submission rights; do not upload the retired personal MCP experiment or submit without owner approval. Do not assume eligible account/region based on subscription plan.

## Two distinct authorization relationships

1. ChatGPT -> FollowLens: resource token issued for the canonical FollowLens MCP resource, validated on each request (authenticity/issuer, audience or resource, lifetime, scope, subject and revocation). Server derives account context from the trusted subject, not chat text or tool arguments.
2. FollowLens -> X: separately linked X user authorization using official X OAuth, only the necessary scopes and approved purpose. Secrets and X tokens stay server-side; never pass a ChatGPT token to X or an X token to ChatGPT. Separate account grants, disconnect/revocation and consent data. No real X authorization has happened.

Use a reviewed standards-compliant OAuth 2.1 authorization server or provider, not bespoke production auth. Follow [OpenAI auth requirements](https://developers.openai.com/plugins/build/auth) for protected resource metadata, authorization metadata, PKCE S256, resource binding, real registered callback, and supported client mode. A real issuer and exact architecture will be chosen after provider feasibility and deployment decisions. The test's fake issuer metadata is not an implemented authorization server.

## Local protocol prototype

Uses official [MCP Python SDK](https://pypi.org/project/mcp/1.29.0/) v1 maintenance line already available during development; its current v2 line may be considered before production. Pin test SDK and HTTP client; transitive dependency lock and security review are pending before deployment.

`fixture_mcp.py` is a factory used only by tests. It mounts the SDK Streamable HTTP application in-process with a reserved .invalid HTTPS hostname, injected temporary synthetic tokens, distinct synthetic account data, and fixture ledger. No TCP listening, real domain, credentials, OAuth exchange, X API client, network access or deployable CLI. The tool has a narrow input schema for literal topics, date window and sample caps, without user selection or caller-selected spending. Its false read-only hint explicitly reflects that it reserves simulated allowance; no destructive or open-world external action. The production tool annotations must be independently reviewed for real effects and current portal requirements.

Security invariants exercised by the protocol tests:
- Missing/invalid/expired/wrong-resource/wrong-scope/unknown-subject tokens fail before tool access.
- User identity comes from SDK authorization context. Extra arguments cannot select another account or increase allowance.
- Server-controlled zero default allowance; pre-reservation under lock; parallel requests cannot spend the same in-memory allowance twice; exhaustion denies further calls.
- Revocation invalidates an already authenticated subject on a later request, even after initialization.
- Output is typed synthetic reference IDs and bounded coverage/estimates only; no actual X posts or identifiers, credentials or raw-query interface.
- No actual monetary ceiling claimed. A new process resets fixture state; production requires durable atomic reservations, provider-verified current pricing, concurrency/rate limits, explicit owner budget and per-user consent, plus safe handling of ambiguous billing and revocation.

Run: `python -m pip install -r requirements-dev.txt`, then `python -m unittest -v`. Tests exercise real protocol mechanics but do not establish publisher identity, X permission, network reachability, actual OAuth, or billing. Live provider adapter must not be implemented/deployed as an unrestricted relay or enabled while approval gates are missing.
