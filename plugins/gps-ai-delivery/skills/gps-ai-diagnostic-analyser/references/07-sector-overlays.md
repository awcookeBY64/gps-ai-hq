# Sector Overlays

## Contents
- Currency of these overlays
- Aged care
- Healthcare (public and private)
- Financial services
- Government (federal, state, local)
- Education and vocational training (RTOs)
- Legal services
- Default for non-regulated sectors
- Triggering the overlay

When the client operates in a regulated or specialised sector, generic governance language understates the risk and obscures the consulting value. This file defines sector-specific overlays for the Risk, Ethics, Governance dimension analysis (and related areas) so the advisory output reflects each sector's specific regulatory context.

Apply the relevant overlay in both Mode A1 (client) and Mode A2 (consultant) wherever governance, risk, or ethical considerations appear. Mode A1 references the regulatory framework directly; Mode A2 adds explicit consulting implications.

## Currency of these overlays

Regulation changes. Date-check: 11 October 2026, from the review notes only; the aged care, legal and government items marked "check live" have not yet been confirmed against primary sources. Before any regulatory statement goes into a client file, run it through `gps-ai-content-verifier` (dated items go on to `citation-currency-checker`) and keep only what is confirmed. If an item cannot be confirmed, name the regulator or framework in general terms rather than a date or a count.

## Aged Care

**Regulatory framework:** the Aged Care Act 2024 and the strengthened Aged Care Quality Standards, understood to have replaced the Aged Care Act 1997 and the eight 2019 Standards from 1 November 2025 (check live: commencement date and number of Standards); post-Royal Commission accountability expectations; Aged Care Quality and Safety Commission oversight.

**AI-specific exposures:**
- Resident data and consent management
- Clinical decision support boundaries
- Workforce capability and digital literacy in care delivery
- Family communication and transparency
- Documentation standards for care notes refined by AI

**Client-facing framing (Mode A1):** "Aged care operates under specific regulatory frameworks - the Aged Care Act and Quality Standards, post-Royal Commission accountability expectations, and resident data obligations. A governance gap in this dimension carries different weight in aged care than in other sectors, because the regulatory environment is more demanding."

**Consultant implications (Mode A2):** Governance work is engagement-blocking, not parallel. First pilot must avoid resident-facing or clinical workflow use cases until governance is established. Corporate office productivity is the lower-risk entry point.

## Healthcare (Public and Private)

**Regulatory framework:** Therapeutic Goods Administration (TGA), Australian Health Practitioner Regulation Agency (AHPRA), My Health Record system rules, Privacy Act health information provisions, state-based health regulations.

**AI-specific exposures:**
- Software as Medical Device (SaMD) classification
- Clinical decision support tools requiring TGA registration
- Practitioner professional standards when AI assists diagnosis or treatment
- Patient consent for AI involvement in care
- My Health Record interactions

**Client-facing framing:** "Healthcare AI carries TGA, AHPRA, and Privacy Act considerations. AI tools that touch clinical decision-making, diagnosis, or treatment planning may be regulated as medical devices. A governance framework that addresses these regulatory boundaries is the prerequisite for safe AI adoption."

**Consultant implications:** Clinical use cases require legal and regulatory advice as part of scoping. Administrative use cases (scheduling, documentation, billing) are lower-risk entry points. Watch for shadow AI in clinical settings.

## Financial Services

**Regulatory framework:** APRA prudential standards (CPS 230, CPS 234), ASIC regulatory guides (RG 271, RG 78), AUSTRAC AML/CTF obligations, Consumer Data Right (CDR), Privacy Act, ePayments Code.

**AI-specific exposures:**
- Operational risk and third-party risk management under CPS 230
- Information security under CPS 234
- Credit decisioning and responsible lending obligations
- AML/CTF transaction monitoring AI
- Customer-facing AI and ASIC's design and distribution obligations

**Client-facing framing:** "Financial services AI is shaped by APRA prudential standards, ASIC's regulatory guidance, and AUSTRAC AML/CTF obligations. AI systems that influence customer decisions or handle regulated data require governance that demonstrably meets these standards. Governance is a precondition, not a parallel workstream."

