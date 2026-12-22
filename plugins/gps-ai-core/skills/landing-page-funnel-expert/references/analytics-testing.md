# Analytics and testing

## Contents
- Testing order
- Before testing anything
- Where the data comes from
- Metrics by funnel stage
- A/B test method (hypothesis, metric, sample size, run, read, record)
- Attribution basics
- Diagnosing without enough data
- Reporting results

---

## Testing order

Test in order of leverage. A common mistake is testing layout before fixing a broken offer, or button colours before headlines. Highest to lowest:
1. Traffic quality and targeting
2. Offer structure and price
3. Headline and value proposition
4. Opening screen
5. Proof elements
6. CTA wording and placement
7. Page structure and layout
8. Visual design and colour

---

## Before testing anything

1. **Is the traffic qualified?** The best page can't fix mismatched traffic. Check traffic before copy.
2. **Is the offer clear?** Could a stranger say what's on offer after five seconds?
3. **Is there enough volume?** See the sample sizes below. If the page can't reach them in a reasonable time, don't split-test; use the qualitative methods at the end of this file.
4. **What is the hypothesis?** "Try a different headline" is not one. "Changing the headline from benefit-led to problem-led will increase opt-ins because the audience is problem aware, not solution aware" is.

---

## Where the data comes from

**GPS-AI pages** carry GA4 and Microsoft Clarity (set-up and IDs in `gps-ai-html-design-system`).
- **GA4:** entry and exit pages; engagement and scroll events; conversions by step; traffic source and UTM performance; device split.
- **Clarity:** heatmaps (scroll depth, clicks, including clicks on things that aren't links), session recordings (rage clicks, hesitation before the CTA, scroll-and-leave). The last section viewed before exit is usually where the objection sits. Data appears about two hours after a visit.
- **Mailchimp:** contacts carrying the page's source tag, compared with form submissions; Journey sends and opens (`mailchimp-journey-builder` for anything that doesn't match).

**Client funnels:** use whatever analytics, recording and CRM tools the client already has. Don't recommend new tools unless the diagnosis needs data the client can't get.

**Asking people:**
- A one-question exit survey: "What stopped you from signing up today?"
- After purchase or booking: "What almost stopped you?"
- Existing clients: "What was the one thing that made you decide to work with us?" Their words often brief the next version of the page better than anything invented.

---

## Metrics by funnel stage

| Stage | Metric | What it tells you |
|---|---|---|
| Ad or post | Click-through rate, cost per lead | Is the audience and hook right? |
| Landing page | Opt-in rate, bounce, scroll depth | Is the message landing? |
| Multi-step form | Completion by step | Where is the friction? |
| Sales page | Conversion rate, cart abandonment | Is the offer compelling? |
| Checkout | Completion rate | Is there friction at purchase? |
| After purchase | Lifetime value, upsell rate | Is the buyer sequence working? |

---

## A/B test method

**1. Hypothesis.** "We believe that [change] will [outcome] because [reason from data or insight]."
Example: "We believe a problem-led headline will raise the opt-in rate because Clarity shows most visitors leave within the first screen, suggesting the current message doesn't create relevance fast enough."

**2. Success criteria.**
- Primary metric: opt-in, booking or purchase rate.
- Secondary metrics: scroll depth, time on page (context for reading the primary).
- Minimum detectable effect: the smallest difference worth acting on.

**3. Sample size.** Use a sample size calculator before launch; the most common error is declaring a winner too early. Worked figures from the standard two-proportion calculation at 95% confidence and 80% power:
- Baseline 5%, detecting a rise to 7.5%: about 1,500 visitors per variant.
- Baseline 30%, detecting a rise to 40%: about 350 visitors per variant.
Smaller effects need far more traffic. A page with about 80 visitors a month cannot run a meaningful A/B test; use the qualitative methods instead.

**4. Run it properly.**
- One element at a time (multivariate tests need much more traffic).
- Run both variants at the same time, not one after the other, to avoid day-of-week and seasonal bias.
- Don't stop early because one variant is ahead.
- Don't run so long that outside events (campaigns, holidays) contaminate the result. Run whole weeks.

**5. Read the result.**
- Did it reach the planned sample and significance? If not, the result is noise.
- Is the effect big enough to matter? A tiny significant lift may not be worth deploying.
- Do the secondary metrics support or contradict it?
- What does it suggest testing next?

**6. Record it.** Hypothesis, result, sample size, confidence, conclusion. A test log compounds over time.

For GPS-AI pages, the copy specialist writes the variants and the builder deploys them.

---

## Attribution basics

Attribution connects a page or funnel to revenue. Without it, you optimise proxies (leads, opt-ins) rather than outcomes.

| Model | Logic | Best for |
|---|---|---|
| First-touch | Credits the first channel that introduced the buyer | Understanding awareness channels |
| Last-touch | Credits the channel behind the final action | Short sales cycles |
| Linear | Spreads credit equally across touchpoints | Seeing the whole journey |
| Time-decay | Weights recent touchpoints more | Longer sales cycles |
| Data-driven | A model assigns credit from actual patterns | Mature analytics programmes with plenty of data |

In practice:
- Use UTM parameters consistently on every promoted link (GPS-AI's UTM standard is in `mailchimp-journey-builder` `references/06-gps-ai-defaults.md` Section 6, and booking link tags in `gps-ai-contact-and-cta-standards`).
- Track lead source through to the booked call or sale.
- Compare first-touch and last-touch; if they differ sharply, the funnel has a hand-off problem.

The question that matters: "Of the work we won this month, which channels and pages sourced those leads, and what did each cost?"

---

## Diagnosing without enough data

Low-traffic pages can't support valid A/B tests. Use these instead:
1. **Five-second test** - show someone the page for five seconds, then ask what it offers, who it's for and what they'd do next.
2. **Think-aloud** - ask someone from the target audience to use the page while describing their thoughts. Watch where they hesitate.
3. **Customer interview** - ask recent clients what they were thinking when they first landed on the page; they'll describe the objections they overcame.
4. **Heuristic audit** - walk the diagnostic layers in SKILL.md to find structural weaknesses without traffic data.
5. **Recordings** - on GPS-AI pages, even a handful of Clarity recordings shows where people stall.

---

## Reporting results

Translate data into business language:
- Not: "The opt-in rate rose from [x]% to [y]%."
- But: "The new page produces [n] times more leads from the same traffic - about [number] more leads a month at the current volume."
- Not: "We reached 95% significance."
- But: "We're confident the improvement is real, not chance, and recommend making it the new standard."

Close each results report with what was learned, what to test next, and the expected impact if that test succeeds.
