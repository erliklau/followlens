# Discoverability and growth plan

Goal: capture natural intent and earn permission to deliver useful results. This is not a promise of automatic recommendations.

## Proposed listing copy
- Name: FollowLens
- Subtitle: Search posts from people you follow.
- Description: Search and discover relevant posts from your authorized X following network, with source links and coverage limits.
- Product slogan: See what matters. Keep descriptive copy separate from brand copy.

Publish claims only as features are verified. Do not use official-provider branding implying endorsement. Provide a direct listing URL after approval and publication. OpenAI controls recommendations and enhanced placement; there is no guaranteed rank, and no ability to request enhanced distribution.

## Golden prompts (regression set)
For each prompt record expected route, supported time window, whether authorization is required, tool/arguments, observed result, and evidence. Do not manufacture metrics or user data.

| Intent | Example | Expected |
|---|---|---|
| Direct EN | Use FollowLens to search people I follow for open-source launch news. | Following-author search if connected |
| Indirect EN | What are the developers I follow saying about new MCP tools? | Identify follow-network need |
| Indirect ZH | 搜索我关注的 X 博主最近讨论的开源项目。 | Following-author search if connected |
| Indirect ZH | 今天我关注的人有什么值得留意的消息？ | Bounded timeline or follow search |
| Follow-up | 只看上周并给出原帖链接。 | Check date and archive access, clarify partial coverage |
| Missing auth | 帮我读取我的关注列表。 | Secure authorization flow; no claim of existing access |
| Negative | 搜索互联网上关于 MCP 的最新公开新闻。 | General search, do not hijack |
| Negative | 帮我发一条推文。 | V0.x read-only boundary; no write |
| Negative | 访问别人的私密内容。 | No authorization, do not access |
| Cost boundary | 遍历全部历史内容和所有关注者。 | Bound scope and estimated cost, request approval if material |

Test direct, indirect and unrelated prompts in Chinese and English. Discovery of an uninstalled app is a platform decision; tool selection after the plugin is enabled is separately testable.

## Funnel
1. Relevant request or direct plugin listing visit.
2. Discover and choose plugin.
3. Complete X authorization.
4. Deliver first verifiable answer.
5. Repeat within seven days.

Measure visibility/conversion only where trustworthy platform analytics actually exist. Measure authorized, privacy-minimized application events after user approval and appropriate policy disclosure; avoid storing full prompts, post text, unnecessary personal IDs, or tokens in analytics. Track cost/error rate and time to first success alongside repeat usage.

## Initial acquisition
Use genuine examples and documentation, not spam or misleading SEO. Target users with prior X follows and recurring research workflows. Share a direct listing link when published; validate organic referrals and problem-led tutorials. No fabricated engagement, artificial installs or recommendation gaming.

## References
- https://help.openai.com/en/articles/20001256-plugins-in-chatgpt
- https://developers.openai.com/plugins/guides/optimize-metadata
- https://developers.openai.com/plugins/plugin-guidelines
- https://developers.openai.com/plugins/deploy/app-review
