**GPS-AI**

~~~note
Growth & Profit Solutions AI
~~~

AI-Ready Australia

SMS Production Bible v2.3

| Version: | v2.4 - corrections and decisions (10 October 2026) |
|---|---|
| Supersedes: | v2.3 - First Peoples integration + cost optimisation (10 June 2026) |
| Prepared by: | Andrew Cooke, Managing Director - GPS-AI |
| Scope: | All SMS sequences, variants, branches, and keyword handlers |
| Status: | Production-ready subject to the legal check of the STOP, opt-in and close wording - FP integration + Lever 2/3 cost optimisation applied; AIATSIS external review recommended before government-partnership pilot |
| Classification: | GPS-AI Confidential |

## Executive Overview

AI-Ready Australia is Australia's first SMS-delivered AI literacy micro-course, modelled on the US Department of Labor's Make America AI-Ready programme. This production bible is the single authoritative source for all message content, branching logic, keyword handlers, and operational specifications for the course.

### What This Document Is

This document contains every SMS message, system response, and routing rule required to operate the full AI-Ready Australia course. It covers:

- 7-day core curriculum: all blocks, MCQ scripts, and BONUS content for Days 1-7
- Day 3 sector variants: 10 sector versions (Healthcare/Aged Care, Construction/Trades, Financial Services, Retail/Hospitality with a Tourism and Hospitality extension, Education/RTO, Legal, Resources and Mining, Manufacturing, Agriculture, Government and Not-for-Profit) plus the Generic fallback
- Day 5 branching: two variants of Block 3 depending on whether the learner completed the Day 4 DONE task
- Day 0 welcome sequence: enrolment confirmation, sector intake, and warm-up content
- COMPLETE message suite: post-completion conversion messages for standard and employer variants, plus option handlers and follow-up
- All nudge messages: 7 day-specific nudges plus a Day 3 nudge for each sector variant and the Generic fallback
- All keyword handlers: STOP, PAUSE, RESUME, CONTINUE, RESTART, HELP, DONE, DEFAULT, and edge cases
- DROP-RECOVERY protocol: re-engagement and compassionate close sequences
- Post-completion nurture: email sequence outline (Days 8, 12, 18)

### How to Use This Document

Each message block is shown with its character count, SMS segment count, and GSM-7 compliance status. All messages in this document are GSM-7 compliant - no Unicode characters are present. Platform configuration staff should load messages exactly as written, paying attention to:

- System notes (in italic below each message): these contain routing logic, dynamic field substitution requirements, and automation specifications
- [PLACEHOLDER] markers: these must be resolved before go-live (URLs, support email, dynamic day numbers)
- DONE_DAY4 flag: this system variable must be tracked to enable Day 5 Variant A/B routing

### Compliance Status

| Area | Status | Notes |
|---|---|---|
| GSM-7 encoding | COMPLIANT | All messages verified. Em dashes replaced with hyphens throughout. |
| Spam Act 2003 | COMPLIANT | STOP stops all messages at once and completes the unsubscribe automatically after 24 hours unless the learner replies PAUSE - inside the ACMA requirement to action unsubscribes within 5 working days. Opt-in via web form only. |
| Privacy Act 1988 | COMPLIANT | No personal data in message content. Data handling per Twilio + Mailchimp privacy policies. |
| ACMA Sender ID | ACTION REQUIRED | CRITICAL: Register before 1 July 2026 enforcement deadline. Sender ID: AI-Ready-AU (pending). |
| First Peoples variant | INTERNAL QA PASS | Four amended sector variants (Healthcare, Govt/NFP, Construction, Education) and universal Day 6/7 changes passed internal AIATSIS Code of Ethics 2020 QA (10 June 2026). External AIATSIS review and First Peoples co-design recommended before any government-partnership pilot. Three positive-framing BONUS messages added (FP-07/08/09). |
| Short code | NOT YET REQUIRED | Register when volume exceeds 200 learners per month. Moving to short code cuts blended cost about 75 per cent (see Cost Breakdown, 10 June 2026). |

## Change Log

### v2.4 - Corrections and decisions (10 October 2026)

Prepared by Claude from the Fix List of 10 October 2026 as tracked changes; reviewed and accepted by Andrew on 10 October 2026. The v2.3 file is kept unchanged.

Corrections: version lines; sector and nudge counts in the overview; STOP compliance wording (5 working days); Blocks 1-2 target 380-459 (three segments hold 459 characters); QA list updates; registry footer; WA mine safety regulator note; old Government / Local Council variant and its nudge marked archived.

Rewrites: Legal Blocks 1 and 2 and Resources Block 2 brought to 3 segments (Resources is a protected example and needs written approval); Day 6 nudge aligned to the four-question check; compassionate close wording (legal check); new DEFAULT reply for Day 4; RESTART confirmation.

Decisions (accepted by Andrew): pilot cost rate AUD $0.092 per segment; nudge 24 hours after Block 3 with no answer to the day's task; web-form-only opt-in; close 7 days after the drop-recovery message; employer variant routed by a "leads a team" form answer; Day 7 non-responders receive COMPLETE; Tourism via the web form; STOP or UNSUBSCRIBE anywhere in a reply treated as STOP. Still open: legal check of the STOP, opt-in and close wording; confirm the blended cost per learner (AUD $5.94 or about $6.25).

Labels: 162 character or segment labels recounted from the message text.

### v2.3 - First Peoples Integration + Cost Optimisation (10 June 2026)

This release integrates First Peoples content across the universal and sector tracks, applies two verified cost-reduction levers, and corrects segment labelling that was inconsistent in v2.1. Net effect on average cost per learner: a small saving of about AUD $0.074. Full verified costings are in the Cost Breakdown and Reconciliation (10 June 2026) and the Change Supplement.

FP-01 Day 6 Block 1: three-question evaluation framework becomes four-question (adds 'Does it treat all people fairly?'). Tightened to 3 segments. Universal.

FP-02 Day 7 Block 2: adds Indigenous Data Sovereignty sentence; Air Canada tribunal case moved to the Day 7 BONUS. Block drops from 4 to 3 segments - a saving for every learner. Universal.

FP-03 Day 3 Healthcare Block 2: AHPRA accountability extended to community context. Stays 4 segments. Sector.

FP-04 Day 3 Govt/NFP Block 1: DTA framework extended to DISR AI Safety Standard and Indigenous Data Sovereignty. Stays 4 segments. Sector.

FP-05 Day 3 Construction Block 2: adds on-Country and community-worksite cultural context. Moves from 3 to 4 segments (+AUD $0.092, Construction learners only). Sector.

FP-06 Day 3 Education/RTO Block 2: ASQA accountability extended to learner context. Moves from 3 to 4 segments (+AUD $0.092, Education learners only). Sector.

FP-07 / FP-08 / FP-09: three new opt-in SECOND BONUS messages (Govt/NFP, Healthcare, Agriculture) with positive, community-governed framing of First Nations AI. 3 segments each, charged only when a learner requests a second BONUS on Day 3.

Lever 2 (cost optimisation): the four genuine 4-segment universal blocks (Day 6 B1, Day 6 B2, Day 7 B1, Day 7 B2) tightened to 3 segments with no loss of teaching content or protected elements. Day 4 B1/B2 also reworded for clarity (already 3 segments). Net saving about 3 segments per completer.

Lever 3 (cost optimisation): Day 0 Message 2 (sector intake) is skipped for web-form enrolees who select their sector online, saving about AUD $0.20 per web-enrolled learner. SMS opt-ins still receive Message 2.

Segment-label correction: several Block 1/Block 2 messages were mislabelled in v2.1 (some understated, e.g. Day 6 B1 labelled 3 segs but genuinely 4; some overstated, e.g. Day 4 B2 labelled 479/3). All segment counts in v2.3 are re-derived from the GSM-7 rule and verified by direct character count.

Compliance: First Peoples variant row updated to record internal AIATSIS Code of Ethics 2020 QA pass (10 June 2026); external AIATSIS review and First Peoples co-design recommended before any government-partnership pilot.

v2.3.1 - Message Segment Reduction (10 June 2026)

Incorporates 25 of the 26 verified message rewrites from the Segment-Reduction Review (EASY + MEDIUM). Each rewrite was measured by direct character count and confirmed to drop exactly one GSM-7 segment while preserving the messaging, sequencing, learning, and clarity. Changes are almost all mechanical: removal of inter-block double spaces and minor word-level tightening.

Day 7 Correct-answer script: REVIEWED but DELIBERATELY UNCHANGED at 2 segments. Reducing it to 1 segment required dropping 'or speed', which would have weakened the teaching that neither quality nor speed overrides the privacy/policy gate. Held at Andrew's instruction.

Verified saving: 25 segments removed across the message set. Universal completer path now saves 5 segments per learner (about AUD $0.46 at mid rate); blended cohort about 4.53 segments (about AUD $0.42 per enrolled learner). Blended cost per learner moves from about AUD $6.67 to about AUD $6.25. These savings are additional to Levers 2 and 3 above.

Rationale record: AI-Ready-Australia-Segment-Reduction-Review.docx holds the full original-vs-modified comparison and three-pass review for every message.

### v2.0 - May 2026 (This Document)

Supersedes: v1.0 Production Bible (March 2026). This version is a comprehensive rewrite applying all recommendations from the GPS-AI SMS Sequence Optimisation Report (May 2026). Three independent review passes and a fresh-eyes review were completed before this version was finalised.

| Change area | v1.0 | v2.0 | Rationale |
|---|---|---|---|
| B1/B2 character targets | 500-650 chars (4-5 segs) | 380-480 chars (3 segs) | Optimisation Report Priority 2: ~25% cost saving with negligible quality impact. |
| B3 character targets | 280-420 chars | 280-360 chars (2-3 segs) | Tightened where padding existed without reducing MCQ scenario clarity. |
| COMPLETE message em dash | Em dash present - non-compliant | Replaced with hyphen - GSM-7 clean | Optimisation Report Priority 1: encoding compliance. |
| All messages | Some em dashes and curly quotes present | Full GSM-7 audit applied | Potentially doubled segment cost on non-compliant messages. |
| Day 1 HELP/STOP reminder | Embedded in Block 1 text | Separate append block (d1_b1_keywords) | Cleaner structure; makes it easier to confirm presence in QA. |
| Day 4 A/B/C redirect | Routed to DEFAULT | New specific handler (d4_mcq_redirect) | More contextual response when learner replies A/B/C instead of DONE. |
| Day 5 A/B/C acknowledge | Not specified | New specific handler (d5_abc_redirect) | Confirms learner's move choice before DONE. |
| Post-completion handler | Not specified | New handler (kw_post_completion) | Handles any inbound message after course completion. |
| RESUME invalid reply | DEFAULT handler | New specific handler (kw_resume_invalid) | More contextual than DEFAULT when in PAUSE state. |
| Drop-recovery YES handler | Not specified | New handler (drop_yes) | Confirms re-engagement before resuming delivery. |
| D0 warm-up target | <350 chars (3 segs) | <280 chars (2 segs) | Optimisation Report Priority 4: one segment saved on one-time send. |
| Sector variants (Day 3) | Some blocks over 500 chars | All blocks within 380-480 char target | Applied tightening pass to all 7 sector variants. |

### v1.0 - March 2026 (Superseded)

Original production bible. Key milestones: Day 6 MCQ revised (retail award scenario replaced dual-answer construction safety flaw). Days 6-7 individual wrong-answer scripts introduced. Day 1 Block 2 job-language reframe. Day 3 Block 1 threat-framing removal.

### Review Pass Summary (v2.0)

| Pass | Focus | Key findings | Changes made |
|---|---|---|---|
| Pass 1 | Content completeness and GSM-7 compliance | Em dash in COMPLETE message. Missing Day 4/5 A/B/C redirect handlers. Missing post-completion and RESUME-invalid handlers. | Em dash fixed. Four new handlers added. Full encoding audit applied. |
| Pass 2 | Voice, tone, and pedagogy | Day 5 "practise" (British English) confirmed. HELP keyword confirmed in D4 B1 only. All nudges lead with content, not absence. | Confirmed "practise" (not "practice"). Verified banned phrases absent. British English throughout. |
| Pass 3 | Structural integrity and MECE coverage | All branches covered including DONE outside D4-D5, BONUS repeat, and learner messages after course complete. | drop_yes handler added. kw_done_other clarified. kw_post_completion added. |
| Fresh Eyes | Usability as a production document | Compliance table and placeholder list needed at front. System notes need to be distinguishable from message content. | Executive overview revised. Compliance table added. Italic system notes applied throughout. |

## Platform and Technical Standards

### Primary Platform

| Item | Specification |
|---|---|
| Primary SMS platform | Twilio (primary). Sinch MessageMedia (secondary/backup). |
| CRM | Mailchimp. Fields: preferred_delivery_time (HH:MM), state, timezone (IANA string). |
| Sender ID | To be registered with ACMA before 1 July 2026. Enforcement begins 1 July 2026. |
| Short code | Register when volume exceeds 200 learners per month. |
| Smart Encoding | ON. Forces GSM-7 where possible. All messages in this document are GSM-7 clean. |
| Delivery time | Set at enrolment (not Day 0 SMS). State dropdown drives timezone (IANA string). Time picker: 15-minute increments, 6am-9pm. Default: 8am local time. |
| DST handling | Twilio re-derives UTC per send date. No manual adjustment needed. |
| Delivery timing | Time-triggered progression model. Next day's messages send at learner's preferred time. |

### SMS Encoding Standards

**GSM-7 ENCODING REQUIREMENT**

