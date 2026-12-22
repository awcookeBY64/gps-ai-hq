# Diagnostic Apps — Netlify Build Specifications

Seven apps (six Netlify apps and one interactive calculator). Each converts a Hormozi framework into a scored lead-generating tool.
Pass these specs to `netlify-diagnostic-app-builder` (Mode A or B as indicated).

**Band standard (agreed by Andrew, 9 October 2026, before any app was built)**: every scored app uses GPS-AI's standard three bands, Aligning (lowest), Proving (middle) and Scaling (highest), as `netlify-diagnostic-app-builder` requires. Each band keeps a plain-language label for the result screen. Band tags follow `ghs-<app>-aligning`, `ghs-<app>-proving` and `ghs-<app>-scaling`. The internal Avatar Qualifier (App 7) is not a scored app and keeps its own tags.

---

## App 1: Growth System Audit

**Mode**: B (Master/Full Diagnostic — multi-concept radar)
**Netlify site name**: `ghs-growth-audit`
**Display name**: "GPS-AI Growth System Audit"
**Concept**: How well-built is your growth system across the 7 key dimensions?
**Target audience**: Business owners and leaders wanting to grow revenue

### Five Questions per Dimension

**Dimension 1 — Avatar Clarity**
1. You can name 3+ specific characteristics your ideal client must have before you'll engage with them.
2. Your ads and content explicitly state who you are NOT for.
3. You have turned away a client in the past 6 months because they didn't fit your ideal profile.
4. Your team can identify a good-fit vs bad-fit lead within 2 minutes of conversation.
5. Your messaging speaks directly to a specific person's specific problem, not a broad audience.

**Dimension 2 — Offer Strength**
1. You can explain what a client gets and why they'd want it in under 10 seconds.
2. Clients get a meaningful result within the first week of working with you.
3. You have at least one case study showing a specific, measurable result.
4. Your price is based on the value you deliver, not the time you spend.
5. Your offer includes something that reduces or removes the risk for the buyer.

**Dimension 3 — Lead Magnet**
1. You have a free or low-cost resource that solves a specific problem for your ideal client.
2. Your lead magnet can be consumed in 20 minutes or less.
3. After consuming your lead magnet, the logical next step is to hire you.
4. You track how many people access your lead magnet each month.
5. Your lead magnet is something you could charge $50–$100 for.

**Dimension 4 — Core Four Coverage**
1. You personally reach out to at least 10 warm contacts per week with genuine value.
2. You post content publicly at least 3 times per week.
3. You track which content pieces generate the most enquiries.
4. You have a clear advertising plan that specifies which channel you're prioritising right now.
5. You know your cost per engaged lead across your active channels.

**Dimension 5 — Lead Getters**
1. You have an active process for asking happy clients for referrals.
2. At least one client in the past 3 months came through a referral.
3. You have at least one formal or informal partnership with a non-competing business that serves your avatar.
4. Your team or contractors know enough about your ideal client to refer business to you.
5. You have a documented process for how you handle and acknowledge referrals.

**Dimension 6 — Buyer Journey**
1. You know exactly how your best clients found out about you.
2. You know how many touchpoints or content pieces your best clients consumed before buying.
3. You have a curated content library your sales/BD team uses with prospects.
4. You can track a prospect's journey from first contact to decision.
5. You deliberately guide prospects through a defined sequence before asking them to buy.

**Dimension 7 — LTV Optimisation**
1. You know the average LTV of your clients.
2. In the past 12 months you have stopped working with at least one client who wasn't the right fit.
3. You have at least one structured mechanism for repeat business or account expansion.
4. Your high-value clients receive a different or elevated experience to your standard clients.
5. You actively analyse which of your current services or clients generate the best margin.

### Result Bands and CTAs

