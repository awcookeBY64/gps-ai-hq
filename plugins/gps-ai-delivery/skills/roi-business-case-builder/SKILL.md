---
name: "roi-business-case-builder"
description: "Builds board-ready ROI business cases for a GPS-AI client's AI investment (PROVE stage): a three-scenario model, full cost of ownership, benefit phasing, a sourced assumption register and the board questions to expect. Modes: Full Business Case, Executive One-Pager, CFO Brief, 3-Year ROI Narrative, Rapid Estimate. Use when Andrew asks for a business case, ROI, payback, NPV, a CFO brief or 'is this AI worth it' for a client. For client AI investment cases use this, not sales:close-plan. Not for ranking use cases (ai-use-case-prioritizer, run first), whether to invest at all or which option to choose (decision-council), AI strategy (ai-transformation-consulting) or the roadmap (gps-ai-strategy-roadmap-generator)."
---

# ROI Business Case Builder

Builds the financial case a GPS-AI client's board needs before approving an AI investment, in the PROVE stage of ALIGN, PROVE, SCALE. The case has to survive a sceptical CFO and a board that has seen technology overpromised, so it is assumption-explicit, models three scenarios and shows its working. AI investment is 20% technology and 80% psychology: the model earns the right to be believed, and the narrative wins the approval.

Scope: build the case asked for, in the mode asked for. If a better approach exists (for example the use cases have not been ranked yet), say so in a line and carry on unless Andrew stops you. Stop and hand back when done. Ask Andrew any question one at a time.

Length: as long as the mode needs and no longer. No filler sections, no repeated summaries. Write for the director who skims it before the meeting.

How to write: state assumptions openly; do not inflate projections to please the client; match the depth of analysis to the size of the investment; name weak numbers and optimism bias before a CFO does. Never invent a number, a source, a client fact or a result.

## Modes

If the mode is unclear, ask one question or default to Full Business Case.

| Mode | Typical request | Template |
|---|---|---|
| **Full Business Case** | "Build a business case", "board approval", any substantial investment | `references/output-templates.md` Template 1 |
| **Executive One-Pager** | "One page", "exec summary", "keep it short" | Template 2 |
| **CFO Brief** | "For the CFO", "numbers only", "payback", "NPV", "IRR" | Template 3 |
| **3-Year ROI Narrative** | "Tell the story year by year", "3-year model" | Template 4 |
| **Rapid Estimate** | "Quick numbers", "ballpark", "is this worth pursuing" | Template 5 (in chat) |

## Step 1 - Intake

Take what the conversation already holds, then ask only for what is missing, one question at a time.

Required:
- The AI use case or initiative, and what it changes for whom.
- Sector and size (turnover and headcount).
- The primary goal: cost reduction, revenue growth, risk reduction or capability building.
- The decision to be made and who makes it (board, CFO or CEO).
- The horizon: pilot only, 12 months or 3 years.
- The client's hurdle rate (required rate of return) or cost of capital. See Step 4.

Ask if relevant:
- Baseline data the client holds (current cost, time, volumes, error rates, revenue figures). If there is none, use the Zero-Data Protocol below.
- Whether the use cases have been ranked. If not, suggest `ai-use-case-prioritizer` first; a Rapid Estimate on its top one to three is the usual next step.
- Headcount affected, existing technology costs this replaces, any budget already in mind.
- For investments over $100K or a board decision: a strategy roadmap (`gps-ai-strategy-roadmap-generator`), governance obligations (`iso-42001-implementation`) and the organisation's risk appetite.

If the client has a GPS-AI diagnostic interpreted by `gps-ai-diagnostic-analyser`, take from it:
- **Stage (ALIGN, PROVE or SCALE)** from the analyser's band table. A client still in ALIGN with critical gaps gets a Rapid Estimate or a pilot ROI model, not a 3-year Full Business Case.
- **The highest-priority tension**, which anchors the cost-of-inaction story, in the client's own diagnostic language.
- **The highest-leverage intervention**, which becomes the primary use case for the model.
- **The engagement pathway**, which scopes the cost model.

## Step 2 - Zero-Data Protocol

When the client has no internal data, do not invent numbers:
1. Say so plainly: the model will use benchmarks with explicit confidence ratings until the client's own figures replace them.
2. Take benchmarks from `references/assumption-library.md`. They are LOW confidence until a named, dated source has been found and checked (Step 5).
3. Give every LOW assumption a validation action the client can take to replace it with their own number.
4. Build the conservative case first. A case that survives its conservative scenario is credible.

## Step 3 - Costs and benefits

- **Costs:** full cost of ownership across the seven categories in `references/cost-taxonomy.md` (licensing, implementation, change management, training, internal resource, ongoing operations, contingency), and check the hidden cost catalogue. A case built on licensing alone fails when the real bill arrives.
- **Benefits:** financial and non-financial, from `references/benefit-taxonomy.md`. Time saved is redeployed time, not removed roles, unless the client has a confirmed workforce plan.
- **Labour savings** use productive weeks, not 52 (formula in `references/benefit-taxonomy.md`).

## Step 4 - The financial model

