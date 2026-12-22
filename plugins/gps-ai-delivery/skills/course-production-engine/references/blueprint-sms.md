# Blueprint: SMS micro-course (full specification)

Status: active. Governs messaging-platform-delivered micro-learning: SMS, WhatsApp, Teams, or
Slack. Typically 5-10 days. For multi-module online courses, use blueprint-video.md.

Message rules (lengths, segments, encoding, keywords, STOP, voice, QA) live in one place:
sms-course-designer's references/message-standards.md. Course-specific content (day arc, sector
menu, timings, approved scripts) lives in that skill's course profile; for AI-Ready Australia,
references/course-profile-ai-ready-australia.md and the Production Bible copy. This blueprint
points to them rather than repeating them.

Contents:
- A. Blueprint specification summary
- B. SMS blueprint at a glance
- C. Programme structure conventions
- D. Artefact set (per-day and course-level)
- E. Production specifications
- F. House standards
- G. Validation checklist
- H. Gates
- I. Routing map
- J. Definition of done

---

## A. Blueprint specification summary

Name: SMS micro-course.
When to use: messaging-delivered micro-learning over a short run of days, typically 5-10.
Best for lead-generation, sector taster courses, and pre-engagement nurture. Not for
accredited qualifications or programmes requiring formal assessment evidence.

---

## B. SMS blueprint at a glance

- Modality: asynchronous. One set of messages per day, delivered via SMS, WhatsApp, Teams,
  or Slack. Learners reply to progress; platform handles routing.
- Best fit: lead-generation micro-courses, sector taster courses, pre-engagement nurture,
  employer or team AI literacy programmes.
- Proven precedent: AI-Ready Australia 7-day SMS micro-course; sector variants for aged care,
  financial services, construction, and education.
- What it produces per day: one message script with in-message check and reply handlers.
  What it produces per course: the full per-day set plus welcome flow, re-engagement flows,
  and the completion and upgrade sequence.

---

## C. Programme structure conventions

### C.1 Day architecture

- Day 0: welcome and intake flow. Learner opts in, completes intake (only what the course personalises on; AI-Ready Australia asks sector only, and skips it when the web form captured it),
  receives course expectations. No teaching content. Confirms the learner is enrolled.
- Days 1-N: teaching days. One micro-lesson per day. One in-message knowledge check per day.
  Reply handlers for correct, incorrect, and non-response.
- Day N (final day): completion message with three upgrade or next-step options.

### C.2 Day message structure (per teaching day)

Each teaching day is three blocks plus replies (full rules: sms-course-designer
message-standards.md, sections 3-5):
1. Block 1 - hook and concept: one concept only, plain language, no jargon without definition.
2. Block 2 - example and insight: a concrete Australian example, from the learner's sector
   where a variant exists.
3. Block 3 - challenge and in-message check (MCQ, three options A, B, C): scenario-based, not
   recall.
4. Reply - correct: affirm + one line of depth + preview of next day.
5. Reply - incorrect: one combined reply on lower-order days; one reply per wrong option on
   Analyse and Evaluate days.
6. Optional BONUS on request.
7. Nudge on non-response: day-specific content re-hook, not a generic reminder. Timing from the
   course profile (AI-Ready Australia: 24 hours after Block 3).

### C.3 Learner archetypes

Four primary archetypes govern tone calibration across the arc (see learner-emotional-arc-designer):
- Anxious Resister: fears job loss; needs reassurance framed as capability.
- Curious Novice: willing but stretched; needs clarity before complexity.
- Overwhelmed Manager: time-poor; values brevity and immediate application.
- Sceptical Professional: needs evidence; resists hype; responds to specifics.

Content and nudge messaging must work across all four archetypes. Where archetypes diverge
significantly, the emotional arc review (section H) flags it.

### C.4 Sector variants

Day 3 (or the highest-leverage day) has sector-specific worked examples for key sectors. Sector
variants are distinct message scripts, not modifications of the generic script. The sector
menu is set in the course profile. AI-Ready Australia uses 11 options: Healthcare / Aged Care,
Construction / Trades, Finance / Insurance, Retail / Hospitality (with an extended Tourism and
Hospitality variant), Education / Training, Legal Services, Resources / Mining, Manufacturing,
Agriculture, Government / Not-for-Profit, and a Generic fallback.

---

## D. Artefact set

### D.1 Course-level required artefacts

