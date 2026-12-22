---
name: "gps-ai-public-site-builder"
description: "Builds and changes the public pages of a GPS-AI site (any named learning sprint, event, webinar or offer site): registration, offer or sales, enrolment, terms, privacy, thank-you, FAQ and other pages, pages that open and close by date, images, share images, search details and opening the site (liveReady). Use for \"build the registration page for the BGCCI workshop\", \"add a payment page to the Growth Hub site\", \"add an FAQ page\", \"add a Health Check link to the sprint site\". For GPS-AI site pages use this, not frontend-design or web-artifacts-builder. Not for changing a fact (gps-ai-website-project-page), a new site (gps-ai-website-starter), a whole sprint (gps-ai-learning-sprint-site), publishing changes (gps-ai-website-publish-and-verify), Stripe, Mailchimp or Zoom wiring (gps-ai-website-integrations), the member hub (gps-ai-member-hub-builder), page words (gps-ai-landing-page-copy-specialist), the diagnostic itself (netlify-diagnostic-app-builder) or pages outside a GPS-AI site (gps-ai-prototype-builder)."
---

# GPS-AI Public Site Builder

Scope: deliver what was asked at the scope asked; if a better approach exists, say so in a line and carry on.

The public pages of a GPS-AI site are where people decide to register, enrol or pay. This skill builds and changes them on the public site template, so every page reads its facts from one file and a date, price or code is never typed into a page.

Analogy for Andrew: the pages are a mail-merge letter and `site.json` is the spreadsheet. We design the letter once; changing a date in the spreadsheet changes every letter.

A **GPS-AI site** is any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates. Sites that do not exist yet start with `gps-ai-website-starter`.

## What this skill owns, and who it works with

