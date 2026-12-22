---
name: meeting-intelligence
description: "GPS-AI meeting intelligence: pre-meeting research and briefs, discovery questions, live facilitation, post-meeting action packs from a transcript or notes, negotiation support, virtual and hybrid protocols, and engagement close-out. Use when Andrew says brief me for, prepare for my meeting, close out the engagement, wrap up the project, lessons learned, ask for a testimonial, what should I ask, here is the transcript, write up that call, Otter notes, debrief from, follow-up from, next steps from my meeting, they pushed back on price, they want a discount, how do I open or close this meeting, or research this client, or asks for agendas or questions for a discovery call, partner meeting, client review or re-engagement call. Not for writing the proposal itself (use proposal-generator), email campaigns without meeting context (use email-sequence-builder), interpreting diagnostic results (use gps-ai-diagnostic-analyser), or podcast interviews and show notes (use gps-ai-podcast-producer)."
---

# GPS-AI Meeting Intelligence

## How This Skill Works

**Run the Context Intake Protocol first, then select the mode.** Context determines question depth,
intelligence priority, stakeholder framing, and which GPS-AI skills to activate downstream. Intake
is a triage, not a questionnaire: gather what is already available, then ask only for what changes the output.

After intake, select the mode that matches what Andrew needs right now:

| Mode | When to Use | Reference File |
|------|-------------|---------------|
| **1. Pre-Meeting Brief** | Before any meeting - 9-section intelligence pack | `references/pre-meeting-brief.md` |
| **2. Discovery Question Set** | Sharp questions - standalone or embedded in Brief | `references/discovery-questions.md` |
| **3. Live Meeting Framework** | In-meeting - real-time navigation + facilitation | `references/live-meeting-framework.md` |
| **4. Post-Meeting Action Pack** | After meeting, from a transcript or notes - debrief, scores, next steps | `references/post-meeting-pack.md` |
| **5. Pre-Meeting Research** | Need to find intelligence - 20-45 min research sprint | `references/pre-meeting-research.md` |
| **6. Negotiation Intelligence** | Price/scope pushback or anticipated negotiation | `references/negotiation-intelligence.md` |
| **7. Virtual/Hybrid Protocol** | Meeting is on Teams, Zoom, or mixed format | `references/virtual-meeting-protocol.md` |
| **8. Engagement Close-out** | A project, pilot or retainer has finished - outcomes, lessons, reusable insights, testimonial and next-step ask | `references/engagement-closeout.md` |

For **multi-persona analysis** (generate perspectives from multiple expert lenses),
read `references/meeting-personas.md` and invoke as needed within any mode.

---

## CONTEXT INTAKE PROTOCOL

Run this first, every time, in three moves:

1. **Gather what exists.** Use the conversation, anything attached, and the connected sources: the meeting transcript or notes (Otter, if connected - search by the person, organisation or date), related email threads (Gmail) and Notion pages. If Andrew says "here is the transcript" or "write up that call", read the source in full before asking him anything.
2. **Work out what is missing for this mode.** The table shows which fields each mode needs.
3. **Ask one question at a time**, only for what is both missing and needed, starting with the one that most changes the output. If the meeting is close, proceed with what is known and flag the gaps.

### Required Inputs

| Field | Needed for modes | Question if missing |
|-------|-----------------|-------------------|
| **Meeting type** | All | "What kind of meeting is this - first discovery, proposal presentation, existing client review, re-engagement, or something else?" |
| **Client/prospect name** | All | "Who are you meeting - organisation name and the contact's name and role?" |
| **Client's industry + size** | 1, 2, 5 | "What sector are they in, and roughly what size - headcount or revenue range?" |
| **Andrew's primary goal** | 1, 2, 3, 6 | "What does a win look like for you from this meeting? What's the single most important outcome?" |
| **Known context** | 1, 5 | "What do you already know about them - current situation, pain points, previous conversations?" |
| **Time to meeting** | 1, 3, 5, 7 | "When is this meeting - how much runway do we have?" |
| **Relationship status** | 1, 2 | "Is this a new prospect, a warm lead, a current client, or someone who's gone quiet?" |
| **Decision-maker access** | 1, 3 | "Who will be in the room? Do you know who holds budget authority?" |
| **Competitive context** | 1, 6 | "Are you aware of any other consultants, solutions, or the 'do nothing' option they're considering?" |
| **Diagnostic status** | 1, 2, and any client who may have done one | "Has this client completed any GPS-AI diagnostic? If yes, have the results been interpreted through `gps-ai-diagnostic-analyser`?" |

