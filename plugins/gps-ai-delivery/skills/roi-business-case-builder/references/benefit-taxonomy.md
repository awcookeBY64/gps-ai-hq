# Benefit taxonomy

The benefits an AI business case should consider, and how to put a number on each.

## Contents
1. Financial benefits
2. Non-financial benefits
3. How to quantify a benefit
4. Commonly overclaimed benefits

Benchmark figures live in `references/assumption-library.md` only. Confidence ratings are defined once in `SKILL.md` Step 5.

Both parent categories appear in every case. Leaving out non-financial benefits because they are harder to measure undersells the investment. Monetise a non-financial benefit only where there is a defensible method; otherwise report it in words with supporting indicators.

---

## 1. Financial benefits

### 1.1 Labour efficiency

Time recovered by automating or assisting repetitive, rules-based or data-heavy tasks.

**Annual saving** = hours saved per FTE per week x productive weeks per year x FTEs affected x loaded hourly cost x adoption rate

- Productive weeks, not 52: see `references/assumption-library.md` section 2 (usually about 44 to 46). Using 52 overstates the saving by about 13%.
- Collect: which tasks change, the share of each FTE's time spent on them, how many FTEs, and the loaded cost per FTE.
- Time saved is not headcount removed. Model it as the value of time redeployed to higher-value work, unless the client has a confirmed workforce plan agreed with HR.

### 1.2 Error reduction and rework avoided

**Annual saving** = current error rate x volume processed x cost per error x reduction factor

Cost per error includes rework time, escalation cost, penalty or liability cost, and churn attributed to the error (lifetime value x churn rate, if known).

### 1.3 Revenue acceleration or expansion

The most uncertain category: include it only with a direct, defensible causal link.

Defensible examples:
- A shorter sales cycle from faster proposals (deal size x cycle-time reduction x win-rate change, from the client's sales data).
- Faster onboarding bringing revenue recognition forward.
- Better upsell or cross-sell conversion (from actual conversion data).
- Capacity: if an operational bottleneck limits revenue and the AI removes it, model the marginal revenue.

Treat with caution, and keep out of the financial model: "market share will grow because of AI", "customers will come because we use AI", long-term positioning.

### 1.4 Cost avoidance

Costs that would have been incurred without the initiative: headcount growth absorbed without new hires, outsourcing brought in-house, penalties avoided, legacy tools retired (net of new licensing). Treat as real value, labelled "cost avoidance" so the CFO sees its nature.

### 1.5 Revenue retained

**Value** = annual revenue at risk x churn reduction % (x lifetime value multiplier, if using a lifetime value model)

Proxies when direct data is missing: an NPS-to-revenue model or a resolution-time-to-retention link (see `references/assumption-library.md` section 6; LOW until a named, dated source is verified).

---

## 2. Non-financial benefits

### 2.1 Strategic options

Capabilities and infrastructure that make the next AI initiative cheaper and less risky. Wording: "This initiative establishes [data infrastructure, AI governance, team capability, vendor relationship] that reduces the cost and timeline of the next initiative by an estimated [X]%." Monetise only when a specific next initiative is named.

### 2.2 Competitive position

Faster time to market, better customer experience, capability competitors cannot quickly copy. Use specific, verifiable comparisons ("Competitors in this sector already use [capability]; this closes a [N]-month gap"). Avoid "we will be more competitive".

### 2.3 Employee experience and retention

**Value** = turnover reduction x headcount x average replacement cost.
Replacement cost is often quoted at 50-200% of annual salary depending on the role; use 75% for professional roles in an Australian SME as a conservative LOW figure, [source needed], unless the client knows its own cost.

### 2.4 Organisational learning and capability

List the capabilities gained (data literacy, prompting, AI governance, change experience). They lower the cost of later initiatives and help attract talent.

### 2.5 Risk reduction

**Expected value** = probability of the adverse event x cost of the event x reduction factor.
Use the regulator's current published figures (see `references/assumption-library.md` section 7) or report the reduction in words with indicative costs.

### 2.6 Data and intellectual capital

Describe the asset (for example "a labelled dataset of [N] records"). Note reuse. Do not monetise without a specific commercialisation path.

---

## 3. How to quantify a benefit

1. **Identify** the category: financial or non-financial.
2. **Choose the method:** measured directly, or through a proxy.
3. **Gather the inputs:** client data first; library figures only where client data is missing.
4. **Rate confidence** using the one definition in `SKILL.md` Step 5 (client data HIGH; named, dated, verified source MEDIUM; everything else LOW).
5. **Phase it:** apply the phasing in `references/financial-models.md` section 3. Never full benefit in Year 1.
6. **Record it** in the assumption register. Every number has a trail.

---

## 4. Commonly overclaimed benefits

Never include these without the client's explicit validation:
1. **"AI will 10x our productivity."** No credible task-level evidence. Use task-specific savings.
2. **"We will eliminate [X] roles."** Only with a confirmed workforce plan that meets Fair Work obligations. Default to "time redeployed to higher-value work".
3. **"Customers will pay more because we use AI."** Context-dependent. A strategic note, not a financial input.
4. **"AI will reduce errors to zero."** AI brings different errors. Model "from X% to Y%".
5. **"This will future-proof the business."** Fine for the narrative, not a financial benefit.
6. **Unrelated growth credited to AI.** If the business is growing for other reasons, keep that growth out of the case.
