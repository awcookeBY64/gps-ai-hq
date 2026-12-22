# Analysis Engine

How scores become advice. Apply the steps in order for every mode. For a team, run `scripts/score_analyser.py` first (see SKILL.md) and apply these steps to its output.

## Contents
- Step 0: FFWA framing
- Step 0.5: lock the data
- Step 0.7: single-respondent caveat
- Step 1: band reading
- Step 2: strengths and priority gaps
- Step 3: three diagnostic tensions
- Step 4: highest-leverage intervention
- Step 5: pattern summary
- Step 6: stage and blockers
- Step 7: re-assessment target
- Step 8: does the narrative match the framing?
- Combination alerts

## Step 0: FFWA framing

Frame the human context before reading a single score; scores without it produce data, not insight. Use the qualitative answers and Andrew's notes.

| Element | Question |
|---|---|
| Frustrations | What does this pattern suggest feels stuck or broken right now? |
| Fears | What risk or loss is the client trying to avoid? |
| Wants | What outcome does the data imply they want (not only what they say)? |
| Aspirations | What success would feel meaningful and achievable to them? |

Output: a two to three sentence framing statement that opens and closes Andrew's brief. Example:
> "The pattern suggests a leader who wants to move but fears making the wrong call on incomplete information, someone burned by technology promises before. The entry point is removing uncertainty, not creating excitement."

FFWA language stays in Andrew's documents. The client report uses Concerns and Opportunities (Ref 06).

## Step 0.5: lock the data

Before writing any analysis, lock the question-to-dimension table for the instrument (Ref 01). Narrative pull is strong: three Strongly Disagree answers that fit a story tempt you to cite all three, even when one belongs to another dimension. The first version of this skill made exactly that error.

- Produce a complete question, dimension and score table. For Mindshop, cross-check the report's top 3 and bottom 3 page against the response page. For a spreadsheet, the column-to-dimension table is the lock.
- Every time a Q-number appears in the narrative, name its dimension too: "Q11 (Data and Technology, Agree on data security)", never "Q11 Agree on data security".
- If this step is not complete, stop: the analysis cannot proceed.

## Step 0.7: single-respondent caveat

When one person completed the diagnostic, it is one person's view, not the organisation's. Set the single-respondent flag and change three things in the client report:
1. **About this report:** "The findings reflect the responses of one person and represent an individual perspective rather than a whole-of-organisation assessment."
2. **Patterns worth discussing:** each pattern ends with "Worth testing in conversation:" prompts inviting the respondent to confirm or challenge it against the wider view.
3. **Priorities to consider:** "The right sequence and emphasis will become clear through the scoping conversation this report is designed to inform."

Never write "what is actually happening in the organisation" from one response. Write "what [first name]'s responses suggest" or "the data shows".

## Step 1: band reading

Never report a score without its band and a one-sentence reading:
> "[Dimension]: [score] - [band]. This indicates [what and why, in the client's context]."

Use the one band table in Ref 01 section 1 (convert other scales first). Confidence notes:
- All dimensions present: none needed.
- One or two missing: "Note: [dimension] was not assessed, so the overall score may understate [area]."
- Under half present: "Confidence: low. Treat as indicative and run the full diagnostic before scoping."

## Step 2: strengths and priority gaps

Name the top 3 strengths and the bottom 3 priority gaps.
- Strength: "The strongest foundation is [dimension] ([score]), which means [operational meaning]. Build on it by [how]."
- Gap: "The most significant gap is [dimension] ([score]). Without addressing it, [consequence]. The first action is [concrete step]."

Order the gaps by impact, not by lowest score: Governance and Risk first, then Change Readiness, then Strategic Clarity, then the rest. A Governance and Risk score of 2.0 outranks a Change Readiness score of 1.8 when the client is about to invest, because governance unblocks everything else.

## Step 3: three diagnostic tensions

Every analysis names exactly three tensions: contradictions in the scores that reveal the real challenge. Find them in the data first; do not fit them to a story.

```
TENSION [n]: [short name]
High: [dimension A, score]
Low: [dimension B, score]
Implication: what the contradiction means
Consulting leverage: what to address first, and how
```

Common tensions (dimension names as in Ref 01 section 3):

| Tension | Pattern | Implication |
|---|---|---|
| Vision-Execution Gap | High Strategic Clarity, low Change Readiness | Leaders see the destination but cannot move people there |
| Capability-Culture Mismatch | High Workforce Capability, low Change Readiness (or high C3, low C5) | Knowledge without permission; caution blocks use |
| Data-Governance Paradox | High Data Readiness, low Governance and Risk | Infrastructure without oversight; liability building |
| Efficiency Without Direction | High Data Readiness or Use Case Maturity, low Strategic Clarity | Automating the wrong things |
| Enthusiasm-Foundation Gap | High Change Readiness, low Data Readiness | Energy without infrastructure; pilots will struggle |
| Compliance-Capability Gap | High Governance and Risk, low Workforce Capability | Policies for people who cannot yet use AI |

## Step 4: highest-leverage intervention

The single factor whose improvement makes the others easier. Choose, in order:
1. the factor in two or more tensions;
2. the factor blocking the next stage (Step 6);
3. the lowest score among otherwise mid-to-high scores;
4. if still tied, the one most within the client's control in 90 days.

```
Highest-leverage intervention: [dimension]
Why: [one sentence]
First action: [specific step]
Expected unblock: [what becomes possible]
```

## Step 5: pattern summary

Describe the client's overall pattern in one plain sentence built from the data: overall band, the strongest and weakest dimensions, and any combination alert. For example: "Emerging overall, strongest in Strategic Clarity, with a critical gap in Governance and Risk." Do not attach a profile label or archetype name. Two clients with the same overall score can have opposite patterns; the dimensions are the signal, not the average.

## Step 6: stage and blockers

Declare the ALIGN, PROVE or SCALE stage from the band (Ref 01 section 1), then check the blockers there. A blocker holds the client in the earlier stage; name it and the score that would clear it.

| Stage | What it means for the client |
|---|---|
| ALIGN | Build foundations. No pilots yet; fix what blocks progress first. |
| PROVE | A contained, measurable pilot with success criteria set before it starts. |
| SCALE | Expand proven use cases and embed AI in the operating rhythm. |

## Step 7: re-assessment target

- Timeframe: 90 days for ALIGN, 120 for PROVE, 180 for SCALE.
- Score target: current overall plus 0.5 to 0.8.
- Name the one dimension expected to move most.

> "We recommend re-assessing in [timeframe]. Target: an overall score of [X], with particular improvement in [dimension]. If [dimension] reaches [score], [organisation] is ready to move to [next stage]."

## Step 8: does the narrative match the framing?

Read the draft against the Step 0 framing. If it reads like a data summary rather than advice to a person, rewrite the opening and closing.

## Combination alerts

Patterns that always get explicit comment:

| Pattern | Alert | Response |
|---|---|---|
| High C1, low C2 | Vision without execution | Build change leadership before more strategy work |
| High C3, low C5 | Knowledge without culture | Create psychological safety before widening tool access |
| High C6, low C4 | Data without governance | Put governance in place before scaling data use |
| Low C7 | Learning ceiling | First priority whatever else scores well |
| High B2, low B3 | Aspiration without a roadmap | Strategy before tools; ALIGN whatever the other scores |
| Governance and Risk 1.0 to 1.5 | Liability risk | Raise with leadership; no pilots until addressed |