| Total (out of 35) | Band | Label | Interpretation | CTA |
|-------------------|------|-------|----------------|-----|
| 28-35 | Scaling | Scaling engine | Your system is performing. Focus on efficiency and volume. | Book a Growth Acceleration session |
| 20-27 | Proving | Growing | A strong foundation, but one or two areas are holding you back. | Book a Growth System Audit session |
| Under 20 | Aligning | Foundation first | Core elements need building before you scale, starting with avatar and offer. | Download: 30-Day Foundation Plan, then a Strategy Diagnostic |

### Mailchimp Configuration
- **Lead gate fields**: First name, email, business name, revenue range
- **Concept tag**: `ghs-audit-complete`
- **Band tags**: `ghs-audit-scaling` / `ghs-audit-proving` / `ghs-audit-aligning`
- **Journey name**: "GHS Audit Results Journey"
- **Email 1** (immediate): Score reveal + top 2 priority actions
- **Email 2** (Day 3): Case study matching their score band
- **Email 3** (Day 7): CTA matching their score band (above)

---

## App 2: Ideal Client Finder

**Mode**: A (Single concept, 5 questions)
**Netlify site name**: `ghs-ideal-client`
**Display name**: "GPS-AI Ideal Client Finder"
**Concept**: How clearly defined is your ideal client — and how well are you attracting them?
**Target audience**: Business owners unclear on targeting or experiencing client quality issues

### Five Questions

1. When you think about your best 3 clients (highest value, easiest to work with, best results), you can describe what they have in common in a single paragraph.
2. Your current marketing and advertising speaks directly to the specific problems of your best clients, not a broad audience.
3. When a new enquiry comes in, you have clear criteria for whether to pursue it or decline.
4. Your average client LTV has increased over the past 12 months.
5. You spend more time, attention, and resources on acquiring the type of client who generates the most value.

### Result Bands

| Score | Band | Label | Interpretation |
|-------|------|-------|----------------|
| 20-25 | Scaling | Avatar-aligned | You know exactly who you want — now focus on volume in the right channels. |
| 12-19 | Proving | Focused but stuck | You have instincts but not a system. A defined avatar will unlock your next phase. |
| 5-11 | Aligning | Scattered seller | Serving everyone means excelling for no one. Your biggest leverage is avatar clarity. |

### Mailchimp Configuration
- **Band tags**: `ghs-avatar-scaling` / `ghs-avatar-proving` / `ghs-avatar-aligning`
- **Journey**: "Ideal Client Finder Journey"
- **Low score CTA**: "Find Your Best Client" workshop
- **Mid score CTA**: Avatar workbook download
- **High score CTA**: Core Four Readiness app (cross-sell to App 4)

---

## App 3: Offer Strength Scorer

**Mode**: A (Single concept, 5 questions)
**Netlify site name**: `ghs-offer-strength`
**Display name**: "GPS-AI Offer Strength Scorer"
**Concept**: How compelling is your offer to a qualified buyer?
**Target audience**: Business owners with a service or product but struggling to convert

### Five Questions (one per value equation lever + overall)

1. (Dream Outcome) Your offer describes a specific, compelling result — not just a process or a list of features.
2. (Perceived Likelihood) A prospective client can find at least 3 examples of people like them getting results from working with you.
3. (Time Delay) A new client experiences a meaningful first win within the first 7 days of working with you.
4. (Effort & Sacrifice) Your offer requires significantly less time, effort, or risk from the client than solving the problem themselves.
5. (Overall) If you described your offer to a qualified prospect right now, they would feel it was priced fairly or even cheap relative to the value.

### Result Bands

| Score | Band | Label |
|-------|------|-------|
| 20-25 | Scaling | Strong offer: optimise delivery and scale |
| 12-19 | Proving | Moderate offer: one or two specific levers to pull |
| 5-11 | Aligning | Weak offer: rebuild before scaling lead generation |

