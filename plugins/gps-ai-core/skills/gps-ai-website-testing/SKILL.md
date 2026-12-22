---
name: "gps-ai-website-testing"
description: "Proves a GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub) works before people see it: rehearsal on the practice copy, test identities, the registration, enrolment and hub test scripts, rehearsal sites with a zz- tag prefix, the go/no-go check before a launch or cohort start, and cleaning up every test record afterwards. Use for \"test the enrolment with a fake card before we open\", \"run the go/no-go\", \"prove the registration tags work\", \"check the practice copy\", \"check nobody's been missed before the event\", \"clean up the test sign-ups\". Not for brand or voice checks (gps-ai-brand-qa) or tool set-up (gps-ai-website-integrations); publishing and the live check belong to gps-ai-website-publish-and-verify."
---

# GPS-AI Website Testing

Every change is rehearsed before the audience sees it, and every rehearsal is tidied away afterwards. Testing that leaves fake people in Mailchimp or Stripe is not finished.

Analogy for Andrew: the practice copy is the dress rehearsal on an empty stage. Same set, same script, but the tickets are fake and nobody is charged. The live site is opening night.

Works with **gps-ai-website-publish-and-verify** (publishing and the live check), **gps-ai-website-project-page** (record results on the Notion page; a rehearsal or throwaway site has none, so its results go in its Claude Project doc), **gps-ai-parallel-work-and-handovers** (claim a site before a test changes it, on the board that skill names; a rehearsal site on the board of the project it is for), **gps-ai-website-integrations** (sets up the tools these scripts prove), **mailchimp-journey-builder** (which Journey a tag starts) and **gps-ai-member-hub-builder** (the hub side). Tool tips for Netlify, Mailchimp, Stripe and Claude in Chrome are in `references/tools-and-tips.md`: read it before driving any of those tools.

## The kit

