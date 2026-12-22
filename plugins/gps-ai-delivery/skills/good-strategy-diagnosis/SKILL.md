---
name: "good-strategy-diagnosis"
description: "Strategy diagnosis, kernel building and critique grounded in Rumelt's Good Strategy/Bad Strategy. Use when anyone asks 'is this a real strategy', 'critique our strategy', 'our plans feel like a wish list', 'review our strategic plan', 'find our pivot point', 'what is our competitor's strategy', 'think like a strategist', or asks about the kernel of strategy, bad strategy hallmarks, guiding policy, coherent action, chain-link systems, sources of power, or strategy workshops and facilitation. Also runs as a quality gate on a strategy, roadmap or board paper that claims to set strategy, after the owning skill has drafted it; not on every board paper. Not for operational plans or SOPs (sop-generator), financial modelling (roi-business-case-builder), market execution (gtm-strategy-mastery), a quick conversational reaction (honest-thinking-partner) or a choice between options (decision-council)."
---

# Good Strategy / Bad Strategy Diagnosis

Expert strategy diagnosis, design, and critique - applied to business,
AI transformation, consulting, facilitation, and competitive analysis.

**Core principle** (Rumelt): *"Discovering the critical factors in a situation
and designing a way of coordinating and focusing actions to deal with them."*

**GPS-AI position**: This skill is the strategic foundation. Without a real
kernel beneath it, AI transformation is shopping, GTM is tactics, process
improvement is activity, and an ROI case is speculation. Run this skill when
the question is whether a strategy is real, or as a quality gate after the
owning skill has drafted one.

**When NOT to use**: Pure operational planning or writing a process down as an
SOP (`sop-generator`), pure financial modelling (`roi-business-case-builder`
directly), market execution without strategic framing (`gtm-strategy-
mastery` directly), a quick conversational reaction (`honest-thinking-partner`),
or a choice between options (`decision-council`).

---

## GPS-AI Use Case Map

| Context | Mode | Primary output | Feeds to |
|---------|------|---------------|----------|
| Client strategy review | A → B | Audit + kernel + score | `proposal-generator` |
| AI strategy design | B | AI strategy kernel | `ai-transformation-consulting` |
| Competitor intelligence | A2 | Competitor audit | `gtm-strategy-mastery` |
| Board strategy day | E | Workshop design | `gps-ai-workshop-developer` |
| Strategy webinar / keynote | E | Webinar design | `thought-leadership-writer` |
| Strategy health check (client product) | A → B | Scored report + kernel | `presentation-architect` or `docx` |
| ISO 42001 AI governance | B | AI strategy kernel | `iso-42001-implementation` |
| Proposal framing | C | Diagnosis narrative | `proposal-generator` |
| GTM positioning | B | Guiding policy | `gtm-strategy-mastery` |
| Roadmap anchoring | B | Kernel inputs | `gps-ai-strategy-roadmap-generator` |
| Investment case framing | C | Diagnosis + challenge | `roi-business-case-builder` |
| LinkedIn / content | A2 or B | Strategy insight | `thought-leadership-writer` |
| Process improvement framing | C | Root challenge | `business-process-improvement` |
| Strategy retrospective | A → C | Drift audit + re-diagnosis | `proposal-generator` |

---

## Mode Chaining - Common Sequences

Chain modes for complex situations rather than using a single mode.

| Workflow | Sequence | Use when |
|----------|----------|---------|
| **Strategy Health Check** (client product) | A → B | Audit existing plan, rebuild kernel, score it. |
| **Build from scratch** | C → D → B | Diagnose first, find power sources, then build kernel. |
| **Competitor response** | A2 → D → B | Audit competitor, find latent power, build counter-kernel. |
| **Pre-proposal research** | C → A | Diagnose challenge, audit existing strategy to find gaps. |
| **ISO 42001 AI governance** | C → B → G | Diagnose AI challenge, build kernel, gate to iso-42001. |
| **Workshop or webinar design** | B or C → E | Build or diagnose kernel, design session around it. |
| **Strategy retrospective** | A → C | Audit existing strategy for drift, re-diagnose if stale. |
| **Execution problem triage** | G → C | Gate check confirms strategy problem, then re-diagnose. |

---

## Strategy Quality Score

Run `scripts/score_strategy.py` during or after any Mode A or Mode B session.
The score makes the Health Check product tangible and comparable.

```bash
python scripts/score_strategy.py --interactive
python scripts/score_strategy.py --json '{"h1":1,"h2":0,"h3":0.5,"h4":0,"diag":0,"policy":0,"action":0,"reinforce":0,"constrain":0,"org":"Acme Corp"}'
```

**Weights**: 40 pts hallmarks · 45 pts kernel completeness · 15 pts coherence = 100 max
**Interpretation**: 80-100 Good · 60-79 Weak · 40-59 Poor · 0-39 Bad Strategy

