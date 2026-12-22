# Certificate II (HLA) - document type specifications

Reference source: the HLA204 file set of Andrew's June 2026 Cert II draft. All 12 Cert II document types: cover fields, content structure and build notes.

Use this file only for new Certificate II documents. Cert III varies by unit and Cert IV is not designed yet (see the level profiles). Colours, fonts, page set-up and the build method come from `document-formatting-branding` (HLA brand pack). New mapping matrices follow `assessment-mapping-specialist` (`references/amm_layout.md`); Type 12 below records how the June 2026 draft matrices were laid out. Clause references for the Standards come from `rto-compliance-checker`. The unit code format (HLA201 or HLAHCL201) is unconfirmed: check before building.

Copyright: new documents carry "© Andrew Cooke [year]" (decision of 10 October 2026), the copyright default owned by `gps-ai-contact-and-cta-standards` Section 1, with the current year; the longer cover line below adds this course's RTO licensing wording (`document-formatting-branding`, HLA brand pack). If the default changes there, change the lines in this file to match. Existing files keep their copyright line (SKILL.md). The partner RTO is a placeholder: the Cert II content has not gone to an RTO yet. Where this file's cover order (teal header bar first) differs from the `document-formatting-branding` HLA pack, follow this file for Cert II documents so a new file matches the existing set.

Fixes learned on the June 2026 set: a Learner Workbook's body text carries no performance criteria references (learner-facing only); a Facilitator Guide must reference every performance criterion, including Element 2 ones, which were commonly missed; when "Inclusion" or "Reflection" appears as a principle, correct all three cells (name, description, example), not just the name. The June 2026 draft files carried a GPS-AI Pty Ltd line; leave existing files as they are.

This file is long. Read the Universal rules, then only the Type section you are building.

---

## UNIVERSAL RULES (apply to all 12 types)

### Cover block — required fields (in order)
```
Row 1 — HEADER BAR (teal):
  LEFT: "GPS-AI | [partner RTO]"   [white bold]
  RIGHT: "Certificate II in Human-Led Leadership for the AI Era"  [white]

Row 2 — DOCUMENT TYPE BANNER (amber, full width, white bold 12pt):
  "[DOCUMENT TYPE NAME]"

Row 3 — UNIT IDENTITY (below banner):
  HLA[unit] — bold teal 20pt
  [Unit Title] — slate 14pt
  [Qualification] — slate 11pt italic

META TABLE (alternating teal/white rows, 2 col, no borders):
  Unit Code        | HLA[unit]
  Unit Title       | [full title]
  Stream           | [stream code] — [stream full name]
  Unit Type        | Core / Elective
  Nominal Hours    | ~[N] hours
  AQF Level        | 2
  Qualification    | Certificate II in Human-Led Leadership for the AI Era
  Issuing Body     | [partner RTO]
  Version          | 1.0 Draft | © Andrew Cooke [year]

COPYRIGHT LINE (italic, below meta table):
  "© Andrew Cooke [year]. All rights reserved. Issued by [partner RTO].
   This document is subject to the RTO licensing agreement and may not be reproduced
   or shared outside licensed delivery without written permission."
```

### Document-type banner text (exact strings — capitalisation locked)
| Type | Banner Text |
|------|------------|
| Learner Workbook | `LEARNER WORKBOOK` |
| Facilitator Guide | `FACILITATOR GUIDE` |
| Session Plan | `SESSION PLAN` |
| Activity Worksheets | `ACTIVITY WORKSHEETS` |
| Knowledge Check | `KNOWLEDGE CHECK QUESTIONS` |
| Reading List | `READING LIST` |
| Slide Deck Script | `SLIDE DECK SCRIPT & SPEAKER NOTES` |
| AT1 Written Assessment | `AT1 — WRITTEN KNOWLEDGE ASSESSMENT` |
| AT2 Observation Checklist | `AT2 — OBSERVATION CHECKLIST` |
| AT3 Scenario Response | `AT3 — SCENARIO RESPONSE TOOL` |
| AT4 Reflection Portfolio | `AT4 — REFLECTION PORTFOLIO GUIDE` |
| Assessment Mapping Matrix | `ASSESSMENT MAPPING MATRIX` |

### Sub-header line (italicised, immediately below banner on cover)
Each document type has a sub-header that appears below the document-type banner:

| Type | Sub-header |
|------|-----------|
| AT1 | `ASSESSOR COPY \| Includes marking guide and answer key` |
| AT2 | `For Assessor Use Only \| One form per learner per assessment event \| Do not distribute to learners` |
| AT3 | `Learner Copy \| Submitted after Session 5 \| Allow approximately 45–60 minutes` |
| AT4 | `Learner Copy \| Built progressively across all five sessions \| Submitted after Session 5` |
| AMM | `Maps all PE, KE and Foundation Skills to AT1, AT2, and AT3 \| Assessor Reference Document` |
| Slide Deck Script | *(none)* |
| All others | *(none)* |

---

## TYPE 1 — LEARNER WORKBOOK

### Cover — additional fields (below copyright)
```
Learner Name   | _______________
Cohort / Site  | _______________
Facilitator Name | _______________
Delivery Dates | _______________
```