**Consultant implications:** Governance work likely integrates with existing risk management framework. Watch for CPS 230 third-party risk implications when assessing AI vendors. ISO/IEC 42001 alignment is particularly valuable here.

## Government (Federal, State, Local)

**Regulatory framework:** Privacy Act 1988 (including the automated decision-making transparency obligations understood to start in December 2026 - check live), Office of the Australian Information Commissioner (OAIC) guidance on AI in government, sector-specific legislation (e.g., Social Security Act, Migration Act, state child protection laws), Public Service Act, procurement frameworks.

**AI-specific exposures:**
- Automated decision-making in administrative contexts
- Algorithmic transparency and explainability requirements
- Privacy impact assessments under OAIC guidance
- Procurement and probity in AI vendor selection
- Citizen data and consent

**Client-facing framing:** "Government AI is shaped by the Privacy Act, OAIC guidance on AI in administrative contexts, and sector-specific legislation. Automated decision-making in particular carries explicit transparency and accountability requirements. A governance framework that addresses these is required before any AI tool is deployed in citizen-facing contexts."

**Consultant implications:** Privacy Impact Assessment is often a prerequisite. Procurement frameworks may dictate vendor selection process. Look for opportunities with internal-only use cases (back-office productivity) as the entry point.

## Education and Vocational Training (RTOs)

**Regulatory framework:** the 2025 Standards for RTOs (ASQA nationally from 1 July 2025; the Training Accreditation Council's Registration Standards 2025 for WA-registered RTOs from 1 January 2026), training package or accredited course requirements, AQF, Privacy Act, state-based education legislation. Clause detail: `rto-compliance-checker`.

**AI-specific exposures:**
- AI in assessment (validity, authentication of student work)
- AI in training delivery (consistency with training package requirements)
- Student records and Privacy Act compliance
- Quality indicator obligations
- Industry currency in training and assessment materials

**Client-facing framing:** "Vocational training operates under the 2025 Standards for RTOs, overseen by ASQA or, for WA-registered providers, the Training Accreditation Council. AI use in assessment and training delivery has particular implications for assessment validity, student authenticity, and training package compliance. A governance framework that addresses these is the foundation for safe AI adoption in an RTO context."

**Consultant implications:** Assessment-related AI requires validation as part of training and assessment strategy. Administrative use cases (enrolment, scheduling, internal documentation) are lower-risk entry points.

## Legal Services

**Regulatory framework:** Australian Solicitors' Conduct Rules, the Legal Profession Uniform Law (New South Wales and Victoria, and understood to apply in Western Australia since July 2022 - check live for the client's state), state law society practice guidance, Privacy Act, client legal privilege rules.

**AI-specific exposures:**
- Client confidentiality and legal privilege when using AI tools
- Competence obligations when AI assists legal advice
- Supervision of AI-generated work product
- Disclosure of AI use to clients
- Billing for AI-assisted work

**Client-facing framing:** "Legal services AI is shaped by the Australian Solicitors' Conduct Rules and the Legal Profession Uniform Law. Confidentiality, competence, and supervision obligations all apply when AI is used in legal work. A governance framework that addresses these professional obligations is the prerequisite for safe AI adoption."

**Consultant implications:** Watch for shadow use of consumer AI tools (ChatGPT, Claude.ai) where client information may be exposed. Internal knowledge management and administrative use cases are lower-risk entry points.

## Default for Non-Regulated Sectors

If the client is not in one of the above sectors, no sector overlay applies. Use generic governance language. Note in Mode A2 that absence of sector-specific regulatory framework lowers urgency of governance work compared to regulated sector clients.

## Triggering the overlay

Apply the relevant overlay when:

- Client organisation is identified as operating in one of the sectors above
- Diagnostic responses indicate sector-specific concerns (e.g., resident data, clinical workflows)
- Andrew specifies the sector at intake

Update the sector identification step in Step 2 of the workflow whenever a new sector is added to this reference.
