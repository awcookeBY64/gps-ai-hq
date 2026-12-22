---
name: "mailchimp-journey-builder"
description: "Builds and maintains the Mailchimp Customer Journeys behind GPS-AI's funnels, and holds the Mailchimp conventions every GPS-AI capture follows."
---

# Mailchimp Journey Builder

Builds and maintains the Mailchimp Customer Journeys behind GPS-AI's funnels, and holds the Mailchimp conventions every GPS-AI capture follows. Upstream capture (the Netlify form and function) belongs to `netlify-diagnostic-app-builder` for diagnostics, gates and stand-alone forms, and to `gps-ai-website-integrations` for a GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates); this skill picks up once a tag lands on a contact.

**Working with Andrew.** He does the clicks in Mailchimp himself. Give him one step at a time, saying exactly what to click and what he should see.

## Which skill owns the problem

| Symptom | Owner |
|---|---|
| Form says success, but the tag is missing from the contact | `netlify-diagnostic-app-builder` (function, deploy, AP-6 cache lock); on a GPS-AI site, `gps-ai-website-integrations` (`references/mailchimp-wiring.md`) |
| A fix was "just deployed" but nothing changed | `netlify-diagnostic-app-builder` (`references/netlify-deployment.md`, prove the deploy changed); on a GPS-AI site, `gps-ai-website-publish-and-verify` |
| The tag is on the contact, but no email arrives | This skill, Mode E |

## Rules that must not be relaxed

