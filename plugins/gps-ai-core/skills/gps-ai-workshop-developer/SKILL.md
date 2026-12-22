---
name: "gps-ai-workshop-developer"
description: "Designs and builds GPS-AI workshops, keynotes and multi-session programmes: learning objectives, agenda and timing, activities, facilitator guide, workbook, pricing and packaging, promotion plan, in-session platform set-up and post-event follow-up. Use to design, price, plan or improve a workshop, keynote or programme such as the AI Champions Programme, or an edition of an existing one. Triggers on: new workshop, workshop agenda, facilitator guide, workbook, half-day, full-day, keynote outline, Champions Programme, price a workshop, workshop follow-up. Not for webinars of any length or any webinar asset (gps-ai-webinar-production-line), the slide deck (presentation-architect), reviewing an existing workshop (gps-ai-workshop-review-rebuild), strategy roadmaps (gps-ai-strategy-roadmap-generator), email sequence copy (email-sequence-builder), or the workshop's website or its Zoom and payment wiring (gps-ai-website-starter, gps-ai-public-site-builder, gps-ai-website-integrations)."
---

# GPS-AI Workshop Developer

Takes a workshop, keynote or programme from idea to delivered and followed up, so that each one earns its fee and leads to the next conversation. It plans and writes; other skills build the deck, the emails and the checks.

## Start

Take what already exists (a roadmap, a prioritised use case list, an article to expand, client context), then ask Andrew one question at a time for what is missing:

- **Audience**: who they are, what they already know, whether they decide.
- **Outcome**: what they can do afterwards that they cannot do now.
- **Format and length**: keynote, half-day, full-day or programme; in person, online or hybrid.
- **Framework**: the one GPS-AI framework the session teaches (from `ai-transformation-consulting`; 3, 5 or 7 parts only).
- **Commercial**: corporate or public, and the price range to aim at (`references/workshop-types-and-pricing.md`).

A webinar is not a workshop. If the request is a webinar, or a single webinar asset such as its slides, stop and use `gps-ai-webinar-production-line`.

A variation of an existing workshop (shorter, longer, another audience, a client remake) is an **edition**, not a new workshop (Andrew, 12 Nov 2026). Ask which workshop it varies, start from that workshop's approved outline, reuse its shared content rather than copying it, and file it as an edition in the same project (`gps-ai-filing-system`, Editions). Only a new topic or a paid client engagement gets a new project. The outline approval below still applies to every edition.

## Stop - Andrew approves the outline

Show the learning objectives, the agenda with minutes, the activity in each block, the pre-work and homework, the price range, and the `gps-ai-gauntlet` checks with their time estimate. Wait for Andrew to approve or change it before writing any content. Rewriting an outline takes minutes; rewriting a finished facilitator guide and workbook takes days.

## The six phases