For Mode 4 the transcript usually answers all of this; ask only what it cannot, such as Andrew's own goal for the meeting. For Mode 8, see its reference file.

### Red Flag Detection

Flag immediately if:
- Meeting was initiated by the prospect after a competitor approach (urgency ≠ genuine interest)
- Multiple stakeholders invited with no clear agenda (political meeting - see personas file)
- Re-engagement after a lost bid without stated reason (intel gathering risk)
- Senior executive added last-minute (escalation or kill signal)
- "Quick catch-up" framing for what should be a structured conversation

---

## MODE SELECTION LOGIC

```
The two gates below apply to Modes 1-3 and 5-7 (before or during a meeting). Modes 4 and 8
skip them: the meeting has happened or the engagement is finished.

QUALIFICATION GATE - Run first:
  Should Andrew take this meeting at all?
  → New prospect with no stated problem, no budget signal, no timeline? → Qualify first
  → Re-engagement where prior bid was lost with no stated reason? → Flag intel risk
  → "Quick catch-up" from a contact with no decision power? → Consider async alternative
  If the meeting should not happen, say so. Protecting Andrew's time is part of the brief.

DIAGNOSTIC GATE - Run second:
  Has this client completed a GPS-AI diagnostic?
  → YES, results not yet interpreted:
      Stop. Run `gps-ai-diagnostic-analyser` first. Return here once the pattern
      summary, tensions, and engagement pathway are produced.
  → YES, results already interpreted (analyser output available):
      Extract the pattern summary, three tensions, highest-leverage intervention, ALIGN/PROVE/SCALE
      stage. This feeds Mode 1 Section 4 (Problem Diagnosis) and Section 6 (Strategy).
      If this is a post-diagnostic debrief or advisory session: run
      `gps-ai-diagnostic-analyser` Mode D to produce a Tension Brief - use it as
      the facilitation anchor for the meeting, not just as background prep.
  → NO diagnostic run yet:
      Consider noting this as an opportunity - surfacing the diagnostic is often the
      most valuable thing Andrew can offer at a first or second meeting.

Time until meeting > 4 hours?
  YES → Start with Mode 5 (Research Sprint) → then Mode 1 (Pre-Meeting Brief)
        → embed Mode 2 (Discovery Questions) within Mode 1

Time until meeting 30 min - 4 hours?
  → Skip research sprint; run Mode 1 with what is known; flag all gaps
  → Add Mode 7 (Virtual Protocol) if video meeting

Meeting is happening now or in < 30 minutes?
  → Mode 3 (Live Meeting Framework) only; include virtual addendum if needed

Negotiation signal detected (price, scope, terms)?
  → Add Mode 6 (Negotiation Intelligence) to any active mode

Meeting has happened?
  YES → Mode 4 (Post-Meeting Action Pack). If a transcript or notes were supplied
        or can be found in Otter, start from them.

Engagement finished (project delivered, pilot concluded, retainer ending)?
  YES → Mode 8 (Engagement Close-out)

Standalone question generation requested?
  YES → Mode 2 only
```

---

## MEETING TYPE TAXONOMY

Classify the meeting before selecting frameworks. Type determines depth, tone, and priorities.

