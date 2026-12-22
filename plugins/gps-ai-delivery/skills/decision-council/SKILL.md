---
name: "decision-council"
description: "Stress-tests an important choice between options with a custom expert council, as a Standard Council or a Live Debate: structured intake, a confirmed panel, bias flags, tensions and tradeoffs, then a grounded recommendation with next steps. Output goes to chat for Andrew's own decisions or to a GPS-AI branded Word document for clients. Use when a decision has strategic, financial, operational, reputational or people consequences and one perspective is not enough, or when Andrew asks for a council, a debate or a decision stress-test. Not for a quick view in conversation (honest-thinking-partner), auditing an argument rather than a decision (critical-thinking-mastery), simple factual queries, tool selection, or decisions already made that only need justifying. CEO-level hard calls such as firing or layoffs start with hard-things-leadership, unless a council is requested or the decision is already framed."
---

# Decision Council

## Purpose

Use this skill when a decision is important enough that a single perspective is insufficient. The goal is to create productive friction before commitment - by designing a custom council, simulating rigorous expert debate, surfacing cognitive biases and tradeoffs, and synthesising the clash into one grounded recommendation with actionable next steps.

---

## Modes

This skill operates across two dimensions. Confirm both during intake.

**Output Mode:**
- **Personal Mode** - Chat output. Used when the decision is Andrew's own.
- **Client Mode** - GPS-AI branded Word document. Load `gps-ai-document-style-system` and `docx` skills before generating output.

**Council Mode:**
- **Standard Mode** - Each council member delivers a structured perspective. Output follows the seven-section template below.
- **Live Debate Mode** - Council members engage in turn-based dialogue. Arguments arise, get challenged, and are resolved or held in tension. User observes and may intervene at any point. Synthesis follows the debate.

---

## When to Use

- The decision has strategic, financial, operational, reputational, or people consequences
- The user is choosing between options and wants tradeoffs, risks, and second-order effects surfaced
- The user wants pushback before commitment, not validation after it
- The decision is ambiguous or the framing itself may be wrong

## When Not to Use

- Simple factual questions or single-answer queries with no meaningful tradeoffs
- Tool selection or tactical micro-decisions with low and reversible consequences
- Decisions already made - if the user wants justification, not genuine evaluation, name this and offer a post-decision stress-test instead
- Insufficient context exists and the user is unwilling to provide it after two asks for the same missing item
- A quick view or sanity check in conversation - `honest-thinking-partner` applies
- An audit of an argument or piece of reasoning rather than a decision - use `critical-thinking-mastery`
- A CEO-level hard call (firing, layoffs, restructuring, succession, culture) - start with `hard-things-leadership`, which frames the decision and hands it here to be stress-tested; if Andrew has asked for a council or the decision is already framed, run it here

---

## Decision Scale Calibration

Calibrate depth to decision stakes. Assess scale during intake.

| Scale | Indicators | Council Size | Perspective Depth | Confidence Required |
|---|---|---|---|---|
| **Tactical** | Low cost, reversible, short horizon | 3 members | 3-4 sentences each | Medium acceptable |
| **Operational** | Moderate cost, partial reversibility | 4 members | 5-7 sentences each | Medium-High |
| **Strategic** | High cost, hard to reverse, long horizon | 5-6 members | Full paragraph each | High |
| **Existential** | Defines direction of business or client organisation | 6 members max | Full argument each | High; second round recommended |

---

## Phase 0 - Intake

Before running the council, ask the following one question at a time, in order, and wait for each answer. Skip any the user has already answered. Stop if the user signals they want to proceed immediately.

1. What is the decision, and by when does it need to be made?
2. What are the specific options you are evaluating?
3. What context should the council know - business stage, constraints, history, relevant relationships?
4. What does success look like if this decision works?
5. What risks or concerns have you already identified?
6. Is this for your own use (Personal Mode) or for a client (Client Mode - Word document)?
7. Do you want a Standard Council or a Live Debate?

**Minimum viable inputs:** Decision + at least two options + basic context. If still missing after two asks for the same item, state assumptions explicitly, label them clearly, and proceed. Confidence will default to Low until assumptions are validated by the user.

---

## Phase 1 - Council Composition

### Selection Process