### Opening section (after cover, before content)
```
# Welcome to HLA[unit]

[AMBER CALLOUT] — unit philosophy quote, e.g.:
  "AI is 20% technology, 80% psychology." – Andrew Cooke, GPS-AI
  [1–2 sentence framing of the unit's human-first approach]

Opening paragraph (3–4 sentences) — what this workbook is, who it's for, reassurance about entry level

## What This Unit Is About
Bullet list (5–6 items) — what learners will be able to do

## How to Use This Workbook
  "This workbook is structured into [N] learning modules — one for each Element:"
  • Part 1: [Element 1 name] (Element 1 — PCs 1.1 to 1.N)
  • Part 2: [Element 2 name] (Element 2 — PCs 2.1 to 2.N)

Learning experiences table:
  | Type | Purpose |
  | Reading and explanations | ... |
  | Activities | ... |
  | Reflection prompts | ... |
  | Knowledge checks | ... |

Icon / symbol guide table:
  | Symbol | What it means |
  | Activity | ... |
  | Reflection | ... |
  | Knowledge Check | ... |
  | Key Concept | ... |
  | Scenario / Example | ... |

## Unit Details (summary table)
  Unit Code / Unit Title / Qualification / Issuing Body / Stream / Unit Type /
  Nominal Hours / AQF Level / Entry Level

## What You Will Learn
Element summary table:
  | Element | Focus |
  | Element 1: ... | You will learn to... |
  | Element 2: ... | You will learn to... |
```

### Content sections (per Element, per PC)
```
[TEAL SECTION BANNER] — "PART [N] [Element Name] / Element [N] — PCs [N.N] to [N.N]"

# [PC number] [PC topic heading]

Body text (3–5 paragraphs, plain language, AQF Level 2 appropriate)
  — Short sentences
  — At least one WEF FoJ 2025 reference where applicable
  — Workplace examples (named characters: Maya, Arun, Jordan, etc.)

[TEAL CALLOUT] — "Key Concept: [definition or principle]"

Data table where appropriate (e.g. tool categories)

Activity block (inline — references Activity Worksheets for standalone version):
  [AMBER/TEAL border block] "Activity [N.N] — [Activity Name] — [Formative / PE Requirement N]"
  Abbreviated instructions
  "Complete the full version of this activity in your Activity Worksheets."

Reflection prompt:
  "Reflection: [2–3 sentence prompt connecting content to learner's own experience]"
  Response lines (3–4 blank lines or table cell)
```

### End of each Part
```
[TEAL CALLOUT] — Part summary / "Before you move to Part [N]" checklist
```

### End of workbook
```
## End of HLA[unit] Learner Workbook

[TABLE] — "Before submitting for assessment, confirm:" checklist
  ☐ Completed all activities
  ☐ Completed all reflection prompts
  ☐ Completed all knowledge checks
  ☐ Signed the learner declaration
  ☐ Ready for assessment tasks

[AMBER CALLOUT] — closing message: "Well done for completing HLA[unit]. [1–2 sentences of encouragement]"

[GPS-AI attribution block]
  "A GPS-AI programme | Issued by [partner RTO]"
  "Version 1.0 | AQF Level 2 | © Andrew Cooke [year]"
```

---

## TYPE 2 — FACILITATOR GUIDE

### Cover — additional fields (below copyright)
```
Trainer Name   | _______________
Delivery Dates | _______________
Cohort / Site  | _______________

[CONFIDENTIAL BANNER] — teal fill, white bold:
  "CONFIDENTIAL — For Trainer and Assessor Use Only. Do not distribute to learners."
```

### Opening section
```
# How to Use This Guide

[TEAL CALLOUT] — "This guide is a companion document to the HLA[unit] Learner Workbook.
Facilitators should read both documents in full before delivering this unit."

## Icon Key
| Icon | Meaning |
| 💡 Facilitator Tip | Practical delivery advice |
| 🔍 Watch For | Common learner difficulties or misconceptions |
| ★ Key Message | Non-negotiable takeaway |
| ⚠ Warning | Compliance or assessment risk |
| ✔ Competency Note | Guidance on competency decisions |

## Pre-Delivery Checklist
| Item | Done? |
| Read the full Learner Workbook cover to cover | ☐ |
| Read this Facilitator Guide in full | ☐ |
| Confirm Trainer/Assessor credentials | ☐ |
| Complete pre-training needs check with cohort coordinator | ☐ |
| Prepare physical or digital learning environment for Session 1 | ☐ |
| Test all digital tools and links in Learner Workbook | ☐ |
| Print or upload Learner Workbooks and Activity Worksheets | ☐ |
| Confirm assessment submission process and dates with learners | ☐ |
| Check currency of examples and legislation references | ☐ |

## Trainer and Assessor Requirements
[AMBER CALLOUT] — must hold the credentials the Credential Policy requires (check with rto-compliance-checker) + industry currency

## Unit Summary
PC summary table:
  | PC | Description | Assessment Method | Session |

Performance Evidence table:
  | PE | Requirement | Primary Source | Session |
  [✔ Competency Note row at bottom]
```

