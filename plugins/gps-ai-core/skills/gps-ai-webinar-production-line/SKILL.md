---
name: "gps-ai-webinar-production-line"
description: "GPS-AI's owner for every webinar's content, reminders and follow-up: the nine-workstream package (architecture, slides, runbook, toolkit, marketing, follow-up, repurposing, systems, measurement) or any single webinar asset, plus branded Word from package markdown. Use to build, plan, resume or repair a GPS-AI webinar: next session in a series, a new edition of an existing webinar for another audience or length, slide script, registration or replay page copy, reminder or follow-up emails, attendance segmentation, Zoom attendance to Mailchimp, toolkit or workbook, repurposing, run of show, metrics. For GPS-AI webinar emails use this, not the generic marketing plugins. Not for GPS-AI site pages or code (gps-ai-public-site-builder), a gated replay on a member hub (gps-ai-member-hub-builder), workshops (gps-ai-workshop-developer), other decks (presentation-architect), courses, keynotes or SMS micro-courses."
---

# GPS-AI Webinar Production Line

Baselined from the first full Mode A run ("When AI Goes Wrong: five patterns
every SME leader should recognise"). Version history is in the Skill record at
the end.

Every rule below was tested on that build. Where a rule exists because
something broke, the reason is stated.

---

## MODE

State which mode is running before doing anything else.

| Mode | Use | Produces |
|---|---|---|
| **A** | First build, or a new template baseline | Full package plus the FIXED/VARIABLE template layer |
| **B** | Every session after the first | Only the VARIABLE assets, from the Session Spec |
| **C** | Repair or rebuild one workstream | That workstream only, after confirming upstream inputs |
| **D** | Branded document production | Word set and participant workbook from existing markdown |

**Editions** (Andrew, 12 Nov 2026). A new edition is a webinar that already exists, remade for
another audience, length or format (ADM: owner 30 minutes, board, 60-minute recording). Run Mode A
for Workstream A against the existing research, toolkit and site rather than new ones, then B to I.
Never change another edition's assets: anything every edition uses is changed once in the shared
layer and noted in the Kit Register. A repeat run of the same edition is Mode B. Folders, names,
PowerPoint snapshots of the deck and the Kit Register follow `gps-ai-filing-system` (Editions).

---

## SESSION SPEC

Complete before generating anything.

Webinar title · positioning line · the core problem the audience feels now ·
primary framework (one only, odd-numbered) · ALIGN/PROVE/SCALE stage ·
audience segment · date and time in AWST · the ZOOMLINK value (the Zoom
registration URL on the Zoom route, the joining link on the site's own form
route; see Correction 4) · three verb-led learning outcomes · the lead-magnet
tool · primary conversion goal · registration route (the Zoom route or the
site's own form only; see Correction 4) · Mailchimp audience and tag prefix (on
a GPS-AI site, the prefix in its facts file, registered with
`mailchimp-journey-builder`; a new prefix for each session, see Correction 4) · the GPS-AI site it runs on · the edition (a new webinar, a new edition of an existing one, or a repeat run; see Editions under MODE) · existing assets to
reuse · scheduled send dates, with the WA public holiday check recorded.

**Four fields are consequential enough to always confirm rather than assume:**
the framework, the case material policy (verified public cases, composites, or
a mix), the conversion goal, and the registration route. Ask Andrew these one
at a time, each with a recommended answer. Fill every other missing field with
a sensible default, then show all the defaults as one short list of
assumptions he can correct in a single reply (Andrew, 11 Nov 2026).

**Facts are never defaulted:** the site, its tag prefix, the date and time and
the ZOOMLINK value stay as visible [bracketed] gaps until Andrew gives them. If
the webinar has no GPS-AI site yet, it starts with `gps-ai-website-starter`.
For a single asset (Mode C, or one email or post), ask only the fields that
asset needs: a reminder needs the route, the date and time and the ZOOMLINK
value, not the framework.

---

## NON-NEGOTIABLE STANDARDS

Read `references/02-standards-and-gates.md` for the full list. Banned words:
the list in `gps-ai-brand-qa` applies in full and is the one home; reference 02's
Forbidden words add webinar-specific words on top, and where the two differ,
brand QA's list wins. The five that break most often:

1. **No em dashes, no en dashes, no smart quotes.** British English. Active
   voice. Sage plus Rebel: calm authority with a contrarian edge.
2. **Odd-numbered frameworks only.** Three, five or seven elements. Never even.
3. **One framework per session.** Two models in thirty minutes is the most
   common design failure.
4. **Every statistic and external claim carries a named source and a date, or
   it is removed** - and a citation is not evidence. Check
   `references/05-excluded-sources.md` before quoting any statistic. Prefer a
   documented case to a percentage. Composites are labelled as composite on
   screen, not only aloud.
5. **Amber text on navy only.** On white, any pale background or teal it
   fails WCAG and fails brand QA (`gps-ai-html-design-system` Section 4 is the
   only contrast table).

---

## BRAND ASSETS

Four files in `assets/`. Read `references/04-brand-assets.md` before placing
any of them or writing any line of Andrew's bio.

| File | Use on | Never use on |
|---|---|---|
| `gpsai-logo-tight.png` | White and light backgrounds | Navy, amber or any dark background |
| `gpsai-logo-reverse-tight.png` | Navy, amber and other dark backgrounds. Transparent PNG, white lockup with navy lettering | White and light backgrounds |
| `andrew-cooke-square.jpg` | HTML credential blocks, with the "AC" initials as the fallback (`gps-ai-contact-and-cta-standards` Reference 04) | Word documents and print: text only |
| `andrew-cooke-circle.png` | The slide deck's credential slide | Anywhere else |

Both logos are cropped to the mark's bounding box. This matters: the untrimmed
originals carry transparent padding that renders the mark illegibly small in a
30px header box. Never re-introduce padded versions.

The reverse logo closes a long-standing defect. Before it existed, dark slides
and dark page headers used a white-badge workaround. **That workaround is
retired. Do not reproduce it.**

---

## EXECUTION PROTOCOL

**Phase 0 - Intake.** Confirm mode. Complete the Session Spec: the four
consequential fields one at a time, then the list of assumptions.

**Phase 1 - Session architecture. STOP AND CONFIRM.** Produce Workstream A
only, then pause for sign-off. Everything downstream inherits this spine, so
this is the one mandatory gate. Present three things for deliberate review:
the framework element names (they propagate to the slide deck, the one-page
tool, the carousel, four LinkedIn posts and every follow-up email), the case
selection, and any deviation from the baseline timing map.

**Phases 2 to 9 - Build.** Workstreams B through I in order. Deliver finished
assets, not descriptions. Report progress compactly; do not restate finished
work.

**Phase 10 - Gates and index.** Run all five quality gates, report each
result, then deliver the Package Index and Recommendations. In a project with editions, the
Package Index is the edition's rows in the Kit Register, and the approved deck gets a PowerPoint
snapshot in its edition folder (`gps-ai-filing-system`, Editions).

**Scope splitting.** One run rarely carries all nine workstreams at depth. The
natural split is A to D (the session and the toolkit), then E to I (marketing,
follow-up, repurposing, operations, measurement). The Session Spec plus the
signed-off Workstream A carries between runs. **Flag the split rather than
thinning the output** - depth per workstream matters more than reaching the end.

---

## THE NINE WORKSTREAMS

Full specification with acceptance criteria in `references/01-workstreams.md`.

| | Workstream | Delivers |
|---|---|---|
| A | Session architecture *(gate)* | Outcomes, framework, timing map, verified cases, Q&A design, the one action |
| B | Slide script | 15 to 18 slides, paste-ready, full narration, graphic briefs, generator prompts. A Gamma or Slides deck is built by `presentation-architect` from this script |
| C | Facilitator runbook | Transitions, timing checkpoints, Zoom config, checklists, contingencies |
| D | Participant toolkit | Seven artefacts, each standing alone, plus a generator prompt each |
| E | Pre-event marketing | Registration page (brief and copy; built per Skill integrations), four LinkedIn posts, carousel, four pre-event emails |
| F | Post-event follow-up | Segmentation logic and three genuinely different sequences |
| G | Repurposing engine | Recording workflow, named clip moments (cut and captioned in Descript via descript-video-producer), four-week calendar |
| H | Systems integration | Tag taxonomy, the Zoom to Mailchimp attendance path, the site wiring brief, run of show |
| I | Measurement | Metric set with sources and targets, review template, the change rule |

Every deliverable maps to exactly one workstream. Before final delivery,
confirm no deliverable appears twice and no lifecycle stage is unassigned.

---

## FOUR CORRECTIONS FROM THE FIRST RUN

These exist because the first build got them wrong. They are the most
valuable content in this skill.

### 1. C must not duplicate B

The facilitator runbook duplicated the slide narration on first pass. **C
cross-references B for narration and carries only the operational layer:**
transitions, timing corrections, Zoom configuration, checklists, contingency
scripts. If C contains spoken content, the boundary has drifted.

A printed slide-by-slide facilitator guide (two slides per page, the MGI
layout) is not part of C. Once B and C are approved, `gps-ai-facilitator-guide`
builds it as a condensed summary of both; it never replaces either, and any
conflict between the notes and the runbook goes on its "Still to confirm" list
for fixing in the master.

### 2. The registration question does three jobs, not one

One optional short-text field on the Zoom registration form - "What is the one
AI question you would most like answered in the open Q&A?" - serves as the
pre-session question bank so the open floor never starts cold, a source for
personalising the T-minus-1 email (paused for now, see below), and the
strongest qualification signal in the funnel.

**How it works now** (Andrew, 11 Nov 2026):

- The question goes on Zoom's registration form, so it exists on the Zoom route
  only. It is optional: a required field adds effort at the step where people
  already drop off, and fewer would get their personal join link. The answers stay in Zoom. At T-1, Andrew downloads Zoom's registration
  report (or sends a screenshot) and three answers are picked to open the Q&A.
- No `QUESTION` merge field and no personalised block in the T-1 email for now.
  The site's own form has no question box, and copying Zoom answers into
  Mailchimp through Zapier could add people who never ticked the site's consent
  box. Zapier is no longer part of the webinar route.
- On the site's own form route there is no registration question: open the Q&A
  from the seed bank (`references/03-fixed-layer.md` section 2).
- An optional question box on the site's own form is a template idea: hand it
  to `gps-ai-website-starter` for the public template's `HARVEST.md`. If it is
  added, personalisation returns, with one rule kept from the first run:
  suppress the block entirely where the answer is empty, because a generic
  sentence in a personalisation slot is worse than none.

### 3. The third toolkit artefact has a rule

"A third artefact appropriate to the topic" is too loose and produces filler.
**The third artefact must close the framework's highest-consequence element.**
On the first run that produced the Named Checker Register, which closes the
one pattern with real consequences attached and doubles as the natural entry
point to the governance service line. That is the standard to hit.

### 4. Zoom holds the attendee list when the follow-up needs three streams

A form posting straight to Mailchimp, with nothing in Zoom, breaks Workstream
F's three-way segmentation. Without a Zoom registrant record there are no
personal join links and the attendance report cannot be matched reliably to
email addresses, so the three segments collapse silently.

**Every registration page has two parts, whichever route** (decided 6 to 7 Nov
2026, built into public template v2.0): the page's own registration form, which
tags people in Mailchimp and starts the confirmation email straight away, and
a "Get the recording" form for people who cannot make the date (tag
`<prefix>-recording`). Choose the route per webinar, in the Session Spec
(Andrew, 4 Nov 2026):

- **The Zoom route**, when the follow-up needs the three attendance streams
  (full, partial, no-show). After the page's own form, the confirmation adds a
  second step, "Nearly done: please register on Zoom too", with a Register on
  Zoom button; Zoom then sends each person their own join link. Some people
  stop after the first step, so the day-before reminder carries the Zoom
  registration link as ZOOMLINK, worded so that anyone already registered on
  Zoom uses the link in Zoom's own email instead. The consent on this route
  says "a reminder", so the day-of reminder is skipped until the template's
  wording says "reminders" (a template idea for `gps-ai-website-starter`;
  Andrew, 11 Nov 2026).
- **The site's own form only**, for a simpler event. People are tagged and
  shown the Zoom joining link, but there are no personal join links, so
  attendance is matched on the email people join with and some joiners will
  not match. Plan two streams (attended, did not attend) unless Andrew wants
  three, and say so in Workstream F. ZOOMLINK in reminders is the joining link.

**Every new webinar page is built on a GPS-AI site** (any named learning
sprint, event, webinar or offer site, built from the GPS-AI templates; Andrew,
11 Nov 2026). `gps-ai-public-site-builder` builds the pages (the template words
the Zoom step itself), `gps-ai-website-integrations` wires them
(`zoom.registerUrl` for the Zoom route; `ZOOM_JOIN_URL` with `event.where` for
the site's own form; its `references/zoom.md` hands the day-before reminder to
this skill), and `mailchimp-journey-builder` builds the confirmation and
recording Journeys. This skill writes the page brief and copy brief
(Workstream E), the reminders and the follow-up. A standalone page outside a
GPS-AI site is built only when Andrew asks for one, with the same two parts
(Skill integrations).

**The next session in a series on the same site gets a new tag prefix**
(for example `aiw-01`, then `aiw-02`; Andrew, 11 Nov 2026). A template site has
one event and one registration tag, so reusing the prefix would count the last
session's registrants again, tag them as no-shows and send them this session's
reminders. The prefix changes when the site moves to the next session, through
`gps-ai-website-project-page`'s change ripple, and is registered with
`mailchimp-journey-builder` before the first sign-up.

---

## SCHEDULING RULES FOR REMINDER AND FOLLOW-UP CAMPAIGNS

Three rules carried over from the retired webinar mode of
`gps-ai-prototype-builder`. Each exists because a send went wrong without it.
They apply to every one-off scheduled campaign (the pre-event reminders and any
one-off follow-up send). Tag-triggered Journeys and the immediate registration
confirmation are not scheduled campaigns, so rule 2 does not apply to them; the
post-event journeys are set up before the session and send at 08:00 AWST the
next morning (see the attendance path).

1. **Update ZOOMLINK first.** Before scheduling any reminder campaign, replace
   the ZOOMLINK value in its copy with this session's link from the Session
   Spec: the Zoom registration URL on the Zoom route, the joining link on the
   site's own form route. A campaign scheduled with last session's link, the
   wrong route's link or the placeholder goes to the whole list and cannot be
   recalled.
2. **Schedule at least 24 hours ahead.** Mailchimp needs time to accept a
   scheduled campaign and Andrew needs time to catch an error. A one-off
   campaign is never scheduled for less than 24 hours from now. A reminder due
   sooner is sent by hand and flagged.
3. **Check every scheduled send against WA public holidays.** Times are AWST.
   A pre-event reminder that lands on a Western Australian public holiday moves
   to the earlier working day, so it still arrives before the event; a
   follow-up moves to the next working day. Record each change in the Session
   Spec.

On a GPS-AI site this skill sends the pre-event reminders as one-off
scheduled campaigns to the site's registration tag (`source-<prefix>-registration`
on template v2.0; the site's README is the final word), not as Journeys.
Before scheduling the T-1 reminder, run `gps-ai-website-testing`'s Workflow 5
("nobody missed"): a registration Mailchimp did not accept sits only in Netlify
Forms, flagged, and has no tag, so it would miss every reminder. Hand every
Journey build to `mailchimp-journey-builder`, and this skill writes the copy
of the site's confirmation and recording emails too. Expect a sign-up to get
several emails in the first two hours (the confirmation, any general welcome
and, on the Zoom route, Zoom's own confirmation); `mailchimp-journey-builder`
holds the known problem with the "Immediate" welcome.

---

## THE ATTENDANCE PATH

The single step most likely to fail silently. Full procedure in
`references/03-fixed-layer.md`.

Zapier and Zoom's native Mailchimp integration both fire on **join**, so
neither knows duration, and duration is what separates full from partial
attendance. An automated-only route produces two segments where three are
needed, with no error anywhere.

**The working hybrid:** the page's own form tags each person in Mailchimp, and
that tag starts the confirmation email straight away (Andrew's rule: each
sign-up's own email comes first; the general welcome waits about two hours). A
fifteen-minute manual CSV split handles the attendance segmentation after the
session, using Zoom's `Time in Session (minutes)` field against a threshold
fixed at 60% of the **scheduled** duration. Derive the no-show segment in
Mailchimp rather than importing it.

**Everything is counted from the site's registration tag, not Zoom's
registrant list.** Match the Zoom report against an export of the contacts
carrying the registration tag, and import attended tags for the matches only:
"update existing contacts only" would otherwise tag any existing contact, such
as a newsletter reader who registered on Zoom alone. Attendees who do not
match (registered on Zoom only, or joined with another email) are listed for
Andrew **before** the no-show tag goes on, so he can say which registration
each belongs to; nobody is guessed. Anyone who filled in the page's form but
never registered on Zoom, or never joined, is a no-show. Adding these tags
starts Journeys, so say which ones and get Andrew's yes first
(`mailchimp-journey-builder` rule 7). Full procedure and the count check in
`references/03-fixed-layer.md` section 3.

On the site's own form route there is no Zoom registrant list: the same
matching applies to the email people joined with, and two streams are planned
unless Andrew wants three.

**Recording requests** (`<prefix>-recording`) are not an attendance stream.
`mailchimp-journey-builder` builds their Journey before the site goes live; it
holds each request until the recording exists, and this skill's replay plan
releases it at T+1; requests made after that get the recording straight away (from T+30, the
gated replay of the teaching cut; the form stays open after the event). How the hold and release work is
`mailchimp-journey-builder`'s to specify (its recording Journey steps:
build, proof, Day 0 evening, T+1 release, T+30). Anyone who also carries the
registration tag gets the recording through their own post-event stream and
leaves the recording Journey, so nobody receives two recording emails. Every
attended and no-show Journey also checks the registration tag as its first
step (an If/Else rule; the entry filter stays empty).

Set the post-event journeys to send at 08:00 AWST the following morning. That
gap is the buffer that lets a tagging error be caught. Sending two hours after
the session removes it.

---

## DOCUMENT PRODUCTION

`scripts/` holds tested infrastructure. Use it rather than hand-building.

| Script | Purpose |
|---|---|
| `build_docx.py` | Markdown to GPS-AI branded Word. Full-bleed navy cover with the reverse logo, heading hierarchy, proportional table columns, teal and amber callouts, ruled header, two-column footer (contact line with Andrew's name, "Page X of Y"), closing "About Andrew Cooke" section (Summary form, text only) |
| `build_workbook.py` | The participant workbook. Six pages, each self-contained; same footer as `build_docx.py` |
| `bio_forms.py` | Reads Andrew's bio forms from `gps-ai-contact-and-cta-standards` at build time, through `gps-ai-document-style-system` `scripts/bio.js`. The Word builders and `qa_pptx.py` (check D1, the credential lines) use it; the deck builder uses `bio.js` directly |
| `qa_docx.py` | Automated Word QA: em dashes, en dashes, smart quotes, forbidden words, markdown leakage, font drift, contact constants, deprecated durations, excluded sources; footer with Andrew's name and "Page X of Y" (brand QA Word D2, D4); bio word for word against the contact skill |
| `qa_pptx.py` | Automated deck QA: the eighteen PPTX auto-fail checks |
| `build_pptx.js` | pptxgenjs deck builder reading `slides.json`. Its build gate fails unless the credential slide is slide 2 |
| `build_gamma_doc.py` | The Gamma paste document, from the same `slides.json`. Its printed Gamma steps mirror the Gamma rules in `presentation-architect`; if those change, change them here too |
| `excluded_sources.py` | The machine-readable excluded-source register, imported by both QA scripts |

**Andrew's bio is read, never copied.** Every build that prints a bio (the
handout, the workbook and the deck) reads the forms fresh from
`gps-ai-contact-and-cta-standards`, so it needs Node and both that skill and
`gps-ai-document-style-system` in the same skills folder. If the bio cannot be
read, that build stops before writing anything: fix the cause, never paste a
bio in. A copied build folder takes `bio_forms.py` with the other scripts.

**Markdown stays the paste source.** Word autocorrect inserts em dashes and
smart quotes, both brand violations, so anything destined for Gamma, LinkedIn
or Mailchimp is pasted from markdown, never from the Word version.

**Four build defects worth keeping.**

1. Consecutive paragraphs carrying identical borders are merged by Word into a
   single bordered block, which silently collapses seven requested write-on
   lines into one. Build ruled lines as table rows instead.
2. Nested square brackets break inline markdown parsing, so avoid
   `[outer [inner] outer]` constructions in source markdown.
3. **pptxgenjs 4.0.1 does not XML-escape the core document properties.** A raw
   ampersand in `pres.company` produces malformed `docProps/core.xml` and the
   file will not open at all. Since the brand name expansion contains an
   ampersand, every GPS-AI deck hits this. Pre-escape it:
   `pres.company = 'GPS-AI (Growth &amp; Profit Solutions AI)'`. Body text and
   speaker notes escape correctly; only the core properties are affected.
4. **Button copy needs the adjective form.** "Book a 30 minutes Discovery
   Session" is wrong. Use a separate adjectival constant, `sessionAdj:
   '30-minute'`, for button copy. The template in `gps-ai-brand-qa`
   `references/pptx-build-standards.md` now carries it; check the deck you build
   still reads "30-minute".

---

## QUALITY GATES

Run all five and report each result.

1. `gps-ai-brand-qa` on every client-facing asset.
2. `gps-ai-contact-and-cta-standards` on every asset carrying a CTA, email or
   booking link. Session duration is **30 minutes** everywhere.
3. `gps-ai-content-verifier` on every statistic and external claim, plus
   `scripts/excluded_sources.py` on every deliverable. See
   `references/05-excluded-sources.md`.
4. MECE check: one workstream per deliverable, no lifecycle stage unassigned.
5. Reusability check: every VARIABLE asset regenerable from the Session Spec
   alone; every FIXED asset free of session-specific detail.

Plus `scripts/qa_docx.py` on the Word set. Note that documents which quote the
banned-word list as a rule will trip the forbidden-word check legitimately;
the script whitelists those by filename.

---

## FAILURE MODES

State explicitly if any occurs rather than working around it silently.

1. A plan or outline delivered in place of the finished asset.
2. Nine workstreams all shallow. Flag the split instead.
3. Two frameworks in thirty minutes.
4. Three follow-up sequences that are one sequence with the greeting changed.
5. An invented statistic, benchmark or client result.
6. A statistic quoted because it has a citation, without checking that the
   underlying research stands up. A citation is not evidence.
7. A vague Zoom to Mailchimp attendance path.
8. The white-badge logo workaround reappearing now that a reverse logo exists.
9. Any source from `references/05-excluded-sources.md` reappearing in a
   deliverable.

---

## SKILL INTEGRATIONS

Design and strategy: `ai-transformation-consulting` (the framework).
Slides and visuals: this skill writes the slide script;
`presentation-architect` builds the deck, owns every Gamma build and holds the
Gamma rules; `gps-ai-document-style-system` for Word and PowerPoint colours;
`infographic-ideation`. Toolkit: `gps-ai-lead-magnet-builder`, `survey-mastery`.
Pages: `gps-ai-landing-page-copy-specialist` writes the registration page
copy. Every new webinar page is on a GPS-AI site, and this skill specifies the
pages without building them: `gps-ai-public-site-builder` builds the
registration page (the template confirms in place; its thank-you page is only
for Stripe payments) and any public replay page, `gps-ai-website-integrations`
wires Zoom, Mailchimp and the forms, `gps-ai-website-testing` proves the forms
with `+test` sign-ups on the practice copy (archived the same day),
`gps-ai-website-publish-and-verify` puts them live, and
`gps-ai-member-hub-builder` builds a gated replay on a member hub (this skill
keeps the replay plan). A standalone page outside a GPS-AI site is built only
when Andrew asks for one, with Correction 4's two parts:
`gps-ai-html-design-system` for styling, `netlify-diagnostic-app-builder` for
the forms, and `gps-ai-prototype-builder` only for a standalone thank-you page.
Email: `email-sequence-builder` writes the copy for any sequence beyond the
webinar's own journeys (welcome, list-wide re-engagement of three emails at
most, a longer nurture); this skill keeps the reminder, attendance and
post-event logic; `mailchimp-journey-builder` builds every Journey in
Mailchimp (including the site's confirmation and recording Journeys) and
registers this webinar's tags. Social: `linkedin-content-optimizer`, `branded-carousel-generator`.
Video: `descript-video-producer`. Mandatory before delivery:
`gps-ai-contact-and-cta-standards`, `gps-ai-content-verifier`,
`gps-ai-brand-qa`.

Workshops are not webinars: for a workshop of any length use
`gps-ai-workshop-developer`. Printed facilitator guide for any edition,
including a solo recording edition: `gps-ai-facilitator-guide`.

---

## REFERENCES

| File | Read when |
|---|---|
| `references/01-workstreams.md` | Any build. Full workstream specs and acceptance criteria |
| `references/02-standards-and-gates.md` | Any build. Voice, brand, compliance, the five gates |
| `references/03-fixed-layer.md` | Any build. Timing map, tag taxonomy, attendance split, survey, Q&A protocol, run of show |
| `references/04-brand-assets.md` | Before placing a logo or a photograph anywhere, or writing any line of Andrew's bio |
| `references/05-excluded-sources.md` | **Before quoting any statistic.** Excluded sources and the standing rule |

---

## Skill record
- Version: 2.11 (20 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: one independent review across the skills of Sweep 4, 13 Nov 2026 (website skills set, Stage 4 loose ends, part J)
- Full history: Notion > Skills Register > gps-ai-webinar-production-line
- Recent changes (last 3):
  - 2.11 (20 Dec 2026): full description restored after the 2.10 card cut it short
  - 2.10 (20 Dec 2026): banned words: gps-ai-brand-qa's list is the one home; reference 02 only adds webinar-specific words (portfolio review, one home per rule)
  - 2.9 (13 Nov 2026): Sweep 4 (colour guides): Word table borders `DDE3EC` in `scripts/build_docx.py` and reference 02, one border colour everywhere (`D5E2EE` retired, Andrew 13 Nov 2026); reference 04 notes the style system's Word cover now uses the same reverse logo ("reverse logo" on Word covers confirmed)