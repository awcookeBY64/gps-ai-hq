# Financial models

Formulas and methods for the roi-business-case-builder model. Build the model in a Sheets artifact with live formulas so any figure can be changed and the results move.

## Contents
1. Core metrics and formulas
2. Three-scenario model
3. Benefit phasing
4. Discount rate
5. Discounted cash flow
6. Risk-adjusted ROI
7. Sensitivity analysis
8. Reading NPV and IRR
9. Financial summary table

Confidence ratings (HIGH, MEDIUM, LOW) are defined once in `SKILL.md` Step 5. Use that definition.

---

## 1. Core metrics and formulas

**Total cost of ownership (TCO)**
- Year 1 TCO = implementation costs + Year 1 operating costs + change management costs + hidden costs.
- 3-year TCO = Year 1 TCO + Year 2 operating costs + Year 3 operating costs.
- Never present first-year licensing alone as "the investment".

**Annual benefit**
- Annual benefit = the sum of quantified financial benefits across all categories, with phasing applied (section 3).
- Report non-financial benefits separately. Add them to the financial total only when they have been monetised with an explicit method.

**Net benefit**
- Net benefit (Year N) = annual benefit (Year N) - annual operating cost (Year N).
- Cumulative net benefit = sum of net benefit for Years 1 to N - implementation cost.

**Payback period**
- Payback (months) = implementation cost / average monthly net benefit after ramp-up.
- Count from the month implementation costs are incurred. Use base case figures and state conservative payback separately.
- **Acceptance rule (the only one this skill uses):** under 18 months is comfortable for a CFO; under 36 months is acceptable to most boards; over 36 months needs a stated strategic justification.

**3-year ROI %**
- ROI % = (cumulative 3-year net benefit / total 3-year investment) x 100.
- Report beside the dollar figure, for all three scenarios.

**Net present value (NPV)**
- NPV = sum of [net cash flow (Year N) / (1 + r)^N] - initial investment, where r is the discount rate from section 4.
- NPV above 0 creates value at that rate. NPV below 0 with strategic value: flag it and quantify the strategic options separately.

**Internal rate of return (IRR)**
- IRR = the discount rate at which NPV = 0.
- Use for investments over $250K or multi-year commitments. Always show it beside NPV; IRR alone misleads when cash flow timing is unusual.
- IRR above the client's hurdle rate = financially viable.

---

## 2. Three-scenario model

Always model all three. Never present one scenario as "the" result.

| Metric | Conservative | Base | Optimistic |
|---|---|---|---|
| Benefit modifier | 60% of base | 100% | 130% of base |
| Cost modifier | 120% of estimate | 100% | 90% of estimate |
| Year 1, 2, 3 benefit (phased) | $ | $ | $ |
| Total 3-year benefit | $ | $ | $ |
| Total 3-year TCO | $ | $ | $ |
| Cumulative net benefit | $ | $ | $ |
| Payback | months | months | months |
| 3-year ROI % | % | % | % |
| 3-year NPV (at the rate used) | $ | $ | $ |

Narrative line: "Even in the conservative scenario, this initiative pays back within [N] months and returns [X] net over three years. The base case, which rests on [named assumptions], returns [Y]."

---

## 3. Benefit phasing

Default phasing (use unless the client has evidence for different rates):

| Period | Share of full annual benefit | Why |
|---|---|---|
| Year 1 | 35% | Ramp-up, change lag, adoption curve, integration settling |
| Year 2 | 85% | Use embedded, processes improved, most adoption complete |
| Year 3 | 105% | Compounding efficiency, wider use |

Adjusting:
- Faster Year 1 ramp is justified by an out-of-the-box SaaS tool, high user motivation, an experienced implementation partner or prior AI use.
- Slower Year 1 ramp is needed for complex integration, low digital maturity, a large workforce, a regulated environment or cultural resistance.
- Record the reason for any change in the assumption register.

**Quarterly phasing within Year 1** (for a Rapid Estimate or a detailed model). The quarters must average to the Year 1 figure:

| Quarter | Share of full annual benefit |
|---|---|
| Q1 | 5% (implementation; little live use) |
| Q2 | 25% (early adopters) |
| Q3 | 45% (broader rollout) |
| Q4 | 65% (approaching normal operation) |
| **Year 1 average** | **(5 + 25 + 45 + 65) / 4 = 35%** |

