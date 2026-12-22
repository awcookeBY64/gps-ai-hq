---
name: "sms-analytics-interpreter"
description: "Turns GPS-AI SMS micro-course pilot data into prioritised content revisions: sets the pre-pilot measurement plan and thresholds with Andrew, interprets learner completion data, response rates by day, MCQ accuracy and micro-course drop-off, diagnoses one weak day or metric, and writes the stakeholder pilot report and version note. Use for \"set up the pilot metrics\", \"what does this pilot data tell us\", \"why did Day 3 underperform\", \"write the pilot report\", \"what should version 2 change\". For GPS-AI course data use this, not data:analyze, marketing:performance-report or product-management:metrics-review. Not for drop-off questions with no data yet (learner-emotional-arc-designer) or writing the revised scripts (sms-course-designer)."
---

# SMS Analytics Interpreter

Makes pilot data prescriptive: every finding ends as a specific content change, or as an explicit decision to leave something alone. Four modes: BENCHMARK, INTERPRET, DIAGNOSE and REPORT.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop and report when done.

## What to read first

In `sms-course-designer`'s folder (search for `**/sms-course-designer/references/*.md`; read the files, do not run that skill): the course profile (for AI-Ready Australia, `references/course-profile-ai-ready-australia.md`: day arc, emotional map, open items, pilot scope) and `references/message-standards.md`. The approved thresholds come from the pilot measurement plan Andrew signed off in BENCHMARK mode. Ask him for it if it is not in the conversation. If the files cannot be found, ask Andrew to attach the Production Bible; do not invent timings, scripts, thresholds or regulator names.

**No invented benchmarks.** Never state a target, "typical" rate or industry norm from memory. Thresholds are set with Andrew in BENCHMARK mode. If he wants an outside comparison, research it live, cite the source and date, and label it a reference point, not a target. If no thresholds exist yet, say so and run BENCHMARK first.

## The metric hierarchy

When data is partial or conflicting, weigh it in this order:

| Tier | Metrics | Why it ranks here |
|---|---|---|
| 1 Course health | Completion (reached the final MCQ); drop-off by day; day-to-day retention | Nothing else matters if learners leave first |
| 2 Engagement quality | MCQ accuracy by day; reply rate by block; BONUS requests by day | Understanding and voluntary interest |
| 3 Resilience | Nudge response by day; PAUSE rate; CONTINUE versus RESTART; drop-recovery RESUME rate (AI-Ready Australia: paused learners only, since Bible v2.4.3) | Ability to win learners back |
| 4 Commercial | COMPLETE reply rate; A, B, C choice split; certificate pass rate; nurture email results | Revenue signal, read separately from content quality |

Small cohorts: the AI-Ready Australia pilot is planned at 4-5 sectors and at least 10 learners. Always show counts beside percentages ("3 of 11, 27%"). Treat a difference of one or two learners as noise, and call results "directional" until a cohort is large enough for the tier in question (agree the size in BENCHMARK).

## Rules for reading metrics together

1. **Low reply rate, high MCQ accuracy:** the content works; the friction or the Block 3 ending does not. Change the mechanics, not the lesson.
2. **Drop-off on Day N after high BONUS use on Day N-1:** learners were engaged and then lost. Look for a structural or tonal break between the days.
3. **High reply rate, low accuracy:** engaged but misunderstanding. Rewrite the concept or the MCQ (check it with the dual-correct-answer test).
4. **Nudges convert well but many leave before the nudge fires:** consider the delivery time or a lighter Block 3 ask.
5. **Learners finish but do not choose A, B or C:** the COMPLETE message is the problem, not the course. Send it to `conversion-moment-optimizer`.
6. **One sector variant diverges:** isolate it before drawing course-wide conclusions. Send it to `au-sector-content-specialist`.

## Modes

**BENCHMARK** (before the pilot). Output a measurement plan:
- what each metric is, how Twilio or Mailchimp captures it (field or event), and when it is reviewed;
- a threshold table agreed with Andrew: target, concern and failure for each metric. Propose values with your reasoning and ask him to confirm one at a time;
- cohort size per tier and known data gaps.

Save the approved plan as a Docs document (or in the course's project folder) and tell Andrew to add its location to the course profile.

**INTERPRET** (data available). Accept data in any format; do not ask Andrew to reformat it. Map it to the metrics, classify each against the thresholds (Target, Concern, Failure), apply the rules above, and write a revision instruction for every Concern or Failure.

A diagnosis without an instruction is not an output. Write it like this: "Day 3 replies 4 of 11 (36%) against a 50% target. Likely cause: [X]. Change: [element] from [current] to [required]."

Output: headline metrics; one section per tier; a revision priority list (must change before the next cohort, then should change, then monitor); and a version 2 verdict (Ready to relaunch, Revisions required, or Significant rework).

**DIAGNOSE** (one day or metric). Give at least three possible causes before choosing one. Read the profile's emotional map for that day, and call `learner-emotional-arc-designer` for the archetype view. Output: the observed pattern; alternative explanations; the primary diagnosis with confidence and what would confirm it; revision instructions; what not to change; and what to watch next cohort.

**REPORT** (stakeholders). Run INTERPRET first, then write it for non-technical readers. Lead with outcomes, give key numbers only (with counts), be honest about what underperformed and frame version 2 as iteration. Sections: headline outcomes, what worked, what is improving, learner feedback themes (if any), version 2 timing, commercial signal. Write it as a Docs document unless Andrew names a file format. If it doubles as marketing content, hand it to `thought-leadership-writer`.

## Version note

Every interpretation ends with:

```
COURSE VERSION [N] TO [N+1]
Based on: [cohort ID or dates]
Changes: Day [N] - [change] - addressing [metric]
Unchanged (performing): [days and elements]
Next pilot focus: [metrics this version should move; leading indicators]
```

It feeds the next BENCHMARK; `sms-course-designer` drafts the changes, which reach the Bible by the path in `message-standards.md` section 11.

## Who does what

| Need | Skill |
|---|---|
| Drop-off question with no data yet | `learner-emotional-arc-designer` |
| Rewriting scripts after diagnosis | `sms-course-designer` (WRITE or QA) |
| Nudge underperformance | `sms-re-engagement-designer` (AUDIT) |
| Sector variant underperformance | `au-sector-content-specialist` |
| COMPLETE underperformance | `conversion-moment-optimizer` (DIAGNOSE) |
| Post-course email results | Read them here as Tier 4; changes to the emails go to `email-sequence-builder` |

## Skill record
- Version: 2.1 (19 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for full INTERPRET or REPORT runs
- Reviewed with: skill-optimiser v1.1 (Batch 9)
- Full history: Notion > Skills Register > sms-analytics-interpreter
- Recent changes (last 3):
  - 2.1 (19 Oct 2026): drop-recovery metric renamed RESUME rate (Bible v2.4.3: drop recovery asks for RESUME and applies to paused learners only)
  - 2.0 (9 Oct 2026): missing reference files removed; thresholds now set with Andrew in BENCHMARK, with no invented benchmarks; small-cohort rule; reads the course profile; drop-off ownership rule with learner-emotional-arc-designer; plugin guard line; British English and hyphens
  - 1.0 (March 2026): first version