**Artefact 1: Course architecture and day blueprint**
Purpose: the governing document. Defines course topic, audience, outcome, day-by-day structure,
learning objective per day, and message flow per day.
Standard: one table per day - day number, topic, Bloom's level, message type, check type,
sector variant flag. Approved before any message scripts are written.
Routes to: sms-course-designer (ARCHITECT mode).

**Artefact 2: Day 0 welcome and intake flow**
Purpose: onboards the learner; confirms enrolment; sets expectations; captures intake data
(only what the course personalises on). No teaching content.
Standard: includes opt-in trigger message, intake questions (maximum three), confirmation
message, and first-day preview.
Routes to: sms-course-designer (WELCOME mode).

**Artefact 3: MCQ and reply handler matrix**
Purpose: machine-readable reference for all in-message check options and automated responses.
One row per day: day number, question text, Option A, Option B, Option C, correct option,
correct handler, incorrect handler.
Routes to: sms-course-designer (WRITE mode).

**Artefact 4: COMPLETE message and upgrade path**
Purpose: the commercial conversion moment. Sent on the final day after the last check.
Standard: acknowledges completion; presents exactly three next-step options set in the course
profile (AI-Ready Australia: certificate assessment, workshop, share with a colleague); no
prices; tone is warm and earned, not salesy.
Routes to: conversion-moment-optimizer.

### D.2 Per-day required artefacts (produced for every teaching day)

**Per-day artefact: teaching message script**
Purpose: the full text for the day's message sequence.
Standard: Blocks 1-3, MCQ, correct and incorrect replies, optional BONUS, each within the
lengths in message-standards.md and counted with sms-course-designer's count_segments.py.
British English. No em-dashes or other non-GSM characters. No jargon without definition.
Routes to: sms-course-designer (WRITE mode).

**Per-day artefact: non-response nudge message**
Purpose: re-engages a learner who has not responded (timing from the course profile).
Standard: references the specific day's content (not a generic "still there?"); 160-280
characters; invites re-engagement without pressure; lowest-friction reply.
Routes to: sms-re-engagement-designer (NUDGE mode).

### D.3 Required re-engagement artefacts

**Artefact 5: Pause and resume flow**
Purpose: allows a learner to pause the course and resume at a chosen point. Required for any
course longer than five days.
Standard: learner sends PAUSE; receives a pause confirmation with resume instructions; on
RESUME, chooses CONTINUE (pick up at the next day) or RESTART (begin again). Schedule logic documented.
Routes to: sms-re-engagement-designer (PAUSE-RESUME mode).

**Artefact 6: Drop recovery sequence**
Purpose: for learners who go silent past the course profile's drop threshold (AI-Ready
Australia: 7, 14 or 30 days depending on where they stopped). One compassionate re-engagement
attempt followed by a course-close message if no response.
Standard: tone is warm and non-judgemental; offers a clean exit or a restart; does not guilt.
Routes to: sms-re-engagement-designer (DROP-RECOVERY mode).

### D.4 Recommended artefacts

- Sector variants for Day 3 (or highest-leverage day): separate scripts for each sector
  cohort. Routes to: au-sector-content-specialist (VARIANT mode).
- Emotional arc map per learner archetype: tone calibration reference for the full arc.
  Routes to: learner-emotional-arc-designer (ARC mode).
- Post-completion landing page: the web destination for learners who complete and want more.
  Routes to: gps-ai-landing-page-copy-specialist (copy) and netlify-diagnostic-app-builder
  (build, since it captures contacts into Mailchimp).
- Employer/team rollout variant of the COMPLETE message: for courses delivered to cohorts.
  Routes to: conversion-moment-optimizer (EMPLOYER mode).

### D.5 Optional artefacts

- Pilot analytics dashboard: for interpreting response rates, drop-off, and MCQ performance
  post-pilot. Routes to: sms-analytics-interpreter.
- Course one-pager for employer or sponsor: one-page summary for B2B distribution.
  Routes to: the document layer.

---

## E. Production specifications

- Message length and cost: SMS is billed per segment (GSM-7: 160 characters for one segment,
  153 per segment after that; one non-GSM character such as an em dash switches the whole
  message to 70/67). Teaching Blocks 1-2 run at 380-459 characters (3 segments); full table in
  sms-course-designer message-standards.md section 3. Count with its count_segments.py.
  WhatsApp, Teams and Slack use the same targets for consistency.
- Tone: conversational, direct, warm. Not academic. Not corporate.
- In-message checks: three options only (A, B, C). One clearly correct. Two plausible
  distractors. Never a trick question. Always scenario-based.
