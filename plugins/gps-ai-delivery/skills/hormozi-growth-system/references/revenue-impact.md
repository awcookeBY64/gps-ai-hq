# Revenue Impact Model

Used in CALCULATE mode. Makes the abstract impact of avatar selection and LTV improvement
numerically concrete. Use as an internal planning tool (Context A), a client deliverable
(Context B), or an interactive React artifact (Context C).

---

## Model 1: The LTV Upgrade Calculator

**Question answered**: "What is the revenue impact of improving the quality of our client base?"

### Inputs

| Variable | Current | Target |
|----------|---------|--------|
| Number of active clients | | |
| Average annual revenue per client | $____ | $____ |
| Average client LTV (total relationship value) | $____ | $____ |
| Average acquisition cost per client | $____ | $____ |
| Gross margin % | ____% | ____% |
| Annual new clients acquired | | |

### Calculations

**Step 1 — Current state annual economics**
- Total annual revenue = Active clients × Annual revenue per client = $____
- Annual acquisition spend = New clients × Acquisition cost = $____
- Annual gross profit = Revenue × Margin % = $____
- Net contribution = Gross profit − Acquisition spend = $____

**Step 2 — Target state (better avatar, higher LTV)**
- Revenue uplift = (Target annual revenue per client − Current) × Active clients = $____
- Acquisition cost increase (if targeting better clients costs more): $____
- Net improvement = Revenue uplift − Additional acquisition cost (at margin) = $____

**Step 3 — Payback period**
- If acquisition cost increases, when does the LTV improvement pay back the increased cost?
- Payback months = Acquisition cost increase ÷ (Monthly LTV uplift × Margin %)

### Hormozi Benchmarks to Anchor the Conversation

| Benchmark | Context |
|-----------|---------|
| Gym Launch LTV: $45k vs competitors at $6-8k | Same market, 6–8× LTV difference from avatar selection alone |
| "Replace bottom 80% with high spenders → 5× revenue" | Pareto on steroids; doesn't require more clients |
| $5k to acquire $45k LTV >> $1k to acquire $5k LTV | Always calculate at LTV level, never deal size |
| Competitors had high churn, low NPS, generic advice | Direct consequence of serving wrong avatar |
| GPS-AI goal: replicate the Vista Private Equity method | Score + sort + cut low-value + double high-value |

---

## Model 2: The "Replace the 80%" Scenario

**Question answered**: "What if we only worked with clients like our best 20%?"

This is the most powerful scenario to run because it makes the opportunity cost of bad-fit clients visible.

### Setup

Identify current client base split:
- Top 20% clients: ____ clients, avg LTV $____, avg annual revenue $____
- Bottom 80% clients: ____ clients, avg LTV $____, avg annual revenue $____

### Scenario A: Replace bottom 80% with clients matching top 20% profile

| Metric | Current | Scenario A | Change |
|--------|---------|-----------|--------|
| Total clients | ____ | ____ (same) | — |
| Average LTV | $____ | $____ (top-20 LTV) | +____% |
| Total annual revenue | $____ | $____ | +$____ |
| Gross margin (higher for better clients) | ____% | ____% | +____pts |
| Support/service cost (lower for better clients) | $____ | $____ | −$____ |
| **Net profit contribution** | $____ | $____ | **+$____** |

**Key insight**: Margins are disproportionately affected. A 6–8× LTV difference doesn't produce a 6–8× margin difference — it produces a dramatically larger margin difference because costs don't scale proportionally with better clients.

### Scenario B: Same revenue, fewer better clients

Sometimes the goal isn't growth — it's the same revenue with half the clients (and half the operational complexity).

| Metric | Current | Scenario B |
|--------|---------|-----------|
| Annual revenue target | $____ | $____ (same) |
| Required client LTV (target) | $____ | $____ (higher) |
| Number of clients needed | ____ | ____ (fewer) |
| Reduction in operational complexity | — | ____% |
| Margin improvement | — | +____% |

---

## Model 3: The Acquisition Cost Leverage Model

**Question answered**: "How much more can we afford to spend acquiring better clients?"

### The Core Equation

If current LTV = $8k and acquisition cost = $1k → 8:1 return
If target LTV = $45k, how much can we spend on acquisition and still hit a target return?

| Target return ratio | Max acquisition cost at $45k LTV |
|--------------------|----------------------------------|
| 9:1 (same as current) | $5,000 |
| 6:1 (acceptable) | $7,500 |
| 4:1 (minimum viable) | $11,250 |

**Implication**: You can spend 5–11× more acquiring better clients and still match or exceed current ROI. This unlocks channels (paid ads, high-end events, dedicated BD) that were previously "too expensive."

---

## Model 4: The Content Investment ROI Model

**Question answered**: "What's the return on investing in content for Core Four channel #2?"

Content is not a cost — it's a lead generation asset that compounds.

### Inputs

| Variable | Value |
|----------|-------|
| Hours per week on content (posts + long-form) | ____ hrs |
| Effective hourly rate (Andrew's time) | $____ |
| Weekly content cost | $____ |
| Average engaged leads per month from content | ____ |
| Lead → client conversion rate | ____% |
| Average client LTV | $____ |

### Monthly content ROI

- Monthly content cost = Weekly cost × 4.3 = $____
- Monthly clients from content = Leads × Conversion rate = ____
- Monthly LTV generated = Clients × LTV = $____
- Monthly ROI = LTV generated ÷ Content cost = ____:1

**Compounding note**: Content compounds. Week 1 content continues generating leads in months 3, 6, and 12. The ROI calculation above underestimates true return — it only counts the current month's output. An asset-based model (where each piece of content has an ongoing yield) better represents the true economics.

---

## Interactive Calculator Spec (Context C — React Artifact)

To build this as an interactive tool:

**Inputs** (sliders or number fields):
- Current clients, current LTV, current acquisition cost, current margin
- Target LTV (from avatar analysis)

**Outputs** (update in real-time):
- Revenue impact ($)
- Margin improvement (%)
- Max allowable acquisition spend (at 6:1 LTV:CAC)
- Months to payback (if acquisition cost increases)

**Visual elements**:
- Before/after bar chart (revenue, margin)
- LTV vs competitor benchmark line
- "Replace the 80%" toggle that recalculates with a single switch

**Lead gate**: Capture email before showing full results → Mailchimp tag `ghs-ltv-calculated`

**CTA**: "Book a Growth System Audit to build a plan around these numbers" → Calendly link

---

## When to Use Each Model

| Situation | Best model |
|-----------|-----------|
| Client asks "why does avatar matter?" | Model 2 (Replace the 80%) |
| Client is worried about raising prices | Model 1 (LTV Upgrade) |
| Client has a BD budget conversation | Model 3 (Acquisition Cost Leverage) |
| Client questions content ROI | Model 4 (Content Investment ROI) |
| Full internal GPS-AI planning session | All four models |
| Building an interactive tool | React artifact using Model 1 + 2 |
