# FollowLens — product strategy v0.1
Status: proposed implementation plan, 2026-12-27.

## North star
**See what matters.** Turn the personal network a user already follows into a useful, searchable information source for AI. A user should be able to express a need in natural language without already knowing the FollowLens name.

Initial scope: X/Twitter account owner's authorized following network, public/authenticated eligible posts, and eventually bookmarks. First validate a personal account and a real research question. Do not treat a follow list as unlimited access to all historic posts.

## Core job
"Search posts from people I follow about this topic and give me evidence I can verify."
Examples: legitimate remote learning programs, developer opportunities, product research, and news from selected technology accounts.

A valid answer indicates which authors and time window were searched; verified authorship/membership; original source links and dates; uncertainty, partial coverage, or absence of results. Claims about eligibility, finance or safety require authoritative verification. Do not substitute global search silently.

## Two development tracks
Personal validation (0.1–0.3): reuse the official read-only hosted X MCP; use xurl for local authentication bridging when required; use the official XDK only if endpoint gaps justify it. Validate with the project owner's real account before introducing a backend.
Productization (0.4–1.0): minimize user steps; use our registered developer application and scoped OAuth when viable. A user should not need a developer account or API secrets. Validate the provider's OAuth, cost, terms, privacy, and target ChatGPT plan support before implementing a proxy. If direct MCP cannot meet onboarding or budget guarantees, introduce only a focused authenticated adapter.

## Architecture decision rule
1. Use official hosted MCP when it meets the required tool and authorization contract.
2. If a verified gap exists, add a read-only service exposing focused capabilities: connection status, following-network search, and bounded post retrieval. Reuse official auth/SDK where suitable, not a bulk third-party fork.
3. Only then consider persistent monitoring and an index if necessary; respect deletion/revocation and platform data terms. No unsolicited background polling.
4. Do not collect account passwords, cookies, private messages or unnecessary profiles. No write permissions in V0.x. No second provider before the first one has evidence of value.

## Commercial hypotheses (not decided)
- Users pay for completed information research and repeated value, not merely an API wrapper.
- Candidate models to validate: limited trial + subscription with quota; usage-based research credits. No price set yet; no automatic recharge.
- Compute cost per successful query = attributable X API reads + hosting + marginal inference/support costs. Use real measurements, not assumed free API.
- Set hard query/user budgets at enforcement points; cap fan-out and pagination. Confirmation before material expansion. A metadata instruction is not a hard billing limit.
- Privacy: isolate each account; minimize storage; provide disconnect/revoke flow; define retention and deletion before public beta.

## Distribution principle
The user can discover and choose FollowLens when describing what they want, even without knowing its name. Clear descriptions, accurate tool metadata, representative multilingual prompts, a short successful authorization journey, and repeat value are the focus. Do not claim or simulate guaranteed ChatGPT placement. See discovery.md.

## Pilot gate (proposed metrics, not demonstrated)
- Owner completes one real following-network search with verifiable sources and cost evidence.
- Public beta only after appropriate provider approval, independent UX/security verification, and ChatGPT plugin readiness.
- Initial pilot of 10 consenting users: at least 7 successful first searches and at least 4 return within 7 days; use these as starting hypotheses, not conclusions. Report denominator and failure causes, not inflated vanity metrics.
- No cross-account data leaks, hidden charges or write tools. Pause public release for unresolved critical failures.