| This skill | Others |
|---|---|
| Pages by route, their structure and the `{{fact}}` placeholders in them | Words: `gps-ai-landing-page-copy-specialist` (house voice checked by `gps-ai-brand-qa`) |
| The fields of `site.json` and what each one switches | Look and tokens: `gps-ai-html-design-system` (already in the template's `styles.css`) |
| New pages (FAQ, about, a diagnostic's landing route), menu entries | Contact details, bio, calls to action: `gps-ai-contact-and-cta-standards` |
| Timed opening and closing, the holding page and `liveReady` | Stripe, Mailchimp, Zoom, analytics wiring: `gps-ai-website-integrations` |
| Images, share image, page titles and descriptions for search | Testing, publishing, the Notion page: the lifecycle skills below |

Adding online payment to a site starts here (the enrolment route and its pages); Stripe itself is set up through `gps-ai-website-integrations`.

A lead magnet's landing page that is a page of a GPS-AI site arrives from `gps-ai-lead-magnet-builder` (its Step 5) with the brief it also gives the gate builder: the approved page copy, page rules, asset link and tags. Build it as a new page (Workflow 2), using the approved words from the brief rather than redrafting them. The capture form, download delivery and any diagnostic stay with `netlify-diagnostic-app-builder` as their own apps; this page links to them, with the links held in `site.json`.

Changing a fact (a date, price, code, link) belongs to `gps-ai-website-project-page`, which runs the ripple and asks this skill to edit `site.json`. When asked that way, edit only the field named, then test and publish as below.

## Before any change

1. **Know the site.** Its repository, practice address and live status are in Part 2 of its Notion page. If the request does not name the site, ask which one.
2. **Claim it** with `gps-ai-parallel-work-and-handovers`.
3. **Read the site's README** (it holds that site's template version, routes and commands) and `src/site.json`.
4. **Check the site is built from the template** (it has `src/site.json` and `scripts/build.mjs`) and which template version (the README). A hand-built site (for example the founding sprint's public site `ai-rollout-sprint-site`) keeps its own pattern: change it only in a chat about that site, with Andrew's yes, following its own README, practice copy first, and the same proof by search. The February 2027 founding cohort runs on that hand-built site; the cohort after that starts from the template. Guests on pages: rule 2.

## Workflow 1: Build or change a page

1. **Agree what the page is for**: who arrives, what they should do, and which route it belongs to (`references/routes.md`).
2. **Get the words** from `gps-ai-landing-page-copy-specialist`, which drafts and critiques them from the audience's point of view; Andrew approves them before anything is pushed. A draft page may be built on a scratch copy to show him, never pushed before his yes. If he supplies the words, use them and flag only what breaks a house rule. Facts the words need (a venue, parking, catering) go in `site.json` or stay as visible [bracketed] gaps for Andrew; never guess them. A policy stated elsewhere (refunds in the terms) is quoted from the same facts and links to that page, so the two can never disagree. The registration route is chosen per webinar or event in `gps-ai-webinar-production-line`'s Session Spec (or agreed with Andrew for an event). Either way the site's own registration form stays: it tags in Mailchimp and keeps a Netlify Forms copy. On the simpler route the confirmation shows the Zoom joining link when `gps-ai-website-integrations` has set `ZOOM_JOIN_URL`; `event.where` must then be filled in (for example "Online, on Zoom"), because the live build refuses registration with no venue and no `zoom.registerUrl`. On the Zoom route (Zoom holds the attendee list for the three attendance streams), `zoom.registerUrl` is set by `gps-ai-website-integrations` and the confirmation adds a second step, "Nearly done: please register on Zoom too", with a Register on Zoom button; the template words this itself (template v2.0). Every registration page also carries the "Get the recording" form (tag `<prefix>-recording`); `mailchimp-journey-builder` builds its recording Journey before the site goes live. If the event will not be recorded, tell Andrew before building: the form and the consent wording cannot be switched off yet, so the gap goes to `gps-ai-website-starter` for the template's `HARVEST.md`. Build the route recorded; if none is recorded, ask Andrew.
3. **Write the page** in `src/pages/<name>.html`: the JSON header (title, description, path, nav, route, noindex, optional bodyClass), then the content. Notes written as comments in a page reach the built page, so keep internal notes out. Every fact is a `{{name}}` placeholder from `derive()` in `netlify/functions/lib/facts.js`; parts that depend on a switch use `{{#if ...}} ... {{else}} ... {{/if}}`. Read `references/site-json.md` for the fields.
4. **Keep the look in the template**: use the existing classes in `styles.css`; anything new follows `gps-ai-html-design-system`. Never paste a contact block, bio or analytics code into a page. Email links use the template's own email chooser (`src/site.js`), never a copy from `gps-ai-contact-and-cta-standards`; a change to how it works goes into the template through `gps-ai-website-starter`.
5. **Test**: `npm test` (all must pass), then build the preview (`npm run build`) and look at it at desktop and phone widths, every date phase (`references/timed-pages.md`, including a closed registration with `?preview=closed` or `?today=`) and every state of a form. If a test fails because it assumes the template sample, follow "When a template test is wrong" in `gps-ai-website-starter`'s `references/harvest.md`; never loosen a test.
6. **Practice copy and checks**: push to `preview`; `gps-ai-website-testing` proves forms and payments; `gps-ai-brand-qa` checks voice, brand and accessibility; Andrew looks and says yes.
7. **Publish** with `gps-ai-website-publish-and-verify`, then `gps-ai-website-project-page` updates Materials. If the change adds or updates a framework kit tool page (the site's tools shelf), also update that kit's Kit Register row and the cross-kit page "Framework kits: elements and status" (`gps-ai-framework-kit-builder`, "Keeping the records current").

**Done when** the live page shows the site's own facts in every date phase, the tests pass, brand QA has passed, and the project page records the version.

## Workflow 2: Add a new page

1. Agree the page's purpose and route with Andrew. A new kind of page that every site could use (for example an FAQ) is noted in the handover for `gps-ai-website-starter` to log in the template's `HARVEST.md`.
2. Get the words approved (Workflow 1, step 2).
3. Create `src/pages/<name>.html` with its header; add a `nav` entry in `site.json` if it belongs in the menu (with `route` if it should disappear when a route is off). Template v1.3 and later expect any extra page in their checks; on a site started from v1.2 or earlier, bring in the corrected `tests/pages.test.mjs` from the template.
4. Continue from Workflow 1, step 3.

## Workflow 3: Put the site live

1. Only after `gps-ai-website-testing`'s go/no-go check is green and Andrew says yes.
2. Check: every sample value replaced; the terms and privacy pages checked by Andrew (supplier, ABN, `legal.tradingName`, the services that hold visitors' details); Stripe switched to live by `gps-ai-website-integrations` if the site takes payment; with registration on, `zoom.registerUrl` or `event.where` filled in (the live build refuses a site with neither; `ZOOM_JOIN_URL` does not count) and the `<prefix>-recording` Journey built by `mailchimp-journey-builder`.
3. Set `site.liveReady` to `true`; update `site.version`, `site.published`, `site.versionNote` and `site.lastUpdated`; `npm test`, push `main` through `gps-ai-website-publish-and-verify`. The build refuses a sample or rehearsal (`zz-`) site on purpose: rehearsals stay on the practice copy.

## Workflow 4: Images, share image and search details

Read `references/images-and-search.md`. Images live in `src/static/assets/`; a photo is removed by deleting its file and every reference, then searching the repository and the built site to prove it is gone (old files go to Superseded on Andrew's computer, never deleted there).

## Rules

1. **One fact, one place.** No date, time, price, code, place count or link typed into a page. Worked-out values (weekday, "12:00 noon AWST", eastern-states time, totals) come from placeholders.
2. **Andrew is the only facilitator** shown on any page. A guest (for example Russell in a session he joins) is named only with Andrew's yes, and only as a guest, never as a facilitator or host. On public pages the template's test blocks Russell's name: naming a guest there first needs a template change through `gps-ai-website-starter`, logged in its `HARVEST.md`; never loosen the test on one site (Andrew, 11 Nov 2026).
3. **Prices** follow `pricing.gstInclusive` (always GST-inclusive for GPS-AI), whole dollars, from `site.json`.
4. **Never a dead button**: a link or button whose fact is empty is not drawn.
5. **Practice copies are addresses containing `--`**: they show the practice bar and are never indexed. Sign-ups there still reach the real Mailchimp audience: test only with `+test` addresses.
6. **Nothing is deleted or overwritten without Andrew's yes**; old versions go to Superseded.
7. **If a step fails twice, stop** and explain in plain words what happened, with options.
8. Andrew is not technical: one hands-on step at a time, exact clicks, what he should see. British English, no dashes in page text.

## Known limits at template v2.0 (the public template's `HARVEST.md` holds the full list)

1. Focus does not move to the success message on the registration and recording forms, and the sticky header can hide its top. The fix belongs in the shared `src/site.js`, so it goes into the template through `gps-ai-website-starter`, not into one site. Contacts Mailchimp lists as cleaned or pending are still told an email is coming.
2. "Free" and "Register free" are typed in some sample pages and the header; on a free event, word them from the facts.
3. On a free site, the privacy page and practice bar still mention payments: wrap that wording in `{{#if routes.enrolment}}`.
4. The enrolment page states only the first code's amount and limit, and `enrolment.places` is shown but not counted, so enrolment can overfill.
5. "the business behind GPS-AI" is typed on the enrolment page, not read from `site.json`.
6. The recording form has no privacy note, and the privacy page does not mention recording requests: a legal check for Andrew before a site relies on it.
7. A sign-up flagged for follow-up makes two Netlify Forms entries; watch the Netlify plan's form limits on a busy site.

## Skill record

- Version: 1.5 (19 December 2026)
- Optimised for: Opus 5.5 and Sonnet 5.5
- Built from: AI Rollout Sprint public site (Sept to Oct 2026), ADM Readiness Webinar site (28 Oct 2026) and the public site template v1.3 (4 November 2026), brought up to template v2.0 (8 November 2026)
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 4 wrap-up); v1.5 for 1.4
- Full history: Notion > Skills Register > gps-ai-public-site-builder
- Recent changes (last 3):
  - 1.5 (19 Dec 2026): says what arrives from gps-ai-lead-magnet-builder for a lead magnet landing page on a GPS-AI site (portfolio review, two-way hand-offs)
  - 1.4 (25 Nov 2026): publishing a framework kit tool page also updates the kit's Kit Register and the cross-kit page "Framework kits: elements and status" (Andrew, 25 Nov 2026)
  - 1.3 (11 Nov 2026): brought up to public template v2.0: the site's own form stays on the Zoom route, with a Zoom step and the recording form; known limits from the template's HARVEST; guest rule (public pages need a template change first); February 2027 cohort on the hand-built site; template email chooser; adding payment starts here; go-live checks for the recording Journey, trading name and venue or Zoom link