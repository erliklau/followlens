# FollowLens — product strategy v0.1
Status: public-directory development baseline, 2026-12-28; no deployment or provider approval yet.

## North star
**See what matters.** Turn the personal network a user already follows into a useful, searchable information source for AI. A user should be able to express a need in natural language without already knowing the FollowLens name.

Initial scope: authorized X/Twitter following network and eligible public posts only; bookmarks may follow after review. First validate a personal account and a real research question. Do not treat a follow list as unlimited access to all historic posts.

## Core job
"Search posts from people I follow about this topic and give me evidence I can verify."
Examples: legitimate remote learning programs, developer opportunities, product research, and news from selected technology accounts.

A valid answer reports the selected time window, verified following membership, bounded coverage, and original source references where permitted. Author details, post content, summaries and dates may only cross the service boundary with confirmed permission. Never assert full coverage. Claims about eligibility, finance or safety require authoritative verification. Do not substitute global search silently.

## Public listing is the primary track

A remote MCP plugin requires a verified developer identity, a stable HTTPS endpoint and verification of its host, successful tool scan, disclosure and review. Our private direct-X MCP experiment does not meet those requirements and is optional, rather than a dependency for public development.

Build one focused research service with narrow tasks: budgeted thematic search of a user's authorized following network, reliable membership verification, relevance-ranked references, transparent coverage. Directly integrate approved official X APIs; do not expose generic API relay tools. ChatGPT should be able to present useful findings only to the authorized user and only in an approved data form. Detailed analysis/transmission to ChatGPT is a provider-approval gate, not a resolved assumption.

### Architecture boundaries
- Offline research engine (now): synthetic data only, explicit budget, constrained search plan, verify public followed authors, rank relevant originals, return synthetic references and coverage, no network.
- Production service (later): our controlled HTTPS domain, official APIs, user-scoped OAuth, provider-enforced and app-level budgets, per-user identity isolation, revocation and deletion. No persistent post store by default. The exact OAuth architecture must be validated before implementing live token exchange.
- Submissions: only after X approval of the described commercial/AI use including permissible disclosures, approved access tier and OpenAI review preparation. Product value is search relevance and evidence/coverage, not unrestricted X access.
- No credentials in Git or conversations. No raw X API passthrough, private posts, data reselling, training, fine-tuning, unauthorized redistribution or automation. No second provider until validated.
- Only consider additional infrastructure if required by observed use and compliance. No scheduler or persistent index at this stage.

## Commercial hypotheses (not decided)
- Users pay for completed information research and repeated value, not merely an API wrapper.
- Candidate models to validate: limited trial + subscription with quota; usage-based research credits. No price set yet; no automatic recharge.
- Compute cost per successful query = attributable X API reads + hosting + marginal inference/support costs. Use ordinary commercial rates until the actual app's billing is measured. Owned Reads discounts are not assumed for end users, and daily deduplication is not a hard guarantee.
- Set hard query/user budgets at enforcement points; cap fan-out and pagination. Confirmation before material expansion. A metadata instruction is not a hard billing limit.
- Privacy: isolate each account; minimize storage; provide disconnect/revoke flow; define retention and deletion before public beta.

## Distribution principle
The user can discover and choose FollowLens when describing what they want, even without knowing its name. Clear descriptions, accurate tool metadata, representative multilingual prompts, a short successful authorization journey, and repeat value are the focus. Do not claim or simulate guaranteed ChatGPT placement. See discovery.md.

## Pilot gate (proposed metrics, not demonstrated)
- Owner completes one real following-network search with verifiable sources and cost evidence.
- Public beta only after appropriate provider approval, independent UX/security verification, and ChatGPT plugin readiness.
- Initial pilot of 10 consenting users: at least 7 successful first searches and at least 4 return within 7 days; use these as starting hypotheses, not conclusions. Report denominator and failure causes, not inflated vanity metrics.
- No cross-account data leaks, hidden charges or write tools. Pause public release for unresolved critical failures.
