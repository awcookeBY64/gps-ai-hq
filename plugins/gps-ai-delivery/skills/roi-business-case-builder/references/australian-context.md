# Australian context

What to check, and where, for an Australian client's AI business case. Rates, thresholds and incentives change, often each 1 July, so this file holds pointers rather than figures. Check each item live when it affects the model, and record the figure, the source and the date checked in the assumption register. For another country, replace this context with that country's equivalents.

## Contents
1. Labour costs
2. Tax, incentives and depreciation
3. Privacy and AI regulation
4. Sector notes
5. Where to find current figures
6. Other financial settings
7. Regulators

---

## 1. Labour costs

| Item | Setting | Check |
|---|---|---|
| Superannuation Guarantee | 12% of ordinary time earnings from 1 July 2025 (checked 11 October 2026) | ato.gov.au if a later change is announced |
| Payroll tax | State-based rate, payable only above the state's annual wages threshold | Check live at the client's state revenue office (for WA, RevenueWA). Exclude it if the client's wages are below the threshold, and say so |
| Workers compensation | State-based premium, varies by industry | Use the client's premium rate; if unknown, use 2% of wages as a LOW placeholder and check the state scheme |
| Leave | National Employment Standards: 4 weeks annual leave, 10 days personal/carer's leave; leave loading depends on the award or agreement; long service leave is state-based | fairwork.gov.au and the client's award or agreement |
| Ordinary hours | National Employment Standards maximum of 38 a week; many agreements use 37.5 | The client's award or agreement |
| Productive weeks | See `references/assumption-library.md` section 2 | Client leave records |

Overtime and penalty rates matter only if the AI reduces overtime; model that separately if it is significant.

---

## 2. Tax, incentives and depreciation

Never include a tax benefit in the base case. Show it, if at all, as an upside subject to the client's accountant confirming eligibility. The case uses pre-tax figures.

| Item | What to say | Check live |
|---|---|---|
| R&D Tax Incentive (RDTI) | Custom AI development, novel AI applications and related data preparation may qualify if the work is experimental and systematic. Offset rates differ for smaller and larger companies, and for larger companies depend on R&D intensity | business.gov.au and ato.gov.au (current offset rates and eligibility) |
| Instant asset write-off | Thresholds and eligibility change, often each budget | ato.gov.au |
| Software depreciation | The effective life of in-house software and the treatment of purchased software are set by the ATO; SaaS subscriptions are usually operating expenses | ato.gov.au (current effective life rules) |
| Small Business Technology Investment Boost | Ended (it covered spending to 30 June 2023). Do not include it | not applicable |

Wording for the case: "Subject to eligibility confirmation, the R&D Tax Incentive may offset part of the eligible development cost. It is not included in the base case; it is shown as an upside."

---

## 3. Privacy and AI regulation

**Privacy Act 1988 and the Australian Privacy Principles**
- Applies to Australian Government agencies, most organisations with annual turnover over $3M, and all health service providers regardless of turnover.
- Any initiative using customer, employee or patient personal information needs a privacy impact assessment, or the case names one as a pre-implementation step and costs it.
- Penalties for serious or repeated interferences with privacy were raised substantially by the 2022 enforcement amendments, and further reforms have followed. Check the current maximum and current obligations (including any automated decision-making transparency duties) at oaic.gov.au and through `legislative-compliance-checker` before quoting a figure.

**Notifiable Data Breaches scheme**: notification to the OAIC and affected people when serious harm is likely. AI systems widen the breach surface: cost data security controls.

**AI-specific regulation**: changing quickly. Check the current federal position (guardrails, guidance or legislation) live through `legislative-compliance-checker`, which uses `citation-currency-checker` for dates. Sector regulators (ASIC, APRA, AHPRA, TGA, ACCC) issue their own AI guidance. ISO/IEC 42001 is the voluntary AI management system standard; for regulated sectors, cost alignment work through `iso-42001-implementation`.

**Consumer Data Right**: relevant to banking, energy and telecommunications use cases involving customer data sharing; cost compliance if it applies.

---

## 4. Sector notes

Check the current instrument names and versions live before quoting them to a client.

| Sector | What to cover in the case |
|---|---|
| Financial services (ASIC, APRA) | AI in complaints handling must meet internal dispute resolution requirements; APRA's information security and operational risk standards cover AI; credit decisions need explainability and anti-discrimination controls; add a compliance programme cost to the governance budget |
| Health and aged care (TGA, AHPRA, Aged Care Quality and Safety Commission) | AI clinical decision support may be a regulated medical device; practitioners keep professional obligations when using AI; My Health Record privacy; aged care quality standards (check the current version) |
| Construction and infrastructure | WHS obligations where AI supports safety monitoring; professional standards for design and certification; disclosure conditions on government-funded projects |
| Education and RTOs (ASQA) | AI in assessment and marking under the Standards for RTOs 2025 (in force from 1 July 2025); copyright in AI-generated learning resources; student data privacy |
| Government and not-for-profit | Privacy Act applies to Australian Government agencies regardless of turnover; FOI may reach AI-generated documents; some funders now attach AI governance conditions |

---

## 5. Where to find current figures

Always record the edition and date used.
- **Labour costs:** ABS Average Weekly Earnings (cat. 6302.0); Fair Work Commission Annual Wage Review; current salary guides (SEEK, Hays, Robert Half).
- **AI adoption and productivity:** CSIRO Data61, Australian Information Industry Association, Department of Industry, Science and Resources, and current McKinsey, Deloitte Access Economics and PwC Australia research.
- **Sector benchmarks:** IBISWorld Australia, ABS business indicators, industry associations.
- **Regulatory costs:** OAIC annual reports and enforcement actions, ASIC enforcement reports, Safe Work Australia.

Every figure from these sources goes through `gps-ai-content-verifier` before a board document (`SKILL.md` Step 6).

---

## 6. Other financial settings

- **Discount rate:** the client's hurdle rate; otherwise 10% with NPV at 8% and 12% (`references/financial-models.md` section 4).
- **Inflation:** do not inflate benefits without a specific reason (for example wage-indexed savings). For salary escalation in multi-year models, use the client's expected wage growth or the current Annual Wage Review outcome, recorded with its date.
- **Exchange rate:** licences priced in US dollars carry currency risk. Use the current RBA rate on the day of the model (record the date) and, for contracts over 12 months, include the exchange rate in the sensitivity table.

---

## 7. Regulators

Name the regulators with jurisdiction over the initiative, say whether their guidance requires specific governance, disclosure or controls, and cost those in the cost of ownership.

| Regulator | Relevance |
|---|---|
| ASIC | Financial services AI, consumer protection, automated advice |
| APRA | Banking, insurance and superannuation AI governance |
| OAIC | Privacy, data breaches, transparency |
| ACCC | Consumer-facing AI, misleading claims about AI |
| ACMA | Telecommunications and media |
| TGA | AI as a medical device |
| AHPRA | Clinical AI used by registered practitioners |
| ASQA | AI in VET training and assessment |
| ATO | Tax treatment, RDTI (with the Department of Industry, Science and Resources) |
| Fair Work Commission | Workforce change and industrial relations |
| Safe Work Australia and state regulators | AI in workplace safety systems |
| Australian Cyber Security Centre | AI system security and incident reporting |