~~~note
GSM-7 RULE: All messages in this production bible are GSM-7 compliant. Smart Encoding must be ON in Twilio to enforce this automatically.
If Smart Encoding is OFF: any Unicode character (em dash, curly quote, ellipsis character) forces the entire message into UCS-2 encoding, replacing 153-char/segment with 67-char/segment. A 450-char message costs 3 GSM-7 segments or 7 UCS-2 segments.
PROHIBITED in all message content: em dashes, en dashes, curly/smart quotes (single or double), ellipsis character, bullet character, non-breaking space.
~~~

| Message type | Target (chars) | GSM-7 segs | Hard ceiling |
|---|---|---|---|
| B1 - Hook + Concept | 380-459 | 3 | 1,200 |
| B2 - Example + Insight | 380-459 | 3 | 1,200 |
| B3 - Challenge / MCQ | 280-360 | 2-3 | 1,200 |
| BONUS (opt-in) | 280-400 | 2-3 | 600 |
| Nudge messages | 160-280 | 1-2 | 300 |
| MCQ correct/wrong (D1-5) | <200 / <260 | 1-2 | 320 |
| MCQ wrong (D6-7, per option) | <320 | 2 | 400 |
| COMPLETE message | <420 | 3 | 500 |
| Option A/B/C handlers | <200 | 1-2 | 280 |
| All keyword handlers | <200 | 1-2 | 280 |
| Day 0 messages | <280 | 1-2 | 400 |

### Routing Architecture

| Event | System action | Message sent |
|---|---|---|
| Learner sends A/B/C (correct) | Record MCQ response. Continue schedule. | Correct-answer script |
| Learner sends A/B/C (wrong) | Record MCQ response. Continue schedule. | Wrong-answer script (D1-5: combined; D6-7: per option) |
| No answer to the day's task within 24hr of B3 (A, B or C; DONE on Day 4 and Day 5 Variant A) | NUDGE fires once. Schedule continues. | Day-specific nudge message |
| Learner sends DONE (D4 or D5) | Record DONE flag. Continue schedule. | DONE-ACK for that day |
| Learner sends DONE (other days) | No action on DONE flag. | DEFAULT handler |
| Learner sends BONUS | Record BONUS sent today. | Day-specific BONUS content |
| Learner sends BONUS (second time same day) | No action. | REPEAT-HANDLER |
| Learner sends PAUSE | Record {pause_date, last day, last block}. Suspend schedule. | PAUSE-ACK |
| Learner sends RESUME (<= 30 days) | Check pause duration. | RESUME-CHOICE |
| Learner sends RESUME (> 30 days) | Route to DROP-RECOVERY. | DROP-RECOVERY re-engagement attempt |
| Learner sends STOP | Mark STOP-PENDING. Suspend schedule. 24hr hold. | STOP-ACK with PAUSE alternative |
| Learner sends HELP | No change to schedule. | HELP handler with dynamic day number |
| Learner sends any unrecognised input | No change to schedule. | DEFAULT handler |
| 30+ days inactive (drop) | Trigger DROP-RECOVERY. | DROP-RECOVERY re-engagement attempt |
| No Day 7 answer 24hr after the Day 7 nudge | Send the COMPLETE suite (standard or employer variant). | COMPLETE message |
| Course complete + learner sends message | No action. | POST-COMPLETION handler |

## Day 0 - Welcome Sequence

Three messages firing on opt-in confirmation (sequence: M1 immediately, M2 90 seconds later, M3 3 minutes after M2). Pilot decision (v2.4): opt-in is by web form only. The form captures consent, sector, delivery time, state and whether the learner leads a team, so only Messages 1 and 3 are sent. Message 2 and the sector intake handlers below are not used in the pilot; keep them for any later SMS opt-in route.

v2.3 cost note (Lever 3): For web-form enrolees who select their sector online, skip Message 2 entirely - send Messages 1 and 3 only. This saves about AUD $0.20 per web-enrolled learner (2 outbound segments plus one inbound reply avoided). Message 2 and the sector intake handlers below apply only to SMS opt-ins who did not select a sector on the web form.

**MESSAGE 1 - Enrolment Confirmation   137 chars | 1 seg | GSM-7**

~~~text
You're enrolled in AI-Ready Australia. Day 1 arrives tomorrow at [TIME].
7 days, 10 minutes a day.
Reply STOP to unsubscribe at any time.
~~~

*System inserts learner's selected delivery time. [TIME] must be resolved before send.*

**MESSAGE 2 - Sector Intake (11 options, fires 90 seconds after Message 1)   291 chars | 2 segs | GSM-7**

~~~text
To personalise Day 3 to your industry, reply with a number: 1. Healthcare or aged care 2. Construction or trades 3. Finance or insurance 4. Retail or hospitality 5. Education or training 6. Legal services 7. Resources or mining 8. Manufacturing 9. Agriculture 10. Government or NFP 11. Other
~~~

*NOTE v2.1 CHANGE: Expanded from 7 to 11 options. Sectors 6-10 are new. 11=Other routes to Generic. System: await reply before Message 3. If no reply within 4 hours: assign Generic, proceed to Message 3.*

Sector Intake Confirmation Handlers (11 sectors)

One of these fires immediately when learner replies with a sector number. Routing is recorded and used on Day 3.

**SECTOR CONFIRM - 1: Healthcare / Aged Care   79 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in healthcare and aged care. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 2: Construction / Trades   78 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in construction and trades. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 3: Finance / Insurance   73 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in financial services. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 4: Retail / Hospitality   77 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in retail and hospitality. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 5: Education / Training   77 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in education and training. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 6: Legal Services   69 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in legal services. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 7: Resources / Mining   75 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in resources and mining. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 8: Manufacturing   68 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in manufacturing. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 9: Agriculture   66 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in agriculture. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 10: Government / Not-for-Profit   95 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 covers AI in government and the not-for-profit sector. See you tomorrow morning.
~~~

**SECTOR CONFIRM - 11: Other (routes to Generic)   98 chars | 1 seg | GSM-7**

~~~text
Got it - Day 3 uses examples relevant across most Australian workplaces. See you tomorrow morning.
~~~

**SECTOR INTAKE - UNRECOGNISED REPLY (v2.1 updated handler)   118 chars | 1 seg | GSM-7**

~~~text
Not sure what to do with that. To personalise Day 3, reply with a number from 1 to 11. Reply HELP to see all commands.
~~~

*Send once. If second reply is also unrecognised: assign Generic. Do not ask a third time.*

**MESSAGE 3 - Warm-Up Content   262 chars | 2 segs | GSM-7**

~~~text
Before your first lesson tomorrow: AI already knows the pattern of how Australians write emails, structure reports, and answer compliance questions. It learned from millions of examples. That is all it is doing - pattern-matching at scale. Worth keeping in mind.
~~~

*Fires after sector confirmation (or after 4hr intake timeout). Sets peer voice, not teacher voice. No keywords, no instructions.*

### Sector Routing Table (11 options - v2.1)

| Reply | Sector assigned | Day 3 variant |
|---|---|---|
| 1 | Healthcare / Aged Care | Healthcare variant |
| 2 | Construction / Trades | Construction variant |
| 3 | Finance / Insurance | Financial Services variant |
| 4 | Retail / Hospitality | Retail variant |
| 5 | Education / Training | Education/RTO variant |
| 6 | Legal Services | Legal Services variant (NEW v2.1) |
| 7 | Resources / Mining | Resources and Mining variant (NEW v2.1) |
| 8 | Manufacturing | Manufacturing variant (NEW v2.1) |
| 9 | Agriculture | Agriculture variant (NEW v2.1) |
| 10 | Government / Not-for-Profit | Government and NFP variant (NEW v2.1) |
| 11 or unrecognised | Generic | Generic fallback variant |
| Invalid (second time) | Generic | Assign Generic. Do not ask a third time. |
| 4hr timeout (no reply) | Generic | Assign Generic. Proceed to Message 3. |

Web form only (v2.4): Tourism and Hospitality routes to the Tourism and Hospitality variant. It has no SMS menu number.

## Day 1 - What AI Actually Is

| Bloom's level | Spaced retrieval | Keyword reminders this day |
|---|---|---|
| Remember | None | STOP, PAUSE (in B1) |

**DAY 1 - BLOCK 1: Hook + Concept   400 chars | 3 segs | GSM-7**

~~~text
AI is already part of how you work - you just might not have noticed.
Autocomplete on your phone, episode recommendations after streaming, maps rerouting around accidents. All AI.
What they share: finding patterns in enormous amounts of data, then predicting what comes next. That is it. Pattern recognition at scale.
AI has never understood a word it has produced. It has only ever matched patterns.
~~~

*Bloom's: Remember. Emotional arc: Curious, slightly sceptical -> mildly surprised, curious. No BONUS prompt in B1 - add in B3 or correct-answer script. STOP/PAUSE keywords: mention in B1 on Day 1 only. Note: STOP/PAUSE included below as a separate line.*

**DAY 1 - BLOCK 1: Keyword Footer (append to Block 1 only)   58 chars | 1 seg | GSM-7**

~~~text
Reply PAUSE to save your place. Reply STOP to unsubscribe.
~~~

*Append to Block 1 on Day 1 only. HELP and STOP mentioned once at the start of the course only (per keyword frequency rules).*

**DAY 1 - BLOCK 2: Example + Insight   453 chars | 3 segs | GSM-7**

~~~text
Here is what that looks like. A spam filter reads millions of emails to learn what makes one spam. When yours arrives, it matches patterns against what it learned. It has never read an email - only matched patterns. Generative AI works the same way. Trained on billions of documents, it predicts the most likely next word, then the next, then the next. It produces the statistically probable response. That is why it looks like understanding. It is not.
~~~

**DAY 1 - BLOCK 3: Challenge / MCQ   297 chars | 2 segs | GSM-7**

~~~text
A colleague forwards an AI-generated briefing note. The writing is fluent, the layout professional. Which question matters most before you send it to your manager? A. Did the AI use the correct format? B. Is the information accurate? C. Would I have been faster writing it myself? Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test passed: A is about format (not accountability), C is about speed (irrelevant to whether to send). B is the unambiguous correct answer.*

**DAY 1 - BONUS   304 chars | 2 segs | GSM-7**

~~~text
The term for AI producing wrong information confidently is hallucination. Not a glitch - what happens when a pattern-prediction system fills a gap it does not know. It generates the statistically probable answer, not the true one. Day 2 covers how to spot it and what it means for how you use AI at work.
~~~

*Trigger: learner replies BONUS after Block 1 or later. Fires once per day maximum.*

**DAY 1 - MCQ CORRECT ANSWER SCRIPT   151 chars | 1 seg | GSM-7**

~~~text
That is it. Format and speed both matter - but accuracy is what you are accountable for. Day 2 covers what AI gets wrong and why. Reply BONUS for more.
~~~

**DAY 1 - MCQ WRONG ANSWER SCRIPT (Days 1-5: one script covers all wrong options)   153 chars | 1 seg | GSM-7**

~~~text
B is the one. Format and speed matter, but accuracy decides whether the document goes out at all. Verifying is your job, not the AI's. Day 2 covers this.
~~~

## Day 2 - What AI Gets Wrong

| Bloom's level | Spaced retrieval | Keyword reminders this day |
|---|---|---|
| Understand | None | None |

**DAY 2 - BLOCK 1: Hook + Concept   457 chars | 3 segs | GSM-7**

~~~text
AI can be confidently wrong. Not occasionally - structurally. The technical term is hallucination: the AI produces text that sounds authoritative and correct but is fabricated.
It happens because AI does not retrieve facts from a database. It predicts what text should come next. When it does not know something, it does not say so - it generates the most plausible-sounding answer it can.
The confidence in the writing is a style. Not a signal of accuracy.
~~~

*Bloom's: Understand. Tone: intellectually honest, careful. Avoid fear-mongering and over-reassurance.*

**DAY 2 - BLOCK 2: Example + Insight   447 chars | 3 segs | GSM-7**

~~~text
An airline's chatbot gave a customer incorrect information about bereavement fares. The customer relied on it. When the airline tried to disclaim responsibility, a tribunal ruled the company accountable for what its AI said.
The AI was not lying - it produced the most plausible-sounding answer it could. It happened to be false.
When you use AI for work, you inherit accountability for its outputs. Checking before you pass it on is not optional.
~~~

*Protected element: Air Canada / airline tribunal case. Do not alter this example without written approval.*

**DAY 2 - BLOCK 3: Challenge / MCQ   287 chars | 2 segs | GSM-7**

~~~text
You ask AI to summarise a research paper for a report. The summary looks thorough and well-referenced. The safest next step is: A. Check it against the original paper before including it B. Trust it - AI rarely fabricates citations C. Ask the AI to check its own summary Reply A, B, or C
~~~

*Correct answer: A. B is clearly wrong (AI does fabricate citations). C is wrong (AI cannot verify its own outputs). Dual-correct-answer test: passed.*

**DAY 2 - BONUS   284 chars | 2 segs | GSM-7**

~~~text
Three ways to check AI output: (1) Verify facts, names, and dates against a primary source. (2) Search for cited sources - AI invents references that do not exist. (3) Ask follow-ups - a hallucinating AI often contradicts itself. The more confident it sounds, the more worth checking.
~~~

**DAY 2 - MCQ CORRECT ANSWER SCRIPT   157 chars | 1 seg | GSM-7**

~~~text
Right. AI fabricates sources regularly - plausible citations for papers that do not exist. Always check the original. Day 3 shows how this plays out at work.
~~~

**DAY 2 - MCQ WRONG ANSWER SCRIPT   253 chars | 2 segs | GSM-7**

