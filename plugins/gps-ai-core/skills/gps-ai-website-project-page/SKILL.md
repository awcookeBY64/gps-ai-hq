---
name: "gps-ai-website-project-page"
description: "Sets up and keeps the one Notion page for each GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub) or GPS-AI online tool: the plan, the facts register (Part 2, the readable mirror of the site's facts file) and the Materials list. Answers \"where are we\" and \"what's next\", and changes a fact everywhere it appears (the ripple: facts file, pages, emails, PDFs, partner packs, decks). Use for \"set up the project page\", \"where are we with the cohort 2 sites?\", \"give me a status update on the sprint site\", \"what's next for the sprint?\", \"change the cohort 2 start date to 1 February\", \"close out the page\". Not for building or changing pages, hubs or tools (gps-ai-website-starter, gps-ai-public-site-builder, gps-ai-member-hub-builder, gps-ai-website-integrations), running a sprint's stages (gps-ai-learning-sprint-site) or a course launch tracker (gps-ai-master-checklist). For a GPS-AI site's status use this, not operations:status-report."
---

# GPS-AI Website Project Page

Every GPS-AI website project has **one Notion page** that answers three questions at a glance: where are we, what is true, and what exists. Andrew looks at this page and nowhere else. Claude keeps it current as the work happens.

Analogy for Andrew: the page is the cockpit. Part 1 is the flight plan, Part 2 is the instrument panel, Part 3 is the cargo list. Change a reading on the panel and Claude adjusts everything that depends on it.

Proven on the AI Rollout Sprint (Oct 2026): Project Register > "AI Rollout Sprint (founding cohort)" > "Websites: plan and facts". Use it as the worked example.

A **GPS-AI site** is any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates. This skill keeps the page; other skills do the building:

| Work | Skill |
|---|---|
| A new site from a template | gps-ai-website-starter |
| Public pages and `site.json` | gps-ai-public-site-builder |
| The member hub and `programme.json` | gps-ai-member-hub-builder |
| Stripe, Mailchimp wiring, Zoom, forms, codes | gps-ai-website-integrations |
| Practice copy, test scripts, clean-up | gps-ai-website-testing |
| Publishing and the live check | gps-ai-website-publish-and-verify |
| A sprint cohort's run sheet | gps-ai-learning-sprint-site |
| Claiming work when several chats run at once; handovers | gps-ai-parallel-work-and-handovers |

## When to use

1. **New project:** Andrew starts any GPS-AI site, hub, diagnostic or landing page (not a rehearsal or throwaway site: see below). Set up the page before anything is built.
2. **Resuming:** "where are we", "what's next", a handover, or a new chat on an existing project. Read the page first, then act.
3. **A fact changes:** a date, time, price, code, link, name, version or person. Run the ripple (Workflow 3).
4. **Anything is built or edited** by any skill: update Part 1 ticks and Part 3 rows in the same turn.
5. **Cohort or project ends:** run the close-out.

Rehearsal (`zz-` prefix) and throwaway sites (built only to try something, never shown to real people) get no Notion page: their records stay in the Claude Project (Andrew, 6 Nov 2026). If Andrew asks for a page for one, remind him of that decision and offer a short Claude Project doc instead (facts, test results, clean-up list); make a page only if he still wants one.

## The page