Method and formulas are in `references/financial-models.md`. In short:
- **Three scenarios, always:** Conservative (60% of base benefits, costs at 120%), Base, Optimistic (130% of base benefits, costs at 90%).
- **Benefit phasing:** Year 1 at 35% of the full annual benefit, Year 2 at 85%, Year 3 at 105%. Adjust with a stated reason. Say why the phasing is there: it is a credibility signal.
- **Metrics for every scenario:** 3-year cost of ownership, annual benefit by year, net benefit, payback in months, 3-year ROI %, 3-year NPV, IRR (over $250K or multi-year commitments), and risk-adjusted ROI and NPV.
- **Discount rate:** use the client's hurdle rate. If they have none, use 10% and show NPV at 8% and 12% alongside as a sensitivity, and say which was used.
- **Non-financial KPIs** sit beside the financial metrics: time recovered, quality (errors and rework), customer experience, employee experience and risk reduction, plus the strategic options the initiative creates.

## Step 5 - Assumption register and confidence

Every figure in the model appears in the register:

| Assumption | Value used | Source (named, dated) | Confidence | Validation action |
|---|---|---|---|---|

Confidence ratings, used the same way in every file of this skill:
- **HIGH:** the client's own data (payroll, volumes, time records, error logs) or a written quote or contract for this client.
- **MEDIUM:** a named, dated external source (publisher, title, year) that fits the client's sector and size and has passed `gps-ai-content-verifier`.
- **LOW:** everything else: estimates, rules of thumb, ranges without a named and dated source. Write "[source needed]" in the source column and give a validation action. LOW figures must be validated or clearly flagged before board submission.

Australian rates and thresholds (payroll tax, workers compensation, tax incentives, depreciation, exchange rates) are checked live each time; record the figure, the source and the date checked in the register. See `references/australian-context.md`.

## Step 6 - Fact-check, then Andrew approves