### Session delivery sections (one per session)
```
[TEAL SECTION BANNER] — "SESSION [N] [Session Title] / Elements [N.N] | PCs [N.N] | Approx. hours: [N–N]"

## Session [N] Learning Outcomes
Bullet list (4–6 items) — "By the end of Session [N], learners will be able to:"

## Session [N] — Timed Activity Plan
| Time | Content / Activity | Method | Mins |
[8–12 rows covering full session, including breaks]

## Section-by-section delivery notes (mirrors LW structure)
For each PC section in the LW:
  [💡 Tip] [🔍 Watch For] [★ Key Message] blocks as appropriate
  WHAT TO DO / WHAT TO SAY scaffolding
  Activity delivery notes (timing, grouping, PE capture instructions)
  Debrief notes / discussion questions

## Assessment Evidence Notes for Session [N]
[✔ Competency Note] block — what evidence can be collected this session
```

### End of guide
```
## Closing Notes and Next Steps
[Checklist] — session N handover to assessment tasks

[AT delivery guidance block]
  AT1 delivery notes
  AT2 observation protocol
  AT3 distribution notes
  AT4 portfolio submission

## Reasonable Adjustment Guidance
[AMBER CALLOUT] — reasonable adjustment types permissible (time extension, verbal administration, etc.)

[GPS-AI attribution block]
```

---

## TYPE 3 — SESSION PLAN

### Cover — additional fields (below copyright)
```
Trainer Name   | _______________
Cohort / Site  | _______________
Delivery Start | _______________
Delivery Mode  | _______________
```

### Opening section
```
# Session Plan Overview

[TEAL CALLOUT] — "This Session Plan maps the complete delivery sequence for HLA[unit]
across [N] sessions. It is a companion document to the Facilitator Guide and Learner Workbook."

## Unit Architecture at a Glance
| Session | Module(s) / Elements / Approx. Hours / Key PCs |

## Performance Evidence Tracker
| PE Requirement | Session / Evidence Type / Status (☐ Met ☐ Pending ☐ Gap) |
```

### Per session (one section per session)
```
[AMBER SECTION BANNER] — "SESSION [N] [Session Title] / Elements [N.N], [N.N] | PCs [N.N], [N.N]"
  [sub-line: "~[N–N] hrs contact | [N] hrs self-directed | [N] hrs assessment preparation"]

[Session overview table]
  | Field | Detail |
  | Session | [N] of [total] |
  | Duration | ~[N–N] hours (contact) + [N] hours self-directed |
  | Elements | [N.N], [N.N] |
  | Key PCs | [N.N], [N.N] |
  | PE Opportunities | PE [N] (primary / supplementary) |
  | Evidence Captured | Activity [N.N] — [type] |

[Learning objectives]
  "By the end of this session, learners will be able to:"
  Bullet list (3–5 items matching LW section outcomes)

[Timed plan table]
  | Time | Topic / Activity | Method | Mins | Resource |
  [8–12 rows, consistent with FG timed plan]

[Assessment Notes]
  [✔] block — what evidence this session captures, how to record it

[Facilitator notes]
  2–3 key preparation reminders for THIS session specifically
```

---

## TYPE 4 — ACTIVITY WORKSHEETS

### Cover — additional fields (below copyright)
```
Contents | Activity [N.N] ([S]N) | Activity [N.N] ([S]N — PE [N]) | ...
         [list all activities with session code and PE status]
```

### Activity contents table (first page after cover)
```
## Activity Contents
| Code | Activity / Session / Assessment type |
| 1.1  | [Name] — Session 1 — Formative |
| 1.2  | [Name] — Session 2 — PE Requirement 1 |
| ...  | ... |

[AMBER CALLOUT] — "Performance Evidence Requirements: Activities marked 'PE Requirement'
must be completed individually. Your facilitator will retain your written worksheets as
evidence toward your assessment. These activities cannot be completed as a shared group response."
```

### Per activity
```
[TEAL MINI-BANNER (3-col)] — "[Activity code]" | "[Activity Name]" | "[Formative / PE Requirement N]"

[Learner details row (3-col)]
  Learner Name: _____ | Date: _____ | Cohort / Site: _____

[TEAL CALLOUT] — "Instructions: [numbered steps, 4–6 items]"

[Activity body — one of these formats:]

FORMAT A — TASK + TABLE:
  Preamble text
  Part A: [short answer or short task] + response lines/table
  Part B: [structured table, e.g. 5-row tracking table]
  Part C: [extended reflection or group debrief prompt]
  Part D: [optional enrichment or debrief record]

FORMAT B — SCENARIO + RESPONSE:
  [AMBER CALLOUT] — scenario description (3–5 sentences)
  Questions with response lines:
    1. [Question text] → [3–4 response lines]
    2. [Question text] → [3–4 response lines]
    3. [Reflection prompt] → [3–4 response lines]

FORMAT C — CHECKLIST / AUDIT:
  Introduction sentence
  Checklist table (20–30 items, S/NYS/N-A columns)
  Summary section (what you noticed, what you will change)

[At bottom of each PE activity:]
[AMBER CALLOUT] — "PE Evidence Note: This completed worksheet is evidence toward
PE Requirement [N]. Keep it with your portfolio materials."

[Assessor signature block (PE activities only):]
  Assessor signature: _____ | Date: _____ | Satisfactory ☐ Not Yet Satisfactory ☐
```

---

## TYPE 5 — KNOWLEDGE CHECK QUESTIONS

### Cover — additional fields (below copyright)
```
Assessment Type | Formative Knowledge Check — preparation for formal assessment
Sections        | Section A: Multiple Choice (Q1–5, 5 marks) | Section B: Short Answer (Q6–9, 15 marks)
Total Marks     | 20 marks
Learner Name    | _______________
Date            | _______________
Cohort / Site   | _______________
```

