# Pre-Meeting Brief Framework

> **Mode 1 - Pre-Meeting Brief**
> Load this file when producing a complete Pre-Meeting Brief.
> Brief must be scannable in 5 minutes. Use the 9-section structure below.
> Populate from Context Intake. Flag any critical intelligence gaps.

---

## When Meeting Follows a GPS-AI Diagnostic (Scoping Meeting)

If the meeting is a scoping conversation following a completed diagnostic, the `gps-ai-diagnostic-analyser` skill has already produced two artefacts that replace most of the standard pre-meeting brief work:

- **Mode A2 Consultant Brief** - the pre-meeting brief is at the front; risk flags, FFWA framing, likely objections and the likely scope size in words are all already prepared
- **Mode G2 Consultant Scoping Agenda** - the time-blocked agenda with discussion prompts and capture-for-proposal items

When these inputs exist, the pre-meeting brief workflow becomes:

1. Read Mode A2 brief - this IS the pre-meeting intelligence
2. Read Mode G2 agenda - this IS the meeting structure
3. Confirm Mode G1 client agenda has been sent ahead of the meeting
4. If additional intelligence is needed (recent news, stakeholder map, technology landscape), use this skill's standard 9-section brief to supplement - do not regenerate what A2 already provides
5. Update Mode A2 brief with any new context surfaced

This integration prevents duplicate work and keeps Andrew's pre-meeting prep to a single coherent document set.

---

## BRIEF ARCHITECTURE (9 Sections)

Produce all nine sections in sequence. Mark intelligence gaps explicitly -
"⚠ UNKNOWN - ask early" is better than a fabricated assumption.

---

### SECTION 1 - EXECUTIVE SUMMARY (3 sentences)

Write this last, but place it first.
- What is this meeting actually about (beneath the stated agenda)?
- What is the single most important outcome Andrew needs?
- What is the highest-risk element that could derail it?

---

### SECTION 2 - CLIENT INTELLIGENCE SNAPSHOT

**Organisation profile:**
- Full name, industry, size (revenue or headcount), headquarters
- Stage: startup / growth / mature / distressed / transformation
- Current strategic focus (from public sources, LinkedIn, news, prior conversations)
- Recent news: funding, leadership changes, restructures, acquisitions, M&A activity
- Financial signals: public results, cost-cutting signals, investment announcements

**Contact profile(s):**
For each person attending:
- Name, role, tenure, LinkedIn summary (public positioning)
- Reporting line (who do they answer to?)
- Likely agenda: what does *this person* personally need from this meeting?
- Communication style signals (analytical, relational, driver, expressive)
- Known positions: what have they said publicly or previously?
- Political capital: are they an influencer, decision-maker, blocker, or champion?

**Relationship history:**
- How did this relationship start?
- Previous engagements, proposals, or conversations
- Any commitments made and whether they were delivered
- Emotional residue: positive, neutral, or trust deficit?

---

### SECTION 3 - MARKET + COMPETITIVE INTELLIGENCE

**Industry pressure map:**
- Top 3 forces currently reshaping their sector (regulatory, economic, technological, competitive)
- Timing: is there an external event or deadline creating urgency for them?
- Is AI disruption relevant and visible in their sector? How are peers responding?

**Competitive landscape:**
- Who else is Andrew competing with for this work? (named consultants, agencies, SaaS tools, internal teams)
- What is their likely alternative? (Do nothing, hire internally, use a generalist)
- Andrew's differentiation at this meeting: what does GPS-AI offer that others can't?

**Market timing signal:**
- Is this a "need it now" situation or aspirational?
- What external pressure, if any, makes inaction expensive?

---

### SECTION 4 - PROBLEM + OPPORTUNITY DIAGNOSIS

**Stated problem** (what they say they want):

**Real problem** (what is actually happening beneath the surface - apply Challenger logic):
- Are they solving a symptom while the root cause is untouched?
- What would a skilled diagnostician say is actually going on?

**Diagnostic Intelligence Layer** *(complete this block if `gps-ai-diagnostic-analyser` output exists for this client; skip if no diagnostic has been run)*

