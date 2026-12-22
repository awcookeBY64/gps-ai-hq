# Post-Meeting Action Pack

> **Mode 4 - Post-Meeting Action Pack**
> Load this file when producing a debrief, next-step pack, or follow-up plan.
> Run within 2 hours of the meeting. Delay degrades quality.
> Always produces three outputs: Internal Debrief, External Follow-Up, and Next-Step Plan.

---

## STARTING FROM A TRANSCRIPT OR NOTES

If Andrew supplies a transcript or notes, or asks to "write up that call", read the whole source first. Find it in Otter (if connected) by person, organisation or date when it has not been pasted. Take every fact in Output A from the source and mark what it cannot tell you (for example, how the room felt or whether the budget holder was convinced) as "to confirm with Andrew", then ask about those gaps one at a time. Quote the client's own words in the Intelligence Harvest. The follow-up email in Output B is saved as a Gmail draft for Andrew to review and send; never send it.

---

## THE 3-OUTPUT STRUCTURE

| Output | Audience | Purpose |
|--------|----------|---------|
| **A. Internal Debrief** | Andrew only | Intelligence extraction + deal analysis |
| **B. External Follow-Up** | Client/prospect | Relationship advance + next step confirmation |
| **C. Next-Step Plan** | Andrew | Action sequencing + skill handoffs |

---

## OUTPUT A - INTERNAL DEBRIEF

### A1. Intelligence Harvest

**What we now know that we didn't before:**
(State specific facts, not impressions)

1.
2.
3.
4.
5.

**Direct quotes of highest value:**
(Their exact words - these become proposal and email language)

1. "[Quote]" - [Name], [context]
2. "[Quote]" - [Name], [context]
3. "[Quote]" - [Name], [context]

**Problems confirmed:**
(What they acknowledged as real, in their words)

