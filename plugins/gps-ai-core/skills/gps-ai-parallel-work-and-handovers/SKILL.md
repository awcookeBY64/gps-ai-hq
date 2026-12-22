---
name: "gps-ai-parallel-work-and-handovers"
description: "Stops parallel chats on one GPS-AI project clashing: claims the area a chat will change on the project's Notion board (\"Being worked on now\") and writes short handovers with a paste-ready prompt for the next chat. Load it alongside the skill doing the work, never instead of it. Use at the start and end of any chat that changes a GPS-AI project's websites, site templates, files, Mailchimp or Stripe while other chats may be working on the same project, whenever Andrew asks for a handover or a prompt for a new chat, and when he types /handover. For the Claude Apps project: claims only for the hub site, register and posting calendar; two app chats at most; app chats end with the app file's \"Status and next\", not a handover. Not for AI Workforce Planner handovers (awp-repo-restore), saving a session's decisions to memory (session-audit), or naming, versioning and saving work files (gps-ai-filing-system)."
---

# GPS-AI Parallel Work and Handovers

Andrew often runs several chats on one project at once, each on a different part. That is fine as long as no two chats change the same thing at the same time, and each chat leaves a short, clear trail for the next.

Analogy for Andrew: a shared workshop with a whiteboard by the door. Before you pick up a tool, write your name next to the bench you are using; rub it off when you leave. Anyone arriving checks the board first.

The whiteboard is the **"Being worked on now"** box near the top of the project's Notion page. For website projects that page is "Websites: plan and facts" (see gps-ai-website-project-page); for every other project it is the project's own page in the Notion Project Register (data source `collection://5f225c82-5ad0-431f-8640-0792d3544d39`, found by its P-number). If a project page has no "Being worked on now" box, add one under the callout.

Some things have no Notion page of their own: rehearsal (`zz-` prefix) and throwaway sites, whose records stay in the Claude Project (Andrew, 6 Nov 2026), and the site templates (their record is the README and `HARVEST.md`). Claim a rehearsal or throwaway site on the board of the project the work is for, asking Andrew if none fits. Claim a template always on the AI Rollout Sprint's "Websites: plan and facts" page (Andrew, 11 Nov 2026), so two chats cannot claim one template on different boards. Name the thing in the Area (`Public site: zz-test-workshop`, `Template: hub`). Only the claim row goes on that board; the work's own record goes in a Claude Project doc, never in that page's Part 2, Materials or callout.

## The areas a chat can claim

Claim the smallest area that covers what the chat will change, for example:
- **Public site** (its GitHub repository, including the practice copy)
- **Hub** (its repository: main, preview and source branches, and its facts file: `programme.json` on a template hub, `sprint/sprint.json` on the older hub, `ai-rollout-sprint-hub`)
- **Template: public** or **Template: hub** (the template repository, when folding fixes in)
- **Mailchimp: <campaigns, journeys or tags>**
- **Stripe** (settings, customers, charging)
- **Folder: <subfolder>** on Andrew's computer (for example `Week 2`, `02_Drafts and 04_Delivered`)
- **Notion: Materials rows for <what>** (only for large rewrites; small edits need no claim)

Reading never needs a claim. Work that changes nothing in the project (for example writing skills) needs no claim.

## The Claude Apps project (Andrew, 17 December 2026)

Apps work (P26-065, P26-066) uses lighter rules:

1. **Three claimed areas**, all in the "Being worked on now" box on Notion P26-065 "Apps hub (apps.gps-ai.com.au)": **Hub site** (the `gps-ai-apps` repository and its Netlify project), **Register** (`claude/APPS-REGISTER.md`) and **Posting calendar** (the LinkedIn post and Newsletter line rows of the App Work & Marketing Log under P26-066, with their Date and State). Any chat that edits one claims it first, app chats included. An app's own file and artifact need no claim.
2. **Two app chats at most**, each on a different app. At an app chat's start, ask Andrew in one line whether two are already open; if so, which to pause.
3. **App chats write no handover.** They end by rewriting the app file's "Status and next" with a paste-ready prompt (`gps-ai-artifact-app-builder`, Step 7). For `/handover` in an app chat, do that, reply with its prompt, and skip steps 5 and 6 unless the chat holds a claim.
4. **Handovers only for hub site, register or posting-calendar work, or paused work:** one per area (`claude/HANDOVER-apps-hub-site.md`, `-register.md`, `-posting-calendar.md`), rewritten each time, never added to.
5. **Older handovers** move, with Andrew's yes, to the laptop folder `P26-065\99_Archive`, out of the project.