1. **Prerequisites before the builder.** Resolve every category in `references/01-prerequisites.md` before opening Mailchimp. Half of all Journey failures trace to a prerequisite that wasn't ready.
2. **The green Active badge is the only proof.** Draft or Paused Journeys accept triggers silently and send nothing. Confirm the badge after every build, edit or reactivation.
3. **Every contact gets `ai-business-newsletter`.** No exceptions without Andrew's explicit override. Patterns are in `references/06-gps-ai-defaults.md` Section 3. One standing override: a GPS-AI site adds the newsletter tag only when its newsletter switch is on (`registration.newsletter` in `site.json`), because newsletter consent there shares the registration tick box and waits for Andrew's legal check; rehearsal sites keep it off. **When** it is added follows the email order in rule 11.
4. **Test through the real capture path, never by tagging manually.** Manual tagging bypasses the function and hides its bugs.
5. **After a redeploy meant to fix something, prove the function changed before spending a test cycle.** A "Site is live" message and a new deploy ID don't prove it: three redeploys once looked fine while the function stayed unchanged. Use `netlify-diagnostic-app-builder` `references/netlify-deployment.md` and AP-6.
6. **No Journey ever starts from a `zz-` tag.** `zz-` is the rehearsal prefix (see the site tag prefix register below). Practice copies and rehearsal sites share the real audience, so a Journey listening to a `zz-` tag would email real lists during a rehearsal.
7. **Anything that starts or releases a Journey's emails needs Andrew's yes first**: a tag added by hand (a manual enrolment, a `-comp-` tag, a test; it starts its Journey like any other), a release tag such as `<prefix>-recording-ready`, or turning a Journey on. First tell him which Journey it starts or releases and roughly how many people it will email (the contact count on the tag, or the Journey's waiting count).
8. **Each sign-up's own email comes first** (Andrew, 9 Nov 2026). Every sign-up tool, form or site (rehearsal `zz-` sites excepted, rule 6) gets its own Journey on its own tag, sending straight away. The general GPS-AI welcome is flow 8092 "ai-onboarding-sequence-no-lead-magnet" (five emails over 19 days, then the newsletter tag); since 18 Dec 2026 it waits 15 minutes and holds anyone tagged `welcome-hold` (rule 11). "Welcome new contacts" (8049) has been Paused since 17 Nov 2026. A new tool without its own Journey leaves its sign-ups with only the general welcome.
9. **Pausing a Journey drops new sign-ups**; it does not hold them. Anyone tagged while it is paused never enters. Keep any pause to a few minutes, and change a busy Journey by the copy-and-switch route instead (`references/03-clone-and-modify.md` Section 5.4). Turning a Journey on or off is Andrew's yes.
10. **From name on every email** (Andrew, 23 Nov 2026): `Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)`, from `gps-ai-contact-and-cta-standards` Section 1, on every Journey email and campaign. It is the audience default for GPS Mailing List v1, but set it on each email, because a copied email keeps its old name. Reference 06 Section 7 points to that Section 1; `assets/journey-config.json` and `scripts/validate_prerequisites.py` carry the same name. Changing the from name on an Active Journey's emails is a MEDIUM change (`references/03-clone-and-modify.md`), so it follows rule 9 and needs Andrew's yes.
11. **Email order: the series, then the welcome, then the newsletter** (Andrew, 18 Dec 2026). A sign-up with its own follow-up series (a diagnostic, toolkit or other lead magnet Journey) gets that series first, then the GPS-AI welcome, then the AI & Business Growth Newsletter. So the form adds `welcome-hold`, not `ai-business-newsletter`; the series' last step swaps `welcome-hold` for `welcome-ready`; the welcome starts on `welcome-ready` and adds `ai-business-newsletter` at its end. Full pattern, the one-time welcome set-up and what to test: `references/06-gps-ai-defaults.md` Section 3A. Apply it in every new project; older live forms change at their next edit.

## GPS-AI site tag prefix register

Every GPS-AI site's tags are built from one prefix in its facts file (`mailchimp.tagPrefix` in `site.json`); the full tag list for a template site is in the site's own README ("Mailchimp tags"), and how the site writes them is in `gps-ai-website-integrations` `references/mailchimp-wiring.md`. `gps-ai-website-starter` registers a new site's prefix here before its first sign-up.

**The rows are a snapshot.** Each says when its Journeys were last checked. Before relying on a row (or telling Andrew which Journey a tag starts), check the live state in Chrome: **Automations**, search the Journey by name, read its badge. The Mailchimp connector cannot read Journeys or contacts.

**Registering a prefix.** Check it is short, lowercase with hyphens, and not already in this table or among the app codes in `references/06-gps-ai-defaults.md` Section 2A (site prefixes live here, app codes there; check both for clashes). Prefixes may share a stem (`ars`, `ars2`) only because the hyphen after the prefix keeps their tags distinct. Add a row. List every Active Journey that starts from one of its tags, and update the row whenever such a Journey is built, paused or retired.

**Webinar series: one row per session prefix** (Andrew, 11 Nov 2026). Each session in a series on the same site gets its own prefix (for example `aiw-01`, then `aiw-02`; `gps-ai-webinar-production-line` Correction 4), so the next session never counts, tags or emails the last one's registrants. Give each prefix its own row, grouped under the site, with its own Journeys and a status of Current or Finished on <date>. A finished prefix is never reused. Register the next prefix before its first sign-up; the site moves to it through `gps-ai-website-project-page`'s change ripple.

**Proving a rehearsal is silent** (before the first rehearsal form): Andrew opens **Automations** and the list of Journeys (Mailchimp may label them flows), one step at a time; for every Journey, Active, Paused or Draft, Claude reads its starting point with him. A rehearsal sign-up is a new contact in the real audience, so none may start from a `zz-` tag or from any other tag the rehearsal form adds (for example the newsletter tag; switch `registration.newsletter` off on a rehearsal site). The general flows that start when anyone joins the audience ("Welcome new contacts" 8049, "ai-onboarding-sequence-no-lead-magnet" 8092, the classic "Change Success Diagnostic 1", and "#1 - GPS-AI, Welcome - Immediate") are accepted for Andrew's own test addresses, archived the same day (Andrew, 5 Nov 2026). Any other flow that would catch a rehearsal sign-up: stop and ask Andrew. Record the date of the check in the row.

| Site | Prefix | Journeys started by its tags | Status |
|---|---|---|---|
| AI Rollout Sprint public site (hand-built; repository `ai-rollout-sprint-site`, Netlify `ai-rollout-sprint`) | `ars` (site tags `source-ars-webinar`, `ars-interest-feb-2027`, `ars-role-...`, `ars-ref-...` (partners `premiumisation`, `bgcci`, `shifft`), `ars-enrol-started`, `ars-enrolled`; `ars-code-...` from the November cohort only, as codes give no discount from February 2027; by hand `ars-participant`, `ars-comp`, `ars-comp-<partner>`, `ars-attended`) | `ars-interest-feb-2027` starts "AI Rollout Sprint: interest confirmation Feb 2027 (v1)" (id 8113, email ARS 15), Active; `ars-enrolled` starts "AI Rollout Sprint: enrolment confirmation (v1)" (email ARS 14), Active again since 10 Nov 2026; `source-ars-webinar` starts "AI Rollout Sprint: webinar confirmation (v1)", Paused since 25 Oct 2026. Checked in Chrome 11 Nov 2026 | Live site; founding cohort Mon 15 Feb to Thu 25 Mar 2027 (the November 2026 cohort did not run) |
| Leading AI Safely by GPS-AI public site (template v2.0.1; repository `gps-ai-leading-ai-safely`, Netlify `gps-ai-leading-ai-safely`; P26-044; audience GPS Mailing List v1) | `las-01` (site tags `source-las-01-registration`, `las-01-role-ceo`, `las-01-role-executive`, `las-01-role-director`, `las-01-ref-test`, `las-01-ref-other`, `las-01-recording`, `las-01-enrol-started`, `las-01-enrolled`, `las-01-enrol-manual`; no codes or partners yet; newsletter switch off until the Spam Act check) | None yet. Proved silent 14 Nov 2026: no `las-01` tag in the audience, and the newest of 69 flows was created 12 Nov, before the prefix was agreed (13 Nov). To build before go-live: confirmation Journeys on `source-las-01-registration` and `las-01-enrolled`, recording Journey on `las-01-recording` | Practice copy only; live by Fri 22 Jan 2027 |
| AI & Business Growth Hub public site (template v2.2 plus a tools shelf; repository `gps-ai-growth-hub`, Netlify `gps-ai-growth-hub`; P26-014; audience GPS Mailing List v1) | `agh` (edition tags `agh-ai-change`, `agh-workplace-change`, `agh-customers`, written with the tool tags `source-empathy-map-lens` or `source-ffwa-toolkit`, `lead-magnet-pdf`, `prospect`, and `ai-business-newsletter` only when its box is ticked; the Source field is set to `agh-tool-<source>` for people joining the list, which keeps them out of 8092; registration, enrolment and recording are off) | `source-empathy-map-lens` starts "AGH empathy map follow-up (v1)" (id 8123), Active; `source-ffwa-toolkit` starts "AGH FFWA follow-up (v1)" (id 8124), Active; four emails each (day 0, 3, 7, 14) in three edition versions; 8123 sends anyone tagged `source-ffwa-toolkit` out before Emails 2, 3 and 4 (FFWA takes over). Checked in Chrome 25 Nov 2026 | Live since 25 Nov 2026 (v1.2) |
| GPS-AI Test Workshop (rehearsal; repository `gps-ai-test-workshop`) | `zz-tw` | None. Proved silent 7 Nov 2026 (the newest flows start from `adm-registered` and `adm-colleague`) | Rehearsal only; never goes live |
| Public site template sample | `zz-template` | None (never goes live) | Template only |
| Any rehearsal site (for example the GPS-AI Test Workshop) | `zz-<name>` | None, ever | Prove silent before the first rehearsal form |
| Pattern: `<site>`, webinar session N | `<stem>-NN` (for example `aiw-02`; site tags `source-<prefix>-registration`, `<prefix>-recording`; by hand `<prefix>-recording-ready` and the post-event stream tags) | Its confirmation, recording and post-event Journeys (below) | Current, or Finished on <date> |

**Cross-series webinar tags.** `gps-ai-webinar-production-line` (`references/03-fixed-layer.md` section 4) also uses `web-series-member`, `web-attended-2plus`, `web-manual-thread` (an exclusion on every automated webinar Journey) and `converted-discovery-booked` (exits every sequence). The Mini-Diagnostic's tag names are not recorded. Confirm them with Andrew before its Journey is built, then add them here or to the app code register (`references/06-gps-ai-defaults.md` Section 2A); never guess them (Andrew, 11 Nov 2026).

## Journeys a GPS-AI site needs

From public template v2.0 (the site's README is the final word):
1. **Its own confirmation Journey** on the registration tag (rule 8), and on `<prefix>-enrolled` if it takes enrolments.
2. **The recording Journey** on `<prefix>-recording`, built before the site goes live: every registration page offers the recording and people can ask before the event, so the Journey holds each request until the recording exists (Andrew, 11 Nov 2026). Leave the entry filter empty (`references/02-build-sequence.md` Phase 1.3); the checks below are If/Else rules, and the webinar exclusions (`web-manual-thread`, `converted-discovery-booked`) apply as on every webinar Journey.
   1. **Build.** Create the tag `<prefix>-recording-ready` in Audience, Tags before building. Starting point: tag `<prefix>-recording` added. First, an If/Else rule on the registration tag (`source-<prefix>-registration`): anyone who has it leaves, because they get the recording through their own post-event stream. Everyone else gets a short "we'll send it after the event" email straight away (rule 8). Then a **wait for trigger** rule holds them until `<prefix>-recording-ready` is added; check whether the rule offers a time limit, and leave it off or set it well beyond T+1 (requests can wait about 19 days). After the wait, a second If/Else rule on the registration tag (anyone who registered while waiting leaves), then the recording email. No Journey ever starts from `<prefix>-recording-ready`.
   2. **Prove it before go-live** on the practice copy, with `gps-ai-website-testing` identities and the testing protocol (`references/04-testing-protocol.md` Sections 1, 2 and 7): (a) a fresh `+test` recording request gets the "we'll send it" email and waits; (b) a second fresh `+test` that registers and then requests starts the Journey but gets no email from it; (c) with Andrew's yes, add the release tag to test contact (a) only and check the recording email arrives. Adding the release tag by hand is how it works in real use, so rule 4 is met. Archive both the same day. A `zz-` tag cannot be used for this (rule 6).
   3. **Day 0 evening** (recording uploaded): put the recording link into the recording email (an email edit reaches everyone sent it after the save), send yourself a test and check the link opens. Make the no-wait copy now (`references/03-clone-and-modify.md` 5.4, steps 1 to 3) and leave it in Draft: it keeps the first registration check, drops the "we'll send it" email and the wait, and sends the recording email straight away.
   4. **T+1, 08:00 AWST** (`gps-ai-webinar-production-line`'s replay plan), in one sitting: tell Andrew the release tag starts no Journey but sends the recording email to the N people waiting, and get his yes (rule 7). Add `<prefix>-recording-ready` to every contact carrying `<prefix>-recording`; check the Journey report; switch the copy on and pause the original (5.4 step 5). Never pause the original before the release: a release tag added during a pause may not move anyone on. Then check for contacts with `<prefix>-recording` but not `<prefix>-recording-ready` who are waiting in the original (people who asked between the release and the switch), and send them the recording by hand with Andrew's yes (5.4 step 7).
   5. **T+30** (the full recording expires; do it before then, any time from T+14 when the gated replay page exists). A link change on a live Journey: Mode C, LOW (`references/03-clone-and-modify.md` 5.2), with Andrew's go-ahead.
      1. **The link.** Ask Andrew for the gated replay page's address (built at T+14 under `gps-ai-webinar-production-line`'s replay plan). Open it signed out, in a private window: a recording requester is usually not a hub member, so if it needs a hub sign-in, stop and ask Andrew for another way in.
      2. **The edit.** In the live copy, change the recording email's link and the words that describe it (it is no longer the full recording), save, check the green Active badge, log it (`assets/change-log-template.md`), then send yourself a test and open the link.
      3. **Earlier recipients.** An edit reaches only people sent the email after the save, so everyone sent it since T+1 keeps the old link, which stops working at T+30. Ask Andrew whether they get a one-off note with the gated replay.
      4. **Never turn the copy off while the site's recording form still writes this prefix's tag**: a later request would be tagged and get nothing (Andrew, 11 Nov 2026). Template v2.0 cannot close the recording form on its own. The form stops writing this tag only when the site moves to the next session's prefix, the registration route is switched off (which removes the registration page too), or the site is taken down. Then, with Andrew's yes, the copy may be turned off. Emails already sent keep working; their links depend on the replay page, not the Journey.
      5. **Tidy up.** The paused original has nobody waiting after T+1's hand sends: with Andrew's yes, deactivate and rename it (5.4 step 8). Update the prefix's register row: the copy's state, that it points at the gated replay, and the date checked.
3. **On the Zoom route** (`zoom.registerUrl` set), the day-before reminder carries the Zoom registration link for anyone who stopped after the site's own form. For a webinar it is usually a one-off scheduled campaign under `gps-ai-webinar-production-line`'s scheduling rules, not a Journey; for any other event, ask Andrew who builds it.
4. **Post-event Journeys** from `gps-ai-webinar-production-line` (attended in full, attended in part and no-show on the Zoom route; attended and no-show on the site's own form route) each start with an If/Else rule on the registration tag (`source-<prefix>-registration`): contacts without it leave, so one tagged by mistake, such as a newsletter reader who registered on Zoom only, gets nothing. The entry filter stays empty.
5. **Planned**: an unfinished-enrolment nudge, starting on `<prefix>-enrol-started` and stopping on `<prefix>-enrolled` (decided 6 Nov 2026, Stage 4 finding B3-R6; not built yet).
6. **Never** a Journey on `<prefix>-enrol-manual` (those people are followed up by hand) or on any `zz-` tag (rule 6).

## The GPS-AI welcome (solved 18 Dec 2026)

"#1 - GPS-AI, Welcome - Immediate" is not its own automation: it is email 1 of flow 8092 "ai-onboarding-sequence-no-lead-magnet" (Active; starts on joining GPS Mailing List v1, with exclusions for adm-* and las-marketing-consent tags, AIS Snapshot people and Source agh-tool-; emails #1 to #5 over 19 days, then adds `ai-business-newsletter`). The one-time welcome set-up for rule 11 is done (Andrew's yes, 18 Dec 2026): a second start on tag `welcome-ready`, a 15-minute wait (Mailchimp's minimum), then an If/Else that sends out anyone with `welcome-hold`, and anyone with both `welcome-ready` and `ai-business-newsletter`. Re-entry stays allowed (5 minutes) so a held contact can come back on `welcome-ready`. Proved live with Scorecard and hub test sign-ups. Record and rollback: Claude Project GPS AI Blogs, `claude/mailchimp-change-log-welcome-flow-8092.md`. "Welcome new contacts" (8049) is Paused and sends nothing. Test contacts still enter 8092 on joining: archive them the same day (`references/04-testing-protocol.md` Section 7).

Builder limits found on the way: If/Else branches can't rejoin; Split Path is a random percentage split only; the shortest time delay is 15 minutes; a "Tag added" trigger's filter accepts saved segments only.

## Modes

Say which mode you are in before acting, and load only the listed references, plus `09` whenever working in Mailchimp's screens.

| Mode | When | Load |
|---|---|---|
| **A** Build new | No existing Journey to reuse | `06`, `01`, `02`, `04`, `07` if Calendly, `08` the first time |
| **B** Clone | Reusing a source Journey for a new purpose | `06`, `03`, `04` |
| **C** Modify live | Editing an active Journey | `06`, `03` Section 5, `04` |
| **D** Test | After any build, or a standalone health check | `04`, `06` |
| **E** Troubleshoot | Tag present, no email | `05` first, then as its decision tree directs |

A source exists → B; no source → A. A new Journey → B; an edit in place → C. D always follows A, B or C. Mode C changes a live Journey, so describe the change and get Andrew's go-ahead first, and record it with `assets/change-log-template.md` (Mailchimp keeps no version history).

## What this skill receives

| From | What arrives |
|---|---|
| `gps-ai-lead-magnet-builder` | The Journey hand-off (its Reference 07 Section C2): 4-email copy, trigger tag, tag set, merge fields, delays, Segment D note. Build with Mode A or B. |
| `email-sequence-builder` | The Mailchimp build brief from its Step 6 (Journey name, trigger, emails with waits, tags, branching, goal and exit), plus the email copy, for post-meeting, onboarding, event follow-up, content-led, welcome and re-engagement sequences. Build with Mode A or B, as for the lead magnet hand-off. |
| `netlify-diagnostic-app-builder` | A live capture function that applies the trigger tag (Pattern 1); Mode G asks for the delivery Journey. |
| `gps-ai-sector-briefing-builder` | A capture brief (its `references/04-capture-brief.md`): sector, source tag, UTM campaign, lead magnet and what the follow-up Journey sends. Name new tags to this skill's convention; the live Legal page keeps its legacy tags until it is next edited. Build with Mode A or B. |
| `gps-ai-webinar-production-line` | Its Workstream F specification: segments, emails and timing. Build to it; the attendance logic stays with that skill. |
| `gps-ai-website-starter`, `gps-ai-website-integrations`, `gps-ai-learning-sprint-site` | A GPS-AI site's tag prefix to register, a question about which Journey a site tag starts, or (at a sprint's close-out) alumni tags and cohort Journeys to stop. Answer from the register; change a live Journey only with Mode C. |

## Scripts

Run these rather than walking through the steps by hand. All use the Python standard library only (`fill_signoff.py` also needs Node, to borrow `gps-ai-document-style-system`'s `bio.js`); `--help` shows usage, and `scripts/test_scripts.py` holds the tests.

| Script | When | Purpose |
|---|---|---|
| `scripts/validate_prerequisites.py` | Mode A before building, Mode C before editing | Takes a config JSON and returns READY or BLOCKED per category |
| `scripts/verify_utms.py` | Mode D after a test send | Confirms all 5 UTM parameters on a URL |
| `scripts/generate_kickoff.py` | Mode A intake | Produces a filled kick-off worksheet |
| `scripts/fill_signoff.py` | Any Journey email draft | Fills Andrew's sign-off (`{{ANDREW_SIGNOFF}}`) from `gps-ai-contact-and-cta-standards` at that moment; stops and fills nothing if it cannot read it (`references/06-gps-ai-defaults.md` Section 4) |

## Assets

| Asset | Use |
|---|---|
| `assets/kickoff-worksheet.md` | Mode A intake (blank) |
| `assets/journey-config.json` | Example input for `validate_prerequisites.py` |
| `assets/subscribe-js-snippet.js` | Pattern 1 tag steps, for reading and fixing functions; the full tested function is `netlify-diagnostic-app-builder` `assets/subscribe-diagnostic.js` |
| `assets/change-log-template.md` | Mode C record |
| `assets/email-copy-template.md` | Starting point for a 3-email sequence in Andrew's voice, when no copy was handed over; copy it to a draft, then fill the sign-off with `scripts/fill_signoff.py` |

## Hand-offs

| Need | Skill |
|---|---|
| Capture form, function, deploy, a missing tag | `netlify-diagnostic-app-builder`; on a GPS-AI site, `gps-ai-website-integrations` |
| Proving a GPS-AI site's tags with test sign-ups, and cleaning up | `gps-ai-website-testing` |
| Lead magnet funnel and its email copy | `gps-ai-lead-magnet-builder` |
| Calls to action, credentials, booking link in emails | `gps-ai-contact-and-cta-standards` (the email sign-off is filled from it by `scripts/fill_signoff.py`) |
| Email copy for a sequence that is not a lead magnet funnel | `email-sequence-builder` |
| Drafting a single newsletter or announcement email | `thought-leadership-writer` |
| Journey tied to a strategy-diagnosis tool | `good-strategy-diagnosis` |

## Reference files

| File | Contents | Load for |
|---|---|---|
| `references/01-prerequisites.md` | 10-category inventory and kick-off worksheet | Mode A; Modes B and C before editing |
| `references/02-build-sequence.md` | 6-phase build, anti-patterns, UTM hard-coding | Mode A |
| `references/03-clone-and-modify.md` | Clone matrix, Mode B workflow, Mode C risk tiers | Modes B, C |
| `references/04-testing-protocol.md` | Four-point check, merge tags, UTM verification | Mode D |
| `references/05-troubleshooting.md` | Symptom-to-cause tree and fixes | Mode E first |
| `references/06-gps-ai-defaults.md` | Mailchimp constants, tags, newsletter tag, app code register | Every build |
| `references/07-calendly-integration.md` | Calendly event set-up and GA4 attribution | Any Journey driving to Calendly |
| `references/08-worked-example.md` | A filled Mode A walkthrough | First-time use |
| `references/09-screen-tips.md` | Working in Mailchimp's screens with Andrew or in Chrome: copying, paused Journeys, the email editor, lagging counts, reading contacts safely | Any session in the Mailchimp screens |

## Skill record
- Version: 3.9 (18 December 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.3 (website skills set, Stage 4 loose ends); v1.5 for 3.7
- Full history: Notion > Skills Register > mailchimp-journey-builder
- Recent changes (last 3):
  - 3.9 (18 Dec 2026): rule 11, email order: a sign-up's own series first, then the GPS-AI welcome, then the newsletter, with the `welcome-hold` and `welcome-ready` tags, Reference 06 Section 3A (pattern, one-time welcome set-up, testing), Pattern 4 in Reference 02 and the kick-off sheet, testing lines in Reference 04, and the prerequisites validator accepting the hold tag in place of the newsletter tag (Andrew, 18 Dec 2026; Last Mile hub, P26-070)
  - 3.8 (18 Dec 2026): non-subscribed (transactional) contacts: Reference 05 adds check 2.2 #6, 2.3 #4 and remedy C4 (tagged but never emailed because the form never subscribed them); Reference 06's legal boundary says they are PATCHed to Subscribed on a consented sign-up and cleaned contacts are never re-added; snippet header matches (Andrew, 18 Dec 2026; Last Mile hub, P26-070)
  - 3.7 (27 Nov 2026): From name brought into line: Reference 06 Section 7 points to gps-ai-contact-and-cta-standards Section 1 (one independent review); journey-config.json and validate_prerequisites.py's starter template use "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)"; rule 10's update-later note removed (Andrew, 27 Nov 2026)