**Practice copies**: every site's GitHub repository has a `preview` branch, published by Netlify at `https://preview--<site>.netlify.app`.
- Netlify branch deploys: "Let me add individual branches", `preview` only. Never "All" (a hub's `source` branch must not be published).
- `STRIPE_SECRET_KEY`: Production holds the live key (empty until Stripe is switched to live); every other context (Deploy Previews, Branch deploys, Preview Server & Agent Runners, Local development) holds the **test** key. Andrew pastes keys himself; Claude never sees them.
- **What the practice copy shares with live:** the real Mailchimp audience (tags fire, Journeys send) and the real Netlify Forms list. A template hub's practice copy keeps its own stored data (stores named `<id>-practice-...`) but shares the live hub's sign-ins; the older AI Rollout Sprint hub shares both. So practice copies are safe for money, not for people: test only with test identities and clean up.

**Facts for the scripts** come from the site's facts file, never from memory: the tag prefix (`mailchimp.tagPrefix` in `site.json`), codes, routes switched on, dates. **The expected tags come from the site's README** ("Mailchimp tags"), which matches its code and changes with the template version; `gps-ai-website-integrations` (`references/mailchimp-wiring.md`) explains them.

**Rehearsal sites** (a whole site built only to rehearse, for example the GPS-AI Test Workshop) use a tag prefix starting `zz-`, registered with mailchimp-journey-builder, which no Journey may use. Before the first rehearsal form, prove with mailchimp-journey-builder that no Journey listens to the `zz-` tags (the Mailchimp connector cannot read Journeys, so this is done in Chrome with Andrew). A rehearsal site never switches Stripe to live. The standing rehearsal sites are `awcookeBY64/gps-ai-test-workshop` (public template, prefix `zz-tw`) and `awcookeBY64/gps-ai-test-workshop-hub` (hub template). Before a new whole-number template version (standard; optional for small fixes), the **practice-copy trial** (`gps-ai-website-starter`, `references/harvest.md` step 7) runs this skill's Workflow 2 scripts (not Workflow 1, which promotes to `main`) on a clone of one of them, on `preview` only, with Andrew's eyes, then Workflow 3.

**Test identities** (they arrive in Andrew's normal inbox but count as new people):
- Email: `andrew.cooke+<purpose><n>@business-gps.com.au` (for example `+practice1`, `+test10`, `+livetest2`). Never a real participant's address. Use a **fresh address for each rehearsal**: an archived address that registers again behaves differently (finding B3-R8).
- They are real new contacts: GPS-AI's general welcome emails reach them within minutes, so archive them the same day (Workflow 3).
- Name `Andrew Practice`, organisation `Practice Co`.
- Stripe test card `4242 4242 4242 4242`, expiry `12/30`, CVC `123`. Only ever on a page whose Stripe screen shows a **Sandbox / Test mode** label. Untick "Save my information with Link" every time, so no Link record is made.

**Preview switches in the address:**
- Enrolment page: `?preview=soon`, `?preview=open`, `?preview=closed`. Leaving Stripe drops the switch from the address; add it again by hand.
- Hub: `?today=YYYY-MM-DD` and optionally `&at=HH:MM`; `?today=off` returns to today. Admins on the live hub; admins and `+test` accounts on the practice copy. Use it to check locked units, session-day banners and Join on Zoom.
- Partner links: `?ref=test` (never a real partner word, so partner counts stay clean).

**Automated checks:** each repository's tests (`npm test`) must all pass before every build; the README gives the count, so read it rather than typing a number. Both templates' page tests (`tests/browser.test.mjs`) run their pages on a pretend page (on the public site: the recording form, time limits and flagged Forms entries), so wording and click faults are caught before Andrew looks; they do not replace his look in a real browser. For any change to sign-in, payment or progress code, also ask one independent reviewer agent (not shown the intended result) to review the change; on 24 Oct this caught two sign-in bugs before launch.

**Hub page checks before Andrew looks** (hubs built from hub template v2.0 or later; the older hand-built AI Rollout Sprint hub has none of these). Claude in Chrome cannot read a hub's own pages, so Claude checks them first in its own workspace, from the hub's repository, touching no live or practice site:
1. `npm test` includes the page tests (`tests/browser.test.mjs`), which use `tests/browser-harness.mjs` to draw `src/app.js` on a pretend page fed by the real server code, with a fixed test programme.
2. For a new or changed page, a short throwaway script calls the harness's `renderPage` with the hub's own programme (`stored` from `tests/helpers.mjs`), a participant (`people`) or the admin (`facilitator`) from `tests/helpers.mjs`, and the dates that matter (for example the day before a unit opens and the day it opens), then reads what the page says with `words(result.html)`. Take unit ids and dates from `stored`, never from the helpers' `week()`, `items` or `liveItem`, which describe the test programme. The harness reads dates in the test programme's main time zone: if the hub's own differs, allow for it. Keep the script outside the repository, import both files by their full path (after `npm ci` in the hub), and never commit it.
3. `node scripts/check-pages.mjs --shots <folder outside the repository>` opens every page in a real browser with the hub's own `programme.json` (participant and admin, three dates, all features on and then all off), fails on any error, and saves one screenshot per page, participant and admin, for the community-open date with all features on, for Claude to look at. If `programme.json` has analytics IDs, run it on a copy with them blanked (`HUB_ROOT=<copy>`), so stand-in visits never reach Andrew's GA4 or Clarity. It needs Playwright (if it cannot find it, run with `NODE_PATH=$(npm root -g)`); if it still will not run, say so and rely on checks 1 and 2.

These checks use stand-in people only, never real participants. They never replace Andrew's own look in a real browser.

## Workflow 1: Rehearse a change before it goes live

Use for anything prospects or participants will see. Invisible fixes (version label, README) can go straight to main.

1. Push the change to `preview` (start it from the current `main`; for a template hub, from whichever of `main` and `preview` is newer, as gps-ai-member-hub-builder's `references/build-and-release.md` says). On a hub, run the hub page checks in "The kit" first, before pushing.
2. Claude checks the practice copy: `/version.txt`, read at the deploy's own address (`https://<deploy id>--<site>.netlify.app`; how to find the id is in `references/tools-and-tips.md`), shows the new version; Netlify's deploy list shows `Branch Deploy: preview@<commit>` with a green tick; function count and sizes match the README; pages show the facts in the facts file. (If WebFetch fails once on a fresh address, it caches the failure for a few minutes: use the deploy list or ask Andrew for a screenshot rather than retrying.)
3. Andrew looks, one step at a time: the exact practice address, what to click, what he should see. For the hub he signs in with his own admin account and uses `?today=` to see future units.
4. On Andrew's yes, promote: push the same commit to `main` (fast-forward; if main has moved, merge and recheck; on a hub only README-only changes may be merged: if published changes moved main, stop, tell Andrew, rebuild from the merged `source` and rehearse again), then run the live check from gps-ai-website-publish-and-verify.

## Workflow 2: The standard test scripts

Run on the practice copy unless the point is to prove the live set-up (then use the live site with a test identity and clean up the same day). `<prefix>` is the site's tag prefix from the facts file.

1. **Registration:** register with a test identity and `?ref=test`. Expect the tags the site's README lists: on template v2.0, `source-<prefix>-registration`, the role tag `<prefix>-role-<role>` and `<prefix>-ref-test` (`test` gets its own ref tag; any other unknown `?ref=` shares `<prefix>-ref-other`), plus `mailchimp.newsletterTag` when `registration.newsletter` is true; the confirmation email in Andrew's inbox; a Netlify Forms backup entry. Also try the "Get the recording" form once: it hides after a registration, so reload the page and use a second fresh address. Expect `<prefix>-recording` (plus `<prefix>-ref-test`) and one `<prefix>-recording` Forms entry with no `followup` entry. (The older hand-built sprint site writes `ars-` tags; its README is the list.)
2. **Enrolment and payment:** `/enrol/?preview=open`, test identity, two or three people, a valid code from the facts file. Expect Stripe's test label, the thank-you page, a Stripe test-mode customer with this site's `id` and the right metadata (people, code, amounts) and the tags `<prefix>-enrol-started`, `<prefix>-code-<code>` and `<prefix>-enrolled` (a site with no codes writes no code tag; `<prefix>-enrol-manual` appears only when the card step could not open). The `enrolled` tag is written only when the thank-you page loads, and it can start a live confirmation Journey: check with mailchimp-journey-builder which Journey it starts, and get Andrew's yes, before the first test. Adding any tag by hand also starts its Journey.
3. **Hub:** invite a test identity through Netlify Identity (the links always land on the live address, so test accounts are made there; the practice copy shares the sign-in), accept in a private window (an admin test account in a private window and a participant in the normal window lets both stay signed in at once; on the practice copy it is the same account and password, but you sign in again on the practice address), check no Admin link, complete Start Here, tick a unit 1 item, confirm points on the Admin page; use `?today=` for a locked unit and a session day. For any change to sign-in, access or user data this first sign-in as a `+test` non-admin is required: it passes only if the person sees their own content (never an "ended" or "no access" screen) and, where the site gives each person an access period, an access-end date that is not empty and lies in the future. Andrew sets the test account's password; Claude never types it. After a publish, a browser can show the old page script for up to an hour: check in a fresh private window.

**Opt-out test (every form that writes to Mailchimp, before launch and after any form change; Andrew, 2 Dec 2026):** sign a fresh test address up once, unsubscribe it with the unsubscribe link in the email it receives (never by import or by hand, which Mailchimp treats differently), then submit the form again with it. Expect the approved "We couldn't add this email address..." message (`gps-ai-website-integrations` rule 10), never "Something went wrong" or a success screen promising an email; no tags written; the contact still Unsubscribed; and a flagged Netlify Forms entry with its notification email in Andrew's inbox. Archive the test contact afterwards (Workflow 3).

**A test passes on evidence, not on "it worked":** the contact and its tags in Mailchimp, the customer and metadata in Stripe, the entry in Netlify Forms, the points on the Admin page, and the Netlify function logs (where tagging failures show). Check these yourself where tools allow; ask Andrew only for what only he can see, one step at a time.

## Workflow 3: Clean up (always, before saying a test is done)

Keep a list of every record a test created, then remove each one and tell Andrew in one line what was removed.

1. **Mailchimp:** archive every test contact (Audience, All contacts, search for the test address, open the contact, Actions, Remove, Archive). This stops them getting cohort emails and being counted. Andrew's 6-day archive rule for test contacts is a safety net, not the clean-up.
2. **Stripe live mode:** delete any live-mode test customer the same day (Customers, the contact, ⋯, Delete customer), and always before the charging day; in pay-now mode, refund the payment the same day first. Test-mode customers can stay.
3. **Hub:** delete test users in Netlify Identity (their progress records stay hidden). Netlify Forms entries can stay. Exclude `+test`, `+practice` and `+livetest` addresses from every count, report and dashboard.

Permanent deletes (Identity users, Stripe customers) are Andrew's clicks; Claude checks the result afterwards.

## Workflow 4: Go/no-go check (before a launch or cohort start)

Run the registration and enrolment scripts on the practice copy built from the same commit that will go live, and against the live site only what is already live (a public template site shows a holding page until `site.liveReady` is set after this check; a rehearsal `zz-` site never goes live). Run the hub script against the live hub with a `+test` invite. Once Stripe is live, the live set-up is proved by Andrew's own-card `+livetest` enrolment (gps-ai-website-integrations, `references/stripe.md`). Check every promised email exists and is scheduled to the right segment, run Workflow 5 (nobody missed) and the once-per-cohort email check below, check the facts on every public page against the facts file and Part 2, then clean up. Report to Andrew as a short table: item, green/amber/red, what to do. Record the result in Part 1 of the Notion page (a rehearsal or throwaway site: its Claude Project doc). The decision stays with Andrew.

**Once per cohort, after enrolment closes and before the hub invitations: can every enrolee get email?** (Andrew, 11 Nov 2026.) Someone who enrolled while unsubscribed or archived in Mailchimp gets no Journey email and raises no flag, and a tag count can hide them: the `enrolled` tag may still be on an unsubscribed contact, and an archived contact drops out of tag counts. Andrew opens Stripe's live-mode customers for this site (test addresses excluded); for each, Claude reads the address with `find` (never `get_page_text`, `references/tools-and-tips.md` section 4) and looks it up in Mailchimp with `find`, one at a time. Anyone unsubscribed, archived, cleaned (bounced) or pending: add nothing and change nothing; Andrew sends them the joining details himself. Report counts only, as in Workflow 5 step 3. If the go/no-go runs while enrolment is still open, show this row amber in the report table with the date it must run.

## Workflow 5: Nobody missed (before each event, daily while enrolment is open, and in the go/no-go)

A sign-up the site could not get into Mailchimp or Stripe is kept in Netlify Forms, but no Journey emails that person. This check makes sure each one is followed up (findings B3-R1 and B3-R7). The site's README ("Sign-ups held only in Netlify Forms") is the reference.
1. **Compare counts first.** For each form (`<prefix>-registration`, `<prefix>-recording`, `<prefix>-enrolment`), take the Netlify tool's entry count, less flagged second entries and test addresses, and compare it with the matching tag count on Mailchimp's Tags page (`source-<prefix>-registration`, `<prefix>-recording`) and with the Stripe customers for this site. Also compare the `<prefix>-enrolled` tag count with Stripe's customers for this site (test customers excluded): someone who closed the tab after Stripe has a customer but no tag, and no Forms flag (`gps-ai-website-integrations`, `references/mailchimp-wiring.md`, "When a tag is not appearing" step 6); first check that person's status in Mailchimp: if unsubscribed, archived, cleaned or pending, add nothing (adding a tag or bringing back an archived contact can re-subscribe someone who opted out) and Andrew sends the joining details; otherwise add the tag only after the Journey check and Andrew's yes, as in step 2. If the counts agree, go to step 2. If they differ, Andrew opens the form with **Expand all**, and Claude checks each differing address with `find` in Mailchimp or Stripe (Claude in Chrome), one at a time.
2. **Read the flagged entries.** The page sends a second Forms entry with a `followup` field. The Netlify tool gives counts and field names only: in the Netlify dashboard, open the form and choose **Expand all**. Andrew reads it, or Claude uses `find` "followup"; never `get_page_text` there, since it lists real people (`references/tools-and-tips.md`). What each flag needs:
   1. **needs adding to Mailchimp**: add the person in Mailchimp with the site's tags (first say which Journey a tag starts and get Andrew's yes: `mailchimp-journey-builder`, rule 7), or Andrew emails the joining details (on the Zoom route: the reminder and the recording only, since Zoom sends the join link).
   2. **unsubscribed earlier**: no emails; Andrew sends the joining details or the recording only if they ask.
   3. **needs follow-up**: the card step did not open; send a Stripe payment link or invoice (`gps-ai-website-integrations`, `references/stripe.md`).
   4. **needs a nudge**: the `enrol-started` tag was lost; if they have not enrolled, Andrew nudges them by hand.
   5. A flagged recording request: email the recording once it is ready, or add the `<prefix>-recording` tag (first say which Journey it starts and get Andrew's yes).
   Also: everyone tagged `<prefix>-enrol-manual` needs a Stripe payment link or invoice, as flag 3, even with no flagged entry (their Forms copy may have failed too).
3. **Report counts and actions** to Andrew; do any adding only with his yes. Never copy people's names or addresses into chats, files or project docs.

## Rules

- Never enter a real card on any test, except the one live set-up proof Andrew makes with his own card; never enter a test card unless Stripe shows the test label.
- Never use a real participant's or partner's address, name or link in a test.
- A test is not finished until the clean-up list is empty.
- Never weaken a check to make a test pass; report failures plainly with what was seen.
- Never use an imported "Unsubscribed" contact to stand in for a real unsubscribe: Mailchimp lets the site re-subscribe it (`references/tools-and-tips.md`).
- Testing as admin alone never passes a sign-in or access change: admins skip the checks participants meet, which hid the ADM attendee hub's "access has ended on first sign-in" fault (9 Nov 2026).
- If a step fails twice, stop and explain in plain words what happened, with options.
- Andrew is not technical: one step at a time, exact clicks, what he should see. British English.

## Skill record

- Version: 2.2 (12 November 2026)
- Optimised for: Opus 5.5 and Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills Stage 4 loose ends, 12 Nov 2026)
- Full history: Notion > Skills Register > gps-ai-website-testing
- Recent changes (last 3):
  - 2.2 (12 Nov 2026): "Hub page checks before Andrew looks" in The kit: the page tests, a throwaway `renderPage` script with the hub's own programme (`tests/browser-harness.mjs`), and `scripts/check-pages.mjs` screenshots (analytics IDs blanked), on hubs from template v2.0; Workflow 1 runs them before pushing to `preview`
  - 2.1 (11 Nov 2026): rehearsal and throwaway sites record results in their Claude Project doc, not a Notion page; names gps-ai-parallel-work-and-handovers for claims; names the standing rehearsal sites and the practice-copy trial (starter `references/harvest.md` step 7); "nobody missed" compares the `<prefix>-enrolled` count with Stripe's customers; once per cohort, after enrolment closes, each live Stripe customer is looked up in Mailchimp (unsubscribed, archived, cleaned or pending enrolees get no emails and no flag; Andrew emails them)
  - 2.0 (11 Nov 2026): Stage 4 rehearsal loose ends: Workflow 5 "nobody missed" (Forms against Mailchimp and Stripe, flagged entries) in the go/no-go; expected tags from the site's README (`ref-test`, recording form); fresh test address per rehearsal; same-day archive; hub test accounts made on the live address; fresh-copy check by the deploy's own address; tool tips moved to `references/tools-and-tips.md`