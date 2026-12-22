---
name: "iso-42001-implementation"
description: "ISO/IEC 42001 AI Management System implementation for GPS-AI clients. Use when Andrew mentions ISO 42001, AIMS, an AI management system, a Statement of Applicability, Annex A controls, an AI system impact assessment, AI certification or audit readiness, AI governance policies, a governance gap assessment or maturity check, management review, or a client briefing on ISO 42001, or asks what a board must know about AI governance obligations. Eight modes: Gap Assessment, Implementation Roadmap, Policy Suite, Audit Readiness, Board Governance Brief, Integration Mapper (ISO 9001, 27001), Training Builder, Client Briefing. Not for general board papers, AI Council charters or AI strategy (use ai-transformation-consulting), the AI strategy roadmap (use gps-ai-strategy-roadmap-generator), or scoping and pricing the work (use proposal-generator)."
---

# ISO/IEC 42001 Implementation Skill

GPS-AI's ISO/IEC 42001 AI Management System implementation engine. Andrew Cooke is an ISO/IEC 42001 Lead Implementer. Every output from this skill reflects that calibre: practical, right-sized for mid-market, and positioned as competitive advantage rather than compliance burden.

**Core Framing (non-negotiable in every output):**
- "Governance as enabler, not blocker - structure that gives you permission to move fast"
- "AI is 20% technology, 80% psychology - and governance is where the psychology lives"
- "Literacy before capability, governance before deployment"
- ISO 42001 maps to the ALIGN stage of GPS-AI's ALIGN→PROVE→SCALE methodology

---

## Contact details and bio

Andrew's contact details, bio, credentials and calls to action come from `gps-ai-contact-and-cta-standards`. Never retype them and never use placeholder text. Leave his phone number out unless he asks for it in a specific deliverable. Delivery is virtual and available nationally.

---

## Step 1: Determine Output Mode

Identify the mode from the user's request. If ambiguous, ask one question only:

> "Are you looking to diagnose where you are, plan the implementation, build the governance documents, prepare for audit, brief the board, integrate with existing standards, or build internal capability?"

| Mode | Trigger Phrases | Primary Question |
|------|----------------|-----------------|
| **1 - Gap Assessment** | "where are we", "maturity check", "assess our governance", "how ready are we" | Where are we now? |
| **2 - Implementation Roadmap** | "roadmap", "implementation plan", "how do we get there", "what's the plan" | How do we get there? |
| **3 - Policy Suite** | "write the policy", "build the documents", "AI policy", "internal AI use policy" | Build the artefacts |
| **4 - Audit Readiness** | "audit prep", "are we ready", "evidence checklist", "conformity assessment" | Are we ready for assessment? |
| **5 - Board Brief** | "board presentation", "what does the board need", "director obligations", "executive brief" | What does the board decide? |
| **6 - Integration Mapper** | "already have ISO 9001", "integrate with 27001", "combined audit", "existing certification" | How do we integrate? |
| **7 - Training Builder** | "train the team", "awareness program", "build capability", "staff training" | How do we build internal competence? |
| **8 - Client Briefing** | "client briefing", "produce the briefing", "briefing report", "briefing for", "accounting briefing", "prospecting document" | Produce a sector-specific Word briefing document |

---

## Step 2: Load Reference Files

Load ONLY the files relevant to the selected mode. Do not load all files.

```
Mode 1 (Gap Assessment)      → iso-42001-standard-map.md + annex-a-controls.md
Mode 2 (Roadmap)             → iso-42001-standard-map.md + gps-ai-42001-methodology.md
Mode 3 (Policy Suite)        → policy-templates.md + annex-a-controls.md
Mode 4 (Audit Readiness)     → iso-42001-standard-map.md + annex-a-controls.md
Mode 5 (Board Brief)         → gps-ai-42001-methodology.md
Mode 6 (Integration Mapper)  → related-standards-map.md
Mode 7 (Training Builder)    → gps-ai-42001-methodology.md + annex-a-controls.md

Mode 8 (Client Briefing)    → client-briefing-spec.md + australian-regulatory-context.md + gps-ai-42001-methodology.md

ALWAYS additionally load:    → australian-regulatory-context.md for any Australian client output
```

All reference files are in `references/`. Read them before generating output.

---

