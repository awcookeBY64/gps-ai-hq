# 09 - Technology choices and running costs

## 1. How to choose

1. **Start from the problem,** not the tool. Name the job (host a page, store answers, take
   payments) before naming a product.
2. **Default to consistency.** Andrew's usual stack is the trusted-supplier list: work is faster
   and he already knows the dashboards. Depart from it only for a clear reason, stated in one
   plain sentence.
3. **For any material choice, compare two or three options** in a short table (what it is in plain
   English · good for · watch out for · rough monthly cost) and recommend one. Material means: it
   costs money monthly, holds personal data, is hard to swap later, or the client will depend on it.
4. **Client-owned apps: ask about the client's systems first** (Microsoft 365, Google Workspace,
   HubSpot, Xero, existing website host). Prefer what they already run and can support. Set up
   every account in the client's name, with GPS-AI as an invited collaborator, never the reverse.

## 2. Andrew's usual stack

Which tools GPS-AI uses, and which it never uses (for example Zapier and ScoreApp), is owned by
`gps-ai-filing-system`; check it before naming any tool not in the table below. This table only
adds how each app-stack tool is explained to Andrew.

| Job | Default | Plain-English description |
|---|---|---|
| Hosting pages and small server functions | **Netlify** | The building the app lives in; functions are back-office staff who handle secret work out of sight of visitors |
| Logins and database | **Supabase** (Sydney region where practical) | The secure filing cabinet with a front desk that checks who you are |
| Email marketing and journeys | **Mailchimp** (shared GPS-AI audience; namespace tags and merge fields with the app code) | The mailroom that sends the right letters to the right people |
| Bookings | **Calendly** | The receptionist's diary |
| Meetings and webinars | **Zoom** | The meeting room |
| Version history | **GitHub** (optional; recommended from Tier 2 or whenever rollback matters) | A filing cabinet that keeps every past version of the code and a note of what changed, so a broken change can be rolled back |
| Payments | **Stripe** likely default; design provider-agnostic | The cash register, built so another register can be plugged in later |
| AI inside apps | Choose per feature; prefer a model and plan whose terms don't train on submitted data | The specialist adviser you send work to |

**GitHub note for Andrew:** when a project first needs it, explain it with the filing-cabinet
analogy, then teach it one step at a time when the first real need arises. Don't make it a
prerequisite for Tier 1.

## 3. Payments: provider-agnostic design

- Keep payment logic in one place (a single server function or module) with a clear "payment
  provider" setting, so adding PayPal, Square or another provider later doesn't touch the rest of
  the app.
- Confirm payment on the server via the provider's webhook; never trust the browser alone.
- Record in the decision log: provider(s), who receives the money, GST handling, refunds policy,
  receipts and tax invoices (ABN, GST amount) if selling to Australian businesses.
- Start every payment stage in the provider's test mode.
- Check the provider's current fee schedule on its own pricing page on the day, and check the
  current Australian rules on card surcharging before deciding whether fees are passed on or
  built into prices. Both have changed recently and will change again.

## 4. Running costs (PRD section 12)

**Method:**
1. List every cost component: hosting, database, email, payment fees, AI usage, domain, other
   subscriptions (e.g. CAPTCHA, monitoring).
2. **Check current pricing by web search at the time of writing.** Prices and free-tier limits
   change often; never quote from memory. Convert USD to AUD at a stated rate and date.
3. Model three usage levels with stated assumptions (e.g. users per month, AI calls per user,
   emails per month, transactions and average value).
4. Say who pays each line: GPS-AI or the client.

**Table:**

```
Running cost estimate (AUD per month) - prices checked <YYYY-MM-DD>, USD→AUD at <rate>
Assumptions: Low = <…>; Expected = <…>; High = <…>

| Component | Provider and plan | Low | Expected | High | Who pays | Notes |
|---|---|---|---|---|---|---|
| Hosting | Netlify <plan> | | | | | free tier limits: … |
| Database and logins | Supabase <plan> | | | | | |
| Email | Mailchimp (existing plan) | | | | | marginal cost of extra contacts |
| Payment fees | Stripe | | | | | <% + fixed fee> per transaction |
| AI usage | <provider/model> | | | | | cost per call × calls |
| Domain | <registrar> | | | | | annual cost ÷ 12 |
| **Total** | | | | | | |
```

5. **Check plan limits that stop the app, not just costs.** Some hosting plans meter deploys,
   bandwidth or function use, and pause *every* site on the account when the monthly allowance
   runs out. Confirm which plan Andrew's account is on, how many deploys the build is likely to
   use, and include a check of the remaining allowance before any event where the app must work.
6. **Flag usage-based costs** (AI calls, payment fees, email volume, function invocations) and
   recommend spending caps or alerts wherever the provider offers them. State the single cost most
   likely to surprise Andrew, and what would trigger it.
7. Mark the estimate "indicative" and record it in the decision log when Andrew accepts it.
