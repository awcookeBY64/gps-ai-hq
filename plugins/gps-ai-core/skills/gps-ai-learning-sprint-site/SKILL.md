---
name: gps-ai-learning-sprint-site
description: "Runs the websites for one GPS-AI learning sprint cohort, calling the other website skills in order: facts, the public site and hub, webinar registration, enrolment and payment, go/no-go, invitations, hub content unit by unit, certificates, graduate read-only, close-out (with participant data removal) and carrying forward to the next cohort. Use for \"start the founding cohort sites\", \"set up the sites for cohort 2 of the AI Rollout Sprint\", \"kick off the next intake\", \"run the sprint sites\", \"close out the cohort\". For GPS-AI cohorts use this, not product-management:sprint-planning. Not for one page or feature (gps-ai-public-site-builder or gps-ai-member-hub-builder), changing a fact, \"where are we\" or \"what's next\" (gps-ai-website-project-page), event and offer sites or the templates (gps-ai-website-starter), teaching content (gps-ai-workshop-developer), handouts (gps-ai-document-style-system), decks (presentation-architect) or the launch webinar package (gps-ai-webinar-production-line)."
---

# GPS-AI Learning Sprint Site

A learning sprint cohort needs two websites (a public site for the launch webinar and enrolment, and an invite-only participant hub) and a dozen dated steps between "facts agreed" and "certificates issued". This skill is the run sheet: it says which step comes next and which skill does it, so nothing is missed and no step is done twice.

Scope: deliver what was asked at the scope asked; if a better approach exists, say so in a line and carry on.

Analogy for Andrew: this skill is the stage manager's cue sheet. It does not build the set or act the parts; it calls each crew in on time and ticks them off.

A **GPS-AI site** is any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates.

## How it works

1. **Find the cohort.** Its Notion page (Project Register > the sprint > "Websites: plan and facts") holds the plan, facts and materials; `gps-ai-website-project-page` sets it up or resumes it. If the request does not say which cohort, ask. "The next intake" is ambiguous until the founding cohort starts (it could mean February 2027 or cohort 2): ask.
2. **Read the run sheet** (`references/cohort-run-sheet.md`): ten stages, each with a "Done when" test, the skill that does it and the date it is due relative to the cohort start. Work out from today's date and the project page which stage the cohort is at.
3. **Call the skill for the next step**, one stage at a time. This skill never does the building itself; it hands over and checks the "Done when" test afterwards.
4. **Record** each finished stage on the project page (`gps-ai-website-project-page`; the run sheet maps its ten stages onto the page's seven) and tell Andrew in three to five lines: done, next, anything he must do or decide. On a first turn where nothing is done yet, say where the cohort stands and the first step instead.

Read `references/sprint-rules.md` before any stage that touches facts, pages, emails or the hub: it holds the rules that apply to every sprint cohort. Read `references/carry-forward.md` at close-out and when starting a cohort from an earlier one.

## Decisions Andrew makes (ask one at a time, with a recommendation)

1. **The cohort's name** (`references/sprint-rules.md`, cohort naming).
2. **The public site: carry on or start fresh.** Recommended: one public address per sprint, carried from cohort to cohort (partner links, QR codes and search results keep working). A hand-built site moves onto the public template once, at the same address, from cohort 2 (founding cohort notes), never while a cohort's enrolment is open or a cohort is running; earlier terms pages (for example `/enrol/terms/november-2026/`) and partners' `?ref=` links keep working at the same paths: `gps-ai-website-starter` builds it with its Workflow 1 into a new repository, then Andrew links the existing Netlify project to that repository (its step B3).
3. **The hub: new per cohort.** Recommended: a new hub (new repository, new `id`, a name not already in use) for every cohort, so graduates keep their own read-only hub and the new cohort starts clean. Andrew also gives the certificate's **three steps** (exactly three): asked here, once, and passed to `gps-ai-website-starter`, which then does not ask again.
4. **The dates**: webinar, enrolment opening and closing, start, charge day, cancel-by, unit starts, sessions, read-only and data removal dates. The certificate confirm-by date is worked out (one week after the last week ends), never asked for.
5. **Go/no-go** before enrolment opens and before the cohort starts: the decision stays with Andrew.

## Founding cohort notes (February 2027)

1. The November 2026 cohort did not run; February 2027 (Mon 15 February to Thu 25 March) is the founding cohort. November leftovers were paused, archived or reused on 9 and 10 November 2026.
2. **The founding cohort runs on the hand-built sites**: the public site `ai-rollout-sprint-site` (v2.5, live 10 Nov 2026, February dates and founding offer) and the older-pattern hub `ai-rollout-sprint-hub` (v2.3, live 10 Nov 2026). Its stages are done or changed only in a chat about that site, with Andrew's yes, following the site's own README (for the hub, `hub-week-pages` v1.1 from the GitHub skills vault). Stages 1 to 5 are done for it (enrolment opened 10 Nov 2026 and closes 11 Feb 2027); read Part 2 of its Notion page for the next stage and its dates.
3. **From cohort 2, the templates**: the public site moves onto the public template at the same address (decision 2), and the hub is a new template hub, its content carried over by `gps-ai-member-hub-builder` with the converter. A hub converted from the older pattern keeps its call pages; a new programme needs none (`references/carry-forward.md`).

## Rules

1. **The live sites of a running cohort are changed only through the skill that owns the change**, in a chat about that site, with Andrew's yes. This skill never pushes anything itself.
2. **Every fact lives in one file**: `site.json` for the public site, `programme.json` for the hub. A fact change goes through `gps-ai-website-project-page`'s ripple, which also covers emails, PDFs, partner packs and decks.
3. **Mailchimp tags start real emails**: each cohort's tag prefix is registered with `mailchimp-journey-builder` before the first sign-up, and tested with `+test` addresses only.
4. **Participant data stays in the hub, Stripe and Mailchimp**: never in chats, files or project docs. Report counts.
5. **Nothing is deleted without Andrew's yes**, including participant data at close-out.
6. **If a step fails twice, stop** and explain in plain words what happened, with options.
7. Andrew is not technical: one hands-on step at a time, exact clicks, what he should see. British English. Andrew is offline 24 December to 4 January each year: no stage is due then.

## Skill record

- Version: 1.1 (11 November 2026)
- Optimised for: Opus 5.5 (a ten-stage run sheet with judgement at each gate); Sonnet 5.5 can run a single stage
- Built from: the AI Rollout Sprint founding cohort preparation (Sept to Nov 2026) and the GPS-AI website skills set, Stages 1 to 3 (4 November 2026) and the Stage 4 wrap-up (11 November 2026)
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 4 wrap-up, 11 Nov 2026)
- Full history: Notion > Skills Register > gps-ai-learning-sprint-site
- Recent changes (last 3):
  - 1.1 (11 Nov 2026): founding cohort runs on the hand-built sites, templates from cohort 2; "kick off the next intake" trigger and product-management:sprint-planning guard; three certificate steps asked, confirm-by worked out; guest rule; date-free handouts and call pages on carry-forward; the founding status in the run sheet; when the public site may move onto the template; codes retired
  - 1.0 (4 Nov 2026): first version