## Step 3: Apply the ISO 42001 Clause Framework

Every output must be grounded in the correct clause structure:

| Clause | Title | GPS-AI Consulting Insight |
|--------|-------|--------------------------|
| 4 | Context of the Organisation | Most clients underestimate how many AI systems they already operate - the inventory is a revelation |
| 5 | Leadership | The AI Council is GPS-AI's Clause 5 vehicle - this is where Andrew's proprietary structure lands |
| 6 | Planning | Connect AI risks to the existing enterprise risk register - don't create a siloed AI risk process |
| 7 | Support | Competence frameworks are a significant capability-building engagement opportunity |
| 8 | Operation | ASIA is the most complex clause and the most valuable standalone consulting deliverable |
| 9 | Performance Evaluation | Management review = AI Council quarterly governance agenda |
| 10 | Improvement | Closes the loop back to Clause 6 planning |

**The two most critical deliverables across all modes:**
- **Statement of Applicability (SoA)** - declares which of the 38 Annex A controls apply, with justification; required in Modes 2 and 4
- **AI System Impact Assessment (ASIA)** - Clause 8.4 / Annex A.5; assesses ethical, social, legal impacts of each AI system; required in Modes 1 and 4

---

## Step 4: Execute the Selected Mode

### Mode 1 - Gap Assessment
*"Where are we now?"*

If the client has completed the AI Governance Readiness diagnostic, start from `gps-ai-diagnostic-analyser` results rather than asking the questions again. Then conduct a clause-by-clause maturity assessment using the 0-4 scale:

| Level | Label | What It Looks Like |
|-------|-------|-------------------|
| 0 | None | No awareness or activity |
| 1 | Initial | Ad hoc, reactive, undocumented |
| 2 | Developing | Partially documented, inconsistently applied |
| 3 | Defined | Documented, consistently applied, periodically reviewed |
| 4 | Optimising | Measured, reviewed, continuously improved |

