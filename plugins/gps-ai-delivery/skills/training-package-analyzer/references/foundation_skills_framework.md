# Foundation skills: frameworks and how to read them

Read this when extracting or describing a unit's foundation skills, or a course's entry LLN levels. Facts checked 10 October 2026 unless marked "verify before use".

## Contents
1. Where foundation skills appear
2. The four frameworks behind the labels
3. Which label belongs to which framework
4. ACSF levels: indicative only
5. How to report foundation skills
6. Items to verify before use

## 1. Where foundation skills appear

- **Training package units:** a Foundation Skills section, usually a two-column table (skill, and the context in which it must be demonstrated). The section lists only the skills that are essential to performance and not explicit in the performance criteria. Some units say instead that the foundation skills are explicit in the performance criteria (CHCDIV001 in the 52933WA guide does this).
- **Training package qualifications:** a Foundation Skills field. Under the Training Package Organising Framework (effective 1 July 2025), foundation skills must be explicit and must reflect, and not exceed, what the workplace requires. Unit-level guidance sits in the Companion Volume.
- **HLA accredited courses:** each unit has a Foundation Skills table (in the 52933WA guide, mostly Digital literacy, Reading, Problem-solving and Oral communication). Course entry requirements are stated in ACSF terms: 52933WA expects "ACSF Level 4 across Reading, Writing, Oral Communication, Learning, and Numeracy".

Always report the labels and wording exactly as the unit gives them. Do not rename or add skills.

## 2. The four frameworks behind the labels

Units use labels from four different frameworks. Older versions of this file mixed them up.

| Framework | What it covers | Status (10 October 2026) |
|---|---|---|
| **Australian Core Skills Framework (ACSF)** | Five core skills: Learning, Reading, Writing, Oral Communication, Numeracy. Five levels, plus a Pre-Level 1 Supplement (2017) | Listed as a current resource on the DEWR foundation skills page. A review of the ACSF and the Digital Literacy Skills Framework has a published final report. Whether a revised framework has replaced the ACSF is not confirmed: verify before use |
| **Digital Literacy Skills Framework (DLSF)** | Digital literacy, as a companion to the ACSF | Version dated April 2020, listed on the DEWR page. Covered by the same review |
| **Core Skills for Work Developmental Framework (CSfW)** | Non-technical employability skills, in three clusters: Navigate the world of work, Interact with others, Get the work done. Ten skill areas, described across five stages from Novice to Expert performer | Published by DEWR. These are employability skills, **not** digital skills (an older version of this file labelled them "digital") |
| **Employability Skills Framework (2002)** | Eight skills: Communication, Teamwork, Problem solving, Initiative and enterprise, Planning and organising, Self-management, Learning, Technology | The predecessor to CSfW. Its labels still appear in many training package units' foundation skills tables (for example BSBLDR413, BSBTWK401 and ICTICT214 in the 52933WA guide). Verify before use: not checked against a primary source in this review |

The national strategy has also changed: the National Foundation Skills Strategy for Adults (2012) has been superseded by the National Foundation Skills Strategy 2025-2035 (DEWR page, 10 October 2026). That is a policy strategy, not a skills framework.

## 3. Which label belongs to which framework

| Label in a unit | Framework it comes from |
|---|---|
| Learning, Reading, Writing, Oral communication, Numeracy | ACSF |
| Digital literacy, Technology | DLSF; or Technology from the Employability Skills Framework |
| Navigate the world of work, Interact with others, Get the work done | CSfW clusters |
| Problem solving (or Problem-solving), Initiative and enterprise, Planning and organising, Self-management, Teamwork, Communication | Employability Skills labels, mapped onto CSfW skill areas in newer packages |

When a unit uses an unusual label (for example "Enterprise and initiative" in BSBPEF403), report it as written and note the likely framework.

## 4. ACSF levels: indicative only

Units rarely state an ACSF level. Any level Claude infers is a guess, and it must be labelled "indicative".

- Infer only when asked, and only from the unit's own wording (for example "complex texts", "routine forms"), never from the qualification level alone.
- Say what the inference rests on, and point to the official ACSF level descriptors for the real test.
- Never put an inferred level into a TAS, mapping matrix, pre-training assessment or other compliance document as if it were stated. Course entry levels (such as 52933WA's ACSF Level 4) come from the course document only.
- Pre-training LLN assessment design belongs to the RTO's process. rto-compliance-checker covers how it is evidenced.

## 5. How to report foundation skills

Default chat table, one row per skill, exactly as the unit gives it:

| Foundation skill (as written) | Context in which the skill must be demonstrated (as written) | Framework | Indicative ACSF level (only if asked) |
|---|---|---|---|

When another skill needs structured data, use:

```json
"foundation_skills": [
  {"skill": "Reading", "context": "Interpreting policies, AI use guidelines, and ethical codes", "framework": "ACSF", "acsf_level_indicative": null}
]
```

Leave `acsf_level_indicative` as null unless Andrew asked for it.

## 6. Items to verify before use

- The outcome of the ACSF and DLSF review, and whether a revised framework is now in use.
- The Training Package Organising Framework details above (read from the DEWR PDF; check the current version before quoting it to clients).
- The Employability Skills Framework list and its mapping to CSfW skill areas.
