---
name: "session-audit"
description: "End-of-session audit that saves Andrew's decisions and preferences to the MEMORY.MD page in the Notion Co-Work Hub. Use when Andrew types /session-audit or says \"audit this session\", \"before we wrap\", \"end of session\" or \"what should we save\". Scans the conversation, proposes numbered entries, writes only the ones he approves, and passes any skill that went wrong to skill-optimiser. Not for saving work files (use gps-ai-filing-system), writing a handover or a prompt for the next chat (use gps-ai-parallel-work-and-handovers, alongside this skill when decisions also need saving) or reviewing a skill (use skill-optimiser)."
---

# Session Audit

Captures what should carry over from this session into future ones, and nothing else. Nothing is written until Andrew approves it, because MEMORY.MD is read at the start of every session and a wrong entry would mislead every session after it.

## Where it writes

The **MEMORY.MD** page at the root of the Notion Co-Work Hub, page ID `35c77be1-21fe-8055-99f1-ecbcf5f53b00`. This is the page Andrew's CLAUDE.MD tells every session to read. Session audit writes there only; Claude's built-in memory saves on its own and is not touched here.

The page's sections, and which ones this skill may change:

| Section | Session audit |
|---|---|
| Static Identity, GPS-AI Philosophy, Contact Constants, Standing Preferences, Tech Stack | Read only. If something in one of these looks out of date, say so in the proposal; Andrew changes it himself or asks for it separately |
| Active Context | Replace only the field or table row that changed this session |
| Decisions & Preferences (Accumulated) | Append |
| Important Constraints (sub-headings: Operations, Diagnostics, Proposals) | Append under the right sub-heading. The Evidence discipline block at the top of this section is read only: never append inside it |
| Session Log (table, newest row first) | Insert one row |

If Notion is not connected, or the page cannot be found, say so in one line, run Phases 1 and 2 anyway so nothing is lost, and keep the approved entries in the chat for the next session that has Notion.

## On trigger

Say `Session audit running - scanning this conversation.` and work through the three phases.

## What to capture

**Explicit signals** (propose all):
- Andrew said "remember this", "note that", "always", "never", "from now on".
- Andrew corrected Claude's output in a way that sets a standing rule.
- Andrew rejected an approach and named the one he wants.
- Andrew confirmed a decision ("yes, let's go with that").

**Inferred signals** (propose individually; each needs its own approval):
- A new client, project, engagement or deadline mentioned for the first time.
- A project's status changed (started, completed, paused, blocked).
- Clear satisfaction or dissatisfaction with an approach.
- A constraint that emerged from context but was never stated as a rule.

