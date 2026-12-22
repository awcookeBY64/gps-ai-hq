# Assumption library

Starting figures for when a client has no data of its own. Read with the Zero-Data Protocol in `SKILL.md` Step 2.

## Contents
1. How to use this library
2. Loaded labour cost
3. Productivity by use case type
4. Adoption
5. Error and quality
6. Customer experience
7. Risk avoidance value
8. Benefit realisation timelines
9. Validation actions

Implementation, integration, data preparation and change management cost ranges live in `references/cost-taxonomy.md` only.

---

## 1. How to use this library

- **Every figure here is LOW confidence** (definition in `SKILL.md` Step 5). None has a checked, named and dated source yet. In the assumption register write "[source needed]" until one is found.
- "Where to look" names publishers worth searching for a current, named and dated source. It is not a citation. When you find a source, record the publisher, title and year, then run it through `gps-ai-content-verifier` (dated figures go on to `citation-currency-checker`). A figure that passes, and fits the client's sector and size, becomes MEDIUM.
- The client's own data always replaces a library figure, and is HIGH.
- Use the low end of a range in the conservative scenario.
- Give every LOW figure a validation action (section 9).

---

## 2. Loaded labour cost

Take base salaries from the client's payroll (HIGH). If the client cannot share them, use the current edition of ABS Average Weekly Earnings (cat. 6302.0) or a current salary guide (SEEK, Hays, Robert Half), record the edition and date, and rate the figure MEDIUM once verified.

**Loaded cost per FTE** = base salary + superannuation (12% from 1 July 2025, checked 11 October 2026) + payroll tax (only above the state threshold; check live, see `references/australian-context.md`) + workers compensation premium + leave loading and other entitlements + overhead (office, IT, management).

Rule of thumb when the parts are unknown: loaded cost of about 1.3 to 1.5 times base salary for professional roles. LOW, [source needed].

**Productive hours per year** = productive weeks x the client's ordinary weekly hours.
- Productive weeks = 52 - 4 weeks annual leave - public holidays (about 2 weeks; 10 to 11 days depending on state) - personal leave actually taken (up to 2 weeks).
- That gives about 44 weeks if all personal leave is used and about 46 if little is. Use the client's leave records if they have them; otherwise use 46 and record it as LOW.
- Ordinary hours: the National Employment Standards maximum is 38 a week; many agreements use 37.5. Use the client's figure.
- Example: 46 weeks x 37.5 hours = 1,725 hours. Hourly loaded cost = loaded annual cost / productive hours.

Use the same productive weeks in every labour formula (see `references/benefit-taxonomy.md` 1.1). Never multiply weekly savings by 52.

---

## 3. Productivity by use case type

All LOW, [source needed]. For SME clients, reduce time-per-item figures by about 20% (less optimised processes; similar percentage saving). LOW.

### 3.1 Document processing and data entry

| Task | Manual time per item | AI-assisted time | Time saving |
|---|---|---|---|
| Invoice processing (accounts payable) | 8-12 min | 1-3 min | 70-80% |
| Data entry from documents | 15-30 min per page | 2-5 min | 80-85% |
| Contract review (standard) | 2-4 hours | 20-45 min | 70-80% |
| Expense claim processing | 5-10 min | 1-2 min | 75-85% |
| Job application screening | 8-15 min | 1-3 min | 75-85% |
| Meeting notes and transcription | 30-60 min | 5-10 min | 80-90% |
| Report compilation (data aggregation) | 3-6 hours | 30-60 min | 80-90% |

Where to look: McKinsey Global Institute, Gartner intelligent automation research, vendor case studies that disclose their method.

### 3.2 Customer service

| Metric | Without AI | AI-assisted | AI-automated |
|---|---|---|---|
| First response time (email) | 4-24 hours | 1-4 hours | under 5 min |
| Average handle time (phone) | 6-9 min | 4-6 min | not applicable |
| After-call work | 3-6 min | 1-2 min | not applicable |
| First contact resolution | 65-75% | 75-85% | not applicable |
| Routine query deflection | 0% | 0% | 20-40% |
| Customer satisfaction (CSAT) | baseline | +5-15% | +10-25% |

Deflection is higher for business-to-consumer and e-commerce, lower for complex business-to-business service. Where to look: Gartner customer service research, Salesforce State of Service, Zendesk CX Trends.

### 3.3 Research, analysis and reporting

| Task | Manual time | AI-assisted time | Time saving |
|---|---|---|---|
| Desktop market research | 3-5 days | 4-8 hours | 80-90% |
| Competitive intelligence update | 2-4 hours | 20-40 min | 80-90% |
| Financial report narrative | 4-8 hours | 1-2 hours | 70-80% |
| Board paper first draft | 6-12 hours | 2-4 hours | 65-75% |
| Policy or procedure document | 4-8 hours | 1-2 hours | 70-80% |
| Legal precedent research | 2-6 hours | 30-90 min | 70-80% |
| Code review | 2-4 hours | 30-60 min | 70-80% |

Highly variable by task complexity and individual skill. Where to look: McKinsey Global Institute, Stanford HAI productivity studies (current editions).

### 3.4 Sales and business development

