---
name: "sms-re-engagement-designer"
description: "Designs and writes what happens when a learner in a GPS-AI SMS or WhatsApp micro-course goes quiet: day-specific nudges, the PAUSE and RESUME flow with its schedule logic, drop recovery and the course-close message, and audits of those scripts. Use for \"write the Day 4 nudge\", \"design the pause flow\", \"learner stopped responding\", \"drop recovery\", \"audit the nudges\". Not for email win-back or list re-engagement (email-sequence-builder), daily lesson scripts (sms-course-designer), the COMPLETE follow-up (conversion-moment-optimizer) or generic reactivation campaigns (small-business:reactivate, marketing:email-sequence)."
---

# SMS Re-engagement Designer

Owns every message between a learner's last reply and their next one. Four modes: NUDGE, PAUSE-RESUME, DROP-RECOVERY and AUDIT.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop and report when done.

## What to read first

The shared files live in `sms-course-designer`'s folder (search for `**/sms-course-designer/references/*.md`; read the files, do not run that skill).
- `references/message-standards.md`: lengths, encoding, keywords, STOP rules, voice, QA.
- The course profile (for AI-Ready Australia, `references/course-profile-ai-ready-australia.md`): content anchors and emotional state by day, timings, current scripts.
- `references/production-bible.md`: the approved nudges, keyword replies, PAUSE and RESUME specification and drop-recovery protocol. Start from these; never rewrite them from memory. This copy is Bible v2.4; the master is v2.4.7, so apply the "Bible changes since the v2.4 copy" section in `sms-course-designer`'s SKILL.md over it (all nudges, nudge timing, reply attribution, YES safety net, drop recovery, Day 7 finish line, resume time, STOP, START and HELP handling, the v2.4.6 keyword matching rule, and the v2.4.7 pause, resume and RESTART rules).

Count every message with `sms-course-designer`'s `scripts/count_segments.py` (if Python is unavailable, count by hand with the 160/153 rule and label the counts manual).

If the files cannot be found, ask Andrew to attach the Production Bible; do not invent timings, scripts, thresholds or regulator names.

## Principles

1. **Re-hook, never remind.** The learner knows they went quiet. Lead with one specific, interesting detail from that day's content (from the block they completed last, where known), then a light invitation. Never "you haven't replied", "just checking in" or "we noticed". Messages speak as the course, not as Andrew or GPS-AI.
2. **One touch per silence.** One nudge per non-response event, never a sequence, and no escalation in tone if the learner goes quiet again later. Drop recovery is a separate later event.
3. **Lowest-friction reply.** End with the day's own task reply and its reward, naming the day: "Reply A, B or C to the Day N question to see the answer. Or reply PAUSE to save your place." (DONE on Day 4 and Day 5 Variant A). Never ask for YES in a nudge: the course runs on a timetable, so nothing needs to "continue". A quiet YES safety net catches stray YES replies (Bible v2.4.2). Drop recovery asks for RESUME, the word the PAUSE acknowledgement teaches (Bible v2.4.3). After STOP, START is the way back (Bible v2.4.5): never ask a learner who left to reply YES.
4. **No guilt, urgency or countdowns.** Curiosity and respect work; pressure on a personal phone does not.
5. **Meet the learner's state.** Early-day silence is usually logistics; later-day silence is often friction with harder content. Use the profile's emotional map; for uncertain days, stress-test with `learner-emotional-arc-designer`.

## Timings

All trigger timings come from the course profile (for AI-Ready Australia, section 6: nudge, PAUSE and RESUME limit, drop-recovery windows, close). Use them as written; if a timing is missing or two sources disagree, raise it with Andrew rather than choosing silently. Example: an AI-Ready Australia nudge fires once, a set gap after Block 3 with no answer to that day's task (A, B or C; DONE on Day 4 and Day 5 Variant A), only between 6am and 9pm local and always before the next day's Block 1 (Bible v2.4.1; where the course profile still says 24 hours, v2.4.1 wins). A reply sent before the next day's Block 1 counts for the earlier day. On Day 7 the Day 7 finish line (the learner's usual time on the day after Day 7 Block 3) takes the place of the next day's Block 1, and COMPLETE goes there if there is no answer (Bible v2.4.3). Drop recovery fires only 30 days after PAUSE with no RESUME; quiet learners who never paused still receive the whole course, so they are not "dropped" (where the course profile still lists 7-day and 14-day drop windows, v2.4.3 wins). The close goes 7 days after an unanswered drop-recovery message.

