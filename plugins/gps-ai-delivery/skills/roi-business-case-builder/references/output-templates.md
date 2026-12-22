# Output templates

The five output modes. Each template is the content and order of the deliverable; build it in the format set in section 6 (a Docs document and a Sheets model by default).

## Contents
1. Full Business Case
2. Executive One-Pager
3. CFO Brief
4. 3-Year ROI Narrative
5. Rapid Estimate
6. Formats and delivery

Rules for every template:
- Square brackets are placeholders. Fill them from the client's data and the approved assumption register; never invent a figure, client fact or result.
- "Prepared by", contact details and any call to action come from `gps-ai-contact-and-cta-standards`. Never retype them.
- No GPS-AI fee appears in any template. Fees come from `proposal-generator` with Andrew's approval.
- Board documents (templates 1 to 4) are built only after the verifier check and Andrew's approval of the assumptions (`SKILL.md` Step 6), and go through `gps-ai-brand-qa` last.

---

## 1. Full Business Case

**Purpose:** a complete document for board submission.
**Length:** usually 1,500 to 3,000 words. Write for the director who skims it before the meeting.
**Audience:** board, CEO, CFO, executive committee.
**Standard:** 7/7 on the credibility index before submission.

```
AI INVESTMENT BUSINESS CASE
[Initiative] | [Organisation] | [Date]
[Prepared by line from gps-ai-contact-and-cta-standards]

EXECUTIVE SUMMARY
[Organisation] is recommending an investment of $[X] to implement [initiative].
Based on [use case context], the base case returns $[Y] net over three years,
with payback in [Z] months. The board is asked to [specific decision].

STRATEGIC CONTEXT
Alignment to strategy: [2-3 sentences linking to stated strategic priorities]
Market context: [1-2 sentences on what peers are doing, sourced]
Why now: [what changes in the next 12 months if this is not approved]

THE OPPORTUNITY
Current state: [problem or opportunity, with baseline figures where available]
Proposed solution: [what the AI does, in plain words; who uses it; what changes for them]
Success definition: [3 or 5 measurable outcomes, financial and non-financial]

INVESTMENT SUMMARY
[Financial summary table: financial-models.md section 9]
[Full three-scenario table]

BENEFIT ANALYSIS
Financial benefits: [itemised, with method; Years 1, 2, 3]
Non-financial benefits: [itemised; calculation where monetised, otherwise in words]
Benefit phasing: [35%, 85%, 105% and why, or the adjusted figures and why]

COST ANALYSIS: TOTAL COST OF OWNERSHIP
[Itemised across the seven categories in cost-taxonomy.md]
[One-time or ongoing; confidence for each line; hidden costs named; contingency as % of implementation]

ASSUMPTION REGISTER
[Assumption | Value used | Source (named, dated) | Confidence | Validation action]
[Every high-sensitivity assumption included]
[Note: "All LOW-confidence assumptions are flagged for validation before final approval."]

RISK ASSESSMENT
[3 or 5 key risks with likelihood, impact and mitigation]
[Must include adoption risk, vendor risk, implementation overrun and at least one
AI-specific risk: inaccurate output, bias or data privacy]
[Who is accountable for AI oversight after implementation]

NON-FINANCIAL KPIs
| KPI | Baseline | Year 1 target | Year 2 target | Year 3 target | How measured |
| Time recovered (hours a year) | | | | | |
| Error reduction % | | | | | |
| Adoption rate % | | | | | |
| Employee satisfaction | | | | | |
| Customer experience measure | | | | | |

PRE-SUBMISSION STRESS TEST
Three challenges the board is likely to raise, with answers:
Challenge 1 [character: CFO, CEO, COO, CHRO, CRO, Board Narrator or Change Realist]
Q: "[challenge]"
A: "[answer from the case]"
Challenge 2 [character]
Q / A
Challenge 3 [character]
Q / A

IMPLEMENTATION OUTLINE
[Summarise the client's roadmap horizons (90, 180 and 365 days) from
gps-ai-strategy-roadmap-generator if one exists. If none exists, give a short
three-part outline (set up and pilot; roll out; embed and extend) and suggest the
roadmap skill.]

RECOMMENDATION AND DECISION REQUESTED
Recommendation: [approve; approve with conditions; defer pending X; or decline, with reasons]
Decision requested: [specific action]
Conditions for approval: [what must be true before work starts]
Next steps if approved: [3 or 5 actions]

APPENDICES
A: Full three-scenario model (link to the Sheets model)
B: Complete assumption register
C: Vendor assessment summary (if applicable)
```

