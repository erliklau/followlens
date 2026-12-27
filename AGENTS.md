# FollowLens — project instructions

- Highest standards, minimum necessary complexity.
- The product goal is a publicly listed ChatGPT plugin, not a personal custom connector. Directory domain verification requires an endpoint under our control; build a focused research service (not a generic X proxy). The official X MCP remains only an optional, isolated technical experiment, not a release architecture.
- Before real X reads or disclosure, document X approval of the actual commercial/AI use case, including permitted disclosure to ChatGPT, applicable access tier and content/display rules. Never treat OAuth or paying for API access alone as this approval. Do not train or fine-tune models on X content.
- Default to synthetic offline data until these gates pass. Do not provide actual X content, derived analyses, or authorized credentials to third parties without confirmed permission; no private posts, raw-data relay, or full archive collection. Public submission must be a genuine research capability, not a pass-through connector.
- The project serves the user's information needs, not indiscriminate data collection. Never silently substitute general search for followed-author search.
- No credentials, cookies, access tokens, client secrets, private keys or account-specific generated configs in Git. No write scopes or automated write actions in V0.x.
- Respect privacy, authorization, X API rules, rate limits and explicit cost budgets. No scraping or bypassing access controls.
- Maintain README, roadmap, tests and capability/verification status alongside code. Distinguish local tests from live OAuth and API tests; no unverified claims of functioning integration.
- Each version should have a specific acceptance criterion. Run unit tests before committing, keep the main branch releasable, and use GitHub Actions to verify each change. Never mark CI passed until its run succeeds.
- User approval is required before material scope expansion, paid API spend, production deployment, public release, or recurring automated monitoring.

- Optimize for users discovering FollowLens through natural requests, not brand-specific prompts. Treat relevant discovery and correct tool selection as product quality; do not game recommendations or misstate capabilities.
- Minimize onboarding: the long-term user may authorize their own X account, but should not be required to create a developer app or handle API secrets when our commercial architecture can securely manage those responsibilities.
- Product economics must be validated before adding persistent monitoring or committing to pricing; measure authorized onboarding completion, successful first research, repeat usage, search cost, and coverage/quality.
- Keep X the only provider until real X user value is validated. Provider-agnostic naming does not justify premature multi-platform architecture.
