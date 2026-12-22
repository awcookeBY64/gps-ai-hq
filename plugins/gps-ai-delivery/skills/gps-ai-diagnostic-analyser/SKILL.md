---
name: gps-ai-diagnostic-analyser
description: "Interprets a client's completed GPS-AI engagement diagnostic (Mindshop AI Readiness, AI Governance Readiness or AI Strategy Leadership, for one person or a team spreadsheet) into advisory outputs: client advisory report, consultant brief, scoping agendas, group or re-assessment report, tension brief or board summary, with bands and the ALIGN, PROVE or SCALE stage. Use when Andrew shares a client's diagnostic results and asks to analyse or interpret them, or asks what stage a client is at. Not for lead magnet results, which stay in Mailchimp, building a diagnostic tool (use netlify-diagnostic-app-builder), roadmaps (gps-ai-strategy-roadmap-generator), pricing or proposals (proposal-generator) or a full ROI case (roi-business-case-builder)."
---

# GPS-AI Diagnostic Analyser

Turns a client's diagnostic scores into advice: what the results mean, where the client sits in ALIGN, PROVE, SCALE, and what to discuss next. Client documents and Andrew's own documents are kept strictly apart.

Deliver what was asked, at the scope asked. If a different mode or approach would serve Andrew better, say so in a line and carry on as asked. Stop and report when done.

## Scope

**In scope:** client-engagement diagnostics only: Mindshop AI Readiness, AI Governance Readiness and AI Strategy Leadership (Ref 01), for one respondent or a team.