| Field | From analyser output |
|-------|---------------------|
| Pattern summary | [e.g. strong governance intent, data gap holding back pilots] |
| GPS-AI Stage | [ALIGN / PROVE / SCALE] |
| Tension 1 | [Name + one-sentence implication] |
| Tension 2 | [Name + one-sentence implication] |
| Tension 3 | [Name + one-sentence implication] |
| Highest-leverage intervention | [The single factor that unlocks the others] |

**Using this in the meeting:**
- Lead Section 6 (Meeting Strategy) with the highest-leverage intervention as the
  diagnostic-driven opening frame - not as data, but as a business observation:
  *"What we noticed in the assessment was..."*
- Use Tension 1 (the one most likely to resonate emotionally) as the Diagnose act
  anchor in the Conversation Architecture
- Do not present all three tensions unprompted - surface them progressively as the
  client confirms each one. This is the Challenger reframe executed with diagnostic evidence.
- If this is a post-diagnostic debrief meeting: use `gps-ai-diagnostic-analyser` Mode D
  to generate a dedicated Tension Brief for facilitation - do not rely on this section alone.

**Opportunity framing:**
- What is the cost of inaction (commercial, reputational, operational)?
- What does success look like in 90, 180, 365 days?
- Where does this engagement sit in Andrew's ALIGN → PROVE → SCALE model?

**The commercial prize:**
- Estimated engagement value (fee range)
- Strategic value beyond this engagement (referrals, case study potential, platform client)
- Pipeline risk: what happens to the relationship if this meeting goes poorly?

---

### SECTION 5 - STAKEHOLDER POWER MAP

Use this when multiple stakeholders are present or when organisational politics are relevant.
(For deep analysis, invoke `stakeholder-empathy-mapping` skill.)

**Power matrix:**

| Stakeholder | Role in Decision | Likely Support Level | Primary Concern | Engagement Strategy |
|-------------|-----------------|---------------------|----------------|-------------------|
| [Name] | Economic buyer | High / Medium / Low | [concern] | [approach] |
| [Name] | Influencer | High / Medium / Low | [concern] | [approach] |
| [Name] | Implementer | High / Medium / Low | [concern] | [approach] |

**Key dynamics:**
- Who is the economic buyer? (Budget authority - not just seniority)
- Who is the champion? (Advocate who wants this to succeed internally)
- Who is the blocker? (Skeptic, incumbent defender, or competitor ally)
- Are there hidden stakeholders not in this meeting who will influence the outcome?

---

### SECTION 6 - ANDREW'S MEETING STRATEGY

**Primary goal:** (single sentence - the one outcome that makes this meeting a success)

**Secondary goal:** (useful if primary is achieved early)

**Walk-away position:** (what is Andrew not prepared to agree to in this meeting?)

**GPS-AI stage objective:**
- ALIGN: Build enough trust and diagnostic clarity to earn the right to recommend
- PROVE: Present evidence compellingly enough to get a pilot or commitment
- SCALE: Expand scope by demonstrating strategic vision beyond current engagement

**Conversation architecture (5 acts):**
1. **Open** - establish shared agenda, confirm time, signal intent
2. **Diagnose** - ask, listen, reflect back (do not pitch yet)
3. **Reframe** - introduce the insight or perspective they don't have
4. **Vision** - paint the outcome picture with specificity
5. **Close** - agree on a concrete next step (not "I'll send some info")

**Tone calibration:**
- Peer or advisor? (Are you the expert they need, or the partner they choose?)
- Directive or collaborative? (Do they want to be guided or co-create?)
- Conservative or bold? (Is this a safe choice or a courageous one?)

---

### SECTION 7 - PSYCHOLOGICAL READINESS BRIEF

**What they are likely to be feeling walking in:**
(Anxious, hopeful, skeptical, distracted, politically pressured, burned by previous consultants)

**Identity considerations:**
- What does working with GPS-AI say about them internally? Is that good or risky for them?
- Are they advocating internally for this? If so, what do they need to justify to their peers?

