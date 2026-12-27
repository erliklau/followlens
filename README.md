# FollowLens V0.1.0

个人 X 关注网络检索插件的最小实现。**开发预览；不是已授权、已安装或经线上验证的插件。** 不需要自建服务器；优先复用 X 官方 MCP。

## 最短验证路径（不必运行本项目的代码）
1. 在网页端打开 https://chatgpt.com/plugins ，检查是否有“Add custom MCP server / 添加自定义 MCP 服务器”，或“Add ZIP file”。
2. 在 https://console.x.com/ 创建 X 开发者应用；OAuth 2.0 选择公共客户端（Native App），开启只读权限。仅在页面明确提供 ChatGPT 实际 OAuth 回调 URL 后，将其精确登记在 X 控制台。不要猜测回调地址。填写真实的用途说明：仅为授权用户查询关注网络与公开帖子。
3. 配置连接名称 FollowLens，MCP URL 为 https://api.x.com/mcp?read_only=true ，认证 OAuth 2.0，使用已注册的公开 Client ID；不提交账号密码、API Secret 或 access token 到对话。
4. 若支持选择授权范围，选择 tweet.read / users.read / follows.read；bookmark.read 仅在需要收藏查询时启用。offline.access 仅在确需长期授权并同意时添加。
5. 完成 X 账号授权并检查连接显示的工具。发现不支持关注列表时，不得把全站搜索冒充关注网络。
6. 确认 X API 余额、费用、查询范围，并得到付费读取批准后，再验证当前账号、关注列表与小样本帖子检索。没有必要立即充值，也不要开启自动充值。

## 可选：构建个人插件 ZIP

本源码包包含 portable manifest、技能和配置生成器。**本源码压缩包不是可直接导入且可运行的插件 ZIP**。只有在拥有实际的 OAuth Client ID 后，生成器才会生成包含 mcp.json 的插件包。实际导入和 OAuth 支持仍取决于账户功能及注册回调 URL。

```sh
python -m unittest -v
python build.py --client-id ACTUAL_PUBLIC_CLIENT_ID --output followlens-0.1.0.zip
```

默认只请求 tweet.read / users.read / follows.read，关闭默认额外范围。收藏查询可通过 --bookmarks 显式申请 bookmark.read；如确实需要持久连接，可以用 --persistent 显式申请 offline.access。生成器采用公开客户端方案，未测试 confidential client。切勿将密钥放进生成的 ZIP 或提交到版本控制。

## 验收清单
- [x] 初始 GitHub CI 成功（[Run #1](https://github.com/erliklau/followlens/actions/runs/52132540173)；6 项单元测试通过，不代表真实 X 接入成功）
- [ ] ChatGPT Plus 实际页面支持所需的自定义 MCP / 导入功能
- [ ] X OAuth 2.0 公共客户端及实际回调 URL 注册
- [ ] 授权后服务可成功初始化且列出工具（无写入工具）
- [ ] 验证当前用户与指定账户一致
- [ ] 获取关注列表（核查分页、权限和覆盖范围）
- [ ] 小规模关注作者检索（原帖链接、日期、作者、覆盖范围）
- [ ] 费用与限流检查：遇预算或权限问题停止
- [ ] 实际账户验收通过后，才宣布 V0.1 可用

## 依据
- X 官方 MCP: https://docs.x.com/tools/mcp
- X API 价格: https://docs.x.com/x-api/getting-started/pricing
- X 认证: https://docs.x.com/fundamentals/authentication/overview
- ChatGPT MCP 接入: https://developers.openai.com/api/docs/guides/custom-mcp-server
- 插件打包: https://developers.openai.com/plugins/build/plugins
- 账号可用性: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt

## 不在本版本
没有新增数据库、独立后端、支付、订阅、后台自动扫描、发布动作或公开市场提交。真实账户与在线集成效果尚未验证。若官方 MCP 不具备关注列表或成本控制能力，再评估必要的代理层。

## 产品及工程规划

见 [产品策略](docs/product.md)、[版本路线](docs/roadmap.md)、[发现及验证](docs/discovery.md) 与 [实际接入验收记录](docs/verification.md)。
