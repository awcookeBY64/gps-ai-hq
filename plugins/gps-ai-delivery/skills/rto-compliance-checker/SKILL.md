---
name: rto-compliance-checker
description: "Checks Australian VET documents against the 2025 Standards for RTOs (TAC WA Registration Standards 2025 by default for HLA; national 2025 Standards for ASQA RTOs; ask which regulator for other courses) and prepares them for partner RTO sign-off: TAS and assessment tool checks and drafts, pre-use review, validation packs, industry engagement records, TAC or ASQA audit preparation, and accreditation readiness for new courses such as Thinking Alongside AI. Single home for VET clause references. Use for: check this TAS, draft a TAS, review this assessment tool, prepare a validation pack, ready for audit, ready to submit for accreditation. Not for unit facts (training-package-analyzer), mapping matrices (assessment-mapping-specialist), hours (volume-of-learning-calculator), legislation (legislative-compliance-checker), HLA builds (hla-course-builder) or generic compliance tracking (operations:compliance-tracking)."
---

# RTO Compliance Checker

Andrew is a course developer working with RTOs, not an RTO. This skill checks documents against the RTO Standards and prepares material for the partner RTO. The RTO's credentialled people make the decisions. So every output says "ready for RTO validation" or "for RTO sign-off", never that a document "meets the Standards" or has "passed validation".

Deliver what was asked at the scope asked. If a better approach exists, say so in a line and carry on. Stop and report when done.

## Before any mode

Ask these one at a time, skipping any the conversation already answers:
1. **Which course, which RTO, which regulator?** The current HLA partner (October 2026) is Futures Education & Training, registered with TAC (WA), so HLA work defaults to the TAC Registration Standards 2025. For any other course, ask.
2. **Where is the document?** Ask Andrew to attach it, or give its location. Read it in full before judging it.
3. **Where does the unit data come from?** Training package units: training.gov.au. Accredited courses (codes ending WA, NAT or another state code, for example VIC; the HLA courses end WA): the course document copy held by training-package-analyzer (search `**/training-package-analyzer/references/courses/*.md`). If neither is available, ask Andrew to attach the unit or course file. training.gov.au pages often render empty to a web fetch; in that case ask Andrew to download and attach the file. Never rebuild unit content from memory, because invented performance criteria would make the whole check wrong.

Read `references/standards-2025.md` before citing any Standard. It is the single home for clause references, and other VET skills point to it. Do not cite the Standards for RTOs 2015: they were replaced on 1 July 2025 (nationally) and 1 January 2026 (TAC).

## Choose the mode

| Andrew asks | Mode |
|---|---|
| Check this TAS, assessment tool, policy or learner information | 1. Document check |
| Review this tool before use, prepare a validation pack, record industry input, check materials for current practice | 2. Validation and industry engagement |
| Is this course material ready to submit for accreditation? | 3. Accreditation readiness |
| Draft a TAS or a non-HLA assessment tool | 4. Drafting |
| Get ready for a TAC or ASQA audit | Audit document set checklist in `references/tas-requirements.md` section 5, then 1 for each document and 2 for validation and industry evidence |
| Which clause covers X? | Answer from `references/standards-2025.md` |

## 1. Document check

1. Identify the document type, course, AQF level and regulator.
2. Read the reference for the type:
   - TAS: `references/tas-requirements.md`
   - Assessment tool: `references/assessment-principles.md`
   - Level fit of tasks or outcomes: `references/aqf-level-descriptors.md`
   - Anything else: the matching quality area in `references/standards-2025.md`
3. Read the document against the reference, line by line. For each item, record "evidence found", "partly there" or "not yet", with the page or section and a short quote.
4. Hand off what belongs elsewhere instead of judging it here:
   - Mapping gaps: assessment-mapping-specialist
   - Hours and pacing: volume-of-learning-calculator
   - Legislation named in content: legislative-compliance-checker
   - Unit codes or releases: training-package-analyzer
5. Report (format below).

## 2. Validation and industry engagement

Andrew prepares validation packs and runs the pre-use review of assessment tools (Standard 1.3). The RTO's validators decide outcomes (Standard 1.5). Templates are in `references/validation-templates.md`; use the RTO's own forms first if it has them.

**Pre-use review (1.3).** Apply the checklist in `references/assessment-principles.md` section 4. Output a pre-use review record with the changes needed and a status of "ready for RTO validation" or "not yet ready, because...".

**Validation pack (1.5).** Assemble the pack so the RTO's panel can work quickly:
- The unit extract, tools, marking guides, mapping matrix and pre-use review record.
- A risk-based sample of learner work, with the reasons for the choice.
- The questions the panel needs to decide.

Remind the RTO what 1.5 asks of the panel:
- Validators with industry skills, current practice and a Credential Policy credential.
- An outcome not decided solely by the person who designed or delivered the training or assessment.
- Every product on scope validated at least once in 5 years, more often by risk.

Leave the outcome section blank for the panel.

**New course with no completed learner work** (for example the first cohort of 52933WA): do the pre-use review only. Say in the pack that judgement validation follows after the first cohort, and suggest a date tied to the RTO's validation plan.

