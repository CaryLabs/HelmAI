# HelmAI | AI Product Launch Toolkit

[简体中文](README.md) · **English**

> An open toolkit for indie developers and small teams building AI products for international markets.

Find a tool by the job you need to do: validate a market, build a product, deploy it, accept payments, get discovered, or measure what happens next. Each entry links to an official source and explains a practical use and a limitation. This is a directory, not a ranking. It includes both open-source projects and commercial services.

## Start with your next decision

| I need to… | Start here |
| --- | --- |
| Validate an English-language search term | [Research and competitors](#research) |
| Build a landing page, localize a product, or connect a model | [Building and models](#build) |
| Register a domain or separate staging from production | [Domains and deployment](#deploy) |
| Test checkout or compare merchant-of-record options | [Payments and tax](#payments) |
| Get indexed and launch in public | [Search indexing and launch](#launch) |
| Find the drop-off between page views, exports, and purchases | [Analytics and feedback](#analytics) |
| Compare model quality, cost, and transactional email | [AI operations](#ai-ops) |
| Build a Chrome or Firefox extension | [Browser extensions](#extensions) |
| Turn Markdown into a directory site or record a demo | [Documentation and launch assets](#docs-assets) |
| Follow a practical sequence rather than browse a list | [Four playbooks](#playbooks) |

For a first launch, a short list is usually enough: Google Trends, one hosting provider, a sandbox checkout if you need payments, Google Search Console, and one analytics tool. Add the rest when a specific problem comes up.

## Choose a stack by product type

| Product | Start with | Put off | First thing to verify |
| --- | --- | --- | --- |
| Simple image or file tool | Static hosting, browser-local processing, and one export event | Accounts, credits, and upload storage | A visitor can pick a file on mobile, finish the task, and open the exported file |
| AI tool charged by page or image | A dedicated tool page, one model, hosted checkout, and server-side credit delivery | Multiple model providers and elaborate plans | A sandbox payment grants the right credits once, even if the payment event arrives twice |
| Team subscription product | A SaaS starter or existing framework, checkout, and a billing portal | Multiple tiers before the core workflow is validated | A user completes the first task, pays, manages the subscription, and can cancel |
| Idea without proven demand | Trends, Keyword Planner, and a manual review of U.S. English search results | Backend work, paid listings, and multiple sites | You can explain who needs it, what they are trying to do, and which step existing tools miss |

- **Next.js SaaS Starter vs. Open SaaS:** Keep Next.js if it is already your chosen framework. Consider Open SaaS if you want jobs, email, and authentication bundled and can work with Wasp's conventions. Run one sample workflow before deciding.
- **Supabase vs. Clerk:** Start with Supabase if you need a database, file storage, and authentication together. Consider Clerk when you already have a database and mainly need account management. Avoid running two identity systems for the first version.
- **Pages vs. Vercel vs. Railway:** Static directories fit GitHub Pages or Cloudflare Pages, subject to their hosting terms. Deploy framework-specific web requests to a compatible host. Consider a separate service for long-running jobs, and check resource limits and billing.
- **Registration vs. hosting:** The registrar bills for the domain; the DNS provider controls resolution; the deployment controls which code is live. Before blaming cache, check the requested URL, production branch, and deployed commit.
- **Checkout vs. merchant of record (MoR):** A checkout flow accepts payment; a separate MoR service may take on certain transaction and indirect-tax tasks. Verify seller eligibility, what the service covers, refunds, and payouts before comparing fees. See [Stripe Checkout](https://docs.stripe.com/payments/checkout), [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments), and [Paddle](https://www.paddle.com/).

<a id="playbooks"></a>
## Four playbooks

### A. Validate one U.S. English query with one page

Example: **convert handwritten notes to Word**. This illustrates the process; it is not a claim about demand or growth.

1. Check the United States separately for the last 7 and 30 days. Compare with one or two similar-size terms in Trends and record Keyword Planner estimates separately. Never convert a Trends score into a search count.
2. Inspect ten search results. Separate usable tools, tutorials, downloads, and brand pages. Try two close competitors and note signup requirements, inputs, and exports. Turn any gap into a concrete task.
3. Build one public page with a synthetic example, one main action, and an export a visitor can inspect. Avoid making the homepage, docs, and workspace all compete for the same query.
4. Show it to five people who recently did the task. Observe who starts, finishes, and downloads. Five users can reveal friction; they cannot establish market size.

**Record:** query, region, period, source, two competitors, observed gap, and test result. Mark missing data as unknown. If people start but do not finish, investigate the workflow before writing off demand.

### B. Compare models by usable results

1. Assemble fixed synthetic or properly de-identified examples, such as clear notes, messy handwriting, and dim scans. Identify fields that must not be wrong, such as dates, amounts, or page order.
2. Run two candidates against the same examples with the same input and output format, timeout, and retry policy. Log first-pass success, usable outputs, latency, and billed cost.
3. Calculate **cost per usable result = total model cost including retries ÷ usable results**. If none passes, record “no usable results,” not a zero cost.
4. Save the model versions, fixtures, and acceptance rules. Run the same set after changing models or prompts.

**Done when:** You can explain the choice, identify where it fails, and specify what users see on failure. Do not use customer samples until retention, consent, and location requirements are resolved.

### C. Test one complete launch and payment flow

- Verify the production URL, HTTPS, deployed commit, environment, and rollback procedure. Keep public pages reachable and unintended staging pages out of search.
- Cover successful, canceled, failed, and refunded sandbox orders. Replay a payment event through the provider's own tools and verify that it does not grant credits twice. Do not treat a success-page visit as proof of payment.
- On mobile, go from upload to processing to export and open the exported file. Simulate a normal failure and make sure the user can understand what to do next.
- Before using live payments, verify pricing, refund and support paths, and which secret, webhook, and product IDs belong to production.

**Done when:** Each test order maps to a verified payment event and one fulfillment record. Mark anything not run as **not tested**.

### D. Diagnose discovery, use, and conversion separately

| What you see | Where to check | What to do first |
| --- | --- | --- |
| No search impressions | URL inspection, response code, robots rules, and canonical URL | Confirm you submitted the public page, not the private or noindex workspace |
| Impressions without clicks | Queries, landing pages, and the live search results | Fix a mismatch between the title, search intent, and the page's main action |
| Visits without starts | Entry page and the first user action | Put a usable example and a clear start button near the top |
| Starts without exports | Funnel steps and sanitized failure reasons | Verify supported file types, processing time, and whether the export opens |
| Exports without payments | Checkout and provider records | Verify the payment flow and fit of the offer; a checkout click is not revenue |

Start with four events: `tool_started`, `result_succeeded`, `export_completed`, and `purchase_confirmed`. Record only needed attributes such as source, file format, and error type. Do not send file contents, filenames, credentials, or verification codes to analytics. Use server-side payment records to reconcile revenue. Judge launches and directory submissions by referrals and actual product use, not link counts alone.

<a id="research"></a>
## 01 · Research and competitors

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Google Trends](https://trends.google.com/trends/) | Compare U.S. English trends across 7- and 30-day windows | The 0–100 scale is relative, not a query count |
| [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner/) | Estimate search demand by market and find related terms | Requires Google Ads access; ranges do not predict your traffic |
| [Reddit Search](https://www.reddit.com/search/) | Find the language people use, complaints, and workarounds | Posts are qualitative signals; follow community rules |
| [Product Hunt](https://www.producthunt.com/) | Compare positioning, demos, and launch feedback | Votes are not evidence of search demand, revenue, or retention |

<a id="build"></a>
## 02 · Building and models

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Next.js SaaS Starter](https://github.com/nextjs/saas-starter) | Start with accounts, a dashboard, and Stripe subscriptions | It does not give you Google login, a model integration, or one-off credits by default |
| [next-intl](https://github.com/amannn/next-intl) | Localize Next.js routes, messages, and regional formats | It does not validate English copy or market demand |
| [Vercel AI SDK](https://github.com/vercel/ai) | Add streaming and structured model outputs with a common interface | Model usage is billed separately; providers differ |
| [Hugging Face Models](https://huggingface.co/models) | Compare model cards for OCR, audio, or image generation | Read each license, model requirements, and data terms |
| [Open SaaS](https://docs.opensaas.sh/) | Start a React and Node.js app with auth, email, and background jobs | It uses Wasp; it is not a Next.js starter |
| [shadcn/ui](https://ui.shadcn.com/docs) | Build forms, dialogs, and tables from reusable components | You maintain the added components and the product interactions |
| [Supabase](https://supabase.com/docs) | Combine managed PostgreSQL, authentication, and file storage | Test account and storage isolation; skip it when no account is needed |
| [Clerk](https://clerk.com/docs) | Add signup, login, and account management to an existing app | It does not replace your app's authorization rules |

<a id="deploy"></a>
## 03 · Domains and deployment

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Cloudflare Registrar](https://developers.cloudflare.com/registrar/) | Register, transfer, or renew a domain | Cloudflare DNS does not imply Cloudflare registration |
| [Cloudflare Pages](https://developers.cloudflare.com/pages/) | Deploy static tools, landing pages, or a Markdown directory | Verify the production deployment's commit |
| [Vercel](https://vercel.com/docs/deployments) | Deploy frontend projects with separate preview and production builds | Check commercial terms and keep production secrets out of previews |
| [Uptime Kuma](https://github.com/louislam/uptime-kuma) | Monitor pages, API endpoints, and health checks | Run your monitor somewhere independent of the service it checks |
| [GitHub Pages](https://pages.github.com/) | Publish documentation or a static open directory | No server API; check its terms before hosting a commercial SaaS or transaction-oriented site |
| [Railway](https://docs.railway.com/) | Run an API, background worker, or persistent service | Check resource use, billing, volumes, and backups |

<a id="payments"></a>
## 04 · Payments and tax

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Stripe Checkout](https://docs.stripe.com/payments/checkout) | Use hosted checkout for one-time purchases, packs, or subscriptions | Standard Checkout is not an MoR service; separate test and live webhooks |
| [Stripe Testing / Sandboxes](https://docs.stripe.com/testing) | Test success, failure, refunds, and repeated events without moving money | Verify payment events and make fulfillment idempotent |
| [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) | Evaluate Stripe's MoR option for eligible transactions | Check seller location, eligible products, fees, and tax coverage |
| [Paddle](https://www.paddle.com/) | Compare another MoR option for software | Verify seller approval, payouts, and subscription migration requirements |

<a id="launch"></a>
## 05 · Search indexing and launch

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Google Search Console](https://search.google.com/search-console/) | Submit sitemaps and inspect public pages and search performance | Requesting indexing does not guarantee it |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | Verify a site, inspect crawling, and review Bing performance | Site verification and sitemap submission are separate steps |
| [IndexNow](https://www.indexnow.org/) | Notify participating engines about added, changed, or deleted URLs | A notification is not indexing and does not replace Search Console |
| [Product Hunt launch guidance](https://help.producthunt.com/en/) | Prepare a short description, screenshots, and an initial feedback channel | Follow the platform's rules; measure meaningful referrals, not only votes |
| [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup) | Find candidate directories by fee and badge requirements | Not an auto-submitter; verify each directory's fit, fee, and public listing |

<a id="analytics"></a>
## 06 · Analytics and feedback

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Google Analytics](https://support.google.com/analytics/answer/10089681) | Check sources, landing pages, and product events | Analytics events are not your revenue ledger |
| [Plausible Community Edition](https://github.com/plausible/community-edition) | Self-host lightweight site analytics with a few goals | Self-hosting has operational costs; hosted and community versions differ |
| [PostHog](https://posthog.com/docs) | Inspect the funnel from upload to preview and export | Mask sensitive information before enabling recordings |
| [Canny](https://canny.io/) | Group recurring requests and feedback | Votes reflect people who chose to respond; check behavior too |
| [Umami](https://umami.is/docs) | Run lightweight traffic and custom-event tracking | Self-hosted deployments need maintenance and backups |

<a id="ai-ops"></a>
## 07 · AI operations

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [Promptfoo](https://www.promptfoo.dev/docs/intro/) | Compare prompts and models against fixed functional tests | Automated checks do not replace manual review; model calls can cost money |
| [Langfuse](https://langfuse.com/docs) | Trace model latency, output quality, and cost | Filter sensitive data before sending observability events |
| [OpenRouter](https://openrouter.ai/docs) | Try models from different providers through one API | Models, routing, and provider retention terms differ |
| [Resend](https://resend.com/docs) | Send receipts, sign-in messages, or task completion notices | Verify actual arrival in a test inbox, not just domain verification |

<a id="extensions"></a>
## 08 · Browser extensions

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [WXT](https://wxt.dev/) | Build extensions with Vite, including Vue or React projects | Extension APIs differ by browser; test the first target before expanding |
| [Plasmo](https://docs.plasmo.com/framework) | Build React extension popups, options, and in-page UI | Verify entry points and packaging; review permissions and disclosures before release |

For the first release, verify a single task from opening the extension to seeing the result. Request only the website permissions that task needs.

<a id="docs-assets"></a>
## 09 · Documentation and launch assets

| Tool | Use it for | Watch for |
| --- | --- | --- |
| [VitePress](https://vitepress.dev/) | Turn Markdown into a static directory with navigation and search | Check anchors, HTML, and components after building |
| [Astro Starlight](https://starlight.astro.build/) | Build multilingual documentation with separate navigation | Use it when the content needs multiple languages or sections, not simply because it can |
| [OBS Studio](https://obsproject.com/) | Record a product demo with synthetic example files | Turn off notifications and avoid recording customer files or credentials |

For this directory, keep Markdown as the source. Add a static site when readers need classification pages, search, or shareable category links. Start without a login, ranking system, or submission dashboard.

## Project Case Studies

### Threadkeep: Turn Handwritten Notes and Scanned PDFs into Editable Text

[Threadkeep](https://threadkp.com/) converts handwritten notes, old letters, and scanned PDFs into editable text. Select the pages you need, compare flagged words against the original handwriting, then export to **Word or TXT**.

**Try this acceptance test:** Use a synthetic three-page handwritten PDF and select only pages 1 and 3. Export to Word. Check that the selected pages appear in the expected order, page 2 is absent, and flagged words can be reviewed against the original. Track transcription errors, correction time, and processing cost per page.

## Editorial policy and contributions

- Describe a real task, link to an official source, and name at least one usage limit.
- List a tool once for the job it does best. Do not rank entries by sponsorship or ownership.
- Disclose a maintainer's relationship when adding an affiliated tool to the directory. Use direct official links, not affiliate links presented as official URLs.
- Flag stale claims, broken links, and archived projects. Mark unverified price, region, or access requirements as unknown.
- Open an Issue or Pull Request with the tool name, official URL, category, task, constraints, verification type/date, and relationship to the project. Distinguish official documentation, a reachable entry page, and hands-on testing.

| Tool / official URL | Category | Task | Free / paid boundary | Commercial, region, or data limits | Verification and date | Relationship |
| --- | --- | --- | --- | --- | --- | --- |
| To fill | To fill | One concrete action | Check the official source | Unknown until verified | Official docs, page check, or tested | None / maintainer involvement |

## References

- [indie-hacker-tools](https://github.com/weijunext/indie-hacker-tools) informed the coverage of indie development tools. Entries here link to their own official sources rather than inheriting its pricing, eligibility, or sponsor choices.
- [Awesome](https://github.com/sindresorhus/awesome) and [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) informed the directory structure and editorial format.
- [Where to Submit Your Startup](https://github.com/mmmmingos/where-to-submit-your-startup) informed the distinction between listing candidates and actual submission.

## License

The original content in this repository is available under the [MIT License](LICENSE). Linked tools and services retain their own terms and licenses.