**Leave out:**
- Deliverables themselves (the email, report, post or skill output). Capture only decisions about them or corrections to them.
- Anything already on MEMORY.MD, or already written to it earlier in this session.
- One-off task instructions and transient details (today's meeting time, a one-time file path).
- The handover for the next chat: that is `gps-ai-parallel-work-and-handovers`, which writes it to the Claude Project. When Andrew asks for both at the end of a chat, do the audit and the handover as two separate jobs, the audit first, so the handover's "Decisions made" can leave out what is now on MEMORY.MD.

## Where each finding goes

| Finding | Section | How |
|---|---|---|
| Standing preference, or a correction that becomes a rule | Decisions & Preferences (Accumulated) | Append |
| Something that must not happen again | Important Constraints | Append under Operations (default), Diagnostics or Proposals |
| Project status change | Active Context | Replace that field only |
| New project, client or deadline | Active Context | Add to the relevant table |
| Session summary | Session Log | New row at the top |
| A skill produced wrong output that Andrew had to correct or redo | Not MEMORY.MD: see "Skill problems" below | Hand to skill-optimiser |

Do not create new sub-headings. If no sub-heading fits, default to Operations and flag it in the proposal. If a finding does not fit any section, show it to Andrew and ask rather than guess.

## Phase 1 - Scan

Read the whole conversation. For each finding, note the exact wording it will have on the page, whether it is explicit or inferred, and its section. Also note every moment a skill's output had to be corrected, rejected or redone: which skill, and what went wrong. Write nothing yet.

## Phase 2 - Propose

Fetch MEMORY.MD first, to drop anything already recorded and to show the current value of any Active Context field you propose to replace.

Present the findings numbered, grouped by section, worded exactly as they will appear:

```
SESSION AUDIT - PROPOSED ENTRIES

Decisions & Preferences (Accumulated)
[1] 9 October 2026 - Always use three ascending options in proposals, never two.  [EXPLICIT]
[2] 9 October 2026 - Use numbered steps, not bullet points, in proposal body sections.  [INFERRED - confirm?]

Important Constraints - Operations
[3] <exact entry text>  [EXPLICIT]

Active Context
[4] Current build priorities: add "<new item>" (list currently has 3 items)  [INFERRED - confirm?]

Session Log
[5] 9 Oct 2026 - Proposal format settled: three ascending options, numbered steps in body.  [AUTO]

Reply "approve all" (explicit and auto entries only), "approve 1,3,5", "skip 2", or edit any entry.
```

"Approve all" covers explicit and auto entries only. After it, ask about each inferred entry still unconfirmed, one at a time.

**Skill problems.** If any skill went wrong, add after the entries:

```
SKILLS THAT WENT WRONG THIS SESSION
- <skill-name>: <what went wrong, one line>
Options for each: fix it now with skill-optimiser (a review card for you to save), or add a "Fix skill" task to the planner for later.
```

A chat cannot edit a saved skill directly, so these never go to MEMORY.MD or into the skill itself. For "fix now", hand the problem to `skill-optimiser` Review mode as a Must fix finding. For "later", create a task in the Master Task Database (`collection://30577be1-21fe-8054-a81d-000baaed1342`) titled `Fix skill: <name> - <problem>`, with Priority 🔴 High, Bucket 🔥 Now, Source Claude chat, Category Build, Status Not Started, Due Date the coming Monday, linked to the Skills Library project (page `3f377be1-21fe-813d-86e3-c63c96b8687a`), unless an open task with that title already exists.

If nothing was found, say `Session audit complete - nothing new to save.` and stop.

If Andrew re-types the trigger while a proposal is waiting, show the pending proposal again and invite approval; it is not a request for a fresh scan.

## Phase 3 - Write

Write only the approved entries, with the Notion tools, as targeted inserts rather than a rewrite of the page:
- **Decisions & Preferences**: append below the last entry in the section, as `- DD Month YYYY - <entry>`.
- **Important Constraints**: append below the last entry under the chosen sub-heading (Operations, Diagnostics or Proposals), in the same format.
- **Active Context**: replace only the field or row approved; leave every other field as it is.
- **Session Log**: the log is a Notion table. Add a new table row directly after the header row (Date, Session Summary) with `Notion:notion-update-page` (`update_content`), matching the existing rows, not as pipe-markdown text. The summary covers decisions, preferences and direction, never deliverable content.

Never delete or reword an existing entry. Then fetch the page and confirm each entry is there, and report:

```
SESSION AUDIT COMPLETE - written to MEMORY.MD:
- [1] <entry exactly as written>
- [5] <entry exactly as written>
```

List every entry written, not a count.

## Skill record
- Version: 2.1 (11 November 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > session-audit
- Recent changes (last 3):
  - 2.1 (11 Nov 2026): not-for line and Leave-out line for handovers and next-chat prompts (gps-ai-parallel-work-and-handovers), so "before we wrap" does not take a handover request (website skills Stage 4 link check)
  - 2.0 (9 Oct 2026): writes to the Notion MEMORY.MD page (the old mounted-folder path no longer exists); skills that went wrong go to skill-optimiser or a "Fix skill" planner task instead of being written into the skill; not-for lines; dates match the page; Notion fallback; page checked after writing
  - 1.x (18 May 2026): last update before this review; written for the Co-Work Hub MEMORY.md