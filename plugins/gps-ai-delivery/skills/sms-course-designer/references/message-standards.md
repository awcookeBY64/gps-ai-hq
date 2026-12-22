# Message standards for GPS-AI SMS micro-courses

The shared rulebook for every SMS skill. Course-agnostic: a course profile can change the defaults (lengths, days, keywords) and says so explicitly. The AI-Ready Australia values below come from its Production Bible (v2.4, 10 October 2026).

## Contents
1. Platforms
2. Encoding and segments
3. Length targets
4. Day structure
5. Quiz questions (MCQs) and reply scripts
6. Teaching rules
7. Keywords and routing
8. Unsubscribe (STOP) and the law
9. Voice
10. QA checklist
11. How the Bible gets changed

## 1. Platforms

| Platform | Reply format | Links | Notes |
|---|---|---|---|
| SMS (default when unspecified) | Single character (A, B, C) or one keyword | Shortened URL | Most restrictive: cost is per segment |
| WhatsApp | Single character or short word | Rich preview | Same length targets as SMS |
| Teams or Slack | Character, emoji or word | Full URL | Same length targets as SMS |

## 2. Encoding and segments

SMS is billed by the segment, so characters cost money.

- **GSM-7** (plain characters): 160 characters fit one segment; longer messages split into segments of 153.
- **UCS-2** (anything outside GSM-7): 70 characters fit one segment; longer messages split into segments of 67. One stray character switches the whole message, which can double its cost.
- **Prohibited in message text:** em dashes, en dashes, curly or smart quotes, the ellipsis character, bullet characters, non-breaking spaces, emoji on SMS. Use hyphens, straight quotes and three full stops.
- **GSM-7 extended characters** count as two: `^ { } [ ] ~ | \` and the euro sign.
- Twilio Smart Encoding should be ON as a backstop, never as the plan.
- **Count, never estimate.** Run `scripts/count_segments.py` on every new or changed message, after substituting realistic values for placeholders such as [SHORTLINK] or [N] (brackets count double, and placeholder text is a different length from the real value). If Python is not available, count by hand with the 160/153 rule and label the counts "manual". Every label in Bible v2.4 was recounted from its message text on 10 October 2026; keep it that way by recounting whenever a message changes.

## 3. Length targets

AI-Ready Australia defaults (Bible v2.0 onwards, chosen to keep teaching blocks at 3 segments). Segment capacity in GSM-7: 1 segment = 160 characters, 2 = 306, 3 = 459, 4 = 612.

| Message | Target characters | Segments | Hard ceiling |
|---|---|---|---|
| Block 1 - hook and concept | 380-459 | 3 | 1,200 |
| Block 2 - example and insight | 380-459 | 3 | 1,200 |
| Block 3 - challenge and MCQ | 280-360 | 2-3 | 1,200 |
| BONUS (opt-in) | 280-400 | 2-3 | 600 |
| Nudge | 160-280 | 1-2 | 300 |
| MCQ correct / wrong reply (lower-order days) | under 200 / under 260 | 1-2 | 320 |
| MCQ wrong reply, per option (higher-order days) | under 320 | 2 | 400 |
| COMPLETE message | under 420 | 3 | 500 |
| Option A, B, C replies and keyword replies (incl. RESUME choice) | under 200 | 1-2 | 280 |
| COMPLETE 24-hour follow-up | under 280 | 1-2 | 300 |
| Drop-recovery message | under 280 | 1-2 | 300 |
| Course-close message | under 200 | 1-2 | 280 |
| Day 0 messages | under 280 | 1-2 | 400 |

Anything from 460 characters costs a fourth segment, so 459 is the top of the 3-segment band (corrected in Bible v2.4; v2.3 said 380-480). Targets are guidance; ceilings are hard limits. When a block runs over, cut padding before cutting teaching. Never cut protected content (see the course profile). Blocks the course profile lists as approved exceptions (deliberately at 4 segments) are not faults.

## 4. Day structure

- Day 0: welcome and intake. No teaching. Confirms enrolment, sets expectations, captures anything the course personalises on (for example sector). Skip any intake question the enrolment form already answered.
- Teaching days: exactly three blocks with a short automated gap between them (the profile sets it; AI-Ready Australia's original design used 30 seconds) - Block 1 hook and concept, Block 2 example and insight, Block 3 challenge and MCQ.
- BONUS is a fourth block, sent only when the learner asks, at most once per day unless the profile defines a second BONUS.
- Final day: the COMPLETE message fires after the last MCQ reply (owned by `conversion-moment-optimizer`).
- Delivery at the learner's chosen local time; next day's messages follow the schedule, not the learner's reply.

## 5. Quiz questions (MCQs) and reply scripts

- Three options (A, B, C) unless a two-option contrast teaches better; record the reason in QA.
- Exactly one correct answer, answerable from Blocks 1 and 2 alone, with at least one genuinely tempting wrong answer.
- **Dual-correct-answer test:** if a reasonable person could argue a wrong option is also right, rewrite the scenario. This is a structural fault, not style.
- Scenario-based, never recall or trick questions.
- Wrong-answer replies: one combined reply on Remember, Understand and Apply days; a **separate reply per wrong option** on Analyse and Evaluate days, because each option fails for a different reason.
- Correct-answer reply: affirm briefly, add one line of depth, point to tomorrow or offer BONUS.

## 6. Teaching rules

- One concept per day. A second idea belongs in another day or the BONUS.
- Spaced retrieval: later days briefly recall earlier concepts at the points the course profile sets.
- Higher-order days (Analyse, Evaluate) open from capability, not warning: "You can now do X well - here is how to do it confidently", not "Be careful about X".
- Every teaching day carries a recognisably Australian workplace example.
- Branching: when a day sets a task (for example reply DONE), the next day needs two versions of the dependent block - task done and task not done - routed on a stored flag.
- The 10-minute rule: a day's three blocks plus the MCQ take under 10 minutes.

## 7. Keywords and routing

Matching is case-insensitive. Each keyword needs a reply script and a system note saying what the platform records and does.

| Keyword | Effect |
|---|---|
| A, B, C | Record the answer; send the correct or wrong reply; schedule continues |
| BONUS | Send today's BONUS once; repeats get the repeat reply |
| DONE (task days only) | Record the task flag; acknowledge. On other days route to DEFAULT |
| HELP | List commands and current day; no change to schedule |
| PAUSE | Save position, suspend all sends, acknowledge |
| RESUME | Offer CONTINUE or RESTART (or route to drop recovery after the pause limit) |
| STOP | See section 8 |
| Anything else | DEFAULT reply: how to answer today, and HELP. Never leave input unanswered |
| Any message after completion | Post-completion reply |

Keyword reminders appear only on the days the course profile names, to keep messages short.

## 8. Unsubscribe (STOP) and the law

- STOP must always unsubscribe without further action from the learner. Suspend every scheduled message immediately.
- Offering PAUSE as an alternative is fine. Never require a second reply, a login or extra personal details to leave.
- ACMA's rule is that an unsubscribe request must be actioned within **5 working days** ([ACMA fact sheet](https://acma.gov.au/sites/default/files/2024-05/Fact%20sheet%20-%20email%20and%20SMS%20unsubscribe%20rules.pdf), checked 9 October 2026). AI-Ready Australia completes it automatically after 24 hours unless PAUSE arrives, which is inside that limit. Describe it that way: "completes in 24 hours, inside the 5-working-day limit", never "a 24-hour legal requirement".
- Legal wording in STOP, COMPLETE and close messages, and privacy statements, goes to a human legal check before go-live. Skills give context, not legal advice.

## 9. Voice

- Peer, warm, plain. A colleague who knows the topic, not a teacher or a marketer.
- British English. Reading age around 12-14. No jargon without a same-message definition.
- No exclamation marks in nudges or re-engagement messages.
- Never: "just checking in", "we noticed", "don't forget", "still there?", "reminder", guilt, urgency or countdowns.
- GPS-AI house rules apply: banned words and signature phrases as `gps-ai-brand-qa` holds them.

## 10. QA checklist

**Critical (fail = not ready):**
- Dual-correct-answer test passed on every MCQ.
- Separate wrong-answer replies per option on Analyse and Evaluate days.
- Both branches present wherever a day depends on a task flag.
- COMPLETE suite present alongside the final day.
- A generic fallback exists for every personalised day.
- No prohibited characters; every message counted with the script and within its ceiling.
- STOP behaves as section 8 describes.
- Every unrecognised input has a DEFAULT path.

**High priority:**
- Blocks within their target band, not just under the ceiling, unless listed as an approved exception in the profile.
- Higher-order days open from capability.
- Spaced retrieval present where the profile requires it.
- Keyword reminders only on the profile's days.
- British English and voice rules.

**Standard:**
- Bloom level correct for the day.
- Australian example present.
- Every [PLACEHOLDER] listed for resolution before go-live.
- Protected content unchanged (or approved in writing by Andrew).

## 11. How the Bible gets changed

Andrew's Word file is the master. The Markdown copy is never edited to make a change. Every skill uses the same path:
1. Draft the change as message cards (format in `sms-course-designer`), with measured counts and the reason.
2. Andrew approves it and updates the Word master (protected content needs his written approval).
3. Refresh the Markdown copy from the updated Word file and re-run `scripts/count_segments.py --bible`.
