# Group Analysis (Mode B)

How to read a team's results. The arithmetic comes from `scripts/score_analyser.py` (see SKILL.md); this file says what the numbers mean and how to write them up.

## Contents
- Why group analysis is different
- Step 1: data preparation
- Step 2: group statistics
- Step 3: reading the spread
- Step 4: functional segmentation
- Step 5: heat map
- Step 6: consensus narrative
- Step 7: group recommendations
- Group report structure

## Why group analysis is different

The spread of scores matters as much as the mean. Wide spread signals disagreement, uneven experience or silos. GPS-AI's line "AI is 20% technology, 80% psychology." applies here: in a team, the variance is the psychology. A team whose Governance and Risk scores run from 1.5 to 4.8 does not have a governance score of 3.2; it has an alignment problem the average hides.

## Step 1: data preparation

- **Minimum group:** 3 respondents. Below 3, use Mode A and note the limitation.
- **Typical size:** 5 to 15 for a leadership team. Over 20, segment by function or level.
- **Needed:** each respondent's dimension (or question) scores; role or function if known; completion dates (flag a gap of more than two weeks).
- **Cleaning (the script does this and lists it under notes):** respondents missing more than 30% of dimensions are left out; outliers beyond 1.5 standard deviations are flagged, never removed; a dimension where everyone gave the same score is flagged so Andrew can check the diagnostic was done independently.
- Respondents are labelled by role or "Respondent 1, 2, 3"; personal names stay out of client-facing group reports.

## Step 2: group statistics

Per dimension: mean (headline), median (robust to outliers), standard deviation (spread), minimum and maximum, and range (maximum minus minimum).

```
[Dimension]: mean [x.x] | median [x.x] | SD [x.x] | range [min]-[max]
Consensus: High / Moderate / Low / Absent
```

## Step 3: reading the spread

Consensus is set by whichever of the two measures is weaker:

| Consensus | SD | Range | Reading |
|---|---|---|---|
| High | under 0.5 | under 1.0 | Shared experience; act on the group mean |
| Moderate | 0.5 to under 1.0 | 1.0 to under 2.0 | Mostly aligned; note the outliers |
| Low | 1.0 to under 1.5 | 2.0 to under 3.0 | Divergent experience; segment before acting |
| Absent | 1.5 or more | 3.0 or more | Deep disagreement; this is the finding |

What wide spread usually means:

| Dimension | Likely reading |
|---|---|
| Governance and Risk | Policies exist on paper but not in practice; levels experience them differently |
| Workforce Capability | Uneven adoption; some roles far ahead |
| Strategic Clarity | Leaders see the strategy; operational teams do not |
| Change Readiness | Champions and resisters both present; adoption will be uneven |
| C5 Culture and Psychological Safety (Strategy Leadership) | Formal culture and lived culture differ by manager |

## Step 4: functional segmentation

When roles are known, compare the leadership tier (CEO, executives, general managers) with the operational tier (heads of department, managers), and functions where relevant.
1. Do leaders score well above operational staff? (A vision-reality gap; significant above 0.8.)
2. Is one function an outlier on one dimension? (A capability silo.)
3. Who scores Governance and Risk lowest? (Where risk concentrates.)

```
FUNCTIONAL SNAPSHOT - [dimension]
Leadership tier: [mean]
Operational tier: [mean]
Gap: [x.x]
Reading: [what the gap means]
```

## Step 5: heat map

The script returns a respondent-by-dimension RAG table (G, A or R plus the score; green 3.5 and above, amber 2.5 to 3.4, red below 2.5 on the 1-5 equivalent). In a Word report build it as a coloured table with the style system's components, not emoji. What to look for:
- **A red column** (one respondent low everywhere): understand that person's role and experience.
- **A red row** (everyone low on one dimension): a genuine organisational gap; high priority.
- **A diagonal** (some high on one dimension, others on another): siloed capability.
- **One green column** (one person high everywhere): a potential champion to involve.

## Step 6: consensus narrative

A 300 to 500 word account of the organisation, not a data summary:
1. What the overall band and stage say about the organisation.
2. Where alignment is strong and what that means.
3. Where alignment is absent and what it hides.
4. The group pattern in one sentence (Ref 02 Step 5), using the median respondent where spread is wide.
5. What this means for how GPS-AI works with the client.

## Step 7: group recommendations

Three differences from an individual report:
1. **Address the divergence, not only the gaps:** include alignment work (shared frameworks, structured conversations, workshops), not just capability building.
2. **Sequence for the sceptics:** design the pathway to bring the lowest scorers forward.
3. **Name the consensus gap to the sponsor:** "The most important finding is not the overall score; it is the [x.x] range in [dimension]. Until that gap is understood, training and tools will produce uneven results."

## Group report structure

1. Group summary (1 page): band, stage, blockers, headline
2. Dimension statistics table and RAG heat map
3. Consensus analysis per dimension
4. Functional segmentation (if roles are known)
5. Three group tensions (Ref 02 Step 3)
6. Group recommendations (table)
7. Engagement pathway for the stage (Ref 04)
8. Individual spotlight notes: anonymised outlier observations for Andrew's facilitation only; in his Docs version, never in the client file unless he asks
