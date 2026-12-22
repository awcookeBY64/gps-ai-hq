---
name: assessment-mapping-specialist
description: "Builds and checks assessment mapping matrices (AMMs) for Australian VET units: maps every performance criterion, performance evidence, knowledge evidence, foundation skill and assessment condition to specific tasks, then runs a mapping check against Outcome Standards 1.3 and 1.4 so the tool is ready for RTO validation. Owns the one agreed AMM layout. Covers accredited course units such as HLA301 and training package units. Triggers: AMM, mapping matrix, map the assessment tasks to the unit, is every PC covered, check this mapping, cluster these units. Not for unit facts (training-package-analyzer), Standards, TAS, pre-use review or validation packs (rto-compliance-checker), hours (volume-of-learning-calculator), branded VET documents (document-formatting-branding) or the HLA build plan (hla-course-builder)."
---

# Assessment Mapping Specialist

Builds the assessment mapping matrix (AMM) for a unit or cluster of units and checks it. The matrix shows, item by item, where each unit requirement is assessed, so the partner RTO's validators can check coverage quickly.

Andrew is a course developer working with RTOs, not an RTO. The output of this skill is a matrix and a mapping check marked "Ready for RTO validation" or "Not yet ready for RTO validation". It is never a statement that assessment is compliant, and never a validation outcome: under Outcome Standard 1.5 the RTO's credentialled validators decide, and the outcome cannot rest solely with the person who designed the tool.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line and carry on. Stop and report when done.

## Before starting

Ask these one at a time, skipping any the conversation already answers:

1. **Which unit or units, and which course?**
2. **Which RTO and which regulator?** The current HLA partner (October 2026) is Futures Education & Training, registered with TAC (WA). For any other course, ask.
3. **Where is the assessment tool?** For a new matrix, the task list or draft tool; for a check, the tool and the existing matrix. Ask Andrew to attach them if they are not in the conversation.

## Get the unit requirements

The matrix is only as good as the unit text it copies, so take it from the source, word for word.

- **Accredited course units** (codes ending "WA", including all HLA units): search `**/training-package-analyzer/references/courses/*.md` for the course document copy (for example `52933WA-curriculum-guide.md` for the HLA Certificate III, Version 1.0 Draft). Use the unit's Elements and performance criteria, Foundation Skills, Range of Conditions, Performance Evidence, Knowledge Evidence and Assessment Conditions.
- **Training package units:** ask training-package-analyzer for the unit's fields from training.gov.au, with the release and date. Check the unit is current.
- **Neither available** (for example a course without a stored copy, or a training.gov.au page that renders empty): ask Andrew to download and attach the unit or course document.

Never write unit requirements from memory or from a similar unit. An invented performance criterion makes the whole matrix wrong, and the RTO's validators will compare it line by line.

If the source has inconsistencies (titles or codes that differ between pages), copy the unit page as written and list the inconsistency for Andrew rather than correcting it.

## Choose the task

| Andrew asks | Do |
|---|---|
| Build a matrix for a unit or tool | 1. Build |
| Check this matrix, is every PC covered | 2. Mapping check |
| Assess these units together | 3. Cluster, then 1 and 2 |
| Which skill checks the whole tool or the TAS? | Hand to rto-compliance-checker |

## 1. Build

1. Read `references/amm_layout.md`. It is the single layout; use its tabs, columns and status words exactly. The first time the layout is used, show Andrew tabs 0 to 6 (names and column headings) and get his confirmation before filling them, because the exact tabs and columns have not yet been confirmed with him.
2. Fill tab 0 (unit details) and copy every unit item into tabs 1 to 5, word for word. Check the counts against the source.
3. Map each item to tasks and locations, following `references/mapping_principles.md` sections 2 to 5 and `references/aqf_mapping_guidance.md` for the course level.
   - If the tool exists, map what is actually in it.
   - If the tool is still being designed, propose task assignments and mark them "Proposed" in Notes, so they are not mistaken for an existing tool.
4. Where an item has no task, record it as a gap, with a suggested task. Do not stretch an unrelated task to cover it.
5. Run the mapping check (section 2 below) and fill tab 5 and the GPS-AI part of tab 6.

Before building more than one unit, share the first unit's matrix (or its tab 1) with Andrew and get his go-ahead on the approach.

## 2. Mapping check

