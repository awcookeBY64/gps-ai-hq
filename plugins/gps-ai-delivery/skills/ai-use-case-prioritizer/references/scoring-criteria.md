# Scoring Criteria Reference

Detailed rubrics for the nine-criteria assessment that prepares use cases for Gate 1 (approval to pilot).

## Contents
1. Scoring scale
2. The nine criteria, each with its rubric and probe question
3. Example scoring: two common use cases (recalculated)
4. Weighting rationale

When information is missing, score 2 and flag it as an assumption to confirm (see `SKILL.md` Step 2).

## Scoring Scale

| Score | Label | Meaning |
|-------|-------|---------|
| 5 | Excellent | Ideal conditions, clear advantage |
| 4 | Good | Strong position, minor gaps |
| 3 | Adequate | Workable, some concerns |
| 2 | Weak | Significant gaps, risks |
| 1 | Poor | Major blockers, not ready |

---

## 1. Business Value (20%)

**Measures**: Revenue, cost, risk, or customer experience impact

| Score | Criteria |
|-------|----------|
| 5 | >$500K annual impact OR critical risk mitigation OR transformative CX |
| 4 | $100-500K impact OR significant risk reduction OR major CX improvement |
| 3 | $25-100K impact OR moderate risk/CX benefit |
| 2 | <$25K impact OR unclear value articulation |
| 1 | No quantifiable benefit OR negative ROI likely |

**Probe**: "What's the dollar value of solving this? What happens if we don't?"

---

## 2. Strategic Alignment (15%)

**Measures**: Fit with stated organisational priorities and direction

| Score | Criteria |
|-------|----------|
| 5 | Directly supports top 3 strategic priorities |
| 4 | Supports strategic priority, clear exec sponsorship |
| 3 | Aligns with general direction, no explicit priority link |
| 2 | Tangential to strategy, weak sponsorship |
| 1 | Conflicts with strategic direction OR no sponsor |

**Probe**: "Which strategic initiative does this support? Who's the executive sponsor?"

---

## 3. Data Readiness (15%)

**Measures**: Data quality, accessibility, and availability for AI use

| Score | Criteria |
|-------|----------|
| 5 | Data exists, clean, accessible, documented, no privacy issues |
| 4 | Data available, minor quality issues, clear remediation path |
| 3 | Data exists but quality/access gaps requiring 2-4 weeks work |
| 2 | Significant data gaps, 1-3 months to remediate |
| 1 | Data doesn't exist OR major privacy/legal blockers |

**Probe**: "Where's the data? Who owns it? When was it last cleaned? Any PII?"

---

## 4. Operational Friction (10%)

**Measures**: Current pain severity and frequency

| Score | Criteria |
|-------|----------|
| 5 | Daily pain, highly manual, error-prone, complaints frequent |
| 4 | Weekly pain, significant manual effort, known quality issues |
| 3 | Monthly friction, moderate manual work |
| 2 | Occasional annoyance, manageable current state |
| 1 | No real pain, "nice to have" only |

**Probe**: "How often does this hurt? What happens when it goes wrong?"

---

## 5. Technical Feasibility (10%)

**Measures**: System integration complexity and technical risk

| Score | Criteria |
|-------|----------|
| 5 | Standard integrations, proven patterns, existing APIs |
| 4 | Minor custom work, well-understood systems |
| 3 | Moderate integration, 1-2 systems, some unknowns |
| 2 | Complex integration, legacy systems, significant unknowns |
| 1 | No integration path OR requires major system changes |

**Probe**: "What systems are involved? Are there APIs? Who maintains them?"

---

## 6. Governance Fit (10%)

**Measures**: Risk tier appropriateness and control readiness

| Score | Criteria |
|-------|----------|
| 5 | Tier 1 (low risk), existing controls sufficient |
| 4 | Tier 1-2, minor control additions needed |
| 3 | Tier 2, governance framework exists, needs adaptation |
| 2 | Tier 2-3, significant governance build required |
| 1 | Tier 3 with no governance infrastructure |

**Probe**: "Who makes decisions based on this? What happens if it's wrong?"

---

## 7. Capability Readiness (10%)

**Measures**: Team skills and adoption capacity

| Score | Criteria |
|-------|----------|
| 5 | Team AI-literate, change-ready, champions identified |
| 4 | Basic AI understanding, positive attitude, some training needed |
| 3 | Mixed readiness, targeted training required |
| 2 | Low AI literacy, resistance signals, significant capability gap |
| 1 | Active resistance OR no identifiable user base |

