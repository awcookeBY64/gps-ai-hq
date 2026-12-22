---
name: "netlify-diagnostic-app-builder"
description: "Builds, reviews, changes and deploys GPS-AI's scored diagnostic apps, download gates, stand-alone capture forms and the email delivery after them, all wired to Mailchimp, and troubleshoots them when live (form succeeds but no tag, merge fields invalid, a redeploy not taking effect). Includes a diagnostic linked from a GPS-AI site, such as a Health Check (the link itself: gps-ai-public-site-builder). Use to build, check, change, deploy or fix one of these apps. Not for the other pages or wiring of a GPS-AI site, meaning any named learning sprint, event, webinar or offer site (gps-ai-public-site-builder or gps-ai-website-integrations), planning a lead magnet funnel, its copy or its emails (gps-ai-lead-magnet-builder), standalone thank-you pages or printable worksheets with no capture form (gps-ai-prototype-builder), Journeys, including a tag that is present but no email arrives (mailchimp-journey-builder), or interpreting client-engagement diagnostic results (gps-ai-diagnostic-analyser)."
---

# Netlify Diagnostic App Builder

Builds GPS-AI's scored diagnostic apps, download gates and stand-alone capture forms on Netlify, wired to Mailchimp, and keeps them working once live. Most failures in this kind of app are silent: the visitor sees "success" while the contact is never tagged or emailed. So every rule here comes from a real production failure, every build is validated before it ships, and every deploy is tested end to end.

**Where this skill stops.** A GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates) has its own pages, forms and Mailchimp tagging code: `gps-ai-public-site-builder` builds the pages and `gps-ai-website-integrations` wires the forms. A diagnostic that a GPS-AI site links to (for example a Health Check) is built here as its own app on its own Netlify site; the GPS-AI site only holds the link (`links.healthCheck` or similar in its `site.json`), and `gps-ai-public-site-builder` owns that link and the page around it.

**Working with Andrew.** He is not technical and does the deploying and dashboard clicks himself. Give him one step at a time, saying exactly what to click and what he should see (use `founder-guided-golive` for deploys). Report in plain English: what works, what doesn't, what happens next. Never ask him to paste a password or API key into the chat.

## Modes

Say which mode you are in before acting.

