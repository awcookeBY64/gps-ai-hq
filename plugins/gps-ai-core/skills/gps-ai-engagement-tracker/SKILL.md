---
name: "gps-ai-engagement-tracker"
description: "Keeps GPS-AI client, prospect and event follow-through from slipping: logs agreed next steps as Notion tasks, runs a Monday sweep for stale waits, overdue items and prospects with no next step, answers where are we with a client or prospect, and drafts nudges as Gmail drafts, never sent. Use when Andrew says chase up, who am I waiting on, who haven't I followed up, what is going stale, weekly follow-up sweep, log these client next steps, or remind me to follow up with a client. For GPS-AI clients and prospects use this, not small-business:crm-autopilot, sales:deal-signals, sales:daily-briefing, operations:status-report or productivity:task-management. Not for the proposal or its Day 1, 3, 7, 14, 21 emails (proposal-generator), writing up a meeting (meeting-intelligence), marketing email sequences (email-sequence-builder) or project folders (gps-ai-filing-system)."
---

# GPS-AI Engagement Tracker

Think of a good receptionist's follow-up book: it records who owes whom what, notices when a reply has gone quiet, and puts the right nudge in front of you. This skill does that for GPS-AI clients, prospects and events, using the Notion records Andrew already keeps. It holds no list of its own.

## Where the facts live

- **Project Register** (stage, key dates, notes) and **Master Task Database** (what is owed, who is waiting). The exact fields and how to write them are in `references/notion-field-map.md`, which is written for Claude.
- The older Client & Prospect Pipeline database is not used. Tasks link to a Project, never to Related Client.
- Notion addresses and tool names are owned by `gps-ai-filing-system`. Contact details and the booking link come from `gps-ai-contact-and-cta-standards`. House voice comes from `gps-ai-brand-qa`. Do not retype any of them here.

## Pick a mode

| Andrew says | Mode |
|---|---|
| "log these next steps", "I'm waiting on", "remind me to follow up with" a client, prospect or event contact | 1 Log |
| "weekly sweep", "what is going stale", "who haven't I followed up", or the Monday scheduled run | 2 Sweep |
| "where are we with" a client or prospect, "what do I owe them" | 3 Status |
| "draft a nudge to", "chase up" | 4 Nudge |

If it is not clear, ask one short question. A plain reminder with no client, prospect or event in it is an ordinary task: add it to the Master Task Database as one line and stop.

When a meeting write-up is being produced, `meeting-intelligence` leads and hands the commitments here to be logged. Do not write the post-meeting pack from this skill.

## Mode 1 - Log

1. Gather the commitments from the conversation, the meeting pack or the text Andrew pastes. Read it all before asking anything.
2. Split each one into **mine** (Andrew owes it) or **theirs** (Andrew is waiting on someone).
3. Find the Project Register row for each. If none exists, say so and point to `/new-project` in `gps-ai-filing-system`; log the task without a project and flag it.
4. Show a short table: task, mine or theirs, due date, project. Write to Notion once Andrew says yes.
5. If an open task with the same title exists, do not create a second one. Add one dated line to its Notes if there is news, and leave its Due Date, Status and Priority alone.
6. For a proposal that has just gone out, log five tasks named `Name (Organisation): proposal follow-up Day 1`, then Day 3, 7, 14 and 21, with due dates counted from the send date. The wording of each touch belongs to `proposal-generator` Phase 4.
7. Propose a Pipeline stage or Next key date change when the news implies one (for example, proposal sent). Change it only when Andrew agrees.

## Mode 2 - Sweep

Runs on request or from the Monday scheduled task. When it runs on a schedule nobody is watching: do not stop to ask, never delete, never mark anything Done, never send. Anything that would need an approval is left undone and listed in the summary.

1. Build the lists in `references/sweep-and-drafts.md`: stale waits (7 days or more), overdue items, prospects with no next step, and events to close out.
2. For each flagged item, check Gmail if it is connected. Record the last contact date only, and note "reply received" when the newest message is from them and later than Andrew's request. Do not summarise private email.
3. Draft up to five nudges (Mode 4) for stale waits with no reply, longest wait first, skipping anyone who already has a draft.
4. Add or update the one summary task described in `references/sweep-and-drafts.md`.
5. Finish with a short message: the counts, the top three items, how many drafts are waiting.

If Notion is unreachable, say so plainly and stop. If Gmail is unreachable, finish without dates or drafts and say that in the summary.

## Mode 3 - Status

Answer "where are we with X" in five lines or fewer: stage, last contact (from Gmail, if connected), what Andrew owes, what they owe, and the next date. End with one suggested move and offer a nudge. If the name matches more than one Project Register row, list the matches and ask which.

## Mode 4 - Nudge

Draft from the real situation: what was agreed, the date it was agreed, what is outstanding. The shape and rules are in `references/sweep-and-drafts.md`. Save it as a Gmail draft for Andrew to review and send. If Gmail is not connected, give him the text to paste. Nothing is ever sent for him.

## Rules

- Never invent a contact address, date, quote or detail of a conversation. Say what is missing.
- Never change a task to Done, change a Pipeline stage or delete anything unless Andrew says so in this conversation.
- Dates are Australian and in Perth time, written as 6 Oct 2026. Fees and proposal content are not this skill's business.
- Anything longer than a short nudge, or going to a group, goes through `gps-ai-brand-qa` before Andrew sends it.

## Hand-offs

| Need | Skill |
|---|---|
| Write the proposal or its follow-up touches | `proposal-generator` |
| Write up a meeting or prepare for one | `meeting-intelligence` (Mode 4, Mode 1) |
| Thank-you, recording and survey after a workshop | `gps-ai-workshop-developer` |
| Nurture sequence of three or more emails | `email-sequence-builder` |
| New project or folder | `gps-ai-filing-system` |
| Contact details and booking link | `gps-ai-contact-and-cta-standards` |
| Check a client-facing message | `gps-ai-brand-qa` |

## Skill record
- Version: 1.0 (12 October 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v2.0
- Full history: Notion > Skills Register > gps-ai-engagement-tracker
- Last 3 changes:
  - 1.0 (12 Oct 2026): created; log, Monday sweep, status and nudge modes built on the Project Register and Master Task Database; Gmail drafts only, never sent; one independent review applied
