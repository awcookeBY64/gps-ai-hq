---
name: volume-of-learning-calculator
description: "Works out hours and pacing for Australian VET qualifications and accredited courses, and writes the Standard 1.1 structured and paced justification for partner RTO sign-off: total volume of learning against the AQF baseline, hours by unit and activity, contact hours versus total learner hours, duration and weekly load, sequencing and time to practise and get feedback. Reads hours from training.gov.au or, for accredited courses such as the HLA 52933WA, from the course document copy. Use for: how many hours should the Cert III be, check the volume of learning, hours per unit, is 6 months full-time realistic, delivery schedule, amount of training. Not for whole-TAS or document checks (rto-compliance-checker), unit facts (training-package-analyzer), assessment mapping (assessment-mapping-specialist) or session content (learning-resource-developer)."
---

# Volume of learning calculator

Turns a qualification or accredited course into a defensible hours and pacing plan, and writes it up as a Standard 1.1 "structured and paced" justification that the partner RTO can sign off.

**Scope.** Deliver the hours plan or justification that was asked for, at that scope. If a better approach exists, say so in a sentence and carry on as asked. Stop and report when done.

**What this skill does not decide.** Andrew prepares; the RTO decides. Never label an output "compliant", "validated" or "approved". The strongest wording is "justification ready for RTO sign-off". The AQF volume of learning is a baseline that needs a reasoned position, not a pass or fail minimum.

**Read first:** `references/vol-baselines-and-heuristics.md` (AQF table for every level, what the 2025 Standards ask, the difference between volume of learning, nominal hours, contact hours and duration, GPS-AI planning heuristics, sources). Read it before giving any hours figure.

## 1. Gather inputs (ask one question at a time)

1. **Which course, which RTO, which regulator?** The current HLA partner (October 2026) is Futures Education & Training, registered with TAC (WA). For any other course, ask. The regulator matters only for which version of the 2025 Standards rto-compliance-checker cites; Standard 1.1 means the same in both.
2. **Where do the hours and units come from?**
   - Training package qualification: training.gov.au (packaging rules, units). Check currency live; units are superseded.
   - Accredited course (codes ending "WA" or "NAT", including the HLA courses): the course document copy held by training-package-analyzer. Search `**/training-package-analyzer/references/courses/*.md`. HLA Certificate III is `52933WA-curriculum-guide.md`.
   - If neither is available, or training.gov.au renders empty to a web fetch, ask Andrew to download and attach the course or unit file. Never rebuild units or hours from memory.
3. **Is the stated figure nominal hours or total volume of learning?** Course documents often give one number. Ask before building on it.
4. **Who are the learners?** Entry requirements, likely prior skills, paid work or caring load, foundation skills (ACSF levels).
5. **How will it be delivered?** Mode (face-to-face, online, blended, workplace), full-time or part-time, planned duration, how much is trainer-led.

If Andrew does not know an answer, use the heuristic in the reference file, mark it "assumption - confirm with RTO", and carry on.

## 2. Choose the task

| Andrew asks | Do |
|---|---|
| "How many hours should it be?" | Steps 3 and 4, then a short answer with the reasoning |
| "Hours per unit" or "break the hours down" | Steps 3 to 5 |
| "Is this duration realistic?" or "delivery schedule" | Steps 3, 5 and 6 |
| "Write the justification" or the course-production-engine VET gate | Steps 3 to 7 |
| "Check this TAS" | Not this skill: hand to rto-compliance-checker, which calls back here for the hours section |

## 3. Position against the AQF baseline

- Find the AQF level and its range in the reference table.
- State where the course sits: inside, below or above the range.
- Inside the range: one sentence of reasoning is enough.
- Below or above: the justification carries the weight. Look for real reasons, for example entry requirements that mean learners arrive with relevant skills, a narrow or specialised outcome, intensive workplace learning, or a regulator-accepted course figure. Ask Andrew for the actual reasoning the course was accredited on; do not invent one.

## 4. Allocate hours by unit

- Start from the course document or training.gov.au figures if they give unit hours.
- Otherwise use the per-unit heuristic in the reference file, weighted by performance evidence, knowledge evidence, assessment conditions and foundation skills.
- Give each unit a one-line reason ("three observed demonstrations in two contexts" beats "moderate complexity").
- Make the unit hours add up to the course total. Flag any unit under about 30 or over about 150 hours.

## 5. Split by activity and separate contact from total hours