**Output package:**
- Maturity scorecard: clause-by-clause 0-4 rating with brief evidence statement
- Gap heat map: Critical / High / Medium / Low priority matrix
- Top-5 priority gaps with narrative (what's missing, why it matters, what good looks like)
- ASIA readiness indicator: specific assessment of AI System Impact Assessment capability
- Indicative remediation effort per critical gap: Light (days) / Medium (weeks) / Heavy (months)
- Recommended Mode 2 scope based on findings

Script available: `scripts/gap_assessment.py` for interactive CLI version

### Mode 2 - Implementation Roadmap
*"How do we get there?"*

Generate a phased roadmap aligned to ALIGN→PROVE→SCALE. Sequence for early governance value, not early documentation burden.

**Phase 1 - ALIGN Foundation (0-90 days):**
- AI system inventory and scope definition (Clause 4)
- AI Council establishment or formalisation (Clause 5 / GPS-AI construct)
- AI Policy drafting and board approval (Annex A.2.1)
- Initial SoA scoping workshop - right-size the control set
- First ASIA for the three highest-risk AI systems (Annex A.5)
- Three quick wins the board can see immediately

**Phase 2 - PROVE Controls (91-180 days):**
- Internal AI Use Policy and supporting procedures (Annex A.2.2)
- SoA finalised and approved by AI Council
- Annex A control implementation for applicable controls
- Competence framework and awareness programme (Clause 7)
- ASIA completed for all material AI systems

**Phase 3 - SCALE Audit Readiness (181-365 days):**
- Documented information control system (Clause 7.5)
- Internal audit programme and first internal audit (Clause 9.2)
- First management review (AI Council agenda) (Clause 9.3)
- Corrective action cycle established (Clause 10)
- Third-party conformity assessment preparation (optional)

**Output:** Phased timeline with milestones, owners, dependencies, effort estimates, SoA development path, and quick-win list. Offer `proposal-generator` to scope and price the work, and note that the governance section of a `gps-ai-strategy-roadmap-generator` roadmap can be drawn from it.

### Mode 3 - Policy Suite Generator
*"Build the governance artefacts."*

Generate GPS-AI-voiced AI governance policy documents. Write for humans, not auditors.

**Five-policy suite:**
1. AI Policy (Clause 5.2 / Annex A.2.1) - public-facing commitment, board-approved
2. Internal AI Use Policy (Annex A.2.2) - staff obligations, practical and unambiguous
3. AI Risk Assessment Procedure (Clause 6 / Annex B) - how we identify and treat AI risks
4. AI System Lifecycle Policy (Annex A.6) - design through decommissioning
5. Data Governance for AI Policy (Annex A.7) - quality, lineage, bias, handling obligations

Each policy: Purpose → Scope → Definitions → Requirements → Roles and Responsibilities → Review Cycle → Version Control

Load `references/policy-templates.md` for GPS-AI template shells before writing.

### Mode 4 - Audit Readiness Checker
*"Are we ready for assessment?"*

Distinct from Mode 1 (which diagnoses maturity): Mode 4 prepares specific audit evidence for a formal third-party conformity assessment.

**Output package:**
- Clause-by-clause evidence register: required evidence, what exists, what is missing
- SoA readiness review: is the SoA complete, justified, and AI Council approved?
- ASIA evidence review: are all impact assessments documented and current?
- Critical nonconformity risk register: gaps that would fail a third-party audit
- Corrective Action Request (CAR) templates for each critical gap
- Auditor Q&A preparation guide: likely questions and recommended responses

Script available: `scripts/evidence_checklist_generator.py` (takes gap_assessment_results.json as input)

### Mode 5 - Board Governance Brief
*"What does the board need to know and decide?"*

Translate ISO 42001 into board language. Never use clause numbers or technical standard language in the executive summary. Lead with director obligations and strategic opportunity.

**Seven-section output:**
1. One-page executive summary: the governance imperative in plain English
2. Three decisions the board must make (scope, accountability, investment)
3. Director governance obligations extending to AI systems (duty of care)
4. Three risk categories: exposure without a governed AI approach
5. Three strategic opportunities: competitive advantage of governed AI
6. Recommended AI Council structure and first 90-day action plan
7. Board resolution template for AI governance programme approval
Appendix: ISO 42001 in plain English (one paragraph per clause, no jargon)

Voice: GPS-AI Executive register - direct, confident, board-literate, no vendor-speak.

### Mode 6 - Integration Mapper
*"We already hold ISO 9001 / 27001 - how do we integrate?"*

Map ISO 42001 requirements to existing management systems. Identify shared processes, documentation reuse, combined audit opportunities, and integrated implementation paths.

**Coverage:** ISO 9001, ISO 27001, ISO 31000, ISO 27701 (the four most common combinations)

For each integration:
- Clause mapping table: ISO 42001 → existing system equivalent
- Documents that can be extended rather than duplicated
- Combined audit opportunities
- Implementation sequencing and effort reduction estimate

**Output:** Integration matrix + consolidated roadmap + effort reduction estimate

### Mode 7 - Training and Awareness Builder
*"How do we build internal ISO 42001 literacy?"*

Never make training feel like compliance induction.

**Four-audience suite:**
1. Board - 30-minute briefing outline + talking points + five questions boards should ask
2. Leadership Team - half-day workshop agenda + facilitation guide + decision activity
3. AI Practitioners - full-day technical session + competency checklist + clause exercises
4. All Staff - 1-hour awareness module + assessment questions + FAQ document

---

## Sector Adaptation

Apply these lenses based on the client's sector:

| Sector | Priority Focus | Key Regulatory Overlay |
|--------|---------------|----------------------|
| Professional Services (Accounting, Legal) | Client data obligations, professional indemnity, algorithmic advice liability (A.9) | APPs, professional conduct rules |
| Manufacturing | Safety-critical AI (A.5), OT integration, product liability | WHS Act, ISO 9001 integration |
| Local Government | Public accountability (A.8), anti-discrimination, transparency | GIPA/FOIA, Anti-Discrimination Act |
| Education / TAFE | Student data, academic integrity, AI in assessment | ASQA requirements, Privacy Act |
| Regional Business | Right-sized implementation, practical quick wins, cost efficiency | APPs baseline, sector rules |

---

## Anti-Patterns - Never Do These

- Never produce enterprise-scale plans that overwhelm mid-market clients - right-size everything
- Never position certification as the primary goal - governance value comes first
- Never use fear-based framing or regulatory doom - always flip to opportunity
- Never treat all 38 Annex A controls as mandatory - the SoA scoping exists to right-size
- Never conflate ISO 42001 with EU AI Act compliance - complementary but distinct
- Never produce generic policies - GPS-AI voice throughout
- Never ignore existing management systems - always check ISO 9001/27001 integration opportunities
- Never use even-numbered lists or frameworks - GPS-AI standard is odd numbers (3, 5, 7)

---

## Production and hand-offs

**Produce the file.** Word outputs (Modes 3, 4 and 5, and the other written packages) are built with `gps-ai-document-style-system`; run its verification, render the file and look at every page. Mode 8 is built the same way, with its section map in `references/client-briefing-spec.md`. Board and training decks go to `presentation-architect`. Finish with `gps-ai-brand-qa`: Mode 2 for Word, Mode 5 for text.

**Works with these skills:**
- `ai-transformation-consulting` - methodology, voice, framework wording, general board papers and AI Council charters
- `gps-ai-diagnostic-analyser` - AI Governance Readiness results feed Mode 1
- `gps-ai-strategy-roadmap-generator` - uses Mode 2 for the governance section of a roadmap
- `proposal-generator` - scope and price an ISO 42001 engagement from the Mode 2 roadmap
- `roi-business-case-builder` - quantify the governance investment for Mode 5 board financials
- `stakeholder-empathy-mapping` - resistance mapping for sceptical boards or staff, and for the cultural side of adoption
- `presentation-architect` - Mode 5 board decks and Mode 7 workshop slides
- `thought-leadership-writer` - ISO 42001 articles, keynote content, Accountants Daily submissions
- `netlify-diagnostic-app-builder` (build) and `gps-ai-lead-magnet-builder` (lead magnet rules) - turn the Mode 1 gap assessment into an online lead-generation tool; `survey-mastery` only for question wording
- `sop-generator` - clause-specific SOPs and Clause 8 operational procedures

---

## GPS-AI Voice Standards

- British English: analyse, organisation, behaviour, programme, recognise
- Odd-numbered frameworks only: 3, 5, 7
- Active voice: "The AI Council approves the policy" not "The policy is approved"
- Collaborative "we" framing: "We recommend" not "The organisation should"
- No vendor-speak: no "leverage", "synergies", "best-in-class", "robust solution"
- Governance = enabler: always "permission to move fast with confidence" not "brake on AI adoption"
- Visual styling comes from `gps-ai-document-style-system`, Mode 8 included; do not hard-code colours here.

## Skill record
- Version: 2.6 (13 November 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.4 (website skills Stage 4 loose ends, part G); one independent review across Sweep 4b for 2.5 (part K); 2.6 a two-line content fix (part L)
- Full history: Notion > Skills Register > iso-42001-implementation
- Recent changes (last 3):
  - 2.6 (13 Nov 2026): leftovers round: the Mode 8 client briefing spec keeps lists odd-numbered (Andrew, 13 Nov 2026): CPA Australia takes three or five bullets (was four); the Corporations Act duties (s.180, s.181) become one body paragraph (were two bullets)
  - 2.5 (13 Nov 2026): Sweep 4b: the Mode 8 client briefing has no look of its own any more (Andrew, 13 Nov 2026): its palette (navy `003366`, teal `00A9A5` at 2.9:1 and others), Arial 10pt, 0.75 inch margins and own header and footer removed from `references/client-briefing-spec.md`, which now builds with `gps-ai-document-style-system` (standard cover with the reverse logo, header "GPS-AI - ISO/IEC 42001 AI Governance Briefing" and "[Sector] - Confidential", standard footer with the copyright line, signature block and closing call to action at the end, credentials in the signature block); priority colours from the status set (Critical problem, High caution, Medium body text, always with the word); six failing colour pairs gone; sizes written as half-points removed; every table re-widthed to 9026 DXA; seven sections listed, not six; "five-column" table corrected to three columns; maturity tiles coloured by the result; contact table puts the booking link first (contact standards Section 5); the About table names where each row comes from; brand QA Mode 2 added to its quality gates
  - 2.4 (13 Nov 2026): Mode 8 client briefing cover takes the title (Section 1) and the Medium form (Section 2, Andrew's choice) from gps-ai-contact-and-cta-standards instead of a retyped line ("Managing Director", "40 Years Cross-Sector Experience"); retyped credentials removed from its other facts and from SKILL.md