| Task | Without AI | With AI | Improvement |
|---|---|---|---|
| Proposal drafting | 4-8 hours | 1-2 hours | 70-80% faster |
| CRM data entry | 20-40 min per meeting | 5-10 min | 70-75% |
| Lead qualification | 15-30 min per lead | 5-10 min | 65-75% |
| Sales email drafting | 15-30 min | 3-8 min | 70-80% |
| Win rate (AI-assisted) | baseline | +5-15% | context-dependent |

Win-rate gains are the most variable and most often overclaimed: never above LOW without the client's own sales data. Where to look: Salesforce State of Sales, HubSpot sales research.

---

## 4. Adoption

Adoption means a user works with the tool at least weekly, not just has access. All LOW, [source needed].

| Scenario | 3 months | 6 months | 12 months |
|---|---|---|---|
| High motivation, low-friction tool | 40-60% | 65-80% | 80-90% |
| Moderate motivation, some friction | 20-35% | 45-65% | 65-80% |
| Low motivation or mandated use | 15-25% | 30-50% | 50-70% |
| Complex system change, high resistance | 10-20% | 25-40% | 45-65% |

Raises adoption: a visible executive champion; early-adopter champions in the team; training in context, not classroom only; quick wins visible within 30 days; feedback loops visibly acted on; a tool that removes steps.

Lowers adoption: mandate without motivation; training before the tool is ready; poor user experience; no measurement; competing priorities or change fatigue.

---

## 5. Error and quality

All LOW, [source needed].

| Process | Manual error rate | AI-assisted error rate | Reduction |
|---|---|---|---|
| Data entry (rekeying) | 1-4% | 0.1-0.5% | 85-95% |
| Document classification | 5-15% | 0.5-3% | 80-95% |
| Compliance checklist completion | 6-12% incomplete | 0.5-2% | 85-95% |
| Invoice matching | 2-8% exceptions | 0.5-2% | 70-85% |
| Regulatory reporting | 3-8% | 0.5-2% | 70-90% |

Cost per error (AUD, LOW): administrative rework $50-$200; customer service escalation $150-$500; compliance reporting error $500-$5,000; financial processing error $200-$2,000; minor regulatory breach $5,000-$50,000. Prefer the client's own rework time and incident costs.

---

## 6. Customer experience

All LOW, [source needed].

| Metric | AI-assisted target | Link to revenue |
|---|---|---|
| NPS | +8-15 points | 3-7% revenue growth per 10 NPS points in business-to-business services (attributed to Bain & Company; find the named, dated study) |
| CSAT | +10-20% | 3-5% churn reduction (attributed to Salesforce; find the named, dated study) |
| Average resolution time | -20-40% | retention correlation |
| First contact resolution | 75-85% from 65-75% | about 30% fewer repeat contacts |

---

## 7. Risk avoidance value

Indicative avoided costs (AUD). All LOW until the regulator's current published figures are checked live and dated.

| Risk | Indicative avoided cost | Where to look |
|---|---|---|
| Privacy breach, small (under 1,000 records) | $100K-$500K | OAIC annual reports and enforcement actions |
| Privacy breach, medium | $500K-$5M | OAIC enforcement actions |
| WHS compliance failure (minor) | $10K-$50K | Safe Work Australia, state regulators |
| ASIC enforcement (minor breach) | $50K-$500K | ASIC enforcement reports |
| APRA compliance finding | $100K-$2M | APRA enforcement |
| Customer data loss (reputational) | $500K-$10M+ | highly variable |
| Major regulatory breach | $1M-$50M | sector-dependent |

Wording: "The initiative reduces the probability of [risk] by an estimated [X]%. Using an avoided cost of $[Y] ([named, dated source]), the risk-adjusted value is about $[Z] over three years."

---

## 8. Benefit realisation timelines

All LOW, [source needed]. They assume adequate change management; underfunded change adds 6 to 12 months.

| Initiative type | Break-even month (median) | Full benefit month (median) |
|---|---|---|
| SaaS productivity tool, low friction | 6-9 | 12-15 |
| AI platform with integration | 12-18 | 18-24 |
| Customer service AI automation | 9-15 | 15-24 |
| Document processing automation | 6-12 | 12-18 |
| Custom AI development | 18-30 | 24-36 |

---

## 9. Validation actions

Use these to replace a LOW figure with the client's own number before board submission.

| Assumption | Validation action | Effort | Time |
|---|---|---|---|
| Time on task | Time-and-motion study or manager estimate survey | Low | 1-2 weeks |
| Current error rate | Sample audit of the last 100 items processed | Low to medium | 1-2 weeks |
| Vendor and implementation cost | Formal vendor quote or request for quotation | Low | 1-3 weeks |
| Adoption rate | Reference calls with 2-3 similar organisations using the tool | Low | 1-2 weeks |
| Revenue impact | Sales data analysis: conversion rate, deal size trend | Medium | 2-4 weeks |
| Customer satisfaction | NPS or CSAT survey, or review of existing data | Low | 1 week |
| Integration complexity | IT scoping session with the vendor and internal architect | Medium | 2-3 weeks |
| Change readiness | Short change readiness pulse survey | Low | 1 week |
