---
name: training-package-analyzer
description: "Pulls unit and qualification facts for Australian VET work (elements, performance criteria, evidence, assessment conditions, foundation skills, packaging rules) from training.gov.au, or from the accredited course document for accredited courses (code ending WA, NAT or another state code); holds the 52933WA HLA Certificate III Curriculum Guide copy. Also checks unit currency and runs the overlap scan of existing qualifications for accreditation readiness. Triggers: unit details, what is in HLA301, packaging rules, electives, is this unit current, superseded unit, does this course duplicate anything. Not for Standards, TAS or accreditation checks (rto-compliance-checker), mapping matrices (assessment-mapping-specialist), hours (volume-of-learning-calculator), teaching content (learning-resource-developer) or HLA builds (hla-course-builder)."
---

# Training Package Analyzer

Supplies the facts about units and qualifications that other VET skills build on. It reads the source, extracts what is there and reports it plainly. It does not judge compliance, write assessment tools or set hours.

**Scope.** Deliver the facts asked for, at the scope asked for. If a better approach exists (for example, checking currency before extracting), say so in one line, then carry on as asked. Stop and report when done.

**Golden rule.** Unit content comes only from a source in front of you: the course document copy, a training.gov.au page that rendered, or a file Andrew attaches. Never rebuild performance criteria, evidence or conditions from memory, because a wrong word in a unit flows into every tool built on it.

## Step 1: Which kind of product is it?

Ask this first, every time:

| Code looks like | What it is | Where the unit content lives | Go to |
|---|---|---|---|
| Ends in WA, NAT or another state code (for example VIC), such as 52933WA or 11287NAT | Accredited course | The accredited course document | Step 2A |
| Letters plus numbers with no WA, NAT or other state code ending (for example BSB30120, BSBLDR413) | Training package qualification, skill set or unit | training.gov.au | Step 2B |
| HLA unit code (for example HLA301) | A unit inside an HLA accredited course | The course document | Step 2A |
| Not sure | Ask Andrew | - | - |

An accredited course can also import training package units (52933WA imports BSBLDR413, BSBPEF403, BSBTWK410/401, CHCDIV001 and ICTICT214). Read their text from the course document, and check their currency on training.gov.au (Step 3).

## Step 2A: Accredited course (code ending WA, NAT or another state code, for example VIC)

1. **Find the course document.** Search `**/training-package-analyzer/references/courses/*.md`. Each file is a Markdown copy of a course document, named by course code.
   - 52933WA Certificate III in Human-Led Leadership for the AI Era: `references/courses/52933WA-curriculum-guide.md` (Version 1.0 Draft, copied 10 October 2026).
   - 52939WA Certificate II and 52938WA Certificate IV: no copy yet. Ask Andrew to attach the course document, and offer to add a copy the same way.
   - Any other course: ask Andrew to attach the course document.
