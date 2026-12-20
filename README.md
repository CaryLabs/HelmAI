# HelmAI｜AI 产品出海工具箱

> **HelmAI 是一份面向独立开发者和小团队的 AI 产品出海工具目录。** 从验证海外需求、搭建产品到上线、收款和获客，按当前要解决的任务找工具，而不是从一长串应用里猜该用哪个。

*An open toolkit for indie builders launching AI products globally.*

- **41 个工具，9 类任务**：覆盖需求研究、产品搭建、部署、收款、收录与发布、分析、AI 评测、浏览器扩展和文档。
- **不只列链接**：每个条目都说明适用场景和关键限制，并直达官方入口。
- **4 条实战流程**：从一页需求验证到模型评测、测试付款、发布后排查，附可核对的验收点。

这里不做付费排名，不默认推荐维护者自己的产品。收录范围包括开源项目与商业服务；新增工具和纠错都欢迎通过 Issue 或 Pull Request 提交。

## 快速入口

| 你现在要做什么 | 从这里开始 |
| --- | --- |
| 验证某个英文关键词是不是有人搜 | [需求与竞品](#research) |
| 做落地页、补多语言，或给产品接入模型 | [建站与模型](#build) |
| 买域名，把预览和生产环境分开 | [域名与部署](#deploy) |
| 用测试卡走通付款，弄清谁处理间接税 | [支付与税务](#payments) |
| 提交给搜索引擎，或第一次对外发布 | [收录与发布](#launch) |
| 区分浏览量、成功使用与真实付款 | [分析与反馈](#analytics) |
| 对比模型效果、每次成功成本与通知送达 | [AI 评测、成本与通知](#ai-ops) |
| 做 Chrome / Firefox 扩展 | [浏览器扩展](#extensions) |
| 把 Markdown 变成独立目录站，或录制产品演示 | [文档、目录站与演示素材](#docs-assets) |
| 想直接照着做一次 | [四条实战流程](#playbooks) |

**第一次上线只用五样：** Google Trends 看需求方向 → Cloudflare Pages 或 Vercel 部署一个页面 → Stripe Checkout 的测试环境跑通付款（需要收款才接）→ Search Console 查 Google 收录 → 选一个分析工具跟踪最重要的操作。不必把整个清单装一遍。

## 不知道选哪个？先看这张表

| 如果你的产品是… | 优先组合 | 先别上 | 第一个验收点 |
| --- | --- | --- | --- |
| 图片压缩、合并、简单格式转换 | Cloudflare Pages 或 Vercel + 浏览器本地处理 + 一个导出事件 | 登录、积分、上传存储 | 手机上能选文件、完成操作、打开导出的文件 |
| 按页收费的 AI OCR、按张收费的图片生成 | 独立工具页 + 一个模型 + 托管结账 + 服务端发放额度 | 多模型切换、复杂会员、全年付费 | 测试卡付款后增加正确额度；同一支付事件重放不多发 |
| 团队协作型订阅产品 | SaaS Starter 或已有框架 + Checkout + 客户账单门户 | 在核心使用场景未验证前做三档以上套餐 | 新用户能从首个任务走到付款、管理订阅和取消 |
| 还在找英文需求 | Trends + Keyword Planner + 手工观察美国英文搜索结果 | 后台、付费刊登、批量搭站 | 写清谁在什么情况下做什么，以及现有工具少了哪一步 |

**另外三个常见取舍：**

- **Next.js SaaS Starter / Open SaaS：** 已确定用 Next.js，就从前者看起；更需要挂后台任务、邮件和认证，且愿意采用 Wasp 的约定，再考虑后者。先运行一个样例流程，不只对比功能表。
- **Supabase / Clerk：** 同时需要数据库、文件存储与会话，先看 Supabase；已有数据库，只缺注册、登录与账号管理，先看 Clerk。一般先选一个身份系统，别一开始两套都接。
- **Pages / Vercel / Railway：** 纯静态目录用 GitHub Pages 或 Cloudflare Pages；依赖 Next.js 的 Web 请求使用其兼容托管；长时间运行的队列消费或转换任务，单独考虑 Railway 等可运行后台服务的平台，再查资源上限和账单。

**两个容易选错的地方：**

- **买域名 ≠ 部署网站。** 续费看注册商；解析看 DNS 服务商；线上内容看生产部署和它的提交。收到错误页面时，先记录域名、实际请求路径、期望分支与已部署提交，再决定要不要查缓存。
- **标准支付 ≠ 名义卖家（MoR）。** 标准支付方案适合愿意自己管理品牌结账、退款政策及适用税务义务的团队；MoR 适合希望把符合条件的交易与间接税交给提供方的团队。先核对商户注册地、产品类别、结算与退款条件，再比费率。见 [Stripe Checkout](https://docs.stripe.com/payments/checkout)、[Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) 与 [Paddle](https://www.paddle.com/)。

<a id="playbooks"></a>
## 四条可以直接照着跑的流程

### A. 从一个美国英文关键词做到一页验证

**示例：** `convert handwritten notes to Word`。它只是演示用例，不代表已验证有增长或值得做。

1. 美国、英文、近 7 天和 30 天分开记。用一两个同量级词做 Trends 对照；另记 Keyword Planner 的区间和统计口径，别把指数换算成月搜索量。
2. 手工看美国英文结果前 10 条，区分在线工具、教程、下载软件和品牌页。打开两家最像的竞品，记录能否免注册试用、输入格式、导出方式。把“选几页并保留原顺序”这样的缺口写成可测任务。
3. 只做一个公开内页：一组可试的合成样本、一个核心按钮、一个明确的导出物。别把教程、首页和工作区都做成同一个关键词的页面。
4. 找 5 位近期真处理过类似文件的人。观察谁会开始、完成、主动下载，而不是问“这个好不好”。5 人用于发现障碍，不用于估算市场规模。

**交付与判断：** 一张表记录 `关键词｜地区｜时间窗｜数据来源｜两家竞品｜缺口｜验证结果`。趋势没有可靠数据就填「未知」；有人点击但没人完成，先排查流程，不能直接说需求不存在。

### B. 模型选型：先比能用的结果，再比标价

1. 用脱敏或合成样本建立一套固定用例，例如清晰笔记、潦草字和低光扫描。写下哪些字段一定不能错，例如日期、金额或页序。
2. 让两款候选模型跑同一批样本；固定输入、输出格式、超时与重试次数，分别保存首次成功率、可用输出率、耗时和账单成本。
3. 比 **每份可用结果成本 = 总模型费用（含重试） ÷ 可用结果数**；可用数为 0 时标「无可用结果」，不填 0 元。模型更便宜但让用户逐页纠错，不一定更划算。
4. 把模型名、版本、样本集和验收规则记在项目里。以后换模型或提示词，用同一批样本重跑。

**验收：** 能解释为什么选 A 而不是 B；知道哪类场景失败、失败后给用户显示什么，以及是否需要限制文件大小。没验证数据留存和区域要求之前，不用真实客户样本。

### C. 上线与收款：用一个真实用户路径验收

- **检查发布：** 确认生产域名、HTTPS、部署提交、环境变量和回滚入口；公开页能正常访问，测试站不被误收录。别公开密钥、回调签名或真实测试文件。
- **跑测试订单：** 成功、取消、失败、退款各一笔。再用支付后台的官方功能重放同一事件，确认不会重复发放额度。付款成功页本身不是发放凭证。
- **检查交付：** 测试「上传 → 处理 → 导出」一条完整路径；手机端打开生成文件，核对内容而不只看页面提示。模拟失败时，用户应该看到可理解的重试或退款路径。
- **生产前对照：** 查看正式定价、税务说明、退款入口和客服渠道。把测试与生产的环境、事件和商品 ID 分开记录。

**验收：** 能复现一笔测试订单，核对支付事件与交付状态一一对应；出现重复事件时只交付一次。未做的检查写「未测试」，不要用“应该没问题”代替。

### D. 获客：发布后量三件事，再决定做什么

| 看到的现象 | 去哪里核对 | 下一步 |
| --- | --- | --- |
| 搜索没展示 | Search Console / Bing 的网址检查、状态码、robots 与 canonical | 确认提交的是公开工具页，不是 workspace；允许索引也不等于已被收录 |
| 有展示，几乎没人点 | Search Console 的词和页面，手工看同一个查询结果 | 先改标题与任务匹配，不优先再铺十条外链 |
| 有访问，不点击上传或开始 | 分析工具的落地页与首个操作 | 让首屏直接给样例和核心操作；用同一版本和同类来源对比 |
| 很多人开始，导出少 | 漏斗与失败原因，不记录上传原文 | 先查文件兼容、等待时间和无法打开的导出物 |
| 有导出，付款少 | 对照支付后台与分析事件 | 先核对支付链路、定价与适用人群，别把点击支付算作收入 |

**最小埋点：** `tool_started`、`result_succeeded`、`export_completed`、`purchase_confirmed`。事件属性只记工具、输入格式、来源和错误类型等必要信息；不要记录文件名、上传内容、邮箱或密钥。服务端支付记录用来对账。发布平台与相关目录优先看引荐访问和实际试用，不把是否得到一条链接当成唯一结果。

<a id="research"></a>
## 01 · 需求与竞品

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Google Trends](https://trends.google.com/trends/) | 比较美国近 7 天、30 天的英文关键词走势，区分突发与季节性 | 0–100 是相对热度，不是搜索次数；低热度不等于没人搜 |
| [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner/) | 按国家看搜索量估算和相关词 | 需要 Google Ads 入口；数据可能是区间，不代表你的站能获得的流量 |
| [Reddit Search](https://www.reddit.com/search/) | 找用户原话、替代方案和抱怨，尤其是「现有产品哪里不好用」 | 评论是定性线索，不是市场规模；先看社区发布规则 |
| [Product Hunt](https://www.producthunt.com/) | 看竞品的定位、演示和发布评论 | 点赞和榜单名次不等于留存、收入，也不代表 Google 需求 |

<a id="build"></a>
## 02 · 建站与模型

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Next.js SaaS Starter](https://github.com/nextjs/saas-starter) · 开源 | 需要账号、后台与 Stripe 订阅时，从现成项目起步 | 不自带 AI 模型、Google 登录或一次性积分；单一工具页不必先上 SaaS 架构 |
| [next-intl](https://github.com/amannn/next-intl) · 开源 | 给 Next.js 页面做翻译、地区路由和本地化格式 | 解决代码层的国际化，不替代英语文案和市场验证 |
| [Vercel AI SDK](https://github.com/vercel/ai) · 开源 | 统一部分模型调用接口，做流式输出和结构化结果 | SDK 不包含模型使用额度；接入不同供应商仍需检查支持项 |
| [Hugging Face Models](https://huggingface.co/models) | 按任务查看模型卡，例如 OCR、语音转文字和图像生成 | 模型能下载不等于可商用；先查许可证、硬件需求和数据条款 |
| [Open SaaS](https://docs.opensaas.sh/) · 开源 | 用 React + Node.js 从包含登录、邮件及后台任务的模板起步 | 基于 Wasp，不是 Next.js 模板；先确认团队能接受框架约定 |
| [shadcn/ui](https://ui.shadcn.com/docs) · 开源 | 组装后台表格、表单、对话框和基础交互 | 组件入库后由你的项目维护，不等于有成套产品设计或业务流程 |
| [Supabase](https://supabase.com/docs) | 用托管 PostgreSQL、认证和文件存储支撑 MVP | 数据隔离与存储权限要实际测试；不用账号的工具先不接 |
| [Clerk](https://clerk.com/docs) | 已有数据库时，为产品接注册、登录和账号管理 | 不替代业务数据授权；先查生产域名配置和所需身份方式 |

<a id="deploy"></a>
## 03 · 域名与部署

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Cloudflare Registrar](https://developers.cloudflare.com/registrar/) | 注册、转入和续费域名 | 把 DNS 放在 Cloudflare 不等于已转入注册；先核对原注册商、到期日和转移锁 |
| [Cloudflare Pages](https://developers.cloudflare.com/pages/) | 部署静态首页、工具页或 Markdown 目录站 | 部署后确认生产环境对应最新提交，不要只看 GitHub 分支 |
| [Vercel](https://vercel.com/docs/deployments) | 为 Next.js 等前端项目生成预览和生产部署 | 商业项目先核对套餐条款；预览环境别混用生产密钥 |
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) · 开源 | 从自己的实例检查首页、API 和健康检查地址 | 监控端应与被监控服务分开，否则两者同时故障时可能没有告警 |
| [GitHub Pages](https://pages.github.com/) | 发布文档、开源清单或纯静态目录 | 不运行服务端 API；变成商业 SaaS 或以交易为主的站点前，核对官方使用限制 |
| [Railway](https://docs.railway.com/) | 给 API、任务执行器或需要持续运行的容器安排单独服务 | 不假设长期免费；确认资源用量、数据卷、数据库备份和运行环境 |

<a id="payments"></a>
## 04 · 支付与税务

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Stripe Checkout](https://docs.stripe.com/payments/checkout) | 接入一次性购买、页面包或订阅的托管付款页 | Checkout 本身不是名义卖家服务；测试和生产应分别配置密钥与 Webhook |
| [Stripe Testing / Sandboxes](https://docs.stripe.com/testing) | 在不动真钱的情况下测试付款成功、失败、退款与重复事件 | 订单交付或发放积分，应以经验证且幂等处理的支付事件为准 |
| [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) | 评估由名义卖家（Merchant of Record）处理符合条件的交易 | 别把它和标准 Stripe Checkout 混为一谈；先核对注册地、产品资格、费用与税务覆盖 |
| [Paddle](https://www.paddle.com/) | 对比另一种为软件产品提供的名义卖家方案 | 上线前确认审核、付款结算和现有订阅迁移条件；地区可用性不作保证 |

<a id="launch"></a>
## 05 · 收录与发布

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Google Search Console](https://search.google.com/search-console/) | 提交站点地图、查公开页面的收录状态和搜索表现 | 请求编入索引不保证收录；别把有意 noindex 的工作区当作工具落地页提交 |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | 检查 Bing 的站点验证、页面抓取和搜索表现 | 验证站点与提交站点地图是两件事，验证文件必须放在正确的公开地址 |
| [IndexNow](https://www.indexnow.org/) | 主动通知参与的搜索引擎某个公开 URL 新增、更新或删除 | 通知不等于收录，也不是替 Google Search Console 提交 |
| [Product Hunt 发布指南](https://help.producthunt.com/en/) | 准备产品的一句话介绍、截图与首发反馈渠道 | 把发布当作用户获取实验，不只看票数或外链；按平台规则发布 |
| [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup) · 开源清单 | 按免费、付费或要求徽章筛选候选目录 | 它是候选名单，不是自动提交工具；投之前查类目、收费和条目是否公开 |

<a id="analytics"></a>
## 06 · 分析与反馈

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Google Analytics](https://support.google.com/analytics/answer/10089681) | 看来源、入口页，以及“完成首个任务”等重要行为 | 网站事件不能单独证明实际付款；收入对账看支付后台 |
| [Plausible Community Edition](https://github.com/plausible/community-edition) · 开源 | 自部署轻量流量分析，跟踪少量目标事件 | 自部署不等于零成本；托管服务与开源版本要分开看 |
| [PostHog](https://posthog.com/docs) | 看从上传、预览到导出的漏斗，找用户在哪一步放弃 | 不把上传内容、API 密钥或验证码写入事件；回放配置先脱敏 |
| [Canny](https://canny.io/) | 归类用户反馈与卡点，区分个别建议和反复出现的需求 | 投票只反映愿意留言的人；用实际使用数据验证优先级 |
| [Umami](https://umami.is/docs) · 可自托管 | 只关心来源、页面访问和少量自定义事件时，作为轻量分析候选 | 自托管需自己负责维护和备份；收入仍用支付后台对账 |

<a id="ai-ops"></a>
## 07 · AI 评测、成本与通知

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [Promptfoo](https://www.promptfoo.dev/docs/intro/) · 开源项目 | 用固定样本和断言比较提示词及模型，保留评测结果 | 这是功能评测，不替代人工检查；调用付费模型可能产生费用 |
| [Langfuse](https://langfuse.com/docs) · 可自托管 | 追踪模型请求耗时、运行记录与费用，定位质量或成本变化 | 默认不要把客户原文发送到观测系统；先决定哪些字段可记，哪些要过滤 |
| [OpenRouter](https://openrouter.ai/docs) | 用一个接口试不同来源的模型，快速缩小候选 | 模型、供应商、路由与数据政策不是一回事；生产环境先检查费用和数据保留要求 |
| [Resend](https://resend.com/docs) | 发送登录、收据或任务完成等事务邮件 | 域名验证与收件不是一回事；在目标邮箱实际查收一封测试邮件再上线 |

<a id="extensions"></a>
## 08 · 浏览器扩展

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [WXT](https://wxt.dev/) · 开源 | 用 Vite 生态做浏览器扩展，适合 Vue、React 或跨浏览器项目 | 不同浏览器支持的 API 有差异；先跑通目标浏览器，再扩大兼容范围 |
| [Plasmo](https://docs.plasmo.com/framework) · 开源 | 做 React 扩展，快速搭出 popup、选项页或嵌入网页的界面 | 已有代码要先核对框架的入口和打包方式；发布前仍需审核权限和隐私披露 |

**怎么选：** 已用 Vue、偏好 Vite 或计划同步做多个浏览器，从 WXT 看起；团队熟悉 React 且 Plasmo 的入口约定更贴合需求，可以选 Plasmo。第一版先验证一条「打开扩展 → 完成任务 → 看到结果」的路径，不为了以后可能用上就申请全部网站权限。

<a id="docs-assets"></a>
## 09 · Markdown 文档、目录站与演示素材

| 工具 | 适合做什么 | 使用边界 |
| --- | --- | --- |
| [VitePress](https://vitepress.dev/) · 开源 | 把 Markdown 清单变成带侧栏和搜索的静态目录，尤其适合熟悉 Vue 的人 | GitHub 专属锚点、HTML 扩展和自定义组件要在网站构建后验证 |
| [Astro Starlight](https://starlight.astro.build/) · 开源 | 做多语言文档、有独立导航结构的工具目录 | 当内容真的需要多语言或多层级再引入；一本 README 不必一开始就拆几十页 |
| [OBS Studio](https://obsproject.com/) · 开源 | 用合成样本录制一段真实的产品操作，给发布页或工具条目配演示 | 录前关通知、用测试账号；不要录进客户资料、后台凭证或验证码 |

**这个目录站怎么落地：** 先用 GitHub README 验证分类；等某一类条目太多、用户需要搜索或直接分享分类时，用 **VitePress + GitHub Pages** 做静态目录。第一版只做首页、分类页和收录说明，不做投稿后台、排行榜或登录。保留每条工具的官方原址和验证日期；首页按任务分流，不按与维护者的关系排序。

## Project Case Studies

### Threadkeep: From Handwritten Scans to Editable Word

[Threadkeep](https://threadkp.com/) turns handwritten notes, letters, and scanned PDFs into editable text. Users can select pages, compare flagged words with the original handwriting, and export to Word or TXT.

**Try this acceptance test:** Use a three-page synthetic handwritten PDF and select only pages 1 and 3. Export to Word. Check that both pages are in the expected order, page 2 is absent, and uncertain words can be reviewed against the original. Record transcription errors, time spent correcting them, and processing cost per page.

## 收录与维护规则

- **入选理由写任务，不写宣传语。** 能说明具体用途、给出官方链接，并指出至少一个适用边界，才收录。
- **一个条目一个主要用途。** 同一品牌可以有不同产品，但不为相同入口重复建条目。不按赞助、关联关系或投放金额排序。
- **透明标注。** 自家产品必须与其他工具走同一套标准，若以后收录，要在条目旁标明关系。不用重定向或联盟链接冒充官网链接。
- **修正优先于扩张。** 官方改价、项目归档、入口失效时，更新或移除条目。账号、地区或权限要求不能核实，就写「未验证」。
- **提交格式。** 建议通过 PR 提供：工具名｜官方链接｜分类｜适用任务｜关键限制｜是否与提交人有关。请勿提交仅用于增加外链的条目。

## 可复用的条目模板

提交候选工具时复制这一行。没有完成核对的字段写「未知」，不猜测。

| 工具名 / 官方 URL | 分类 | 适用任务 | 免费与付费边界 | 商用、地区或数据限制 | 验证状态 / 日期 | 关联披露 |
| --- | --- | --- | --- | --- | --- | --- |
| 待填写 | 待填写 | 一句具体动作 | 待核对官方页面 | 未知 | 官方文档 / 页面可达 / 实际试用，三选一并注明日期 | 无 / 维护者参与 |

维护时区分「查到官方文档」「能打开入口」「实际跑通」。只做过第一项，不写成实测。条目失效时，优先补官方替代入口或注明停止维护，不盲目保留旧链接。

## 参考的开源目录

- [indie-hacker-tools](https://github.com/weijunext/indie-hacker-tools)：参考独立开发者常用的框架、登录、托管、扩展、文档和录屏分类。新增条目指向各自官方入口；不沿用原清单的免费额度、地区可用性或赞助排序。这里另外保留面向 AI 产品的需求验证、模型评测和交付验收流程。
- [Awesome](https://github.com/sindresorhus/awesome)：参考短描述、主题分类与清单维护规则。
- [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted)：参考类别导航和条目元信息，不挪用其清单内容。
- [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup)：参考按实际决策条件筛选，而不是把链接全部堆在一页。

_目录更新：2026-12-21，参考 indie-hacker-tools 补齐独立开发者技术栈。文档不是税务或法律建议；支付和数据合规看各服务的最新官方说明。_

## 许可证

本仓库原创内容采用 [MIT 许可证](LICENSE)。目录收录的第三方项目与商业服务继续遵循各自的许可证或使用条款。
