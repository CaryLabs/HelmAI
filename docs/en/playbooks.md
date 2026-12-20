# Launch Playbooks

[简体中文](../zh/playbooks.md) · [English](../en/playbooks.md) · [HelmAI](../../README.md)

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

<a name="playbooks"></a>
## Four playbooks

<a name="keyword-validation"></a>
### A. Validate one U.S. English query with one page

Example: **convert handwritten notes to Word**. This illustrates the process; it is not a claim about demand or growth.

1. Check the United States separately for the last 7 and 30 days. Compare with one or two similar-size terms in Trends and record Keyword Planner estimates separately. Never convert a Trends score into a search count.
2. Inspect ten search results. Separate usable tools, tutorials, downloads, and brand pages. Try two close competitors and note signup requirements, inputs, and exports. Turn any gap into a concrete task.
3. Build one public page with a synthetic example, one main action, and an export a visitor can inspect. Avoid making the homepage, docs, and workspace all compete for the same query.
4. Show it to five people who recently did the task. Observe who starts, finishes, and downloads. Five users can reveal friction; they cannot establish market size.

**Record:** query, region, period, source, two competitors, observed gap, and test result. Mark missing data as unknown. If people start but do not finish, investigate the workflow before writing off demand.

<a name="threadkeep-keyword-example"></a>
#### Try the example: Scan three pages, export two

For **convert handwritten notes to Word**, open [Threadkeep](https://threadkp.com/) and try the job behind the search: scan three notebook pages, select pages 1 and 3, and export just those two pages to Word. If a word is flagged, compare it with the scan before exporting. You can save the text as a Word file or plain text.

To test it yourself, write a different sentence on each page of a sample PDF. Export to Word, then check that the first sentence comes before the last and the middle one is missing. If you’re comparing OCR tools, count what each one gets wrong and time how long it takes to fix the text. When you have the billing data, note the cost per page too.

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

<a name="project-case-studies"></a>
## Project Case Studies

- [Threadkeep: Scan three pages, export two](#threadkeep-keyword-example)