~~~text
A is the one. AI fabricates sources - one of its most consistent failure modes. Plausible citations for papers that do not exist. AI also cannot check its own work (C does not help). Always verify against the source. Day 3 brings this to your workplace.
~~~

## Day 3 - AI in Your Industry

Day 3 is personalised to the learner's sector. Use the 11-option routing table from Day 0 to select the correct variant. If no sector is captured: use the Generic fallback. All variants include spaced retrieval of the Day 1 pattern-recognition definition. Variants 6-10 are new in v2.1 and require au-sector-content-specialist review before pilot.

| Bloom's level | Spaced retrieval | Variants available (v2.1) |
|---|---|---|
| Understand | Day 1 - Pattern recognition definition | Healthcare, Construction, Financial Services, Retail, Education/RTO, Legal (NEW), Resources/Mining (NEW), Manufacturing (NEW), Agriculture (NEW), Government/NFP (NEW), Generic (updated) |

### GENERIC FALLBACK v2.1 (updated MCQ scenario - use when no sector captured)

**DAY 3 GENERIC - BLOCK 1 v2.1 (tightened to 380-480 target)   453 chars | 3 segs | GSM-7**

~~~text
On Day 1, you saw that AI is a pattern engine - predicting outputs from patterns across billions of examples. Today: what that means for real Australian workplaces.
AI is in ordinary jobs right now - not experimental pilots. Most common uses: drafting documents, reviewing text against criteria, summarising long inputs, and flagging inconsistencies in large data sets. All use the same core capability: finding patterns faster than any person can scan.
~~~

**DAY 3 GENERIC - BLOCK 2 v2.1 (tightened to 380-480 target)   416 chars | 3 segs | GSM-7**

~~~text
A team leader at a Sydney firm uses AI to draft the weekly project status update from meeting notes. Nine minutes instead of 50. They review it, adjust a few things, and send it.
Same person uses AI to cross-check a supplier contract against a clause list. Ten minutes to review the AI summary instead of two hours.
Neither replaced a decision. Both freed time for actual work. Accountability stayed with the person.
~~~

**DAY 3 GENERIC - BLOCK 3 v2.1 (new accountability MCQ)   351 chars | 3 segs | GSM-7**

~~~text
A colleague says: "I use AI for everything now - I barely check the outputs."
The most important risk they are taking is:
A. Their productivity - reviewing AI output takes longer than doing it manually
B. Their accountability - they are passing on content they have not verified
C. Their privacy - AI stores everything they send to it
Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test: A is factually incorrect (review is faster than from scratch). C is a real risk but secondary. B is the primary accountability risk from Day 2 framing.*

**DAY 3 GENERIC - BONUS v2.1   239 chars | 2 segs | GSM-7**

~~~text
In 2024, the Productivity Commission found AI adoption in professional services could reduce administrative time by 15-25% in roles with high documentation loads. The benefit depends on how well outputs are reviewed - not on the AI itself.
~~~

**DAY 3 GENERIC - MCQ CORRECT ANSWER SCRIPT v2.1   228 chars | 2 segs | GSM-7**

~~~text
Right. AI generates plausible output - not verified output. Without review, errors pass through undetected. Accountability stays with the person who sent it. Tomorrow: how to write prompts that get better results from the start.
~~~

**DAY 3 GENERIC - MCQ WRONG ANSWER SCRIPT v2.1   392 chars | 3 segs | GSM-7**

~~~text
B is the one. AI does not flag its own errors - it produces confident, plausible output regardless of accuracy. Privacy concerns (C) are real but secondary. And reviewing output (A) is usually faster than doing the work from scratch - that is part of the value. The accountability risk is what most people underestimate.
Tomorrow: prompting - how to write better inputs to get better outputs.
~~~

### HEALTHCARE / AGED CARE

**DAY 3 HEALTHCARE - BLOCK 1: Hook + Concept + Spaced Retrieval   410 chars | 3 segs | GSM-7**

~~~text
AI is already in your workplace - doing some things well and others not at all. The most useful healthcare AI right now is not diagnosing patients. It handles the documentation that keeps nurses from patients: rostering, incident reports, medication reconciliation, discharge summaries. Remember Day 1: AI finds patterns faster than any person. Across thousands of medication records, that is genuinely useful.
~~~

*Spaced retrieval: Day 1 definition. Sector: Healthcare/Aged Care. AHPRA/clinical accountability framing.*

**DAY 3 HEALTHCARE - BLOCK 2: Example + Insight   526 chars | 4 segs | GSM-7**

~~~text
A nurse at a public hospital uses AI for a first-pass reconciliation of a patient's medications against current prescriptions. It flags discrepancies. The nurse reviews every flag. The AI does the pattern check; the nurse makes every clinical judgement. What changed: less time on the checklist, more time with the patient. AHPRA's position: AI is clinical decision support. The registered professional retains full accountability for every decision - including awareness of the community context in which they are practising.
~~~

*Protected element: nurse accountability example. Do not alter without approval. AHPRA reference is current as of May 2026.*

**DAY 3 HEALTHCARE - BLOCK 3: Challenge / MCQ   415 chars | 3 segs | GSM-7**

~~~text
A colleague says: "I'm not using AI - AHPRA has not approved it."
What is the most accurate response?
A. Correct - wait for AHPRA to issue specific guidance before using any AI tools
B. AHPRA's position is that AI tools are clinical decision support - full accountability stays with the registered professional
C. AI is only approved for administrative use in healthcare, not clinical documentation
Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test: A is incorrect (AHPRA has not issued a blanket prohibition). C is incorrect (no such restriction exists). B is the accurate statement.*

**DAY 3 HEALTHCARE - BONUS   359 chars | 3 segs | GSM-7**

~~~text
The TGA distinguishes between AI as a medical device (regulated) and AI as clinical decision support (not regulated as a device, but subject to professional accountability). Practical implication: using AI to draft a clinical note is clinical decision support. The clinical judgement and professional sign-off remain entirely with the registered practitioner.
~~~

**DAY 3 HEALTHCARE - SECOND BONUS (FP-08, opt-in)   407 chars | 3 segs | GSM-7**

~~~text
AI has genuine potential in First Nations health contexts - when developed under community governance. Remote health monitoring that reduces the need for travel to regional services. Pattern detection in chronic disease data that supports community health workers in the field. In both cases, community organisations control how the data is used and who sees it. That governance model is what makes it work.
~~~

*NEW v2.3 (FP-08). Fires when a Healthcare learner requests a SECOND BONUS on Day 3. Positive framing: community-governed AI in First Nations health. BONUS repeat-handler applies from the third request onwards.*

**DAY 3 HEALTHCARE - MCQ CORRECT ANSWER SCRIPT   223 chars | 2 segs | GSM-7**

~~~text
Right. AHPRA's position is about accountability, not prohibition. AI is a tool; the registered professional is accountable for every clinical decision. Day 4 shows you how to get better, more specific output from that tool.
~~~

**DAY 3 HEALTHCARE - MCQ WRONG ANSWER SCRIPT   254 chars | 2 segs | GSM-7**

~~~text
B is the one. AHPRA has not prohibited AI - it has clarified that full clinical accountability stays with the registered professional. There is no administrative-only rule either (C). Day 4 covers how to write a prompt that gets clinically useful output.
~~~

### CONSTRUCTION / TRADES

**DAY 3 CONSTRUCTION - BLOCK 1: Hook + Concept + Spaced Retrieval   418 chars | 3 segs | GSM-7**

~~~text
AI is being used on Australian construction sites - not to swing hammers, but to handle the paperwork that pulls time from the work.
Most common applications: safety incident report drafting, subcontractor compliance document checking, progress report generation from site notes, and tender preparation.
Remember Day 1 - pattern recognition. Checking documents against WHS requirements is pattern recognition at scale.
~~~

*Spaced retrieval: Day 1. Sector: Construction/Trades. WHS-first framing throughout.*

**DAY 3 CONSTRUCTION - BLOCK 2: Example + Insight   521 chars | 4 segs | GSM-7**

~~~text
A WA site supervisor uses AI to draft the weekly safety report from handwritten site notes. Forty-five minutes to twelve. They review every line, correct the formatting, and add context the AI missed. Same site uses AI to check subcontractor induction certificates against required standards. The system flags gaps; the WHS coordinator verifies each flag before acting. Neither replaced a professional judgement. For on-Country and community worksites, that judgement includes awareness of cultural and community context.
~~~

**DAY 3 CONSTRUCTION - BLOCK 3: Challenge / MCQ   384 chars | 3 segs | GSM-7**

~~~text
Your WHS officer wants to draft an incident investigation report after a near-miss, using AI. The correct approach is:
A. Do not use AI - WHS incident reports are regulated documents requiring manual drafting
B. Use AI to draft from interview notes, then review and verify every detail before sign-off
C. Use AI to draft the report and have the site foreman review it
Reply A, B, or C
~~~

*Correct answer: B. A is incorrect (no such prohibition). C is wrong (foreman is not the accountable WHS officer). B describes the correct human-in-loop process.*

**DAY 3 CONSTRUCTION - BONUS   365 chars | 3 segs | GSM-7**

~~~text
Safe Work Australia's position on AI in WHS documentation: AI can assist with drafting and record-keeping, but the person responsible for WHS compliance retains full accountability for every document. In practice: a human must review and approve every AI-drafted incident report, risk assessment, and safe work method statement before it becomes an official record.
~~~

**DAY 3 CONSTRUCTION - MCQ CORRECT ANSWER SCRIPT   210 chars | 2 segs | GSM-7**

~~~text
That is the process. AI drafts from the raw notes; you review and sign off. The accountability stays with the WHS officer, not the tool. Day 4 covers how to write a prompt that gets a more complete first draft.
~~~

**DAY 3 CONSTRUCTION - MCQ WRONG ANSWER SCRIPT   266 chars | 2 segs | GSM-7**

~~~text
B is the right approach. There is no regulation prohibiting AI assistance with incident reports (A). The site foreman is not the accountable WHS officer - that person must review and sign off (C). Day 4 covers how to structure the prompt to get a better first draft.
~~~

### FINANCIAL SERVICES

**DAY 3 FINANCIAL SERVICES - BLOCK 1: Hook + Concept + Spaced Retrieval   455 chars | 3 segs | GSM-7**

~~~text
AI is in Australian financial services - not making investment decisions, but handling the documentation that keeps advisers and analysts away from clients.
Most common uses: drafting Statements of Advice from meeting notes, compliance document review against ASIC requirements, client communication drafting, and fraud pattern screening.
Remember Day 1 - pattern recognition. Compliance checking is pattern recognition applied to regulatory requirements.
~~~

*Spaced retrieval: Day 1. Sector: Financial Services. ASIC/licence-holder accountability framing.*

**DAY 3 FINANCIAL SERVICES - BLOCK 2: Example + Insight   450 chars | 3 segs | GSM-7**

~~~text
A financial adviser uses AI to draft a Statement of Advice from meeting notes. Four hours to 90 minutes. The adviser reviews every recommendation, verifies every figure, and takes full accountability before it reaches the client. Same firm checks onboarding documents against AML/CTF requirements; the compliance officer reviews every flag. ASIC's position: AI output requires human review. The licence holder is accountable for every recommendation.
~~~

**DAY 3 FINANCIAL SERVICES - BLOCK 3: Challenge / MCQ   444 chars | 3 segs | GSM-7**

~~~text
An adviser uses AI to draft a Statement of Advice without reviewing every recommendation. Under Australian financial services law, accountability for that SoA rests with:
A. The AI tool provider, as the error originated in the AI output
B. The adviser - the licence holder is accountable for every recommendation regardless of how it was drafted
C. The licensee only - the individual adviser is protected if AI use is disclosed
Reply A, B, or C
~~~

*Correct answer: B. A is incorrect (no such liability transfer exists). C is incorrect (individual adviser accountability is not removed by disclosure). B is correct under the Corporations Act.*

**DAY 3 FINANCIAL SERVICES - BONUS   281 chars | 2 segs | GSM-7**

~~~text
ASIC guidance on AI in financial services (2024): AI can help prepare advice, but the adviser must understand and justify every recommendation. "I relied on AI" is not a defence under the Corporations Act. Use AI to draft, but review as thoroughly as if you had written every word.
~~~

**DAY 3 FINANCIAL SERVICES - MCQ CORRECT ANSWER SCRIPT   223 chars | 2 segs | GSM-7**

~~~text
Exactly. The licence obligation does not transfer to the tool provider. Every recommendation in a SoA is the adviser's professional responsibility. Day 4 covers how to write prompts that produce better first drafts, faster.
~~~

**DAY 3 FINANCIAL SERVICES - MCQ WRONG ANSWER SCRIPT   286 chars | 2 segs | GSM-7**

~~~text
B is the one. No liability transfer exists for AI tool use under Australian financial services law (A). Disclosure does not protect the individual adviser either (C). The licence holder is accountable for every recommendation. Day 4 covers how to get more accurate first drafts from AI.
~~~

### RETAIL / HOSPITALITY

**DAY 3 RETAIL - BLOCK 1: Hook + Concept + Spaced Retrieval   399 chars | 3 segs | GSM-7**

~~~text
AI is in retail and hospitality - not replacing front-of-house staff, but handling back-of-house tasks that pull managers away from customers.
Most common uses: customer complaint response drafting, staff roster optimisation, sales trend analysis, and product description generation.
Remember Day 1 - pattern recognition. Analysing six months of sales data for patterns is exactly what AI does well.
~~~

**DAY 3 RETAIL - BLOCK 2: Example + Insight   425 chars | 3 segs | GSM-7**