### Mailchimp Configuration
- **Band tags**: `ghs-offer-scaling` / `ghs-offer-proving` / `ghs-offer-aligning`
- **Journey**: "Offer Strength Journey"
- **Weak CTA**: "Build Your Irresistible Offer" workshop
- **Moderate CTA**: Offer Design worksheet download
- **Strong CTA**: Growth System Audit (cross-sell to App 1)

---

## App 4: Core Four Readiness

**Mode**: A (Single concept, 5 questions)
**Netlify site name**: `ghs-corefour`
**Display name**: "GPS-AI Lead Generation Readiness Check"
**Concept**: Which lead generation channels are you ready to activate?
**Target audience**: Business owners wanting to build a lead generation system

### Five Questions

1. You are in regular, personal contact with people in your industry who know and trust you — and you reach out with value at least weekly.
2. You publish content (posts, articles, videos, or emails) at least 3 times per week to an audience of your ideal clients.
3. You have a specific list of people (not just a general market) you could approach with a relevant, personalised outreach message this week.
4. You have validated that your offer converts from organic/warm activity before spending money on advertising.
5. You have at least one active formal or informal referral relationship with someone who regularly sends you leads.

### Result Bands + Channel Recommendations

| Score | Band | Label | Recommended next channel |
|-------|------|-------|-------------------------|
| 20-25 | Scaling | Multi-channel ready | Activate cold outreach or paid ads (whichever fits avatar) |
| 12-19 | Proving | Core channels building | Deepen warm outreach + content before adding new |
| 5-11 | Aligning | Channel 1 only | Master warm outreach and content first |

### Mailchimp Configuration
- **Band tags**: `ghs-corefour-scaling` / `ghs-corefour-proving` / `ghs-corefour-aligning`
- **Journey**: "Core Four Readiness Journey"
- **Low CTA**: "Your Lead Generation Machine" webinar (free)
- **Mid CTA**: Core Four workbook + 30-day plan
- **High CTA**: Growth System Audit (cross-sell to App 1)

---

## Cross-App Journey Architecture

The four apps form a connected funnel:

```
App 2 (Ideal Client Finder)
  → High score → App 3 (Offer Strength Scorer)
  
App 3 (Offer Strength Scorer)
  → High score → App 4 (Core Four Readiness)
  
App 4 (Core Four Readiness)
  → High score → App 1 (Growth System Audit)
  
App 1 (Growth System Audit)
  → Any score → Book strategy session
```

All apps tag the same Mailchimp contact progressively. A contact who completes all 4 apps is the highest-qualified prospect — tag: `ghs-all-four-complete`. Trigger: direct personal outreach from Andrew within 24 hours.

---

## Build Sequence Recommendation

Deploy in this order (each validates and feeds the next):
1. Growth System Audit (App 1) — master diagnostic, broadest appeal
2. Offer Strength Scorer (App 3) — solves most acute pain for business owners
3. Ideal Client Finder (App 2) — complements App 3
4. Core Four Readiness (App 4) — completes the ecosystem

---

## App 5: LTV Impact Calculator

**Mode**: React artifact (interactive inputs — not a Netlify scored app, but a lead-gated tool)
**Netlify site name**: `ghs-ltv-calculator`
**Display name**: "GPS-AI Client Value Calculator"
**Concept**: What is the revenue impact of improving the quality of your client base?
**Target audience**: Business owners who want to understand the financial case for better avatar selection

### Interaction Model
- User inputs: current clients, current LTV, current acquisition cost, current margin
- User inputs: target LTV (from their avatar work or aspirational benchmark)
- Tool calculates: revenue impact, margin improvement, max acquisition budget, payback period
- Results displayed with before/after bar chart
- Lead gate appears before showing full model results

### Lead gate fields
First name, email, business name, current annual revenue range

### Result output
Not a score — a personalised financial model. Shows:
- Revenue uplift ($)
- Margin improvement (%)
- Maximum viable acquisition cost at 6:1 LTV:CAC ratio
- Comparison to Hormozi's Gym Launch benchmark

