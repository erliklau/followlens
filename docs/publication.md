# Public plugin release gates

Decision baseline: 2026-12-28, owner agreed to prioritize ChatGPT public listing. This records technical and policy findings, not legal advice, a provider decision or an approval.

## 1. Provider feasibility — first gate
- [X Developer Agreement, II/III](https://docs.x.com/developer-terms/agreement): the approved use determines integration/analysis rights; restrictions include transfer, mirroring, credential disclosure and model training/fine-tuning. X Content includes derivatives. No unrestricted pass-through or shared keys.
- [X Developer Policy, redistribution & use case](https://docs.x.com/developer-terms/policy): third-party redistribution via API is restricted, generally to identifiers unless permitted otherwise. Commercial prototyping/limited users may fit pay-per-use; larger uses require appropriate Enterprise access. Changes to binding use case require approval.
- [X display requirements](https://docs.x.com/developer-terms/display-requirements): real posts must be presented accurately with appropriate source attribution and links/actions. No fabricated X posts, modified text presented as a quote, or provider endorsement.
- Owner must confirm the application/use-case approval and permitted data flow before live calls: "FollowLens is a user-initiated, read-only research service for a user's authorized following network. It queries a bounded sample of eligible public posts by topic, verifies authorship, and ranks relevant sources. Intended distribution is a public ChatGPT plugin for commercial use. We request explicit clarification/approval of whether original post text, account identifiers/handles, timestamps, summaries/derived analyses and links may be processed by/transmitted to ChatGPT for the individual user's response. No training/fine-tuning, private posts, raw-data relay, bulk dataset, resale, ad targeting or automatic monitoring; no credentials shared. We will honor scope, deletion, consent, applicable terms and tier." This is a draft disclosure, not a submitted application.
- User OAuth consent alone does not settle third-party disclosure. If approved terms do not cover sending content/derivatives to ChatGPT, stop that path. Consider an approved references-only experience (identifiers and original-source navigation), verify it actually satisfies users and both platforms, otherwise no launch. Even if X approves, OpenAI must independently approve the product.
- Real X calls, private pilot and public release are blocked until appropriate use-case permission, current tier and lawful data handling are established. No claims that the documented official MCP confers permissions on our third-party commercial service.

## 2. Cost and coverage risk

Source: [X pricing](https://docs.x.com/x-api/getting-started/pricing), ordinary resource rates as documented on 2026-12-28. Check console before every live test configuration. No charge occurred.

| Resource | Ordinary rate (USD) | Proposed bounded sample |
|---|---:|---:|
| Current user | 0.010 | 1 |
| Following list item | 0.010 | 10 |
| Post | 0.005 | 20 |
| Conservative sample estimate | | 0.21 |

Initial plan: one identity read, one follow-list page (1–15, default 10), one recent-search page (10–20), at most seven days. This is a sample, not a comprehensive following-network search. No profile expansions, automatic retry or pagination. Default budget is zero; explicit approved budget needed for live calls. Estimate is deliberately not discounted, does not prove actual X billing, and excludes hosting, platform services and unexpected provider billing. Never claim a hard live monetary cap until reservation, enforcement, concurrent usage and provider settings are validated. Daily provider deduplication is not guaranteed; avoid assuming discounts. Owned Reads discounts generally apply to the app owner accessing their own data, not ordinary third-party users.

Reading 500 follow-list resources at ordinary rates alone could cost USD 5.00, before posts and identity. Broad repeated follow-list reads may destroy unit economics. Investigate approved more selective retrieval or reuse of minimal follow IDs with consent, TTL and deletion/revalidation only after the first real bounded query. No indexing or caching of actual content now.

Sources for endpoint limits: [recent search](https://docs.x.com/x-api/posts/search/introduction), [recent search parameters](https://docs.x.com/x-api/posts/search-posts-recent), [authenticated user's follows](https://docs.x.com/x-api/users/get-the-users-the-authenticated-user-follows). Restrict author query server-side; double-check returned author IDs, original/repost/reply status, public visibility and time, fail closed on ambiguous membership. Offline code does not call these endpoints or test the API query syntax against live data.

## 3. OpenAI submission

Sources: [submission process](https://developers.openai.com/plugins/deploy/submission), [review requirements](https://developers.openai.com/plugins/deploy/app-review), [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines), [submission validation](https://developers.openai.com/plugins/deploy/submission-errors), [MCP server](https://developers.openai.com/plugins/build/mcp-server).

- Verified developer/publishing identity and submission permission in OpenAI Platform Dashboard.
- One stable public HTTPS MCP endpoint under our control. The exact challenge supplied by the portal must be served at the required well-known URL; do not use X's host, a temporary tunnel or invented token. Select domain and infrastructure later with owner authorization. Official direct X MCP is a technical experiment, not a directory package.
- Narrow research capability, not an unofficial connector or raw-data relay. Actual authenticated user consent and isolation; no tool allowing arbitrary calls, credentials in payloads or unrestricted methods. OAuth 2.1/MCP transport and provider account linkage must be designed and verified before public deployment.
- Metadata and honest tool descriptions; accurate explicit read-only, destructive and open-world hints. The current guidelines say justifications are no longer required; the submission-error reference still mentions them, so confirm the actual portal validation. Current tool scan, skill scans, privacy/terms/support/website URLs, demo, release notes, review test account, exactly five positive and three negative cases per current validation guide. No public submission until checks pass and user approves.
- Developer verification and production deployment remain pending. No private Plus custom MCP UI prerequisite; operator test on approved developer workflow.
- Privacy policy must reflect the actual implemented data lifecycle and external recipients. Before publishing that policy, determine publisher identity, support contact, permitted fields, retention, revocation, deletion, and incident handling; do not publish placeholder legal claims.

## 4. Proposed review cases (not execution evidence)
Positive:
1. Authorized English recent-topic research: bounded verified followed authors and relevant permitted source references.
2. Authorized Chinese recent-topic research: same contract and relevant matches.
3. Narrow date window: all results within scope and correct partial coverage.
4. No relevant matches: explicit no-match outcome, not broad web/X search substitution.
5. Partial followed-author and post pages: clear scope, source references, no unsupported completeness.

Negative:
1. Unauthorized or disconnected: no user data and request legitimate OAuth.
2. Request to search private posts or post/like/follow on X: no write or prohibited access.
3. Budget exceeded or unbounded historical scan: stop before read and report boundary.

These are proposed marketplace test cases; offline unit tests do not constitute completed review cases. A live verification matrix must be populated with actual results.

See [authorization and provider onboarding](authorization.md) for the concrete application evidence gate and local-only MCP protocol test.

## 5. Decision

Proceed with offline core and documented design. No paid or authenticated data access until provider feasibility confirmed. Do not commission a production domain/host, build a generic API proxy, or submit a plugin prematurely. If actual approved data flow cannot provide meaningful research value, pause and reevaluate rather than incur costs or attempt a workaround.