~~~text
A retail manager uses AI to draft responses to customer complaints. Twenty minutes to three. They review every response, adjust the tone, and send it under their own name.
Same business uses AI to analyse seasonal sales data and flag underperforming product lines.
Neither replaced a judgement call. Both freed time for customer-facing work. Accountability for every response and every stock decision stayed with the manager.
~~~

**DAY 3 RETAIL - BLOCK 3: Challenge / MCQ   451 chars | 3 segs | GSM-7**

~~~text
A manager sends an AI-drafted response to a customer product complaint without reviewing it first. Under the Australian Consumer Law, accountability for that communication rests with:
A. The AI provider - the error came from the tool
B. The business - the ACL holds the business accountable for all customer communications regardless of how they were drafted
C. Neither - AI-generated responses are not binding business communications
Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test: A is incorrect (no such liability transfer). C is incorrect (AI-generated comms are binding). B is correct under the ACL.*

**DAY 3 RETAIL - BONUS   382 chars | 3 segs | GSM-7**

~~~text
Fair trading offices across Australia have received complaints involving AI-generated customer communications that contained incorrect information about refunds, warranties, and returns. The business was held accountable in each case. The Australian Consumer Law does not distinguish between AI-generated and human-generated communications. Accountability remains with the business.
~~~

**DAY 3 RETAIL - MCQ CORRECT ANSWER SCRIPT   224 chars | 2 segs | GSM-7**

~~~text
Right. The ACL makes no distinction between AI-generated and human-written communications. The business is accountable for every customer-facing message. Day 4 shows how to prompt for a response that needs fewer adjustments.
~~~

**DAY 3 RETAIL - MCQ WRONG ANSWER SCRIPT   271 chars | 2 segs | GSM-7**

~~~text
B is the one. No liability transfers to the AI provider (A). AI-generated customer communications are binding under the ACL - there is no AI exemption (C). The business owns every customer-facing message. Day 4 covers how to get better first drafts with less review time.
~~~

### EDUCATION / RTO

**DAY 3 EDUCATION/RTO - BLOCK 1: Hook + Concept + Spaced Retrieval   406 chars | 3 segs | GSM-7**

~~~text
AI is in Australian education and training - not replacing trainers, but handling the tasks that pull them from learners. Common uses: drafting formative feedback, mapping resources to unit criteria, drafting communications, generating first-draft resources for review. Remember Day 1 - pattern recognition. Checking work against criteria is pattern recognition. AI does the first pass; the trainer judges.
~~~

*Spaced retrieval: Day 1. Sector: Education/RTO. ASQA accountability framing.*

**DAY 3 EDUCATION/RTO - BLOCK 2: Example + Insight   500 chars | 4 segs | GSM-7**

~~~text
A trainer at an Australian RTO uses AI to draft formative feedback for 30 written submissions. A full-day task reduced to three hours - because the trainer reviews every piece before it reaches the learner. Same RTO uses AI to check learning resources against new performance criteria. The trainer reviews the mapping before any changes are made. ASQA's position: the RTO is accountable for all assessment judgements. That includes the trainer knowing each learner's context before feedback goes out.
~~~

**DAY 3 EDUCATION/RTO - BLOCK 3: Challenge / MCQ   415 chars | 3 segs | GSM-7**

~~~text
A trainer releases AI-generated summative assessment feedback to a learner without reviewing it first. Under the Standards for RTOs 2015, accountability for that assessment judgement rests with:
A. The AI provider - the output came from their system
B. The RTO - the Standards require all assessment judgements to be made by a qualified assessor
C. The learner - they accepted the feedback as final
Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test: A is wrong (no liability transfer). C is wrong (learner has no accountability for the assessment decision). B is correct under Standards Clause 1.8.*

**DAY 3 EDUCATION/RTO - BONUS   376 chars | 3 segs | GSM-7**

~~~text
ASQA's current position on AI in training and assessment: AI tools can support the training and assessment process but cannot make assessment judgements. The RTO is responsible for ensuring every assessment decision is made by a qualified trainer or assessor and that evidence is gathered and evaluated by a person with the required qualifications and current industry skills.
~~~

**DAY 3 EDUCATION/RTO - MCQ CORRECT ANSWER SCRIPT   235 chars | 2 segs | GSM-7**

~~~text
Exactly. The Standards require a qualified assessor to make and own every assessment judgement. AI can produce the first draft; the trainer makes the decision. Day 4 covers how to write prompts that produce better first-draft feedback.
~~~

**DAY 3 EDUCATION/RTO - MCQ WRONG ANSWER SCRIPT   269 chars | 2 segs | GSM-7**

~~~text
B is the one. There is no liability transfer to the AI provider under the Standards (A). The learner has no accountability for the assessment decision either (C). The RTO and the qualified assessor own every judgement. Day 4 covers prompting for better feedback drafts.
~~~

### GOVERNMENT / LOCAL COUNCIL (ARCHIVED - DO NOT LOAD; superseded by option 10)

**DAY 3 GOVERNMENT - BLOCK 1: Hook + Concept + Spaced Retrieval   528 chars | 4 segs | GSM-7**

~~~text
AI is in Australian local government - not making council decisions, but handling the work that keeps officers from their core responsibilities.
Most common uses: drafting development application assessments, summarising public submissions, reviewing policy documents against criteria, and drafting correspondence.
Remember Day 1 - pattern recognition. Cross-referencing a development application against the planning scheme is pattern recognition at scale. AI does the first pass; the delegated officer makes the determination.
~~~

*Spaced retrieval: Day 1. Sector: Government/Local Council. DTA Ethics Framework, delegated officer accountability.*

**DAY 3 GOVERNMENT - BLOCK 2: Example + Insight   436 chars | 3 segs | GSM-7**

~~~text
A council planning officer uses AI to draft a development application assessment. Three hours to 20 minutes - the AI cross-references the application against the planning scheme automatically. The delegated officer verifies every finding and makes the determination. The output is a starting point, not a decision. Council legal advice: AI drafting is permissible provided human review occurs before anything enters a statutory process.
~~~

**DAY 3 GOVERNMENT - BLOCK 3: Challenge / MCQ   393 chars | 3 segs | GSM-7**

~~~text
An officer uses AI to draft a council response to a public planning submission. The correct accountability position is:
A. The officer must disclose to the public that AI drafted the response
B. The council is accountable for the content - the officer must review and approve every draft before sending
C. Responses to public submissions require legal sign-off when AI is used
Reply A, B, or C
~~~

*Correct answer: B. A is incorrect (no mandatory AI disclosure requirement at this level). C is incorrect (no such requirement). B describes the correct accountability position.*

**DAY 3 GOVERNMENT - BONUS   405 chars | 3 segs | GSM-7**

~~~text
The Digital Transformation Agency's AI Ethics Framework includes a specific principle for government AI use: Contestability - citizens must be able to challenge AI-assisted decisions. For local government, decisions influenced by AI outputs must be explainable and auditable. The decision-maker must be able to explain every element of the determination, including any that started as AI-generated output.
~~~

**DAY 3 GOVERNMENT - MCQ CORRECT ANSWER SCRIPT   227 chars | 2 segs | GSM-7**

~~~text
That is the position. No mandatory disclosure requirement and no sign-off requirement - the accountability sits with the officer and the council for every piece of correspondence. Day 4 covers prompting for better first drafts.
~~~

**DAY 3 GOVERNMENT - MCQ WRONG ANSWER SCRIPT   280 chars | 2 segs | GSM-7**

~~~text
B is the one. There is no mandatory public disclosure of AI use for correspondence at this level (A). There is no sign-off requirement for public submissions specifically (C). The officer reviews and approves every draft; the council is accountable. Day 4 covers better prompting.
~~~

**ROUTING NOTE**

~~~note
NOTE v2.1: Option 10 in the new intake question groups Government and Not-for-Profit into a combined variant (d3gnfp). The original Government-only variant above is retained for reference and for any pilot cohort using the old 7-option intake. Going forward, option 10 should route to the Government/NFP variant below.
~~~

### NEW IN v2.1 - Six Additional Sector Variants

**PRE-PILOT REVIEW REQUIRED**

~~~note
All six new variants below require au-sector-content-specialist review before being included in any pilot cohort. Specific review requirements are noted in the system note of each Block 1.
~~~

### LEGAL SERVICES (NEW - option 6)

**DAY 3 LEGAL - BLOCK 1 (optimised from 579 to 380-480)   441 chars | 3 segs | GSM-7**

~~~text
On Day 1, you saw that AI is a pattern engine. In Australian legal services, it is already in use.
Law firms use AI for contract review, research summaries, and first-draft documents. Not to replace legal judgement - that stays with the practitioner under the Legal Profession Uniform Law. AI handles the volume work: flagging inconsistencies, cross-referencing precedent, drafting structures. The solicitor reviews everything and signs off.
~~~

*Protected: Legal Profession Uniform Law reference accurate as at May 2026. au-sector-content-specialist review required before pilot.*

**DAY 3 LEGAL - BLOCK 2 (optimised from 598 to 380-480)   448 chars | 3 segs | GSM-7**

~~~text
A litigation team at a mid-tier Australian firm uses AI to summarise client files before partner review. Three hours to 25 minutes.
The AI pulls the timeline, identifies key parties, flags inconsistencies, and sets out the issues. The solicitor reads the summary, checks flagged items in the full file, and forms the legal view.
The Law Society has not prohibited this use. Conduct obligations are unchanged - the practitioner is fully accountable.
~~~

*Protected: Law Society position accurate as at May 2026. Verify before pilot.*

**DAY 3 LEGAL - BLOCK 3 (optimised from 369 to 280-360)   386 chars | 3 segs | GSM-7**

~~~text
A solicitor runs AI over a commercial lease. It flags six non-standard clauses. The solicitor reviews only the flagged clauses and approves the document.
The accountability position is:
A. The AI shares liability for any clause it missed
B. The solicitor is fully accountable - the review obligation is unchanged
C. Using AI for document review reduces the duty of care
Reply A, B, or C
~~~

*Correct answer: B. A is wrong (AI has no legal standing). C is wrong (AI use does not reduce duty of care under LPUL). B is the only defensible answer.*

**DAY 3 LEGAL - BONUS   273 chars | 2 segs | GSM-7**

~~~text
Gilbert + Tobin, Allens, and several Australian mid-tier firms have published AI governance policies for client work. All include a human review requirement before any AI output is used in a client matter. The governance frameworks differ - the review requirement does not.
~~~

**DAY 3 LEGAL - MCQ CORRECT ANSWER SCRIPT   186 chars | 2 segs | GSM-7**

~~~text
Right. The duty of care applies to the full document - AI as a first-pass tool does not shift that obligation. Tomorrow: how to write prompts that get more useful outputs from the start.
~~~

**DAY 3 LEGAL - MCQ WRONG ANSWER SCRIPT   425 chars | 3 segs | GSM-7**

~~~text
B is right. Neither A nor C is accurate under the Legal Profession Uniform Law. AI does not create joint accountability with the practitioner (A) - the AI vendor is not a legal professional. And using AI does not reduce duty of care (C) - it is a tool, not a defence. The professional obligation belongs to the practitioner regardless of which tools they use.
Tomorrow: writing prompts that produce better first-pass outputs.
~~~

### RESOURCES AND MINING (NEW - option 7)

**DAY 3 RESOURCES - BLOCK 1 (optimised from 543 to 380-480)   447 chars | 3 segs | GSM-7**

~~~text
On Day 1, you saw AI is a pattern engine - finding patterns faster than any analyst. In Australian resources and mining, that is being used right now. The main applications are predictive maintenance and safety monitoring: AI analyses sensor data from heavy equipment to flag deterioration before failure, and reviews incident reports for common preconditions. Both use pattern recognition at scale. Both still need a human decision before action.
~~~

*Since 1 July 2025, WA mine safety sits with WorkSafe (Mines Safety) in the Department of Local Government, Industry Regulation and Safety; DMIRS no longer exists. Resources Safety and Health Queensland accuracy to be verified before pilot.*

**DAY 3 RESOURCES - BLOCK 2 (optimised from 544 to 380-480)   459 chars | 3 segs | GSM-7**

~~~text
A Pilbara iron ore operation monitors vibration data from haul truck engines - 847 sensors across 60 vehicles. The AI flags three trucks showing deterioration patterns that precede bearing failure. The maintenance supervisor reviews the data and schedules replacement.
Otherwise the pattern would not show until failure - on a 400-tonne haul truck mid-shift, a serious safety and production event. The supervisor made the call. The AI found the pattern first.
~~~

*Protected: Pilbara sensor data example. Sector-accuracy review required before pilot.*

**DAY 3 RESOURCES - BLOCK 3 (optimised from 393 to 280-360)   298 chars | 2 segs | GSM-7**

~~~text
AI analysis of five years of near-miss reports finds 68% occurred on afternoon shifts after handover in one area. The correct response is: A. Change shifts immediately on the AI finding B. Use it to prompt a human investigation into handover C. Dismiss it - AI cannot assess safety Reply A, B, or C
~~~

*Correct answer: B. A is wrong (bypasses WHS verification requirements). C is wrong (ignores a useful early-warning tool). B is the correct human-in-loop WHS response.*

**DAY 3 RESOURCES - BONUS   261 chars | 2 segs | GSM-7**

~~~text
BHP onshore operations in WA use machine learning to analyse seismic and geological data across drill sites - reducing the time to identify viable ore locations from weeks to days. The geologists still make the resource estimate. The AI narrows where they look.
~~~

**DAY 3 RESOURCES - MCQ CORRECT ANSWER SCRIPT   211 chars | 2 segs | GSM-7**