- For each unit or for the course: supervised (contact), self-directed, assessment, workplace learning.
- Use the activity shares in the reference file as a starting point only; say they are GPS-AI planning heuristics, not regulatory figures.
- State total volume of learning and contact hours as two separate numbers. Contact hours never stand in for total learner hours.

## 6. Check duration, weekly load and sequencing

- Weekly learner load = total hours divided by teaching weeks. Compare it with the weekly-load heuristic and with what this cohort can manage.
- If the load is too high, offer options: longer duration, part-time, more workplace-embedded learning, or recognition of prior learning for experienced learners.
- Sequence units so foundations come first and related units sit together; note any clustering and why.
- Show where practice and feedback happen before each summative assessment. This is the heart of Standard 1.1.

## 7. Write the Standard 1.1 justification (approval gate first)

Before writing the full document, show Andrew a short outline: the headline figures, the position against the AQF baseline, and any assumptions. Wait for his go-ahead.

Then write these five sections:

1. **Cohort** - who the learners are and what they bring (entry requirements, prior skills, foundation skills).
2. **Mode and duration** - delivery mode, full-time and part-time durations, weekly learner load, contact hours versus total hours.
3. **Sequencing** - unit order and clusters, with the reason.
4. **Time to practise and get feedback** - by unit or cluster: instruction, practice, feedback and assessment, with hours.
5. **Rationale** - position against the AQF baseline and why the total is enough for this cohort to reach the outcomes; every assumption marked "assumption - confirm with RTO".

Close with: "Prepared by GPS-AI for [RTO] sign-off. Figures checked against the AQF and the 2025 Standards on [date]." Cite Standard 1.1 by number only; clause wording lives in rto-compliance-checker `references/standards-2025.md`.

**Length.** Cover the substance in as few pages as the course needs: the five sections, an hours table, and no repeated summaries.

**Format.** Claude Docs type for the justification and Claude Sheets type for the hours table, unless Andrew names a file format. A branded GPS-AI document goes through gps-ai-document-style-system; HLA courseware branding goes through document-formatting-branding.

## Worked example: 52933WA Certificate III in Human-Led Leadership for the AI Era

From the Curriculum Guide, Version 1.0 (Draft): 12 units (7 core, 5 electives); "Total Nominal Hours: 900 hours"; "Expected Duration: 6 months full-time or 12 months part-time"; entry at ACSF Level 4 across all five core skills, through a Certificate II or equivalent, a pre-training assessment, or workplace or community experience.

- **Position.** 900 hours sits below the usual AQF Certificate III guidance of 1 to 2 years (about 1,200 to 2,400 hours), so the justification matters. Ask Andrew for the reasoning TAC accepted at accreditation and build on it. The entry requirements are a likely strand (learners arrive with relevant skills), but confirm rather than assume.
- **Nominal or total?** The guide lists 900 nominal hours under the heading "Volume of Learning and Duration". Ask whether 900 is meant as total learner hours.
- **Per unit.** 900 hours across 12 units averages 75 hours a unit; weight by evidence load rather than splitting evenly.
- **Weekly load.** Treating 900 as total hours: about 35 hours a week over 26 weeks full-time, and about 17 hours a week over 52 weeks part-time. Both sit above the GPS-AI weekly-load heuristics, so the justification should show how this is realistic for the cohort (for example workplace-embedded learning counted within the hours) or propose a different split. Raise this with Andrew; do not change the accredited figures.

## Hand-offs

- **From course-production-engine (VET hard gate).** Return one line for the Dossier: "Volume of learning: justification ready for RTO sign-off" with the date and a link to the document, or "Volume of learning: open - [what is missing]". Never return "validated".
- **From rto-compliance-checker** (TAS checks and accreditation readiness): supply the hours section and the Standard 1.1 justification.
- **From hla-course-builder:** the same, using the HLA course document copy.
- **Needs unit or packaging facts:** training-package-analyzer.
- **Session-level timing** (what happens in each hour): learning-resource-developer.

## Done when

- The total, the per-unit hours and the activity split add up, with contact hours and total hours shown separately.
- The position against the AQF baseline is stated with a reason, and every assumption is marked.
- The output is in the Docs or Sheets type (or the file format Andrew named), labelled "for RTO sign-off", and the result line has gone back to the calling skill if there is one.

## Skill record
- Version: 2.0 (10 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > volume-of-learning-calculator
- Recent changes (last 3):
  - 2.0 (10 Oct 2026): rebuilt around the 2025 Standard 1.1 justification for RTO sign-off; AQF table corrected (all levels, baseline not minimum); accredited-course route and 52933WA worked example; placeholder script, missing scripts and references removed; two references merged into one