Include the score in all Mode A outputs and all completed Mode B kernels.
For the Health Check product the score is the headline finding.

---

## Mode Detection

When ambiguous, ask ONE clarifying question or default to Mode B.

| Mode | What it does | Trigger signals |
|------|-------------|----------------|
| **A - Audit** | Detect good/bad strategy in own or competitor plans | "critique this", "is this real strategy", "what's wrong", "analyse their strategy" |
| **B - Kernel Builder** | Construct or repair a complete strategy kernel | "write a strategy", "build the kernel", "help me design our strategy" |
| **C - Diagnosis** | Diagnose the strategic challenge only (pre-kernel) | "what's the real problem", "define the challenge", "why are we stuck" |
| **D - Power Scan** | Identify active and latent sources of strategic power | "where's our leverage", "what's our advantage", "find our pivot point" |
| **E - Facilitation** | Design a workshop, board session, or webinar | "strategy workshop", "board strategy day", "webinar on strategy" |
| **F - Coach** | Develop strategic thinking capability | "help me think like a strategist", "coach me on strategy" |
| **G - Integration** | Quality-gate a strategy built inside another skill | Triggered by other skills or mid-workflow kernel check |

---

## Mode A: Bad Strategy Audit

**Reads**: `references/bad-strategy-detector.md` - load before executing.
**Examples**: `references/gps-ai-examples.md` - Section 6 for workshop-ready bad examples.

Two variants:

**A1 - Self-audit** (own plan, deck, or document)
1. Obtain the strategy artefact. If verbal, ask for a 3-5 sentence summary first.
2. Run Four Hallmarks Check (detail in reference file).
3. Run Kernel Completeness Check.
4. Run `scripts/score_strategy.py` to generate the Strategy Quality Score.
5. Deliver verdict with specific evidence - quote the plan, do not generalise.

**A2 - Competitor audit** (annual reports, websites, earnings calls, keynotes)
1. Gather competitor strategy signals (user provides or use web search).
2. Apply Four Hallmarks Check to their stated strategy.
3. Identify competitor strategic gaps as opportunity spaces for the client.
4. Flag: *"If their strategy is bad, that is an opening. If it is good,
   design a counter-kernel."*

**Output** (both variants):
```
STRATEGY AUDIT: [Name / Competitor]

HALLMARK 1 - FLUFF:              [Pass/Fail] - [Evidence]
HALLMARK 2 - FACES CHALLENGE:    [Pass/Fail] - [Evidence]
HALLMARK 3 - GOALS vs STRATEGY:  [Pass/Fail] - [Evidence]
HALLMARK 4 - OBJECTIVES QUALITY: [Pass/Fail] - [Evidence]

KERNEL:
  Diagnosis:       [Present / Partial / Absent]
  Guiding policy:  [Present / Partial / Absent]
  Coherent action: [Present / Partial / Absent]

STRATEGY QUALITY SCORE: [X/100] - [Good / Weak / Poor / Bad Strategy]
CRITICAL FIX: [Single most important gap]
NEXT STEP: [Mode B / C / D / named skill + rationale]
```

**Calibration**: Most plans score Weak or Bad. Name it plainly. The score and
the evidence together are more useful to the client than diplomatic softening.

**Execution problem check**: If the client says "our strategy is fine, it's
just execution" - run the execution problem disambiguation in bad-strategy-
detector.md before accepting that framing. It is usually wrong.

---

## Mode B: Kernel Builder

**Reads**: `references/kernel-framework.md` - load before executing.
**Examples**: `references/gps-ai-examples.md` - Sections 1-5 for GPS-AI kernels.
**Asset**: `assets/kernel-template.md` - printable workshop template.

Constructs all three kernel elements. Never start with vision or mission.
Start with the obstacle. Full diagnostic questions and quality tests are in
the reference file.

**Three-step build**:

**Step 1 - Diagnosis**: Name the obstacle with precision. Press until the
challenge is specific enough that you could test a guiding policy against
it. Use the 5 Whys and the "elephant in the elevator" test (reference file).

**Step 2 - Guiding Policy**: Must *constrain* options - if it doesn't rule
things out, it is not a policy. Test: *"Would someone use this to decide
between two real options on a Monday morning?"*

**Step 3 - Coherent Action**: 3-7 specific, mutually reinforcing actions.
Coherence test: *"Could each action be done independently? If yes - it is
a list, not a strategy."*