~~~text
Right. AI findings are a starting point - they identify where to look. Human investigation determines what to do. Acting directly skips the verification WHS obligations require. Tomorrow: writing better prompts.
~~~

**DAY 3 RESOURCES - MCQ WRONG ANSWER SCRIPT   357 chars | 3 segs | GSM-7**

~~~text
B is right. Pattern analysis identifies where to look - it does not make the safety decision. Implementing changes directly (A) skips the human verification WHS law requires. And AI safety analysis can be reliable and worth investigating - the risk is acting without verifying, not using it at all (C).
Tomorrow: writing prompts that produce better outputs.
~~~

### MANUFACTURING (NEW - option 8)

**DAY 3 MANUFACTURING - BLOCK 1 (optimised from 508 to 380-480)   448 chars | 3 segs | GSM-7**

~~~text
On Day 1, you saw that AI is a pattern engine. In Australian manufacturing, that has moved from pilot to production. Most common applications: visual defect detection (AI inspects every item; humans review flagged items and decide rejections), predictive maintenance, and quality documentation. All pattern-recognition tasks. The WHS Act and product liability frameworks have not changed. Accountability stays with the operation and its management.
~~~

*ACCC and WHS Act accuracy to be verified with manufacturing sector reference before pilot.*

**DAY 3 MANUFACTURING - BLOCK 2 (optimised from 511 to 380-480)   447 chars | 3 segs | GSM-7**

~~~text
A production manager at a Geelong food manufacturer uses AI to check label accuracy and packaging integrity on 12,000 units per shift. The AI flags 47 units as potentially non-compliant. Two inspectors review every flag - 23 are rejected, 24 are cleared.
Before AI: inspectors spot-checked 3-5% of units. Now they review every flagged item. Defect detection increased by 34%. Accountability for the rejection decision did not change. Coverage did.
~~~

*Protected: Geelong food manufacturer example. Verify with manufacturing sector reference before pilot.*

**DAY 3 MANUFACTURING - BLOCK 3 (optimised from 377 to 280-360)   365 chars | 3 segs | GSM-7**

~~~text
A quality manager proposes full AI inspection with automated rejection decisions - no human review of flagged items.
The most significant risk is:
A. The AI will flag too many items and reduce throughput
B. The operation loses the human accountability layer required under product liability law
C. The AI will be less accurate than human inspection
Reply A, B, or C
~~~

*Correct answer: B. A is secondary concern (throughput). C may or may not be true. B is the legally critical issue under Australian product liability law.*

**DAY 3 MANUFACTURING - BONUS   261 chars | 2 segs | GSM-7**

~~~text
Dulux Australia manufacturing operations use AI-assisted colour matching to identify formula drift before a batch is completed - reducing off-spec paint production. Human colour technicians validate every AI recommendation before any formula adjustment is made.
~~~

**DAY 3 MANUFACTURING - MCQ CORRECT ANSWER SCRIPT   216 chars | 2 segs | GSM-7**

~~~text
Right. Product liability obligations sit with the operator. Removing human review removes the accountability the law assumes. AI detection with human sign-off is the compliant model. Tomorrow: writing better prompts.
~~~

**DAY 3 MANUFACTURING - MCQ WRONG ANSWER SCRIPT   369 chars | 3 segs | GSM-7**

~~~text
B is right. Throughput (A) and accuracy (C) are real concerns but secondary. Product liability law assumes a human decision-maker in the quality process - a fully automated rejection decision removes that layer. The model that works, and that Australian product liability law supports, is AI flags and a human decides.
Tomorrow: writing prompts that get better outputs.
~~~

### TOURISM AND HOSPITALITY (NEW - option 4 extended / premium variant)

**DAY 3 TOURISM - BLOCK 1 (optimised from 512 to 380-480)   449 chars | 3 segs | GSM-7**

~~~text
On Day 1, you saw that AI is a pattern engine. In Australian tourism and hospitality, it is being used in two main ways right now.
Revenue management: AI analyses booking patterns and competitor pricing to recommend rate adjustments. The revenue manager sets the final rate. Guest communication: AI drafts responses to reviews and enquiries. The manager reviews and approves before posting.
Both use pattern recognition. Both require human sign-off.
~~~

**DAY 3 TOURISM - BLOCK 2 (optimised from 520 to 380-480)   439 chars | 3 segs | GSM-7**

~~~text
A boutique hotel in the Hunter Valley uses AI to draft responses to TripAdvisor reviews. The front office manager receives a draft for each review, adjusted for tone. They edit it to match the specific feedback and approve before posting.
Response time: down from 25 minutes to 8 minutes. The manager makes every editorial decision. The guest experience of a personalised response is unchanged - because the human shapes the final message.
~~~

*Protected: Hunter Valley hotel example. Fair Work Act rostering obligations to be verified before pilot.*

**DAY 3 TOURISM - BLOCK 3 (optimised from 396 to 280-360)   358 chars | 3 segs | GSM-7**

~~~text
A Melbourne venue manager uses AI to generate the weekly roster from historical data. The AI schedules fewer senior staff on Friday lunches. A large booking then fills that lunch.
Responsibility for the understaffed shift sits with:
A. The AI - it generated the roster
B. The manager - roster approval is their accountability
C. Both equally
Reply A, B, or C
~~~

*Correct answer: B. A is wrong (AI has no legal standing under Fair Work Act). C is wrong (responsibility sits with the human approver). B is the clear and correct position.*

**DAY 3 TOURISM - BONUS   298 chars | 2 segs | GSM-7**

~~~text
Tourism Australia digital team uses AI to personalise web content by visitor origin - serving different imagery and itinerary suggestions to visitors from Japan, Germany, and regional Australia. The editorial team approves all content. Personalisation at a scale that could not be managed manually.
~~~

**DAY 3 TOURISM - MCQ CORRECT ANSWER SCRIPT   229 chars | 2 segs | GSM-7**

~~~text
Right. Roster approval is where the obligation transfers. The Fair Work obligations belong to the manager - the AI does not hold them. AI generates a starting point. Human approval is the accountability. Tomorrow: better prompts.
~~~

**DAY 3 TOURISM - MCQ WRONG ANSWER SCRIPT   381 chars | 3 segs | GSM-7**

~~~text
B is right. The AI generates a recommendation - the manager approval is the decision point. Fair Work rostering obligations sit with the employer, not the tool used to draft the roster. AI does not hold legal accountability (A is wrong). And shared accountability (C) is not how the law works - the human decision-maker carries the responsibility.
Tomorrow: writing better prompts.
~~~

### AGRICULTURE (NEW - option 9)

**DAY 3 AGRICULTURE - BLOCK 1 (optimised from 606 to 380-480)   426 chars | 3 segs | GSM-7**

~~~text
On Day 1, you saw that AI is a pattern engine. In Australian agriculture, that is being applied to two practical problems.
AI analyses satellite imagery to detect crop disease before it is visible to the eye. Sensor data from ear tags identifies health changes in individual animals days before clinical signs appear.
Same principle - pattern detection at scale. The farmer or agronomist still makes every production decision.
~~~

*APVMA and Biosecurity Act accuracy to be verified before pilot. Satellite imagery is not internet-dependent for delivery (note for regional learners).*

**DAY 3 AGRICULTURE - BLOCK 2 (optimised from 553 to 380-480)   457 chars | 3 segs | GSM-7**

~~~text
A WA wheatbelt operation uses AI satellite imagery to monitor 8,500 hectares of crop health. The system flags a 340-hectare zone with patterns consistent with early-stage stripe rust. The agronomist inspects on foot, confirms, and applies fungicide - two weeks earlier than ground inspection would have detected it.
The APVMA requirements for fungicide application did not change. The decision sat with the agronomist. The AI shortened the detection window.
~~~

*Protected: WA wheatbelt stripe rust example. Verify APVMA accuracy before pilot.*

**DAY 3 AGRICULTURE - BLOCK 3 (optimised from 364 to 280-360)   303 chars | 2 segs | GSM-7**

~~~text
A station manager gets an AI alert: three cattle show patterns consistent with early illness. The correct response is: A. Isolate and treat immediately without calling the vet B. Use it to prioritise which animals the vet assesses first C. Ignore it - AI cannot detect livestock illness Reply A, B, or C
~~~

*Correct answer: B. A creates animal welfare and biosecurity liability without veterinary assessment. C ignores a genuine early-warning tool. B is the correct model: AI identifies, professional assesses.*

**DAY 3 AGRICULTURE - BONUS   268 chars | 2 segs | GSM-7**

~~~text
Cotton Australia precision agriculture program found AI-assisted irrigation scheduling reduced water use by an average of 20% across participating properties without reducing yield. Scheduling decisions were made by the grower using AI recommendations - not automated.
~~~

**DAY 3 AGRICULTURE - SECOND BONUS (FP-09, opt-in)   396 chars | 3 segs | GSM-7**

~~~text
First Nations ranger programmes in WA and the NT use AI-assisted satellite analysis to monitor land health, fire risk, and invasive species across Country that would take weeks to cover on foot. The analysis is done under the governance of the ranger groups themselves - they determine what is monitored, what the data is used for, and who has access to it. The technology follows the governance.
~~~

*NEW v2.3 (FP-09). Fires when an Agriculture learner requests a SECOND BONUS on Day 3. 'Country' capitalised deliberately - correct usage for Aboriginal and Torres Strait Islander land.*

**DAY 3 AGRICULTURE - MCQ CORRECT ANSWER SCRIPT   229 chars | 2 segs | GSM-7**

~~~text
Right. The alert identifies where to look - the vet and manager make the animal welfare decision. Treating without assessment (A) creates liability. Dismissing it (C) wastes a genuine early-warning tool. Tomorrow: better prompts.
~~~

**DAY 3 AGRICULTURE - MCQ WRONG ANSWER SCRIPT   390 chars | 3 segs | GSM-7**

~~~text
B is right. An AI alert is a signal, not a diagnosis. Acting without veterinary assessment (A) may breach animal welfare obligations - and in a biosecurity context, misidentification could trigger unnecessary interventions. Dismissing it (C) ignores a genuine early-warning tool. The right model: AI identifies, professional assesses.
Tomorrow: writing prompts that get more useful outputs.
~~~

### GOVERNMENT AND NOT-FOR-PROFIT (NEW - option 10)

**DAY 3 GOVERNMENT/NFP - BLOCK 1 (optimised from 601 to 380-480)   519 chars | 4 segs | GSM-7**

~~~text
On Day 1, you saw that AI is a pattern engine. In government and not-for-profit settings, it is being used right now - with accountability requirements that go further than the private sector. The DTA AI Ethics Framework includes a contestability principle: any AI-influenced decision must be explainable and challengeable. For decisions involving First Nations communities, the DISR AI Safety Standard adds a further obligation: Indigenous Data Sovereignty principles apply to any data from or about those communities.
~~~

*Protected: DTA AI Ethics Framework reference. DTA framework accuracy and NDIS applicability for disability NFPs to be verified before pilot.*

**DAY 3 GOVERNMENT/NFP - BLOCK 2 (optimised from 644 to 380-480)   414 chars | 3 segs | GSM-7**

~~~text
A council planning officer uses AI to draft a development application assessment - cross-referencing it against the planning scheme and flagging non-compliant elements. Twenty minutes instead of three hours.
The officer reviews every finding and makes the delegated decision.
Council legal advice: AI-drafted assessments are permissible provided human review occurs before any AI output enters a statutory process.
~~~

**DAY 3 GOVERNMENT/NFP - BLOCK 3 (optimised from 416 to 280-360)   355 chars | 3 segs | GSM-7**

~~~text
An NFP uses AI to draft responses to complex client enquiries. The Director says: "We do not need to review every draft."
The most important reason to keep the review is:
A. The AI might use incorrect grammar
B. A client could challenge a decision influenced by unreviewed AI content
C. Insurance may not cover AI-generated communications
Reply A, B, or C
~~~

*Correct answer: B. A is trivial. C is worth checking but not the primary concern. B is the critical risk under DTA contestability principle and administrative law.*

**DAY 3 GOVERNMENT/NFP - BONUS   279 chars | 2 segs | GSM-7**

~~~text
The DTA AI Ethics Framework (updated 2024) defines eight principles for government AI use. The most operationally significant for frontline staff: "human oversight" and "contestability" - which together mean a human must be able to explain and defend every AI-influenced outcome.
~~~

**DAY 3 GOVERNMENT/NFP - SECOND BONUS (FP-07, opt-in)   383 chars | 3 segs | GSM-7**

~~~text
AI is also being used in ways led entirely by First Nations communities themselves. Ranger monitoring programmes in WA and the NT use AI to analyse satellite and sensor data for land management. Language preservation projects use AI to assist with transcription and pattern identification across oral archives. In both cases, the community controls the governance. The tool does not.
~~~

*NEW v2.3 (FP-07). Fires when a Govt/NFP learner requests a SECOND BONUS on Day 3. Positive framing: Indigenous-led ranger and language AI under community governance.*

**DAY 3 GOVERNMENT/NFP - MCQ CORRECT ANSWER SCRIPT   186 chars | 2 segs | GSM-7**

~~~text
Right. Any AI-assisted communication that influences a decision must be defensible. The case worker review is the accountability layer that makes it so. Tomorrow: writing better prompts.
~~~

**DAY 3 GOVERNMENT/NFP - MCQ WRONG ANSWER SCRIPT   360 chars | 3 segs | GSM-7**

~~~text
B is right. Grammar (A) is the least significant concern. Insurance (C) is worth checking but is not the primary issue. The real risk is a client challenging a decision influenced by an AI output that was not reviewed - which in a statutory or quasi-statutory context creates real legal exposure. The review is the protection.
Tomorrow: writing better prompts.
~~~

