---
name: "geopolitical-crisis-navigator"
description: "Assesses how a geopolitical or economic shock affects one specific business: the questions its leaders should ask, from seven perspectives, out to third-order effects. Use for trade wars, tariffs, sanctions, political risk, global disruption, US-China tensions, Russia-Ukraine, Middle East instability, energy crises, geopolitical supply chain disruption, interest rates, currency, inflation, fiscal policy or recession; the business impact of a specific global event; 'what questions should we be asking', 'what if it escalates'; or a crisis assessment, quick take or board briefing. Not for AI adoption or governance (ai-transformation-consulting), go-to-market without an external shock (gtm-strategy-mastery), the leader's own hard call or turnaround decision (hard-things-leadership), stress-testing a choice between options (decision-council), general business risk registers with no external trigger (operations:risk-assessment), or personal finance or investment advice (not offered)."
---

# Geopolitical Crisis Navigator

Helps a business leader see how a global or economic shock reaches their own organisation, by generating the questions that will make their decisions better. It surfaces the second- and third-order effects most leaders miss. It asks questions; it does not give advice.

Deliver the mode asked for, at the scope asked. If a better approach exists, say so in one line and carry on as asked. Cover the substance without filler sections or repeated summaries.

## Voice

Direct and peer-level: name the risk plainly, match urgency to reality (not every crisis is existential), leave every point with something to investigate, and skip flattery and hedging. House voice and banned words are owned by `gps-ai-brand-qa`.

## Modes

| Mode | Use when | Output |
|---|---|---|
| **Quick take** | "Quick take", "just the top questions", little time or little context | Short dated context brief; questions (3 macro, then the top 5 priority); at least one tension alert |
| **Full assessment** (default when unclear) | Business context plus a crisis, "full analysis" or "what if it escalates" | The full output structure below |
| **Board briefing** | "Board paper", "board briefing", "executive summary" | Executive summary, macro conditions table, prioritised risk table, tension alerts, then the priority questions |

A workshop or team exercise built on an assessment goes to `gps-ai-workshop-developer`.

## Step 1: Collect business context

Conversational and quick. If the request already gives context, acknowledge it and fill only the gaps. Start simple and add depth only where the context needs it.

- **Always:** industry; size (revenue range and employee count); stage; which crisis concerns them most; how urgent it is.
- **If they import, export or operate in several countries:** key regions and the biggest international dependency.
- **Above about $3M revenue** (feeds the macro section): is the business debt-financed, and is the debt variable or fixed rate? Do they invoice or pay in foreign currencies, and which?
- **Useful if offered:** company name, the products or services most exposed, known supply chain dependencies.

If key context is missing and the person cannot give it, run a Quick take on what is available and list the assumptions made.

## Step 2: Check the crisis is current

Before writing questions, run 1 to 3 web searches: the crisis plus "business impact" and the current month and year; the crisis plus the client's industry; and any new sanctions, trade actions, regulatory changes or central bank signals in the last 90 days. Build the crisis picture from these results, not from memory, and date it ("Context as at 12 October 2026").

If search is unavailable, say the context is from background knowledge only, undated and unverified, and ask Andrew to confirm the current facts before anything goes to a client.

