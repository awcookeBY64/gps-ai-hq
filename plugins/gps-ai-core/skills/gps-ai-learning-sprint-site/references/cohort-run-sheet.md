# The cohort run sheet

Read at the start of every sprint request, to find the cohort's stage and the next step. Timings are relative to the cohort start (S) or the launch webinar (W) and are guides; the dates agreed with Andrew in Part 2 win. When a guide date falls in Andrew's offline weeks (24 December to 4 January) or on a WA public holiday, move it earlier, never later, and say so.

**Founding cohort (February 2027):** it runs on the hand-built sites, and stages 1 to 5 are done (enrolment opened 10 Nov 2026). Its later stages follow each site's own README, not the template tests below; see SKILL.md, "Founding cohort notes", and Part 2 of its Notion page.

## Contents
1. The ten stages
2. Checking a "Done when" test
3. A weekly "what's next" answer

## 1. The ten stages

| # | Stage | When | Who does it | Done when |
|---|---|---|---|---|
| 1 | **Agree the facts** | W minus 6 weeks | `gps-ai-website-project-page` (Part 2); decisions in SKILL.md | Every fact in Part 2 agreed, none "To confirm" except the ones not needed yet |
| 2 | **Start the sites** | W minus 5 weeks | Public site carried on: fact changes through `gps-ai-website-project-page`'s ripple; new or moved onto the template: `gps-ai-website-starter`. New hub: `gps-ai-website-starter`, content from `references/carry-forward.md` | Both practice copies show this cohort's facts; tests and the copy scan pass |
| 3 | **Webinar registration** | W minus 4 weeks | `gps-ai-public-site-builder` (pages), `gps-ai-website-integrations` (Mailchimp tags, Zoom, Forms), `mailchimp-journey-builder` (tag prefix, Journeys), `gps-ai-webinar-production-line` (reminders, attendance) | A `+test` registration lands with the right tags and the confirmation; the live check passes |
| 4 | **Enrolment and payment** | Ready by W minus 1 week; opens just after W | `gps-ai-public-site-builder` (enrolment, terms), `gps-ai-website-integrations` (Stripe, codes, partners) | A test enrolment on the practice copy saves a card (or pays) with the right metadata and tags; terms checked by Andrew |
| 5 | **Go/no-go to open enrolment** | W minus 2 days | `gps-ai-website-testing` (Workflow 4); then `gps-ai-website-integrations` (Stripe to live) and `gps-ai-website-publish-and-verify` | Andrew says go and it is recorded; Stripe is live and the enrolment page is published and live-checked |
| 6 | **Hub ready, go/no-go, invitations** | S minus 1 week | `gps-ai-member-hub-builder` (sign-in, unit 1 pages, Start Here), `gps-ai-website-testing` (Workflow 4 against the live hub, with a `+test` invite), `gps-ai-website-publish-and-verify` | Unit 1 and Start Here live and locked correctly; Andrew says go and it is recorded; he has invited the enrolled participants and himself as admin |
| 7 | **Charge day** (save-a-card mode) | After `enrolment.cancelBy` and `chargeAt` | `gps-ai-website-integrations` (Stripe charge day) | Every card charged or followed up; cancellations not charged |
| 8 | **Unit by unit** | Before each unit starts (the Friday before is the habit) | `gps-ai-member-hub-builder` ("/hub-week-pages N"; units already built for an earlier cohort need only a check on the practice copy), Andrew adds recordings on the Admin page after each session | Each unit live before its start date; recordings added within `live.recordingDays` of the session (a missing one is flagged to Andrew) |
| 9 | **Certificates and graduation** | By `certificate.confirmBy`; read-only from `community.readOnlyFrom` | `gps-ai-member-hub-builder` (certificates, alumni) | Every eligible participant can download a certificate; the hub is read-only for graduates on the date |
| 10 | **Close-out and carry forward** | After read-only; data removal on the agreed date | `gps-ai-website-project-page` (Workflow 5), `gps-ai-member-hub-builder` (removing participant data), `gps-ai-website-starter` (HARVEST fixes), `gps-ai-public-site-builder` (what the public site shows between cohorts), `gps-ai-website-integrations` (partner commission list), `mailchimp-journey-builder` (alumni tags, stopping cohort Journeys), `references/carry-forward.md` | Debrief recorded, test records cleaned up, commission listed, the public site points to the next cohort or a waiting list, data removed when due (with Andrew's yes), HARVEST rows logged, the next cohort's page started |

## How the ten stages sit on the project page's seven

| Project page (Part 1) | Run sheet stages |
|---|---|
| 1 Plan and facts | 1 |
| 2 Build the public site | 2 (public), 3 and 4 (pages) |
| 3 Connect the tools | 3 and 4 (tags, Stripe, codes) |
| 4 Test | 5 |
| 5 Go live and verify | the live checks inside 3, 4 and 6 |
| 6 Build the participant area | 2 (hub), 6, 8 and 9 |
| 7 Run and maintain | 7 and 10 |

Before naming the next step, check the earlier stages are recorded as done; if one is not, it comes first.

## 2. Checking a "Done when" test

Check it yourself where the tools allow (the live site, the deploy list, Stripe or Mailchimp through their tools or Andrew's export); ask Andrew only for what only he can see, one step at a time. A stage is not done until its test passes; say plainly which part is missing.

## 3. "What's next"

`gps-ai-website-project-page` answers "where are we" and "what's next" (its Workflow 2) and reads this run sheet for the sprint's next stage and its due date: today's date, the stage, the next one or two steps with due dates and owning skill, and anything waiting on Andrew, in three to five lines. Stages 6 and 7 may swap, depending on when `chargeAt` falls.
