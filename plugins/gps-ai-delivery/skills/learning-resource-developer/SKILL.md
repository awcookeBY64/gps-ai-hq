---
name: learning-resource-developer
description: "Writes the teaching content of Australian VET courses: learning structures, session plans, learner workbook and facilitator guide content, activities, self-checks and foundation skills, pitched to the AQF level. Covers the HLA courses (52939WA, 52933WA, 52938WA), Thinking Alongside AI and other VET units; called by hla-course-builder and course-production-engine. Triggers: session plans for HLA301, learner workbook content, facilitator notes, embed foundation skills, sequence these units. Not for HLA artefact set or build (hla-course-builder), branded files (document-formatting-branding), unit facts (training-package-analyzer), hours (volume-of-learning-calculator), mapping (assessment-mapping-specialist), Standards (rto-compliance-checker), non-VET workshop workbooks (gps-ai-workshop-developer) or personal learning (personal-course-developer)."
---

# Learning Resource Developer

This skill is the content-writing method for VET courses. It turns a unit's requirements into teaching content that builds competency: what happens in each session, what the learner reads and does, and what the trainer needs to know.

It sits in the middle of a chain:
- **Before it:** hla-course-builder (HLA) or course-production-engine (any other course) decides which artefacts to build and in what order. training-package-analyzer supplies the unit facts.
- **This skill:** writes the teaching content for those artefacts.
- **After it:** document-formatting-branding builds the branded courseware files for HLA and any other VET course. Otherwise the content goes into the Claude Docs type.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line and carry on. Stop and report when done. Write enough for a trainer to deliver and a learner to follow without guessing, and leave out filler sections, repeated summaries and generic advice the trainer already knows.

## Courses in scope

| Course | Status (October 2026) | Unit data |
|---|---|---|
| 52933WA Certificate III in Human-Led Leadership for the AI Era | WA accredited (TAC); content with the partner RTO, being loaded onto its LMS for a 2027 launch | Course document copy (below) |
| 52939WA Certificate II and 52938WA Certificate IV in Human-Led Leadership for the AI Era | Approved; content development planned for 2027 | Course documents when Andrew provides them |
| Thinking Alongside AI | Andrew's own material, built to Certificate III structure; not accredited; may be offered with an RTO partner | Andrew's own documents |
| Any other VET unit or qualification | As stated by Andrew | training.gov.au via training-package-analyzer |

The current HLA partner RTO (October 2026) is Futures Education & Training. For any other course, ask "which RTO, and which regulator?" because the RTO's own templates and delivery model shape the content.

For HLA work, hla-course-builder owns the artefact set and the number of sessions per unit (in its level profiles); the LMS belongs to the partner RTO. Take those from it rather than setting them here. If hla-course-builder has no figure for this course, group sessions by the unit's elements (Step 2) and get Andrew's approval before writing.

## Step 1: Gather the inputs

Ask Andrew these one at a time, skipping any the conversation or the calling skill already answers:

1. **Which course and unit (or units)?**
2. **Where is the unit data?**
   - HLA and other WA accredited courses: the course document copy held by training-package-analyzer. Search `**/training-package-analyzer/references/courses/*.md` (the Cert III guide is `52933WA-curriculum-guide.md`).
   - Training package units: ask training-package-analyzer to pull them from training.gov.au.
   - Thinking Alongside AI or anything else: ask Andrew to attach the document.
   - If none of these is available, ask Andrew to attach the unit or course file. Do not rebuild elements, performance criteria or evidence from memory, because content aligned to invented criteria would fail validation.
3. **Which artefacts?** Session plans, learner workbook content, facilitator guide content, activities, self-checks, or a course sequence.
4. **Who are the learners and how is it delivered?** Face to face, online, blended or workplace-based; typical learner background; session length if the RTO has set one.

From the unit data, note: elements and performance criteria, performance evidence, knowledge evidence, assessment conditions, foundation skills (as the course document lists them), and range of conditions.

## Step 2: Build the learning structure, then stop for approval

Draft the learning structure before writing any content:

1. **Sessions.** Group content by element. A straightforward element usually takes one session; a complex one takes two. End with an integration and practice session before summative assessment.
2. **Knowledge evidence.** Place each item in the session where it is first needed. Procedural knowledge goes just before the practice that uses it. Safety-critical and legislative knowledge goes early and is revisited.
3. **Foundation skills.** Place each listed foundation skill in the session where it is practised (see "Foundation skills" below).
4. **Formative checkpoints.** A knowledge check at the end of each element, integrated practice mid-unit and a readiness check before summative assessment.
5. **Links.** For each session, the performance criteria it develops and the assessment task it prepares for (from assessment-mapping-specialist, if mapping exists).

Show the structure as one table per unit: session, title, elements and performance criteria, knowledge evidence, foundation skills, activities in outline, formative check.

Share it with Andrew and wait for approval before writing content. The structure is cheap to change; a written workbook is not.

## Step 3: Write the content

Write unit by unit (for a large unit, session by session), sharing each before starting the next. Pitch language, depth and scaffolding to the AQF level using `references/writing_for_aqf_levels.md`.

### Session plans

Use the session flow in `references/session_design_principles.md`. Each plan includes:

```
SESSION PLAN
Unit: [code and title]       Session [number]: [title]       Duration: [hours]
Elements and performance criteria: [numbers]

Learning outcomes - by the end of the session, learners will be able to:
- [outcome tied to a performance criterion]

Resources: [workbook pages, equipment, digital tools, handouts]

Time | Activity | Trainer notes | Resources
0:00 | Introduction: link to last session | Question to open with | Slide or prompt
...

Formative check: [what is checked and how the trainer responds to gaps]
Prepares for: [assessment task]
```

