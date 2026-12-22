# ISO/IEC 42001 Annex A Controls - Complete Reference

## Table of Contents
- [A.2 - Policies](#a2)
- [A.3 - Internal Organisation](#a3)
- [A.4 - Resources for AI Systems](#a4)
- [A.5 - Assessing Impacts of AI Systems](#a5)
- [A.6 - AI System Life Cycle](#a6)
- [A.7 - Data for AI Systems](#a7)
- [A.8 - Information for Interested Parties](#a8)
- [A.9 - Use of AI Systems](#a9)
- [A.10 - Third-Party and Customer Relationships](#a10)
- [Statement of Applicability Guidance](#soa)

---

## A.2 - Policies {#a2}

### A.2.1 - AI Policy

**Control Statement:** The organisation shall establish, implement, and maintain an AI policy that is appropriate to the purpose of the organisation, provides a framework for setting AI objectives, includes a commitment to satisfy applicable requirements, and includes a commitment to continual improvement of the AIMS.

**Purpose:** Publicly signals the organisation's commitment to responsible AI governance. Creates the accountability anchor for all other controls.

**Implementation Guidance:**
- Keep it to one page - this is a principles statement, not a procedures document
- Must be approved by the highest governance body (board or equivalent)
- Publish on the organisation's website - it is a public-facing document
- Review annually and when the AI strategy changes materially
- Reference: the AI Council is the approval and stewardship body

**Evidence Examples:**
- Signed, dated AI Policy with board approval minute
- Website publication URL and date
- Annual review record

**Mid-Market Adaptation:** One page, plain English, board-approved, on your website within 30 days of AIMS scope definition. Don't over-engineer this.

**GPS-AI Tip:** The AI Policy is the first visible signal of governance maturity to clients, regulators, and supply chain partners. It is also a credibility signal in tender responses. Write it in GPS-AI voice: confident, human-centred, forward-looking.

---

### A.2.2 - Internal AI Use Policy

**Control Statement:** The organisation shall establish, implement, and maintain an internal AI use policy addressing the responsible use of AI by personnel within the organisation.

**Purpose:** Translates governance commitments into day-to-day staff obligations. Reduces liability from staff misuse of AI tools.

**Implementation Guidance:**
- Covers: approved AI tools, prohibited uses, data handling in AI tools, human oversight requirements, incident reporting
- Must be communicated to all staff - not just IT or AI teams
- Link to disciplinary framework so obligations have consequences
- Review when new AI tools are adopted or regulatory requirements change

**Evidence Examples:**
- Internal AI Use Policy document with version control
- Staff acknowledgement records
- Induction training record including policy coverage

**Mid-Market Adaptation:** Two to four pages maximum. The "approved tools" list requires a lightweight approval process. Consider a simple AI tool request form for new tools.

**GPS-AI Tip:** The biggest staff risk is not malicious misuse - it is well-intentioned staff entering client data into public AI tools. The Internal AI Use Policy must address this specifically and practically.

---

## A.3 - Internal Organisation {#a3}

### A.3.1 - Roles Related to AI Systems

**Control Statement:** The organisation shall define and allocate responsibilities for AI system-related roles throughout the life cycle of the AI system.

**Purpose:** Ensures clear accountability for AI system decisions, outcomes, and governance. Prevents the "nobody owns this" failure mode.

**Implementation Guidance:**
- Define: AI System Owner (business accountability), AI Practitioner (technical operation), AI Council (governance oversight)
- Accountability must follow the business impact - if AI affects customer outcomes, a business leader (not IT) is the owner
- Document in a RACI or accountability matrix
- Include third-party AI systems in the accountability assignment

**Evidence Examples:**
- Accountability matrix: system × role × person
- AI Council charter with membership and responsibilities
- Job descriptions updated to include AI governance responsibilities

**Mid-Market Adaptation:** For small organisations, one person may hold multiple roles. Document the separation of concern even if one person wears multiple hats - and note the risk of key-person dependency.

**GPS-AI Tip:** The AI Council charter is the single most effective Clause 5 and A.3 implementation artefact. It names the governance body, defines its authority, sets the meeting cadence, and creates the accountability structure in one document.

---

## A.4 - Resources for AI Systems {#a4}

### A.4.1 - AI System Infrastructure and Tools

**Control Statement:** The organisation shall ensure that the infrastructure and tools used for AI system development, operation, and management are adequate and appropriate.

**Purpose:** Ensures technical decisions are governance-informed, not just procurement-driven.

### A.4.2 - Human Resources Related to AI Systems

**Control Statement:** The organisation shall ensure that personnel involved in AI system activities have the competencies necessary to perform their roles.

**Implementation Guidance:**
- Identify competency requirements by role (governance, operational, technical tiers)
- Assess current competency against requirements - identify gaps
- Plan training to close gaps - structured programme, not ad hoc
- Record training completion and assess effectiveness

**Evidence Examples:**
- Competency framework document
- Individual training plans and completion records
- Assessment or verification of competency (observation, test, portfolio)

**GPS-AI Tip:** Competency frameworks are a commercial opportunity - GPS-AI's Human-Led Leadership in the Era of AI curriculum maps directly to A.4.2 requirements for the governance and awareness tiers.

### A.4.3 - AI Awareness

**Control Statement:** The organisation shall ensure that persons within the organisation's control are aware of the AI policy, their contribution to the effectiveness of the AIMS, and the implications of not conforming with AIMS requirements.

**Mid-Market Adaptation:** Annual awareness refresh is minimum. Connect awareness to real scenarios staff encounter - "what do you do when a client asks if we used AI to prepare this report?"

---

## A.5 - Assessing Impacts of AI Systems {#a5}

This is the most substantive Annex A domain. Controls A.5.1-A.5.7 collectively constitute the AI System Impact Assessment (ASIA) framework.

### A.5.1 - AI System Impact Assessment Process

**Control Statement:** The organisation shall establish, implement, and maintain a process for assessing the potential impacts of AI systems on individuals, groups, communities, and society.

**Implementation Guidance:**
- Document the ASIA process: when triggered, who conducts, who approves, how often reviewed
- ASIA triggers: new AI system, material change to existing system, new data source, changed operating context, incident
- Output: completed ASIA register entry per system

### A.5.2 - Identifying Impacts of AI Systems

**Control Statement:** The organisation shall identify the impacts that its AI systems could have on individuals, groups, communities, and society.

**Impact Categories to Assess:**
- Individuals: privacy, autonomy, dignity, physical safety, financial harm, non-discrimination
- Groups: bias and fairness across demographic characteristics (gender, age, cultural background, disability)
- Society: environmental impact (energy consumption), economic concentration, cultural homogenisation
- Organisation: regulatory liability, reputational risk, financial exposure

### A.5.3 - Assessment of Identified Impacts

**Control Statement:** The organisation shall assess the severity and likelihood of identified impacts and determine appropriate measures to address them.

**Severity × Likelihood Matrix:**

| | Low Likelihood | Medium Likelihood | High Likelihood |
|--|---------------|-----------------|----------------|
| **High Severity** | High Risk | Critical Risk | Critical Risk |
| **Medium Severity** | Low Risk | Medium Risk | High Risk |
| **Low Severity** | Negligible | Low Risk | Medium Risk |

### A.5.4-A.5.7 - Impact Documentation, Review, and Monitoring

**Control Statement:** The organisation shall document ASIA findings, implement determined measures, monitor their effectiveness, and review at defined intervals or when triggered by changes.

**GPS-AI Guidance - ASIA as a Consulting Offering:**
ASIA is the most complex and time-intensive ISO 42001 requirement. For high-risk AI systems (automated decisions affecting people's financial, employment, or safety outcomes), a well-documented ASIA provides:
- Legal protection demonstrating due diligence
- Evidence of human oversight for regulatory enquiries
- Risk treatment decisions that the board has approved
- Auditability of the governance decision-making process

Position ASIA as a standalone GPS-AI engagement for organisations with high-risk AI systems.

**Evidence Examples:**
- Completed ASIA template per in-scope AI system
- Risk treatment plan linked to ASIA findings
- ASIA review records (triggered or scheduled)

**Mid-Market Adaptation:** For low-risk AI systems (internal productivity tools, scheduling, content summarisation), a simplified ASIA (2-3 pages) is appropriate. Reserve the full ASIA for systems making or influencing decisions about people.

---

## A.6 - AI System Life Cycle {#a6}

### A.6.1 - AI System Design and Development

**Control Statement:** The organisation shall plan, design, and develop AI systems in accordance with the requirements of this document and relevant legal and regulatory requirements.

**Implementation Guidance:**
- Design brief must reference AIMS requirements before development commences
- Include bias testing and fairness requirements in development specifications
- Document design decisions, including trade-offs made (accuracy vs. explainability, performance vs. privacy)
- Review ASIA findings before finalising design

### A.6.2 - AI System Deployment, Operation, and Decommissioning

**Control Statement:** The organisation shall plan, implement, and control the deployment, operation, and decommissioning of AI systems.

**Lifecycle Stages to Document:**
1. Pre-deployment gate: ASIA complete, risks accepted, controls in place
2. Deployment: change control, user communication, training completed
3. Operation: monitoring in place, incident reporting active, performance reviewed
4. Decommissioning: data handling, model retirement, stakeholder communication

**GPS-AI Tip:** The lifecycle policy is where "human oversight" requirements are operationalised. For each AI system, define: what decisions can the AI make autonomously vs. what requires human review before action is taken.

**Evidence Examples:**
- AI System Lifecycle Policy
- Pre-deployment gate checklist (completed per system)
- Change control records for modifications
- Decommissioning records with data disposition

---

## A.7 - Data for AI Systems {#a7}

### A.7.1 - Data for Development and Enhancement

**Control Statement:** The organisation shall ensure that data used for AI system development and enhancement is appropriate for the intended use.

### A.7.2 - Data Acquisition

**Control Statement:** The organisation shall ensure that data used in AI systems is acquired in a lawful and ethical manner.

**Australian Context:** Connects directly to Australian Privacy Principles - particularly APP 1 (transparency), APP 3 (collection), and APP 11 (security). Any personal data used in AI training or inference requires APP compliance.

### A.7.3 - Data Quality

**Control Statement:** The organisation shall establish and implement processes to ensure the quality of data used in AI systems is appropriate for the intended use.

**Implementation Guidance:**
- Define data quality dimensions: accuracy, completeness, timeliness, consistency, relevance
- Establish data quality checks before data enters AI training or inference pipelines
- Document data quality assessment results

### A.7.4 - Data Provenance

**Control Statement:** The organisation shall establish and maintain information about the provenance of data used in AI systems.

**GPS-AI Tip:** Data provenance documentation is increasingly required for third-party conformity assessments and is directly relevant to Australian Privacy Act compliance. It is also a significant risk control for organisations using data from multiple sources.

### A.7.5 - Data Management

**Control Statement:** The organisation shall establish and implement processes for managing data throughout the AI system life cycle.

**Evidence Examples (A.7.1-A.7.5):**
- Data governance policy for AI systems
- Data quality assessment records
- Data provenance register
- Data lineage documentation per AI system
- Bias assessment records for training data

---

## A.8 - Information for Interested Parties {#a8}

### A.8.1 - Documentation of AI System Characteristics

**Control Statement:** The organisation shall document characteristics of AI systems to enable interested parties to understand and use the AI system appropriately.

### A.8.2 - Communication of AI System Characteristics

**Control Statement:** The organisation shall communicate appropriate AI system characteristics to relevant interested parties.

**GPS-AI Tip:** For professional services firms, this control is commercially significant. Clients increasingly ask: "Did AI assist in preparing this advice?" Clause A.8 requires you to have a defined approach to answering that question - before the question is asked.

### A.8.3 - Transparency

**Control Statement:** The organisation shall implement measures to achieve appropriate transparency of its AI systems.

**Implementation Guidance:**
- Define transparency levels appropriate to each AI system (input → process → output)
- For AI-assisted decisions affecting individuals, ensure the individual knows AI was used
- For high-risk AI systems, provide explainability - not just results, but how the result was reached

### A.8.4 - Disclosure of AI Interaction

**Control Statement:** Where AI systems interact directly with individuals, the organisation shall ensure appropriate disclosure of the AI nature of the interaction.

**Australian Context:** The ACCC Digital Platform Services Inquiry has highlighted AI disclosure as a consumer protection issue. Organisations that interact with consumers using AI should address A.8.4 proactively.

### A.8.5 - Notification of AI-Assisted Decisions

**Control Statement:** Where AI is used to assist in decisions about individuals, appropriate notifications shall be provided.

**Evidence Examples (A.8.1-A.8.5):**
- AI system factsheet or model card per system
- Customer/client AI disclosure statement
- Website AI transparency notice
- Staff scripts for client questions about AI use

---

## A.9 - Use of AI Systems {#a9}

### A.9.1 - Intended Use

**Control Statement:** The organisation shall use AI systems only for their intended purpose as specified in the AI system design.

### A.9.2 - Human Oversight of AI Systems

**Control Statement:** The organisation shall implement processes to enable oversight of AI systems by appropriate personnel.

**GPS-AI Guidance - Human-Led AI:**
A.9.2 is the technical implementation of Andrew's "Human-Led AI" positioning. For each AI system, define:
- What the AI can decide autonomously (low risk, high confidence scenarios)
- What requires human review before action (medium risk, lower confidence)
- What cannot be AI-decided at all (high risk, complex judgement, novel situations)

Document this in the AI system lifecycle procedure and the Internal AI Use Policy.

### A.9.3 - Bias Management

**Control Statement:** The organisation shall implement measures to manage the risk of bias in AI systems.

**Implementation Guidance:**
- Define bias types relevant to each AI system (selection bias, measurement bias, algorithmic bias)
- Establish pre-deployment bias testing requirements
- Monitor for bias drift in deployed systems
- Remediate identified bias - document the remediation and its effectiveness

### A.9.4 - Incident Management Related to AI Systems

**Control Statement:** The organisation shall establish and maintain processes for managing incidents related to AI systems.

**Evidence Examples (A.9.1-A.9.4):**
- Human oversight matrix per AI system
- Bias testing records (pre-deployment and periodic)
- AI incident log with classification, investigation, and remediation records
- AI incident reporting procedure

---

## A.10 - Third-Party and Customer Relationships {#a10}

### A.10.1 - Allocation of AI-Related Responsibilities in Supplier Relationships

**Control Statement:** The organisation shall define and allocate responsibilities for AI-related activities with suppliers of AI systems and components.

### A.10.2 - Supply Chain Considerations

**Control Statement:** The organisation shall ensure that third-party AI systems and components used in its AI systems meet its AI governance requirements.

**GPS-AI Tip:** This is consistently the biggest surprise for mid-market clients. Their CRM, accounting software, document management, and email platform all have embedded AI features - often enabled by default. Clause A.10 requires either a supplier AI assessment or a documented SoA exclusion with rationale.

### A.10.3 - Responsible Use by Customers

**Control Statement:** Where the organisation provides AI systems to customers, it shall take appropriate measures to promote responsible use by those customers.

### A.10.4 - Privacy in the AI System Supply Chain

**Control Statement:** The organisation shall ensure that personal data handled in the AI system supply chain is processed in accordance with applicable privacy legislation.

**Australian Context:** Connects directly to APP 8 (cross-border disclosure) where third-party AI vendors process personal data offshore. Highly relevant for cloud-based AI services used by Australian organisations.

**Evidence Examples (A.10.1-A.10.4):**
- Supplier AI assessment questionnaire and completed assessments
- AI-specific contractual clauses in supplier agreements
- Third-party AI system register with governance status
- Customer AI use terms of service (for AI system providers)

---

## Statement of Applicability Guidance {#soa}

The Statement of Applicability (SoA) is the cornerstone governance document of ISO/IEC 42001. It declares which controls are applicable and justifies inclusions and exclusions.

**SoA Structure:**

| Control ID | Control Title | Applicable? | Justification | Implemented? | Evidence Reference |
|-----------|--------------|-------------|---------------|--------------|-------------------|
| A.2.1 | AI Policy | Yes | Core governance requirement | Yes | AI-POL-001 |
| A.2.2 | Internal AI Use Policy | Yes | Staff conduct obligation | Yes | AI-POL-002 |
| A.6.1 | Design & Development | No | Organisation does not develop AI systems | N/A | SoA-EX-001 |

**SoA Development Process:**
1. Conduct Clause 8.4 ASIA for each in-scope AI system
2. Identify which controls are relevant based on ASIA findings and system characteristics
3. For each control: determine applicability, document justification
4. For applicable controls: confirm implementation status and link to evidence
5. AI Council reviews and approves the SoA
6. Review the SoA when: new AI systems added, existing systems materially changed, audit findings require it

**GPS-AI Guidance:**
The SoA scoping workshop is one of the highest-value activities in Phase 1 (ALIGN). It surfaces unknown AI systems, reveals accountability gaps, and produces the governing document for the entire AIMS. Budget one full day with the right stakeholders.

For mid-market organisations new to ISO 42001, not all 38 controls will be applicable. An organisation that procures but does not develop AI systems can legitimately exclude A.6.1 (Design and Development) with a documented rationale. Right-sizing the control set through the SoA is not cutting corners - it is responsible scoping.
