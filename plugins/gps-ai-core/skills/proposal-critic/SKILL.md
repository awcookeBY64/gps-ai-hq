---
name: proposal-critic
description: "Reads a finished GPS-AI proposal as the client will, or a tender or RFP response as the evaluation panel will, and stress-tests it before it goes out: reader profile, six checks (opening, objections, outcome language, evidence, structure, decision friction), pricing, tone, layout and follow-up audits, and the five fixes that matter most. Use when Andrew asks to review, critique or stress-test a proposal or tender response, or asks if it is ready to send, and as proposal-generator's step before gps-ai-brand-qa. Not for writing or pricing a proposal (use proposal-generator), stress-testing an argument or decision (critical-thinking-mastery, decision-council), a client's internal pilot proposal (ai-transformation-consulting) or brand checks (gps-ai-brand-qa)."
---

# GPS-AI Proposal Critic

Reads a finished GPS-AI proposal from the point of view of the person who will decide on it, and shows Andrew what to change before it is sent. It runs after `proposal-generator` builds the proposal and before `gps-ai-brand-qa`. Changes are made back in `proposal-generator`; this skill does not rebuild the file.

Deliver what was asked, at the scope asked. If a lighter or different check would serve better, say so in a line and carry on as asked. Stop when the evaluation is delivered.

**Not for:** general "stress-test this" or "what am I missing" about an argument, plan or decision (use `critical-thinking-mastery`, `decision-council` or `honest-thinking-partner`); a client's own internal pilot proposal (use `ai-transformation-consulting`); writing or pricing a proposal (use `proposal-generator`); brand and house-style checks (use `gps-ai-brand-qa`).

## Inputs

| Input | Needed? | Where it comes from | Used for |
|---|---|---|---|
| The proposal (file or text) | Required | `proposal-generator` or Andrew | Everything |
| Target option and decoy mechanism | Ask if not supplied | `proposal-generator` internal brief, Phase 2C | Pricing audit |
| Approved fixed fees per option | Ask if not supplied | The approval table at `proposal-generator`'s Stop | Fixed-fee and pricing checks |
| The eleven-section structure and Options A to C | Assumed for GPS-AI proposals | `proposal-generator` | Structure checks (Dimension 5) |
| A strategy kernel (diagnosis, guiding policy, coherent actions) | Optional | `good-strategy-diagnosis` | Dimension 2 kernel check |
| An offer stack (value equation, guarantee, bonuses) | Optional | `hormozi-growth-system` OFFER mode | Pricing and decision-friction audits |
| A diagnostic consultant brief or meeting action pack | Optional | `gps-ai-diagnostic-analyser` (A2), `meeting-intelligence` | Reader profile, objections, client's own words |
| The tender documents (criteria, weights, word limits, mandatory items, compliance matrix) | Required for the tender lens | The tender pack, `proposal-generator` tender step | Tender lens |

Ask for missing inputs in one short question. If they are still unavailable, carry on and mark the affected findings as provisional.

## Pricing rule

The critic never proposes new prices. Fees are set in `proposal-generator` and approved by Andrew at its Stop. If a fee, a gap between options or a range looks wrong, flag it with the reason and leave the decision to Andrew; any change goes back through that approval step. Check that the commitment block shows one fixed fee per option, marked "excl. GST", matching the approved fees; ranges may appear only in the body, where Andrew approved them.

## How to run it

1. **Read the whole proposal** before anything else, including asking questions.
2. **Build the reader profile** (`references/reader-profile.md`). For a tender, the reader is the evaluation panel.
3. **Ask only what changes the analysis:** up to three questions, one at a time, starting with any missing inputs above. If the proposal and context are enough, begin.
4. **Evaluate the six dimensions** (`references/six-dimensions.md`).
5. **Run the supplementary audits** (`references/supplementary-audits.md`): pricing psychology, tone and credentials, visual hierarchy, follow-up enablement.
6. **Synthesise:** report every finding, ranked by its effect on the reader's likelihood to proceed, then pick the top five improvements.
7. **Hand back:** Andrew picks which changes to apply; `proposal-generator` makes them; `gps-ai-brand-qa` runs last on the final file. Any statistic, case, regulation or client result in the proposal goes to `gps-ai-content-verifier`.