### Learner workbook content

For each element: a short introduction, then for each knowledge evidence item:
- **Explain** the concept plainly.
- **Example** from a realistic workplace.
- **Why it matters** in the job role.
- **Key points** in a short list.
- **Check your understanding** with self-test questions.

Then activities (template below) and a self-assessment checklist with the columns "Yes", "Not yet" and "Need practice". Open the workbook with a welcome, the unit overview, learning outcomes and how assessment works; close it with a recap, assessment preparation and a glossary.

### Facilitator guide content

For each session: key teaching points, common learner difficulties and how to respond, support and extension options for mixed groups, safety or wellbeing points, timing tips, and how the session prepares learners for assessment.

### Learning activities

Choose activity types with `references/learning_activity_types.md`. Write each one as:

```
ACTIVITY [number]: [title]
Linked to: performance criteria [numbers]    Foundation skills: [list]
Duration: [minutes]    Group size: [individual, pairs or small group]
Purpose: [what learners will be able to do afterwards]
Resources: [everything needed]
Instructions: [numbered steps, saying what to do and what to produce]
Expected outcome: [what learners produce or demonstrate]
Feedback: [how the trainer, a peer or the learner checks it]
```

Formative activities and self-checks support learning; they are not summative assessment. Summative tools come from the assessment work owned by assessment-mapping-specialist and checked by rto-compliance-checker.

## Foundation skills

Take the foundation skills exactly as the course document lists them. HLA units list them in a table with the context for each, and some go beyond the five core skills (for example digital literacy and problem-solving). For each one, plan:
- where it is practised, in an activity that uses a real workplace text or task;
- how much support learners get, moving from supported to independent;
- how the trainer sees it in action.

Embedding ideas:
- **Reading:** glossaries, varied workplace texts, scaffolding for complex texts.
- **Writing:** model examples, templates, then independent writing with peer review.
- **Numeracy:** worked examples in a real workplace context, then practice with feedback.
- **Oral communication:** structured discussion prompts, role-plays, short presentations.
- **Digital literacy:** using the actual tools named in the unit, with clear guidance on safe and responsible use.

Entry-level core skills come from the course document (the 52933WA guide sets ACSF Level 4 for entry). Treat any general pairing of AQF level to ACSF level as "verify before use".

## Sequencing several units

When Andrew needs a course sequence:
1. List prerequisites, shared content, shared foundation skills and natural groupings.
2. Order foundation units before advanced ones, keep related units close without overloading a term, and mix theory with practice.
3. Note integration opportunities: shared workplace contexts, overlapping performance evidence or a project that spans units.
4. Show how key skills progress across units (for example, written communication from short messages to reports to proposals).

Hours per unit and the overall delivery schedule belong to volume-of-learning-calculator. Ask it for the hours, then fit the sequence to them.

## Standards link

Session design supports Outcome Standards 1.1 (training structured and paced), 1.2 (training reflects current industry practice), 1.8 (facilities, resources and equipment) and 2.3 to 2.5 (training support, diversity and inclusion) of the 2025 Standards for RTOs. Clause detail, and which regulator's version applies (TAC or ASQA), is owned by rto-compliance-checker. Do not describe content as "compliant"; it is prepared for RTO review and sign-off.

## Accuracy and currency

- Legislation named in content (WA by default for HLA): confirm with legislative-compliance-checker.
- Statistics, research claims and cited sources: check with citation-currency-checker or gps-ai-content-verifier before the content goes to the RTO.
- AI tools and features change quickly. Describe them by what they do, and date any product-specific instruction.

## Output

- **Drafts:** in chat for a single session or activity; the Claude Docs type for anything longer, unless Andrew names a file format.
- **Courseware files (HLA or any other VET course):** hand the approved content to document-formatting-branding, which builds and checks the branded files; gps-ai-brand-qa before anything goes to a client or RTO.

## Completion check

Done means:
- the unit data came from a named source (course document, training.gov.au or Andrew's file), not memory;
- the learning structure was approved before content was written;
- every element, performance criterion, knowledge evidence item and listed foundation skill appears somewhere in the content;
- language and scaffolding match the AQF level;
- facts that could date are checked or marked "verify before use";
- the content is with Andrew in the agreed format, or handed to the skill that builds the file.

Then tell Andrew in a few lines what was written, what is still open and which skill takes it next.

## Reference files

| File | Read when |
|---|---|
| `references/session_design_principles.md` | Writing session plans or facilitator notes: session flow, adult learning, questioning, pacing, mixed groups, feedback |
| `references/writing_for_aqf_levels.md` | Writing any learner-facing text: language, depth, visuals and scaffolding by AQF level |
| `references/learning_activity_types.md` | Choosing or designing activities |

## Skill record
- Version: 2.1 (10 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for whole-qualification runs (structure, then content across many units)
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > learning-resource-developer
- Recent changes (last 3):
  - 2.1 (10 Oct 2026): branded courseware for any VET course goes to document-formatting-branding; Cert III status corrected; the LMS belongs to the partner RTO
  - 2.0 (10 Oct 2026): Recast as the content-writing method layer called by hla-course-builder and course-production-engine; added HLA and Thinking Alongside AI scope, course-document input route and an approval gate; removed placeholder and missing scripts and missing references; removed repeated guidance; British spelling.