- Reply handlers: brief. Correct handler: affirm (one word), depth (one sentence), preview.
  Incorrect handler: correct (one sentence), encourage (one sentence).
- Nudge messages: 160-280 characters. No guilt. Day-specific content hook only.

---

## F. House standards

- British English throughout. Hyphens, not em-dashes.
- Plain language: aim for a reading age of 12-14. Use the Flesch-Kincaid test if in doubt.
- No jargon without same-message definition.
- Sector variants are separate scripts, not find-and-replace edits of the generic script.
- The COMPLETE message does not use the word "sell" or "buy". It offers a next step.
- Nudge messages never say "just checking in" - they reference the actual course content.

---

## G. Validation checklist

Five-pass review (every artefact). Passes 1 to 4 are manual review; pass 5 is the scripted check:
1. Source fidelity: every stat and framework in the micro-lesson traces to the domain pack.
2. Audience precision: language and example work for the stated audience and sector.
3. House style: British English; hyphens; plain language; correct nudge tone.
4. Fresh-eyes MECE: each day covers exactly one concept; no day repeats a concept; the arc
   progresses from awareness toward application across the full run.
5. Programmatic validation: run via validate_artefact.py - no em-dashes or en-dashes, no bare
   mailto or link-only messages, required message-set structure present per day.

Emotional arc review (via learner-emotional-arc-designer before pilot launch):
- Each day's tone is calibrated across all four archetypes.
- No day triggers anxiety without immediate resolution.
- The COMPLETE message works for the Anxious Resister, not just the Curious Novice.

Cultural safety review (via au-sector-content-specialist):
- Sector variants are accurate for the regulatory environment of that sector.
- No content could be misconstrued as professional advice (legal, medical, financial).

Programmatic checks (via validate_artefact.py where applicable):
- No em-dashes or en-dashes in any message script.
- Each teaching day script contains: hook, lesson, check (A/B/C), correct handler,
  incorrect handler.
- Nudge messages do not contain generic phrases: "just checking in", "still there?", "reminder".

---

## H. Gates

Soft quality gates:

- Architecture gate: course architecture and day blueprint approved before any message scripts
  are produced. Scripts produced in day order. Do not produce Day 4 before Day 3 is validated.
- Pilot gate: run a small cohort pilot (minimum 10 learners) before full launch. Analyse
  pilot data (sms-analytics-interpreter) before producing version 2.
- Emotional arc gate: learner-emotional-arc-designer review completed before pilot launch.
  This is not optional for a GPS-AI SMS micro-course.
- Cultural safety gate: au-sector-content-specialist review completed for each sector variant
  before that variant is live.

No hard regulatory STOP gates unless the course makes regulated claims (medical, legal,
financial advice), in which case legislative-compliance-checker must run before pilot.

---

## I. Routing map

| Artefact or element | Routed to |
|---|---|
| Course architecture and day blueprint | sms-course-designer (ARCHITECT mode) |
| Day 0 welcome and intake flow | sms-course-designer (WELCOME mode) |
| Per-day teaching message scripts | sms-course-designer (WRITE mode) |
| MCQ and reply handler matrix | sms-course-designer (WRITE mode) |
| Non-response nudge messages | sms-re-engagement-designer (NUDGE mode) |
| Pause and resume flow | sms-re-engagement-designer (PAUSE-RESUME mode) |
| Drop recovery | sms-re-engagement-designer (DROP-RECOVERY mode) |
| COMPLETE message and upgrade path | conversion-moment-optimizer |
| Employer/team COMPLETE variant | conversion-moment-optimizer (EMPLOYER mode) |
| Sector variants | au-sector-content-specialist (VARIANT mode) |
| Emotional arc review | learner-emotional-arc-designer |
| Cultural safety review | au-sector-content-specialist (REVIEW mode) |
| Post-completion landing page | gps-ai-landing-page-copy-specialist (copy), netlify-diagnostic-app-builder (build) |
| Pilot data analysis | sms-analytics-interpreter |
| Post-pilot revision | sms-course-designer (QA mode) after sms-analytics-interpreter |

---

## J. Definition of done

Day done: teaching message script validated; nudge message validated; MCQ row in matrix correct.
Course done: all days done; Day 0 flow validated; COMPLETE message validated; pause/resume flow
validated; drop recovery sequence validated; emotional arc review complete; cultural safety review
complete for all active sector variants; platform configured and pilot cohort enrolled.
Post-pilot done: pilot analytics reviewed; version 2 revisions (if any) produced and validated;
full launch ready.
