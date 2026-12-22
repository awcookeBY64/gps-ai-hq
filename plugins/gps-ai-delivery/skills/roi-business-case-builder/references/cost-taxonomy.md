# Cost taxonomy: total cost of ownership

Understated costs are the fastest way to lose a CFO's trust: when the real bill arrives, the board stops trusting the sponsor as well as the initiative. This file makes the cost model complete.

## Contents
1. The seven cost categories
2. Cost tiers by investment type
3. Hidden cost catalogue
4. Confidence for cost lines
5. One-time and ongoing costs
6. Cost checklist

Every range in this file is LOW confidence, [source needed] (definition in `SKILL.md` Step 5). A written quote or the client's own figures replace it.

---

## 1. The seven cost categories

### 1. Software and platform licensing
- Platform or application licences (per seat, per call or enterprise), extra modules, cloud storage.
- Usage-based charges (tokens or API calls): model a low-use and a high-use case, since usage can scale unexpectedly.
- Integration platform costs, if middleware such as Make or MuleSoft is used.
- Infrastructure uplift for on-premise or hybrid set-ups.

Licence prices change often and vary by vendor and seat count. Do not use remembered price ranges: get a current quote or the vendor's current published price, and record the date. Until then the line is LOW, [quote needed].

### 2. Implementation and integration
- Internal project management time (at loaded hourly cost), partner fees, integration development, data migration and cleansing, security review, infrastructure set-up, user acceptance testing time.

| Integration type | Indicative cost (AUD) | Typical time |
|---|---|---|
| None (standalone SaaS) | $0-$5,000 | days |
| One API integration (modern system) | $10,000-$40,000 | 2-6 weeks |
| One integration (legacy system) | $30,000-$100,000 | 4-12 weeks |
| Several integrations (3-5 systems) | $80,000-$300,000 | 3-6 months |
| Enterprise integration (core systems) | $200,000-$1M+ | 6-18 months |

| Data situation | Indicative cost (AUD) |
|---|---|
| Clean, structured data available | $0-$10,000 (validation only) |
| Structured data needing cleansing | $10,000-$50,000 |
| Unstructured data needing labelling | $20,000-$150,000 |
| Major data quality remediation | $50,000-$300,000 |

Custom AI model development: $50,000-$500,000+; rarely the right first initiative.

### 3. Change management and adoption
The most often omitted category, and the one most likely to decide success. The technology budget is not the change budget.
- Change strategy and planning, communications, stakeholder engagement (workshops, briefings, champions), resistance management, process redesign and rewritten procedures.

| Change scope | Change management as % of technology investment |
|---|---|
| Simple tool, under 20 users | 10-15% |
| Department level, 20-100 users | 15-25% |
| Organisation-wide, 100+ users | 20-35% |
| Workforce role redesign | 25-40% (industrial relations, redeployment, longer programme) |

Floor for any organisational change: $10,000-$20,000; someone has to design and run adoption.

### 4. Training and capability
- Training design, delivery (facilitator or learning platform), learner time (often forgotten), training for new starters, champion training.
- Learner time = training hours per person x FTEs x loaded hourly cost.
- Design: $5,000-$20,000 for bespoke material; $0-$5,000 with vendor material.
- Annual refresh: 20-40% of initial training cost (30% default).

### 5. Internal resource and opportunity cost
- Executive sponsor time: 2-5 hours a week for 3-6 months, at their loaded hourly cost.
- Steering committee, subject matter experts (5-15 hours a week each during discovery and testing), IT support during hypercare.
- Ongoing governance: 2-4 hours a week for the AI coordinator or governance lead after launch.

### 6. Ongoing operations and maintenance
- Licences in Years 2 and 3, with any escalation clause in the contract (check the actual contract; LOW if assumed).
- Monitoring and performance review, governance programme (AI council, audit, policy review), data quality, vendor support, retraining or tuning if applicable, security and compliance monitoring.
- Rule: ongoing costs rarely fall below 30-40% of Year 1 total cost. Near-zero costs after Year 1 mean the model is incomplete.