Work through `references/mapping_principles.md` section 6 by reading the tool and the matrix side by side:

- **Coverage and alignment:** counts match; every mapping names a task and location; the matrix matches the actual tool.
- **Principles of assessment (Standard 1.4):** fairness, flexibility, validity, reliability.
- **Rules of evidence (Standard 1.4):** validity, sufficiency, authenticity, currency.
- **Pre-use review (Standard 1.3):** note whether rto-compliance-checker has reviewed the tool; recommend it if not.

Give each row Evidence found, Partly there or Not yet, with the task and location. The overall status is "Ready for RTO validation" only when there are no Not yet rows. Otherwise it is "Not yet ready for RTO validation", with the gaps listed.

Problems in the tool beyond mapping (unclear instructions, missing marking guides, reasonable adjustment wording) go to rto-compliance-checker for its pre-use review, not here.

## 3. Cluster

Read `references/clustering_guidelines.md`. Analyse the overlaps, confirm the assessment conditions are compatible, then build one clustered matrix with a Unit column, and check every unit's items in full.

## Output

- **Default:** a spreadsheet in the Claude Sheets type, one matrix per unit or cluster, which Andrew can export to Excel.
- **Branded Word:** only when Andrew asks. Pass the finished matrix to document-formatting-branding, which builds VET courseware for HLA and any other course. The builder keeps the six sections and their order.
- **Other formats:** only when Andrew names one.

In chat, give a short summary:
1. Unit or units, and the source and version of the unit text.
2. Counts per section (items in unit and items mapped).
3. The status line.
4. Gaps, most important first, each with the tab and row and a suggested fix.
5. Inconsistencies found in the source, and questions for Andrew.

Keep the summary to the substance, with no repeated tables or filler.

**Done when:** every unit item is in the matrix word for word, every row has a task and location or is listed as a gap, tabs 5 and 6 (GPS-AI part) are filled, and the matrix is in the Sheets type (or the format Andrew asked for) with its status line.

## When called by another skill

| Caller | Receives |
|---|---|
| hla-course-builder | The AMM for each HLA unit in the agreed layout, plus the gap list, for its artefact set |
| course-production-engine | The matrix and the status line for its VET gate "assessment mapping is complete". Report "Ready for RTO validation" as the pass and "Not yet ready" with gaps as the fail |
| course-audit-analyser | Whether a matrix exists per unit, its status, and its open gaps |
| document-formatting-branding | The finished matrix content to build as a branded Word document, sections in order |
| rto-compliance-checker | The matrix and mapping check for its pre-use review (1.3) and the validation pack (1.5) |

Each caller should find the layout by searching `**/assessment-mapping-specialist/references/amm_layout.md` and point to it, rather than keep its own version.

## Hand-offs

| Need | Skill |
|---|---|
| Unit or qualification facts, unit currency | training-package-analyzer |
| Standards, TAS, pre-use review, validation packs, industry engagement | rto-compliance-checker |
| Hours and pacing | volume-of-learning-calculator |
| Learning content and session plans | learning-resource-developer |
| Legislation a unit needs | legislative-compliance-checker |
| HLA build plan and artefact set | hla-course-builder |
| Branded documents | document-formatting-branding (VET courseware, any course) |

## Reference files

| File | Read when |
|---|---|
| `references/amm_layout.md` | Every build or check; the one agreed layout and status words |
| `references/mapping_principles.md` | Filling a matrix (sections 2 to 5) and running the mapping check (section 6) |
| `references/aqf_mapping_guidance.md` | Choosing methods, depth and frequency for the course level |
| `references/clustering_guidelines.md` | Two or more units assessed together |

Standards wording and clause references are owned by rto-compliance-checker (`references/standards-2025.md`). The Standards for RTOs 2015 were replaced on 1 July 2025 (nationally) and 1 January 2026 (TAC); do not cite their clause numbers.

## Skill record
- Version: 2.1 (10 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for multi-unit or clustered builds
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > assessment-mapping-specialist
- Recent changes (last 3):
  - 2.1 (10 Oct 2026): branded matrices go to document-formatting-branding for any VET course
  - 2.0 (10 Oct 2026): rebuilt for the 2025 Standards (1.3 and 1.4); one agreed AMM layout in references/amm_layout.md, Sheets by default; accredited course route via the course document copy; placeholder scripts and missing references removed; "ready for RTO validation" in place of compliance verdicts