---

## 2. Executive One-Pager

**Purpose:** a one-page conversation starter for senior leaders before a formal meeting. Not a decision document.
**Length:** one page. If it does not fit, cut; do not shrink the font. Readable in 90 seconds.

```
[AI INITIATIVE]
Executive summary | [Date]

THE OPPORTUNITY IN ONE SENTENCE
[Organisation] can [outcome] by [AI capability], reducing [problem] from [now] to [target].

THE NUMBERS (base case)
Investment: $[X] (3-year total cost of ownership)
Annual benefit: $[Y] (at full realisation)
Payback: [Z] months
3-year ROI: [%]
3-year NPV: $[amount] at [rate used and its source]

WHAT CHANGES
For [team or role]: [change and benefit]
For customers: [change and benefit]
For the business: [strategic value in one line]

TOP 3 RISKS AND MITIGATIONS
1. [Risk]: [mitigation in under 10 words]
2. [Risk]: [mitigation]
3. [Risk]: [mitigation]

QUESTIONS TO EXPECT
"How confident are we in these numbers?" [one line on confidence and sources]
"What if adoption is slower?" [one line on the conservative scenario]

DECISION REQUESTED
[Approve the initiative / approve the pilot / approve further scoping]
Full business case: [link]

[Contact line from gps-ai-contact-and-cta-standards, or the client's internal sponsor]
```

---

## 3. CFO Brief

**Purpose:** a finance-led pre-read or stand-alone paper for the finance team.
**Length:** 2 to 3 pages. The model is the main content; narrative is context only.
**Standard:** every number has a source. The CFO will check.

```
CFO BRIEF: [Initiative]
Financial analysis | [Organisation] | [Date]

FINANCIAL SUMMARY
[Financial summary table, all three scenarios: financial-models.md section 9]
Risk-adjusted NPV: $[weighted]
Payback (base): [X] months | Payback (conservative): [Y] months
Discount rate: [client hurdle rate, or 10% with NPV at 8% and 12% shown]

INVESTMENT BREAKDOWN: TOTAL COST OF OWNERSHIP
Year 0 (implementation):
  Software and licensing        $[X]  [confidence]
  Integration                   $[X]  [confidence]
  Change management             $[X]  [confidence]
  Training (design, delivery)   $[X]  [confidence]
  Internal resource             $[X]  [confidence]
  Contingency ([%])             $[X]  [confidence]
  Total Year 0                  $[X]
Year 1, 2, 3 operating          $[X] each
Total 3-year cost of ownership  $[X]

BENEFIT BREAKDOWN
| Benefit | Method | Year 1 | Year 2 | Year 3 | Confidence |
| Labour efficiency | [formula] | $ | $ | $ | |
| Error reduction | [formula] | $ | $ | $ | |
| [Other] | | $ | $ | $ | |
| Total | | $ | $ | $ | |

ASSUMPTION REGISTER (financial assumptions)
[Full table; LOW items flagged for validation]

SENSITIVITY
The model is most sensitive to:
1. [Assumption]: 20% worse, 3-year ROI falls to [Y]%; 20% better, rises to [Z]%
2. [Assumption]: 20% worse, payback extends to [N] months; 20% better, shortens to [N]
Critical assumption to validate before approval: [the one that turns NPV negative]

DISCOUNTED CASH FLOW
[Year 0 to Year 3 at the rate used; NPV; IRR if applicable]

FINANCIAL RECOMMENDATION
This investment [is / is not] financially accretive at [rate] in the base case.
The conservative scenario [supports / does not support] approval on financial
grounds alone. [Where strategic value justifies approval despite a marginal
conservative case, say so and point to the Full Business Case.]

NOTE FOR THE CFO
[1-2 sentences on the assumption to validate before countersigning]
```

---

## 4. 3-Year ROI Narrative

**Purpose:** the financial journey told as a story, for spoken delivery or a leadership briefing alongside the model.
**Length:** 4 to 6 paragraphs.
**Principle:** the numbers earn belief; the narrative wins the room.

