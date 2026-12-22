# Blueprint: VET qualification or accredited course

Status: active (October 2026). The general method for building any Australian VET qualification, accredited course or unit set. The Human-Led Leadership courses apply it through `hla-course-builder`, which holds their level profiles; any other qualification (for example Thinking Alongside AI, or a future course on another topic) applies it directly, with its own course profile recorded in the Dossier.

Contents:
- A. Name and when to use
- B. Intake additions
- C. Hard STOP gates
- D. Artefact set
- E. Standards
- F. Build order per unit
- G. Validation
- H. Routing
- I. Definition of done

---

## A. Name and when to use

VET qualification or accredited course: any course whose units have performance criteria, performance evidence, knowledge evidence and assessment conditions, delivered by a registered training organisation (RTO). This blueprint is compliance-driven and hard-gated: nothing is built until the gates in section C pass.

## B. Intake additions (on top of the engine's intake)

Ask one at a time and record each answer in the Dossier:
1. Which course, which code (training package qualification or accredited course ending WA, NAT or another state code) and which AQF level?
2. Which partner RTO and which regulator (TAC for WA-registered RTOs, ASQA nationally)? Never assume; partners change.
3. What content already exists, where is the master copy, and has the RTO changed it since hand-over?
4. Which units are in scope (the whole qualification, a cluster or a single unit)?
5. Which brand pack? An RTO template, if the RTO requires one, wins (`document-formatting-branding`).

## C. Hard STOP gates

Content cannot be built until all of these pass:
1. The course document or training package, and the units in scope, are analysed (`training-package-analyzer`).
2. Volume of learning is worked out and its justification is ready for RTO sign-off (`volume-of-learning-calculator`). For an accredited course, the hours come from the course document.
3. The assessment approach and the mapping are complete against performance criteria, performance evidence, knowledge evidence and assessment conditions (`assessment-mapping-specialist`).
4. Applicable legislation is identified and checked as current (`legislative-compliance-checker`).

These block all downstream production, whatever the deadline. Record each gate's state in the Dossier.

## D. Artefact set

Decide the set with Andrew per course and record it in the Dossier (and, for HLA, in the level profile). Do not copy one course's set into another without asking. A menu:

Per unit:
- Learner workbook or learner guide.
- Facilitator guide and session plans.
- Activity worksheets and a reading list.
- Slide deck or slide script.
- Formative knowledge check (never summative evidence).
- Assessment tools (the tool set is a design decision per course; record it).
- Assessment mapping matrix (one agreed layout: `assessment-mapping-specialist`, `references/amm_layout.md`).

Per qualification:
- Training and assessment strategy (TAS).
- Assessment validation plan and records; moderation records.
- RPL kit; reasonable adjustment procedure.
- Trainer and assessor requirements; learner handbook.
- Cross-unit foundation skills mapping.

The engine's three-scenario knowledge-check standard does not apply; VET assessment follows the mapped tools, the principles of assessment and the rules of evidence.

## E. Standards

- The 2025 Standards for RTOs, applied through `rto-compliance-checker` (the single home for clause references): the TAC WA Registration Standards 2025 for TAC-registered RTOs, the national Standards for ASQA-registered RTOs.
- The course document or training package, AQF level descriptors, and applicable legislation (WA by default).
- The brand pack governs presentation only.

## F. Build order per unit

1. Learner workbook first: it drives the content every other document refers to.
2. Facilitator guide, session plans, activity worksheets, reading list, slides.
3. Knowledge check.
4. Assessment tools.
5. Mapping matrix, checked against the tools as built.
6. Pre-use review of the tools (`rto-compliance-checker`).
Batch by unit or by stream.

## G. Validation

The engine's five-pass review applies to every artefact (gates-and-validation.md). Pass 2 includes the AQF level and the course document's exact unit titles and codes. Then `rto-compliance-checker` runs the pre-use review and prepares the validation pack. Outputs are "ready for RTO validation" or "for RTO sign-off": the RTO's credentialled validators decide, so never record a "compliant" verdict.

## H. Routing

| Element | Skill |
|---|---|
| HLA level facts, build order and artefact set | hla-course-builder |
| Unit facts, packaging rules, currency | training-package-analyzer |
| Hours and pacing | volume-of-learning-calculator |
| Teaching content: workbooks, facilitator guides, session plans, activities | learning-resource-developer |
| Mapping matrix | assessment-mapping-specialist |
| TAS, assessment tool drafting and checks, pre-use review, validation packs, accreditation readiness for a new course | rto-compliance-checker |
| Legislation | legislative-compliance-checker |
| Branded Word files | document-formatting-branding |
| Slides | presentation-architect |
| Positioning GPS-AI to RTOs (only when Andrew asks) | ai-transformation-consulting (education-provider reference) |

## I. Definition of done

Every artefact in the agreed set has passed the five-pass review and Andrew's approval; the mapping is complete; the pre-use review is done; the validation pack is ready for the RTO's validators. Hand-over to the RTO records which version went over and when, because the RTO may adapt it afterwards.
