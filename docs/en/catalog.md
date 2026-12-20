<!-- Generated from catalog/*.json; do not edit this page directly. -->

# Tool Directory

[简体中文](../zh/catalog.md) · **English** · [HelmAI](../../README.en.md)

44 tools in 10 categories.

- [Model Foundations](#foundation)
  - [AI Models, Hubs, and Gateways](#models)
- [Build and Deliver](#delivery)
  - [Building and models](#build)
  - [AI operations](#ai-ops)
  - [Browser extensions](#extensions)
  - [Domains and deployment](#deploy)
- [Launch and Monetize](#launch-layer)
  - [Payments and tax](#payments)
  - [Search indexing and launch](#launch)
  - [Documentation and launch assets](#docs-assets)
- [Research and Growth](#growth)
  - [Research and competitors](#research)
  - [Analytics and feedback](#analytics)

<a name="foundation"></a>
## <img src="../../assets/icons/foundation.svg" width="24" height="24" alt=""> Model Foundations

Choose a model, open weights, or a way to access models.

<a name="models"></a>
### AI Models, Hubs, and Gateways

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [OpenAI API](https://developers.openai.com/api/docs/models) · Model API | Select models for text, vision, image generation, or audio | Check the model’s capabilities, pricing, and rate limits; a ChatGPT subscription does not include API credits |
| [Claude API](https://platform.claude.com/docs/en/models/overview) · Model API | Compare Claude models for documents, text, and coding tasks | Check supported inputs, context, and pricing; web subscriptions and API usage are separate |
| [Gemini API](https://ai.google.dev/gemini-api/docs/models) · Model API | Pick a model for text, image, or video inputs | Check supported inputs, availability, quotas, and pricing for that model |
| [Hugging Face Models](https://huggingface.co/models) · Model hub | Compare model cards for OCR, audio, or image generation | Read each license, model requirements, and data terms |
| [OpenRouter](https://openrouter.ai/docs) · Model gateway | Try models from different providers through one API | Models, routing, and provider retention terms differ |

<a name="delivery"></a>
## <img src="../../assets/icons/delivery.svg" width="24" height="24" alt=""> Build and Deliver

Integrate the model, test it, and ship the app or extension.

<a name="build"></a>
### Building and models

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Next.js SaaS Starter](https://github.com/nextjs/saas-starter) | Start with accounts, a dashboard, and Stripe subscriptions | It does not give you Google login, a model integration, or one-off credits by default |
| [next-intl](https://github.com/amannn/next-intl) | Localize Next.js routes, messages, and regional formats | It does not validate English copy or market demand |
| [Vercel AI SDK](https://github.com/vercel/ai) | Add streaming and structured model outputs with a common interface | Model usage is billed separately; providers differ |
| [Open SaaS](https://docs.opensaas.sh/) | Start a React and Node.js app with auth, email, and background jobs | It uses Wasp; it is not a Next.js starter |
| [shadcn/ui](https://ui.shadcn.com/docs) | Build forms, dialogs, and tables from reusable components | You maintain the added components and the product interactions |
| [Supabase](https://supabase.com/docs) | Combine managed PostgreSQL, authentication, and file storage | Test account and storage isolation; skip it when no account is needed |
| [Clerk](https://clerk.com/docs) | Add signup, login, and account management to an existing app | It does not replace your app's authorization rules |

<a name="ai-ops"></a>
### AI operations

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Promptfoo](https://www.promptfoo.dev/docs/intro/) | Compare prompts and models against fixed functional tests | Automated checks do not replace manual review; model calls can cost money |
| [Langfuse](https://langfuse.com/docs) | Trace model latency, output quality, and cost | Filter sensitive data before sending observability events |
| [Resend](https://resend.com/docs) | Send receipts, sign-in messages, or task completion notices | Verify actual arrival in a test inbox, not just domain verification |

<a name="extensions"></a>
### Browser extensions

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [WXT](https://wxt.dev/) | Build extensions with Vite, including Vue or React projects | Extension APIs differ by browser; test the first target before expanding |
| [Plasmo](https://docs.plasmo.com/framework) | Build React extension popups, options, and in-page UI | Verify entry points and packaging; review permissions and disclosures before release |

For the first release, verify a single task from opening the extension to seeing the result. Request only the website permissions that task needs.

<a name="deploy"></a>
### Domains and deployment

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Cloudflare Registrar](https://developers.cloudflare.com/registrar/) | Register, transfer, or renew a domain | Cloudflare DNS does not imply Cloudflare registration |
| [Cloudflare Pages](https://developers.cloudflare.com/pages/) | Deploy static tools, landing pages, or a Markdown directory | Verify the production deployment's commit |
| [Vercel](https://vercel.com/docs/deployments) | Deploy frontend projects with separate preview and production builds | Check commercial terms and keep production secrets out of previews |
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) | Monitor pages, API endpoints, and health checks | Run your monitor somewhere independent of the service it checks |
| [GitHub Pages](https://pages.github.com/) | Publish documentation or a static open directory | No server API; check its terms before hosting a commercial SaaS or transaction-oriented site |
| [Railway](https://docs.railway.com/) | Run an API, background worker, or persistent service | Check resource use, billing, volumes, and backups |

<a name="launch-layer"></a>
## <img src="../../assets/icons/launch-layer.svg" width="24" height="24" alt=""> Launch and Monetize

Set up payments, launch and get indexed, and explain the product.

<a name="payments"></a>
### Payments and tax

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Stripe Checkout](https://docs.stripe.com/payments/checkout) | Use hosted checkout for one-time purchases, packs, or subscriptions | Standard Checkout is not an MoR service; separate test and live webhooks |
| [Stripe Testing / Sandboxes](https://docs.stripe.com/testing) | Test success, failure, refunds, and repeated events without moving money | Verify payment events and make fulfillment idempotent |
| [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) | Evaluate Stripe's MoR option for eligible transactions | Check seller location, eligible products, fees, and tax coverage |
| [Paddle](https://www.paddle.com/) | Compare another MoR option for software | Verify seller approval, payouts, and subscription migration requirements |

<a name="launch"></a>
### Search indexing and launch

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Google Search Console](https://search.google.com/search-console/) | Submit sitemaps and inspect public pages and search performance | Requesting indexing does not guarantee it |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | Verify a site, inspect crawling, and review Bing performance | Site verification and sitemap submission are separate steps |
| [IndexNow](https://www.indexnow.org/) | Notify participating engines about added, changed, or deleted URLs | A notification is not indexing and does not replace Search Console |
| [Product Hunt launch guidance](https://help.producthunt.com/en/) | Prepare a short description, screenshots, and an initial feedback channel | Follow the platform's rules; measure meaningful referrals, not only votes |
| [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup) | Find candidate directories by fee and badge requirements | Not an auto-submitter; verify each directory's fit, fee, and public listing |

<a name="docs-assets"></a>
### Documentation and launch assets

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [VitePress](https://vitepress.dev/) | Turn Markdown into a static directory with navigation and search | Check anchors, HTML, and components after building |
| [Astro Starlight](https://starlight.astro.build/) | Build multilingual documentation with separate navigation | Use it when the content needs multiple languages or sections, not simply because it can |
| [OBS Studio](https://obsproject.com/) | Record a product demo with synthetic example files | Turn off notifications and avoid recording customer files or credentials |

For this directory, keep Markdown as the source. Add a static site when readers need classification pages, search, or shareable category links. Start without a login, ranking system, or submission dashboard.

<a name="growth"></a>
## <img src="../../assets/icons/growth.svg" width="24" height="24" alt=""> Research and Growth

Find real demand and use feedback and analytics to decide what to change.

<a name="research"></a>
### Research and competitors

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Google Trends](https://trends.google.com/trends/) | Compare U.S. English trends across 7- and 30-day windows | The 0–100 scale is relative, not a query count |
| [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner/) | Estimate search demand by market and find related terms | Requires Google Ads access; ranges do not predict your traffic |
| [Reddit Search](https://www.reddit.com/search/) | Find the language people use, complaints, and workarounds | Posts are qualitative signals; follow community rules |
| [Product Hunt](https://www.producthunt.com/) | Compare positioning, demos, and launch feedback | Votes are not evidence of search demand, revenue, or retention |

<a name="analytics"></a>
### Analytics and feedback

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Google Analytics](https://support.google.com/analytics/answer/10089681) | Check sources, landing pages, and product events | Analytics events are not your revenue ledger |
| [Plausible Community Edition](https://github.com/plausible/community-edition) | Self-host lightweight site analytics with a few goals | Self-hosting has operational costs; hosted and community versions differ |
| [PostHog](https://posthog.com/docs) | Inspect the funnel from upload to preview and export | Mask sensitive information before enabling recordings |
| [Canny](https://canny.io/) | Group recurring requests and feedback | Votes reflect people who chose to respond; check behavior too |
| [Umami](https://umami.is/docs) | Run lightweight traffic and custom-event tracking | Self-hosted deployments need maintenance and backups |