## Workflow 1: Start of a chat (before changing anything)

1. **Read the board.** Open the project page, read the callout and the "Being worked on now" table.
2. **Check for a clash.** If another chat holds an area this chat needs, do not touch it. Tell Andrew in one line which chat holds it and ask: wait, work on something else, or take it over. A claim older than 24 hours with no sign of recent changes is probably stale: still ask Andrew before taking it over. A claim marked PAUSED with a handover named is there to be taken over by the chat that handover's prompt started.
3. **Check what changed since the last handover.** Newest project docs; GitHub (fetch every branch you will touch, read `/version.txt` on the live site); file times in any folder you will edit; recent Mailchimp edit times if relevant. Reconcile the project page if it is behind.
4. **Write the claim.** Add one row: Area, What (a few words), Started (date and time AWST), Chat (a short label, for example "Week 2 pages chat"). Replace the "Nothing right now" row if it is there.

## Workflow 2: While working

- **Stay inside the claim.** If the job grows into another area, check the board and claim that area too before touching it. Never touch an area another chat holds without Andrew's yes.
- **Websites:** always fetch before editing and before pushing; never force-push. If a push is refused because someone else pushed, fetch, merge, rerun tests and checks, then push. Only the chat that holds a site's claim uses its `preview` branch.
- **Files on Andrew's computer:** check the file's modified time just before overwriting. If a staged file is marked as open in another app, or a `.~lock` file sits beside it, ask Andrew to close it first or save under the next version. Save new versions rather than overwrite; old ones go to Superseded.
- **Mailchimp:** check a campaign's last-edited time before changing it; never edit a campaign or journey another chat has claimed.

## Workflow 3: End of a chat (or when stopping part-way)

1. **Update the project page:** ticks, Materials rows, Part 2 facts, work log, callout (where we are, next step). For website projects see gps-ai-website-project-page. For a template, rehearsal or throwaway site claimed on another project's board, record the work in the Claude Project instead and leave that page's facts alone.
2. **Write the handover** (Workflow 4) if work is unfinished or another chat will continue it (Claude Apps work: see its rules above).
3. **Remove the claim.** Delete this chat's row; if the table is then empty, put back "Nothing right now". If the chat must stop with work half-done, leave the row and change What to "PAUSED: <state>, see <handover doc>".

Tell Andrew in two lines at most: what is done, and what the next chat should do.

## Workflow 4: The short handover

The Notion page and GitHub now hold the plan, the facts, the materials and the code. A handover holds **only what they do not**. One page at most.