The test behind every finding: after reading, does the reader think "This is exactly what I need, I know what I am buying, I trust this partner to deliver it, and I want to go ahead"?

## Tender lens

Use for a tender, RFP or EOI response. The reader is the evaluation panel, scoring against published criteria, often with no chance to ask questions.

- Score each answer against its published criterion and weight: does it answer the question asked, in the order asked, with evidence the panel can score?
- Evidence: specific, verifiable examples and named people, not general claims. Never suggest invented cases; use "[real anonymised client story]" placeholders and `gps-ai-content-verifier`.
- Word and page limits: flag every answer over its limit.
- Mandatory items: check each against the compliance matrix and list anything missing or non-compliant first, because a missing mandatory item can disqualify the response.
- Pricing: check the response uses the tender's own pricing schedule and the fees Andrew approved; flag, never reprice.
- Skip what the tender's forms replace: the commitment block (Dimension 6), the three-option design, Audit 1 (pricing psychology) and Audit 4 (follow-up). Dimensions 1 to 5 still apply where the format allows (for example, an executive summary only if one is permitted).

`proposal-generator`'s tender check calls this lens the same way it calls the critic for proposals.

## Output

In the chat, or as a Docs document if Andrew asks. Lead with the top five, then the detail, so the most useful part is read first:

```
TOP 5 IMPROVEMENTS
  [ranked; each with the specific action and example copy]

READER PROFILE SUMMARY
  [four to six lines: who this is for and what they need]

DIMENSION 1 - EXECUTIVE SUMMARY AND OPENING IMPACT
DIMENSION 2 - AUDIENCE RESONANCE AND OBJECTIONS
DIMENSION 3 - BENEFITS, OUTCOMES AND VALUE LANGUAGE
DIMENSION 4 - COMMERCIAL CREDIBILITY AND EVIDENCE
DIMENSION 5 - STRUCTURE, FLOW AND CONCISENESS
DIMENSION 6 - DECISION FACILITATION AND FRICTION REMOVAL
  [each: finding, reader impact, action, example copy]

SUPPLEMENTARY AUDITS
  [pricing (flags only), tone, visual hierarchy, follow-up]

NEXT STEP
  [Andrew chooses changes; proposal-generator applies them; gps-ai-brand-qa last]
```

For a tender, replace the dimension headings with one section per evaluation criterion, preceded by a mandatory-items check.

Standards:
- Every finding: issue, reader impact, action and, for each language change that matters, example rewritten copy.
- Be specific to this proposal and this reader; evaluate sections rather than summarise them.
- Keep it tight: no filler sections, no repeated summaries. Give example copy for the changes that matter, not for every sentence.
- The "What you will achieve" list has 3, 5 or 7 items.
- British English, hyphens not dashes, and GPS-AI house rules (owned by `gps-ai-brand-qa`) in all suggested copy.

## Reference files

| File | Read at |
|---|---|
| `references/reader-profile.md` | Step 2 |
| `references/six-dimensions.md` | Step 4 |
| `references/supplementary-audits.md` | Step 5 |
| `references/industrial-manufacturer-worked-example.md` | Any time, as the quality bar for a full evaluation (anonymised, March 2026) |

## Skill record
- Version: 2.1 (19 December 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for long proposals and tenders
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > proposal-critic
- Recent changes (last 3):
  - 2.1 (19 Dec 2026): inputs table names the hormozi-growth-system offer stack (portfolio review, two-way hand-offs)
  - 2.0 (11 Oct 2026): inputs table (target option, decoy, approved fees, strategy kernel); pricing rule (flag, never reprice); fixed-fee and 3, 5 or 7 outcomes checks; tender lens; audits run before the synthesis; top five first; hand-back to proposal-generator and gps-ai-brand-qa; claims to gps-ai-content-verifier; worked example anonymised with a fixed fee and renamed; narrower triggers with not-for lines; identity block removed; British English and hyphens
  - 1.0 (30 Mar 2026): six-dimension evaluation, reader profile, four supplementary audits and a worked example