**Problems suspected but unconfirmed:**
(What signals suggested but wasn't said explicitly - verify in follow-up)

**Stakeholder intelligence update:**

| Stakeholder | New insight | Revised assessment | Updated strategy |
|-------------|------------|-------------------|-----------------|
| [Name] | | Advocate / Neutral / Skeptic / Blocker | |

---

### A2. Opportunity Assessment

**Opportunity Scoring Matrix (1-5 scale):**

| Dimension | Score | Evidence |
|-----------|-------|---------|
| Problem severity (How painful is it?) | /5 | |
| Urgency (How real is the timeline?) | /5 | |
| Budget access (Is money there or findable?) | /5 | |
| Decision-maker access (Can Andrew reach the buyer?) | /5 | |
| Competitive position (How strong is GPS-AI vs. alternatives?) | /5 | |
| Champion strength (Is there someone internal advocating?) | /5 | |
| Strategic fit (Does this engagement align with GPS-AI priorities?) | /5 | |

**Total score: /35**

**Scoring guide:**
- 28-35: Priority opportunity - move fast, go full depth
- 20-27: Live opportunity - steady progression, validate unknowns
- 12-19: Nurture - keep warm, revisit in 60-90 days
- Below 12: Re-qualify - don't invest disproportionate resource

**GPS-AI stage confirmed:** ALIGN / PROVE / SCALE

**Recommended next action:** (single sentence - what is the one move that advances this most)

---

### A3. Honest Performance Review

*Anti-sycophancy section. Rate the meeting performance honestly.*

**What went well:**
1.
2.
3.

**What didn't land:**
1.
2.

**What was left unsaid that should have been asked or stated:**

**One thing to do differently next time:**

**Andrew's gut read:** (Where does this actually sit - hot, warm, cool, dead?)

---

## OUTPUT B - EXTERNAL FOLLOW-UP (Client Communication)

*This feeds directly into `email-sequence-builder` for sequenced nurture, or produces a
single follow-up communication if the relationship is at proposal stage.*

### Follow-Up Architecture

**Send within:** 4-24 hours (24 hrs max - speed signals professionalism)
**Medium:** Email (default) / LinkedIn message (if first contact, lower stakes)
**Tone:** Peer-level, warm, no selling

### 5-Section Follow-Up Email Structure

**Subject line options (A/B test where relevant):**
- Option 1: "[First name] - following our conversation today"
- Option 2: "The [key theme from meeting] question we discussed"
- Option 3: "[Specific next step agreed] - from [Andrew's name]"

**Section 1 - Appreciation + Anchoring (2 sentences)**
Acknowledge the conversation without being sycophantic.
Reference something specific they said that shows Andrew was listening.

> *"Thank you for the time today - particularly the conversation around [specific topic].
> Your point about [specific quote theme] has stayed with me."*

**Section 2 - What Andrew Heard (3-5 bullet points)**
Reflect back the key themes - shows comprehension and builds trust.
Use their language, not Andrew's.

> *"Based on our conversation, here's what I understand to be true for you right now:*
> *• [Their situation statement 1]*
> *• [Their challenge statement 2]*
> *• [Their goal statement 3]*
> *Let me know if I've missed anything important or if my read is off."*

**Section 3 - The Insight or Value Add (1-3 sentences)**
One relevant insight, data point, article, or perspective that costs Andrew nothing
but signals genuine expertise. Not promotional - genuinely useful.

> *"One thing I didn't mention in our conversation that I think is relevant:
> [insight/observation/resource]. Given what you shared about [their situation],
> I thought it was worth flagging."*

**Section 4 - Next Step Confirmation (1-2 sentences)**
Be specific. Echo what was agreed. Offer a clear path if nothing was agreed.

> *"As discussed, I'll [specific action] by [specific date/time].
> If [alternative scenario], [alternative next step]."*

**Section 5 - Open Door (1 sentence)**
Low-pressure, non-needy close.

> *"If anything comes up before then, feel free to reach out directly."*

---

### Follow-Up Sequencing Logic

**Meeting type → follow-up pathway:**

| Meeting type | Follow-up 1 (24 hrs) | Follow-up 2 (5-7 days) | Follow-up 3 (14-21 days) |
|-------------|---------------------|----------------------|-------------------------|
| First discovery | Reflection + insight | Resource or relevant content | "Where are you in your thinking?" |
| Proposal | Confirmation + summary | Use `proposal-generator` Phase 4 (Day 1, 3, 7, 14, 21) for the whole proposal follow-up sequence | See Phase 4 |
| Existing client review | Summary + action items | Delivery confirmation | Check-in on value perception |
| Re-engagement | Re-anchor + insight | Next step confirmation | Light follow-up if no response |
| Board/executive | Executive summary doc | Next meeting proposal | Governance framework offer |

*For sequences of 3+ emails, invoke `email-sequence-builder` with the context from this pack.*

---

## OUTPUT C - NEXT-STEP PLAN

### Immediate Actions (Within 48 hours)

| Action | Owner | Deadline | Priority |
|--------|-------|----------|---------|
| Send follow-up email | Andrew | [date] | Critical |
| [Specific intel research] | Andrew | [date] | High |
| [Internal debrief note in Notion] | Andrew | [date] | High |

### Short-term Actions (Next 7 days)

| Action | Owner | Deadline | Notes |
|--------|-------|----------|-------|
| | | | |

### Skill Handoffs

| Need identified | Skill to invoke | When |
|----------------|----------------|------|
| Proposal required | `proposal-generator` | If scored 20 or more out of 35 (Live or Priority) and the next step is a proposal |
| Follow-up after a proposal is sent | `proposal-generator` Phase 4 | Proposal out, no decision yet |
| Engagement has finished | Mode 8 Engagement Close-out | Project, pilot or retainer delivered |
| Stakeholder mapping needed | `stakeholder-empathy-mapping` | If political complexity flagged |
| Email sequence needed | `email-sequence-builder` | If nurture sequence > 2 emails |
| Thought leadership to share | `thought-leadership-writer` | If content gap identified as trust builder |
| AI governance discussed | `iso-42001-implementation` | If governance or regulated sector flagged |
| GTM strategy surfaced | `gtm-strategy-mastery` | If market positioning or channel work needed |

### Pipeline Update

**CRM note (Notion/pipeline):**
Write a 3-sentence pipeline note in this format:
1. What stage is this at?
2. What is the single most important thing Andrew learned?
3. What is the specific next action and deadline?

---

## POST-MEETING COMMUNICATION - RED FLAGS

Do not send the follow-up if any of these are true:

- **You don't know what you're following up on** - go back to the immediate capture first
- **The email is longer than 250 words** - cut it; long emails signal uncertainty
- **There is no specific next step in the email** - this makes it a social gesture, not a business advance
- **You're CCing people who weren't in the meeting without permission** - always ask first
- **You're sending a generic template** - if it doesn't reference the actual conversation, don't send it

---

## DEBRIEF TIMING GUIDE

| Time since meeting | Action | Quality impact |
|-------------------|--------|---------------|
| 0-30 minutes | Immediate capture (see live meeting framework) | Highest fidelity |
| 30 min - 2 hours | Full internal debrief (Output A) | High fidelity |
| 2-8 hours | Follow-up email (Output B) | Optimal send window |
| 8-24 hours | Next-step plan (Output C) | Good |
| 24-48 hours | Reduced recall - flag gaps explicitly | Acceptable |
| 48+ hours | Significant degradation - note what's reconstructed | Lower quality - flag |

---

## Trust Equation + Account Development (Existing Clients)

*Apply this section for meetings with current clients. Source: David Maister, The Trusted Advisor.*

### The Trust Equation

**Trust = (Credibility + Reliability + Intimacy) ÷ Self-Orientation**

| Component | What it means | Andrew's lever |
|-----------|--------------|---------------|
| **Credibility** | They believe what you say | Specific, evidence-backed claims; admitting uncertainty rather than bluffing |
| **Reliability** | You do what you say you'll do | Every commitment tracked; follow-through is non-negotiable |
| **Intimacy** | They feel safe being honest with you | Asking the uncomfortable questions; sharing your honest view, not just what they want to hear |
| **Self-Orientation** | How focused you appear on yourself vs. them | The denominator - everything else divided by this |

**The single biggest trust killer:** Self-orientation.
Consultants who talk about themselves, their methodology, their credentials, and their
other clients constantly - before understanding this client's situation - destroy trust
faster than any mistake in delivery.

**Post-meeting trust audit:**
- Did Andrew talk about GPS-AI more than he talked about their situation?
  If yes: self-orientation too high - recalibrate next conversation
- Did Andrew admit one thing he didn't know or was uncertain about?
  If no: credibility was potentially over-stated - vulnerability creates trust
- Did Andrew follow through on every small commitment from the last meeting?
  If no: reliability deficit exists - must address explicitly in this meeting
- Did Andrew ask the question that nobody else in their world asks them?
  If no: intimacy is shallow - go deeper next time

### Account Development Framework

For existing client meetings, assess where the relationship sits on the trusted advisor spectrum:

| Level | Description | What client says | Andrew's focus |
|-------|-------------|-----------------|---------------|
| **1 - Vendor** | Transactional; hired for a specific deliverable | "They do our AI training" | Expand from deliverable to outcomes |
| **2 - Expert** | Consulted for specific expertise | "They know AI governance" | Expand breadth; connect problems |
| **3 - Advisor** | Proactively consulted before decisions | "Let's run this past Andrew first" | Introduce strategic perspective |
| **4 - Trusted Advisor** | Part of the inner circle; full context access | "Andrew's one of us" | Sustain; protect; refer |

**The expansion conversation:**
*"There's something adjacent to what we've been working on together that
I've been thinking about - not as a pitch, just a conversation I think would
be valuable. Can I take 10 minutes to share it with you?"*

*This only works if Andrew is already delivering well on the current engagement.*
*Expansion without credibility is just selling.*

---

## AFTER-ACTION LEARNING LOOP

Run this section quarterly, not after every meeting. Review the pattern, not just the instance.

### The Meeting Performance Audit (Quarterly)

Pull the last 10-15 meeting debriefs and look for patterns:

**Win/loss pattern:**
- Which meeting types are producing the most pipeline advancement?
- Which meeting types consistently stall or require rescue?
- Is there a pattern in the meetings where next steps are vague?

**Question quality pattern:**
- Which questions consistently generate high-quality responses?
- Which questions get short, closed answers? (Signals wrong question or wrong timing)
- Are there questions Andrew hasn't asked but should start asking?

**Objection pattern:**
- What are the 3 most common objections appearing across meetings?
- Which have strong responses? Which need development?
- Are there objections Andrew is avoiding (signalling discomfort)?

**Persona pattern:**
- Which meeting situations are Andrew's strongest?
- Where does confidence drop? (Discovery? Negotiation? Board-level?)
- Where is the skill gap that most affects outcomes?

### The Three Metrics That Matter

*Track these 3 across all meetings over time:*

1. **Next-step conversion rate:** % of meetings that produce a specific agreed next step
   - Benchmark: ≥75% for warm relationships, ≥50% for first meetings
   - If below benchmark: close methodology needs work

2. **Stage advancement rate:** % of meetings that move the opportunity forward in GPS-AI stages
   - If stalling at ALIGN: diagnostic depth or trust insufficient
   - If stalling at PROVE: evidence and case studies need strengthening
   - If stalling at SCALE: executive access or stakeholder alignment gap

3. **Proposal conversion rate:** % of meetings where a proposal was requested, resulting in a signed engagement
   - If < 30%: Andrew is proposing to unqualified opportunities
   - If > 70%: Andrew is qualifying well and proposing late (ideal)

---

## OPPORTUNITY PIPELINE HEALTH CHECK

Ask these 5 questions about every opportunity post-meeting:

1. **Can I name the economic buyer?** (If no - not a real opportunity yet)
2. **Do I know the cost of inaction for them?** (If no - discovery is incomplete)
3. **Is there a timeline that creates genuine urgency?** (If no - it will drift)
4. **Do I have a champion inside the organisation?** (If no - high political risk)
5. **Have I agreed on a specific next step with a date?** (If no - restart the close)

Score 5/5: Advance with full resource.
Score 3-4: Advance with targeted gap-filling.
Score below 3: Re-qualify before investing further time.
