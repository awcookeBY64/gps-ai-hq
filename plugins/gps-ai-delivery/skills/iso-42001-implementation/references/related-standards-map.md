# Related Standards Integration Map - ISO/IEC 42001

## Table of Contents
- [Master Integration Matrix](#master)
- [ISO 9001:2015 - Quality Management](#iso9001)
- [ISO/IEC 27001:2022 - Information Security](#iso27001)
- [ISO 31000:2018 - Risk Management](#iso31000)
- [ISO/IEC 27701:2019 - Privacy Information Management](#iso27701)
- [ISO/IEC 23894:2023 - AI Risk Management](#iso23894)
- [Combined Audit Opportunities](#audit)

---

## Master Integration Matrix {#master}

| ISO 42001 Clause | ISO 9001 Equivalent | ISO 27001 Equivalent | ISO 31000 Alignment | ISO 27701 Alignment |
|-----------------|--------------------|--------------------|--------------------|--------------------|
| 4. Context | 4. Context | 4. Context | Context establishment | 4. Context |
| 5. Leadership | 5. Leadership | 5. Leadership | - | 5. Leadership |
| 6. Planning | 6. Planning | 6. Planning | Risk assessment process | 6. Planning |
| 7. Support | 7. Support | 7. Support | - | 7. Support |
| 8. Operation | 8. Operation | 8. Operation | Risk treatment | 8. Operation |
| 9. Evaluation | 9. Performance Evaluation | 9. Performance Evaluation | Monitoring & review | 9. Performance Evaluation |
| 10. Improvement | 10. Improvement | 10. Improvement | - | 10. Improvement |

**Key insight:** The Annex SL High-Level Structure is shared across all four standards. Any organisation holding one certification already has the management system architecture in place. ISO 42001 adds the AI-specific layer.

---

## ISO 9001:2015 - Quality Management {#iso9001}

**Integration Priority for GPS-AI Clients:** Very High - most manufacturing, professional services, and local government clients hold ISO 9001.

### Shared Process Opportunities

| ISO 42001 Requirement | ISO 9001 Equivalent | Integration Approach |
|----------------------|--------------------|--------------------|
| Document control (Clause 7.5) | Document control (Clause 7.5) | Add AI governance documents to existing document register; extend existing control procedure |
| Internal audit (Clause 9.2) | Internal audit (Clause 9.2) | Extend internal audit programme to include AI governance scope; train existing internal auditors |
| Management review (Clause 9.3) | Management review (Clause 9.3) | Add AI governance agenda items to existing management review; or dedicate AI Council meeting as the AI management review |
| Nonconformity and corrective action (Clause 10.2) | Nonconformity and corrective action (Clause 10.2) | Extend existing NCR process to cover AI governance nonconformities |
| Risk and opportunity assessment (Clause 6.1) | Risk and opportunity assessment (Clause 6.1) | Add AI risks to existing risk register; use existing risk assessment methodology |
| Competence (Clause 7.2) | Competence (Clause 7.2) | Extend existing competency framework to include AI governance roles |
| Communication (Clause 7.4) | Communication (Clause 7.4) | Add AI Policy and AIMS updates to existing communication channels |

### Documents That Can Be Extended (Not Duplicated)

- Quality Manual → extend to include AIMS scope and AI governance principles
- Document and Record Control Procedure → add AI governance document categories
- Internal Audit Procedure → add AI governance audit criteria and competency requirements
- Management Review Procedure → add ISO 42001 Clause 9.3 inputs to agenda template
- Competency Matrix → add AI governance competencies by role
- Risk Register → add AI risk categories and assessment criteria

### Implementation Sequencing for ISO 9001 Holders

1. Map existing QMS processes to ISO 42001 requirements (one day workshop)
2. Identify genuine gaps (controls that ISO 9001 does not address) vs. extensions
3. Extend existing documents - avoid creating parallel AI-specific versions
4. Add AI System Impact Assessment as the primary new process (no ISO 9001 equivalent)
5. Add AI-specific controls from Annex A that go beyond QMS scope
6. Conduct an integrated internal audit covering both standards

**Effort Reduction Estimate:** ISO 9001 holders typically achieve ISO 42001 ALIGN stage in 50-60% of the time required for organisations starting from scratch.

---

## ISO/IEC 27001:2022 - Information Security {#iso27001}

**Integration Priority for GPS-AI Clients:** High - particularly for professional services, financial services, and technology sector clients.

### Shared Process Opportunities

| ISO 42001 Requirement | ISO 27001 Equivalent | Integration Approach |
|----------------------|--------------------|--------------------|
| Risk assessment (Clause 6.1) | Information security risk assessment (Clause 6.1.2) | Integrate AI risks into existing IS risk assessment; use same methodology and risk register |
| Statement of Applicability (ISO 42001) | Statement of Applicability (ISO 27001) | Maintain as a single combined SoA or linked SoAs; avoid duplication of control justification |
| Supplier assessment (A.10) | Supplier relationships (A.15 in ISO 27001) | Extend existing supplier assessment questionnaire to include AI-specific questions |
| Data governance (A.7) | Information classification and handling (A.8 in ISO 27001) | Layer AI data requirements onto existing data classification scheme |
| Incident management (A.9.4) | Incident management (A.16 in ISO 27001) | Extend existing security incident process to cover AI-specific incident types |
| Access control for AI systems | Access control (A.9 in ISO 27001) | Extend existing access control policies to cover AI system operator roles |

### Documents That Can Be Extended

- Information Security Policy → extend to reference AI governance; link to AI Policy
- Risk Assessment Methodology → add AI system risk categories and impact dimensions
- Supplier Security Assessment → add AI governance questions to vendor questionnaire
- Information Classification Procedure → add AI training data and model classification
- Incident Management Procedure → add AI incident types and escalation criteria
- Statement of Applicability → either combine or cross-reference

### Key Differentiators - ISO 27001 Does NOT Cover

ISO 27001 addresses information security. ISO 42001 additionally addresses:
- Ethical impact of AI systems on people (ASIA - no IS equivalent)
- Bias and fairness in AI outputs (A.9.3)
- Transparency and explainability obligations (A.8.3-A.8.5)
- Human oversight of AI decisions (A.9.2)
- AI system lifecycle governance (A.6)
- Accountability for AI system decisions (A.3.1)

**Key message for clients:** "ISO 27001 protects your data. ISO 42001 governs what your AI does with that data and the decisions it influences. You need both - and they integrate."

**Effort Reduction Estimate:** ISO 27001 holders typically achieve ISO 42001 ALIGN stage in 40-55% of the time required for organisations starting from scratch, due to strong overlap in risk assessment, supplier management, and document control.

---

## ISO 31000:2018 - Risk Management {#iso31000}

**Integration Priority for GPS-AI Clients:** High - ISO 31000 provides the risk management framework that underpins ISO 42001 Clause 6 and Annex B.

### ISO 42001 Clause 6 and ISO 31000 Alignment

| ISO 42001 Risk Requirement | ISO 31000 Component | Integration |
|---------------------------|--------------------|-----------| 
| Identify AI risks and opportunities (6.1.1) | Risk identification | Use existing risk identification methodology; add AI as a risk category |
| AI risk assessment (6.1.2) | Risk analysis and evaluation | Apply existing risk criteria to AI risks; add AI-specific impact dimensions |
| Risk treatment for AI risks (6.1.3) | Risk treatment | Use existing treatment options (accept, mitigate, transfer, avoid) for AI risks |
| Monitor AI risk treatments (9.1) | Monitoring and review | Include AI risk treatment effectiveness in existing risk monitoring |

### Annex B and ISO 31000

ISO 42001 Annex B (non-normative) provides AI-specific risk assessment guidance. It is essentially an application of ISO 31000 principles to AI system risks, adding:
- AI system classification by risk level (similar to EU AI Act tiering)
- Impact dimensions specific to AI (bias, explainability, autonomy)
- AI risk treatment options tailored to AI characteristics

**Implementation approach:** For organisations using ISO 31000 as their risk framework, Annex B is an extension of their existing risk methodology - not a replacement. The risk register, risk appetite, and treatment processes remain the same; AI simply becomes a new risk category with AI-specific impact dimensions.

**Effort Reduction Estimate:** ISO 31000 practitioners achieve Clause 6 implementation in 30-40% of the time compared to organisations without a structured risk framework.

---

## ISO/IEC 27701:2019 - Privacy Information Management {#iso27701}

**Integration Priority for GPS-AI Clients:** Medium-High - critical for sectors handling significant personal data (healthcare, financial services, education, local government).

### Why ISO 27701 Matters for AI Governance

ISO 27701 extends ISO 27001 to cover privacy information management - directly relevant for AI systems that process personal data. Key overlaps with ISO 42001:

| ISO 42001 Control | ISO 27701 Alignment | Integration |
|------------------|--------------------|-----------| 
| A.7.2 (data acquisition) | PIMS controls for data collection | Align lawful basis requirements; ensure AI training data collection is documented in PIMS |
| A.7.5 (data management) | Data retention and disposal controls | Extend PIMS retention schedules to cover AI training data and model artefacts |
| A.10.4 (privacy in supply chain) | Third-party processor controls | Extend PIMS supplier data processing agreements to cover AI processing activities |
| A.5.2 (impact assessment) | Privacy Impact Assessment | ASIA should incorporate PIA elements; consider running combined ASIA-PIA for data-intensive AI systems |
| A.8.5 (notification) | Transparency obligations | Align AI notification approach with PIMS transparency framework |

### Australian Privacy Act Alignment

ISO 27701 maps to the General Data Protection Regulation (GDPR). For Australian organisations subject to the Privacy Act 1988 and APPs:
- ISO 27701 provides stronger privacy governance than APPs require in some areas
- ISO 27701 certification demonstrates privacy management maturity that satisfies regulator expectations
- Combined ISO 42001 + ISO 27701 implementation is particularly compelling for health, finance, and government sectors

**Effort Reduction Estimate:** ISO 27701 holders achieve ISO 42001 data-related controls (A.7, A.10.4) in 50-60% of standard implementation time.

---

## ISO/IEC 23894:2023 - AI Risk Management Guidance {#iso23894}

**Integration Priority for GPS-AI Clients:** Medium - primarily relevant for organisations with technically complex AI systems or high-risk AI applications.

### What ISO 23894 Provides

ISO/IEC 23894 is a guidance standard (not certifiable) that provides detailed methodology for AI risk management. It is the implementation companion to ISO 42001 Annex B.

Key contributions:
- Detailed AI risk taxonomy: technical risks, operational risks, societal risks
- AI-specific risk assessment techniques beyond standard risk management approaches
- Guidance on AI risk treatment options for technical AI characteristics (model uncertainty, distributional shift, adversarial inputs)
- Risk assessment approaches for different AI system types (machine learning, expert systems, generative AI)

### Integration with ISO 42001

ISO 23894 provides the "how" for ISO 42001 Clause 6 risk assessment requirements. For mid-market clients:
- Use ISO 23894's risk taxonomy to populate the AI risk register (Clause 6)
- Reference ISO 23894's impact assessment methodology in the ASIA process design (Clause 8.4 / A.5)
- Apply ISO 23894's technical risk categories when assessing AI system characteristics in the SoA

**GPS-AI Recommendation:** ISO 23894 is a reference for GPS-AI in designing AI risk assessments, not a standard for mid-market clients to implement independently. Use it to inform the quality of GPS-AI's ASIA facilitation approach.

---

## Combined Audit Opportunities {#audit}

For clients holding multiple standards, combined audits provide significant cost and time efficiencies.

### Combined Audit Design Principles

1. **Unified document review:** Request all management system documentation in a single document register - avoid separate QMS, ISMS, and AIMS registers
2. **Integrated audit programme:** Plan one annual audit cycle covering all in-scope standards
3. **Cross-trained auditors:** Internal auditors trained in all applicable standards can cover multiple standards in a single audit visit
4. **Consolidated management review:** One quarterly leadership meeting covers all management review requirements across standards - structured agenda that captures each standard's input requirements

### Recommended Combined Audit Sequence

| Quarter | Audit Focus | Standards Covered |
|---------|------------|-----------------|
| Q1 | Leadership and support | ISO 42001 Clauses 5-7; ISO 9001 Clauses 5-7; ISO 27001 Clauses 5-7 |
| Q2 | Operations and controls | ISO 42001 Clause 8 + Annex A; ISO 27001 Annex A controls |
| Q3 | Risk and performance | ISO 42001 Clauses 6, 9; ISO 31000 monitoring |
| Q4 | Improvement and management review | All standards - Clause 10 + management review |

**Combined audit cost reduction:** Organisations auditing ISO 9001, ISO 27001, and ISO 42001 in an integrated programme typically achieve 35-45% cost reduction compared to three separate audit programmes.

### Sequencing Recommendation for New ISO 42001 Implementers

If a client holds ISO 9001 (most common scenario):
1. Complete ISO 9001 internal audit cycle first (establishes auditing rhythm)
2. Add ISO 42001 scope to Q2 and Q3 internal audits in year one (focused on new requirements)
3. Move to fully integrated audit programme in year two

If a client holds ISO 27001:
1. Integrate ISO 42001 into the existing ISMS audit programme immediately
2. Focus new audit criteria on A.5 (ASIA), A.6 (lifecycle), A.8 (transparency), A.9 (responsible use)
3. Use combined SoA review as the anchor document for combined audit planning
