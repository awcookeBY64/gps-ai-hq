---
name: "legislative-compliance-checker"
description: "Works out which legislation a VET unit of competency or other learning content needs, by jurisdiction (WA by default), checks each Act is current through citation-currency-checker, and reports whether the learner guide or lesson covers it. Use for \"which legislation does HLA314 need\", \"legislation coverage in this learner guide\", \"is this Act still current\", \"which laws apply to this SMS lesson\", \"WHS law for a WA cohort\". Not for RTO Standards or document checks (rto-compliance-checker), unit facts (training-package-analyzer), writing the teaching content (learning-resource-developer), sector accuracy in SMS variants (au-sector-content-specialist), general fact-checking (gps-ai-content-verifier) or a business initiative's compliance (legal:compliance-check). Not legal advice."
---

# Legislative Compliance Checker

Finds the legislation a unit or lesson needs, confirms each Act is current, and checks whether the learning material covers it at the right depth. Andrew prepares this for the RTO; the RTO signs it off. It is not legal advice and never a "compliant" verdict.

Scope: deliver the matrix and coverage report asked for, at the scope asked. If a better approach exists, say so in a line and carry on. Stop and report when done.

## Inputs

1. **The requirement source.**
   - VET unit: the unit's knowledge evidence, performance criteria and assessment conditions. For HLA units, read the course document copy (search `**/training-package-analyzer/references/courses/*.md`). For training package units, use training-package-analyzer. If neither is available or training.gov.au renders empty, ask Andrew to attach the unit or course file. Never rebuild unit content from memory.
   - Non-VET content (an SMS lesson, a workshop module): the draft itself and any regulated claims it makes.
2. **The material to check** (learner guide, workbook, lesson draft), if coverage is wanted.
3. **Jurisdiction.** WA is the default for GPS-AI work, so cite the Work Health and Safety Act 2020 (WA), not the model Act. If the course, client or cohort may cover other states, or it is unclear, ask: "Which state or territory, or national?"

Ask for missing inputs one at a time.

## Starter list

`references/common_legislation.md` is a dated starter list (checked 10 October 2026) by topic, with a jurisdiction column, WA and Victorian WHS variants, AI-relevant instruments for HLA and Thinking Alongside AI units, and the VET regulation instruments. Read it at step 2. It is a starting point only; every entry used is checked live at step 3.

## Workflow

### 1. Find the legislative requirements

From the unit, list every phrase that points to law: "relevant legislation", "WHS legislation", "privacy legislation", "anti-discrimination", "codes of practice", "standards", "regulatory requirements". Note where each appears (PC, KE, PE, assessment conditions or range of conditions).

Example: HLA314 KE "Key legislation and standards relating to privacy, safety and ethics in AI use" and range of conditions "access to workplace or simulated policies on AI, privacy, ethics and safety".

For non-VET content, list each claim that depends on a law (for example "employers must..." or a stated deadline).

### 2. Match to instruments

Use the starter list for the jurisdiction. Keep laws (Acts and regulations) separate from codes of practice, standards and guidance, and say which is which, since learners must not mistake voluntary guidance for law. In national materials, name the Commonwealth Act, plus "or the equivalent state or territory law", with WA and Victorian examples for WHS.

### 3. Check currency live

Hand the list to citation-currency-checker. It confirms each instrument's current name, status, recent amendments and commencement dates from legislation.gov.au, legislation.wa.gov.au or the regulator. Record the source and the date checked against each line. Anything that cannot be confirmed is marked "verify live", not guessed. Note dates that fall inside the course's life, for example the Privacy Act automated-decision transparency duties from 10 December 2026.

### 4. Check coverage (if material was supplied)

Read the material and, for each requirement, record:
- whether it is covered, and where (session, page or day);
- whether the name, year and jurisdiction are correct and current;
- whether the depth fits the level: Certificate II and III usually need awareness and plain-language duties ("the law says you must..."), Certificate IV and above need provisions applied to workplace cases. This is a GPS-AI rule of thumb; the unit wording always wins.

Flag as **Gap**: requirement not covered; superseded or wrong Act (for example "OH&S Act" for a WA cohort, or the Aged Care Act 1997); a state Act in national material without the alternatives; no "current as at" date; long reproductions of Act text.
Flag as **Review**: brief mention only; no workplace example; state variations missing; currency unclear.

### 5. Share for approval

Present the matrix and coverage report to Andrew before any change goes into the materials. Offer fixes as options; do not edit the learner guide, workbook or lesson until he approves. Approved content changes go to learning-resource-developer (VET) or back to the content's own skill.

## Outputs

**Legislation coverage matrix**, as the Claude Sheets type unless Andrew names a format (Docs if he wants a narrative). Columns:

| Requirement (unit wording and location) | Instrument | Law or guidance | Jurisdiction | Current status, source, date checked | Coverage in material | Flag (Gap, Review, OK) | Suggested fix |

**Coverage summary**: three to five lines, ending "Ready for RTO validation" or "Gaps to resolve before RTO sign-off", never "compliant".

Keep it to the matrix and summary, with no restated method or filler sections. Branded GPS-AI documents go through gps-ai-document-style-system; HLA courseware formatting is owned by document-formatting-branding.

## Who calls this skill

- **course-production-engine**: VET builds, and SMS or other courses that make regulated claims (run before pilot).
- **hla-course-builder**: legislation content for HLA units (for example HLA314).
- **learning-resource-developer**: when drafting sessions that teach legislation; it receives the approved matrix and writes the content.
- **rto-compliance-checker**: may cite the coverage matrix as evidence that resources reflect current practice. Clause references stay with it.

For SMS or micro-course lessons this skill answers "which laws apply" and "is this law current"; au-sector-content-specialist keeps sector accuracy and cultural safety.

## Done when

- Every instrument in the matrix has been checked live, with source and date.
- Every unit requirement has a row, and every row has a flag.
- The jurisdiction is stated at the top.
- Andrew has the matrix and summary and has approved, or declined, the suggested fixes.

## Skill record
- Version: 2.1 (11 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > legislative-compliance-checker
- Recent changes (last 3):
  - 2.1 (11 Oct 2026): not-for line: general fact-checking goes to gps-ai-content-verifier only (Batch 13 checker split)
  - 2.0 (10 Oct 2026): rebuilt lean; WA default jurisdiction; dated starter list with AI instruments and 2025 VET Standards; missing scripts and references removed; live currency via citation-currency-checker; Sheets matrix; approval gate; callers named