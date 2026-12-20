# HelmAI｜AI 产品出海工具箱

**简体中文** · [English](README.en.md)

给独立开发者和小团队的 AI 产品出海工具目录。每个条目列出适用场景、限制与官方入口。

**[完整目录](docs/zh/catalog.md)** · [实战手册](docs/zh/playbooks.md#playbooks)

![目录中的 11 个产品图标，包括 OpenAI、Claude、Gemini、Vercel、Cloudflare、Stripe 和 Paddle](assets/overview/product-map.svg)

<!-- layers:start -->

## AI 模型与模型服务

<img src="assets/products/openai.png" width="20" height="20" alt=""> [OpenAI API](https://developers.openai.com/api/docs/models) · <img src="assets/products/claude.png" width="20" height="20" alt=""> [Claude API](https://platform.claude.com/docs/en/models/overview) · <img src="assets/products/gemini.png" width="20" height="20" alt=""> [Gemini API](https://ai.google.dev/gemini-api/docs/models) · <img src="assets/products/hugging-face.png" width="20" height="20" alt=""> [Hugging Face Models](https://huggingface.co/models) · <img src="assets/products/openrouter.png" width="20" height="20" alt=""> [OpenRouter](https://openrouter.ai/docs)

## 按层浏览

| 层级 | 这一层解决什么 |
| --- | --- |
| [模型基础](docs/zh/catalog.md#foundation) | 先选模型、开源权重或模型接入渠道。 |
| [产品构建与交付](docs/zh/catalog.md#delivery) | 把模型接进产品，再做评测、扩展和部署。 |
| [发布与商业化](docs/zh/catalog.md#launch-layer) | 收款、收录、发布，再把产品用法讲清楚。 |
| [需求验证与增长](docs/zh/catalog.md#growth) | 找真实需求，用数据和反馈决定接下来改什么。 |

<!-- layers:end -->

## 从当前任务开始

| 我需要… | 去哪里 |
| --- | --- |
| 选模型、模型仓库或统一接入渠道 | [AI 模型、模型仓库与网关](docs/zh/tools/models.md) |
| 验证某个英文关键词是不是有人搜 | [需求与竞品](docs/zh/tools/research.md) |
| 做落地页、补多语言，或给产品接入模型 | [建站与模型](docs/zh/tools/build.md) |
| 买域名，把预览和生产环境分开 | [域名与部署](docs/zh/tools/deploy.md) |
| 用测试卡走通付款，弄清谁处理间接税 | [支付与税务](docs/zh/tools/payments.md) |
| 提交给搜索引擎，或第一次对外发布 | [收录与发布](docs/zh/tools/launch.md) |
| 区分浏览量、成功使用与真实付款 | [分析与反馈](docs/zh/tools/analytics.md) |
| 对比模型效果、每次成功成本与通知送达 | [AI 评测、成本与通知](docs/zh/tools/ai-ops.md) |
| 做 Chrome / Firefox 扩展 | [浏览器扩展](docs/zh/tools/extensions.md) |
| 把 Markdown 变成独立目录站，或录制产品演示 | [文档、目录站与演示素材](docs/zh/tools/docs-assets.md) |
| 想直接照着做一次 | [四条实战流程](docs/zh/playbooks.md#playbooks) |

## 参与贡献

新增或更正条目时，编辑一份分类 JSON，运行生成与校验，再提交 PR。[查看贡献指南](CONTRIBUTING.md)。

## 参考的开源目录

- [Somi AI Awesome AI Tools](https://github.com/Somi-AI/awesome-ai-tools)：参考其类别导航与图标辨识度；工具名旁展示对应产品的图标。
- [indie-hacker-tools](https://github.com/weijunext/indie-hacker-tools)：参考独立开发者常用的框架、登录、托管、扩展、文档和录屏分类。新增条目指向各自官方入口；不沿用原清单的免费额度、地区可用性或赞助排序。这里另外保留面向 AI 产品的需求验证、模型评测和交付验收流程。
- [Awesome](https://github.com/sindresorhus/awesome)：参考短描述、主题分类与清单维护规则。
- [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted)：参考类别导航和条目元信息，不挪用其清单内容。
- [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup)：参考按实际决策条件筛选，而不是把链接全部堆在一页。

_目录更新：2026-12-21，参考 indie-hacker-tools 补齐独立开发者技术栈。文档不是税务或法律建议；支付和数据合规看各服务的最新官方说明。_

## 许可证

本仓库原创内容采用 [MIT 许可证](LICENSE)。第三方产品图标仅用于识别，各自权利归原持有人，不包含在本仓库 MIT 授权内。