### Mailchimp Configuration
- **Tag on gate completion**: `ghs-ltv-calculated`
- **Email 1** (immediate): "Your client value model — and what to do with it"
- **Email 2** (Day 3): Growth System Audit CTA ("see which system dimensions are holding your LTV back")
- **Email 3** (Day 7): "Build Your Irresistible Offer" workshop CTA

Full revenue impact model → `references/revenue-impact.md`

---

## App 6: Offer Comparison Tool

**Mode**: A (Single concept, 10 questions — 5 on current offer, 5 on Grand Slam criteria)
**Netlify site name**: `ghs-offer-gap`
**Display name**: "GPS-AI Offer Gap Finder"
**Concept**: How does your current offer compare to a Grand Slam Offer on the Hormozi value equation?
**Target audience**: Business owners who have an offer but aren't converting at the rate they want

### Ten Questions (Agree/Disagree or 1–5 scale)

*Current offer reality (5 Qs)*:
1. A qualified stranger can understand exactly what they'll get from your offer in 10 seconds.
2. Your offer name communicates an outcome, not a process or a list of features.
3. Clients regularly tell you they feel they got more value than they paid for.
4. Your pricing is based on the result you deliver, not the time you spend delivering it.
5. You have at least 3 specific, measurable case studies where clients achieved the promised result.

*Grand Slam criteria (5 Qs)*:
6. Clients experience a meaningful first win within their first 7 days of working with you.
7. You actively reduce the amount of work, effort, or expertise the client needs to provide.
8. Your offer includes something that removes or significantly reduces the financial risk for the buyer.
9. The gap between what clients pay and the economic value they receive is obvious and large.
10. You could raise your price by 50% tomorrow and your best clients would still say yes.

### Result Bands

| Score | Band | Label | Interpretation |
|-------|------|-------|---------------|
| 40-50 | Scaling | Grand Slam offer | Optimise proof and scale. |
| 28-39 | Proving | Solid offer, gaps identified | Two or three specific levers to pull. |
| Below 28 | Aligning | Weak or not yet defined | Rebuild before generating more leads: AVATAR and OFFER modes first. |

### Mailchimp Configuration
- **Band tags**: `ghs-offer-gap-scaling` / `ghs-offer-gap-proving` / `ghs-offer-gap-aligning`
- **Email 1**: Score reveal + the specific Value Equation lever to focus on
- **Email 2** (Day 3): "Build Your Irresistible Offer" workshop details
- **Email 3** (Day 7): Free Offer Design Worksheet download + CTA

---

## App 7: Avatar Qualifier (Internal Sales Tool)

**Mode**: A (5 questions — internal use, not public-facing)
**Netlify site name**: `ghs-qualifier` (private, not promoted)
**Display name**: "GPS-AI Lead Qualifier"
**Concept**: Does this inbound enquiry match our ideal avatar criteria?
**Target audience**: Andrew's BD process — used internally on inbound leads before booking calls

### Five Questions (Yes/No or Met/Not Met)

These questions are derived from Andrew's avatar profile — update as avatar evolves.
*Placeholder criteria — replace with actual GPS-AI avatar qualifiers:*

1. The prospect's business generates ≥$3M in annual revenue.
2. The prospect is in a leadership role (CEO, MD, COO, CTO, or board member).
3. The prospect has expressed a specific AI-related problem or opportunity (not just "interested in AI").
4. The prospect has an existing team or budget to implement recommendations (not just seeking free advice).
5. The prospect operates in an industry GPS-AI has demonstrated results in or deep knowledge of.

### Result
- **5/5**: Priority lead — book discovery call immediately. Tag: `ghs-qualifier-priority`
- **3–4/5**: Qualify further — one clarifying question before booking. Tag: `ghs-qualifier-warm`
- **Below 3**: Decline gracefully or redirect to lower-touch asset. Tag: `ghs-qualifier-nomatch`