### Opening section
```
# Before You Begin

[AMBER CALLOUT] — "These questions are FORMATIVE — they are a preparation tool, not a final
assessment grade. They test your understanding of the key concepts from HLA[unit] and help you
identify any areas where you need more support before your formal written assessment.
Your facilitator will review your responses with you. Section A is self-marked.
Section B will be discussed together. Use these as a learning conversation, not a test."

[Instructions table]
  | Section | Instructions |
  | Section A — Multiple Choice (Q1–5) | Read all four options before choosing. Circle or tick ONE answer. |
  | Section B — Short Answer (Q6–9) | Write in the lines provided. Use plain language. |

[Score table]
  | Section A (Q1–5) | Section B (Q6–9) |
  | / 5              | / 15             |
```

### Section A — Multiple Choice (Q1–Q5)
```
# Section A — Multiple Choice
"Questions 1 to 5 | 1 mark each | Circle or tick ONE answer."

Per question (in bordered single-cell table):
  Q[N] [KE reference] [Question text]
  ☐ A [Option]
  ☐ B [Option]
  ☐ C [Option] ← correct answer in ASSESSOR copy only (bold)
  ☐ D [Option]
  [ITALIC] Relates to Knowledge Evidence [N]: [brief KE reference]
```

### Section B — Short Answer (Q6–Q9)
```
# Section B — Short Answer
"Questions 6 to 9 | 5 marks each | Write your answer in the space provided."

Per question:
  [N-col mini-header] Q[N] | [KE references] | [N] marks

  [AMBER CALLOUT] — Question text (plain language, workplace scenario framing)

  [Response lines — 6–8 lines of blank space]

  [ASSESSOR COPY only — model answer box (teal shading)]
    "Model Answer: [2–4 sentences of expected response content]"
    "Assessor notes: [1–2 sentences of what to look for]"
```

### End of KC
```
[Score tally table]
  Section A: ___ / 5
  Section B: ___ / 15
  Total: ___ / 20

[TEAL CALLOUT] — "After completing these questions, discuss your answers with your facilitator.
Any areas where you are unsure are exactly what to focus on before your formal assessment."
```

---

## TYPE 6 — READING LIST

### Cover — additional fields (below copyright)
```
Resources | [N] curated items — Videos, Articles, Tools and Guides
```

### Opening section
```
# How to Use This Reading List

[TEAL CALLOUT — FOR LEARNERS]:
  "Essential resources (marked Essential) are short and designed to be completed
   before the session they are listed under. They take between 5 and 20 minutes each.
   Recommended resources help you understand ideas more deeply.
   'For the curious' resources are optional — follow your interests.
   You do not need to take formal notes. Read or watch with one question in mind:
   How does this apply to how I work every day?"

[AMBER CALLOUT — FOR FACILITATORS]:
  "Essential resources underpin the content in each session. Familiarise yourself with
   these before delivering. All URLs were live at time of publication (2025). Check before
   each cohort and substitute with equivalent current material if any link has changed."
```

### Per session (one section per session)
```
[TEAL SECTION BANNER] — "S[N] Session [N] — [Session Title]"
[italic sub-line] — "Supports [brief description of what this session covers]"

Per resource (3-col table row):
  Col 1 (narrow, teal): Resource type (ARTICLE / VIDEO / TOOL / GUIDE / REPORT)
  Col 2 (wide, white): RESOURCE TITLE (bold)
    Author/Source | Year (italic)
    [2–3 sentence description of what it covers and why it's relevant to the session]
    [PC/activity reference: "Directly supports Activity [N.N]" or "Referenced in Section [N.N]"]
  Col 3 (narrow, white): Priority label + sessions
    [Essential / Recommended / For the curious]
    Sessions: [N]
```

### End of reading list
```
[AMBER CALLOUT] — "All resources listed are freely available online unless otherwise noted.
If you cannot access a resource, ask your facilitator for an alternative."

[GPS-AI attribution block]
```

---

## TYPE 7 — SLIDE DECK SCRIPT & SPEAKER NOTES

### Cover — additional fields (below copyright)
```
Purpose  | Slide-by-slide script for Gamma import + speaker notes for each slide
Sessions | Session 1 ([N] slides) · Session 2 ([N] slides) · ... = [total] slides total
Gamma use | Copy each slide's TITLE + CONTENT into a Gamma card. Speaker Notes do NOT go into Gamma.
Assessment tools | AT1 [name] · AT2 [name] · AT3 [name] · AT4 [name]
```

### Opening instruction block
```
[TEAL CALLOUT] — "Each slide block contains four elements:
(1) HEADER ROW: Slide number | Type | PC reference | Time | Gamma layout hint.
(2) SLIDE TITLE with 🎯 prefix.
(3) SLIDE CONTENT for the visual.
(4) SPEAKER NOTES in amber box — instructor guidance only, does NOT go into Gamma.
Slide types: Title · Overview · Input · Activity · Reflect · Debrief · Assessment · Close"
```