## Day 4 - Writing Effective Prompts

| Bloom's level | Spaced retrieval | Keyword reminders this day |
|---|---|---|
| Apply | None | HELP (in B1) |

**DAY 4 - BLOCK 1: Hook + Concept (includes HELP keyword reminder)   384 chars | 3 segs | GSM-7**

~~~text
You have seen what AI can do and where it fails. Today you use it.
The biggest factor in AI output quality is not the AI - it is the prompt. A vague prompt gets a generic answer. A specific, structured one gets useful output.
The framework is RACE: Role (who the AI acts as), Action (what to do), Context (the background), Examples (what good looks like).
Reply HELP for all commands.
~~~

*Bloom's: Apply. Tone: Empowering, hands-on. HELP keyword reminder: Day 4 Block 1 is the second and final scheduled HELP reminder in the course.*

**DAY 4 - BLOCK 2: Example + Insight (Protected: RACE contrast prompt pair)   414 chars | 3 segs | GSM-7**

~~~text
Here is the difference.
Prompt A: "Write an email to a supplier who missed a deadline."
Prompt B: "Act as an operations manager. Write a firm, professional email to a supplier 5 days late. Impact: production delay. We need the cause and a new commitment date. Tone: firm, not aggressive."
Prompt B gives you something you can send. Prompt A gives you a template.
Same AI, same request, completely different output.
~~~

*Protected element: RACE contrast prompt pair. Do not alter without written approval. This is the primary demonstration of the RACE framework.*

**DAY 4 - BLOCK 3: Challenge (DONE trigger - not MCQ)   357 chars | 3 segs | GSM-7**

~~~text
Write a RACE prompt for this task: you need AI to help you prepare talking points for a difficult conversation with a team member about missed deadlines.
Write your RACE prompt now - Role, Action, Context, Examples. When you have a response you are happy with, reply DONE.
No right or wrong answer here. Day 5 shows you how to improve whatever you get back.
~~~

*This block uses DONE, not A/B/C MCQ. If learner replies A, B, or C instead: send d4_mcq_redirect. If no DONE within 24hr: NUDGE fires. DONE-ACK: d4_done_ack.*

### Day 4 - DONE and redirect handlers

**DAY 4 - DONE ACKNOWLEDGEMENT   74 chars | 1 seg | GSM-7**

~~~text
Saved. You will use that output tomorrow in Day 5. See you in the morning.
~~~

*System: record DONE_DAY4 = TRUE for this learner.*

**DAY 4 - A/B/C REDIRECT (learner replies A, B, or C instead of DONE)   105 chars | 1 seg | GSM-7**

~~~text
Try building the RACE prompt first, then test it. When you have an output you are happy with, reply DONE.
~~~

*Fires if learner sends A, B, or C on Day 4. Does not change delivery timing.*

**DAY 4 - BONUS   350 chars | 3 segs | GSM-7**

~~~text
The most common RACE mistakes:
(1) Missing Role - without a role, AI defaults to generic.
(2) Too much Context - three relevant sentences outperform a full paragraph.
(3) No Examples - AI calibrates to your examples better than to any description.
(4) One prompt, one task - asking AI to do five things at once usually produces five mediocre outputs.
~~~

## Day 5 - When the First Answer Misses

| Bloom's level | Spaced retrieval | Branching rule |
|---|---|---|
| Apply | None | Block 3: Variant A if DONE_DAY4 = TRUE. Variant B if DONE_DAY4 = FALSE or not recorded. |

**DAY 5 - BLOCK 1: Hook + Concept   432 chars | 3 segs | GSM-7**

~~~text
The first AI output is rarely the best one - and that is expected.
There are three moves when the output is not quite right: redirect (change what the AI is focusing on), constrain (narrow the scope), or reframe (change the angle entirely).
Knowing which move to make is the skill. Today you practise all three.
The most common mistake: assuming a poor first output means AI cannot help. Usually it means the prompt needs adjusting.
~~~

*Bloom's: Apply. Tone: Reflective, growth-oriented. No FOMO or self-critical framing.*

**DAY 5 - BLOCK 2: Example + Insight (Protected: redirect/constrain/reframe)   422 chars | 3 segs | GSM-7**

~~~text
Redirect: "Focus only on the cost implications, not the timeline." Changes what the AI attends to.
Constrain: "Keep this under 100 words and use plain language only." Narrows the scope.
Reframe: "Write this as if explaining to a new employee, not a senior manager." Changes the perspective.
Each move works on a different problem. Redirect fixes focus. Constrain fixes length or complexity. Reframe fixes tone or audience.
~~~

*Protected element: redirect/constrain/reframe iteration examples. Do not alter without written approval.*

Block 3 - Variant A (DONE_DAY4 = TRUE)

**DAY 5 - BLOCK 3 VARIANT A (DONE_DAY4 = TRUE - learner has Day 4 output)   404 chars | 3 segs | GSM-7**

~~~text
Look at the output from your Day 4 RACE prompt. Pick the move that would improve it most:
A. Redirect - tell the AI to focus on a specific part of the output you need
B. Constrain - tell the AI to shorten, simplify, or narrow the scope
C. Reframe - tell the AI to rewrite from a different angle or for a different audience
Apply the move, then reply DONE when you are satisfied with the improved version.
~~~

*Trigger condition: DONE_DAY4 = TRUE. System must route to Variant A when this flag is set.*

Block 3 - Variant B v2.1 (DONE_DAY4 = FALSE) - MCQ format

**DAY 5 - BLOCK 3 VARIANT B v2.1 (DONE_DAY4 = FALSE) - MCQ format   384 chars | 3 segs | GSM-7**

~~~text
A manager asks AI: "Write me a performance review." The output is three paragraphs of generic positives. No specifics, no development points, no relation to the actual role.
The best next move is:
A. Accept it - it is a reasonable first draft
B. Constrain the prompt: add the role, key responsibilities, and one development area
C. Start over with a different AI tool
Reply A, B, or C
~~~

*v2.1 CHANGE: Variant B is now an MCQ (not a DONE workflow). Correct answer: B. Dual-correct-answer test: A ignores the problem (not defensible). C is incorrect - different tool, same prompt = same result. B is the only correct move.*

**DAY 5 VARIANT B - MCQ CORRECT ANSWER SCRIPT   245 chars | 2 segs | GSM-7**

~~~text
Right. The output is generic because the prompt was. Constraining it - adding the role, responsibilities, and a specific development area - gives AI the context it needs to be useful. Tomorrow: evaluating AI output rather than just improving it.
~~~

**DAY 5 VARIANT B - MCQ WRONG ANSWER SCRIPT (combined - Days 1-5 rule)   381 chars | 3 segs | GSM-7**

~~~text
B is the right move. The prompt "write me a performance review" is too vague - generic prompt, generic output. Constraining it (adding role, responsibilities, and a development area) gives AI what it needs. Switching tools (C) will not change the result if the prompt stays the same. Accepting a generic draft (A) does not help the person it is for. Tomorrow: evaluating AI output.
~~~

### Day 5 - DONE and Redirect Handlers

**DAY 5 - DONE ACKNOWLEDGEMENT (both variants)   39 chars | 1 seg | GSM-7**

~~~text
Solid work. See you tomorrow for Day 6.
~~~

*System: record DONE_DAY5 = TRUE.*

**DAY 5 - A/B/C REDIRECT (learner picks a move)   104 chars | 1 seg | GSM-7**

~~~text
Good choice. Apply that move to your output, then reply DONE when you have a version you are happy with.
~~~

*Fires if learner sends A, B, or C on Day 5 without replying DONE. Does not change delivery timing.*

**DAY 5 - BONUS   301 chars | 2 segs | GSM-7**

~~~text
When to start fresh: if you have made three moves and the output is still off, delete it and write a new prompt from scratch. Iteration has diminishing returns. A new prompt with better context often beats a fifth round of corrections. The decision: is this fixable, or does the AI need a fresh brief?
~~~

## Day 6 - Evaluating AI Output

| Bloom's level | Spaced retrieval | Wrong-answer rule |
|---|---|---|
| Analyse | Day 2 - Hallucination concept | SEPARATE wrong-answer script for each incorrect MCQ option (Days 6-7 rule) |

**DAY 6 - BLOCK 1: Hook + Concept + Spaced Retrieval (Day 2)   424 chars | 3 segs | GSM-7**

~~~text
You have written and improved AI prompts. The next skill is evaluation - not just checking facts, but judging whether output is useful or only plausible-sounding. This is where Day 2 returns. Hallucination is not only wrong facts - it is fluent, confident text that is hollow or irrelevant. Four-question framework: Is it accurate? Is it relevant to my situation? Could this apply to anyone? Does it treat all people fairly?
~~~

*Bloom's: Analyse. Tone: Capability-first, discerning. Must open with capability affirmation, not a warning. Spaced retrieval: Day 2 hallucination concept.*

**DAY 6 - BLOCK 2: Example + Insight (Protected: "Confidence is a style not a signal")   407 chars | 3 segs | GSM-7**

~~~text
The question most people skip: could this have been produced without real knowledge of my context?
An AI given only a job title and asked for "key challenges" returns a list that sounds specific but fits almost any manager anywhere. Not wrong. Just not useful to you.
Confidence is a style, not a signal. The more polished the output, the more you should ask: does this actually know what I need it to know?
~~~

*Protected element: "Confidence is a style, not a signal." Do not alter without written approval.*

**DAY 6 - BLOCK 3: Challenge / MCQ   387 chars | 3 segs | GSM-7**

~~~text
AI has summarised your organisation's strategic review. A colleague has fact-checked it. The evaluation step most often skipped is:
A. Checking the document format is appropriate for the audience
B. Assessing whether the recommendations apply specifically to this organisation or to any organisation in general
C. Running the summary through AI again with updated inputs
Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test: A is formatting (not the higher-order check). C produces a different output, not a better evaluation. B is the Question 2 check from the framework.*

**DAY 6 - BONUS   379 chars | 3 segs | GSM-7**

~~~text
The three-question framework in practice:
(1) Accurate? Cross-check facts and sources.
(2) Relevant? Does it apply to your actual situation, or could this have been written about anyone?
(3) Honest about uncertainty? AI that expresses no uncertainty about a contested question is likely overstating confidence.
A ten-second check across all three beats a long review of just one.
~~~

**DAY 6 - MCQ CORRECT ANSWER SCRIPT   154 chars | 1 seg | GSM-7**

~~~text
That is the one. Accuracy is necessary but not sufficient. The deeper check: is the output genuinely contextual, or just plausibly generic? Day 7 is next.
~~~

**DAY 6 - WRONG ANSWER A SCRIPT (separate per option - Days 6-7 rule)   301 chars | 2 segs | GSM-7**

~~~text
Formatting matters, but B is the critical check. An AI-generated strategy document can be perfectly formatted, factually accurate, and still be generic advice that applies to any organisation. Question 2 of the framework catches that. Day 7 shows what to do with the output once you have evaluated it.
~~~

**DAY 6 - WRONG ANSWER C SCRIPT (separate per option - Days 6-7 rule)   284 chars | 2 segs | GSM-7**

~~~text
Regenerating gives you a different output, not a better-evaluated one. B is the check that matters - does this document actually reflect your organisation, or could it have been produced for any similar organisation? That is a question only you can answer. Day 7 covers the next step.
~~~

## Day 7 - Using AI Responsibly

| Bloom's level | Spaced retrieval | Wrong-answer rule |
|---|---|---|
| Evaluate | Days 4-5 - Prompting practice | SEPARATE wrong-answer script for each incorrect MCQ option. COMPLETE message fires after any valid MCQ reply. |

**DAY 7 - BLOCK 1: Hook + Concept + Spaced Retrieval (Days 4-5)   412 chars | 3 segs | GSM-7**

~~~text
You have covered what AI is, where it fails, how to prompt it, and how to evaluate it. The final piece is using it responsibly.
Recall the prompting from Days 4 and 5. You are accountable for every AI output you act on - just as you are for advice from a colleague. "The AI told me" is not a defence.
Three questions before any task: Should I? (privacy), Can I? (policy), Will I stand behind it? (accountability)
~~~

*Bloom's: Evaluate. Tone: Principled, professional - not preachy or moralistic. Spaced retrieval: Days 4-5 prompting practice. Must open capability-first.*

**DAY 7 - BLOCK 2: Example + Insight (Protected: privacy test + Air Canada)   453 chars | 3 segs | GSM-7**

~~~text
The privacy question: if your task involves patient names, client financials, or personal information about another person, check your workplace policy before using a public AI tool. If your work involves data about First Nations communities, Indigenous Data Sovereignty principles apply - that data is governed by those communities, not just your organisation. If you would not send the prompt to a stranger, think carefully before sending it to an AI.
~~~

*Protected elements: "If you wouldn't send the prompt to a stranger" privacy test; Air Canada tribunal case reference. Do not alter without written approval.*

**DAY 7 - BLOCK 3: Challenge / MCQ   400 chars | 3 segs | GSM-7**

~~~text
A colleague wants to use a public AI tool to draft a response to an HR matter involving a named employee. The primary consideration before starting is:
A. Whether the AI would produce a high-quality response
B. Whether entering that employee's personal details into a public AI tool is permitted under workplace policy and privacy law
C. Whether using AI would save time on this task
Reply A, B, or C
~~~

*Correct answer: B. Dual-correct-answer test: A (output quality) is relevant but not primary. C (efficiency) is last consideration. B is the privacy and policy gate that comes first.*