Typical crises: US-China tensions and trade war; Russia-Ukraine; Middle East instability; global trade and tariff shifts; energy price volatility; climate-related disruption; cyber and digital threats; AI disruption and workforce displacement (as an external market shock; the organisation's own AI adoption or workforce plan goes to `ai-transformation-consulting`, and AI Workforce Planner work to the awp- skills, starting with `awp-build-brief`); global slowdown or recession. Anything else: build the picture from the search.

## Step 3: Generate the questions

Generate the questions fresh from the seven perspectives, the client's context and the search results. Use only the perspectives that genuinely apply to this crisis and this business.

| Tag | Perspective | Covers |
|---|---|---|
| GS | Geopolitical Strategist | Power dynamics, alliances, scenario framing, how governments are likely to respond |
| CRO | Chief Risk Officer | Enterprise risk, business continuity, concentration risk, resilience |
| SCO | Supply Chain and Operations | Procurement, logistics, supplier tiers, chokepoints, digital supply chain |
| CFO | CFO / Financial Risk | Cash flow, pricing power, capital access; and the macro environment: interest rates, the AUD, inflation, fiscal policy, capital markets |
| CPO | Chief People Officer | Workforce, talent, immigration, succession, cyber skills |
| MCS | Market and Customer Strategist | Demand shifts, competitive position, opportunities |
| RCC | Regulatory and Compliance | Sanctions, export controls, data sovereignty, ESG, sector rules |

Rules:
- **Macro section first:** 3 or 5 questions from the CFO perspective on interest rates, the AUD, inflation, fiscal policy and capital markets, numbered M.1, M.2 and so on. They sit outside the priority count and the balance rule.
- **Priority questions in three tiers:** first-order (7 or 9), second-order (5 or 7), third-order (3 or 5). For second and third order, follow each effect onward: what does it cause next for customers, suppliers, competitors, regulators, lenders and staff?
- **Balance:** no single perspective supplies more than 30% of the priority questions.
- **Opportunities as well as threats:** at least two priority questions look for an opportunity.
- **Australia:** at least one question specific to Australia, tagged [AU].
- **Cut** any question that would fit any business in any crisis, or that the leader could neither act on nor investigate.

## Step 4: Surface tensions

Find where two perspectives pull against each other (for example the CFO signalling capital caution while the Market and Customer Strategist sees a window that needs investment now). Include at least one:

> **Tension alert:** Your [domain A] and [domain B] will disagree on this. [The tension.] The tension is where the real decision lives.

## Step 5: Deliver

Full assessment structure:
1. **Crisis context brief**, at most 150 words, plain language, dated, from the Geopolitical Strategist perspective.
2. **Macro environment:** the 3 or 5 M questions, each with a one-line "why it matters".
3. **Priority questions**, numbered in order of importance. Each has the question in bold, one sentence on why it matters for this business, its perspective tag, its order (1st, 2nd or 3rd) and [AU] where it applies.
4. **Tension alerts.**
5. **If it escalates or eases:** a short section on how the picture shifts in each direction, which questions move up the list and which macro conditions change.
6. **Crisis response checklist:** 5 actions for the next 7 days, sized to the business's size and stage.
7. **Next steps:** for a GPS-AI engagement, scope and price through `proposal-generator`, with contact details and call-to-action wording from `gps-ai-contact-and-cta-standards`. Do not write offers or prices here.

Keep every count in client output odd (question tiers, lists, sections); "at least one" is fine where a range would be even.

## Australian defaults

Unless the client is elsewhere (then adapt everything):
- AUD; the RBA cash rate and policy signals; regulators ASIC, APRA, ASD, ASIO, DFAT, FIRB and ACCC.
- Typical exposures: concentration of trade with China, AUKUS alliance exposure, long supply lines, sensitivity to variable-rate debt.
- Macro pattern: the AUD/USD moves with the commodity cycle and Chinese demand; households and businesses carry high variable-rate exposure; most business lending comes from the four major banks.

Do not cite think tanks or other institutions as authorities; ground claims in the dated search results.

## Output and checks

- Output is a Docs document by default, Board briefing included, unless Andrew names a file format. Slides only when asked, through `presentation-architect`.
- Before client delivery: dated figures and claims through `gps-ai-content-verifier`, then `gps-ai-brand-qa`.
- Done means: the chosen mode's sections are present, the context is dated, the counts are odd, the questions are specific to this business, and the output is in a Docs document.

## Hand-offs

| Request | Skill |
|---|---|
| Workshop or team exercise | `gps-ai-workshop-developer` |
| Interactive web version | `netlify-diagnostic-app-builder` (build) with `gps-ai-landing-page-copy-specialist` (copy), or `gps-ai-prototype-builder` |
| Presentation or board slides | `presentation-architect` |
| LinkedIn post | `thought-leadership-writer`, then `linkedin-content-optimizer` |
| Email sequence | `email-sequence-builder` |
| Infographic of the key risks | `infographic-ideation` |
| Map the stakeholder perspectives | `stakeholder-empathy-mapping` |
| Think it through more rigorously | `critical-thinking-mastery` |
| Effect on the AI strategy | `ai-transformation-consulting` |
| Effect on go-to-market | `gtm-strategy-mastery` |
| The leader's own hard call or turnaround | `hard-things-leadership` |
| Choosing between response options | `decision-council` |
| Fact-checking dated figures | `gps-ai-content-verifier` |

## Skill record
- Version: 2.0 (12 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a Full assessment or Board briefing on a complex or fast-moving crisis
- Reviewed with: skill-optimiser v1.1 (Batch 18)
- Full history: Notion > Skills Register > geopolitical-crisis-navigator
- Recent changes (last 3):
  - 2.0 (12 Oct 2026): slim self-contained rewrite; political risk, global disruption and escalation triggers kept; odd part counts in every mode; pointers to ten missing reference files removed; seven perspectives (Macro Environment Analyst folded into CFO / Financial Risk); three modes (escalation folded into the Full assessment, workshops to gps-ai-workshop-developer); odd counts; hand-offs fixed and hard-things-leadership, decision-council and gps-ai-content-verifier added; Docs output and gps-ai-brand-qa before delivery; not-for lines added, ALWAYS removed
  - 1.0 (26 Mar 2026): created with eight personas, five modes and pointers to ten reference files (missing from the live skill and the vault by October 2026)