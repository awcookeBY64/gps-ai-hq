---
name: "awp-score-review"
description: "Builds, explains and reads back Andrew's review of AI Workforce Planner library scores: the one-task-per-card review page, review workbooks, the sign-off sample before a library version is frozen, Accept/Change/Query decisions, and turning repeated changes into rulings. Use when Andrew says \"review the scores\", \"sign-off sample\", \"build the review page\", \"how do I approach these rows\", \"Accept/Change/Query\", \"read back my decisions\" or \"turn my changes into a ruling\". Andrew is the only reviewer during the beta. Not for running a re-score or freezing a version (use awp-scoring-library) or changing how scores appear in the reports (use awp-report-build)."
---

# AWP Score Review

Andrew is the methodology owner and, during the beta, the only reviewer: perspectives inform, he decides, dissent is recorded. Every review ends in the same place - `apply-review` writes decisions into the library files, logs overrides in `data/library/v<ver>/overrides_log.csv`, and marks an occupation verified only when every working-set task carries a decision other than Query. Work in the repo restored with awp-repo-restore, including the library data zips (the score files are not in git).

## What the reviewer is deciding (say this whenever asked)

The question for every task is: "If this level and this one-line rationale were printed in a board pack with my name on it, would I sign it?" **Accept** = the level (and everything computed from it: level name, band, base savings %, Control Required, Change Action, formative flag) and the rationale, what AI does and what stays human stand as written. **Change** = the same, but at the level Andrew sets (recorded with the original and his comment). **Query** = leave open to come back to. The arbiter's opinion, evidence flags and confidence are aids, never part of what is accepted. Comments on Accepted rows are kept and read.

## Three review surfaces (choose by size)

1. **Card review page** (preferred for 100+ rows, and Andrew's usual choice): `python3 scoring/signoff_sample.py build` writes the sample JSON; `python3 scoring/build_review_page.py` injects it into `review_page/template.html`. Publish it with the Artifact tool, declaring the `db` capability (`capabilities: {db: {}}`; load the artifact-capabilities skill first) and an `icon` on the first publish only, so later republishes keep the same page and icon. One task per card, big level block, rationale, AI does / human keeps, a plain-English "who disagreed / what the evidence says" line, Accept/Change/Query buttons, keyboard A/C/Q, filters (not decided, still disputed, evidence flagged), list view, summary with change rate and top patterns. Decisions save to the page's database collection `decisions`, one document per task id. Read them back with the ArtifactData tool (`list` on the artifact's `url`, collection `decisions`, limit 1000, following any next cursor until none comes back, saved to a folder). Check the number of files saved equals the number of decided cards before importing: the default page is 100 documents, so a short read silently loses decisions. Then `python3 scoring/signoff_import.py <dir> --apply`, which fills the slim workbook and applies through the standard reader so the audit trail is identical.
2. **Slim workbook** (fallback): the `Review` tab from `signoff_sample.py` - 13 columns in reading order, decisions in K-M, detail folded in a collapsed group. The reader finds columns by header text, so the layout may change but header names must not (`Task ID`, `DECISION`, `ONLY IF CHANGE`, `YOUR COMMENT`, hidden `CODE=MULTI` column carrying the occupation code per row).
3. **Per-occupation workbook** (`pipeline.py sheet --run NAME`): README, Checklist, Summary, Review queue, one tab per occupation, hidden `CODE=<code>` tag. Use for whole-occupation verification (the 25 priority occupations were done this way).

Never hand Andrew the 33-column wide layout: he found it unusable because it made him jump back and forth. Decision columns sit beside the task; supporting detail is one click away, not in the reading path.

## Sample design (sign-off before versioning)

Deterministic (seed 31), 300 tasks, at most three per occupation: half spread across E0-E10 in proportion to the library with a floor so rare levels appear; a third from arbiter-decided tasks, still-disputed first; the rest from evidence-flagged rows. Only unverified occupations are sampled. Report the change rate by stratum - in v1.0 it was 2% on ordinary rows and 15% on still-disputed rows, the signal that the problem is concentrated. Under one change in ten with no repeating pattern means ready to version (awp-scoring-library VERSION mode).

## Turning decisions into rulings

After apply: list every Change and Query with occupation, task, before/after level, marker levels A/B/C and Andrew's comment; group by direction (E5->E7, E2->E0 and so on) and by his words. A direction that repeats three or more times with a common reason is a candidate ruling: draft it in his words, state the level and the discriminator against the neighbouring levels, check it against existing rulings in `scoring/prompt_builder.py` (for example R9 caps money and people decisions; R1 keeps professional verification at E5), confirm with him, then hand to awp-scoring-library (RULING -> RE-SCORE). Individual changes stay as overrides; rulings fix the class. Flag any decision that contradicts an earlier ruling before applying it, and offer a consistency-confirmation workbook (`scoring/consistency_sheet.py`, pre-filled proposals) for earlier verified rows that a new ruling contradicts.

## Explaining a row to Andrew

Walk through three examples when he asks how to approach it: an ordinary row (level and rationale match a ruling, so Accept in ten seconds), a still-disputed row (name the verb that decides it; his call becomes the rule for the others), an evidence-flagged row (a flag is a reason to look, not to change). Keep it to the four things he needs: task, proposed level, rationale, who disagreed.

## Later, not in use yet

A practitioner review (the same card page filtered to one occupation, reviewer name captured, decisions applied with `--reviewer <name>`, Andrew adjudicating conflicts) and an in-product "challenge this score" control are planned for after the beta. Do not set either up unless Andrew asks.

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for drafting rulings from a large set of changes
- Reviewed with: skill-optimiser v1.1 (Batch 15)
- Full history: Notion > Skills Register > awp-score-review
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): Andrew as sole reviewer during the beta; practitioner review and "challenge this score" moved to a later note; review page uses the db capability, icon and the ArtifactData tool; triggers and not-for lines added
  - 1.0 (Sep 2026): created during the AWP build