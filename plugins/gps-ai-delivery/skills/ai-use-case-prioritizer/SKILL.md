---
name: ai-use-case-prioritizer
description: "Scores, ranks and sequences a client's AI use cases at the end of GPS-AI's ALIGN stage: nine weighted criteria (1 to 5), impact and feasibility scores, a two-by-two map, risk tier and effort, then a three-phase pilot sequence in a Sheets matrix. Use when Andrew says rank, prioritise, score or sequence use cases, 'which AI should we do first', or has a brainstorm, workshop output, diagnostic priorities or automation candidates to sort. Not for the business case on the chosen pilots (roi-business-case-builder), the full roadmap (gps-ai-strategy-roadmap-generator), fixing a process before automating it (business-process-improvement) or sales lead scoring (small-business:lead-triage)."
---

# AI Use Case Prioritiser

Scores, ranks and sequences AI use cases for Australian mid-market clients ($3M to $250M turnover, 20 to 250 staff). It closes GPS-AI's ALIGN stage (understand and prioritise): its Phase 1 pilots are where PROVE begins, and its ranked package feeds the roadmap, the business case and the proposal.

Scope: score and sequence the use cases given, at the scope asked. If a better approach exists (for example a candidate is really a broken process), say so in a line and carry on. Stop and hand back when done. Ask Andrew any question one at a time.

Length: the matrix plus a short summary of the ranking, the sequence and the risks. No filler sections.

## Workflow

1. **Intake**: gather each use case.
2. **Score**: nine criteria, 1 to 5.
3. **Calculate**: weighted total, impact and feasibility.
4. **Map**: place each use case in a quadrant.
5. **Check with Andrew**: show the scores before sequencing.
6. **Assess and sequence**: risk tier, effort, three phases.
7. **Deliver**: Sheets matrix and summary.

## Step 1 - Intake

For each use case: a clear name, what it does and who uses it, the problem it solves and the value expected, and how the task is done today.

Take what the conversation holds. If a use case is sparse, ask the most useful missing question (usually "what problem does this solve, and who benefits?"), one question at a time; do not send a block of questions per use case.

If a candidate looks like a broken process rather than an AI opportunity, send it to `business-process-improvement` first: fix the process before automating it. Assume candidates from that skill have already had their eliminate, redesign or automate decision.

## Step 2 - Score (nine criteria)

Rubrics for every criterion are in `references/scoring-criteria.md`.

| Criterion | Weight | Focus |
|---|---|---|
| Business Value | 20% | Revenue, cost, risk or customer impact |
| Strategic Alignment | 15% | Fit with the client's priorities; a sponsor |
| Data Readiness | 15% | Quality, access, availability |
| Operational Friction | 10% | How often and how badly it hurts now |
| Technical Feasibility | 10% | Integration complexity |
| Governance Fit | 10% | Risk tier and controls in place |
| Capability Readiness | 10% | Team skills and capacity to adopt |
| Implementation Effort | 5% | Time, resources, dependencies (5 = least effort) |
| Quick Win Potential | 5% | How soon value is visible |

Scale: 1 (poor) to 5 (excellent).

- **Business Value** is scored from the client's rough estimate or the dollar bands in the rubric. Do not wait for an ROI case: `roi-business-case-builder` firms up the figure for the top pilots after ranking.
- **Not enough information:** score 2, flag it as an assumption to confirm, and recommend the discovery needed. (3 is the midpoint, not a cautious score, and lets an unknown use case drift into Phase 1.)
- **Augmentation focus:** if the diagnostic brief recommends one, favour use cases that support people over ones that replace tasks, and say so in the rationale.

## Step 3 - Calculate

- **Weighted total** = sum of (score x weight). Used to rank within a quadrant.
- **Impact** = (Business Value x 20 + Strategic Alignment x 15 + Operational Friction x 10) / 45
- **Feasibility** = (Data Readiness x 15 + Technical Feasibility x 10 + Capability Readiness x 10 + Implementation Effort x 5) / 40

Round to two decimals. Governance Fit and Quick Win Potential count in the total but not in impact or feasibility. Formulas, boundaries and a worked example are in `references/quadrant-logic.md`.

## Step 4 - Map to quadrants

The quadrant comes from impact and feasibility, never from the total.

| Quadrant | Impact | Feasibility | Action |
|---|---|---|---|
| **Priority Pilots** | 3.5 or more | 3.5 or more | Phase 1 candidates |
| **Strategic Investments** | 3.5 or more | below 3.5 | Plan the capability build; Phase 2 or 3 |
| **Opportunistic** | below 3.5 | 3.5 or more | Quick wins if there is bandwidth |
| **Deprioritise** | below 3.5 | below 3.5 | Not now |

- **Governance override:** a would-be Priority Pilot with Governance Fit of 2 or less becomes a Strategic Investment ("governance needed before piloting").
- **Boundary:** exactly 3.5 goes into the higher band, marked "borderline"; 3.3 to 3.7 is "near boundary".

**Rank** = quadrant order first (Priority Pilots, Strategic Investments, Opportunistic, Deprioritise), then weighted total within each quadrant. Ties: lower risk tier, then fewer dependencies, then higher Quick Win score.

The two-by-two has four quadrants. It is a named exception to GPS-AI's odd-numbers rule for client frameworks, like FFWA: a widely recognised tool whose four quadrants each carry a distinct action. Every other client-facing list this skill produces uses 3, 5 or 7 items.