| Phase | Produces | Load |
|---|---|---|
| 1 Design | Learning objectives (Bloom's levels), agenda with timing, activity plan | `references/design-and-content.md`, `references/activity-library.md`, `references/workshop-templates.md` |
| 2 Content | Facilitator guide, workbook, handouts, slide plan | `references/design-and-content.md` |
| 3 Promotion | Registration copy brief, promotion plan, email brief | `references/promotion-and-follow-up.md` |
| 4 Technical set-up | In-session platform configuration (polls, breakouts, recording) and checklist; Zoom registration and payment for a workshop with a GPS-AI site go to `gps-ai-website-integrations` | `references/delivery-and-technical.md`, `references/technical-checklist.md` |
| 5 Delivery | Run sheet, opening and closing scripts, facilitation notes | `references/delivery-and-technical.md` |
| 6 Follow-up | Thank-you and recording email, survey, offers, testimonial request | `references/promotion-and-follow-up.md` |

Load only the file the phase needs. Pricing and packaging at any point: `references/workshop-types-and-pricing.md`. A session going wrong, or measurement: `references/metrics-and-troubleshooting.md`.

## Design rules that hold in every workshop

- Change modality every 15 to 20 minutes (talk, discuss, do). Every section has at least one point where participants engage.
- Activity mix to aim for: about 30% presentation, 30% discussion, 30% exercises, 10% breaks and transitions.
- Frameworks have 3, 5 or 7 parts. Never an even number.
- Every statistic or external claim carries a named source and date, or is removed. Regulatory or legal content goes through `gps-ai-content-verifier`.

## Who does what

| Need | Owner |
|---|---|
| Slide deck (content, density, Gamma, PowerPoint, Slides) | `presentation-architect`: hand it the approved slide plan. It owns the slide density rule and every Gamma build |
| Workbook as Word | `gps-ai-document-style-system` |
| Printed slide-by-slide facilitator guide (run sheet, cut order, two slides per page with pictures; the MGI layout), once the deck and its notes are approved | `gps-ai-facilitator-guide` |
| Promotion and follow-up email copy | `email-sequence-builder` (Mailchimp), then `mailchimp-journey-builder` to build the Journey |
| Registration or landing page copy | `gps-ai-landing-page-copy-specialist` |
| The workshop's website (a GPS-AI site): a new site, its pages, and its Zoom registration, Stripe payment and Mailchimp wiring | `gps-ai-website-starter` for a new site, `gps-ai-public-site-builder` for its pages, `gps-ai-website-integrations` for the wiring |
| Contact details, booking link, bio, signature, session length | `gps-ai-contact-and-cta-standards`. Never type them into this skill's output from memory |
| Colours, fonts, voice and the final check | `gps-ai-brand-qa` |
| Independent review of the finished pack | `gps-ai-gauntlet` |
| Case study from the results | `case-study-producer` |
| LinkedIn posts from the content | `linkedin-content-optimizer` |
| Corporate or follow-on proposal | `proposal-generator` |
| Filing the event kit and its editions (folders, names, PowerPoint snapshots, Kit Register) and logging the event in the Notion Project Register | `gps-ai-filing-system` |
| Anything that is a webinar | `gps-ai-webinar-production-line` |
| The prompts in a workshop prompt library (written in the prompt-book layout and test-run) | `gps-ai-long-form-publisher`; this skill places them in the workbook or handout |

Feeds into this skill: `good-strategy-diagnosis` (its Mode E facilitation design for strategy workshops, board strategy days and keynotes, as a full session plan to build from), `hormozi-growth-system`, `gtm-strategy-mastery` and `business-process-improvement` (content briefs: they design the subject content and exercises; this skill builds, prices and runs the package), `ai-transformation-consulting` (frameworks and voice), `gps-ai-strategy-roadmap-generator` (client readiness and training needs), `ai-use-case-prioritizer` (use cases become the workshop focus), `thought-leadership-writer` (articles that grow into sessions).

## Before handing back

1. Check the pack against the approved outline: objectives, timings that add up, an activity in each block.
2. Run `gps-ai-brand-qa` on anything client-facing (Mode 2 for Word, Mode 5 for written content).
3. Run `gps-ai-gauntlet` on the pack (course checklist plus the universal checks), unless Andrew says "no gauntlet" or the workshop is already inside a Gauntlet run.
4. Give Andrew the pack with one line on the session's outcome and total timing, then offer the next step: the deck via `presentation-architect`, or the promotion emails via `email-sequence-builder`.

## Reference files

| File | Load when |
|---|---|
| `references/workshop-types-and-pricing.md` | Scoping, pricing or packaging |
| `references/design-and-content.md` | Learning objectives, agenda structure, facilitator guide and workbook |
| `references/activity-library.md` | Choosing activities (quick, medium, extended) |
| `references/workshop-templates.md` | Starting from the AI Readiness, Executive Briefing or Champions templates |
| `references/promotion-and-follow-up.md` | Registration copy, promotion plan, post-event emails |
| `references/delivery-and-technical.md` | In-session platform set-up (and Zoom registration only for a workshop with no GPS-AI site), event-day run, facilitation |
| `references/technical-checklist.md` | The 30-minute pre-start checklist |
| `references/metrics-and-troubleshooting.md` | Measuring a workshop, or fixing one in flight |
| `templates/workshop-agenda-template.md` | A blank agenda to fill in |

The Role Intelligence segments in the templates draw on the AI Workforce Planner: role results come from the app (changes through `awp-build-brief`), and O*NET release currency from `onet-data-refresh`.

Where a reference file's wording clashes with this file, this file wins. The reference files hold placeholders for contact details and booking links; fill them from `gps-ai-contact-and-cta-standards`.

## Skill record
- Version: 2.9 (19 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3); v1.5 for 2.8 (Batch 21)
- Full history: Notion > Skills Register > gps-ai-workshop-developer
- Recent changes (last 3):
  - 2.9 (19 Dec 2026): Feeds into names good-strategy-diagnosis Mode E session plans (portfolio review, two-way hand-offs)
  - 2.8 (22 Nov 2026): hand-off row: prompt-library prompts are written and tested by gps-ai-long-form-publisher (Batch 21)
  - 2.7 (13 Nov 2026): the printed slide-by-slide facilitator guide (MGI layout) goes to the new gps-ai-facilitator-guide; the workbook stays with gps-ai-document-style-system