| Mode | Andrew asks to... | Output |
|---|---|---|
| A | Build a diagnostic on one concept (5 questions) | `index.html`, `subscribe.js`, `netlify.toml`, checked zip |
| B | Build a master diagnostic across several concepts (5 questions each, radar chart) | As A |
| C | Review or check an existing app | Findings report, then fixed files and zip once he approves |
| D | Change something in a working app | Changed files, full checked zip, change summary |
| E | Deploy, redeploy, test or troubleshoot a live app | Checked zip and deploy steps, or diagnosis and fix |
| F | Add a download gate or capture form to a stand-alone page or tool (not a GPS-AI site's own forms), including gates planned in `gps-ai-lead-magnet-builder` (its Gate Build Brief), or fix or deploy any of these gates | Gate files and checked zip |
| G | Email the person after they submit | Journey set-up steps and test results; no code change |

If C and D both apply, do D first, then the C review. A brand-new lead magnet funnel (asset, landing copy, emails) starts in `gps-ai-lead-magnet-builder`, which hands its diagnostic apps and gates here. A webinar's pages are specified by `gps-ai-webinar-production-line`. On a GPS-AI site they are built by `gps-ai-public-site-builder` and wired by `gps-ai-website-integrations`; only a webinar page outside a GPS-AI site has its capture form built here.

## Step 1 - Intake

Ask one question at a time, only for what the conversation or a hand-off brief (`gps-ai-lead-magnet-builder` Diagnostic App Build Brief, Reference 09 Section H, or its Gate Build Brief, Reference 07 Section C; or a `hormozi-growth-system` app spec from its `references/diagnostic-apps.md`, with questions, result bands and `ghs-` tags; or a `gps-ai-sector-briefing-builder` capture brief from its `references/04-capture-brief.md`, for the sign-up form and deploy of a sector briefing page, using the brief's tag and UTM slug; or a finished role briefing page from `gps-ai-role-briefing-builder`, built and checked there, for deploying (Mode E) and any capture form on it (Mode F), using the UTM slug in that skill's `references/role-registry.md`; never hand-edit the page, since that skill rebuilds it from its content file) hasn't already given. A hormozi app is not a series app: reserve its short code. Its bands already follow the standard; its questions still pass Step 2.

**GPS-AI series app:** position in the series, concept name, whether the questions are drafted, delivery for any gate (F-A instant download or F-B email via Journey; for F-B, the Journey name and the asset link). Everything else comes from `references/07-series-identity-register.md`.

**Any other app:** name, concept and audience, draft questions, Netlify site name, short code (reserve it in the app code register, `mailchimp-journey-builder/references/06-gps-ai-defaults.md` Section 2A), call-to-action destination, delivery mode.

## Step 2 - Questions (Modes A and B)

1. **Positive statements.** Each item is a statement where 5 means best practice and a higher score always means better practice.
2. **No yes-or-no framing.** Avoid "have you", "do you", "has", "does", "are there", "at least one", "any". For example, "Do you have a knowledge transfer programme?" becomes "We have active knowledge transfer programmes that deliberately move tacit expertise from experienced people to developing staff."
3. **Midpoint test.** For every item: could a senior leader honestly answer "Sometimes" (3)? Is "Mostly" (4) clearly more than "Sometimes"? Is "Rarely" (2) different from "Not at all" (1)? Is it within the leader's knowledge? Would a 5/5 organisation recognise itself in "Fully"? Any no means rewrite.

Every question, result text, flag and call to action must be specific to this concept; text that could sit unchanged in another app is a failure. For novel instruments, `survey-mastery` helps.

**Stop: Andrew approves the questions and result bands before any code is written.** Show the `gps-ai-gauntlet` Standard and time estimate in the same approval, so he approves once. Changing a question after build means changing scoring, copy and tags.

## Step 3 - Build

- **index.html**: tokens, typography, components, the analytics head block and the localStorage unlock pattern come from `gps-ai-html-design-system`; contact details, the email chooser (`openEmail()`), Andrew's credential blocks and call-to-action wording from `gps-ai-contact-and-cta-standards` (content, then Andrew block, then call to action). Show the success screen as soon as the form passes its own checks; Mailchimp runs in the background. Use the app's own localStorage prefix.
- **subscribe.js**: start from `assets/subscribe-diagnostic.js` and read `references/mailchimp-api.md` first. In short: PUT upsert with no tags in the body; PATCH archived contacts; never re-subscribe unsubscribed ones; tags only through the `/tags` endpoint, lowercase-hyphenated; clear the source, band and experiment tags, then apply source, `welcome-hold` (the newsletter tag only for a form with no follow-up series of its own), `diagnostic-taken` and the current band, so a retest restarts the Journey; standard bands Aligning, Proving, Scaling; result fields namespaced `{APPCODE}SCORE`/`{APPCODE}TIER`; log Mailchimp's error body; environment variables exactly `MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID`, `MAILCHIMP_DC`.
- **netlify.toml**: copy `assets/netlify.toml` (esbuild bundler, page cache header, analytics allowed in the Content Security Policy, Mailchimp absent from it).
- **Printable reports**: page numbers with `counter(page)` only.

## Step 4 - Check

Run the validator on every file, every time, including after a one-line change:

```bash
python3 scripts/validate_app.py --html index.html --sub netlify/functions/subscribe.js \
  --toml netlify.toml --zip appname-deploy-YYYY-MM-DD.zip
```

It runs the automated checks in `references/05-qa-rubric.md` that apply to the files given (`--sub` for functions that call Mailchimp, `--functions` for any others) and must report no P1 failures before a zip goes to Andrew. Then do the 9 manual checks (M1 to M9) by reading. Build the zip from an explicit file list (`references/netlify-deployment.md`).

**Mode C stops here:** send the findings report (template in the rubric) and wait for Andrew's go-ahead before changing his files.

## Step 5 - Deploy and test

- Default route: Andrew drags the checked zip into the site's Deploys page, guided step by step. Use the command line only if he already has it set up or asks for it. Don't deploy from Claude's own cloud workspace: those attempts fail with 403s.
- Confirm the deploy registered, then run the matching part of `references/test-protocol.md` (A diagnostic, B instant download, C email delivery), including a retest with the same email address.
- If a fix doesn't take effect, prove whether the function changed (deploy digests, `references/netlify-deployment.md`) before asking Andrew to re-check his upload. Two verified-correct uploads with an unchanged function means the Drop-site cache lock: rename the function (`references/failure-modes.md` F13).
- For anything that fails, work down the decision order in `references/failure-modes.md`.

## Step 6 - Brand QA, Gauntlet and hand-back

Run `gps-ai-brand-qa` Mode 1 on `index.html` (and any thank-you page) and clear every auto-fail.

**Gauntlet.** Before handing back a new build or a change (Modes A, B, D and F), run `gps-ai-gauntlet` on the files and any guide Andrew will follow, unless he says "no gauntlet" or this build is already inside a Gauntlet run. Its fresh reviewer re-runs the validator, clicks through a first visit, a return visit and a retake, and checks the Mailchimp code against this skill's rules. Mode C stays a review: it ends at the findings report as now. The live deploy stays Andrew's step, and the live test protocol still runs after it. The app is done when the validator shows no P1 failures, the manual checks pass, the test protocol passes on the live site and brand QA reads READY. Hand Andrew the live link, the environment variables he needs set, and one line on what was tested.

## Rules that must not be relaxed

Each came from a production failure; the full stories are in `references/production-incidents.md`.

- Audience ID only from `MAILCHIMP_LIST_ID`, never hard-coded or as a fallback (AP-1).
- Zips built from an explicit file list, never the whole folder (AP-2).
- `SECRETS_SCAN_OMIT_KEYS` fixes flagged key values without a file change (AP-3).
- GA4 and Clarity on every page, with the CSP to match (AP-4).
- No "Page X of Y" in printed reports (AP-5).
- A Drop-site function that won't update gets renamed, not re-uploaded again (AP-6).
- Shared audience: namespaced results, exclusive band tags, Required name fields off, error bodies logged (Knowledge Vault Audit).
- Email order: the app's own series, then the GPS-AI welcome, then the newsletter (Andrew, 18 Dec 2026). A form whose sign-ups have their own follow-up Journey adds `welcome-hold`, never `ai-business-newsletter`; the Journey and the welcome do the rest (`mailchimp-journey-builder` rule 11 and Reference 06 Section 3A). Set `HAS_SERIES` in the template; false only for a form with no series of its own.
- A non-subscribed contact who signs up is subscribed (Andrew, 18 Dec 2026). Mailchimp's "Non-subscribed" (API `transactional`) contacts are not subscribed by `status_if_new`, so without Step 1b they are tagged but the Journey can never email them, silently. PATCH them to subscribed, as for archived contacts, and return a warning if that fails (`references/mailchimp-api.md`, "Other behaviour"). Never for unsubscribed or cleaned contacts.
- An unsubscribed visitor is told the truth and Andrew hears about it (Andrew, 2 Dec 2026). When Mailchimp answers 400 "Member In Compliance State", or the PUT leaves the contact unsubscribed, the function returns a distinct result (for example `optedOut: true`) instead of a generic error, and the page shows the approved wording in `gps-ai-website-integrations` rule 10 (adapted: "...he'll email you your report/download himself") rather than "Something went wrong" or an "email on its way" success screen. The visitor's on-screen results still show. The details reach Andrew automatically (a flagged Netlify Forms entry with email notification on). No tags, no re-subscribe, and no newsletter sign-up offered as the way back in.

## Hand-offs

| Need | Skill |
|---|---|
| Pages, routes and the link to a diagnostic on a GPS-AI site | `gps-ai-public-site-builder` |
| Forms, Mailchimp tagging, Stripe and Zoom on a GPS-AI site | `gps-ai-website-integrations` |
| A lead magnet funnel, its copy and email sequence | `gps-ai-lead-magnet-builder` |
| Landing or gate copy, headlines and trust signals | `gps-ai-landing-page-copy-specialist` |
| Journey design, email copy, cloning and full Journey testing; a tag that is present but no email arrives | `mailchimp-journey-builder` |
| A standalone thank-you page or printable worksheet with no capture form | `gps-ai-prototype-builder` |
| Page tokens, components and analytics block | `gps-ai-html-design-system` |
| Interpreting client-engagement diagnostic results (not series lead magnet results, which stay in Mailchimp) | `gps-ai-diagnostic-analyser` |
| Walking Andrew through a deploy | `founder-guided-golive` |
| A larger app with stored data or sign-in | `gps-ai-app-prd-builder` first |
| Writing the process down for a VA | `sop-generator` |
| Independent review before hand-back | `gps-ai-gauntlet` |

## Reference files

Older skills cite this skill's numbered sections. Section 3 (question rules) is now Step 2; Sections 5 and 7 (delivery and deployment) are Steps 3 to 5 and `references/netlify-deployment.md`; Section 8 (Mailchimp) is `references/mailchimp-api.md`.


| File | Read when |
|---|---|
| `references/mailchimp-api.md` | Writing or fixing any function that talks to Mailchimp |
| `references/05-qa-rubric.md` | Every check and every Mode C review |
| `references/netlify-deployment.md` | Building a zip, deploying, proving a deploy changed |
| `references/test-protocol.md` | After every deploy |
| `references/failure-modes.md` | Anything not working on the live site |
| `references/email-delivery.md` | Mode G and F-B |
| `references/journey-config.md` | Checking the Journeys an app feeds, and the analytics pre-deploy list |
| `references/07-series-identity-register.md` | Any GPS-AI series app: codes, tags, prefixes, who owns which value |
| `references/production-incidents.md` | Before relaxing any rule above |
| `assets/subscribe-diagnostic.js`, `assets/netlify.toml` | Starting templates |
| `scripts/validate_app.py` | Every build and change |

## Skill record
- Version: 4.8 (19 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > netlify-diagnostic-app-builder
- Recent changes (last 3):
  - 4.8 (19 Dec 2026): intake names role briefing pages handed over by gps-ai-role-briefing-builder for deploy and capture forms (portfolio review, two-way hand-offs)
  - 4.7 (18 Dec 2026): email order rule: forms whose sign-ups have their own series add `welcome-hold` instead of the newsletter tag (template `HAS_SERIES`, Step 3; `references/mailchimp-api.md`, test protocol, Journey checklist, series register), matching mailchimp-journey-builder 3.9 rule 11 (Andrew, 18 Dec 2026)
  - 4.6 (18 Dec 2026): non-subscribed (transactional) contacts who sign up are PATCHed to subscribed, with a warning if that fails (new rule, `references/mailchimp-api.md`, template); short first names are left out of attempt A instead of blanking a saved FNAME; the template now returns `optedOut: true` for unsubscribed, cleaned, compliance-state and forgotten contacts, matching the 2 Dec rule (Andrew, 18 Dec 2026; Last Mile hub live test and Gauntlet, P26-070)
  - 4.5 (4 Nov 2026): no longer "the single owner of GPS-AI Netlify and Mailchimp code": keeps diagnostics, download gates and stand-alone capture forms (including a diagnostic a GPS-AI site links to); a GPS-AI site's own pages and wiring go to gps-ai-public-site-builder and gps-ai-website-integrations