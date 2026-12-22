# Partner links and discount codes

Read when adding or changing a partner, a partner link (`?ref=`) or a discount code, or working out commission.

## How they work

- **Partners** live in `site.json` `partners`: `ref` (the word in the link), `name`, `commission` (per cent).
- **Codes** live in `site.json` `codes`: `code`, `off` (whole dollars), `oncePer` (for example `organisation`), `partner` (the partner's `ref`, or empty). `oncePer` is shown on the page and in the terms, but the site does not enforce it: check for repeats by organisation in Stripe before charge day. Optional extra codes worth the same as the first code can go in the `EXTRA_CODES` environment variable (comma-separated), but they carry no partner, so a partner's code always goes in `site.json`. The enrolment page states the first code's amount and limit only (a template limit, logged in HARVEST).
- A partner link is the site address plus `?ref=<ref>` (for example `https://<site>.netlify.app/?ref=premiumisation`). The visitor is tagged `<prefix>-ref-<ref>`; `?ref=test` gets `<prefix>-ref-test`, and any other unknown `ref` shares `<prefix>-ref-other`.
- Codes are checked **only on the server**; they never reach the browser. The enrolment page shows the price before any code; Stripe's page shows whether the code applied and the total after it.
- **Commission rule (GPS-AI, decided 19 Oct 2026)**: credited if the place was bought with the partner's code or by someone who came through the partner's link; on a site that still uses codes, if they clash, the code decides. A partner may have a link or code without commission. Each site's partners, commission rates and whether it uses codes are facts in its facts file (`site.json` on a template site; on a hand-built site, its README and functions) and Part 2 of its Notion page: always read them there. Some sites use no codes at all: the AI Rollout Sprint has credited partners by their `?ref=` link only since the February 2027 cohort (Andrew, 10 Nov 2026). Stripe records `partner` and `commission_pct` on each customer for working it out by hand.

## Adding a partner and code

1. Find the site: its repository, tag prefix and whether it is live are in Part 2 of its Notion page (`gps-ai-website-project-page`). Agree with Andrew: partner name, link word and commission; and, only on a site that uses codes, the code, amount off per booking (a per-person discount needs a template change: log it in HARVEST), once per what, and whether the code is public.
2. Claude adds them to `site.json`, runs `npm test`, publishes through `gps-ai-website-publish-and-verify`. A returning partner from an earlier site (for example Premiumisation) is fine from template v1.2 on. On a site started from v1.1, the old leftover scan refuses those names: never loosen the test in the site; bring in the corrected tests from the template ("When a template test is wrong" in `gps-ai-website-starter`'s `references/harvest.md`).
3. Register the new tag `<prefix>-ref-<ref>` (and, on a site that uses codes, `<prefix>-code-<code>`) with `mailchimp-journey-builder`.
4. Test with `gps-ai-website-testing`: `?ref=test` for the link, and any code on the practice copy. Never use the real partner word in a test, so the partner's counts stay clean.
5. Record the partner, link and any code in Part 2 of the Notion page; partner packs and emails that quote the link or code are on the Materials list (`gps-ai-website-project-page` runs the ripple).

## Working out commission

At the end of enrolment, Claude lists Stripe customers for this `site` with `partner` set, the amount actually charged (after refunds) and `commission_pct`, excluding test addresses, and totals per partner. On a hand-built site that records only `ref`, check its README for the fields, then match `ref` to the partner list and rate in Part 2. Prices include GST, so commission is the partner's per cent of the GST-exclusive amount (amount charged ÷ 1.1; for example 20% of $495 ÷ 1.1 = $90) unless the site's facts say otherwise: show Andrew both the amount charged and the GST-exclusive amount. Andrew checks and pays; Claude never sends money or invoices.