### Per session (24 slides across 5 sessions — ~4–5 slides per session)
```
[TEAL SECTION BANNER] — "SESSION [N] [Session Title] / Elements [N.N], [N.N] | [N] hrs contact"

Per slide (one block = one slide):
  [TEAL MINI-BANNER (4-col)] — "Slide [N] of [total]" | "[Type]" | "PC [N.N]" | "[time]"

  🎯 [SLIDE TITLE] (bold, 14pt)

  [SLIDE CONTENT TABLE (single cell)] — content that goes INTO Gamma
    - Structured text, bullet-form, table or factual block
    - Max 5–6 lines for readability
    - No speaker notes here

  [AMBER CALLOUT] — "🎤 SPEAKER NOTES & INSTRUCTOR GUIDANCE"
    WHAT TO SAY: "[Script text — 2–4 sentences]"
    WHAT TO DO: "[Physical/digital actions during this slide]"
    FACILITATION TIP: "[1 practical tip]"
    [Optional: DISCUSSION QUESTION / TRANSITION LINE]
```

### Session structure pattern (24 slides across 5 sessions)
```
Session 1 (5 slides): Title | Unit Overview | 3 × Input slides
Session 2 (5 slides): Session header | 4 × Input/Activity
Session 3 (5 slides): Session header | 4 × Input/Activity
Session 4 (5 slides): Session header | 4 × Input/Activity
Session 5 (4 slides): Session header | 2 × Input/Reflect | Assessment Close
```

---

## TYPE 8 — AT1 WRITTEN KNOWLEDGE ASSESSMENT

### Cover — additional fields (below copyright)
```
Learner Name         | _______________
Learner ID / Student Number | _______________
Assessor Name        | _______________
Date of Assessment   | _______________
Cohort / Site        | _______________
```

### Assessment overview section
```
# Assessment Overview

[TEAL CALLOUT] — "Purpose of AT1: AT1 is the formal written knowledge assessment for HLA[unit].
It assesses the learner's understanding of [topic areas] and knowledge evidence requirements of the unit.
AT1 covers all Knowledge Evidence requirements and is administered after Session [N]."

[Section table]
  | Section | Format / Marks |
  | Section A | Multiple Choice — Questions 1–5 | 1 mark each | 5 marks total |
  | Section B | Short Answer — Questions 6–9 | [N] marks each | [N] marks total |
  | Total | [N] marks | Pass = [N]/[total] (80%) | Time allowed: ~60 minutes |

[AMBER CALLOUT — ASSESSOR INSTRUCTIONS]:
  "⚠ Assessor Instructions — Before Distributing: This document contains the marking guide
   and answer key. The LEARNER COPY is this document with Section C removed before distribution.
   Verbal administration is available for learners who require it.
   Reasonable adjustment (time extensions, enlarged print, reader/scribe) is permissible —
   document any adjustment applied."

"Performance Evidence Links: AT1 provides written evidence supporting PE Requirements [N], [N], and [N].
Strong written responses can supplement observation-based evidence where borderline.
See Section C for specific PE mapping."
```

### Section A (Questions 1–5) — identical structure to Knowledge Check Section A
### Section B (Questions 6–9) — identical structure to Knowledge Check Section B but SUMMATIVE

### Section C — ASSESSOR ONLY (marking guide + PE mapping)
```
# Section C — Assessor Marking Guide and Answer Key
[AMBER CALLOUT — "ASSESSOR COPY ONLY — REMOVE THIS SECTION BEFORE DISTRIBUTING TO LEARNERS"]

[Per question table]
  Q[N] | Correct answer | Mark allocation | Assessor note on common errors

## AT1 Performance Evidence Mapping
  | PE Requirement | AT1 Question(s) | Notes |
  | PE1 — ... | Q[N] | ... |
  | PE2 — ... | Q[N] | ... |
  | PE3 — ... | Q[N] | ... |

## Overall Assessment Record
  | Learner Name | | Date | | Attempt (1st / 2nd / 3rd) |
  | Section A Score | / 5 | Section B Score | / [N] | Total | / [N] |
  | Result | Satisfactory ☐ | Not Yet Satisfactory ☐ |
  | Assessor signature | | Date | |
  | Comments / feedback for learner | |
```

---

## TYPE 9 — AT2 OBSERVATION CHECKLIST

### Cover — additional fields (below copyright)
```
Learner Name   | _______________
Learner ID     | _______________
Assessor Name  | _______________
Cohort / Site  | _______________
```

### Purpose and instructions
```
# Purpose of AT2 — Observation Checklist

[TEAL CALLOUT] — "AT2 collects direct observation evidence of learner participation in practical
activities across Sessions 1–[N] of HLA[unit]. It is the primary source of evidence for
Performance Evidence Requirements [N], [N], and [N]. Complete this form in real time or
immediately following the observation event. Do not complete from memory.
Record only what you actually observe."

[AMBER CALLOUT — ASSESSOR INSTRUCTIONS]:
  "Complete one form per learner per observation event. Use separate copies or record both
   events in Sections 1 and 2 of a single form where multiple observation events occur in the
   same session. S = Satisfactory (clearly demonstrated). NYS = Not Yet Satisfactory (not
   observed or insufficient evidence). Where partially demonstrated, tick NYS and note what
   was missing."

## Observation Event Details
| Field | Value |
| Session / Observation Event | |
| Date of Observation | |
| Location / Delivery Mode | |
| Activity / Task Observed | |
| Number of Learners in Group | |
```