If the client's plan has no live use in Q1, use their quarters and let the Year 1 figure follow from the average (for example 0, 15, 35 and 60% average 27.5%, not 35%).

---

## 4. Discount rate

1. Ask for the client's hurdle rate (the required rate of return the board uses to approve investments) or its cost of capital. Use it if they have one.
2. If not, use **10%** as the base rate and show NPV at **8% and 12%** beside it as a sensitivity.
3. State in the summary which rate was used and where it came from, and record it in the assumption register.

---

## 5. Discounted cash flow

1. Set the timeline: Year 0 (implementation) to Year 3, longer for infrastructure.
2. Outflows: Year 0 = implementation; Years 1 to 3 = operating costs.
3. Inflows: phased benefits from section 3.
4. Net cash flow per year = inflows - outflows.
5. Discount factor = 1 / (1 + r)^n.
6. NPV = the sum of discounted net cash flows.

Sample layout at the 10% default (repeat the discount columns at 8% and 12%, or at the client's hurdle rate):

| Year | Outflow | Inflow | Net cash flow | Factor at 10% | Discounted |
|---|---|---|---|---|---|
| 0 | Implementation | $0 | Negative | 1.000 | Negative |
| 1 | Operating | 35% of benefit | +/- | 0.909 | +/- |
| 2 | Operating | 85% of benefit | Positive | 0.826 | Positive |
| 3 | Operating | 105% of benefit | Positive | 0.751 | Positive |
| **NPV** | | | | | **Sum** |

Factors at 8%: 0.926, 0.857, 0.794. At 12%: 0.893, 0.797, 0.712.

---

## 6. Risk-adjusted ROI

Default probability weights (adjust to the client and record them as assumptions):
- Conservative 25%, Base 55%, Optimistic 20%.

Risk-adjusted ROI = (Conservative ROI x 0.25) + (Base ROI x 0.55) + (Optimistic ROI x 0.20). Risk-adjusted NPV uses the same weights.

Raise the conservative weight for low AI maturity, complex integration, a history of overruns or high change risk. Raise the optimistic weight for strong sponsorship, earlier successful pilots, motivated users or an experienced vendor.

---

## 7. Sensitivity analysis

Pick the three to five assumptions the model is most sensitive to. For each, show the base value and the 3-year ROI with the assumption 20% worse and 20% better.

Usual candidates: time saving %, adoption rate at 12 months, implementation overrun %, platform cost, revenue impact (if any; the most uncertain).

| Assumption | Base | 20% worse | 20% better | Sensitivity |
|---|---|---|---|---|
| Time saving | 25% | ROI falls to X% | ROI rises to Y% | High |

Rule: if one assumption moving 20% turns NPV negative, it is a **critical assumption**: it must be validated before board submission, and the case says so.

---

## 8. Reading NPV and IRR

- NPV above 0: creates value at the chosen rate. NPV of 0: returns exactly the hurdle rate. NPV below 0 with strategic value: needs a qualitative case.
- IRR above the hurdle rate: financially accretive. High IRR with short payback: strong case. High IRR with long payback: strong long-term case, cash-flow risk.
- Always pair IRR with the dollar NPV: 40% IRR on $50K is not 40% IRR on $2M.

---

## 9. Financial summary table

Use in every mode, populated from the three-scenario model (in the Sheets model and in the document):

| | Conservative | Base | Optimistic |
|---|---|---|---|
| Total investment (3-year TCO) | $ | $ | $ |
| Year 1, 2, 3 net benefit | $ | $ | $ |
| 3-year net benefit | $ | $ | $ |
| Payback | months | months | months |
| 3-year ROI | % | % | % |
| 3-year NPV at [rate used] | $ | $ | $ |
| NPV at 8% and 12% (when no hurdle rate) | $ / $ | $ / $ | $ / $ |
| Risk-adjusted NPV | $ (weighted) | | |

Header lines: initiative, organisation, analysis date, horizon (3 years), discount rate and its source. Footer lines: one-sentence recommendation (base case) and overall confidence (HIGH, MEDIUM or LOW, from the assumption register).