Home: a page in the Co-Work Hub **Project Register** (collection://5f225c82-5ad0-431f-8640-0792d3544d39). If the project has no register entry, create one (Project, Code, Stream, Status Active, Types, Folder, Key dates, Next key date; leave ID blank for Andrew) and tell him. The website page is a sub-page called "Websites: plan and facts" (icon 🧭).

### Top callout (always first)

A blue callout with two lines: **Where we are** (current stage) and **Next step** (one action, with date), then the standing line: "To change a fact: edit it in Part 2, or tell Claude 'change [fact] to [new value]'. Claude updates the websites and every document that uses it, then ticks it off here." Update it every time the stage or next step changes.

### Being worked on now (second)

A yellow callout (icon 🚧) titled **Being worked on now**, one line explaining it ("Each chat adds a line before it changes anything here, and removes it when it finishes. Other chats keep clear of anything listed, or ask Andrew first."), then a table **Area | What | Started | Chat**, holding "Nothing right now" when empty. Rules for it are in gps-ai-parallel-work-and-handovers.

### Part 1: The plan (seven stages)

Each stage has a one-line "Done when" test and to-dos tagged **(You)**, **(Claude)** or **(Both)**, with dates where they matter. Finished stages become collapsed toggle headings marked ✅; open ones stay as plain headings marked 🟡 (part done), 🔵 (current) or ⚪ (not started). Keep step counts odd (3 or 5).

1. **Plan and facts.** Agree name, dates, times, prices, codes, partners and pages. Done when Part 2 is agreed.
2. **Build the public site.** Registration, tools, enrolment or sales page, terms. Done when every page works live.
3. **Connect the tools.** Mailchimp tags, Stripe, partner links and codes, form backups. Done when every sign-up lands with the right tags.
4. **Test.** Practice sign-up and payment end to end on the practice copy, then clean up (gps-ai-website-testing). Done when a test passes and is cleaned up.
5. **Go live and verify.** Publish, then check the live site matches the latest build and Part 2. Done when live equals built.
6. **Build the participant area** (hub, member pages, follow-up content). For projects with none, write "Not needed" and tick it.
7. **Run and maintain.** Changes during delivery, debrief, template fixes logged for next time.

For a learning sprint, gps-ai-learning-sprint-site's run sheet (`references/cohort-run-sheet.md` in that skill) has ten stages and a table showing which of these seven each one ticks.

### Part 2: The facts

A plain table: **Fact | Value | Last changed**. Only facts that can change and appear in more than one place: programme name, dates, session times and count, Zoom link and ID, enrolment close, prices (GST-inclusive), places, payment terms, refund terms, codes, commission, any named guest, live site addresses and versions, the repositories and where each facts file lives, practice copy addresses, Mailchimp audience and tag prefix, invoicing entity, project folder. Never record secret keys or passwords.

**The facts file is the master; Part 2 mirrors it.** On a GPS-AI site every changeable fact lives in one file: `src/site.json` for a public site, `programme.json` (top of the `source` branch) for a hub. After every publish, refresh Part 2 from the facts file so the two match. Andrew still changes a fact by telling Claude or editing Part 2; Claude carries it into the facts file through the ripple. Facts that live only outside the repository (refund terms in a partner pack, say) are recorded in Part 2 alone. On an older hand-built site with no facts file (for example `ai-rollout-sprint-site`), Part 2 stays the master. The older AI Rollout Sprint hub (`ai-rollout-sprint-hub`) does have one, `sprint/sprint.json` on its `source` branch, and it is treated as the facts file in the same way (Andrew, 11 Nov 2026); its live version and date come from its `version.txt`. If Part 2 and a facts file disagree in a way Andrew has not just asked for, stop and ask Andrew which is right before changing either.

### Part 3: Materials

A heading, one explanatory line, then a Notion database called **Materials** (one row per material; pair Word and PDF of the same thing in one row). Create it with:

```
CREATE TABLE ("Material" TITLE, "Status" SELECT('Done':green, 'In progress':yellow, 'To do':red, 'Suggested':purple), "Week" SELECT('Pre-sprint':gray, 'Week 1':blue, 'Week 2':blue, 'Week 3':orange, 'Week 4':orange, 'Week 5':green, 'Week 6':green, 'Post-sprint':gray, 'Whole sprint':brown), "Stage" SELECT('Launch':gray, 'Align':blue, 'Prove':orange, 'Scale':green, 'Whole sprint':brown), "Type" SELECT('Web page':blue, 'Tool':purple, 'Deck':orange, 'Handout':green, 'Facilitator guide':yellow, 'Pack':brown, 'Email':pink, 'Graphic':red, 'Video':gray, 'Internal doc':default), "Audience" SELECT('Prospects':blue, 'Participants':green, 'Partners':orange, 'Facilitators':yellow, 'Internal':gray), "Version" RICH_TEXT, "Last changed" DATE, "Formats" MULTI_SELECT('Web':blue, 'PDF':red, 'Word':blue, 'PowerPoint':orange, 'Excel':green, 'Image':purple, 'Email':pink, 'Video':gray), "Lives in" RICH_TEXT, "Used in" MULTI_SELECT('Public site':blue, 'Hub':green, 'Mailchimp':pink, 'Partner packs':orange, 'Live session':yellow, 'Internal':gray), "Notes" RICH_TEXT)
```

**The Week and Stage options follow the site type.** The statement above is the sprint version. Change the options before creating the table:

| Site type | Week options | Stage options |
|---|---|---|
| Learning sprint | Pre-sprint, one per unit in `programme.json` (named with its unit label, "Week" by default), Post-sprint, Whole sprint | Launch, Align, Prove, Scale, Whole sprint |
| Event or webinar | Before, On the day, After, Whole event | Launch, Delivery, Follow-up, Whole event |
| Offer or members' area | The offer's own phases, agreed with Andrew | The offer's own phases, agreed with Andrew |

These are the defaults (agreed by Andrew, 4 Nov 2026). If a project needs different groupings (a two-day event, say), propose them when setting up the page and use them once Andrew says yes. Options can also be added to an existing Materials database later; rename or remove one only with his yes, since rows already use it.

Views (rename the default view rather than leaving "Default view"):
- **By stage:** GROUP BY "Stage"
- **By week:** GROUP BY "Week"
- **By type:** GROUP BY "Type"
- **Outstanding:** FILTER "Status" IN ("To do", "In progress"); GROUP BY "Status"
- **Suggested:** FILTER "Status" = "Suggested"
- **Everything:** SORT BY "Week", "Material"

The API cannot make the database inline, so also add a linked view on the page itself (create-view with parent_page_id, show_data_source_title false) named **What's outstanding**, filtered to To do and In progress. That puts open items in front of Andrew without a click.

**"Used in" is the change map.** It lists everywhere a material appears. **"Suggested"** rows hold Claude's recommendations: what, why (one sentence on the benefit) and where it would go. Andrew moves them to To do or deletes them.

## Workflow 1: Set up a new page

1. Find or create the Project Register entry; create the sub-page with the two callouts and Parts 1 and 2 from what is already agreed. Unknown facts go in as "To confirm". gps-ai-website-starter fills the facts file from Part 2, so set the page up first.
2. Scan for materials: request access to the project folder (`mcp__remote-devices__device_request_folder_access`, read only), list current files skipping Superseded, _zips, node_modules and `.~lock` files, and list the live site and hub pages. Add one row per material with version and file date.
3. Compare promises against materials: read the public pages and emails for anything promised (certificates, reminders, Health Checks, case studies, recordings) and add a To do row for each promise with no material. Add 3 or 5 Suggested rows. Then tell Andrew the counts and the most important gaps, in five bullets or fewer.

Create rows in batches of about 35 with allow_async false; large async batches can fail with a 503.

## Workflow 2: Resume, "where are we" and "what's next"

1. Read the page (callout, Being worked on now, open stages, What's outstanding) before anything else. Check the newest project docs, the GitHub repositories and file times for work other sessions did since the page was last edited, and reconcile the page first (if Part 2 and a facts file disagree, ask Andrew: Part 2 section above).
2. **For a learning sprint**, also read gps-ai-learning-sprint-site's `references/cohort-run-sheet.md`: work out from today's date and the page which of its ten stages the cohort is at, checking that earlier stages are recorded as done. A cohort on hand-built sites (the February 2027 founding cohort, until its close-out) follows the run sheet's founding line and each site's own README, not the template tests.
3. Answer in three to five lines: where we are, the next one or two steps with due dates and the skill that does each, and anything waiting on Andrew. Never re-ask Andrew for something the page already holds.

Before changing anything, claim the area (gps-ai-parallel-work-and-handovers).

## Workflow 3: Change a fact (the ripple)

1. **Find every use.** Filter Materials by "Used in" and Notes. Search the GitHub repositories for the old value: on a template site it should appear only in the facts file (the copy scan proves it); on an older hand-built site search every branch and file (the AI Rollout Sprint hub keeps `sprint/sprint.json` on its `source` branch). Search the project folder in every format (unzip and grep the XML of .docx and .pptx, grep .html, .json, .md) and Mailchimp drafts via Chrome. Include near variants ("12 noon", "12:00", "midday") and values worked out from the fact (a weekday, a charge date).
2. **Show one list, get one yes.** Send Andrew a short list: each place, old value, new value, and anything needing his judgement. One approval covers the batch. Note any place another chat has claimed: those wait or need Andrew's say-so.
3. **Make the changes.** Website facts: the facts file is edited by the skill that owns it (gps-ai-public-site-builder for `site.json`, gps-ai-member-hub-builder for `programme.json`), with its tests; never type the fact into a page. On an older hand-built site, change every file found in step 1 in GitHub, in a chat about that site, with Andrew's yes (the older hub: `sprint/sprint.json` on `source`, following `gps-ai-member-hub-builder` step 4). Documents: save each edited file as the next version and move the old one to the folder's Superseded subfolder (never delete); check file times first in case Andrew or another session has it open.
4. **Publish.** Websites: gps-ai-website-publish-and-verify (practice copy first for anything people will see, then live, then the live check). Update Mailchimp drafts and scheduled emails.
5. **Prove it.** Search again for the old value: zero hits. Check the live pages. Then update Part 2 (value and Last changed), the affected Materials rows (version, date), and tick the step in Part 1.

## Workflow 4: After any build or edit

In the same turn: tick the Part 1 step, update or add the Materials row (status, version, date, lives in, used in), refresh Part 2 from the facts file after a publish (a disagreement the publish did not cause: ask Andrew first), and refresh the callout if the stage or next step changed. A build is not finished until the page says so (rehearsal and throwaway sites: record it in the Claude Project instead).

## Workflow 5: Close out and carry forward

At the end of delivery (stage 10 of a sprint's run sheet): mark the register entry Completed, add a short "What we'd change" list from the debrief, and duplicate the page as the starting template for the next cohort with facts reset to "To confirm" and statuses reset to To do. Fixes that would help every site go to the template's HARVEST list through gps-ai-website-starter.

## Rules

- **One tracker only.** The page replaces spreadsheets and handover checklists for status. If an old tracker exists, suggest retiring it.
- Andrew is not technical: plain words, analogies where useful, one hands-on step at a time with what he should see.
- Confirm before overwriting or deleting anything; old versions go to Superseded.
- Never ask for, type or store secret keys or passwords.
- British English; odd-numbered lists; no em or en dashes on the page; GPS-AI on first mention as "GPS-AI (Growth & Profit Solutions AI)" in anything client-facing.
- Respect standing project decisions recorded in memory or the page. Andrew is the only facilitator shown; a guest is named only with his yes, and only as a guest.
- If Notion is unreachable, do the work, then update the page as soon as it is back, and say so.

## Skill record

- Version: 2.2 (11 November 2026)
- Optimised for: Opus 5.5 and Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 4 wrap-up, 11 Nov 2026)
- Full history: Notion > Skills Register > gps-ai-website-project-page
- Recent changes (last 3):
  - 2.2 (11 Nov 2026): the older AI Rollout Sprint hub's `sprint/sprint.json` is its facts file (master, Part 2 mirrors it); if Part 2 and a facts file disagree, ask Andrew before changing either
  - 2.1 (11 Nov 2026): guard against operations:status-report and a status-update trigger; rehearsal and throwaway sites get no Notion page (6 Nov decision), with what to offer instead; a cohort on hand-built sites follows the run sheet's founding line; standing facilitator and guest rule; full tool name for folder access
  - 2.0 (4 Nov 2026): narrowed to the page, status and the ripple (building moves to the new website skills); "what's next" reads the sprint run sheet; Part 2 mirrors the facts file; Materials options follow the site type; the ripple edits the facts file through its owning skill