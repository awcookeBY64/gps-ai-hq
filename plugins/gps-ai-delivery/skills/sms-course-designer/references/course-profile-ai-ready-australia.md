# Course profile: AI-Ready Australia (7-day SMS AI literacy course)

The course-specific layer every SMS skill reads alongside `message-standards.md`. The full approved scripts are in `production-bible.md` (currently v2.4); this file is the map.

## Contents
1. Status and sources
2. Platform stack
3. Day-by-day arc
4. Sector menu (Day 0 intake, Day 3 variants)
5. Learner emotional map and danger zones
6. Completion, follow-up and nurture
7. Protected content
8. Known issues and open items
9. Template for a new course profile

## 1. Status and sources

- Status (10 October 2026): planned, not parked. Pilot not yet run.
- Master: Andrew's Word file `2026-10-10 - GPS-AI_SMS_Production_Bible_v2.4_Oct2026.docx` (v2.4, 10 October 2026), in the course folder's Production & Content Materials. It is v2.3 (10 June 2026) plus the Fix List corrections, rewrites and decisions, accepted by Andrew. Markdown copy: `production-bible.md`. v2.3 and the v2.4 DRAFT file are kept beside it.
- Lost: `v2.3.2` (22 July 2026) - the file in Andrew's course folder was 8 bytes when checked on 9 October 2026; any July changes are not in v2.4.
- Fix List (Claude Docs, 10 October 2026): "AI-Ready Australia Bible v2.3 - Fix List" records the reasoning behind each v2.4 change.
- Other source documents (Andrew's folder `Documents\AI PROJECTS\SMS - AI Introduction, 7-Day Course`): Project Status June 2026, Master Document Register, Segment-Reduction Review, Cost Breakdown and Reconciliation (10 June 2026), First Peoples Integration Review v2, AIATSIS QA Record, Privacy Policy and First Peoples addendum, Twilio build guide (draft).

## 2. Platform stack

Status column from the Project Status and Master Document Register (both 10 June 2026); confirm what has moved since.

| Layer | Tool | Status at June 2026 |
|---|---|---|
| SMS (primary) | Twilio, Smart Encoding ON | Account and Messaging Service live; Studio flow and MCQ routing spec not built |
| SMS (backup) | Sinch MessageMedia | Identified only |
| CRM and email nurture | Mailchimp | Merge fields and tags outstanding |
| Enrolment page | Netlify | Not built; captures consent, sector (incl. Tourism and Hospitality), delivery time, state and timezone, and "leads a team" (v2.4: the only opt-in route for the pilot) |
| Sender ID | ACMA Sender ID Register via Twilio | Was "action required by 1 July 2026" - confirm current status with Andrew |

Delivery: learner's chosen time (15-minute steps, 6am-9pm, default 8am local). Short code when volume passes 200 learners a month.

## 3. Day-by-day arc

| Day | Topic | Bloom level | Spaced retrieval | Special rules |
|---|---|---|---|---|
| 0 | Welcome and intake | - | - | Web-form opt-in only in the pilot (v2.4), so M1 at once and M3 3 min later; M2 (SMS sector intake) is kept for a later SMS opt-in route |
| 1 | What AI actually is (pattern recognition) | Remember | - | Keyword footer on Block 1: PAUSE and STOP |
| 2 | What AI gets wrong (hallucination) | Understand | - | - |
| 3 | AI in your industry (sector variant) | Understand | Day 1 pattern-recognition definition | 11-option sector routing; generic fallback |
| 4 | Writing effective prompts (RACE) | Apply | - | HELP reminder in Block 1; DONE task sets DONE_DAY4 |
| 5 | When the first answer misses (redirect, constrain, reframe) | Apply | - | Block 3 Variant A if DONE_DAY4, else Variant B |
| 6 | Evaluating AI output | Analyse | Day 2 hallucination | Opens from capability; separate wrong-answer reply per option; four-question evaluation incl. "Does it treat all people fairly?" |
| 7 | Using AI responsibly | Evaluate | Days 4-5 prompting | Opens from capability; separate wrong-answer replies; COMPLETE fires after any valid MCQ reply |

Course length: about 70 minutes across seven days. Gap between a day's blocks: 30 seconds in the original design (the Bible gives no value; confirm in the Twilio routing specification). Unrecognised replies on Day 4 get the Day 4 DEFAULT reply (v2.4).

**Approved exceptions to the 380-459 band** (deliberately 4 segments, approved in v2.3 and kept in v2.4; not faults): Day 3 Healthcare Block 2 (FP-03, protected), Construction Block 2 (FP-05), Education Block 2 (FP-06), Government/NFP Block 1 (FP-04).

## 4. Sector menu (Day 0 intake, Day 3 variants)

| Reply | Sector | Day 3 variant |
|---|---|---|
| 1 | Healthcare / Aged Care | Healthcare |
| 2 | Construction / Trades | Construction |
| 3 | Finance / Insurance | Financial Services |
| 4 | Retail / Hospitality | Retail (Tourism and Hospitality is an extended variant of option 4) |
| 5 | Education / Training | Education / RTO |
| 6 | Legal Services | Legal |
| 7 | Resources / Mining | Resources and Mining |
| 8 | Manufacturing | Manufacturing |
| 9 | Agriculture | Agriculture |
| 10 | Government / Not-for-Profit | Government and NFP (the older Government / Local Council variant and its nudge are marked archived - do not load) |
| 11 or unrecognised | Other | Generic fallback |

Second invalid reply or no reply within 4 hours: assign Generic. Three sectors have a second, opt-in First Peoples BONUS on Day 3: Government/NFP (FP-07), Healthcare (FP-08), Agriculture (FP-09). Tourism and Hospitality is chosen on the web form only and has no SMS menu number (v2.4). Sector detail for writers: `au-sector-content-specialist`.

## 5. Learner emotional map and danger zones

Archetypes (method in `learner-emotional-arc-designer`): Anxious Resister, Curious Novice, Sceptical Professional, Overwhelmed Manager. Audience: Australian working adults (the earlier skills assumed 35-55; the platform research planned for 18-55 - confirm with Andrew before tuning tone by age).

| Day | Nudge content anchor | Typical state on entering | Silence usually means |
|---|---|---|---|
| 1 | AI as prediction, not thinking | Curious, maybe anxious | Logistics (busy, forgot) |
| 2 | Confident wrong answers | Interested, possibly unsettled | Logistics |
| 3 | The sector example | Engaged if the sector lands | Relevance missed |
| 4 | RACE prompt structure | Motivated, possibly stuck on the task | Friction with the task |
| 5 | Before-and-after of their prompt | Reflective, possibly self-critical | Friction or self-doubt |
| 6 | Spotting what AI gets wrong | Thoughtful, possibly wary | Harder content |
| 7 | Accountability and responsible use | Optimistic, unsure of next steps | Harder content or "nearly done" drift |

Danger zones (treat as solved before the pilot):
- **Day 2 (hallucination):** can confirm the Anxious Resister's fear and the Sceptical Professional's dismissal. End with agency, not caution.
- **Day 4 (RACE):** procedural; show the output difference before the framework.
- **Days 6-7:** the original tonal failure was opening with warnings. Open with what the learner can now do.
- **COMPLETE:** relief and achievement; a long or hyped offer loses the Overwhelmed Manager and the Sceptic.

## 6. Completion, follow-up and nurture

- COMPLETE (standard): A certificate (10-question assessment, 80% pass), B GPS-AI AI in Practice workshop (discovery call), C share the course. Employer variant: A team rollout, B team workshop, C own certificate. No prices in any message.
- 24-hour no-response follow-up: content re-hook ("Confidence is a style, not a signal of accuracy"), then all three options again.
- Employer variant: sent instead of the standard COMPLETE when the enrolment form's "leads a team" answer is yes (v2.4).
- Day 7 non-responders: if there is still no Day 7 answer 24 hours after the Day 7 nudge, send the COMPLETE suite (v2.4).
- Nudge: once per day, 24 hours after Block 3 with no answer to that day's task (A, B or C; DONE on Day 4 and on Day 5 Variant A) (v2.4).
- Drop recovery: 7 days after a Day 1-2 drop, 14 days after a Day 3-6 drop, or 30 days after PAUSE without RESUME; YES resumes; no reply within 7 days gets the compassionate close (status CLOSED), which says the course record is deleted after 90 days. Re-enrolment starts fresh (v2.4).
- STOP: any reply containing the word STOP or UNSUBSCRIBE is treated as STOP (v2.4).
- Post-course nurture: three Mailchimp emails (Day 8 certificate, Day 12 workshop, Day 18 referral). No SMS after the COMPLETE suite. Consent checkbox not pre-ticked; retention 90 days (non-completers), 12 or 24 months (completers without or with marketing consent).

## 7. Protected content

Change only with Andrew's written approval:
- Day 4 Block 2 RACE before-and-after prompt pair.
- Day 3 Healthcare Block 2 nurse accountability example (AHPRA).
- Day 2 and Day 7 airline tribunal case (Air Canada; in the Day 7 BONUS since v2.3).
- Day 6 Block 2 "Confidence is a style, not a signal."
- Day 7 Block 2 privacy test ("If you would not send the prompt to a stranger...").
- Day 5 Block 2 redirect, constrain and reframe examples.
- Sector examples marked protected in the Bible's system notes: Legal Profession Uniform Law reference and Law Society position (Legal), Pilbara sensor data example (Resources), Geelong food manufacturer (Manufacturing), Hunter Valley hotel (Tourism), WA wheatbelt stripe rust example (Agriculture), DTA AI Ethics Framework reference (Government/NFP). Each also carries a "verify before pilot" note (see `au-sector-content-specialist`'s sector guide).