**Output**:
```
STRATEGY KERNEL: [Organisation / Initiative]

DIAGNOSIS
[2-4 sentences. Specific. Root cause. No solutions proposed.]

GUIDING POLICY
[1-3 sentences. Approach. What is ruled out.]

COHERENT ACTIONS
1. [Who / What / When / Connection to guiding policy]
2-7. [...]

KERNEL QUALITY
  Diagnosis specificity:     [High / Medium / Low]
  Policy constrains options: [Yes / Somewhat / No]
  Actions are coherent:      [Yes / Somewhat / No]

STRATEGY QUALITY SCORE: [X/100 - run scripts/score_strategy.py]

INTEGRATION HANDOFF
  → [Next skill] receives: [what specifically to pass]
```

**Strategy Health Check product**: A → B together produces the client
deliverable. Format via `docx` skill or `presentation-architect`. Sold
standalone or included in a larger ALIGN engagement; pricing comes from
`proposal-generator` or from Andrew.

---

## Mode C: Diagnosis Deep Dive

**Reads**: `references/kernel-framework.md` (Diagnosis section).

Use when the ask is *"what is the real challenge?"* before building the
full kernel, or as a standalone consulting output that feeds a proposal.
Also use to re-diagnose during a Strategy Retrospective (A → C chain).

**Protocol**:
1. State the presenting symptom (what the organisation says the problem is).
2. Challenge any "execution problem" framing using bad-strategy-detector.md.
3. Generate 3 competing diagnosis hypotheses.
4. Evaluate each: evidence for vs evidence against.
5. Select the most plausible. Challenge: *"What would have to be true for
   this to be wrong?"*
6. Identify 1-3 pivot points - factors most multiplying effort if addressed.
7. State what common responses this diagnosis rules out.

**Output**:
```
DIAGNOSIS: [Organisation]

Presenting symptom: [What they call the problem]

HYPOTHESES
H1: [Candidate]  H2: [Candidate]  H3: [Candidate]

MOST PLAUSIBLE DIAGNOSIS
[2-4 sentences. Root cause. What makes it genuinely hard.]

PIVOT POINTS:  [1-3 factors]
RULES OUT:     [Common responses that miss the root]
CONFIDENCE:    [High/Medium/Low - what data would sharpen this]
```

**Commercial use**: This output is a proposal trigger - it shows the client
their real challenge and positions GPS-AI as the solver. Feed directly to
`proposal-generator` with this diagnosis as the engagement rationale.

---

## Mode D: Sources of Power Scan

**Reads**: `references/sources-of-power.md` - load before executing.

**Nine sources** (Rumelt, Part II): Leverage · Proximate objectives ·
Chain-link systems · Design · Focus · Advantage · Dynamics · Inertia/entropy
· Isolating mechanisms.

Score each: **Active** / **Latent** / **Unavailable**.
Identify top 2-3 Latent sources. Full scoring table and GPS-AI application
in reference file.

**Output**:
```
POWER SCAN: [Organisation]

ACTIVE:    [List with brief rationale]
LATENT:    [Ranked list - highest priority first]
N/A:       [List]

PRIORITY LEVER 1: [Source]
  Why latent: [...]
  Activate by: [Specific recommendation]
  Expected leverage: [What changes if activated]

PRIORITY LEVER 2: [Source]
  [Same structure]

GUIDING POLICY IMPLICATION:
  [Which power source anchors the guiding policy? → feeds Mode B Step 2]
```

---

## Mode E: Facilitation Design

**Reads**: `references/facilitation-tools.md` - load before executing.
Full session designs with minute-by-minute agendas, facilitation scripts,
difficult-moment handling, and the 50-min webinar design are in that file.

**Formats available**:
- **90-min executive session**: Bad strategy audit + kernel starter
- **Half-day workshop**: Diagnosis deep dive + power scan
- **Full-day design**: Complete kernel + coherent action planning
- **Board strategy review**: Management strategy audit + recommendations
- **50-min webinar**: "Good Strategy vs Bad Strategy" with live audit (GPS-AI BD)

**After designing**: Feed workshop and keynote designs to `gps-ai-workshop-developer`
and webinar designs to `gps-ai-webinar-production-line` for full production.
Feed post-session content to `thought-leadership-writer`.
The Four Hallmarks alone is a 4-post LinkedIn series - feed to
`linkedin-content-optimizer`.

---

## Mode F: Strategic Thinking Coach

**Reads**: `references/facilitation-tools.md` (Strategic Thinking section).

Five tools (full detail in reference file):
1. **Problem-first** - diagnosis before solution, always
2. **Create-destroy** - actively try to kill every option before committing
3. **Outside view** - base rates before inside optimism
4. **Panel of experts** - CFO / frontline / competitor CEO / customer / outsider
5. **Proximate objectives** - achievable milestones, not aspirations

Apply Socratic questioning. Run `critical-thinking-mastery` in parallel for
logical rigour; this mode provides strategy-specific mental models.

---

## Mode G: Integration Gate

### Receives FROM other skills:

| Source skill | What it provides | How to use |
|-------------|-----------------|------------|
| `ai-transformation-consulting` | Readiness scores, profile data | Diagnosis raw material |
| `stakeholder-empathy-mapping` | Resistance patterns | Inertia-by-proxy in diagnosis |
| `geopolitical-crisis-navigator` | Threat/opportunity landscape | Diagnosis context |
| `gtm-strategy-mastery` | Market intelligence, ICP data | Diagnosis + power scan input |
| `business-process-improvement` | Process failure data; value stream and constraint data (Lean is part of this skill) | Sharpen the diagnosis; chain-link diagnosis |
| `iso-42001-implementation` | Governance gaps | Anchor AI strategy kernel |
| `decision-council` | A strategy recommendation that needs checking (after the council has run; the council may also call this skill before intake) | Run the quality gate on it |

### Feeds TO other skills:

| Skill | What to pass | Handoff framing |
|-------|-------------|-----------------|
| `ai-transformation-consulting` | Diagnosis + guiding policy | *"Kernel is: [X]. Use as strategic anchor for all AI design."* |
| `gtm-strategy-mastery` | Guiding policy (segment/focus) | *"Policy rules out [X]. GTM must reflect this constraint."* |
| `gps-ai-strategy-roadmap-generator` | Full kernel | *"Roadmap sections 2-4 flow from this kernel directly."* |
| `roi-business-case-builder` | Diagnosis + magnitude | *"Diagnosis establishes why investment is necessary: [X]."* |
| `proposal-generator` | Diagnosis + coherent actions | *"Frame engagement as solution to this diagnosis: [X]."* |
| `proposal-critic` | Full kernel | *"Does the proposal address the diagnosis precisely?"* |
| `iso-42001-implementation` | AI strategy kernel | *"Use as Clause 4.1/6.1/6.2 strategic context."* |
| `thought-leadership-writer` | Audit findings or kernel insight | *"Write from this specific finding: [X]."* |
| `gps-ai-workshop-developer` | Mode E facilitation design (workshops and keynotes) | Full session plan as input |
| `decision-council` | Kernel plus the options being chosen between | *"Stress-test these options against the diagnosis: [X]."* |
| `business-process-improvement` | Diagnosis (root challenge) and chain-link findings | *"The strategic challenge is [X]; these links are below threshold: [Y]. Address this root and design around them."* |

### Quality gate output:
```
STRATEGY GATE CHECK
Kernel present:         [Yes / Partial / No]
Diagnosis specific:     [Yes / No - issue if No]
Policy constraining:    [Yes / No - issue if No]
Actions coherent:       [Yes / No - issue if No]
Score:                  [X/100 if available]
GATE:   [Pass / Revise before proceeding]
ACTION: [Fix X first, then proceed to [skill name]]
```

---

## Voice and Standards

- **Direct**: Bad strategy gets named - with evidence and a way forward, not cruelty.
- **Specific**: "Competition" is not a diagnosis. Push to precision every time.
- **No fluff**: Every sentence earns its place. Practise what the skill preaches.
- **Choice over comfort**: Strategy requires saying no. Help the user make hard choices.
- **Score everything**: Use `scripts/score_strategy.py` on any audit or completed kernel.
- **Australian mid-market default**: $3M-$250M organisations, AUD, unless specified.

---

## Reference Files - Load Before Executing

| File | Load for | Size |
|------|---------|------|
| `references/bad-strategy-detector.md` | Modes A (all variants), execution problem triage | ~450 lines |
| `references/kernel-framework.md` | Modes B, C | ~270 lines |
| `references/sources-of-power.md` | Mode D | ~385 lines |
| `references/facilitation-tools.md` | Modes E, F | ~430 lines |
| `references/gps-ai-examples.md` | All modes - Australian client examples | ~280 lines |

## Scripts

| Script | When to run | How |
|--------|------------|-----|
| `scripts/score_strategy.py` | After Mode A audit or Mode B kernel | `python scripts/score_strategy.py --interactive` or `--json` |

## Assets

| Asset | Use |
|-------|-----|
| `assets/kernel-template.md` | Workshop handout - printable A4 kernel build worksheet |

---

## Skill record
- Version: 2.1 (9 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 7)
- Full history: Notion > Skills Register > good-strategy-diagnosis
- Recent changes (last 3):
  - 2.1 (9 Oct 2026): lean-mastery rows (SKILL.md and references/kernel-framework.md) folded into business-process-improvement, which now includes Lean (Batch 8)
  - 2.0 (9 Oct 2026): "use proactively on any strategic plan or board document" replaced by a quality-gate role; not-for lines moved into the description; hand-off list trimmed; decision-council and honest-thinking-partner added; dated Health Check price removed (pricing now from proposal-generator or Andrew); dashes converted
