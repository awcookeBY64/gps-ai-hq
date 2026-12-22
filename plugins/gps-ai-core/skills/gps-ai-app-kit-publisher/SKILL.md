---
name: "gps-ai-app-kit-publisher"
description: "Turns a finished GPS-AI Claude app into a shareable Build Your App kit and keeps every kit current: the guide page, the reader prompt (from the app builder's master recipe), invented-data screenshots, disclaimer, booking button, a LinkedIn draft, the card and folder on the Apps hub at apps.gps-ai.com.au with its on, off or scheduled switch, preview-then-approve publishing and live check, and the quarterly check of every guide page. Use for \"turn this app into a guide page\", \"add this app to the Apps hub\", \"switch or schedule a guide page\", \"deploy the Apps site\", \"refresh the prompt\", \"is the guide page still current?\", the quarterly guide page check, or an AI tool release alert that affects an app kit. Not for building the app (gps-ai-artifact-app-builder), other articles (thought-leadership-writer), framework kits (gps-ai-framework-kit-builder), GPS-AI event or offer sites (gps-ai-website-starter), the main gps-ai.com.au site, or posting (linkedin-schedule-with-comment, after Andrew approves each post)."
---

# GPS-AI App Kit Publisher

Turns a built Claude app into something other people can read, trust and build for themselves, then keeps it current. A kit has five parts: the guide page, the reader prompt, invented-data screenshots, the disclaimer with its dated claims, and a card on the Apps hub. Analogy: the app is the dish; the kit is the recipe card, the photos and the "use by" date.

Deliver what was asked at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Never send, post or schedule anything: every email, post and message is a draft until Andrew approves that one.

**Method here, facts in the project.** Everything that changes as apps are added lives in the Claude Project "Claude Apps":

| Project doc | Holds | Updated by |
|---|---|---|
| `claude/APPS-REGISTER.md` | One line per app: status, version, links, next step | Every mode, one line at a time |
| `claude/APPS-HUB-SITE.md` | The live file list, the current `netlify.toml`, the deploy log and the site's standing decisions | Mode H after every deploy |
| `claude/APPS-SHARED-CLAIMS.md` | Claims every guide page relies on, each with source and date | Mode Q, and Mode U when a shared claim moves |
| `claude/<app>-app.md` (Kit section) and `claude/<app>-reader-prompts-v<N>.md` | Each kit's claims, posts, tracking name and card wording; its exact published prompts | Modes K and U |

How these work together, and their formats: `references/05-project-records.md`. Read the app's register line first, then its file's "Status and next". No app file yet? Read the old build record, claims record and post drafts, and create the app file at the chat's end (old files move only on Andrew's yes).

## Who this serves

- **Andrew** is the author and owns every decision. Plain English, one question at a time, recommended option first; share options and reasoning before building and wait for his approval. Hands-on steps one at a time: where to go, the exact button, what he should see.
- **The reader** is a busy director, accountant or owner, not technical, who asks first: do I need a special plan, will it cost extra, will IT allow it, how long will it take, and what could go wrong? The kit must answer these without inventing numbers.

## Modes