### Per section (one per PE requirement / activity group)
```
[TEAL SECTION BANNER] — "SECTION [N] [Section Title] / PE Requirement [N] | PC [N.N], [N.N]"
[italic] — "Observe the learner during [Activities]. Record what you actually observe."

[Observable behaviour table]
  | Observable Behaviour | PC | Outcome | Assessor Notes |
  | [Specific observable action] | PC [N.N] | ▢ S  ▢ NYS | |
  [8–12 rows per section]

[AMBER CALLOUT — SECTION SUMMARY]:
  "Section [N] overall: ▢ Satisfactory  ▢ Not Yet Satisfactory"
  "If NYS — evidence gap: [specific description of what is missing]"
```

### End of AT2
```
## Overall Observation Summary
  | PE | Primary Evidence Source | Outcome |
  | PE[N] — [name] | Section [N] | ▢ S  ▢ NYS |
  [repeat per PE]

## Assessment Decision — AT2
  | Overall Result | ▢ Satisfactory  ▢ Not Yet Satisfactory |
  | Re-assessment Required | ▢ Yes  ▢ No |
  | Re-assessment Date | |
  | Assessor Signature | | Date | |
  | Assessor Name (print) | |
  | Comments / Feedback | |

[TEAL CALLOUT] — "This completed form must be retained in the learner's assessment record.
Store securely per RTO record-keeping requirements."
```

---

## TYPE 10 — AT3 SCENARIO RESPONSE TOOL

### Cover — additional fields (below copyright)
```
Learner Name   | _______________
Learner ID     | _______________
Assessor Name  | _______________
Date Submitted | _______________
Cohort / Site  | _______________
```

### Instructions for learners
```
# AT3 — Instructions for Learners

[TEAL CALLOUT] — "Purpose of AT3: AT3 asks you to read a workplace scenario involving
[topic areas], then write a structured response. There is no single right answer —
your assessor is looking for evidence that you can think through a [workplace context]
situation and apply what you have learned in HLA[unit].

What you will do:
1. Read the scenario carefully — read it twice before you start writing
2. Answer all [N] response questions (Q1–Q[N]) in the spaces provided
3. Use plain, clear language — you do not need to use technical terms
4. Write in your own words — you may refer to your Learner Workbook during this task
5. Submit this completed document to your assessor by the agreed date"

[AMBER CALLOUT — ASSESSMENT CONDITIONS]:
  "Time allowed: approximately 45–60 minutes. You may take longer if needed.
   Resources allowed: your HLA[unit] Learner Workbook, any notes from sessions.
   This is an individual task — complete your own responses.
   You may discuss the scenario with your group before writing, but written responses must be your own.
   Verbal administration is available if needed."
```

### Scenario
```
# The Scenario — [Organisation Name]

[TEAL CALLOUT — "Background"]:
  [Organisation description — 3–4 sentences. Named, realistic, sector-relevant.
   Not-for-profit, community services, or entry-level workplace context preferred.]

[TEAL CALLOUT — "The situation"]:
  [2–3 specific problems or situations the learner must respond to.
   Drawn directly from PCs and PE requirements of the unit.]

"You are a new [role] at [Organisation Name]. [Brief scene-setting sentence]."
```

### Questions (Q1–Q5)
```
Per question (in bordered table cell):
  Q[N] — [PE/KE reference] | [N] marks

  [Question text — plain language, relates directly to scenario]
  "Think about what you have learned in HLA[unit]."

  [Response area — blank table cell, 8–12 lines equivalent]

[Assessor model answer — appears BELOW question only in assessor copy, shaded teal]
  "Model response: ..."
  "Assessor notes: ..."
```

### End of AT3
```
## Learner Declaration
[AMBER CALLOUT] — "I confirm that this work is my own. I have not shared my written
responses with any other learner and have not copied from another learner's work.
I understand that academic dishonesty may result in the assessment not being accepted."

Learner signature: _____ | Date: _____

## Assessor Judgement
| Criterion | PC / PE Reference | Satisfactory | Not Yet Satisfactory |
[one row per question / criterion]

| Overall Result | ▢ Satisfactory  ▢ Not Yet Satisfactory |
| Assessor Signature | | Date | |
| Feedback to learner | |
```

---

## TYPE 11 — AT4 REFLECTION PORTFOLIO GUIDE

### Cover — additional fields (below copyright)
```
Learner Name   | _______________
Learner ID     | _______________
Assessor Name  | _______________
Date Submitted | _______________
Cohort / Site  | _______________
```

### What is AT4 — introduction
```
# What Is AT4 — Reflection Portfolio?

[TEAL CALLOUT] — "AT4 is a portfolio of reflection entries built across all [N] sessions of HLA[unit].
You will complete a short reflection after each session using the prompts in this guide.

Reflections are not tests — there are no right or wrong answers. Your assessor is looking for
evidence that you are genuinely engaging with the ideas in HLA[unit], connecting them to your
own experience, and thinking about what they mean for how you work.

Your portfolio is personal. Be honest — that is what good reflection looks like.

What you will do:
• After each session, use the prompts for that session to write your reflection
• You do not need to write long responses — 3 to 6 sentences per prompt is enough
• Submit the completed portfolio to your assessor after Session [N]
• Your assessor will read your reflections and may discuss them with you in a brief 1:1"

[AMBER CALLOUT — "Performance Evidence Coverage"]:
  "AT4 is the primary source of evidence for PE Requirement [N] ([description] — reflective pathway).
   It also provides supplementary evidence for PE Requirements [N] and [N].
   Sessions [N] and [N] reflections carry the most weight — these are where you connect your
   learning to your own values and readiness."
```

