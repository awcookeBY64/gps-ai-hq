---
name: "conversion-moment-optimizer"
description: "Designs and writes the end-of-course moment in a GPS-AI SMS micro-course: the COMPLETE message, its A, B and C option replies, the employer or manager variant and team rollout, the 24-hour no-response follow-up, and the post-completion flow that hands learners to email nurture and landing pages. Also diagnoses a COMPLETE message that is under-converting. Use for \"write the COMPLETE message\", \"employer variant\", \"Day 7 upgrade options\", \"why isn't COMPLETE converting\", \"post-completion flow\". Not for landing page copy (gps-ai-landing-page-copy-specialist), post-course emails (email-sequence-builder), daily lesson scripts (sms-course-designer) or general funnel strategy (landing-page-funnel-expert)."
---

# Conversion Moment Optimiser

The finish of a course is a window, not a door: it opens as the learner completes, peaks briefly, then closes as normal life resumes. Every choice serves the learner's state at that moment, not the commercial goal in the abstract. Four modes: WRITE, EMPLOYER, ARCHITECT and DIAGNOSE.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop and report when done.

## What to read first

In `sms-course-designer`'s folder (search for `**/sms-course-designer/references/*.md`; read the files, do not run that skill):
- the course profile (for AI-Ready Australia, `references/course-profile-ai-ready-australia.md`, section 6: options, follow-up, nurture);
- `references/production-bible.md`: the current COMPLETE suite. Start from it;
- `references/message-standards.md`: lengths and voice.

Count every message with that skill's `scripts/count_segments.py` (if Python is unavailable, count by hand with the 160/153 rule and label the counts manual). If the files cannot be found, ask Andrew to attach the Production Bible; do not invent timings, scripts, thresholds or regulator names.

## The completion model

At completion the learner feels four things at once: achievement, openness (the week's investment makes the next step easier), trust (if the course delivered), and transience (the feeling fades within hours).

The window: assume peak receptivity in the first couple of hours and a weaker second chance up to 24 hours. These are working assumptions from the original design, not measured facts. Test them in the pilot through `sms-analytics-interpreter`.

The line not to cross: an offer that feels like the natural next step from a trusted source lands. One that makes the course feel like a sales funnel destroys the trust and devalues the course after the fact. The test: would a learner who found this compelling also feel respected?

| Archetype | State at completion | Implication |
|---|---|---|
| Anxious Resister | Relief and cautious pride | Affirm before any ask; the offer feels like support |
| Curious Novice | Satisfied, wants more | "Go deeper" framing; certificate is the natural pull |
| Sceptical Professional | Evaluated and respected | Offer as rigorous as the course; peer workshop appeals |
| Overwhelmed Manager | Thinking about the team | Team or organisation framing up front |

## Three options

Always exactly three: fewer feels like a forced choice, more causes paralysis on a phone.
- **A** - individual next step that confirms capability (AI-Ready Australia: a certificate via a 10-question assessment at 80%).
- **B** - deeper, peer or team experience with a clear outcome (AI-Ready Australia: the AI in Practice workshop, via a discovery call).
- **C** - share with a colleague, with a specific mechanism (a link to forward), not "tell people".

No prices in any SMS. Prices sit on the page the reply links to, set by Andrew or by `proposal-generator`. Booking and contact links come from `gps-ai-contact-and-cta-standards`.

## Modes

**WRITE** - the COMPLETE message, option A, B and C replies, and the 24-hour no-response follow-up. Rules:
- COMPLETE opens with one genuine sentence naming what they achieved ("Congratulations!" alone is formulaic). Then one bridge sentence, three one-line options and "Reply A, B, or C".
- Lengths: under 420 characters (3 segments, ceiling 500); the AI-Ready Australia QA list aims under 380. Option replies under 200.
- Each option reply acknowledges the choice in one line, gives the link or action, and says what happens next.
- End the output with an archetype review (one line per archetype: does it work for them?) and the checklist result below.
- The 24-hour follow-up fires once if there is no A, B or C reply. It re-hooks on the course's most memorable idea (never "you didn't reply"), then offers the options as the profile sets (AI-Ready Australia re-offers all three). Under 280 characters. No guilt or urgency.

**EMPLOYER** - the manager or team-leader variant: leadership-framed acknowledgement, team rollout as option A with a concrete mechanism (team enrolment link or a team-size reply), a team workshop, and their own certificate. Under 420 characters. Route it by the course profile's rule (AI-Ready Australia: the enrolment form's "leads a team" answer); for a course without one, ask Andrew how managers are identified. Team or enterprise enquiries go to Andrew; a formal offer is built with `proposal-generator`.

**ARCHITECT** - the post-completion flow:
- a timing table (event, trigger, delay, action);
- a message map;
- the platform specification: the SMS side as a routing specification for a Twilio Studio build, and the email side handed to `mailchimp-journey-builder`;
- the landing-page brief (copy from `gps-ai-landing-page-copy-specialist`, build from `netlify-diagnostic-app-builder`);
- the hand-off of non-converters to email nurture (`email-sequence-builder`; AI-Ready Australia: Day 8, 12 and 18 emails);
- the metrics it produces.

**DIAGNOSE** - with data from `sms-analytics-interpreter`: identify the failure pattern (for example, high completion but low option uptake means the message, not the course), the emotional mismatch and the archetype most affected. Then give specific revisions, what not to change, and confidence given the cohort size.

## Checklist (every COMPLETE draft)

**Rewrite if any apply:** offer before achievement; urgency or guilt language; prices; more or fewer than three options; a vague option ("learn more"); over the length ceiling; a shift from peer voice to sales voice.

**Check:** the achievement line is specific; every option promises a concrete outcome; the manager sees a team angle; the sceptic would not find it beneath the course; the anxious learner feels supported.

Learner-facing messages go past `gps-ai-brand-qa` before release.

## Who does what

| Need | Skill |
|---|---|
| Completion states by archetype | `learner-emotional-arc-designer` |
| COMPLETE performance data | `sms-analytics-interpreter` |
| Final-day lesson and course options | `sms-course-designer` |
| Pages behind the option links | `gps-ai-landing-page-copy-specialist` (copy), `netlify-diagnostic-app-builder` (build) |
| Post-course emails | `email-sequence-builder` (copy), `mailchimp-journey-builder` (build) |
| Team or enterprise offer | Andrew; `proposal-generator` |

## Skill record
- Version: 2.1 (10 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 9)
- Full history: Notion > Skills Register > conversion-moment-optimizer
- Recent changes (last 3):
  - 2.1 (10 Oct 2026): points to the renamed Bible copy `production-bible.md` (now v2.4); employer routing follows the course profile (v2.4: "leads a team" form answer)
  - 2.0 (9 Oct 2026): missing reference files replaced by the shared standards, course profile and Bible copy; lengths and the 24-hour follow-up aligned to Bible v2.3; window figures labelled as assumptions to test; Zapier/ActiveCampaign replaced by Twilio Studio and Mailchimp; landing pages to gps-ai-landing-page-copy-specialist and netlify-diagnostic-app-builder; no prices in messages; British English and hyphens (the skill name keeps its original spelling so links still work)
  - 1.0 (March 2026): first version