Save as a project doc `claude/HANDOVER-<project>-<topic>-<YYYY-MM-DD>.md` with five parts. A chat that cannot reach the Claude Project (for example Claude Code on Andrew's laptop) saves it with the same name in the project folder's `02_Drafts/_Handovers/` (Andrew, 16 Nov 2026), says so in the work log, and Andrew adds it to the Claude Project; never loose in `02_Drafts/`:

1. **Done in this chat:** three to five lines, with versions, commits and links to anything made (artifacts, files and where they are saved).
2. **Next:** the next step and who does it (You, Claude or Both), with dates.
3. **Decisions made:** only those not yet on the Notion page or in memory.
4. **Watch-outs:** traps found (for example "Netlify packs extra files on main into the functions").
5. **Paste-ready prompt** for the next chat, in a code block, using the template below.

If it replaces an earlier handover on the same topic, say so in its first line ("Replaces HANDOVER-...-2026-10-24"). Never delete old project docs without Andrew's say-so.

If the next chat needs a working file that lives only in this workspace (a build script, say), save it to the Claude Project and name it in the handover: the next chat starts with an empty workspace.

Prompt template (adapt the job lines; keep the first three steps as they are):

```
<One line: the job, and the deadline>

Before you start, in this order:
1. Read claude/HANDOVER-<project>-<topic>-<date>.md (Claude Apps: the app file's "Status and next" or claude/HANDOVER-apps-<area>.md), then any project docs newer than it.
2. Open the Notion project page for <project> (for website projects, use gps-ai-website-project-page, Workflow 2, and its "Websites: plan and facts" page). Check the "Being worked on now" box and claim <area> before changing anything (gps-ai-parallel-work-and-handovers).
3. Tell me in three lines: where we are, what has changed, and your plan.

The job:
- <three to five lines>

How I want it done:
- <draft first and wait for approval / build / test on the practice copy / publish and verify, as relevant>

Not in this chat: <what belongs to another chat>.

Standing rules: plain English, British spelling, odd-numbered lists, one question at a time.
```

If the next chat's job changes nothing in the project (for example writing skills), replace the last sentence of step 2 with: `Check the "Being worked on now" box; this job changes nothing in the project, so it needs no claim (gps-ai-parallel-work-and-handovers).`

## Command: /handover <project ID> [topic]

When Andrew types `/handover`, do the whole end-of-chat routine in one go, without asking him for each part.
- `<project ID>` is the P-number, for example `P26-040`. If he leaves it out, use the project this chat has been working on; ask only if that is unclear.
- `[topic]` is optional, for example `Phase-3b-Audience-Test`. If he leaves it out, name it after the next step.

Steps, in this order:

1. **Find the project** in the Notion Project Register by its P-number: its page, Claude Project and folder on Andrew's computer. For a template, rehearsal or throwaway site, use the project whose board holds the claim.
2. **Update the project page** (Workflow 3, step 1): the callout (where we are, next step), a dated work log line, and decisions not yet recorded.
3. **Save working files the next chat needs** to the Claude Project (Workflow 4).
4. **Write the handover** (Workflow 4), saved as `claude/HANDOVER-<ID>-<topic>-<YYYY-MM-DD>.md` (or in `02_Drafts/_Handovers/`, as Workflow 4 says; Claude Apps: item 3 or 4 above).
5. **Set the claim.** Work unfinished: change this chat's row to "PAUSED: <state>, see <handover path>". Work finished: remove the row (Workflow 3, step 3).
6. **Add a note to the brief.** If this chat can reach Andrew's computer, add one dated line to the project's `00_BRIEF.md` notes naming the handover. If not, tell Andrew the line to add.
7. **Reply** in two lines (what is done, what the next chat does), then the paste-ready prompt in its own code block so he can copy it straight into a new chat.

If a step fails, finish the others and tell Andrew in one line which step is left undone.

## Rules

- A claim is not a lock Andrew must manage: Claude writes and removes it; Andrew only decides clashes.
- Keep claims and handovers free of participant names and personal details.
- When editing the Notion "Being worked on now" table, match a short, unique piece of the row's text: Notion may store underscores and other symbols escaped, so a whole-row match can fail.
- Plain English, British spelling.

## Skill record

- Version: 2.0 (17 December 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for /handover runs
- Reviewed with: skill-optimiser v1.5 and one independent review (17 Dec 2026)
- Full history: Notion > Skills Register > gps-ai-parallel-work-and-handovers
- Recent changes (last 3):
  - 2.0 (17 Dec 2026): Claude Apps rules: three claimed areas, all on P26-065; two app chats at most; "Status and next" instead of app handovers; one handover per area, older ones archived (apps process proposal, approved 17 Dec 2026)
  - 1.3 (16 Nov 2026): handovers saved in `02_Drafts/_Handovers/` when the Claude Project can't be reached
  - 1.2 (11 Nov 2026): description and not-for lines; rehearsal, throwaway and template work claimed on fixed boards, with their records in the Claude Project; Template area; prompt step 2 for jobs that change nothing