### Per session (one section per session)
```
[TEAL SECTION BANNER] — "Session [N] [Session Title] / PE[N] / KE[N]"

Reflection prompt 1 (italic):
  "[Backward-looking: what did you bring into this session / what happened before?]"

[Response area — blank table cell, 4 lines]

Reflection prompt 2 (italic):
  "[Content-connecting: what from this session is most relevant to your work?]"

[Response area — blank table cell, 4 lines]

[Optional: Reflection prompt 3 — for sessions with PE evidence weight]
  "[Forward-looking: what will you do differently / what will you take away?]"

[Response area — blank table cell, 4 lines]
```

### End of AT4
```
# Final Reflection — Looking Back on HLA[unit]

[3 prompts connecting all sessions, drawing out:
  (1) biggest shift in thinking
  (2) one thing they will do differently at work
  (3) connection to human-led leadership principles]

[Response area per prompt — 6 lines each]

## Learner Declaration
[AMBER CALLOUT] — "I confirm that all reflections in this portfolio are my own and reflect
my genuine engagement with the learning in HLA[unit]."

Learner signature: _____ | Date: _____

## Assessor Holistic Assessment
[TEAL CALLOUT] — "Assessors should read the complete portfolio before making a holistic
judgement. Individual entries may be brief — look for evidence of genuine engagement,
growth, and connection to unit concepts across the full portfolio."

| Assessment Dimension | Observations | S / NYS |
| Engagement with content — connects reflections to unit ideas | | |
| Authenticity — personal, specific, not generic | | |
| Growth — shows change or development across sessions | | |
| PE coverage — addresses PE[N] reflective pathway requirements | | |

| Overall AT4 Result | ▢ Satisfactory  ▢ Not Yet Satisfactory |
| Assessor Signature | | Date | |
| Notes for learner | |
```

---

## TYPE 12 — ASSESSMENT MAPPING MATRIX

### Cover — additional fields (below copyright)
```
[No additional learner/assessor fields on cover — assessor reference document only]
```

### Key to symbols (first page)
```
# Key to Symbols

[TEAL CALLOUT]:
  "+ (teal fill) = Primary source of evidence for this requirement"
  "- (light teal fill) = Supplementary evidence only — corroborates primary source"
  "Blank = Not addressed by this assessment task"
  "[Notes on AT4 if applicable — assessed holistically, not in mapping matrix columns]"
```

### Assessment design summary
```
## Assessment Design Summary
| Assessment Task | Format / When / Pass Standard / Primary PE Coverage |
| AT1 — [name] | Written MCQ and short answer ([N] marks) | After Session [N], individual | [N]/[N] ([N]%) AND all Section B criteria | PE[N], PE[N] |
| AT2 — [name] | Direct observation across Sessions [range] | Real-time during delivery | All sections Satisfactory | PE[N], PE[N], PE[N] |
| AT3 — [name] | Extended written scenario response ([N] marks) | After Session [N], take-away | [N]/[N] ([N]%) AND all criteria met | PE[N], PE[N] |
```

### Section 1 — PC Mapping
```
## Section 1 — Performance Criteria Mapping

[Header note]: "+ = primary evidence source. - = supplementary. Blank = not addressed."

| PC | Performance Criteria | AT1 | AT2 | AT3 | Coverage Note |
[rows for every PC in the unit, both elements]

[TEAL CALLOUT after table]:
  "PC Mapping Summary: [N]/[N] PCs addressed across the assessment suite.
   [AT2] is the primary evidence vehicle for practical PCs.
   [AT1]/[AT3] provide written corroboration for knowledge-based PCs."
```

### Section 2 — PE Mapping
```
## Section 2 — Performance Evidence Mapping

| PE Requirement | AT1 Written | AT2 Obs. | AT3 Scenario | Sufficiency Note |
[rows for every PE requirement]
[Use + / - / blank with italicised sufficiency note per row]
```

### Section 3 — KE Mapping
```
## Section 3 — Knowledge Evidence Mapping

| KE Item | AT1 Question(s) | AT2 Observable | AT3 Question(s) | Coverage |
[rows for every KE item]
```

### Section 4 — Foundation Skills
```
## Section 4 — Foundation Skills Mapping

| Foundation Skill | ACSF Level | Evidence in Assessment |
| Reading | Level [N] | [where in AT1/AT2/AT3] |
| Writing | Level [N] | ... |
| Oral Communication | Level [N] | ... |
| Numeracy | Level [N] | ... |
| Learning | Level [N] | ... |
| Digital Literacy | Level [N] | ... |
```

### Section 5 — Assessment Conditions Verification
```
## Section 5 — Assessment Conditions Verification

| Condition | How Met |
| Real or simulated workplace tasks | [description] |
| [Condition from unit requirements] | [how addressed] |
| Assessor must hold required credentials | Confirmed against the Credential Policy (rto-compliance-checker) before delivery |
| Reasonable adjustment available | Documented in AT1 Assessor Instructions |
| [Additional unit-specific conditions] | [how addressed] |

## Principles of Assessment (clause reference from rto-compliance-checker)
| Principle | How Evidenced |
| Validity | [how the AT suite measures what it claims to measure] |
| Reliability | [how consistency is ensured across assessors] |
| Flexibility | [reasonable adjustment, verbal administration, portfolio pathway] |
| Fairness | [how bias is minimised; context-relevant scenarios] |

## Rules of Evidence
| Rule | How Evidenced |
| Valid — evidence relates to unit requirements | [specific] |
| Sufficient — meets all PE, KE, and PC requirements | [specific] |
| Authentic — learner's own work confirmed by declaration | [specific] |
| Current — skills assessed are current and applicable | [specific] |
```

