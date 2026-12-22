# Notion field map (for Claude)

Use the exact names below. Copy option text (including emoji) from a fetch of the data source rather than typing it. If a query fails on a name, fetch the data source again and use the names it shows. The data source addresses are owned by `gps-ai-filing-system`; look them up there. As a fallback only: Master Task Database `collection://30577be1-21fe-8054-a81d-000baaed1342`, Project Register `collection://5f225c82-5ad0-431f-8640-0792d3544d39`.

## Master Task Database - how to write a task

| Field | What to set |
|---|---|
| Task Name | `Person (Organisation): what is owed or expected`. Short, no dates in the title. |
| Status | Not Started for something Andrew owes. Waiting for something someone else owes him. |
| Waiting on | Waiting tasks only: `Name, Organisation`. |
| Waiting since | Waiting tasks only: the date Andrew sent or asked. Never leave it empty; if unknown, ask, or use today and say so. |
| Due Date | The date promised or the next sensible touch. Empty when nothing was promised. |
| Bucket | 🔥 Now if due within 2 days, ⏭️ Next within the week, 🗓️ Later otherwise. Leave empty on Waiting tasks, as the existing ones do. |
| Priority | High for a client or a proposal out, Medium for a prospect in conversation, Low for the rest. |
| Source | Meeting, Email, Me or Claude chat, whichever is true. |
| Project | Link to the Project Register row. Always set when a row exists. |
| Category | Delivery for client work, Marketing for events and prospects, Admin for the sweep summary. |
| Type | Leave empty, as the existing follow-up tasks do. |
| Notes | One line of context and the date it was agreed. |

Never use Related Client.

Notion's helper columns (Item RAG, Flag and the Helper columns) are formulas and cannot be read in a query. Work from the raw dates.

## Project Register - what is read

| Field | Use |
|---|---|
| Project, Code | Find the row. Match on the code first, then the name. |
| Stream | 01 Clients, 02 Prospects, 03 Events-Speaking are swept. Others are ignored. |
| Pipeline stage | Stages 1 to 5 run from Lead to Lost. The sweep looks at 1 Lead, 2 Conversation and 3 Proposal sent. |
| Status | Only Active rows are swept. |
| Next key date, Key dates | The next dated event and the plain-text list. |
| Notes | Contacts and context. An email address appears here only if Andrew put it there. |

Written only with Andrew's agreement: Pipeline stage, Next key date, Key dates.

## Matching tasks to projects

A task's Project field returns links, not names, and the query tool cannot join it to the Register. Fetch the Register rows for Streams 01 to 03 first. Then page through open tasks (Status not Done, 100 rows at a time, using LIMIT and OFFSET) until a page returns fewer than 100 rows, and match each task's link to a Register row's URL. Never stop at the first page: a cut-off list would wrongly flag projects as having no next step.