**Probe**: "Who will use this daily? What's their AI comfort level?"

---

## 8. Implementation Effort (5%)

**Measures**: Time, resources, and dependencies required

| Score | Criteria |
|-------|----------|
| 5 | 1-4 weeks, internal resources only, no dependencies |
| 4 | 1-2 months, minor external support, few dependencies |
| 3 | 2-3 months, some external resources, manageable dependencies |
| 2 | 3-6 months, significant external support, complex dependencies |
| 1 | >6 months OR major organisational change required |

**Probe**: "What's blocking us from starting tomorrow? Who else needs to be involved?"

---

## 9. Quick Win Potential (5%)

**Measures**: Visibility and speed to demonstrable value

| Score | Criteria |
|-------|----------|
| 5 | Value visible within 2 weeks, high visibility, compelling demo |
| 4 | Value within 4-6 weeks, good stakeholder visibility |
| 3 | Value in 2-3 months, moderate visibility |
| 2 | Value takes 4-6 months, limited visibility |
| 1 | No early wins possible, long time to any visible value |

**Probe**: "What's the first thing we could show the CEO? When?"

---

## Example Scoring: Common Use Cases

Each example shows the weighted total (used to rank) and the impact and feasibility scores (used to place the quadrant). Formulas are in `references/quadrant-logic.md`.

### Document Summarisation (Internal Reports)
| Criterion | Score | Weight | Contribution | Rationale |
|-----------|-------|--------|--------------|-----------|
| Business Value | 3 | 20% | 0.60 | Time savings, moderate impact |
| Strategic Alignment | 3 | 15% | 0.45 | Supports productivity, not a core priority |
| Data Readiness | 4 | 15% | 0.60 | Documents exist, accessible |
| Operational Friction | 4 | 10% | 0.40 | Weekly pain point |
| Technical Feasibility | 5 | 10% | 0.50 | Standard AI capability |
| Governance Fit | 5 | 10% | 0.50 | Tier 1, internal use only |
| Capability Readiness | 4 | 10% | 0.40 | Users ready, minimal training |
| Implementation Effort | 5 | 5% | 0.25 | Quick set-up |
| Quick Win Potential | 5 | 5% | 0.25 | Demo in days |
| **Weighted Total** | | | **3.95** | |

- Impact = (3x20 + 3x15 + 4x10) / 45 = 145 / 45 = **3.22**
- Feasibility = (4x15 + 5x10 + 4x10 + 5x5) / 40 = 175 / 40 = **4.38**
- **Quadrant: Opportunistic** (impact below 3.5, feasibility 3.5 or more). A high total does not make a Priority Pilot: easy to do, but limited value. A good Phase 1 supplement if there is bandwidth, not a lead pilot.

### Customer Churn Prediction
| Criterion | Score | Weight | Contribution | Rationale |
|-----------|-------|--------|--------------|-----------|
| Business Value | 5 | 20% | 1.00 | High revenue impact |
| Strategic Alignment | 5 | 15% | 0.75 | Core to growth strategy |
| Data Readiness | 3 | 15% | 0.45 | Data exists but scattered |
| Operational Friction | 3 | 10% | 0.30 | Currently reactive |
| Technical Feasibility | 3 | 10% | 0.30 | CRM integration needed |
| Governance Fit | 3 | 10% | 0.30 | Tier 2, customer data |
| Capability Readiness | 3 | 10% | 0.30 | Sales team needs training |
| Implementation Effort | 3 | 5% | 0.15 | 2-3 month build |
| Quick Win Potential | 2 | 5% | 0.10 | Takes time to validate |
| **Weighted Total** | | | **3.65** | |

- Impact = (5x20 + 5x15 + 3x10) / 45 = 205 / 45 = **4.56**
- Feasibility = (3x15 + 3x10 + 3x10 + 3x5) / 40 = 120 / 40 = **3.00**
- **Quadrant: Strategic Investment** (impact 3.5 or more, feasibility below 3.5). The blocker is data readiness: plan a data remediation sprint, then pilot in Phase 2.

---

## Weighting Rationale

| Category | Criteria | Combined Weight |
|----------|----------|-----------------|
| **Value** | Business Value, Strategic, Friction | 45% |
| **Feasibility** | Data, Technical, Capability, Effort | 40% |
| **Risk/Speed** | Governance, Quick Win | 15% |

This balances "Is it worth doing?" (Value) with "Can we do it?" (Feasibility) and "Should we do it now?" (Risk/Speed). Three groups, matching GPS-AI's odd-numbers rule.