### Section 6 — Validation Record
```
## Section 6 — Pre-Delivery Validation Record

[AMBER CALLOUT]:
  "This validation record must be signed before this assessment suite is used with learners.
   Clause reference: see rto-compliance-checker (2025 Standards)."

| Validation Item | Validator Name | Signature | Date | Comments |
| Assessment tools reviewed against unit requirements | | | | |
| AT1 questions checked for validity and clarity | | | | |
| AT2 observable behaviours confirmed as measurable | | | | |
| AT3 scenario confirmed as realistic and accessible | | | | |
| AT4 portfolio prompts confirmed as PE-aligned | | | | |
| PC, PE, and KE coverage confirmed complete | | | | |
| Reasonable adjustment procedures confirmed | | | | |
| Version and branding checked | | | | |

[GPS-AI attribution block]
```

---

## BUILD SEQUENCE (recommended order per unit)

```
1. helpers.js           — shared brand constants and factory functions
2. build_lw.js          — Learner Workbook (content driver; all other docs reference it)
3. build_fg.js          — Facilitator Guide (mirrors LW structure)
4. build_sp.js          — Session Plan (timing grid from FG)
5. build_aw.js          — Activity Worksheets (extract from LW activities)
6. build_kc.js          — Knowledge Check Questions (KE-driven)
7. build_rl.js          — Reading List (resource-driven)
8. build_sd.js          — Slide Deck Script (Gamma-ready; mirrors SP sessions)
9. build_at1.js         — AT1 Written Knowledge Assessment (AT suite)
10. build_at2.js        — AT2 Observation Checklist (AT suite)
11. build_at3.js        — AT3 Scenario Response Tool (AT suite)
12. build_at4.js        — AT4 Reflection Portfolio Guide (AT suite)
13. build_amm.js        — Assessment Mapping Matrix (maps all ATs to PC/PE/KE)
```

## NAMING CONVENTION

```
Courseware (v1_0 suffix):
  HLA[unit]_Learner_Workbook_v1_0.docx
  HLA[unit]_Facilitator_Guide_v1_0.docx
  HLA[unit]_Session_Plan_v1_0.docx
  HLA[unit]_Activity_Worksheets_v1_0.docx
  HLA[unit]_Knowledge_Check_Questions_v1_0.docx
  HLA[unit]_Reading_List_v1_0.docx
  HLA[unit]_Slide_Deck_Script_v1_0.docx   (or GPSAI suffix)

Assessment tools:
  HLA[unit]_AT1_Written_Knowledge_Assessment.docx
  HLA[unit]_AT2_Observation_Checklist.docx
  HLA[unit]_AT3_Scenario_Response_Tool.docx
  HLA[unit]_AT4_Reflection_Portfolio_Guide.docx
  HLA[unit]_Assessment_Mapping_Matrix.docx

Note: HLA208–HLA209 use hyphens not underscores — use glob patterns when zipping.
```

## CONTENT PATTERNS ACROSS ALL DOCUMENTS

### Scenario character names (use consistently across all units)
- Maya — admin / support worker
- Arun — team leader / supervisor
- Jordan — new employee / peer
- Sam — community services worker
- Priya — digital support
*(Use the same names within a unit; don't mix. Names represent diverse workforce.)*

### Approval/competency indicators
- `▢ S` / `▢ NYS` — Satisfactory / Not Yet Satisfactory (assessment tools)
- `☐ Met` / `☐ Pending` / `☐ Gap` — Session Plan PE tracker
- `☐` — Checklist items (Activity Worksheets, Pre-delivery checklists)

### Assessment pass standards
- AT1 Written: 80% (17/21 or equivalent per unit) AND all Section B criteria met
- AT2 Observation: All sections Satisfactory
- AT3 Scenario: 80% AND all criteria met
- AT4 Portfolio: Holistic assessor judgement — Satisfactory / Not Yet Satisfactory
- Knowledge Check: Formative only — no pass standard

### Nominal hours per unit
| Unit | Hours |
|------|-------|
| HLA201 | ~45 |
| HLA202 | ~45 |
| HLA203 | ~45 |
| HLA204 | ~45 |
| HLA205 | ~45 |
| HLA206 | ~48 |
| HLA207 | ~48 |
| HLA208 | ~47 |
| HLA209 | ~47 |

### Session count per unit
| Units | Sessions |
|-------|---------|
| HLA201, HLA202 | 8 sessions (established earlier builds) |
| HLA203, HLA204, HLA205 | 5 sessions |
| HLA206, HLA207, HLA208, HLA209 | follow same 5-session pattern |

### Slide count per unit
| Standard pattern | 24 slides across 5 sessions (4–5 per session) |
| HLA201 slide deck (built) | 24 slides confirmed |
| HLA204 slide deck script | 24 slides confirmed (5+5+5+5+4) |