**Fear inventory:**
- Fear of: wasted budget / looking foolish / disruption to their team / giving up control / being sold to
- Which fear is dominant? How does Andrew pre-empt it without being told directly?

**Motivation architecture (3 layers):**
1. **Stated motivation** - what they say they want
2. **Professional motivation** - what this achievement does for their career or standing
3. **Personal motivation** - what they actually care about as a human being

**Trust accelerators for this specific contact:**
- Evidence types that work for them: data, peer stories, lived examples, credentials
- Communication style: do they want options or a recommendation?
- Decision style: rational/analytical vs. relationship/instinct

---

### SECTION 8 - INTELLIGENCE GAPS + CRITICAL UNKNOWNS

List every significant unknown that could change the meeting strategy.
Prioritise: what must be known before entering, vs. what can be discovered in the room.

**Must-know before meeting:**

**Can discover in meeting (planned questions):**
*(Feed these into Mode 2 - Discovery Question Set)*

**Accept as unknown:**

---

### SECTION 9 - MEETING LOGISTICS + READINESS CHECKLIST

**Logistics:**
- Date, time, format (in-person / video / phone)
- Location or platform link
- Attendees confirmed
- Time allocated (and realistic conversation time if presentations are included)

**Materials to prepare:**
- [ ] One-page company overview or capability statement (if first meeting)
- [ ] Relevant case study or proof point
- [ ] Specific data, research, or insight to share (the "gift" that establishes expertise)
- [ ] Proposal or scope document (if at PROVE stage)

**Andrew's readiness checklist:**
- [ ] Know their last 3 news headlines
- [ ] Know the name and role of every person in the room
- [ ] Have one sharp insight to share that they haven't thought of
- [ ] Know what success looks like in one sentence
- [ ] Know what you will NOT commit to in this meeting
- [ ] Have a specific next-step proposal ready to close with

---

### SECTION 10 - AGENDA DESIGN + PRE-MEETING SHAPING

The most underused meeting intelligence move: shaping the agenda before the meeting starts.
Whoever writes the agenda frames the conversation.

**The proactive agenda offer:**
For any meeting where Andrew has relationship capital, send an agenda 24-48 hours ahead.

Template subject: *"Quick agenda for [Day] - [Client Name]"*

> *"Looking forward to [Meeting]. I've put together a suggested agenda to make sure
> we use the time well:*
>
> *1. Where things stand for you right now (10 min)*
> *2. [Specific topic 1] - your thoughts and mine (15 min)*
> *3. [Specific topic 2] - what this means for [outcome] (10 min)*
> *4. What makes most sense as a next step (5 min)*
>
> *Anything you'd add or shift? Happy to adjust."*

**Why this matters:**
- Andrew controls the narrative architecture before the meeting starts
- The sequence is diagnostic-first (their situation) before solution (Andrew's view)
- Sending it signals professionalism that competitors almost never demonstrate
- The question "anything you'd add or shift?" surfaces hidden agenda items early

**Agenda construction rules:**
1. Start with THEM (their situation, their priorities) - not Andrew's agenda
2. Include no more than 5 items - more is a sign of unclear thinking
3. Name outcomes, not topics: *"What makes most sense as a next step"* vs. *"Discussion"*
4. Build in decision points - every agenda should have at least one moment where a decision or direction is agreed
5. Leave 15-20% of time unallocated - the most important conversations are rarely on the agenda

**When NOT to send an agenda:**
- Highly informal first contact (an agenda can feel bureaucratic and over-formalise the conversation)
- Re-engagement after a long gap (lead with warmth, not structure)
- When you genuinely don't know enough about their priorities to set one (ask instead)

---

## BRIEF QUALITY GATE

Before delivering the brief, validate:
- [ ] Executive summary written last, placed first, ≤3 sentences
- [ ] Every unknown is flagged - no fabricated intelligence
- [ ] GPS-AI stage is explicitly identified
- [ ] Conversation architecture is clear (5 acts)
- [ ] At least one reframe or Challenger insight is embedded
- [ ] Downstream skill handoffs are flagged where relevant