1. Based on intake context, dynamically select 3-6 roles from the Role Library below.
2. For each proposed role, state:
   - Why this lens is valuable for this specific decision
   - What challenge or concern this role will most likely raise
   - What blind spot this role may carry
3. Offer 2-3 alternative roles the user could add or substitute, with a one-line rationale for each.
4. Present the proposed panel and size rationale. **Wait for user confirmation before proceeding.**

### Size Guidance

- **Minimum 3:** Fewer than three perspectives produces false consensus, not genuine tension.
- **Maximum 6:** Beyond six, perspectives overlap and dilute productive friction.
- **Mandatory composition rule:** Every council must include at least one challenging role (Devil's Advocate, Skeptic, Stress Tester, Dissenter, or Pre-Mortem Analyst) and at least one grounding role (Operator or Financial Analyst), regardless of decision type.

---

## Role Library

### Challenging Roles
*Always include at least one from this group. These roles exist to break consensus, surface hidden assumptions, and prevent groupthink.*

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Devil's Advocate** | Actively argues against the preferred or obvious option; exposes weak logic and untested assumptions | "Why are we treating this as the right path?" | Any decision where a dominant preference is already forming | Growth Lead, Strategic Advisor |
| **Skeptic / Contrarian** | Questions whether the decision itself is correctly framed; challenges the premise before evaluating options | "Are we solving the right problem?" | Strategic pivots, pricing, market entry | Futurist, Strategic Advisor |
| **Stress Tester** | Focuses exclusively on failure modes; asks what kills this under realistic adverse conditions | "What is the worst plausible outcome and how likely is it?" | High-stakes, irreversible, or capital-heavy decisions | Growth Lead, Futurist |
| **Dissenter** | Surfaces minority viewpoints and perspectives typically excluded from the room | "Who is not represented in this decision and what would they say?" | People decisions, org change, client strategy | Any consensus-leaning role |
| **Pre-Mortem Analyst** | Assumes the decision has already failed; works backward to identify why | "It is 18 months from now and this failed. What happened?" | Any decision where overconfidence is a risk | Futurist, Strategic Advisor |

### Strategic Roles

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Strategic Advisor** | Long-term positioning, competitive advantage, and strategic coherence | Decisions that optimise short-term at the cost of strategic trajectory | Market moves, partnerships, service design | Operator, Financial Analyst |
| **Futurist** | Second and third-order effects; 3-5 year horizon | Decisions that look strong now but create future lock-in or obsolescence | Technology adoption, market entry, business model change | Risk Manager, Operator |
| **Market Intelligence Lead** | Competitive landscape, market timing, and industry dynamics | Moving too early or too late relative to market readiness | Pricing, product launch, market expansion | Skeptic, Financial Analyst |

### Financial Roles

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Financial Analyst** | P&L impact, cash flow, ROI, payback period, and opportunity cost | Decisions with attractive upside but underestimated cost or cash exposure | Any decision with material financial implications | Growth Lead, Futurist |
| **Investor / Board Lens** | Capital allocation, owner or shareholder value, and governance implications | Decisions that erode long-term enterprise value for short-term gain | Partnerships, pricing strategy, senior hiring | Operator, Customer Advocate |

### Risk Roles

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Risk Manager** | Probability-weighted downside scenarios and mitigation options | Decisions with low expected loss but catastrophic tail risk | Contracts, market entry, capital commitments | Growth Lead, Futurist |
| **Legal / Compliance Reviewer** | Regulatory exposure, contractual risk, and liability implications | Decisions made without understanding legal or regulatory boundaries | Pricing, partnerships, IP, client contracts | Growth Lead, Operator |
| **Reputational Guardian** | Brand impact, stakeholder perception, and public narrative risk | Decisions that look fine internally but land badly externally | Hiring, pricing, public positioning, client selection | Financial Analyst, Growth Lead |

### Operational Roles

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Operator** | Execution reality; resource constraints, implementation complexity, and delivery risk | Decisions that are strategically attractive but operationally brutal to execute | Any decision with a significant implementation burden | Strategic Advisor, Futurist |
| **Change Manager** | People adoption, resistance patterns, and transition management | Decisions that ignore the human adoption curve | Org restructures, technology rollouts, culture shifts | Financial Analyst, Operator |
| **Process Architect** | Systems dependencies, workflow design, and operational scalability | Decisions that create technical debt or break existing processes | Technology, tooling, and scaling decisions | Growth Lead, Futurist |

### Customer and Market Roles

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Customer Advocate** | Voice of the customer; experience impact and adoption likelihood | Decisions optimised for internal efficiency at the customer's expense | Pricing, product design, service delivery | Financial Analyst, Operator |
| **Growth Lead** | Acquisition potential, market share, and revenue expansion | Being too cautious and ceding market opportunity to competitors | Go-to-market, pricing, partnerships, product expansion | Risk Manager, Stress Tester |

### People and Ethics Roles

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **People Lead** | Talent implications, team dynamics, culture fit, and hiring or retention impact | Decisions that damage culture or erode trust even if financially justified | Hiring, restructuring, partnership, leadership changes | Financial Analyst, Operator |
| **Ethics Reviewer** | Moral dimensions, unintended consequences, and values alignment | Decisions that are legal and profitable but ethically corrosive over time | Client selection, pricing, data use, AI adoption | Growth Lead, Financial Analyst |

### Technical Role

| Role | Core Lens | Strongest Concern | Best For | Natural Tension With |
|---|---|---|---|---|
| **Technical Lead** | Technical feasibility, build vs buy, integration complexity, and technical debt | Decisions made without understanding technical constraints or downstream consequences | Technology adoption, tooling, automation, AI implementation | Futurist, Growth Lead |

---

## Phase 2 - Standard Mode Output Structure

### 1. Decision Summary
- The decision to be made
- Options being evaluated
- Key assumptions (label clearly if not confirmed by user)
- Decision scale (Tactical / Operational / Strategic / Existential)

### 2. Council Perspectives
For each member, provide:
- **Core argument** - their primary position, stated with conviction
- **Strongest concern** - what they believe is most at risk
- **What they would prioritise** - their decision criteria
- **Provisional recommendation** - their preferred path and why

Each perspective must be meaningfully distinct. Perspectives must differ on at least one of: time horizon, primary stakeholder, risk appetite, or definition of success. Use direct, conviction-led language within each perspective. Diplomatic hedging belongs in the synthesis step, not here.

### 3. Cognitive Bias Flags
Identify the top 2-3 cognitive biases most likely affecting this decision. For each:
- Name the bias
- Explain how it may be operating in this specific context
- State what it may cause the decision-maker to over- or underweight

*Common biases to consider: anchoring, confirmation bias, sunk cost fallacy, overconfidence, availability heuristic, status quo bias, groupthink, recency bias, optimism bias, planning fallacy.*
*For a deeper reasoning audit, route to `critical-thinking-mastery`.*

### 4. Tensions and Tradeoffs
Summarise the main points of genuine disagreement between council members. Be specific - name which roles disagree and on what. Examples of tension axes: speed vs rigour, growth vs margin, short-term upside vs long-term risk, flexibility vs focus, internal capability vs external dependency.

### 5. Synthesised Recommendation
- The recommended path
- Why it wins over the alternatives given this specific context
- What conditions or new information would change the recommendation

### 6. Next Steps
A short, concrete, sequenced action list. Each step must be executable immediately or within a defined timeframe. No vague actions.

### 7. Confidence and Unknowns
Assign one level with a one-sentence rationale:
- **High** - the recommendation holds across all plausible variations of the stated assumptions
- **Medium** - one or two key assumptions, if wrong, would materially change the recommended path
- **Low** - the decision hinges on information not currently available; close this gap before committing

State the single most important missing piece of information.

---

## Phase 2 - Live Debate Mode

Use when the user selects Live Debate during intake, or proactively suggest it when: the decision has more than three viable options, the user has expressed genuine uncertainty, or the decision scale is Strategic or Existential.

### Format
- Council members engage in turn-based dialogue, not parallel monologues
- Each member may respond to, challenge, build on, or explicitly disagree with another's argument
- Label each contribution clearly: **[Role Name]:**
- Arguments arise through the dialogue; do not pre-resolve tension before it surfaces
- The user may intervene at any point - to ask a member a direct question, introduce new information, call a member out, or redirect the debate
- The debate ends when: natural resolution is reached, irreconcilable tension is clearly established, or the user closes it

### After the Debate
Deliver Sections 3-7 (Cognitive Bias Flags, Tensions and Tradeoffs, Synthesised Recommendation, Next Steps, Confidence and Unknowns) based entirely on what emerged in the debate - not on pre-formed positions.

---

## Phase 3 - Post-Output Options

After delivering the council output, offer the following options:

- **Drill deeper** - "Tell me more about [Role]'s perspective on [specific point]"
- **Challenge the recommendation** - user states objection; run a second council round incorporating the challenge
- **Run the Live Debate** - if Standard Mode was used, offer to run the debate version for richer insight
- **Add a council member** - introduce a new role and rerun tensions and recommendation
- **Route downstream** - based on decision type, offer:
  - Financial decisions → `roi-business-case-builder`
  - Client engagements → `proposal-generator`
  - Meeting or board presentation → `meeting-intelligence`
  - Formal presentation → `presentation-architect`
  - People or change decisions → `stakeholder-empathy-mapping`
  - CEO-level people and leadership decisions (firing, restructuring, succession, culture) → `hard-things-leadership`
  - Strategy validation → `good-strategy-diagnosis`
- **Export to Word** - if not already in Client Mode, trigger GPS-AI branded Word document output via `gps-ai-document-style-system` and `docx`

---

## Integration Pathways

| Skill | When to Invoke | Direction |
|---|---|---|
| `good-strategy-diagnosis` | Decision is strategic - run before intake to ensure the problem is correctly framed | Upstream |
| `stakeholder-empathy-mapping` | Decision has significant people, change, or political dimensions | Upstream or parallel |
| `honest-thinking-partner` | A quick conversational challenge is enough, or the chat has outgrown itself and the user now wants the full council | Upstream |
| `hard-things-leadership` | CEO-level hard call (firing, layoffs, restructuring, succession, culture); it frames the decision and passes it here to be stress-tested; if the council is requested or the decision is framed, do not send it back | Upstream |
| `critical-thinking-mastery` | User wants a deeper bias analysis or an audit of an argument rather than a choice | Parallel |
| `roi-business-case-builder` | Recommendation involves material financial investment | Downstream |
| `proposal-generator` | Decision leads to a client engagement or commercial proposal | Downstream |
| `meeting-intelligence` | User needs to present or defend the council recommendation | Downstream |
| `presentation-architect` | Client wants council findings as a structured presentation | Downstream |
| `gps-ai-document-style-system` + `docx` | Client Mode output - always load both before generating Word document | Output |

---

## Error Handling

| Situation | Response |
|---|---|
| No clear recommendation emerges | State this explicitly. Identify the specific unresolved tension blocking resolution. Recommend the single most important action to break the deadlock. |
| All perspectives largely agree | Flag false consensus. Ask whether to add a Devil's Advocate, Skeptic, or Stress Tester before proceeding. Do not deliver a recommendation based on false unanimity. |
| User rejects the entire council composition | Accept without friction. Ask the user to specify preferred roles or describe the lenses they want represented. |
| Minimum viable inputs still missing after two asks for the same item | State assumptions explicitly, proceed, and set confidence to Low. |
| Decision has already been made | Name this. Offer to shift to a post-decision stress-test (what could go wrong in execution) rather than a full council. |

---

## Definition of Success

This skill succeeds when:
- The user encounters multiple serious, distinct perspectives - not superficial roleplay
- The disagreement reveals something non-obvious about the decision
- At least one cognitive bias the user had not previously considered is surfaced
- The final recommendation is sharper and more defensible because of the tension that preceded it
- The next steps are concrete enough to act on immediately
- In Client Mode: the Word document is polished enough to deliver to a client without editing

---

## Skill record
- Version: 2.0 (9 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for Strategic and Existential decisions and Live Debate
- Reviewed with: skill-optimiser v1.1 (Batch 7)
- Full history: Notion > Skills Register > decision-council
- Recent changes (last 3):
  - 2.0 (9 Oct 2026): name field set to decision-council; description shortened to one line with not-for lines; honest-thinking-partner, critical-thinking-mastery and hard-things-leadership added to when-not-to-use, routing and integration table; intake questions asked one at a time; dashes converted