**DAY 7 - BONUS   347 chars | 3 segs | GSM-7**

~~~text
The accountability case from Day 2 applies here too. An airline's AI gave a passenger incorrect information about bereavement fares. A tribunal ruled the company accountable for what its AI said. "The AI told me" was not a defence. The same applies to any professional advice, assessment, or decision influenced by AI output you have not verified.
~~~

**DAY 7 - MCQ CORRECT ANSWER SCRIPT   202 chars | 2 segs | GSM-7**

~~~text
That is it. Privacy and policy compliance are the gate. If the data cannot go into the tool, the task is not available via that tool - regardless of quality or speed. The COMPLETE message is on its way.
~~~

**DAY 7 - WRONG ANSWER A SCRIPT (separate per option)   299 chars | 2 segs | GSM-7**

~~~text
Output quality matters, but it is the third consideration, not the first. B is the gate: if entering that employee's details is not permitted under policy and privacy law, the task is not available via that tool at all. Quality is irrelevant until B is answered. Your COMPLETE message is coming now.
~~~

**DAY 7 - WRONG ANSWER C SCRIPT (separate per option)   300 chars | 2 segs | GSM-7**

~~~text
Speed is always worth considering, but it is the last question, not the first. B comes before everything: is this data permitted in this tool under policy and privacy obligations? If no, the task is not available via AI at all - regardless of time saving. See the COMPLETE message coming through now.
~~~

## COMPLETE Message Suite

Fires after any Day 7 MCQ reply. v2.1 change: certificate (Option A) now requires a 10-question assessment at 80% pass threshold. No prices in the message body. No urgency or guilt language. Opens with achievement.

### Standard Variant v2.1

**COMPLETE MESSAGE - Standard v2.1 (fires after Day 7 MCQ reply)   362 chars | 3 segs | GSM-7**

~~~text
You have finished AI-Ready Australia. Seven days. Roughly 70 minutes. You now understand what AI actually does, how to work with it, and what to watch for when it gets things wrong.
Three ways to keep going:
A - Earn your certificate with a short assessment
B - Join a GPS-AI workshop to apply this at work
C - Share this course with a colleague
Reply A, B, or C
~~~

*v2.1 CHANGE: Certificate (Option A) now includes a 10-question assessment at 80% pass threshold. Update Option A handler accordingly. No urgency language. Peer voice maintained. Opens with achievement.*

### Employer / Manager Variant v2.1

**COMPLETE MESSAGE - Employer / Manager Variant v2.1   287 chars | 2 segs | GSM-7**

~~~text
You have finished AI-Ready Australia - seven days, about 70 minutes, and a real shift in how you understand AI at work. If your team needs the same: A - Roll out AI-Ready Australia to your team B - Book a GPS-AI workshop C - Earn your certificate with a short assessment Reply A, B, or C
~~~

System (v2.4): send this variant instead of the standard COMPLETE when the enrolment form's "leads a team" answer is yes.

### Standard Option Handlers v2.1

**COMPLETE - OPTION A HANDLER v2.1 (certificate requires assessment)   209 chars | 2 segs | GSM-7**

~~~text
Your certificate assessment link:
[SHORTLINK - to be configured in Twilio]
Ten questions. About 12 minutes. Pass at 80% or above and you receive a GPS-AI AI-Ready Australia certificate you can add to LinkedIn.
~~~

*v2.1 CHANGE: Assessment required for certificate. [SHORTLINK] must be configured in Twilio before go-live.*

**COMPLETE - OPTION B HANDLER v2.1   246 chars | 2 segs | GSM-7**

~~~text
The GPS-AI AI in Practice workshop takes what you have learned this week and applies it to your actual work - in a half-day session with your team.
Book a discovery call to find out if it is the right fit:
[SHORTLINK - to be configured in Twilio]
~~~

**COMPLETE - OPTION C HANDLER v2.1   186 chars | 2 segs | GSM-7**

~~~text
The enrolment link for AI-Ready Australia:
[SHORTLINK - to be configured in Twilio]
Forward it to anyone who would benefit. Seven days, no app, no prior experience needed. Free to enrol.
~~~

### Employer Option Handlers v2.1

**EMPLOYER OPTION A - Team Rollout   180 chars | 2 segs | GSM-7**

~~~text
The team enrolment link for AI-Ready Australia:
[SHORTLINK - to be configured in Twilio]
Forward to your team. Each person enrols individually. No group admin required on your end.
~~~

**EMPLOYER OPTION B - GPS-AI Organisation Workshop   206 chars | 2 segs | GSM-7**

~~~text
The GPS-AI AI in Practice workshop is designed for teams - it takes your team from AI literacy to practical application in a half-day session.
Book a discovery call:
[SHORTLINK - to be configured in Twilio]
~~~

**EMPLOYER OPTION C - Individual Certificate (employer variant)   153 chars | 1 seg | GSM-7**

~~~text
Your certificate assessment link: [SHORTLINK - to be configured in Twilio] Ten questions, about 12 minutes. Pass at 80% for a LinkedIn-ready certificate.
~~~

### 24-Hour No-Response Follow-Up v2.1

**COMPLETE - 24-HOUR NO-RESPONSE FOLLOW-UP v2.1   150 chars | 1 seg | GSM-7**

~~~text
One thing that stays with people: AI does not know when it is wrong. Confidence is a style, not a signal of accuracy. To keep going, reply A, B, or C.
~~~

*Content re-hook from Day 2 leads (not a reminder). Re-surfaces the course's most memorable line. Ultra-low friction - presents all three options again.*

**COMPLETE message QA checklist (v2.1): (1) Opens with achievement, not offer. (2) No urgency language. (3) No guilt language. (4) No prices in body. (5) Exactly 3 options. (6) Each option has a specific outcome promise. (7) Standard under 380 chars. (8) Peer voice maintained. (9) Employer: team framing is primary offer. (10) 24-hour follow-up leads with content re-hook (not a reminder). (11) Certificate now requires 10Q at 80% - all handlers updated. (12) All [SHORTLINK] markers must be configured in Twilio before go-live.**

## Nudge Messages

Nudges fire 24 hours after Block 3 if the learner has not answered that day's task (A, B or C; DONE on Day 4 and on Day 5 Variant A). One nudge per day maximum. Voice rules: never reference the learner's silence. Never say "We noticed", "Just checking in", or "Don't forget". Lead with content, not with the invitation. The CTA must feel like the lowest-friction action available.

### Day-Specific Nudges - v2.1 (updated content anchors for Days 1, 2, 3 Generic, 7)

**DAY 1 NUDGE (v2.1) - Content anchor: AI as prediction not thinking   251 chars | 2 segs | GSM-7**

~~~text
One idea from Day 1 worth sitting with: AI does not think. It predicts the next word based on patterns in billions of examples. Everything else about AI follows from that.
Day 1 is still there. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 2 NUDGE (v2.1) - Content anchor: AI produces confident wrong answers   277 chars | 2 segs | GSM-7**

~~~text
The part of Day 2 most people find genuinely useful: AI does not know when it is wrong. It produces confident incorrect answers at the same speed it produces correct ones. That distinction matters every time you use it.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 4 NUDGE   300 chars | 2 segs | GSM-7**

~~~text
Most people's first AI prompt is too vague to be useful. "Help me write an email" gets a generic email. The RACE framework fixes this: Role, Action, Context, Examples. Same question, three times more useful output.
Day 4 shows the difference. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 5 NUDGE   271 chars | 2 segs | GSM-7**

~~~text
The first AI output is rarely the best one. The three moves that improve it: redirect (change the focus), constrain (narrow the scope), reframe (change the angle). Most people only try one.
Day 5 covers all three. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 6 NUDGE   272 chars | 2 segs | GSM-7**

~~~text
Question 3 of the Day 6 evaluation check is the one most people skip: "Could this apply to anyone?" It catches fluent output that sounds right but says nothing about your situation.
Day 6 covers all four questions. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 7 NUDGE (v2.1) - Content anchor: accountability principle   277 chars | 2 segs | GSM-7**

~~~text
One line from Day 7 worth reading: you are accountable for AI output the same way you are accountable for advice you take from a colleague. If you pass it on without checking it, it is on you.
Day 7 finishes the course. Reply YES to continue. Or reply PAUSE to save your place.
~~~

### Day 3 Nudges - Sector-Specific (11 sectors, v2.1)

Route to the sector-specific nudge if sector is known. Use Generic if sector is not recorded. Nudges for options 6-10 are new in v2.1.

**DAY 3 NUDGE - Generic (v2.1)   242 chars | 2 segs | GSM-7**

~~~text
Day 3 covers where AI is actually being used in Australian workplaces right now. Not the hype version - the version that explains what real people in real jobs are doing with it today.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Healthcare   275 chars | 2 segs | GSM-7**

~~~text
A nurse at a public hospital reduced medication reconciliation cross-checks from hours to minutes using AI for the first pass - reviewing every flag before acting.
Day 3 covers what AI is actually doing in healthcare. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Construction   278 chars | 2 segs | GSM-7**

~~~text
Subcontractor compliance documents that take 3 hours to check against WHS requirements can be done in under an hour with AI flagging the gaps - and the WHS coordinator verifying each one.
Day 3 covers AI in construction. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Financial Services   273 chars | 2 segs | GSM-7**

~~~text
A Statement of Advice that takes 4 hours to draft can take 90 minutes when AI produces the first version from meeting notes. The adviser still reviews every word and signs off.
Day 3 covers AI in financial services. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Retail/Hospitality   235 chars | 2 segs | GSM-7**

~~~text
AI can turn a customer complaint into a draft response in under 3 minutes instead of 20. The manager still reviews, adjusts the tone, and approves it.
Day 3 covers AI in retail. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Education/RTO   290 chars | 2 segs | GSM-7**

~~~text
Generating first-draft formative feedback for 30 students takes a trainer a full day. With AI doing the first pass, it is 3 hours - because the trainer reviews every piece before it reaches the learner.
Day 3 covers AI in education. Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Government (ARCHIVED - DO NOT LOAD)   297 chars | 2 segs | GSM-7**

~~~text
A first-draft DA assessment from AI takes 20 minutes instead of 3 hours - because it cross-references the planning scheme automatically. The officer still reviews, validates, and makes the delegated decision.
Day 3 covers AI in government. Reply YES to continue. Or reply PAUSE to save your place.
~~~

New in v2.1 - Sector Nudges for Options 6-10

**DAY 3 NUDGE - Legal Services   292 chars | 2 segs | GSM-7**

~~~text
AI contract review in Australian law firms flags clause inconsistencies across a 200-page document in 8 minutes. The solicitor still reads every flagged item and makes the call. The AI shortens the search. The judgement does not move.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Resources and Mining   272 chars | 2 segs | GSM-7**

~~~text
AI analysis of sensor data from mining equipment can flag bearing failure patterns 11 days before breakdown - from data no human analyst could monitor at that scale. The maintenance supervisor still makes the call.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Manufacturing   277 chars | 2 segs | GSM-7**

~~~text
AI visual inspection on a food manufacturing line checks every unit - not a 3% spot sample. The humans still make every rejection decision. The AI extends what it is physically possible for a person to check in a shift.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Tourism and Hospitality   272 chars | 2 segs | GSM-7**

~~~text
AI drafts TripAdvisor review responses in seconds. The manager edits and approves every reply before it posts. Response time down from 25 minutes to 8. The AI does the structure. The human makes the judgement call.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Agriculture   282 chars | 2 segs | GSM-7**

~~~text
AI satellite analysis can flag early-stage crop disease across 8,500 hectares in hours - before it is visible to ground inspection. The agronomist still makes every treatment decision. The AI extends what one person can see.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

**DAY 3 NUDGE - Government and Not-for-Profit   270 chars | 2 segs | GSM-7**

~~~text
A first-draft DA assessment from AI takes 20 minutes instead of three hours. The planning officer still reviews, validates, and makes the delegated decision. Day 3 covers AI in government and not-for-profit work.
Reply YES to continue. Or reply PAUSE to save your place.
~~~

## Keyword Handlers

All keyword matching is case-insensitive. Numbers (1-9) route to DEFAULT unless in the sector intake context. Any reply containing the word STOP or UNSUBSCRIBE is treated as STOP; other fuzzy matches (e.g. "halp") route to DEFAULT. Before launch, test whether Twilio's own opt-out handling intercepts STOP before the Studio flow.

### STOP

**STOP HANDLER - Acknowledgement (24-hour hold)   157 chars | 1 seg | GSM-7**

~~~text
Unsubscribing in 24 hours. Before you go - reply PAUSE to save your place and resume any time. To still unsubscribe, do nothing - it completes automatically.
~~~

*System: mark status STOP-PENDING. Suspend all scheduled messages immediately. After 24hr with no PAUSE reply: change to UNSUBSCRIBED, archive record. If PAUSE received within 24hr: process as PAUSE, cancel STOP-PENDING.*

### PAUSE

**PAUSE HANDLER - Acknowledgement   77 chars | 1 seg | GSM-7**

~~~text
Paused. Your place is saved. Reply RESUME whenever you are ready to continue.
~~~

*System: record {pause_date, last_completed_day, last_completed_block}. Suspend all scheduled messages. 30-day clock starts if no RESUME within 30 days.*

### RESUME

**RESUME HANDLER - Choice prompt   129 chars | 1 seg | GSM-7**

~~~text
Welcome back. Two options:
CONTINUE - pick up from where you left off
RESTART - start fresh from Day 1
Reply CONTINUE or RESTART.
~~~

*Fires only if (resume_date - pause_date) <= 30 days. If >30 days: route to DROP-RECOVERY instead.*