```
YEAR 1 - ESTABLISH: BUILDING THE FOUNDATION
In Year 1, [Organisation] invests $[X] to implement [initiative]. This is the
commitment year: the platform bedded in, teams learning and adapting. Full
returns are not expected in Year 1, and the plan says so.
The initiative begins returning value in [area], recovering about [35]% of the
full annual benefit, or $[Y]: [specific outcome from the model, for example
"[N] hours returned to the team"].
Payback begins in [month], when live use starts. The most important Year 1
measure is adoption, not financial return: a well-adopted tool at 35% of benefit
is worth more than a poorly adopted one at 100% on paper.

YEAR 2 - EMBED: USE BECOMES NORMAL
By Year 2, [initiative] is part of daily work. Adoption has reached [target %],
workflows have been redesigned around it, and the team is improving how it uses
the tool rather than learning it.
Benefit rises to [85]% of the full annual figure: $[Z]. Cumulative net benefit
passes break-even in [month].
Capability is compounding: people who struggled in the first months are now
finding new uses, and the data foundations built here serve the next initiative.

YEAR 3 - EXTEND: COMPOUND RETURNS AND NEW OPTIONS
With the platform embedded and the team capable, benefit reaches [105]% of the
original model: $[W].
Three-year net benefit $[total]; three-year ROI [%]; three-year NPV $[NPV] at [rate].
The financial return is the floor of the Year 3 story. The investment has also
created [2-3 strategic gains: capability, options, position], the foundations
of the next AI initiative at lower cost and risk.

THE 20/80 PRINCIPLE
The model above is 20% of what decides whether this succeeds. The other 80% is
whether the organisation moves with it: leaders championing it, teams adopting
it, a culture that treats AI as an ally. The numbers assume that commitment; the
governance and implementation plan exists to make it real.

[Decision requested]
```

---

## 5. Rapid Estimate

**Purpose:** a quick answer to "is this worth a full business case?", not "should we approve this?".
**Length:** one screen in chat; plain and explicit about its limits.
**Audience:** Andrew, or an internal sponsor weighing feasibility.

```
RAPID ROI ESTIMATE: [Initiative]
[Date] | Confidence: [LOW or MEDIUM, from the assumptions]

This is a preliminary estimate, not a business case. It rests on [benchmarks /
limited client data] and is for deciding whether a full business case is worth
building. Do not use it for board or CFO approval.

ROUGH NUMBERS
Estimated investment: $[X]-$[Y]
Estimated annual benefit: $[A]-$[B] (at full realisation)
Estimated payback: [N]-[M] months
Estimated 3-year ROI: [X]%-[Y]%

KEY ASSUMPTIONS (all need validation)
1. [Assumption]: [value]; source: [named, dated source, or "[source needed]"]
2. [Assumption]: [value]; source: [...]
3. [Assumption]: [value]; source: [...]

WHAT WOULD RAISE CONFIDENCE
- [Data to collect, for example actual time on task]
- [Data to collect, for example current error rate and rework cost]
- [Data to collect, for example a vendor quote]

PRELIMINARY VERDICT
[Go / Conditional go / No-go]
Reason: [2-3 sentences]

RECOMMENDED NEXT STEP
[Build the full business case: about [effort in days] of work, with the data above]
[OR: validate assumptions with [team] first]
[OR: not recommended, because ...]
```

If Andrew wants to offer the full business case to the client as paid work, hand over to `proposal-generator` for scope and fee.

---

## 6. Formats and delivery

Defaults, unless Andrew names another format:

| Mode | Default format |
|---|---|
| Full Business Case | Docs document, with the Sheets model linked |
| Executive One-Pager | Docs document; a slide version via `presentation-architect` if asked |
| CFO Brief | Docs document, with the Sheets model linked |
| 3-Year ROI Narrative | Docs document; slides via `presentation-architect` if asked |
| Rapid Estimate | In chat |

- **The Sheets model** holds the inputs, three scenarios, phasing, discount rates (the rate used, plus 8% and 12% when there is no hurdle rate), DCF, risk-adjusted figures and the sensitivity table, all as live formulas.
- **Branded Word** only when Andrew asks or the branded file is the point: build it with `gps-ai-document-style-system`.
- **Charts** (sensitivity, phasing, scenario comparison) with the built-in `dataviz` skill, or in the Sheets model.
- **Narrated video summary:** `gps-ai-report-video-pipeline`, given the Docs document and the Sheets model.
- **Last step:** `gps-ai-brand-qa` on every client-facing output.

Tone by audience:
- Board: lead with strategic context; numbers support the story.
- CFO: lead with the numbers; narrative is context.
- CEO: lead with the strategic outcome; show payback prominently.
- Internal sponsor: direct and peer-to-peer; name the uncertainties.
