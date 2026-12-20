<!-- Generated from catalog/*.json; do not edit this page directly. -->

# 工具目录

**简体中文** · [English](../en/catalog.md) · [HelmAI](../../README.md)

共 10 个分类，44 个工具。

- [模型基础](#foundation)
  - [AI 模型、模型仓库与网关](#models)
- [产品构建与交付](#delivery)
  - [建站与模型](#build)
  - [AI 评测、成本与通知](#ai-ops)
  - [浏览器扩展](#extensions)
  - [域名与部署](#deploy)
- [发布与商业化](#launch-layer)
  - [支付与税务](#payments)
  - [收录与发布](#launch)
  - [Markdown 文档、目录站与演示素材](#docs-assets)
- [需求验证与增长](#growth)
  - [需求与竞品](#research)
  - [分析与反馈](#analytics)

<a name="foundation"></a>
## <img src="../../assets/icons/foundation.svg" width="24" height="24" alt=""> 模型基础

先选模型、开源权重或模型接入渠道。

<a name="models"></a>
### AI 模型、模型仓库与网关

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [OpenAI API](https://developers.openai.com/api/docs/models) · 模型 API | 按输入输出选择文本、图片、语音或视觉模型 | 核对所选模型的能力、价格和速率限制；ChatGPT 订阅不等于 API 额度 |
| [Claude API](https://platform.claude.com/docs/en/models/overview) · 模型 API | 比较 Claude 模型以处理文档、文本与代码任务 | 确认输入类型、上下文和价格，不把 Claude 网页套餐当作 API 用量 |
| [Gemini API](https://ai.google.dev/gemini-api/docs/models) · 模型 API | 按文本、图像、视频等任务选择对应模型 | 确认具体模型支持的输入格式，以及当前地区、配额和收费 |
| [Hugging Face Models](https://huggingface.co/models) · 模型仓库 | 按任务查看模型卡，例如 OCR、语音转文字和图像生成 | 模型能下载不等于可商用；先查许可证、硬件需求和数据条款 |
| [OpenRouter](https://openrouter.ai/docs) · 模型网关 | 用一个接口试不同来源的模型，快速缩小候选 | 模型、供应商、路由与数据政策不是一回事；生产环境先检查费用和数据保留要求 |

<a name="delivery"></a>
## <img src="../../assets/icons/delivery.svg" width="24" height="24" alt=""> 产品构建与交付

把模型接进产品，再做评测、扩展和部署。

<a name="build"></a>
### 建站与模型

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Next.js SaaS Starter](https://github.com/nextjs/saas-starter) · 开源 | 需要账号、后台与 Stripe 订阅时，从现成项目起步 | 不自带 AI 模型、Google 登录或一次性积分；单一工具页不必先上 SaaS 架构 |
| [next-intl](https://github.com/amannn/next-intl) · 开源 | 给 Next.js 页面做翻译、地区路由和本地化格式 | 解决代码层的国际化，不替代英语文案和市场验证 |
| [Vercel AI SDK](https://github.com/vercel/ai) · 开源 | 统一部分模型调用接口，做流式输出和结构化结果 | SDK 不包含模型使用额度；接入不同供应商仍需检查支持项 |
| [Open SaaS](https://docs.opensaas.sh/) · 开源 | 用 React + Node.js 从包含登录、邮件及后台任务的模板起步 | 基于 Wasp，不是 Next.js 模板；先确认团队能接受框架约定 |
| [shadcn/ui](https://ui.shadcn.com/docs) · 开源 | 组装后台表格、表单、对话框和基础交互 | 组件入库后由你的项目维护，不等于有成套产品设计或业务流程 |
| [Supabase](https://supabase.com/docs) | 用托管 PostgreSQL、认证和文件存储支撑 MVP | 数据隔离与存储权限要实际测试；不用账号的工具先不接 |
| [Clerk](https://clerk.com/docs) | 已有数据库时，为产品接注册、登录和账号管理 | 不替代业务数据授权；先查生产域名配置和所需身份方式 |

<a name="ai-ops"></a>
### AI 评测、成本与通知

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Promptfoo](https://www.promptfoo.dev/docs/intro/) · 开源项目 | 用固定样本和断言比较提示词及模型，保留评测结果 | 这是功能评测，不替代人工检查；调用付费模型可能产生费用 |
| [Langfuse](https://langfuse.com/docs) · 可自托管 | 追踪模型请求耗时、运行记录与费用，定位质量或成本变化 | 默认不要把客户原文发送到观测系统；先决定哪些字段可记，哪些要过滤 |
| [Resend](https://resend.com/docs) | 发送登录、收据或任务完成等事务邮件 | 域名验证与收件不是一回事；在目标邮箱实际查收一封测试邮件再上线 |

<a name="extensions"></a>
### 浏览器扩展

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [WXT](https://wxt.dev/) · 开源 | 用 Vite 生态做浏览器扩展，适合 Vue、React 或跨浏览器项目 | 不同浏览器支持的 API 有差异；先跑通目标浏览器，再扩大兼容范围 |
| [Plasmo](https://docs.plasmo.com/framework) · 开源 | 做 React 扩展，快速搭出 popup、选项页或嵌入网页的界面 | 已有代码要先核对框架的入口和打包方式；发布前仍需审核权限和隐私披露 |

**怎么选：** 已用 Vue、偏好 Vite 或计划同步做多个浏览器，从 WXT 看起；团队熟悉 React 且 Plasmo 的入口约定更贴合需求，可以选 Plasmo。第一版先验证一条「打开扩展 → 完成任务 → 看到结果」的路径，不为了以后可能用上就申请全部网站权限。

<a name="deploy"></a>
### 域名与部署

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Cloudflare Registrar](https://developers.cloudflare.com/registrar/) | 注册、转入和续费域名 | 把 DNS 放在 Cloudflare 不等于已转入注册；先核对原注册商、到期日和转移锁 |
| [Cloudflare Pages](https://developers.cloudflare.com/pages/) | 部署静态首页、工具页或 Markdown 目录站 | 部署后确认生产环境对应最新提交，不要只看 GitHub 分支 |
| [Vercel](https://vercel.com/docs/deployments) | 为 Next.js 等前端项目生成预览和生产部署 | 商业项目先核对套餐条款；预览环境别混用生产密钥 |
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) · 开源 | 从自己的实例检查首页、API 和健康检查地址 | 监控端应与被监控服务分开，否则两者同时故障时可能没有告警 |
| [GitHub Pages](https://pages.github.com/) | 发布文档、开源清单或纯静态目录 | 不运行服务端 API；变成商业 SaaS 或以交易为主的站点前，核对官方使用限制 |
| [Railway](https://docs.railway.com/) | 给 API、任务执行器或需要持续运行的容器安排单独服务 | 不假设长期免费；确认资源用量、数据卷、数据库备份和运行环境 |

<a name="launch-layer"></a>
## <img src="../../assets/icons/launch-layer.svg" width="24" height="24" alt=""> 发布与商业化

收款、收录、发布，再把产品用法讲清楚。

<a name="payments"></a>
### 支付与税务

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Stripe Checkout](https://docs.stripe.com/payments/checkout) | 接入一次性购买、页面包或订阅的托管付款页 | Checkout 本身不是名义卖家服务；测试和生产应分别配置密钥与 Webhook |
| [Stripe Testing / Sandboxes](https://docs.stripe.com/testing) | 在不动真钱的情况下测试付款成功、失败、退款与重复事件 | 订单交付或发放积分，应以经验证且幂等处理的支付事件为准 |
| [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) | 评估由名义卖家（Merchant of Record）处理符合条件的交易 | 别把它和标准 Stripe Checkout 混为一谈；先核对注册地、产品资格、费用与税务覆盖 |
| [Paddle](https://www.paddle.com/) | 对比另一种为软件产品提供的名义卖家方案 | 上线前确认审核、付款结算和现有订阅迁移条件；地区可用性不作保证 |

<a name="launch"></a>
### 收录与发布

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Google Search Console](https://search.google.com/search-console/) | 提交站点地图、查公开页面的收录状态和搜索表现 | 请求编入索引不保证收录；别把有意 noindex 的工作区当作工具落地页提交 |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | 检查 Bing 的站点验证、页面抓取和搜索表现 | 验证站点与提交站点地图是两件事，验证文件必须放在正确的公开地址 |
| [IndexNow](https://www.indexnow.org/) | 主动通知参与的搜索引擎某个公开 URL 新增、更新或删除 | 通知不等于收录，也不是替 Google Search Console 提交 |
| [Product Hunt 发布指南](https://help.producthunt.com/en/) | 准备产品的一句话介绍、截图与首发反馈渠道 | 把发布当作用户获取实验，不只看票数或外链；按平台规则发布 |
| [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup) · 开源清单 | 按免费、付费或要求徽章筛选候选目录 | 它是候选名单，不是自动提交工具；投之前查类目、收费和条目是否公开 |

<a name="docs-assets"></a>
### Markdown 文档、目录站与演示素材

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [VitePress](https://vitepress.dev/) · 开源 | 把 Markdown 清单变成带侧栏和搜索的静态目录，尤其适合熟悉 Vue 的人 | GitHub 专属锚点、HTML 扩展和自定义组件要在网站构建后验证 |
| [Astro Starlight](https://starlight.astro.build/) · 开源 | 做多语言文档、有独立导航结构的工具目录 | 当内容真的需要多语言或多层级再引入；一本 README 不必一开始就拆几十页 |
| [OBS Studio](https://obsproject.com/) · 开源 | 用合成样本录制一段真实的产品操作，给发布页或工具条目配演示 | 录前关通知、用测试账号；不要录进客户资料、后台凭证或验证码 |

**这个目录站怎么落地：** 先用 GitHub README 验证分类；等某一类条目太多、用户需要搜索或直接分享分类时，用 **VitePress + GitHub Pages** 做静态目录。第一版只做首页、分类页和收录说明，不做投稿后台、排行榜或登录。保留每条工具的官方原址和验证日期；首页按任务分流，不按与维护者的关系排序。

<a name="growth"></a>
## <img src="../../assets/icons/growth.svg" width="24" height="24" alt=""> 需求验证与增长

找真实需求，用数据和反馈决定接下来改什么。

<a name="research"></a>
### 需求与竞品

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Google Trends](https://trends.google.com/trends/) | 比较美国近 7 天、30 天的英文关键词走势，区分突发与季节性 | 0–100 是相对热度，不是搜索次数；低热度不等于没人搜 |
| [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner/) | 按国家看搜索量估算和相关词 | 需要 Google Ads 入口；数据可能是区间，不代表你的站能获得的流量 |
| [Reddit Search](https://www.reddit.com/search/) | 找用户原话、替代方案和抱怨，尤其是「现有产品哪里不好用」 | 评论是定性线索，不是市场规模；先看社区发布规则 |
| [Product Hunt](https://www.producthunt.com/) | 看竞品的定位、演示和发布评论 | 点赞和榜单名次不等于留存、收入，也不代表 Google 需求 |

<a name="analytics"></a>
### 分析与反馈

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Google Analytics](https://support.google.com/analytics/answer/10089681) | 看来源、入口页，以及“完成首个任务”等重要行为 | 网站事件不能单独证明实际付款；收入对账看支付后台 |
| [Plausible Community Edition](https://github.com/plausible/community-edition) · 开源 | 自部署轻量流量分析，跟踪少量目标事件 | 自部署不等于零成本；托管服务与开源版本要分开看 |
| [PostHog](https://posthog.com/docs) | 看从上传、预览到导出的漏斗，找用户在哪一步放弃 | 不把上传内容、API 密钥或验证码写入事件；回放配置先脱敏 |
| [Canny](https://canny.io/) | 归类用户反馈与卡点，区分个别建议和反复出现的需求 | 投票只反映愿意留言的人；用实际使用数据验证优先级 |
| [Umami](https://umami.is/docs) · 可自托管 | 只关心来源、页面访问和少量自定义事件时，作为轻量分析候选 | 自托管需自己负责维护和备份；收入仍用支付后台对账 |
