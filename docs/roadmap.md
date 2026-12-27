# Version roadmap — FollowLens
Planning baseline 2026-12-27; proposed targets, not commitments.

| Version | Outcome | Acceptance criteria | Status |
|---|---|---|---|
| 0.1.0 | Foundation and official MCP feasibility | Local scaffold builds; unit tests pass; actual ChatGPT account connectivity verified; GitHub CI success | Initial CI passed; actual ChatGPT connection pending |
| 0.2.0 | Authorized personal account | Secure OAuth succeeds; identity verified; read-only tool inventory checked; no paid API calls without approval | Pending |
| 0.3.0 | First real research result | Follows verified; bounded query; relevant original post links, date, author & coverage; actual cost recorded | Pending |
| 0.4.0 | Repeatable personal workflow and discoverability | Owner can repeat natural-language searches; direct, indirect and negative prompt set passes; listing copy matches supported features | Pending |
| 0.5.0 | Low-friction multi-user onboarding | User needs only their own X authorization, not developer setup; account isolation/revocation tested; server-side cost ceilings validated; no unnecessary backend | Pending |
| 0.6.0 | Private pilot | 10 consented test users proposed; first-success and 7-day return tracked; failure and cost data reviewed; privacy and security gates pass | Pending |
| 0.7.0 | Optional repeat-use monitoring | User opts into topics, cadence, budget and delivery; cost and rate limits enforced; monitoring useful relative to on-demand research | Conditional on pilot evidence |
| 0.9.0 | Publication-ready plugin | Directory preparation; verified developer and test credentials; policy/privacy/support, desktop/mobile tests; truthful listing; approval and publication requested only with user consent | Pending |
| 1.0.0 | Product launch and sustainable economics | Approved listing; onboarding and reliability verified; repeat usage and unit economics documented; candidate pricing tested; no guaranteed algorithmic placement | Pending |

Dependency gates:
- Do not treat local tests as successful account integration or CI.
- 0.3.0 is the first actual user-value milestone.
- Do not build general-purpose data collection, vectors, a database, or a multi-platform abstraction before evidence warrants the extra complexity.
- 0.7.0 is optional and may be dropped. Publishing should not wait for monitoring if the validated core research product is complete.
- Advance versions only when the required evidence is available; if waiting on CI, external user input, or authorization, report the blocker rather than claiming completion.