### 7. Risk provision and contingency
- Implementation contingency: 15-25% of implementation cost.
- Scope provision: a further 10-15% where integration complexity is not yet known.
- Failure provision: the cost if the initiative is stopped at 6 months (sunk cost and re-platforming).
- Vendor risk: the cost of moving to another vendor if this one is acquired, changes direction or drops the product.

A contingency line is a credibility signal; a case without one looks naive to an experienced CFO.

---

## 2. Cost tiers by investment type

The one set of multipliers this skill uses (all relative to annual licensing):

| | Tier 1: SaaS AI tool | Tier 2: AI platform with integration | Tier 3: strategic AI infrastructure |
|---|---|---|---|
| Profile | Out-of-the-box tool, minimal integration | System integration, process change, workflow redesign | Enterprise deployment, custom development, several systems |
| Implementation | 0.5-1x annual licensing | 1.5-3x | 3-8x (or a fixed project fee) |
| Change management | $5,000-$15,000 | $20,000-$60,000 | $50,000-$200,000+ |
| Training | $3,000-$10,000 | $10,000-$30,000 | $30,000-$100,000+ |
| Internal resource | Low: 1-2 hours a week champion time | Medium: project team, steering committee | High: dedicated project team |
| Contingency | 10% of implementation | 15-20% | 20-25% |
| Rough Year 1 total | 2-3x annual licensing | 3-5x | Needs detailed scoping |

---

## 3. Hidden cost catalogue

Check each one explicitly.

| Hidden cost | Indicative range (AUD) | Note |
|---|---|---|
| Data quality remediation | $10,000-$100,000 | Poor data in, poor output out; fix first |
| Legacy system documentation | $5,000-$30,000 | Understanding what the AI must connect to |
| Legal and IP review | $3,000-$20,000 | Output ownership, data rights, vendor contract |
| Privacy and data governance uplift | $5,000-$50,000 | Privacy principles, data mapping, consent |
| Accessibility compliance | $2,000-$15,000 | WCAG in regulated sectors |
| Productivity dip during transition | varies | 5-15% for 1-3 months; value it explicitly |
| Hypercare support | $5,000-$30,000 | First 60-90 days after launch |
| Parallel running | varies | Old and new systems side by side |
| AI governance set-up | $5,000-$25,000 | Policy, AI council, first audit cycle; a Year 1 cost |

---

## 4. Confidence for cost lines

Use the one definition in `SKILL.md` Step 5. For costs that means:
- **HIGH:** a vendor quote or contract for this client, or the client's own time and cost data.
- **MEDIUM:** a named, dated, verified source that fits the client.
- **LOW:** a range from this file or any estimate. Flag it and validate it before board submission.

---

## 5. One-time and ongoing costs

| Cost | Type | Year 1 | Year 2 | Year 3 |
|---|---|---|---|---|
| Implementation | One-time | Full | $0 | $0 |
| Licensing | Ongoing | Full | Full (plus any escalation) | Full (plus any escalation) |
| Change management | One-time | Full | Minor | $0 |
| Initial training | One-time | Full | $0 | $0 |
| Training refresh | Ongoing | $0 | 30% of Year 1 training | 30% of Year 1 training |
| Governance | Set-up then ongoing | Set-up cost (hidden cost catalogue) plus ongoing time | Ongoing | Ongoing |
| Maintenance | Ongoing | Partial | Full | Full |

---

## 6. Cost checklist

Before the cost model goes to Andrew for approval:
- [ ] Licensing from a current quote or current published price, dated.
- [ ] Implementation scoped by a partner, or estimated from section 2 and flagged LOW.
- [ ] Change management budgeted, not assumed to be zero.
- [ ] Training includes learner time.
- [ ] Executive and expert time valued.
- [ ] Years 2 and 3 operating costs modelled.
- [ ] Contingency of 15-25% on implementation included.
- [ ] Hidden cost catalogue checked line by line.
- [ ] Every cost has a confidence rating.
- [ ] Every cost marked one-time or ongoing.
