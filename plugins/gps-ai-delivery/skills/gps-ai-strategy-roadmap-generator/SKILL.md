---
name: "gps-ai-strategy-roadmap-generator"
description: "Builds a GPS-AI AI Strategy Roadmap: a 15-20 page, board-grade Word document in eight sections that turns a completed readiness diagnostic into a 90, 180 and 365-day plan for an Australian mid-market client, bridging ALIGN to PROVE. Use when a client has finished a diagnostic and Andrew asks for the roadmap, the strategy document, a 90/180/365-day plan, or 'where do we go from here' for that client. Not for interpreting diagnostic scores (use gps-ai-diagnostic-analyser), ranking use cases (use ai-use-case-prioritizer), ISO/IEC 42001 policies or audits (use iso-42001-implementation), board papers or charters (use ai-transformation-consulting), proposals and fees (use proposal-generator), ROI cases (use roi-business-case-builder) or workshop content (use gps-ai-workshop-developer)."
---

# GPS-AI Strategy Roadmap Generator

Turns what GPS-AI has learned about a client into the document a board can approve: where the organisation stands, which use cases come first, what happens in 90, 180 and 365 days, what it costs in money and people, and how success will be measured. It is the bridge from ALIGN (understand and prioritise) to PROVE (pilot, govern and build capability).

## What comes out

A branded Word document of 15-20 pages with eight sections:

| # | Section | Pages |
|---|---|---|
| 1 | Executive summary (must stand alone) | 2 |
| 2 | Current state assessment | 3-4 |
| 3 | AI opportunity map | 3-4 |
| 4 | Prioritised roadmap: 90, 180 and 365-day horizons | 4-5 |
| 5 | Resource requirements | 2-3 |
| 6 | Risk assessment and mitigation | 2 |
| 7 | Governance framework (ISO/IEC 42001 aligned) | 2-3 |
| 8 | Success metrics | 1-2 |

Section-by-section content is in `templates/roadmap-structure.md`.

## Step 1 - Gather the inputs

Take what the conversation already holds, then ask Andrew one question at a time for anything required that is missing.

| Input | Status | Best source |
|---|---|---|
| Diagnostic results: the five dimension scores, overall band, engagement pathway | Required | `gps-ai-diagnostic-analyser` Mode A2 consultant brief, or the raw scores |
| Discovery notes: strategic priorities, pain points, culture, decision dynamics (5-10 points) | Required | `meeting-intelligence` Post-Meeting Action Pack, or Andrew |
| Constraints: budget range, timeline, politics | Required | Andrew |
| Which of the AI adoption challenges apply (usually 1-3) | Required | Diagnostic brief and discovery notes; confirm with Andrew |
| Ranked use cases | Strongly recommended | `ai-use-case-prioritizer` package. If missing, offer to run it first |
| Role Intelligence findings | Optional | Andrew's O*NET role reports |
| ISO/IEC 42001 gap assessment | Optional | `iso-42001-implementation` |
| ROI figures | Optional | `roi-business-case-builder` |
| Growth audit (the /35 score, band and 30-day plan) | Optional | `hormozi-growth-system` AUDIT mode, when the client wants growth covered; it adds to the readiness diagnostic and never replaces it |

Use the diagnostic's own dimension names and score bands exactly as the analyser reports them; do not rename them or invent a total. Never invent a client fact, a number, or a benchmark. If Andrew has not given a figure, write the section so it works without it or leave a visible question for him.

## Step 2 - Outline, and Andrew approves

Before drafting, show a one-page outline: the headline recommendation in one sentence, where the client enters ALIGN, PROVE and SCALE, the top three use cases and why, what each horizon delivers in one line, the investment range and the people time it assumes, and the adoption challenges the roadmap will address. Ask Andrew to approve or change it, and wait. The investment figures in particular go in front of a board, so they come from Andrew, not from this skill. In an unattended run, deliver the outline and stop.

## Step 3 - Write

- Read `references/quick-reference.md` for the prompt template and the checklist, and `templates/roadmap-structure.md` for each section.
- Lead with the client's business problem, not technology. Apply PIIA (Problem, Insight, Implication, Action) to every section.
- Section 2 names the AI adoption challenges that apply: Technology Uncertainty, Resistance, Unclear Value, Skills Gap, Transformation Complexity. Call them "the AI adoption challenges" and use the five names exactly.
- Sequence literacy before capability, governance before deployment, problems before platforms. AI is 20% technology and 80% psychology, and the plan should show it: people and change work appear in every horizon.
- Name the risks and pair each with a way forward. Be realistic about timeframes; a board trusts an honest plan.
- Frameworks and lists have 3, 5 or 7 items.
- C.L.A.R.I.T.Y. is referenced for method, with its exact steps from `ai-transformation-consulting` (`references/gps-ai-frameworks.md`). Yield counts capability as well as productivity.
- Use cases come from the prioritiser's impact and feasibility scores and its Priority Pilots, with the risk tier and the pilot sequence it gives. Do not create a separate score.
- Governance (section 7) previews what follows; it does not replace the ISO/IEC 42001 work in `iso-42001-implementation`.
- Where a chart helps, leave a clear visual specification for the infographic skills (`infographic-ideation`) rather than describing a picture in prose.

## Step 4 - Produce the file

Build the Word file with `gps-ai-document-style-system` and run its verification; render it and look at every page. Andrew's bio, contact details and closing call to action come from `gps-ai-contact-and-cta-standards`; never retype them.

## Step 5 - Check and hand back

1. Run the checklist in `references/quick-reference.md`.
2. Test the executive summary on its own: could a director who reads only that page decide to proceed, modify or defer?
3. Run `gps-ai-brand-qa` Mode 2 last, on the final file, and fix every auto-fail.

Hand back the file with a one-line summary of the recommendation and one natural next step. The usual next step is `proposal-generator` for the first-horizon engagement, using the roadmap as its input.

## Hand-offs

| Need | Skill |
|---|---|
| Diagnostic scores interpreted first | `gps-ai-diagnostic-analyser` |
| Use cases ranked and sequenced | `ai-use-case-prioritizer` |
| Governance gap assessment and ISO policies | `iso-42001-implementation` |
| Investment case for the board | `roi-business-case-builder` |
| Scope and price the first horizon | `proposal-generator` |
| A board deck from the roadmap | `presentation-architect` |
| Workshop to launch the Champions Programme | `gps-ai-workshop-developer` |
| A case study after delivery | `case-study-producer` |

## Reference files

| File | Load when |
|---|---|
| `references/quick-reference.md` | Preparing the inputs and checking the draft |
| `references/integration-guide.md` | Placing the roadmap in the client journey, or handing off |
| `templates/roadmap-structure.md` | Writing each section |

## Skill record
- Version: 2.2 (19 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0
- Full history: Notion > Skills Register > gps-ai-strategy-roadmap-generator
- Recent changes (last 3):
  - 2.2 (19 Dec 2026): inputs table names the hormozi-growth-system growth audit (portfolio review, two-way hand-offs)
  - 2.1 (11 Oct 2026): 27-profile diagnostic reference removed from the quick reference (instrument dropped in Batch 14) (companion edit)
  - 2.0 (9 Oct 2026): full rewrite with real triggers and not-for lines; inputs table fed by the diagnostic analyser, meeting-intelligence and the use case prioritiser; outline approval step before any figures; the retired framework label replaced by "the AI adoption challenges"; invented metrics, the /50 total and the Gate 1 /45 score removed; Word build via gps-ai-document-style-system, brand QA as the last step; README and installation checklist removed; broken hand-offs removed