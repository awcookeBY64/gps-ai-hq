---
name: "learner-emotional-arc-designer"
description: "Maps how four learner archetypes (Anxious Resister, Curious Novice, Sceptical Professional, Overwhelmed Manager) feel day by day through a GPS-AI SMS micro-course, and stress-tests course messages against those states. Use for \"map the emotional arc\", \"stress-test Day 6\", \"will the anxious resister cope with this\", \"emotional coherence audit\", or \"why might learners drop at Day 4\" before there is pilot data. Not for drop-off with pilot data (sms-analytics-interpreter), writing the scripts (sms-course-designer), audience personas for marketing (marketing-content-engine) or workshops (gps-ai-workshop-developer), or general stakeholder empathy maps (stakeholder-empathy-mapping)."
---

# Learner Emotional Arc Designer

Protects the learner's experience across a messaging course: how each archetype enters each day, where they are most likely to disengage, and what design choice prevents it. Four modes: ARC, STRESS-TEST, DIAGNOSE and AUDIT.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop and report when done.

## What to read first

In `sms-course-designer`'s folder (search for `**/sms-course-designer/references/*.md`; read the files, do not run that skill):
- the course profile (for AI-Ready Australia, `references/course-profile-ai-ready-australia.md`), whose section 5 holds the day-by-day emotional map and danger zones;
- `references/production-bible.md` for the actual messages being tested.

If neither is available, ask Andrew which course and day, and for the text. Do not invent day states or scripts.

## The four archetypes

They are emotional profiles, not job titles, ages or sectors. A 50-year-old aged-care manager can be a Curious Novice.

| Archetype | Core state | Needs | Triggered by | Typical pattern |
|---|---|---|---|---|
| **Anxious Resister** | Fears replacement or being exposed | Reassurance framed as capability; evidence that AI needs humans | Anything implying AI is smarter or better; "AI can do this for you" | Tentative early; may go quiet when critical-evaluation content arrives |
| **Curious Novice** | Willing but stretched; fragile confidence | Clarity before complexity; concrete before abstract; real wins | Jargon, unexplained acronyms, abstract frameworks | Strong early days; dips when a framework feels procedural |
| **Sceptical Professional** | High standards; tired of hype | Specificity, Australian context, honesty about limits | Hype, unqualified claims, examples that feel too polished | Judges the first days; commits once relevance lands; advocates if the content held up |
| **Overwhelmed Manager** | Time-poor and practical | A clear "so what" for their team inside the message | Theory without payoff; anything that feels like homework | Reads between meetings; leaves if a day feels like a chore |

The sector mix of archetypes is held by `au-sector-content-specialist`.

## Principles

1. **The arc must rise.** Each day the learner leaves more capable, confident or curious than they arrived. A day that leaves them lower is a design failure, whatever the content quality.
2. **Danger zones are predictable.** Find them in ARC mode before the pilot and treat them as solved problems, not things to wait for data on. For AI-Ready Australia they are Day 2, Day 4, Days 6-7 and the COMPLETE message (see the profile).
3. **Fix mismatch with content, not reassurance.** "Warmer tone" is not a fix. A different opening, example, sequence or MCQ is.
4. **The Sceptical Professional is the quality bar.** Content that is specific, evidenced, honest and practical usually works for the other three as well.
5. **Name the exact element.** Every finding quotes or pinpoints the phrase or structure and states the change, so a writer can act on the note alone.

## Modes

**ARC** - map one or more archetypes across the course. One row per day plus COMPLETE. Columns: entering state (as the learner opens the day's first message, before reading), peak risk moment (the point most likely to trigger disengagement), required design response (the framing or structural choice that neutralises it), exiting state (after all three blocks, the MCQ and its reply). Keep the columns distinct for each archetype. End with a verdict per archetype (two or three sentences: where it holds, where it is most at risk). For a new course, the output becomes section 5 of its course profile.

**STRESS-TEST** - one day or block against chosen archetypes:

```
STRESS-TEST - Day [N], Block [N or all]
Content summary: [two sentences]
[Archetype]: entering state | risk High, Medium or Low (with the reason) | specific trigger (quote) | required adjustment (from X to Y)
...
Verdict: Pass, Revise (items listed) or Rewrite (reasons)
Revision priority: [numbered, highest risk first]
```

**DIAGNOSE** - why a day might cause drop-off, before pilot data exists. Output: the most likely emotional mismatch; the archetype most affected; the content culprits; numbered fixes, each naming the element and the direction of change; confidence; and what pilot data would confirm it. If the request includes pilot data, hand it to `sms-analytics-interpreter`, which may call this skill for the archetype view.

**AUDIT** - every day plus COMPLETE against all four archetypes. Output: a day by archetype grid (Pass, Risk or Fail); critical risks (each Fail with its fix); high-priority risks; an arc verdict per archetype; and a pilot-ready verdict (Ready, Revisions required, or Significant rework).

## Who does what

| Need | Skill |
|---|---|
| Applying the adjustments to scripts | `sms-course-designer` (WRITE or QA) |
| Nudge tone for a day | `sms-re-engagement-designer` |
| Drop-off with pilot data | `sms-analytics-interpreter` |
| Completion-moment states and offer design | `conversion-moment-optimizer` |
| Sector-specific archetype dynamics and cultural safety | `au-sector-content-specialist` |

## Skill record
- Version: 2.1 (10 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for full AUDIT runs
- Reviewed with: skill-optimiser v1.1 (Batch 9)
- Full history: Notion > Skills Register > learner-emotional-arc-designer
- Recent changes (last 3):
  - 2.1 (10 Oct 2026): points to the renamed Bible copy `production-bible.md` (now v2.4)
  - 2.0 (9 Oct 2026): missing reference files removed; AI-Ready Australia day states and danger zones moved to the course profile so the method works for any course; drop-off ownership rule (no data here, with data sms-analytics-interpreter); not-for lines; British English and hyphens
  - 1.0 (March 2026): first version