2. **Read the header of the copy** and tell Andrew its version and date in one line. If he has a later version, ask him to attach it and use that instead.
3. **Extract** what was asked for: course overview, entry requirements, nominal hours, packaging rules, or a unit's fields. HLA units use this layout: Application, Elements and Performance Criteria, Foundation Skills table, Range of Conditions, Unit Mapping, Performance Evidence, Knowledge Evidence, Assessment Conditions.
4. **Quote the wording exactly.** Do not tidy or correct the course document. If you spot an inconsistency (the copy's header lists the known ones for 52933WA), report it separately for Andrew to raise with the course owner.
5. **Use training.gov.au only** for the course's status and accreditation period, and for imported training package units.

Context only, owned by rto-compliance-checker: WA accredited courses are accredited by the Training Accreditation Council (TAC) under the AQTF2021 Standards for Accredited Courses. Courses accredited nationally by ASQA follow the Standards for VET Accredited Courses 2021. Do not apply or interpret these rules here.

## Step 2B: Training package product (training.gov.au)

1. **Find the code.** If Andrew gives a title, not a code, use WebSearch with `site:training.gov.au <title>`. Confirm the training package, AQF level and status before going further.
2. **Fetch the page** with WebFetch at `https://training.gov.au/Training/Details/<CODE>`.
3. **If the page comes back empty or as a shell** (this happened on 10 October 2026 for both qualification and unit pages), do not guess. Ask Andrew to download the unit or qualification file (Word or PDF) from training.gov.au and attach it. Read that file instead.
4. **Extract** the fields asked for. Read `references/unit_of_competency_structure.md` for what each field means and how to lay it out. For qualifications, read `references/training_package_structure.md` and `references/packaging_rules_guide.md`.
5. **Record the release number and date** you read, so later skills can cite the exact version.

## Step 3: Currency check

Use this when asked whether a code is current, and before any unit is used in new material.

1. For each code, WebFetch its training.gov.au page and read the status (Current, Superseded, Deleted, Expired or Non-current), the release and the "superseded by" link.
2. If the page renders empty, try WebSearch for the code. Treat search snippets as a lead, not proof: say "not confirmed" and ask Andrew to check the status on the page or attach the file.
3. Report one row per code: code, title, status, release and date, replacement code, whether the replacement is marked equivalent, and the action. Never report a code as current unless you read its status that day.

For a superseded unit, note the replacement and the equivalence statement, and flag where the old code appears (TAS, mapping, learner materials) so the owner skill can update it.

## Step 4: Packaging rules check

Use this when Andrew proposes a unit selection for a qualification or course.

1. Get the packaging rules from the source (Step 2A or 2B).
2. Check: total units; all core units present; elective count and group rules; import limits; prerequisites; any prohibited combinations. `references/packaging_rules_guide.md` has the checklist and common traps.
3. Report each rule as met, not met or unclear, with the reason. Say "for RTO sign-off". Never say a selection is "compliant".

## Step 5: Overlap scan for accreditation readiness

rto-compliance-checker calls this in its accreditation-readiness mode (for example, for Thinking Alongside AI). Both accreditation standards have a no-duplication rule, worded differently. WA (TAC): AQTF2021 Standards for Accredited Courses, Standard 4.1 - the course must not duplicate, by title or coverage, the outcomes of an endorsed training package qualification, skill set or existing accredited course (checked 10 October 2026). National (ASQA): Standards for VET Accredited Courses 2021, clause 9 - verify the wording before quoting it. rto-compliance-checker owns both rules; this step only supplies the evidence, so scan for existing accredited courses as well as training package products.

1. **Get the proposal:** the proposed title, AQF level, outcome statement and draft unit titles. Ask Andrew one question at a time for anything missing.
2. **Search.** Use WebSearch on training.gov.au and the wider web for:
   - qualifications and skill sets with similar titles or outcomes, at the same and adjacent AQF levels;
   - current accredited courses (WA, NAT and other state codes), including Andrew's own HLA courses;
   - units that cover the same outcomes (these could be imported instead of written from scratch).
   Use several phrasings (for example "AI", "artificial intelligence", "digital", "leadership", "human-centred"). Record each search and its date.
3. **Compare** each candidate against the proposal's title and outcomes: high, partial or low overlap, with the reason.
4. **Report** a table of candidates, a list of search terms and dates, and a short plain-English summary of the duplication risk. Do not decide whether a course duplicates another. That judgement belongs to rto-compliance-checker, and TAC or ASQA make the final call. If training.gov.au pages render empty, say which results rest on search snippets only.

## Output

- **Default:** a plain-English table in chat, with the source and version stated under it.
- **JSON** only when another skill asks for structured unit data. Use the field names in `references/unit_of_competency_structure.md`.
- **Long outputs** (more than about two units in full, or a whole qualification): share the outline and get Andrew's go-ahead first. Then use a Claude Docs document, or the Sheets type for tables, unless Andrew names a file format. Branded GPS-AI documents go through gps-ai-document-style-system. HLA courseware goes through document-formatting-branding.
- **Length:** give the fields asked for, word for word, with no extra summaries.

## Hand-offs

| Request | Skill |
|---|---|
| Standards, TAS, assessment tool checks, validation, accreditation readiness | rto-compliance-checker |
| Mapping performance criteria and evidence to assessment tasks | assessment-mapping-specialist |
| Hours, duration and pacing | volume-of-learning-calculator |
| Session plans, learner and facilitator content | learning-resource-developer |
| Which legislation a unit needs | legislative-compliance-checker |
| HLA programme build and artefact set | hla-course-builder |
| Course build outside VET specifics | course-production-engine |

When another skill asks for unit data, return the fields it needs, the source file or page, and the version and date.

## Reference files

| File | Read when |
|---|---|
| `references/courses/52933WA-curriculum-guide.md` | Any HLA Certificate III unit, packaging rule, entry requirement or hours question |
| `references/training_package_structure.md` | Reading training.gov.au, decoding codes, status meanings, finding companion volumes |
| `references/unit_of_competency_structure.md` | Extracting unit fields, or returning structured unit data |
| `references/packaging_rules_guide.md` | Checking a unit selection against packaging rules |
| `references/foundation_skills_framework.md` | Reading or describing a unit's foundation skills, or entry LLN levels |

## Completion check

Done means: the product type was confirmed; every field reported came from a named source with a version and date; currency was read that day for any unit going into new material; gaps or empty pages were reported, not filled from memory; and the output went to chat, or to the agreed document type.

## Skill record
- Version: 2.0 (10 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for overlap scans across many candidate courses
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > training-package-analyzer
- Recent changes (last 3):
  - 2.0 (10 Oct 2026): Added the accredited-course route and the 52933WA Curriculum Guide copy, the currency and overlap-scan steps, and WebSearch/WebFetch with an empty-page fallback; removed the placeholder scripts and the calls to missing scripts; corrected the reference files.
