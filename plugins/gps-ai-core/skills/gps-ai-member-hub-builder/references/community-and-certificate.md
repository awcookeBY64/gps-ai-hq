# Leaderboard, discussion, groups, certificate, alumni and recordings

Read when changing any community feature, the certificate, the read-only alumni version, or live sessions and recordings.

## Feature switches

`features` in `programme.json`: `leaderboard`, `discussion`, `groups`, `pilotLog`, `certificate`, `alumni`. Every feature is on unless it says `false`. A switched-off feature leaves the menu, its page says it is not part of the programme, its server route mostly refuses (a few writes still get through: a known limit), and it earns no points. Leave its section in `programme.json` (the tests still check the code). When a feature goes off, check the words elsewhere (Start Here, ground rules, the After page, the certificate rule) no longer promise it; the content tests catch many but not all.

## Leaderboard and points

- Points values are in `scoring` (per tick, per milestone, per run, the most runs counted, per helped week); the rules wording is worked out from them. Change a value there, never in words.
- The founding sprint's design: peer groups only, plus an opt-in "Milestone Club" (first names, no ranking); the winning group's reward is in `leaderboard.reward`.

## Discussion and groups

- `community` holds the dates: `opens`, `renameUntil`, `pilotFrom`, `certNameReminderFrom`, `readOnlyFrom`, and `groupNames` (an odd-numbered set; never the founding cohort's names).
- Andrew moderates from the Admin page: hide or delete a post, mark a private question answered, set groups and accountability partners.

## Certificate

- `certificate`: the rule wording, the milestones that earn it, `numberPrefix` (unique per cohort, for example `ARS-2027-C2-`), and the PDF's wording.
- **Exactly three steps** in `certificate.pdf.steps`: the layout has room for three and a test refuses any other number (Andrew, 6 Nov 2026; "3, 5 or 7 steps" is a future option in the template's `HARVEST.md`). The three steps are asked for once, at set-up, by `gps-ai-website-starter` or `gps-ai-learning-sprint-site`; this skill keeps the rule.
- **The confirm-by date is worked out**: one week after the last week ends (Andrew, 6 Nov 2026). Template v2.0 refuses a typed `certificate.confirmBy`; a v1.x hub moving to v2.0 deletes it (the build says so).
- **Needs weekly units** (break weeks are fine): see SKILL.md, known limits.
- **No dates in `certificate.rule`**, and words in `after` never use `{{certificate.confirmBy}}`: both can be read after the date has passed.
- **After the programme** (from the day after the last week until the confirm-by date), the card lists each missing milestone with "To confirm it:" and that week's `milestone` line, plus an email button per milestone. The email fills in Andrew's address, the subject `<short> milestone: <Unit> <n>: <title>` (one fixed pattern, so replies can be filtered and collected) and "What I did: " in the message. No buttons during the programme or after the date; after the date the card says the date has passed (approved by Andrew, 8 Nov 2026).
- The PDF is drawn in the certificate function with the Barlow fonts, the navy logo and Andrew's signature from `programme/certificate/` (never public files). The QR code points to `hubUrl`, so the Netlify project name must match it.
- **New logo or signature**: bring Andrew's file from his folder through the device bridge; it must be a PNG. Put it in `programme/certificate/` under the existing file name (the code fixes the height and lets the width follow the shape, so a very wide or tall image passes the tests but looks wrong). Move the old file out of `programme/certificate/` (every PNG there is packed into the certificate function) to Superseded on Andrew's computer. `npm test`, then draw one certificate and look at it, then on the practice copy issue one to a `+test` account (Admin can confirm its milestones and override the name) before publishing.
- Numbers are never reused; Andrew confirms the last milestone and can override a name or issue a certificate from Admin.

## Alumni (read-only) version

From `community.readOnlyFrom`, participants see the hub read-only: their own work, handouts and recordings stay; boards and discussion can be read, not changed. Andrew keeps every control. To bring it forward or back, change the date (a fact change, so through `gps-ai-website-project-page`).

## Live sessions and recordings

- **Live sessions need no page** in template v2.0: their attendance tick ("Mark as complete", "Show up" points, Admin "Ticked the call") always shows. It can be ticked early (SKILL.md, known limits). A hub converted from the older pattern (`sprint.json`) keeps its pages for the live calls (`module-pages.md`, Stage 2; `gps-ai-learning-sprint-site` carry-forward).
- `sessions` in `programme.json` (start with offset, minutes, kind, the item it belongs to); `live` holds the recording window and summary length; `zoom` the registration link and joining wording (`gps-ai-website-integrations` sets up the Zoom side).
- **Recordings are added by Andrew on the Admin page** (Recordings and summaries), not in `programme.json`: he uploads the recording somewhere participants can watch it (for example YouTube unlisted, or a shared Google Drive link) and pastes the link against the session. Participants then see "Watch the recording" on that item and the Live sessions page.
- A gated replay for people who missed a webinar is a hub page or session recording here; the replay plan and its emails belong to `gps-ai-webinar-production-line`.