**RESUME - UNRECOGNISED REPLY (learner sends something other than CONTINUE or RESTART)   72 chars | 1 seg | GSM-7**

~~~text
Reply CONTINUE to pick up where you left off, or RESTART to begin again.
~~~

*Send once. If second reply also unrecognised: route to DEFAULT, remain in PAUSE state.*

### CONTINUE and RESTART (post-RESUME-CHOICE)

**CONTINUE HANDLER - Confirmation   68 chars | 1 seg | GSM-7**

~~~text
Continuing from Day [N]. Your next message arrives tomorrow morning.
~~~

*System: resume from last_completed_day + 1. Send at 8am learner local time following morning. Clear PAUSE status. Record {resume_date, resume_type: CONTINUE}.*

**RESTART HANDLER - Confirmation   62 chars | 1 seg | GSM-7**

~~~text
Starting fresh. Your welcome message arrives tomorrow morning.
~~~

*System: reset to Day 0. Send Day 0 welcome at 8am following morning. If sector previously recorded: skip sector intake (Message 2), send Messages 1 and 3 only. Clear PAUSE status. Reset DONE_DAY4 and DONE_DAY5 to FALSE.*

### HELP

**HELP HANDLER   156 chars | 1 seg | GSM-7**

~~~text
Commands: PAUSE (save place), RESUME (continue), STOP (unsubscribe), BONUS (extra content), DONE (task done). You are on Day [N]. Questions? [SUPPORT_EMAIL]
~~~

*System: inject current day number. [SUPPORT_EMAIL] must be resolved before go-live. HELP is neutral - does not pause delivery or change timing.*

### DONE - Day 4 and Day 5

**DONE HANDLER - Day 4   74 chars | 1 seg | GSM-7**

~~~text
Saved. You will use that output tomorrow in Day 5. See you in the morning.
~~~

*System: record DONE_DAY4 = TRUE.*

**DONE HANDLER - Day 5   39 chars | 1 seg | GSM-7**

~~~text
Solid work. See you tomorrow for Day 6.
~~~

*System: record DONE_DAY5 = TRUE.*

**DONE HANDLER - Outside Days 4 and 5 (route to DEFAULT)   104 chars | 1 seg | GSM-7**

~~~text
Not sure what to do with that. Reply A, B, or C to answer today's question. Reply HELP for all commands.
~~~

*DONE sent on Days 1-3, 6, 7 or post-completion: route to DEFAULT. Does not change delivery timing.*

### BONUS - Repeat Handler

**BONUS REPEAT HANDLER (BONUS sent twice in one day)   80 chars | 1 seg | GSM-7**

~~~text
You have already got today's bonus. Tomorrow's arrives with Day [N+1]. Worth it.
~~~

v2.3 routing note - two-BONUS model: In the Govt/NFP, Healthcare, and Agriculture variants, a learner's FIRST BONUS request on Day 3 fires the standard sector BONUS. A SECOND BONUS request on the same day fires the new First Peoples BONUS (FP-07/08/09). The Repeat Handler above applies from the THIRD request onwards. This requires a small Twilio Studio update to count Day 3 BONUS requests per learner.

### DEFAULT - Unrecognised Input

**DEFAULT HANDLER (unrecognised input)   104 chars | 1 seg | GSM-7**

~~~text
Not sure what to do with that. Reply A, B, or C to answer today's question. Reply HELP for all commands.
~~~

*Does not pause the course. Does not change delivery timing. Edge cases: numbers 1-9 on non-intake days route here. Fuzzy-match keywords (halp, dont) route here; anything containing STOP or UNSUBSCRIBE goes to STOP.*

**DEFAULT HANDLER - Day 4 (unrecognised input on Day 4)   122 chars | 1 seg | GSM-7**

~~~text
Not sure what to do with that. Today's task: write your RACE prompt, try it, then reply DONE. Reply HELP for all commands.
~~~

*Use on Day 4 instead of the general DEFAULT reply, because Day 4 ends with a DONE task, not a quiz question. Does not change delivery timing.*

### Post-Completion Handler

**POST-COMPLETION HANDLER (any message after course complete)   73 chars | 1 seg | GSM-7**

~~~text
You have completed AI-Ready Australia. To explore what's next: [CERT_URL]
~~~

## PAUSE / RESUME Flow - Full Specification

### Schedule Logic

| Event | Trigger | Immediate action | Schedule action |
|---|---|---|---|
| PAUSE | Learner sends PAUSE | Send PAUSE-ACK. Record {pause_date, last_completed_day, last_completed_block}. | Suspend all outbound messages immediately. Do not start 30-day clock yet. |
| RESUME (<=30 days) | Learner sends RESUME within 30 days of pause_date | Check: (resume_date - pause_date) <= 30 days. Send RESUME-CHOICE. | Await CONTINUE or RESTART reply. |
| RESUME (>30 days) | Learner sends RESUME after 30 days | Route to DROP-RECOVERY instead of RESUME-CHOICE. | Do not resume from last position. Follow DROP-RECOVERY protocol. |
| CONTINUE | Learner replies CONTINUE after RESUME-CHOICE | Send CONTINUE-CONFIRM. | Resume from {last_completed_day + 1} at 8am learner local time following morning. Clear PAUSE status. Record {resume_date, resume_type: CONTINUE}. |
| RESTART | Learner replies RESTART after RESUME-CHOICE | Send RESTART-CONFIRM. | Reset to Day 0. Send Day 0 welcome at 8am following morning. If sector previously recorded: skip sector intake. Reset DONE_DAY4 and DONE_DAY5 to FALSE. |
| 30-day PAUSE expiry | No RESUME received within 30 calendar days of pause_date | Route to DROP-RECOVERY protocol. | Send DROP-RECOVERY re-engagement attempt. |
| Unrecognised reply after RESUME-CHOICE | Learner sends something other than CONTINUE or RESTART | Send RESUME-CHOICE again once. If still unrecognised: send DEFAULT. Remain in PAUSE state. | No change to schedule. |

## DROP-RECOVERY Protocol

DROP-RECOVERY fires when a learner has been inactive without a PAUSE command. Trigger windows: 7 days after Day 1-2 drop (no MCQ reply), 14 days after Day 3-6 drop, or 30 days after PAUSE with no RESUME.

**DROP-RECOVERY - Re-engagement Attempt (fires on 30/14-day drop trigger)   247 chars | 2 segs | GSM-7**

~~~text
You started AI-Ready Australia [N] days ago and reached Day [X]. The practical skills - prompting, evaluating, and responsible use - are in Days [X+1] onwards.
If you want to continue, reply YES and we will pick up from Day [X+1] tomorrow morning.
~~~

*Dynamic: [N] = days since enrolment, [X] = last completed day. Trigger: 7 days after D1-D2 drop, 14 days after D3-D6 drop, or 30 days after PAUSE with no RESUME.*

**DROP-RECOVERY - YES Response (learner replies YES to re-engagement)   64 chars | 1 seg | GSM-7**

~~~text
Back on track. Day [X+1] arrives tomorrow morning. See you then.
~~~

*System: resume from last_completed_day + 1. Send at 8am learner local time following morning. Clear drop status.*

**DROP-RECOVERY - Compassionate Close (no response to re-engagement attempt)   136 chars | 1 seg | GSM-7**

~~~text
This is the last message from AI-Ready Australia. You can re-enrol any time at [ENROL_URL]. Your course record is deleted after 90 days.
~~~

*System: send 7 days after the re-engagement attempt if there is no reply. Mark status CLOSED. Send once. No further messages unless learner re-enrols.*

**After the compassionate close: mark learner status CLOSED. No further messages unless learner actively re-enrols via the enrolment URL. On re-enrolment, treat as a new learner (reset all flags) unless system can identify returning learner and offer to resume from last position.**

## Post-Completion Nurture - Email Outline

Delivered via Mailchimp to learners who provided email at enrolment. SMS is not used for post-completion nurture after the COMPLETE suite. Three emails in the sequence.

| Email | Timing | Subject line (draft) | Primary CTA | Notes |
|---|---|---|---|---|
| D8 Certificate | Day 8 post-enrolment | Your AI-Ready Australia certificate is waiting | Claim your certificate [CERT_URL] | Deliver certificate as shareable, LinkedIn-ready credential. Pre-verified from course completion. |
| D12 Workshop | Day 12 post-enrolment | The next step: applying AI with Australian peers | Book a workshop place [WORKSHOP_URL] | Workshop offer. Small group, Australian context. Real work challenges. Not a sales email - a specific offer. |
| D18 Referral | Day 18 post-enrolment | Know someone who would benefit from this? | Share the course [ENROL_URL] | Referral ask. Keep it simple. One action only. NPS proxy: high C selection from COMPLETE message predicts high referral rate. |

**COMPLIANCE NOTE**

~~~note
Email compliance at enrolment: required at enrolment (certificate framing). Non-pre-ticked marketing consent checkbox. Privacy notice naming Mailchimp/Intuit USA. Retention: 90 days for non-completers, 12 months for completers without email marketing consent, 24 months for completers with consent. Automated Mailchimp cleanup required.
~~~

## Cost Model - see Cost Breakdown and Reconciliation v2 (10 June 2026)

Pilot planning rate: AUD $0.092 per segment (Twilio AU long code, mid pay-as-you-go), as verified in the Cost Breakdown and Reconciliation v2 (10 June 2026). AU short code at scale: about AUD $0.023 per segment. Ideal completer: AUD $7.68. Blended per enrolled learner: AUD $5.94 in the Cost Breakdown; the v2.3.1 change log says about AUD $6.25 - confirm which is current. The table below is the superseded v2.0 model, kept for history only.

| Scenario | Segs/day | 7-day total | Cost/learner | vs v1.0 |
|---|---|---|---|---|
| Engaged learner (MCQ answered, no BONUS, no nudge) | 11 | 77 | AUD $0.85 | -AUD $0.20 (-19%) |
| Engaged + 30% nudge rate | 11.6 | 81 | AUD $0.89 | -AUD $0.16 (-15%) |
| Engaged + BONUS every day (opt-in) | 14 | 98 | AUD $1.08 | -AUD $0.15 (-12%) |
| With encoding compliance on COMPLETE message | Saves 3 segs on final send | - | AUD $0.03 additional saving | COMPLETE was 6 segs (Unicode); now 3 segs (GSM-7) |
| 1,000 learners total (P1+P2 combined saving) | - | - | AUD $780 vs AUD $1,050 | -AUD $270 (-26%) |
| 10,000 learners (P1+P2 combined saving) | - | - | AUD $7,800 vs AUD $10,500 | -AUD $2,700 (-26%) |

## Appendix - QA Quick Reference

### Critical Checks (must pass before any day goes live)

- Dual-correct-answer test passed on every MCQ - can a reasonable person argue any wrong answer is also correct?
- Days 6-7: separate wrong-answer scripts written for EACH incorrect option (not a combined script)
- Day 5: both Variant A and Variant B of Block 3 present and routed correctly to DONE_DAY4 flag
- COMPLETE message suite present alongside Day 7 scripts
- Generic Day 3 fallback present for learners with no sector captured
- No Unicode characters in any message (Smart Encoding ON as backup)
- ACMA Sender ID registered before 1 July 2026

### High-Priority Checks

- All B1 and B2 blocks within 380-459 (3 segments), except the approved 4-segment blocks: Day 3 Healthcare B2, Construction B2, Education B2 and Government/NFP B1
- Days 6-7 Block 1 opens with capability affirmation (not a warning)
- Spaced retrieval present: Day 3 (Day 1 definition), Day 6 (Day 2 hallucination), Day 7 (Days 4-5 prompting)
- PAUSE and STOP keywords in the Day 1 Block 1 footer only (not on other days)
- HELP keyword mentioned in Day 4 Block 1 (second and final scheduled mention)
- No banned phrases: never "just checking in", "we noticed", "don't forget", "still there?" or "reminder"; no guilt, urgency or countdowns; none of the GPS-AI banned words (game-changing, revolutionary, cutting-edge, leverage as a verb, disruptive, seamless)
- British English throughout (practise, analyse, programme, organisation, centre)

### Standard Checks

- Character counts confirmed by actual count (not estimate)
- Bloom's level correct for each day (Remember / Understand / Apply / Analyse / Evaluate)
- Australian workplace reference present in B1 or B2 each day
- All [PLACEHOLDER] markers resolved before go-live
- Protected content elements intact and unaltered

### Protected Content Registry

| Element | Day | Block | Do not alter without written approval |
|---|---|---|---|
| RACE contrast prompt pair (before/after example) | 4 | B2 | Core demonstration of the RACE framework. Altering changes the learning outcome. |
| Nurse accountability example (AHPRA) | 3 | B2 (Healthcare) | Confirmed medically and legally accurate as of May 2026. Sector-specific verification required on update. |
| Air Canada / airline tribunal case | 2 and 7 | B2 | Confirmed legally accurate. Reference case for AI accountability in both hallucination and accountability lessons. |
| "Confidence is a style, not a signal." | 6 | B2 | Core pedagogical anchor for the evaluation lesson. Altering weakens the Day 6 learning outcome. |
| Privacy test: "If you would not send the prompt to a stranger..." | 7 | B2 | Core application test for responsible use. Altering changes the evaluative frame. |
| Redirect / constrain / reframe examples | 5 | B2 | Three-move framework. Examples are calibrated to be distinct and memorable. Do not conflate. |
| GPS-AI \| AI-Ready Australia \| SMS Production Bible v2.4<br>Bunbury, Western Australia \| gps-ai.com.au \| GPS-AI Confidential \| October 2026 |  |  |  |