### No Mailchimp journey for this app
This is an internal decision support tool, not a lead generation asset. Results stored in CRM notes.

---

## Complete Mailchimp Tagging Taxonomy

### Source Tags (how they entered the ecosystem)

| Tag | Source |
|-----|--------|
| `ghs-app-audit` | Completed Growth System Audit app |
| `ghs-app-avatar` | Completed Ideal Client Finder app |
| `ghs-app-offer` | Completed Offer Strength Scorer app |
| `ghs-app-corefour` | Completed Core Four Readiness app |
| `ghs-app-ltv` | Completed LTV Calculator |
| `ghs-app-offergap` | Completed Offer Gap Finder |
| `ghs-webinar-leads` | Attended Lead Generation Machine webinar |
| `ghs-webinar-leads-replay` | Watched replay only |
| `ghs-workshop-avatar` | Attended Find Your Best Client workshop |
| `ghs-workshop-offer` | Attended Build Your Irresistible Offer workshop |
| `ghs-workshop-audit` | Attended Growth System Audit session |
| `ghs-keynote-[event]` | Scanned QR at keynote (replace [event] with event name) |
| `ghs-content-[post-id]` | Opted in via specific content piece |
| `ghs-referral` | Referred by existing client or partner |

### Band Tags (outcome of each scored app)

| Tag | Meaning |
|-----|---------|
| `ghs-audit-scaling` / `-proving` / `-aligning` | Growth System Audit: 28-35 / 20-27 / under 20 |
| `ghs-avatar-scaling` / `-proving` / `-aligning` | Ideal Client Finder: aligned / focused but stuck / scattered |
| `ghs-offer-scaling` / `-proving` / `-aligning` | Offer Strength Scorer: strong / moderate / weak |
| `ghs-offer-gap-scaling` / `-proving` / `-aligning` | Offer Comparison Tool: Grand Slam / solid with gaps / weak or undefined |
| `ghs-corefour-scaling` / `-proving` / `-aligning` | Core Four Readiness: multi-channel / building / channel 1 only |
| `ghs-ltv-calculated` | LTV Calculator completed |
| `ghs-qualifier-priority` | Internal qualifier: priority lead |
| `ghs-qualifier-warm` | Internal qualifier: warm, needs follow-up |
| `ghs-qualifier-nomatch` | Internal qualifier: not a match |

Clear an app's earlier band tag before applying the new one, so a retest restarts the Journey (the `netlify-diagnostic-app-builder` pattern).

### Progression Tags (cross-app engagement)

| Tag | Meaning |
|-----|---------|
| `ghs-two-apps-complete` | Completed any 2 apps |
| `ghs-three-apps-complete` | Completed any 3 apps |
| `ghs-four-apps-complete` | Completed any 4 apps |
| `ghs-all-four-complete` | Completed all 4 public apps — highest priority prospect |

**Trigger on `ghs-all-four-complete`**: Personal outreach from Andrew within 24 hours. This contact is maximally self-qualified and maximally warm.

### Lead Scoring (cumulative)

Score contacts by tag accumulation to prioritise outreach:

| Action | Points |
|--------|--------|
| Any app completed | +10 |
| Audit app completed | +15 (highest intent) |
| LTV calculator completed | +10 |
| Webinar attended (live) | +15 |
| Webinar replay only | +5 |
| Workshop attended | +20 |
| Keynote QR scanned | +5 |
| Content opt-in | +5 |
| Referral source | +20 |
| Any `-scaling` band tag | +10 |
| Any `-aligning` band tag | +0 (nurture only, not sales-ready) |

**Priority threshold**: Contacts scoring ≥40 points → sales-ready → personal outreach.
**Nurture threshold**: 15–39 points → continue nurture sequence.
**Re-engagement**: <15 points after 60 days → re-engagement email then suppress if no response.
