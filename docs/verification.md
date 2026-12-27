# Integration verification log

Status: 2026-12-28 (Asia/Shanghai). V0.1.0 is a development preview, not a live integration.

## Evidence

| Check | Status | Evidence |
|---|---|---|
| Initial GitHub CI | PASS | [Run #1, rerun](https://github.com/erliklau/followlens/actions/runs/52132540173); six unit tests passed on commit 3695b407b6ce27a4a6db288e9c03d8129d2dba76 |
| X hosted MCP and read-only option | Documented | [X MCP docs](https://docs.x.com/tools/mcp); server-side omission and rejection of write tools |
| OAuth public client | Documented, not executed | X supports registered OAuth client ID and PKCE S256, not dynamic registration; OpenAI [plugin packaging](https://developers.openai.com/plugins/build/plugins) supports provided public client and no client secret |
| ChatGPT account capability | Pending live UI | [Custom MCP help](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) describes managed-workspace permissions; [plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) describes ZIP imports and Sites-hosted MCPs; neither is proof of this account's ability to import and authorize an external MCP |
| X authorized identity and tools/list | Pending | Needs registered X OAuth client and exact ChatGPT callback URI; no user data read |
| Following list in hosted MCP | Unknown | X docs list user and timeline tools but do not explicitly list following-list support; [official REST following endpoint](https://docs.x.com/x-api/users/get-the-users-the-authenticated-user-follows) exists but is not proof of MCP exposure |
| Research and billing | Pending | No paid X API operation performed |

Previous personal validation sequence (superseded as the release path; this remains an optional experiment after provider permission).

## Historical live verification sequence

1. Confirm actual account has an eligible external MCP connection or ZIP import path; record UI capability and actual callback URI, without account-specific data in Git.
2. Register a dedicated OAuth public client with the correct X callback URI. Only request tweet.read, users.read and follows.read for the first search. Bookmarks and refresh scopes are independently opt-in. Never commit secrets or generated account-specific configuration.
3. Authorize via the provider's UI. Inspect initialization and discovered tool descriptions. Abort if write tools appear or the intended authorization is unavailable.
4. Before data reads, confirm limits and explicit budget. Ask for approval before any paid X API calls. Start with identity verification, then one bounded following-list page, then a small relevant post search. Record actual costs and coverage; use redacted observations, never raw credentials or personal data.
5. If following-list access is absent, do not equate home timeline or general X search with followed-author research. Determine the precise missing capability before considering a focused official-API adapter.

Production use must follow the public-directory gates in publication.md, including approved X disclosure and cost. An actual user-account custom MCP UI remains unverified, but is no longer the primary product dependency. No real X data has been accessed.

## Public-product baseline (2026-12-28)
- [CI run #2](https://github.com/erliklau/followlens/actions/runs/52136214953) passed seven tests on 0bafd45bc231fc88abfdbc593c703682a5dafc96.
- Documentation verified: OpenAI production HTTPS host challenge, no generic unofficial connectors, developer identity, review materials and scans; see publication.md.
- X policy reviewed: binding use-case disclosure and approval; limits on third-party redistribution and use outside approved scope; required tier changes at scale. Current permission for our commercial ChatGPT research and data flow: **unconfirmed, blocks real integration**.
- Offline synthetic research core implemented: one bounded recent-search plan, conservative zero-default budget; tests exercise membership, visibility, ranking, coverage, no raw text export, validation and bounds. This does not validate API fields, query execution, price, OAuth, or public submission.
- Production server/domain, publisher verification, OAuth, provider approval, live API billing and review: pending.


## V0.2.0 local authenticated MCP prototype
- Official MCP Python SDK 1.29.0 maintenance line; test transport is in-process ASGI with .invalid host, not a reachable or submitted endpoint. Uses Streamable HTTP, client initialization, tools/list, tools/call, protected-resource discovery and middleware HTTP 401 responses.
- Tested scope, audience, expiry, unknown subject, absent/invalid credentials, subject resolution independent of tool arguments, separate account fixtures, concurrent reservation, zero/exhausted budget and revocation. Whole ledger is process-memory simulation only. No X credentials, user content, network calls, external identity provider or paid operations.
- Production authorization and provider-use evidence remain pending. The prototype has no production launch switch and must not be deployed. See authorization.md for remaining decisions.
