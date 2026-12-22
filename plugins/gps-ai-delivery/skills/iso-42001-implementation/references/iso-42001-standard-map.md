# ISO/IEC 42001 Standard Map - Clause-by-Clause Reference

## Table of Contents
- [Clause 4 - Context of the Organisation](#clause-4)
- [Clause 5 - Leadership](#clause-5)
- [Clause 6 - Planning](#clause-6)
- [Clause 7 - Support](#clause-7)
- [Clause 8 - Operation](#clause-8)
- [Clause 9 - Performance Evaluation](#clause-9)
- [Clause 10 - Improvement](#clause-10)
- [Maturity Descriptors Summary](#maturity)

---

## Clause 4 - Context of the Organisation {#clause-4}

**Core Requirements:**
- Determine internal and external issues relevant to the AIMS (4.1)
- Identify interested parties and their requirements (4.2)
- Define the scope of the AIMS - which AI systems are covered (4.3)
- Establish and maintain the AIMS within the defined scope (4.4)
- Create and maintain an AI system inventory (4.4)

**Implementation Evidence Examples:**
- Documented context analysis (PESTLE or equivalent)
- Interested parties register with requirements and review dates
- AIMS scope statement signed by top management
- AI system inventory: system name, purpose, owner, risk tier, data used, output type
- Scope boundary rationale document

**GPS-AI Guidance Note:**
The AI system inventory exercise is consistently the most surprising deliverable for mid-market clients - most organisations are operating 3-7× more AI systems than they realise once you include embedded AI in SaaS tools, automated decision processes, and vendor-supplied AI features. Run the inventory exercise early; it creates immediate board-level awareness and justifies the governance investment.

For the AIMS scope, resist the urge to scope everything. Start with the three highest-risk or highest-value AI systems. Expand scope at each management review. Right-sizing scope is a mid-market success factor.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | No inventory exists; no formal scope defined; AI systems untracked |
| 1 | Informal list of some AI tools; scope discussed but not documented |
| 2 | Partial inventory exists; scope defined but not formally approved |
| 3 | Complete inventory maintained; scope documented and approved by leadership |
| 4 | Inventory updated on a defined cycle; scope reviewed at management reviews; new systems automatically triaged |

**Common Audit Findings:**
1. AI system inventory excludes embedded AI in commercial SaaS platforms
2. Scope statement too broad ("all AI systems") without risk-based rationale
3. Interested parties register omits regulatory bodies and affected communities

---

## Clause 5 - Leadership {#clause-5}

**Core Requirements:**
- Top management demonstrates commitment to the AIMS (5.1)
- Establish, implement and maintain an AI Policy (5.2)
- Assign and communicate AI roles, responsibilities and authorities (5.3)

**Implementation Evidence Examples:**
- AI Policy approved and signed by CEO/MD (Annex A.2.1)
- Internal AI Use Policy for staff (Annex A.2.2)
- AI Council charter and terms of reference
- Accountability matrix: who owns each AI system
- Meeting minutes showing top management engagement with AI governance

**GPS-AI Guidance Note:**
The AI Council is GPS-AI's Clause 5 implementation vehicle. Rather than abstract "top management commitment," the AI Council provides a named body with a charter, membership list, meeting cadence, and documented decisions. This is far more auditable than vague executive sign-off.

The AI Policy (Annex A.2.1) is a public-facing document - it signals governance commitment to customers, regulators, and supply chain partners. It should be on the website within 30 days of AIMS scope definition. Keep it principles-based (one page maximum) and board-approved.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | No AI Policy; AI decisions made ad hoc by individual managers |
| 1 | AI discussed in leadership meetings; no formal policy or accountability structure |
| 2 | Draft AI Policy exists; some roles assigned informally |
| 3 | AI Policy approved and published; AI Council or equivalent meeting regularly; accountability matrix exists |
| 4 | Policy reviewed annually; AI Council decisions documented; accountability measured in performance reviews |

**Common Audit Findings:**
1. AI Policy exists but is not publicly accessible or not board-approved
2. Accountability matrix assigns system ownership to IT rather than business process owners
3. No evidence of top management engagement beyond a signature - no meeting minutes, no agenda items

---

## Clause 6 - Planning {#clause-6}

**Core Requirements:**
- Address risks and opportunities related to AI systems (6.1)
- Conduct risk assessment for AI systems (6.1.2)
- Implement risk treatment options (6.1.3)
- Establish AI objectives and plans to achieve them (6.2)
- Plan how to address changes to the AIMS (6.3)

**Implementation Evidence Examples:**
- AI risk register integrated with enterprise risk management
- Risk assessment methodology document (or reference to ISO 31000 approach)
- Risk treatment plan with owners, timelines, and residual risk acceptance
- AI objectives aligned to strategic plan (SMART format)
- Change management log for AIMS modifications

**GPS-AI Guidance Note:**
Integrate AI risk into the existing enterprise risk register rather than creating a parallel AI risk process. This reduces implementation effort by 30-40% and makes AI governance visible at board level through the existing risk reporting structure. The risk taxonomy from ISO 31000 maps directly to Clause 6 requirements.

AI objectives must connect to business outcomes, not technical metrics. "Reduce document processing time by 30% through AI by Q4" is a good AI objective. "Implement three AI tools by June" is not - it measures activity, not value.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | No AI risk assessment; AI deployed without risk consideration |
| 1 | Informal risk discussion before major AI deployments; not documented |
| 2 | Some AI risks documented; no formal treatment plan or review cycle |
| 3 | AI risk register maintained; treatment plans assigned; reviewed at management reviews |
| 4 | AI risks integrated into enterprise risk; treatment effectiveness measured; objectives tracked against KPIs |

**Common Audit Findings:**
1. AI objectives are technology-focused rather than business outcome-focused
2. Risk assessments completed at deployment but not reviewed after go-live
3. No documented process for determining when risk treatment is adequate

---

## Clause 7 - Support {#clause-7}

**Core Requirements:**
- Provide necessary resources for the AIMS (7.1)
- Ensure competence of AI-related roles (7.2)
- Ensure awareness of AI Policy and AIMS (7.3)
- Establish internal and external communication plans (7.4)
- Control documented information (7.5)

**Implementation Evidence Examples:**
- Budget allocation for AIMS activities
- Competency framework: AI roles, required competencies, assessment method
- Training records by role and date
- Communication plan: what, to whom, when, how
- Document control procedure: version control, approval, review cycle, retention
- Documented information register (master list of all AIMS documents)

**GPS-AI Guidance Note:**
Clause 7 is where the "80% psychology" dimension lives most visibly. Awareness programmes are not tick-box eLearning - they require genuine engagement with what AI governance means for each role. Connect the Internal AI Use Policy to day-to-day decisions people actually face.

Competence frameworks for mid-market organisations should cover three tiers: all staff (AI literacy), AI system operators (process-level competence), and AI decision-makers (governance-level competence). Don't over-engineer for 20 people what only applies to 3.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | No awareness training; documents uncontrolled; competencies undefined |
| 1 | Ad hoc training; some documents versioned informally |
| 2 | Training plan exists; documents partially controlled; competencies identified but not assessed |
| 3 | Structured training programme; all AIMS documents controlled; competencies assessed and recorded |
| 4 | Training effectiveness measured; document system audited; competency gaps addressed proactively |

**Common Audit Findings:**
1. Training records exist for initial training but not for refresher cycles
2. Document register incomplete - not all AIMS documents listed
3. Communication plan defines internal communications but omits external stakeholder communication

---

## Clause 8 - Operation {#clause-8}

**Core Requirements:**
- Plan, implement and control AI system operational processes (8.1)
- Conduct AI System Impact Assessments (ASIA) (8.4)
- Manage the AI system design and development lifecycle (8.5)
- Control AI system deployment and operation (8.6)
- Assess and manage third-party AI systems (8.7)

**Key Sub-Clause: AI System Impact Assessment (ASIA)**

ASIA is the most operationally complex and commercially significant clause. Required for each AI system in scope.

ASIA covers:
- Impact on individuals: privacy, autonomy, dignity, safety, non-discrimination
- Impact on groups: bias and fairness across demographic characteristics
- Impact on society: environmental, economic, cultural implications
- Impact on the organisation: liability, regulatory compliance, reputational risk
- Severity and likelihood for each impact
- Mitigation measures and residual risk acceptance
- Review triggers: material change to system, data, or operating context

**Implementation Evidence Examples:**
- ASIA register: one completed ASIA per in-scope AI system
- AI system lifecycle procedure (design brief → development → testing → deployment → monitoring → decommissioning)
- Third-party AI supplier assessment template and completed assessments
- Change control procedure for AI system modifications
- Incident log for AI system failures or unintended outputs

**GPS-AI Guidance Note:**
ASIA is a standalone consulting offering for GPS-AI - not just a compliance checkbox. For high-risk AI systems (those making or influencing decisions about people), a well-documented ASIA provides legal protection, demonstrates due diligence, and often reveals risks the organisation did not know existed.

Third-party AI assessment (Clause 8.7) catches most mid-market clients by surprise. Their CRM, their accounting software, their document management system - many now embed AI features. Each requires a simplified supplier ASIA or a documented exclusion rationale in the SoA.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | No impact assessment; AI deployed without formal review |
| 1 | Some AI decisions reviewed informally before deployment; not documented |
| 2 | ASIA template exists; some systems assessed; assessments not reviewed post-deployment |
| 3 | ASIA completed for all in-scope systems; reviewed at defined intervals; third-party AI assessed |
| 4 | ASIA review triggered by system changes; outcomes inform SoA updates; ASIA integrated into procurement process |

**Common Audit Findings:**
1. ASIA completed at deployment but never reviewed - treated as a one-off exercise
2. Third-party AI systems excluded from scope without documented justification
3. No change control process for AI system modifications post-deployment

---

## Clause 9 - Performance Evaluation {#clause-9}

**Core Requirements:**
- Monitor, measure, analyse and evaluate AIMS performance (9.1)
- Conduct internal audits at planned intervals (9.2)
- Top management conducts management reviews (9.3)

**Management Review Agenda (maps to AI Council quarterly meeting):**
- Status of actions from previous reviews
- Changes in external/internal issues relevant to AI
- AI system performance data and trends
- Nonconformities and corrective actions
- Audit results
- AI objectives progress
- Opportunities for improvement

**Implementation Evidence Examples:**
- AIMS KPI dashboard (example metrics: ASIA completion rate, training completion, incident response time)
- Internal audit programme: schedule, scope, criteria, auditor, findings
- Internal audit reports with nonconformity records
- Management review minutes with input list and output decisions

**GPS-AI Guidance Note:**
Position the management review as the AI Council's quarterly governance meeting with a structured agenda. The minutes become the evidence for Clause 9.3 - no additional process required. This is one of the highest-leverage efficiency moves in mid-market ISO 42001 implementation.

Internal audit does not require external auditors. Train two or three internal staff in ISO 42001 requirements and basic auditing technique. Cross-audit between departments. The GPS-AI Human-Led Leadership programme can include an audit competency module.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | No AIMS metrics; no internal audit; no management review |
| 1 | Some AI performance discussed in general management meetings |
| 2 | KPIs defined; first internal audit attempted; management review conducted once |
| 3 | KPIs tracked and reported; internal audit programme in place; management review on schedule |
| 4 | KPIs trend over time; audit findings drive improvements; management review decisions tracked to outcomes |

**Common Audit Findings:**
1. Internal audit conducted but auditor not independent from the area being audited
2. Management review minutes do not cover all required agenda inputs
3. No evidence that management review outputs resulted in documented actions

---

## Clause 10 - Improvement {#clause-10}

**Core Requirements:**
- Identify and address nonconformities (10.1)
- Implement corrective actions to prevent recurrence (10.2)
- Continually improve the AIMS (10.3)

**Implementation Evidence Examples:**
- Nonconformity log with root cause analysis
- Corrective action records: action, owner, due date, verification of effectiveness
- Improvement register: ideas, prioritisation, implementation status
- Evidence that AIMS scope, policy, or objectives updated based on performance data

**GPS-AI Guidance Note:**
Clause 10 is the proof that governance is a living system, not a documentation project. The most compelling evidence for a third-party auditor is a nonconformity that was properly investigated, corrected, and verified - showing the system actually works when something goes wrong.

For mid-market organisations new to management systems, start with a simple nonconformity template. Complexity can be added once the habit of capturing and addressing issues is established.

**Maturity Descriptors:**
| Level | What It Looks Like |
|-------|-------------------|
| 0 | Nonconformities not captured; no formal improvement process |
| 1 | Issues discussed verbally; no systematic recording or follow-up |
| 2 | Some nonconformities recorded; corrective actions defined but not always completed |
| 3 | All nonconformities logged; root cause analysed; corrective actions verified |
| 4 | Trend analysis of nonconformities; systemic issues addressed; improvement culture embedded |

**Common Audit Findings:**
1. Corrective action records lack root cause analysis - symptom treated, not cause
2. No evidence of verification that corrective actions were effective
3. Improvement register exists but no evidence improvements were prioritised or implemented

---

## Maturity Descriptors Summary {#maturity}

| Level | Label | Description | Evidence Typical |
|-------|-------|-------------|-----------------|
| 0 | None | No awareness or activity | No documentation, no discussion |
| 1 | Initial | Ad hoc, reactive, undocumented | Informal practices, key-person dependency |
| 2 | Developing | Partially documented, inconsistently applied | Some documents exist, not consistently followed |
| 3 | Defined | Documented, consistently applied, periodically reviewed | Policy exists, training done, evidence available |
| 4 | Optimising | Measured, reviewed, continuously improved | KPIs tracked, management review evidence, improvement records |

**Weighted Scoring for Gap Assessment:**
Apply higher weight to Clauses 5, 8, and 9 - these are the governance, operational, and evaluation heart of the standard. A Level 0 or 1 in any of these three clauses is a Critical gap regardless of scores elsewhere.