| Type | Primary Objective | Key Risk | GPS-AI Stage |
|------|------------------|----------|-------------|
| **First Contact** | Qualify + build credibility | Pitching too early | ALIGN |
| **Discovery** | Uncover problems + stakeholder map | Surface-level answers | ALIGN |
| **Proposal Presentation** | Convert insight to commitment | Price shock, no champion | ALIGN→PROVE |
| **Pilot Kick-off** | Establish governance + success criteria | Scope creep, wrong KPIs | PROVE |
| **Client Review** | Demonstrate value + expand conversation | Defending outputs not outcomes | PROVE→SCALE |
| **Re-engagement** | Rebuild relationship + reframe opportunity | Same-old positioning | ALIGN |
| **Upsell / Expansion** | Broaden scope + deepen trust | Moving too fast | SCALE |
| **Board / Executive Brief** | Strategic framing + governance | Wrong altitude | SCALE |
| **Partner / Channel** | Mutual value + referral alignment | Vague commitments | ALIGN |
| **Referral / Introduction** | Convert warm introduction to opportunity | Wasting the trust capital | ALIGN |

---

## GPS-AI STAGE MAPPING

Every meeting sits within ALIGN → PROVE → SCALE. This determines which conversations
are appropriate and which are premature.

**ALIGN stage meetings:** Focus on trust, diagnosis, and shared understanding.
Do not position solutions until the problem is fully articulated and confirmed.
Key question: *"Do they understand their problem clearly enough to own the solution?"*

**PROVE stage meetings:** Focus on evidence, risk reduction, and pilot governance.
Bring data, case studies, and concrete success criteria. Avoid feature-talk.
Key question: *"Can we demonstrate that this works in their context specifically?"*

**SCALE stage meetings:** Focus on expansion logic, governance infrastructure, and
stakeholder alignment across the organisation. Executive-level conversation.
Key question: *"What needs to be true for this to become business-as-usual?"*

---

## MULTI-PERSONA ENGINE

For complex or high-stakes meetings, generate perspectives from multiple expert lenses
before settling on an approach. Read `references/meeting-personas.md` for full profiles.

**The 7 Personas:**
1. **Strategic Advisor** - long-term positioning, board-level framing
2. **Commercial Director** - deal architecture, pipeline health, revenue logic
3. **Client Psychologist** - motivations, identity, fears, political dynamics
4. **Challenger** (Matthew Dixon) - reframe the problem, disrupt assumptions
5. **Market Intelligence Analyst** - competitive landscape, timing, industry pressure
6. **Operational Realist** - implementation risk, resource reality, internal blockers
7. **GPS-AI Integrator** - synthesises all views through C.L.A.R.I.T.Y. + ALIGN/PROVE/SCALE

Invoke the full set for first meetings with new enterprise prospects, board presentations,
and re-engagement situations. Use selective personas for focused scenarios.

---

## INTEGRATION MAP

| Downstream Need | Skill to Invoke | Trigger Signal |
|----------------|----------------|---------------|
| Post-meeting proposal | `proposal-generator` | "They want a proposal", or opportunity scored 20 or more out of 35 (Live or Priority) and the next step is a proposal |
| Follow-up after a proposal has been sent | `proposal-generator` Phase 4 | A proposal is out and the client has not yet decided - its five-touch cadence (Day 1, 3, 7, 14, 21) is the only proposal follow-up sequence |
| Turn the next steps into tracked tasks, or check who Andrew is waiting on | `gps-ai-engagement-tracker` | Mode 4 has produced commitments to log in Notion, or Andrew asks what is going stale or where he stands with a client |
| AI strategy roadmap | `gps-ai-strategy-roadmap-generator` | Client has completed a diagnostic and wants the 90, 180 and 365-day plan |
| Case study or testimonial | `case-study-producer` | Mode 8 finds a result worth documenting and the client agrees |
| Stakeholder resistance analysis | `stakeholder-empathy-mapping` | Multiple stakeholders / political complexity |
| Follow-up email sequence | `email-sequence-builder` | Post-meeting nurture / no immediate next meeting |
| Thought leadership to share | `thought-leadership-writer` | Content gap identified as trust builder |
| Diagnostic results interpretation | `gps-ai-diagnostic-analyser` | Client has completed a GPS-AI diagnostic and results need interpreting before or after the meeting |
| Post-diagnostic meeting prep (Tension Brief) | `gps-ai-diagnostic-analyser` Mode D | Meeting is a debrief or advisory session following a completed diagnostic - generate a one-page facilitation brief |
| Scoping meeting following a diagnostic | `gps-ai-diagnostic-analyser` Modes G1 (client agenda) + G2 (consultant agenda) | Meeting is a scoping conversation following a completed diagnostic and Mode A2 brief - G2 is the facilitator playbook; G1 has already been sent to the client |
| Governance framework | `iso-42001-implementation` | Regulated sector / governance discussion triggered |
| Competitive intelligence | `gtm-strategy-mastery` | Market positioning or channel strategy surfaced |
| Geopolitical / macro context | `geopolitical-crisis-navigator` | External disruption raised as a business pressure |