STOP is never treated as a silence to re-engage. Since Bible v2.4.5, STOP unsubscribes at once (Twilio blocks the number for its own keywords; the course system unsubscribes STOP phrases: replies containing STOP or UNSUBSCRIBE and, since v2.4.6, a reply that is only one of Twilio's other opt-out words with punctuation, such as "Cancel."), and START within 90 days brings the learner back to where they were; unsubscribed learners otherwise get silence. `message-standards.md` section 8 (24-hour hold) is out of date until the refresh.

## Modes

### NUDGE
Output per day requested:

```
DAY [N] NUDGE
Trigger: [from the profile]
[measured count line from the script]

[message]

Content anchor: [the specific detail used]
State it meets: [one line from the emotional map]
```

Length: 160-280 characters, ceiling 300. No exclamation marks. Check the hook against that day's Block 3 and answer replies: it must not give away or contradict the answer, because the ending invites an answer straight after it. For personalised days (AI-Ready Australia Day 3), write one per variant when asked; the Bible already holds 11 sector nudges.

### PAUSE-RESUME
Output: PAUSE acknowledgement, RESUME choice (CONTINUE or RESTART), the unrecognised-reply handler, CONTINUE and RESTART confirmations, plus the schedule-logic table (event, trigger, immediate action, schedule action, data recorded). Rules:
- The PAUSE acknowledgement confirms and gives the RESUME keyword. Do not mention the 30-day limit there.
- RESUME presents both options evenly. CONTINUE feels like picking up, RESTART like a fresh start, neither like failure.
- Keyword replies stay under 200 characters.
- A course day counts as completed only once its Block 3 has been sent: a learner who pauses partway through a day (or unsubscribes and returns with START) replays that day from Block 1, and "Continuing from Day [N]" names it (Bible v2.4.7).
- RESUME, CONTINUE and RESTART act only for paused learners (or a waiting drop-recovery message); from anyone else they are unrecognised input and get the reply for their state. The RESUME choice reads "RESTART - start the course again"; RESTART clears every answer, BONUS, YES re-send and nudge record from the first run, keeping the enrolment form answers (Bible v2.4.7).
- A paused learner who sends START gets the PAUSE acknowledgement text, as for YES (Bible v2.4.5); a learner who unsubscribed while paused and comes back with START is restored to PAUSE with the 30-day clock restarted.
- Keywords count with punctuation or emoji around them ("Resume.", "Continue!") under the Bible v2.4.6 matching rule. "Help?" gets the COURSE HELP REPLY and does not use up the one unrecognised reply while RESUME-CHOICE waits.

### DROP-RECOVERY
Output: the re-engagement message, the RESUME reply (RESUME, CONTINUE or YES accepted), the unrecognised-reply handler, the compassionate close, and the status and data specification. Rules:
- One attempt, for paused learners only. "You paused at Day [X]" names the day the learner was on when they paused, even partway through it (Bible v2.4.7). Open with something worth coming back for from where the learner stopped. Restart at the learner's usual delivery time, not a fixed hour.
- "Help?" while the re-engagement message waits gets the COURSE HELP REPLY and does not count as the one unrecognised reply (Bible v2.4.6).
- After the close, a CLOSED learner who sends START, RESUME, CONTINUE or YES within 90 days of the close goes back to where they paused (PAUSE acknowledgement; pause_date reset to that day); anything else gets no reply (a named exception to "never leave input unanswered", Bible v2.4.5). Re-enrolling on the web form starts fresh.
- The close leaves the door open with a re-enrol link and says plainly what happens to their data, matching GPS-AI's privacy policy. Data wording goes to a human legal check before go-live.

### AUDIT
Check scripts against these lists, then give numbered fixes ranked by launch risk and a pilot-ready verdict.
- **Critical:** no message references the learner's silence; every nudge has a specific content anchor; all within length ceilings and GSM-7 clean; RESUME offers both options evenly; drop recovery fires once; the close includes re-enrolment and a data statement; no guilt or urgency anywhere; STOP is handled as Bible v2.4.5 and v2.4.6 (instant unsubscribe, including "Cancel." and the other opt-out words with punctuation; START brings learners back within 90 days); no reply promises an outcome the learner's state does not give.
- **High:** tone matches the day's emotional state; reply friction is minimal; confirmations set clear timing; the PAUSE acknowledgement does not mention the 30-day limit; voice rules followed.

## Who does what

| Need | Skill |
|---|---|
| Day content anchors, current scripts, lesson changes | `sms-course-designer` |
| Day 3 sector nudge anchors | `au-sector-content-specialist` |
| Tone for a specific archetype or day | `learner-emotional-arc-designer` |
| Which nudges worked in the pilot | `sms-analytics-interpreter` (then AUDIT here) |
| The post-COMPLETE 24-hour follow-up | `conversion-moment-optimizer` |
| Email follow-up for lapsed learners | `email-sequence-builder` (copy), then `mailchimp-journey-builder` (build) |
| SMS flow build | No skill builds Twilio Studio flows: give Andrew the schedule-logic table as the build specification |
| Data and privacy wording | A human legal check |

## Metrics this flow produces

Pass these to `sms-analytics-interpreter` after the pilot: nudge response rate by day, PAUSE rate by day, CONTINUE versus RESTART split, RESUME rate within 30 days, drop-recovery RESUME rate, close rate by last completed day.

## Done

Every requested message is written with a measured count, trigger and anchor; schedule or data specifications are included where the mode calls for them; and any change to the Bible follows the path in `message-standards.md` section 11.

## Skill record
- Version: 2.7 (21 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 9)
- Full history: Notion > Skills Register > sms-re-engagement-designer
- Recent changes (last 3):
  - 2.7 (21 Oct 2026): Bible v2.4.7: a day paused partway through replays from Block 1; RESUME, CONTINUE and RESTART only for paused learners; RESTART says "start the course again" and clears the first run; drop-recovery [X] is the day the learner was on
  - 2.6 (20 Oct 2026): Bible v2.4.6: STOP phrases include opt-out words with punctuation ("Cancel."); keywords count with punctuation or emoji; "Help?" does not use up the unrecognised-reply allowance in RESUME-CHOICE or drop recovery; AUDIT STOP check updated
  - 2.5 (20 Oct 2026): Bible v2.4.5: STOP unsubscribes at once (Twilio and phrases); START brings learners back within 90 days; closed learners can return with START, RESUME, CONTINUE or YES; START while paused handled as YES; AUDIT STOP check updated