| Mode | When | Reference |
|---|---|---|
| **K - New kit** | A finished app exists, with its app file showing the live check and real runs | Steps below; references 01 and 02 |
| **U - Update one kit** | A tool release alert, a plan or connector change, a reader's question, or a finding from the quarterly check | Below |
| **H - Hub** | Add a card, switch a guide page on or off or schedule its go-live, change the home page, publish, roll back or fix apps.gps-ai.com.au (GitHub branch, Deploy Preview, Andrew's yes, merge) | `references/03-apps-hub.md` |
| **Q - Quarterly check** | The scheduled quarterly task, or "check all the guide pages" | `references/04-quarterly-check.md`; report only, changes nothing |

Say which mode you are in. Before changing the Apps site or a published page, claim the work on the Notion page P26-065 "Apps hub (apps.gps-ai.com.au)" (`gps-ai-parallel-work-and-handovers`); remove the claim when done, and replace the hub handover only if hub work is unfinished.

## Mode K - the steps

1. **Gate: is the app ready to describe?** The app file shows `gps-ai-gauntlet` run, Andrew's first live check passed, and three real runs on his own accounts or documents (or a named reader's run where he has no real material). If not, stop and say what is missing. The page states which in a line ("used three times on my own calendar"). Every "it works" on the page traces to the app file's Build and test.
2. **Plan the page from the reader's seat** before writing. Read `references/01-article-blueprint.md`. Show Andrew: the outline, the three outcomes the reader should leave with, the questions they will ask and where each is answered, one pre-mortem ("how could this page embarrass us?"), and any options. Wait for his approval.
3. **Screenshots on invented data only**, taken from the app's own Example data switch. Rules are in the blueprint. Real names, clients, emails, files or calendars never appear, not even blurred.
4. **Assemble the reader prompt** from the builder's master recipe by the steps in `references/02-reader-prompt-assembly.md`. Never retype the rules. Give it a version number and a "last checked" date, and save the exact text as `claude/<app>-reader-prompts-v<N>.md`.
5. **Build the page** with `gps-ai-html-design-system` tokens, the analytics block and the responsive block, and the page standards in the blueprint (title pattern, canonical and preview tags, privacy link, newsletter line). Use `andrew-voice` for Andrew's own words. Contact details, bio form, the booking event and its tracking name come from `gps-ai-contact-and-cta-standards` (register the slug `build-your-app-<app-name>` there once the bundle is approved); the default booking event for app pages is Getting the Most from AI. Never copy links or phone numbers from an old page.
6. **Check.** Run `gps-ai-brand-qa` (HTML mode); check dated claims with `gps-ai-content-verifier`, re-using rows from `claude/APPS-SHARED-CLAIMS.md` where they apply (re-check any older than 30 days). Then one independent reader-seat review, not a Gauntlet run: a fresh helper given the page, the prompt and the blueprint's section 5 questions, never your notes, reads as the reader, runs each copyable prompt once in a fresh chat with connectors on and clicks every link, booking link included. Fix what it finds.
7. **One bundle for one approval.** Publish the page as a private artifact; do not share. Draft, never post, a LinkedIn post (about 150 words, `linkedin-content-optimizer` for shape), a first comment with the page link, and a one-line newsletter mention. Show Andrew one bundle: the page and its hub card, the reader prompt, the posts, the tracking name and a go-live date (at least two weeks after the last post in the posting calendar, claimed first: `gps-ai-parallel-work-and-handovers`; a Claude default). Write the claims, posts, tracking name and card wording into the app file's Kit section, update the register line, and add one Notion Inbox task (Source = "Claude chat"; check for duplicates first): approve the kit bundle. His yes approves the drafts; each post still needs his yes before it is posted or scheduled.
8. **One pull request carries the page and its date** (Mode H, reference 03 sections 3 and 4): the page goes into the repository with its `apps.json` entry set to the approved go-live date (suggest the post's morning: page 5:00am Perth, post 5:30am), or `"off"` if no date is chosen yet. Never straight on. Andrew's yes on that pull request is the go-live approval; a later date change is a one-line switch pull request.

## Mode U - keeping one kit current

1. Re-check each claim in the app file's Kit section, and any shared claim it uses, against its source on the day (`gps-ai-content-verifier`; dated claims to `citation-currency-checker`).
2. Re-run both prompts in a fresh chat. If a question or rule changed, bump the prompt's major version; otherwise the minor version. When the master recipe has moved on, say what the page's prompt would gain and let Andrew choose whether to move it.
3. Update "last checked" on the page and the prompt, publish the artifact as a new version, deploy (Mode H), repeat the link check on the live address, update the app file's Kit section and the register line, and report what changed and what did not. If a change affects what the app itself does, hand it to `gps-ai-artifact-app-builder` Mode C.

## Hand-offs

| Need | Skill |
|---|---|
| Building or changing the app | `gps-ai-artifact-app-builder` |
| The master recipe the reader prompt copies | `gps-ai-artifact-app-builder` (`references/01-master-recipe.md`) |
| Tokens, analytics and responsive blocks | `gps-ai-html-design-system` |
| Contact details, bio, booking event, tracking names | `gps-ai-contact-and-cta-standards` |
| Andrew's voice | `andrew-voice` |
| Brand and voice check | `gps-ai-brand-qa` |
| Fact checks and dated claims | `gps-ai-content-verifier`, `citation-currency-checker` |
| Independent review of the app itself, before the kit | `gps-ai-gauntlet` |
| Claiming the Apps site and writing handovers | `gps-ai-parallel-work-and-handovers` |
| Driving Claude in Chrome for the site snapshot | `chrome-browser` |
| Posting or scheduling an approved LinkedIn post | `linkedin-schedule-with-comment` |

**Boundary rule:** do not modify any existing skill while running this one. Propose any change to Andrew as a separate step.

## Skill record
- Version: 2.1 (17 December 2026)
- Optimised for: Sonnet 5.5 for kits, updates and the quarterly check; Opus 5.5 when the kit covers client or governance claims
- Reviewed with: skill-optimiser v1.5 and one independent review (17 Dec 2026)
- Full history: Notion > Skills Register > gps-ai-app-kit-publisher
- Recent changes (last 3):
  - 2.1 (17 Dec 2026): post dates come from the posting calendar (App Work & Marketing Log), claimed first
  - 2.0 (17 Dec 2026): real-run gate stated on the page; one bundle approval; one pull request with the page and its date; kit records in the app file; a reader-seat review replaces the Gauntlet (apps process proposal, approved 17 Dec 2026)
  - 1.3 (16 Dec 2026): guide page switches and 5:00am Perth scheduled go-live (`apps.json`, build step into `dist/`, scheduled check with a build hook); new apps arrive switched off or scheduled