**Handoff standard:** Always state which skill is being activated and why, with
a one-line brief Andrew can use to initiate it immediately.

**Drafts, never sends.** Every follow-up email this skill writes is saved as a Gmail draft (Gmail connector) for Andrew to review and send. If Gmail is not connected, give him the text to paste. Nothing is sent on his behalf.

---

## QUALITY STANDARDS

### Anti-Patterns (Never Do These)
- Generate questions without first understanding the meeting type and Andrew's goal
- Produce a brief that is longer than Andrew can read in 5 minutes (use executive density)
- Include generic "nice to have" questions - every question must have a specific intelligence purpose
- Treat all stakeholders as equivalent - always identify the economic buyer and map power dynamics
- Skip competitive context - inaction and incumbents are always competitors
- Produce post-meeting actions without prioritising them (everything is not equal urgency)

### GPS-AI Voice Standards
- Peer-level, direct, no hedging
- Myth-busting where relevant (challenge the client's stated diagnosis)
- Anti-sycophantic - flag when Andrew's stated goal is misaligned with the context
- Business outcome focus, not activity focus
- Odd-numbered frameworks and lists throughout

### Output Density Standard
Every output must pass the "5-minute scan" test:
- Executive summary at top (3 sentences max)
- Prioritised, not alphabetical
- Action-biased language (verbs, not nouns)
- No filler - if a sentence doesn't inform a decision or action, cut it

---

## REFERENCE FILES

| File | Load When |
|------|----------|
| `references/pre-meeting-brief.md` | Producing a Pre-Meeting Brief (Mode 1) |
| `references/discovery-questions.md` | Generating questions (Mode 2) or within Mode 1 |
| `references/live-meeting-framework.md` | Live meeting navigation (Mode 3) |
| `references/post-meeting-pack.md` | Post-meeting debrief and action pack (Mode 4) |
| `references/pre-meeting-research.md` | Research sprint - how to find intelligence (Mode 5) |
| `references/negotiation-intelligence.md` | Price/scope pushback or negotiation context (Mode 6) |
| `references/virtual-meeting-protocol.md` | Teams, Zoom, hybrid, or mixed-format meetings (Mode 7) |
| `references/engagement-closeout.md` | Engagement close-out (Mode 8) |
| `references/quick-reference.md` | One-page aide-memoire - any meeting, any time |
| `references/meeting-personas.md` | Multi-persona analysis for any complex meeting |

---

## Skill record
- Version: 4.3 (22 November 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0; v1.5 for 4.3 (Batch 21)
- Full history: Notion > Skills Register > meeting-intelligence
- Recent changes (last 3):
  - 4.3 (22 Nov 2026): not-for line: podcast interviews, podcast transcripts and show notes go to gps-ai-podcast-producer (Batch 21)
  - 4.2 (12 Oct 2026): hand-off to gps-ai-engagement-tracker for logging next steps as tasks and chasing stale waits (Batch 20 companion edit)
  - 4.1 (11 Oct 2026): analyser inputs now the pattern summary (the analyser no longer produces client profiles); pre-meeting brief row updated (Batch 14 companion edit)