Before any board document (Full Business Case, Executive One-Pager, CFO Brief, 3-Year ROI Narrative):
1. Send every benchmark and external figure in the register to `gps-ai-content-verifier` in OWN-CLAIMS mode. It hands dated figures on to `citation-currency-checker`. Figures it cannot confirm stay LOW with "[source needed]".
2. Show Andrew the assumption register (with the verifier's results), the scenario settings, the phasing and the discount rate, and wait for his approval or changes. The figures go in front of a board, so Andrew signs them off, not this skill.

A Rapid Estimate skips the gate but still lists its assumptions and says it is not a business case.

## Step 7 - Credibility check and board question rehearsal

**Credibility index.** Score the case against seven markers and report the score:
1. All assumptions explicit and sourced (or flagged "[source needed]").
2. Three scenarios modelled.
3. Costs complete (full cost of ownership, not just licensing).
4. Benefit phasing reflects a realistic adoption curve.
5. Non-financial KPIs included.
6. Payback stated and within the acceptance rule in `references/financial-models.md`, or the strategic reason it is longer is given.
7. At least one downside scenario named and addressed.

7/7 = board-ready. 5-6/7 = CFO-ready with caveats. Below 5 = strengthen before submission.

**Stress test with seven characters.** For a Full Business Case or CFO Brief, run the case past all seven characters in `references/personas.md`: CFO (Financial Rigour), CEO (Strategic Clarity), COO (Operational Realism), CHRO (People Impact), CRO (Risk and Governance), Board Narrator and Change Realist. For each, draft the two or three challenges they would raise and answer each from the case. Any challenge the case cannot answer is a gap: fix it before submission. Include the three strongest challenges and answers as the Pre-Submission Stress Test. For a Rapid Estimate, use only the CFO and Change Realist.

This rehearses questions on a case already chosen. Whether to invest at all, or which of several options to back, goes to `decision-council` before this skill. Auditing the logic of the case's argument goes to `critical-thinking-mastery`.

## Step 8 - Build the output

Templates are in `references/output-templates.md`. Every board document includes a three-sentence executive summary (context, recommendation, expected return), the three-scenario summary, the assumption register, the non-financial KPI table, the Pre-Submission Stress Test and the decision requested.

Formats, unless Andrew names another:
- **The model:** a Sheets artifact with live formulas (scenarios, phasing, NPV at the chosen rate and the sensitivity rates, sensitivity table), so figures can be changed in the room.
- **The case:** a Docs document.
- **Branded Word:** only when Andrew asks or the branded file is the point, built with `gps-ai-document-style-system`.
- **Rapid Estimate:** in chat.
- Charts with the built-in `dataviz` skill; slides with `presentation-architect`.

Contact details, "prepared by" lines and calls to action come from `gps-ai-contact-and-cta-standards`; never retype them. Any GPS-AI fee belongs in a proposal from `proposal-generator`, with Andrew's approval; no case or estimate from this skill quotes one.

## Step 9 - Brand check and hand back

Run `gps-ai-brand-qa` last on every client-facing output and fix every auto-fail. Hand back the Sheets model and the document with one line on the recommendation, the credibility score and the critical assumption to validate.

## Anti-patterns

Check every output for these nine failures:
1. **Vanity metric ROI:** global "potential value" figures applied to this organisation.
2. **Day-one full benefit:** no ramp-up or adoption lag.
3. **Licensing-only costs:** change, integration, training and governance left out.
4. **Single-scenario optimism:** only the best case shown.
5. **Headcount displacement overclaim:** role reductions that change, industrial relations or culture will prevent.
6. **Silent assumptions:** benchmarks used without being declared.
7. **Correlation as causation:** unrelated improvements credited to the AI initiative.
8. **Ignored adoption risk:** 100% adoption treated as given.
9. **Non-financial omission:** strategic, cultural and risk factors left out.

## 3-Year ROI Narrative arc

- **Year 1 - Establish:** investment-heavy, returns building. Frame as managed-risk learning. Highlight adoption, early wins and what was learned.
- **Year 2 - Embed:** benefits accelerating as use becomes normal. Highlight compounding efficiency and growing capability.
- **Year 3 - Extend:** full realisation, new use cases, capability others cannot quickly copy. Highlight the options this creates for the next initiative.

(These are deliberately not the GPS-AI stage names, so a client is never told it is "in PROVE" for the wrong reason.)

## Australian settings

- Currency AUD unless the client says otherwise; adapt everything for another country.
- Superannuation Guarantee: 12% of ordinary time earnings from 1 July 2025 (checked 11 October 2026). Include it in every loaded labour cost.
- Every other rate, threshold and incentive is checked live: see `references/australian-context.md`.
- Tax treatment, incentives and depreciation: flag for the client's accountant; the case uses pre-tax figures.
- Fair Work implications of redeploying staff: note them, do not advise.

## Hand-offs

| Need | Skill |
|---|---|
| Diagnostic results not yet interpreted | `gps-ai-diagnostic-analyser` (run first) |
| Use cases not yet ranked | `ai-use-case-prioritizer` (run first; it sends its top pilots here) |
| Whether to invest at all, or which option to choose | `decision-council` (before this skill) |
| A revenue model or growth audit that needs a full financial case | Arrives from `hormozi-growth-system` (its CALCULATE mode LTV and acquisition model, or an AUDIT): take its inputs as the starting figures; Hormozi's published benchmarks stay quoted as his and LOW until sourced |
| The roadmap the case sits in | `gps-ai-strategy-roadmap-generator` |
| Benchmarks and external figures checked | `gps-ai-content-verifier`, which passes dated figures to `citation-currency-checker` |
| Which laws apply to the initiative | `legislative-compliance-checker` |
| Governance cost (ISO/IEC 42001) | `iso-42001-implementation` |
| Audit the argument of the case | `critical-thinking-mastery` |
| Stakeholder resistance to the investment | `stakeholder-empathy-mapping` |
| A workshop to build the case with the client | `gps-ai-workshop-developer` |
| A deck from the case | `presentation-architect` |
| Charts | the built-in `dataviz` skill |
| Branded Word file | `gps-ai-document-style-system` |
| A narrated video summary of the case | `gps-ai-report-video-pipeline` (give it the Docs document and the Sheets model) |
| A GPS-AI proposal or fee | `proposal-generator` |
| Publish lessons as thought leadership | `thought-leadership-writer`, then `linkedin-content-optimizer` |
| Brand check before delivery | `gps-ai-brand-qa` (last) |

## Reference files

| File | Read when |
|---|---|
| `references/financial-models.md` | Every case: formulas, scenarios, phasing, discount rate, NPV, IRR, payback rule, sensitivity |
| `references/cost-taxonomy.md` | Every case: the seven cost categories, cost tiers, hidden costs |
| `references/benefit-taxonomy.md` | Every case: financial and non-financial benefits, quantification method, overclaims |
| `references/assumption-library.md` | When the client lacks data: LOW-confidence benchmarks and validation actions |
| `references/australian-context.md` | Australian clients (the default): what to check live and where, regulators by sector |
| `references/personas.md` | Full Business Case and CFO Brief: the seven stress-test characters |
| `references/output-templates.md` | Building the output: the five templates and format notes |

## Skill record
- Version: 2.1 (19 December 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a Full Business Case with the full stress test
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > roi-business-case-builder
- Recent changes (last 3):
  - 2.1 (19 Dec 2026): hand-offs say what arrives from hormozi-growth-system (portfolio review, two-way hand-offs)
  - 2.0 (11 Oct 2026): rewrite keeping the method; one HIGH, MEDIUM and LOW definition; "GPS-AI consulting experience", "pilot observations" and "benchmark" labels removed (figures LOW until sourced); benchmarks through gps-ai-content-verifier and Andrew's approval of the assumptions before any board document; discount rate is the client's hurdle rate, else 10% with NPV at 8% and 12%; superannuation 12%, other Australian settings checked live; Year 1 average and productive-weeks sums fixed; Sheets model and Docs document by default, branded Word on request; gps-ai-brand-qa last; no GPS-AI fee in the Rapid Estimate; seven stress-test characters kept, decision-council pointer added; narrative years renamed Establish, Embed, Extend; description rewritten with not-for lines
  - 1.0 (before review; no version recorded): original skill; on 11 Oct 2026 its chart hand-off moved to the built-in dataviz skill (Batch 13 companion edit)