## 8. Known issues and open items

The 9 October 2026 issues list was fixed in v2.4 (see the Bible's Change Log). Still open at 10 October 2026:
- **Legal check before go-live:** the STOP handling and STOP matching, web-form-only opt-in and consent wording, and the compassionate close's data statement. Context only; not legal advice.
- **Twilio opt-out test:** check whether Twilio's own opt-out handling intercepts STOP before the Studio flow (which would skip the PAUSE offer).
- **Blended cost per learner:** the Cost Breakdown says AUD $5.94; the v2.3.1 change log says about $6.25. Confirm which is current. The pilot planning rate is AUD $0.092 per segment.
- **Optional trims (still 2 segments, so no cost effect):** the Day 4 nudge (300 characters; it also claims "three times more useful output" with no source), Day 3 nudges for Legal (292), Education/RTO (290) and Agriculture (282), and Day 0 Message 2 (291; not sent in the pilot).
- **Sector checks before the pilot:** specialist review of the six newer variants, each "verify before pilot" note (see `au-sector-content-specialist`'s sector guide), and Resources Safety and Health Queensland.
- **External AIATSIS review:** the Bible recommends it before a government-partnership pilot; the June register calls it a gate.
- **Open build items (June 2026 register):** Twilio MCQ routing spec (incl. two-BONUS counter, the Day 4 DEFAULT, Day 7 COMPLETE rule and STOP matching), Twilio Studio flow and templates, Netlify enrolment page (incl. the "leads a team" and Tourism options), completion certificate design, pilot metrics and cohort design (`sms-analytics-interpreter` BENCHMARK mode; pilot 4-5 sectors, at least 10 learners), six optional further segment reductions, second course scope.
- **Lost July file:** whatever `v2.3.2` changed is not in v2.4.

## 9. Template for a new course profile

Create `course-profile-<course-slug>.md` with Andrew before any scripts:
1. Status and sources (master document, version, date).
2. Platform stack and delivery time rules.
3. Day-by-day arc: topic, Bloom level, spaced retrieval, special rules (keywords, task flags, branches).
4. Personalisation menu (sector or role) and fallback.
5. Learner emotional map and danger zones (from `learner-emotional-arc-designer` ARC mode).
6. Completion options, follow-up, drop recovery timings and nurture.
7. Protected content.
8. Known issues and open items.
Any default from `message-standards.md` the course changes (lengths, keywords, timings) is stated here.