**Industry engagement (1.2).** Draft an industry engagement record from what Andrew tells you (who, when, what they advised, what changed). Do not invent consultations or contacts. If there is no evidence yet, list who could be asked and what to ask them.

**Industry currency of materials.** Use the currency review template:
- Tools, practice, terminology and dated statistics: check them here.
- Legislation: send to legislative-compliance-checker.
- General fact checks: gps-ai-content-verifier, or citation-currency-checker for citations.

## 3. Accreditation readiness

For material built to a qualification structure but not yet accredited, such as Thinking Alongside AI. Read `references/course-accreditation.md`.

1. Ask: WA (TAC, AQTF 2021 Standards for Accredited Courses) or national (ASQA, Standards for VET Accredited Courses 2021)? Which AQF level? Is there a partner RTO?
2. Ask training-package-analyzer for the duplication scan of training.gov.au. Wait for its result before judging duplication, because a duplicate course cannot be accredited.
3. Work through the readiness checklist in the reference, recording the evidence found for each item.
4. Report the gaps to close before lodging, in priority order. Say "ready to lodge, subject to Andrew's review" only when every item has evidence. Never predict that a course will be accredited.

Until a course is accredited, do not call it a Certificate III (or any qualification) in client-facing text.

## 4. Drafting

For a TAS or an assessment tool for a course other than HLA. HLA assessment tools go to hla-course-builder; mapping matrices go to assessment-mapping-specialist.

1. Ask for the RTO's own template. Where one exists, draft inside it, because the RTO's auditors know its layout.
2. Gather the unit or course data (see "Before any mode") and, for a TAS, hours from volume-of-learning-calculator.
3. Share an outline first: the sections (`references/tas-requirements.md` sections 1 and 2 for a TAS; `references/assessment-principles.md` section 3 for a tool), with what will go in each and what is still missing. Write only after Andrew approves the outline.
4. Draft in plain British English. Leave RTO-only details (fees, staff names, policy references) as clearly marked gaps rather than guessing.
5. Run the matching check from mode 1 on the draft and list any remaining gaps.
6. Status line: "Draft for RTO sign-off".

## HLA courses: short note

- Human-Led Leadership for the AI Era has three WA accredited courses: 52939WA Certificate II, 52933WA Certificate III (accredited; content with the partner RTO for a 2027 LMS launch) and 52938WA Certificate IV (no content yet; 2027 at the earliest).
- Regulator: TAC. Partner RTO: as named in "Before any mode" above.
- Unit data: Cert III from the course document copy in training-package-analyzer; Cert II and Cert IV from the Curriculum Guide PDFs named in hla-course-builder's level profiles.
- The HLA build, artefact set and courseware branding belong to hla-course-builder and document-formatting-branding. This skill only checks HLA documents against the Standards.
- The HLA level profiles (Cert II, III and IV facts, tool sets, older TAS notes and evidence ideas) are in hla-course-builder. The Cert III assessment approach varies by unit, and Andrew's folder holds the hand-over version, which the RTO may have adapted: confirm before relying on it.

## Report format and output

Default: a Claude Docs document, unless Andrew names a file format. Use a branded GPS-AI Word file via gps-ai-document-style-system, and HLA courseware via document-formatting-branding. Before writing anything longer than about two pages, share the outline and get Andrew's go-ahead.

Report structure:
1. **Header:** document, version, course, regulator and Standards used, date checked.
2. **Summary:** three lines. What is ready for RTO sign-off, the main gaps, and the next step.
3. **Gaps to close,** most important first. Each with the Standard, the evidence (page and quote), why it matters, and the suggested change.
4. **Items with evidence found:** a short list.
5. **Hand-offs:** what was passed to which skill.
6. **Questions for Andrew or the RTO.**

Write in plain British English, with no filler sections or repeated summaries. A single-document check usually fits in two to four pages.

**Done when:** every item in the relevant checklist has a status with a location, the hand-offs are named, and the report is in the Docs document (or the format Andrew asked for), with its status line saying "for RTO sign-off" or "ready for RTO validation".

## Reference files

| File | Read when |
|---|---|
| `references/standards-2025.md` | Before citing any Standard; regulator and instrument names; credentials; translating old 2015 citations |
| `references/tas-requirements.md` | Checking or drafting a TAS |
| `references/assessment-principles.md` | Checking an assessment tool; pre-use review checklist |
| `references/aqf-level-descriptors.md` | Judging AQF level fit (verify before use) |
| `references/validation-templates.md` | Validation packs, pre-use review records, industry engagement and currency records |
| `references/course-accreditation.md` | Accreditation readiness mode |

## Skill record
- Version: 2.1 (10 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for accreditation readiness and full audit preparation runs
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > rto-compliance-checker
- Recent changes (last 3):
  - 2.1 (10 Oct 2026): parked HLA notes file removed (contents moved into hla-course-builder's level profiles); HLA short note points there
  - 2.0 (10 Oct 2026): rebuilt for the 2025 Standards (TAC default, ASQA national); merged validation-quality-assurance; added accreditation readiness; removed placeholder scripts, mapping reference and stale Cert II HLA mode
