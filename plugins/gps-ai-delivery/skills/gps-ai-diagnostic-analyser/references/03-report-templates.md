# Report Templates

Section lists for every output. Read the section for the mode you are producing. Every document is written fresh from this client's own data; there is no stored example client to copy from.

## Contents
- Formats and how each document is made
- Mode A1: client advisory report
- Mode A2: consultant brief
- Mode G1: client scoping agenda
- Mode G2: consultant scoping agenda
- Mode B: group report
- Mode C: pattern and pathway note
- Mode D: tension brief
- Mode E: re-assessment report
- Mode F: board summary
- Before anything goes out

## Formats and how each document is made

| Mode | Audience | Format |
|---|---|---|
| A1, G1, client version of B, E, F | Client or board | Branded Word file built with `gps-ai-document-style-system` (its components, page set-up and verification step) |
| A2 and G2 | Andrew only | One Docs document (Claude's Docs type): the brief, then the agenda; Word only if Andrew asks |
| C, D, Andrew's version of B | Andrew only | In the chat or a Docs document |

The ALIGN, PROVE, SCALE stage visual and the score tables are built with the style system's components. Charts follow the built-in `dataviz` skill. Contact details and the call to action come from `gps-ai-contact-and-cta-standards`; never retype them.

Length guidance: cover the substance without filler sections or repeated summaries. The page counts below are ceilings, not targets.

## Mode A1: client advisory report

**Audience:** the person who completed the diagnostic (and their organisation). **Purpose:** explain the results in plain language and set up the scoping conversation. **Length:** up to 12 pages.

| # | Section | Content |
|---|---|---|
| 1 | About this report | What was assessed; the single-respondent caveat second, if it applies |
| 2 | Your results at a glance | Score table with bands; plain-language reading |
| 3 | Understanding the scoring | The 1-5 scale and the five bands (convert other scales, Ref 01) |
| 4 | The GPS-AI method: ALIGN, PROVE, SCALE | Stage visual with the current stage highlighted; one line per stage |
| 5 | Where you sit today | Current stage; what needs to be true to move forward |
| 6 | Dimension by dimension | Strongest to weakest: what is working, what is at risk, what progress would look like |
| 7 | Your concerns and opportunities | Four-quadrant table from the written answers (translated from FFWA, Ref 06) |
| 8 | Patterns worth discussing | The three tensions as patterns, each ending "worth testing in conversation" |
| 9 | Priorities to consider | Themes with the benefit of addressing each, not specific actions |
| 10 | For our discussion | Conversation prompts by theme |
| 11 | Re-assessment and next steps | Target and timeframe; call to action per `gps-ai-contact-and-cta-standards` |

What must not appear is listed in Ref 06.

## Mode A2: consultant brief

**Audience:** Andrew only. **Purpose:** working document for the scoping meeting and the proposal. **Length:** up to 16 pages.

| # | Section | Content |
|---|---|---|
| 0 | Pre-meeting brief | Headline findings; what to lead with; risk flags; likely scope size in words (for example "single workshop" or "multi-month ALIGN engagement") |
| 1 | Diagnostic summary | Overall finding; pattern summary; stage; clinical override note; locked question, dimension and score table |
| 2 | Dimension analysis | Per dimension: question-level data, reading, consulting implication, the critical question to test |
| 3 | FFWA framing | FFWA table with how to use each element; opening framing statement |
| 4 | Clinical override | Which dimension, trigger, arithmetic, decision |
| 5 | Three diagnostic tensions | Pattern, implication, consulting leverage |
| 6 | Highest-leverage intervention | Factor, why, first action, expected unblock |
| 7 | Priority action recommendations | Priority, action, outcome, method, timeframe |
| 8 | Engagement pathway | From Ref 04: stage pathway, offers to discuss, client-specific adjustments, skill routing |
| 9 | Proposal scoping notes | Information still needed; scope size in words; likely objections and responses. No fees: pricing is set in `proposal-generator` |
| 10 | Re-assessment targets and next step | Targets; transition conditions; hand-off to `proposal-generator` |

`proposal-generator` reads this brief when Andrew asks for a proposal; it does not call this skill.

## Mode G1: client scoping agenda

**Audience:** the client, sent before the meeting. **Length:** 2 pages.

| Section | Content |
|---|---|
| Header | GPS-AI; AI Readiness Discussion (or the instrument name) |
| Meeting details | Prepared for, duration, attendees, format |
| About this meeting | Positioning paragraph; plainly "not a sales meeting" |
| What we will cover | Six time-blocked items (5, 10, 15, 10, 15, 5 minutes) with a line each |
| Before the meeting | Five reflection prompts (about 30 minutes) |
| What you will leave with | Three or five clear outcomes |
| A note on approach | Closing positioning, including "AI is 20% technology, 80% psychology" |
| Contact | Per `gps-ai-contact-and-cta-standards` |

## Mode G2: consultant scoping agenda

**Audience:** Andrew only. **Length:** up to 5 pages. The agenda blocks mirror G1 exactly so the meeting runs the same for both sides.

| Section | Content |
|---|---|
| Title block | Purpose, inputs, output, attendees |
| Meeting purpose | Internal framing |
| Agenda blocks | Each G1 block with purpose, discussion prompts and capture-for-proposal items |
| Things to watch for | Risk flags (tool-shopping, single-respondent assumption, sector framing) |
| Post-meeting actions | What Andrew does next, including `meeting-intelligence` for the action pack |

## Mode B: group report

Structure in Ref 05. Two versions: the client version (branded Word) and Andrew's version with the individual spotlight notes (Docs).

## Mode C: pattern and pathway note

**Audience:** Andrew. In the chat or a short Docs page: overall band and stage, pattern summary (Ref 02 Step 5), blockers, the Ref 04 pathway for that stage and the offers worth discussing.

## Mode D: tension brief

**Audience:** Andrew, before a meeting. **Length:** 1 page, in the chat or a Docs page.
- FFWA framing (three sentences)
- Dimension scores with bands, and a confidence flag
- Clinical override, if any
- Top 3 strengths and bottom 3 priority gaps
- Three tensions
- Highest-leverage intervention
- Stage, blockers and re-assessment target
- Recommended next step

## Mode E: re-assessment report

Compares two runs of the same instrument (for a team, use the script's re-assessment mode).
- Both dates
- Score table: before, after, change, band change
- Per-dimension trajectory: what moved, what did not, what changed unexpectedly
- Clinical override status (resolved, new or unchanged)
- Tensions resolved and new tensions
- Stage progress and remaining blockers
- Next re-assessment target

## Mode F: board summary

**Audience:** board or executive committee. **Length:** 1 page.
- Headline finding (one sentence)
- Current state (three bullets)
- Priority actions (three or five bullets)
- Decision or next step requested of the board

No fees, investment ranges or durations: if the board needs a cost, say a scoped proposal will follow from `proposal-generator` (consulting) or `gps-ai-workshop-developer` (workshops). For a fuller board deck, hand to `presentation-architect`.

## Before anything goes out

1. Check each document against the audience separation rules (Ref 06) and fix any leak.
2. For Word files, run the style system's verification step and look at every page.
3. Run `gps-ai-brand-qa` on every client or board file before Andrew sends it.
4. Share the files with Andrew (SendUserFile) and say which are client-facing and which are his alone.