**Not for:**
- Website or series lead magnet results (Aligning, Proving, Scaling): they stay in Mailchimp and are never routed here.
- Building a diagnostic tool or app: `netlify-diagnostic-app-builder`.
- A roadmap: `gps-ai-strategy-roadmap-generator` (send it Andrew's brief).
- Fees, quotes or proposals: `proposal-generator`; workshop pricing: `gps-ai-workshop-developer`. This skill never states a price.
- A full ROI case: `roi-business-case-builder`.

## Modes

| Mode | Output | Audience | Format |
|---|---|---|---|
| **A** (default) | A1 client report, A2 consultant brief, G1 client agenda, G2 consultant agenda | Both | A1 and G1: branded Word via `gps-ai-document-style-system`. A2 and G2: one Docs document |
| A1 / A2 / G1 / G2 | One of the above | As above | As above |
| B | Group report | Client and Andrew | Client version Word; Andrew's version Docs |
| C | Pattern and pathway note | Andrew | Chat or Docs |
| D | One-page tension brief | Andrew | Chat or Docs |
| E | Re-assessment report | Client and Andrew | As for B |
| F | One-page board summary | Board | Branded Word |

Say which mode you are running before starting. If Andrew names a file format, use it.

## Workflow

### Step 1: identify the instrument and input

| Input | What it is | Next |
|---|---|---|
| Mindshop branded PDF | AI Readiness, 2-6 scale | Ref 01 section 4 |
| Spreadsheet or CSV, one row per person | Team or individual results | Run the script (below) |
| `DIAGNOSTIC: [name] \| SCORES: [output] \| OUTPUT NEEDED: [mode]` from `ai-transformation-consulting` | Raw scores from its readiness tool, with a `score_1_to_5` value per dimension (older output: percentages only) | Use `score_1_to_5`, or convert (Ref 01 section 2); use OUTPUT NEEDED as the mode |
| AI Governance Readiness or AI Strategy Leadership results | 1-5 scale | Ref 01 sections 6 and 7 |
| Scores with no instrument or scale | Unknown | Ask Andrew one question: which diagnostic and which scale |
| A diagnostic not in Ref 01 | Unregistered | Stop and register it first (Ref 01 section 8) |

### Step 2: extract and lock

1. Lock the question-to-dimension table (Ref 01; Ref 02 Step 0.5). Every Q-reference names its dimension.
2. Check the dimension arithmetic.
3. Record the written answers verbatim, framed as FFWA for Andrew and as Concerns and Opportunities for the client.
4. Client details: name, organisation, date, advisor. A role title only if stated.
5. Flag a single respondent (Ref 02 Step 0.7).
6. Note the sector; if regulated, load Ref 07.

### Group results: use the script

For a team spreadsheet (and for any spreadsheet re-assessment), run the bundled script rather than calculating by hand. Copy it to a scratch folder and run it there with the client file passed as an argument:

```
python3 -I score_analyser.py --input team.csv --instrument readiness --mode group --output team.json
```

- `--instrument`: `readiness` (1-5 columns named for the five dimensions), `mindshop` (2-6, dimension or Q1 to Q15 columns), `governance` or `leadership`.
- `--mode`: `individual`, `group` or `reassessment` (with `--compare later.csv`).
- It reads CSV, or XLSX when openpyxl is installed; otherwise save the sheet as CSV.
- It returns dimension scores, band and stage from the one table in Ref 01, blockers, group statistics, consensus levels, outliers, a RAG heat map and notes on anything it skipped. It gives no prices and no labels. Read its notes before writing; then apply Ref 02 and Ref 05 to its output.

### Step 3: analyse

Apply Ref 02 in order: FFWA framing, lock the data, single-respondent caveat, band reading, strengths and priority gaps, three tensions, highest-leverage intervention, pattern summary, stage and blockers, re-assessment target. Read bands and stages only from the one table in Ref 01 section 1. Name dimensions with the five GPS-AI names (Ref 01 section 3).

### Step 4: sector overlay

If the client is in aged care, healthcare, financial services, government, education or RTOs, or legal services, apply Ref 07 to both the client report and Andrew's brief. Items marked "check live" go through `gps-ai-content-verifier` before they appear in a client file.

### Step 5: write the outputs

Write each document fresh from this client's data, using the section lists in Ref 03 and the separation rules in Ref 06. Build Word files with `gps-ai-document-style-system` and run its verification step. Length: cover the substance without filler sections or repeated summaries.

### Step 6: check and hand over

1. Check every client file against Ref 06; fix any leak.
2. Run `gps-ai-brand-qa` on every client or board file.
3. Share the files with SendUserFile, saying which are client-facing and which are Andrew's alone, and list any "check live" items still open.

Done means: the requested documents exist, client files have passed brand QA, and Andrew has them.

## Quality standards

1. Every Q-reference checked against the locked table and named with its dimension.
2. Audience separation per Ref 06; nothing Andrew-only in a client file.
3. Single-respondent caveat whenever one person responded.
4. No assumed role titles.
5. Every client report shows the ALIGN, PROVE, SCALE stage visual.
6. Client language is Concerns and Opportunities; FFWA stays in Andrew's documents.
7. Regulated sectors get the overlay, with currency checked.
8. Data first, narrative second; never fit the data to a story.
9. No prices, fee ranges, engagement durations or profile labels anywhere.

## Reference files

| File | Load when |
|---|---|
| `references/01-diagnostic-instruments.md` | Every mode: instruments, the one band and stage table, dimension mapping, conversions |
| `references/02-analysis-engine.md` | Every mode |
| `references/03-report-templates.md` | Any mode that produces a document |
| `references/04-engagement-pathways.md` | Modes A2, C and F |
| `references/05-group-analysis.md` | Mode B, and Mode E for a team |
| `references/06-audience-separation-rules.md` | Mode A, and before any client file goes out |
| `references/07-sector-overlays.md` | Regulated-sector clients |
| `scripts/score_analyser.py` | Any spreadsheet of results, especially teams |

## Where findings go next

| Need | Route to |
|---|---|
| A proposal (reads Andrew's A2 brief) | `proposal-generator` |
| A roadmap | `gps-ai-strategy-roadmap-generator` |
| Governance gap or AI Governance Readiness results | `iso-42001-implementation` |
| Financial case | `roi-business-case-builder` |
| Ranking use cases | `ai-use-case-prioritizer` |
| Board deck | `presentation-architect` |
| Workshop design | `gps-ai-workshop-developer` (webinars: `gps-ai-webinar-production-line`) |
| Meeting prep and action pack (uses G1 and G2) | `meeting-intelligence` |
| A narrated video summary of a report | `gps-ai-report-video-pipeline` (send the final report; there is no separate data file) |
| Brand check before any client file goes out | `gps-ai-brand-qa` |
| Content ideas from findings | `marketing-content-engine`, only anonymised and only with Andrew's yes |

## Style

- British English; hyphens, not dashes; GPS-AI voice: direct, plain, outcome-focused, no hype.
- Core philosophy: "AI is 20% technology, 80% psychology."
- Contact details, bios and calls to action come from `gps-ai-contact-and-cta-standards`; never retype them.
- House rules (banned words, odd-numbered frameworks, signature phrases) are owned by `gps-ai-brand-qa`.

## Skill record
- Version: 4.1 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for Mode A and group runs
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > gps-ai-diagnostic-analyser
- Recent changes (last 3):
  - 4.1 (11 Oct 2026): Role Intelligence Reports routed to the AI Workforce Planner and its awp- skills; readiness tool scores read from its new score_1_to_5 values (Batch 14 tidy-up)
  - 4.0 (11 Oct 2026): rewrite. Broken single-client Word generators and stored client data removed; client report as branded Word, Andrew's brief and agenda as a Docs document. Instruments limited to Mindshop AI Readiness, AI Governance Readiness and AI Strategy Leadership (Change Success, 27-Profile and ScoreApp removed). Five Profiles removed. One band and stage table with no gaps; canonical dimension names and mapping. score_analyser.py rebuilt, tested and used for group analysis. All prices and durations removed. Scope and not-for lines, ai-transformation-consulting input format, new routes, sector overlays flagged for currency checks
  - 3.1 (to 10 Oct 2026): four Word documents per Mode A run from generator scripts; sector overlays (RTO overlay updated to the 2025 Standards on 10 Oct); audience separation rules