## Step 5 - Check the scores with Andrew

Scores are judgement calls that clients argue over. Before sequencing, show Andrew the matrix (scores, flagged assumptions, quadrants and ranks) and ask him to confirm or change scores; in a client workshop the client may adjust them live in the Sheets matrix. The client owns the final decision: explain the method, show the data, then record their call. In an unattended run, deliver the scored matrix and stop.

## Step 6 - Risk, effort and sequence

**Risk tiers** (matching `ai-transformation-consulting`):

| Tier | Characteristics | Approval |
|---|---|---|
| 1 - Low | Internal productivity, no sensitive data | Department |
| 2 - Medium | Customer-facing, moderate data sensitivity | AI Council |
| 3 - High | High-stakes decisions, sensitive data | Executive or board |

**Effort bands:** Light (1 to 4 weeks, existing tools, minimal integration); Medium (1 to 3 months, some new capability, moderate integration); Heavy (3 to 6 months, new systems, significant change).

**Sequencing rules** (detail in `references/sequencing-heuristics.md`):
1. Priority Pilots first.
2. Dependencies before the use cases that need them.
3. Quick wins early to build momentum, without crowding out value.
4. Early pilots chosen for what they teach the later ones.
5. Phase 1 kept to one to three pilots, one per sponsor.

**Phases**, matching the roadmap's 90, 180 and 365-day horizons:
- **Phase 1 (days 1-90):** one to three Priority Pilots. The start of PROVE.
- **Phase 2 (days 91-180):** expand successful pilots; begin Strategic Investments whose blockers are cleared.
- **Phase 3 (days 181-365):** scale what worked; take on the remaining high-value use cases.

## Step 7 - Deliver

Default, unless Andrew names another format:
- **A Sheets matrix**: one row per use case; columns for the nine scores and weights, then formulas for weighted total, impact, feasibility, quadrant, rank, risk tier, effort, phase and flagged assumptions. A changed score moves the ranking straight away.
- **A short summary in chat**: the ranking, the sequence, showstopper risks and next steps. A Docs document instead if Andrew wants one to share.
- **The quadrant or bubble chart** with the built-in `dataviz` skill (x feasibility, y impact, bubble size total, colour risk tier).
- **Slides** with `presentation-architect`, only when asked.

The package layout and a full worked example are in `references/quadrant-logic.md` and `assets/examples/manufacturing-prioritization.md`.

Client-facing versions go through `gps-ai-brand-qa` last.

## Hand-offs

**Receives from:**

| Source | What arrives |
|---|---|
| `gps-ai-diagnostic-analyser` | Priority actions and the highest-leverage intervention from the consultant brief |
| `business-process-improvement` | AI or automation candidates after the eliminate, redesign or automate decision |
| `swimlane-flow` | Automation candidates marked on a process map |
| `ai-transformation-consulting` | Use cases from strategy work, and the risk tier and stage-gate rules |
| `gps-ai-strategy-roadmap-generator` | A request to rank use cases before the roadmap is written |
| Workshops, interviews, Role Intelligence reports | Raw ideas and role-specific candidates |

**Sends to:**

| Need | Skill |
|---|---|
| Business case for the top one to three pilots (Rapid Estimate or full case) | `roi-business-case-builder` |
| The roadmap (the ranked package feeds its opportunity map and horizons) | `gps-ai-strategy-roadmap-generator` |
| The client's internal pilot proposal or use case canvas | `ai-transformation-consulting` |
| A GPS-AI engagement to deliver the pilots (Options A, B, C) | `proposal-generator` |
| A board deck | `presentation-architect` |
| Charts | the built-in `dataviz` skill |
| Brand check before a client sees it | `gps-ai-brand-qa` |

## Anti-patterns

- Technology-first framing ("let's use a chatbot for...") instead of the problem.
- Scoring without the client's business context.
- Ignoring governance and risk.
- More than three Phase 1 pilots.
- Generic recommendations that could fit any client.

## Quick reference

- GPS-AI principles: problems first, platforms second; build literacy before capability; "Strategy over shopping lists."
- Stage-gates: Gate 1 (approval to pilot), Gate 2 (pivot or persevere, at day 90), Gate 3 (approval to scale).

## Reference files

| File | Read when |
|---|---|
| `references/scoring-criteria.md` | Scoring: rubric for each criterion, probes, two worked examples |
| `references/quadrant-logic.md` | Calculating and mapping: formulas, boundaries, overrides, package layout, worked example |
| `references/sequencing-heuristics.md` | Sequencing: dependencies, phases, tiebreakers, anti-patterns |
| `assets/examples/manufacturing-prioritization.md` | A full illustrative package for seven use cases |

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > ai-use-case-prioritizer
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): every worked example recalculated (Document Summarisation is Opportunistic, not a Priority Pilot); exact impact and feasibility formulas; ranking rule (quadrant, then total); placed at the end of ALIGN, phases on the roadmap's 90, 180 and 365 days; Sheets matrix by default with a score check before sequencing; unknowns scored 2, not 3; business case goes to roi-business-case-builder; receives-from and sends-to tables updated; four-quadrant grid named as an exception to the odd-numbers rule; British English; description rewritten with not-for lines
  - 1.0 (17 Feb 2026): original skill; no history recorded
