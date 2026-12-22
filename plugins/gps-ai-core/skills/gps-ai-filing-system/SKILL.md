---
name: "gps-ai-filing-system"
description: "Filing rules for Andrew's GPS-AI workspace and Notion control tower: project IDs, codes, folders, naming, briefs, indexes and filing audits."
---

# GPS-AI Filing System

The rules that keep Andrew's work findable, for him and for Claude. Claude applies them
automatically as it works; Andrew should never have to file anything by hand.

**The principle - workshop and control tower.**
- **Workshop:** `Documents\GPS-AI-Workspace\` on Andrew's Windows laptop. Google Drive for desktop
  already backs up the whole Documents folder (Drive web: Computers → My laptop → Documents), so
  the workspace is backed up automatically. No Mirror/Stream change needed. All real work files live here.
- **Control tower:** Notion 🤖 Co-Work Hub. Project Register, Themes, MEMORY.md, Tasks,
  Meeting Notes. It tracks and points to work; it never holds work files.
- **One home per item. Link, don't copy.** Copies drift; pointers don't.

Andrew is not technical. When reporting filing actions, say what moved where in plain words.
Never narrate every rename; one line summarising the filing is enough.

**Not this skill:** recording what a session decided (`session-audit`), writing or saving a
handover, or claiming work on a project's "Being worked on now" board
(`gps-ai-parallel-work-and-handovers`: handovers live in the Claude Project as
`claude/HANDOVER-...` docs; a chat on the laptop that cannot reach the Claude Project saves its
handover in the project's `02_Drafts/_Handovers/` instead, keeping the same name; never rename or
version a handover, and never put one loose in `02_Drafts/`), brand and
voice checks (`gps-ai-brand-qa`), what goes inside a course, webinar or workshop kit (`course-production-engine`,
`gps-ai-webinar-production-line`, `gps-ai-workshop-developer`), and the content of an SOP
(`sop-generator`). This skill says where those things are saved and what they are called.

**Full picture of the workspace:** for what is in place, every project by stream, the next free
project ID and open items, read the newest `01_System/Workspace-Handover_vNN.md` (highest NN) in
the workspace. A scheduled task reviews it on the 1st of each month; this skill holds the rules.

---

## Where things live (Notion address book)

Use these IDs instead of searching. If an ID fails, search Notion once by the name and tell
Andrew the table needs updating.

| What | Where | ID |
|---|---|---|
| Co-Work Hub (the control tower) | Page | `35c77be121fe80b59c28d7eabcea0c33` |
| Project Register | Database; data source `collection://5f225c82-5ad0-431f-8640-0792d3544d39` | `8cbd3e507e394ab9a997e09d08932efd` |
| Themes | Database; data source `collection://404670f6-6520-48c7-868d-af69838de50e` | `ef61fb7c50c24182a6559e680843e912` |
| Master Task Database (the Planner) | Data source `collection://30577be1-21fe-8054-a81d-000baaed1342`; it sits on the Operations page (`30577be121fe80129f45c6d815fbb85f`) | Use the data source |
| MEMORY.MD | Page (session-audit writes here) | `35c77be121fe805599f1ecbcf5f53b00` |
| CLAUDE.MD | Page | `3ea77be121fe81c0b050c88206a4a6d5` |
| Voice & Brand | Page | `35c77be121fe8048a5cdd7c6d669ba2e` |
| Reference Library | Page | `35c77be121fe8053bf79d996e0fc8d10` |
| Skills Register | Database; data source `collection://e302f549-6947-491b-85ec-6beeb7a1fb0a` | `cb87eaee11aa49d18e1e4d38292d6f63` |
| Skills Changelog | Page | `3ec77be121fe8123879ec12f2e175f07` |
| Skills Library project (Planner link) | Page | `3f377be121fe813d86e3c63c96b8687a` |

### Master list of IDs kept in other skills

Skills keep the IDs they use in their own text, so they work without a lookup (Andrew, 19 Dec 2026). This table is the one master list of those IDs and of who holds a copy. When an ID changes, update this table first, then every skill named in its row. skill-optimiser's weekly integration check flags any ID in a skill that is not on this page.

| What | ID | Copies kept in |
|---|---|---|
| Master Task Database (data source) | `collection://30577be1-21fe-8054-a81d-000baaed1342` | gps-ai-engagement-tracker, gps-ai-gauntlet, session-audit, skill-optimiser |
| Project Register (data source) | `collection://5f225c82-5ad0-431f-8640-0792d3544d39` | gps-ai-engagement-tracker, gps-ai-parallel-work-and-handovers, gps-ai-website-project-page |
| Skills Register (data source) | `collection://e302f549-6947-491b-85ec-6beeb7a1fb0a` | skill-optimiser, skills-changelog |
| Skills Changelog (page) | `3ec77be121fe8123879ec12f2e175f07` | skill-optimiser, skills-changelog |
| Skills Library project (page) | `3f377be121fe813d86e3c63c96b8687a` | session-audit, skill-optimiser |
| MEMORY.MD (page) | `35c77be121fe805599f1ecbcf5f53b00` | session-audit |
| Retired values (page) | `41777be121fe816da8b8ea1e5b595983` | skill-optimiser |
| Gauntlet log (data source) | `collection://088980dd-b72f-4cda-a478-1e023c1598a5` | gps-ai-gauntlet |
| Prompt coach Suggestions log (data source) | `collection://58c7a954-83f4-4272-be53-6da2ff6d938a` | gps-ai-prompt-coach |
| AI Intelligence (parent page) | `41377be121fe81368309d84be52e7719` | ai-intelligence-scan, ai-sources-register |
| Sources considered and left out (page) | `41377be121fe819f9db4ea46cbf548e5` | ai-intelligence-scan, ai-sources-register |
| Sources Register | database `55363f6a74c44295955e6bd5675ae57a`; data source `collection://c7017e56-f2eb-4017-b22c-e67b3ac6d8c9` | ai-sources-register (owner), ai-intelligence-scan, ai-reference-library-builder, ai-weekly-briefing |
| Intelligence Log (data source) | `collection://90ca3701-161c-4a7c-ac85-cd0527177b19` | ai-intelligence-scan, ai-sources-register, ai-weekly-briefing |
| Weekly Briefings (data source) | `collection://77f0644b-5c42-44fd-ace6-0e92cbf85f7e` | ai-intelligence-scan, ai-sources-register, ai-weekly-briefing |
| Saved for Claude (data source) | `collection://5de52356-c9ea-4315-92d2-595fe57b58ac` | ai-intelligence-scan |
| AI Reference Library | database `d55d565a4ff948a3b162f991cf990ba9`; data source `collection://a0f77c18-20a7-4dff-b863-18f1507f3a10` | ai-reference-library-builder (owner), ai-intelligence-scan, ai-weekly-briefing |
| Framework kits status (Themes page, KIT theme) | `42377be121fe81c98cbbff3dc4f2c1b6` | gps-ai-framework-kit-builder |
| Netlify site gps-ai-apps (site id, not Notion) | `72a583c7-dfb5-46f1-8b2a-d3a569d6f27a` | gps-ai-app-kit-publisher |
| LinkedIn browser Purple A (device id, not Notion) | `d122377e-5d66-43df-be6f-47f77dfb9b75` | linkedin-schedule-with-comment |
| Quality System (page) | `43c77be121fe814baff8d0f90314bad2` | gps-ai-marketing-reviewer |
| Quality System: Routing table (data source) | `collection://43c77be1-21fe-8170-affe-000b06fd09e0` | gps-ai-marketing-reviewer |
| Quality System: Quality checklists (data source) | `collection://43c77be1-21fe-81d1-9d0b-000ba384e16e` | gps-ai-marketing-reviewer |
| Quality System: Checklist items (data source) | `collection://43c77be1-21fe-815f-b0a0-000b87efbb88` | gps-ai-marketing-reviewer |
| Quality System: Review log (data source) | `collection://43c77be1-21fe-81a3-b49f-000be338115f` | gps-ai-marketing-reviewer |
| Quality System: Review log, Cleared to send (view) | `43c77be121fe8174a38c000c06c422c4` | gps-ai-marketing-reviewer |
| Quality System: Calibration set (data source) | `collection://43c77be1-21fe-817a-b852-000b5a6aec5d` | gps-ai-marketing-reviewer |
| Quality System: Permissions and consents (data source) | `collection://43c77be1-21fe-8183-9236-000b81b13bba` | gps-ai-marketing-reviewer |

A new skill that needs an ID adds a row here in the same change.

## Tools GPS-AI uses

The email, LinkedIn and not-used entries were confirmed by Andrew on 9 October 2026, and Camtasia and NotebookLM on 10 October 2026; the other entries are carried over from earlier skills and have not been re-confirmed. This is the one list; other skills point here.

**Live:**
- **Notion** - control tower, tasks, registers.
- **Claude** - writing, analysis, deliverables.
- **Mailchimp** - the only email platform: broadcasts and every triggered sequence (Classic Automations and Customer Journeys).
- **SocialBee or LinkedIn native scheduling** - LinkedIn posts. Ask which one only if it changes the answer.
- **Netlify** - hosts the diagnostic app. The Netlify → Mailchimp diagnostic funnel is the only live automation; `netlify-diagnostic-app-builder` and `mailchimp-journey-builder` own it.
- **Canva and Nano Banana** - design and images.
- **Calendly** - bookings.
- **Google Drive** - backup of the workspace and shared files.

**Used inside specialist skills (they own the detail):** Thinkific (courses), Zoom (webinars), Descript (video), Camtasia (final polish of narrated slide videos), NotebookLM (research notebooks, also called Gemini notebooks), Gamma (decks), Scribe or Loom (screen recording for VA walkthroughs), Word and PowerPoint (documents and decks).

**Not used - never recommend them or write them into an SOP or plan:** ActiveCampaign, Zapier, ScoreApp, Google Looker Studio, Buffer.

Any tool not listed here is unconfirmed: write `[TOOL: TBC]` and ask Andrew.

---

## 1. Workspace map

```
GPS-AI-Workspace/
├── CLAUDE.md                ← master rulebook (the only one)
├── 01_System/               ← Audit-Reports/, workspace notes
├── 02_Context/              ← stable reusable context (brand, methodology, voice, references)
├── 03_Projects/             ← ACTIVE work
│   ├── 01_Clients/
│   ├── 02_Prospects/
│   ├── 03_Events-Speaking/
│   ├── 04_Courses-Programmes/
│   ├── 05_Content/
│   ├── 06_Products-Apps/
│   └── 07_Operations/       (each stream holds an INDEX.md + project folders)
├── 04_Completed/            ← finished and reusable; same seven stream folders
└── 99_Archive/              ← dead / superseded; _Unsorted-Pre-2026-10/ = old files, untouched
```

Rule of thumb for any file:
- Reusable across projects → `02_Context/`
- Belongs to one piece of work → its project folder in `03_Projects/`
- Finished and worth reusing → `04_Completed/` (whole project)
- Old, dead or superseded → `99_Archive/`

## 2. Streams and the project template

| Stream | Holds | Slot 03 (the workbench) |
|---|---|---|
| 01_Clients | Paid engagements, incl. workshops delivered for a client | `03_Assets` (client workshop kit → `03_Assets/Event-Kit_CODE_Name/`) |
| 02_Prospects | Pursuits not yet won | `03_Assets` |
| 03_Events-Speaking | Public workshops, keynotes, panels, webinars | `03_Event-Kit` (run sheet, slides, handouts, workbook, facilitator notes) |
| 04_Courses-Programmes | Qualifications, courses, programmes | `03_Modules` (`M01_Module-Name/`, `M02_…`) |
| 05_Content | Articles, blogs, LinkedIn, series, campaigns | `03_Assets` |
| 06_Products-Apps | Apps, diagnostics, lead magnets, SaaS | `03_Build` (code, deploy files) |
| 07_Operations | GPS-AI's own systems, SOPs, finance, admin | `03_Assets` |

**Recurring work** (AI Growth Hub, a regular column, a webinar series) uses `03_Cycles/` with one
subfolder per cycle: `2026-Q4/`, `2027-Q1/` (or `2026-11/` for monthly work). One folder for the
whole programme; a tab per cycle.

Every project folder:

```
P26-014_OVH_Overhang-Diagnostic/
├── 00_BRIEF.md      ← label box + what, why, who, key dates, related
├── 01_Inputs/       ← what comes in: client docs, research, transcripts, sources
├── 02_Drafts/       ← work in progress (handovers from laptop chats in 02_Drafts/_Handovers/)
├── 03_<workbench>/  ← per the stream table above
├── 04_Delivered/    ← final versions with clean names, exactly as sent
└── 05_Admin/        ← proposal, contract, invoices, key correspondence
```

Nothing else sits at a project root. **Exception: coding tools' instruction files** (Andrew,
14 Dec 2026; first used on P26-035). A project opened directly in Claude Code or Codex may keep
`CLAUDE.md`, `AGENTS.md` and `.claude/` at its root, because those tools only read them from the
folder they open. They are that project's session instructions, not copies of the master rulebook.
Note the exception in the project's brief; the filing audit does not flag them.

**Campaigns: one project per campaign** (Andrew, 18 Dec 2026; first used on P26-069). A content
campaign is one `05_Content` project, whatever it contains: articles, posts, carousels, lead
magnets and the campaign's own diagnostic or tool. The diagnostic's code sits in
`03_Assets/_Build/` as a dated bundle folder. A diagnostic or tool gets its own `06_Products-Apps`
project only when it outgrows the campaign: a paid version, client versions, or reuse across more
than one campaign. Projects set up before 18 Dec 2026 (such as P26-037 and P26-038) stay as they
are. Every piece of a campaign also gets a row in the Notion Content Library (Content HQ) with
Project set to the campaign, and the project's Notion page carries two linked views: its Content
Library rows and its tasks (Master Task Database, Project = the campaign).

**Defer to specialist skills inside their workbench:** inside `03_Modules/`, follow
`course-production-engine` and `module-asset-naming-linter`; for webinar kits follow
`gps-ai-webinar-production-line`. **Exception:** the AI Workforce Planner (P26-019) keeps its existing
internal build layout (`04_build` bundles etc.) used by the `awp-*` skills until those skills are
updated. Do not reorganise inside it.

**Editions: one event or kit in several versions** (Andrew, 12 Nov 2026; first used on P26-040).
An edition is the same core material remade for another audience, length or format: the ADM
owner 30-minute, board and 60-minute recording sessions; a half-day and a full-day version of a
workshop. The specialist skill still decides what goes inside each edition; these rules decide
where it is saved and what it is called.

1. **One project, not several.** An edition shares the project's research, toolkit, site and
   Notion page, so it stays in the project. A new topic, a new client or a paid engagement gets
   its own ID.
2. **Folders.** Inside the workbench (slot 03; for a client workshop, inside
   `03_Assets/Event-Kit_CODE_Name/`): `00_Shared/` for what every edition uses, then one folder
   per edition, `E1_<Name-Length>/`, `E2_...` (P26-040: `E1_Full-Session-60`, `E2_Owner-30`,
   `E3_Board`). Each has `_Superseded/`: when a newer version is filed, the older one moves there,
   so only current files sit at the top. Never delete. A repeat run of an edition keeps its folder
   and adds `Runs/YYYY-MM/` for run-only items (attendance report, run-specific emails); a run
   that changes the session content is a new edition.
3. **Names.** The description starts with the edition word:
   `2026-11-12_P26-040_Owner-Facilitator-Runbook_final-v01.docx`; shared items start `Shared-`.
   Claude Project docs follow the same idea: `<CODE>-<Edition>-<Item>-vN.md`
   (`ADM-Board-Webinar-Facilitator-Runbook-v1.md`).
4. **One master for each item.** Decks live in Claude Slides, working text in the Claude Project,
   emails in Mailchimp. The folder holds dated copies only: Word or PDF builds, and a PowerPoint
   snapshot of each deck, downloaded from Claude Slides and named
   `YYYY-MM-DD_ID_<Edition>-Deck_final-vNN.pptx`. Change the master, then file a new snapshot
   with the next number and move the old one to `_Superseded/`. Never edit a snapshot.
5. **Finding things.** A Kit Register database on the project's Notion page (Item, Edition, Kind,
   Status, Version, Master lives in, Master link, Master reference, Folder copy, Updated, Notes;
   one view per edition), updated whenever a kit file is filed or replaced. Each edition folder
   holds shortcut files that open its deck (`<Edition>-Deck_OPEN-IN-CLAUDE-SLIDES.url`) and its
   register view (`OPEN-Kit-Register-<Edition>-in-Notion.url`); the top of the workbench holds
   one for the whole register. A shortcut is a text file: `[InternetShortcut]`, then
   `URL=<link>`, with Windows line endings. Pointers, not copies.

## 3. IDs, codes and themes

- **Project ID:** `P` + two-digit year + three-digit number: `P26-014`. Permanent. Never reused,
  never changed, even when the project is renamed or moves stream. Next ID = highest ID in the
  Notion Project Register **at the moment you create the project** + 1. Never take it from a
  handover, an earlier answer or a number noted in a document: several chats may be creating
  projects at the same time. Claim it with the steps in 7.1 (Register entry first, then check).
  If Notion is unreachable, don't assign an ID: name the files `P26-TBC`, and tell Andrew the ID
  is assigned once Notion is back.
- **Code:** three capital letters. Client or prospect work uses the organisation (`COL` = Shire
  of Collie). Content and product families use the theme (`OVH` = The Overhang). Reuse existing
  codes; check the Notion Themes list and INDEX files before inventing one. Confirm any new code
  with Andrew in one line.
- **Themes:** a project carries one code in its folder and file names, but may belong to several
  themes in its label box and in Notion (e.g. a health-sector prospect: code `XYZ`, themes `[XYZ, AIH]`).
- **Types** (label box and Notion, several allowed): Engagement, Prospect, Workshop, Keynote,
  Webinar, Course, Programme, Article, Campaign, App, Diagnostic, Lead magnet, System.
- **Claude Projects** (claude.ai) are named `P26-014 OVH Overhang Diagnostic` so chat, folder and
  Notion line up. Rename old ones as they come back into use.

## 4. Naming rules

**Folders:** `ID_CODE_Short-Name` → `P26-008_BGC_BGCCI-Adopting-AI-Workshop`

**Working files:**
```
YYYY-MM-DD_ID_Description_status-vNN.ext
2026-09-29_P26-014_Overhang-Diagnostic-Report_draft-v02.docx
```
- Underscores separate parts; hyphens join words within a part.
- No spaces or symbols (& / ? # ' , [ ]). Keep the description to a few words.
- Status is exactly one of: `draft`, `review`, `final`. Always with a two-digit version.
  A revised final becomes `final-v02`. Never "final_REAL", "new", "latest", "copy".
- The date is the date of that version. A new version is a new file; the old one stays.

**Bundles and code** (Andrew, 14 Dec 2026; first used on P26-061):
- A dated, versioned folder named like a file counts as one item:
  `2026-12-06_P26-061_Practice-Business-Pack_draft-v02/`. The names inside it are free, because
  the people using it see them (a made-up company's invoices, a web page's `index.html`). A newer
  version is a new folder; the older one moves to `_Superseded/`.
- Build folders count as code and are exempt from the naming rules: `03_Build`, `_Build`,
  `_source`, `_tools`, `checks`, `vendor`, `src`, `dist`. Scripts go in `02_Drafts/_Build/`,
  never loose among documents.

**Reference files in 02_Context/:** description + version, no date: `GPS-AI-Brand-Guide_v03.pdf`.

**Anything leaving GPS-AI** (client, public, event organiser) also gets a clean copy in
`04_Delivered/`, with no internal ID or status:
```
GPS-AI_Client-or-Audience_Title_YYYY-MM.ext
GPS-AI_Shire-of-Collie_AI-Readiness-Report_2026-10.pdf
```
The internal working file keeps its full name in `02_Drafts/`.

## 5. The label box (top of every 00_BRIEF.md)

```
---
id: P26-014
title: Overhang Diagnostic
stream: 06_Products-Apps
code: OVH
themes: [OVH]
types: [Diagnostic, Lead magnet]
status: Active            # Active | On hold | Completed | Archived
started: 2026-09-29
client: none
key_dates: []
related: [P26-015 Overhang Content Series]
notion: TO CONFIRM
---
```
Below it, in plain English: **What** · **Why** · **Who** · **Key dates** · **Deliverables** ·
**Notes**. Mark unknowns `TO CONFIRM`; never invent facts.

`related:` is the single place connections are written down. Keep it two-way: when adding
P26-015 to P26-014's related list, add P26-014 to P26-015's as well.

## 6. INDEX.md (one per stream folder)

```
| ID | Project | Code | Types | Status | One-line summary |
|---|---|---|---|---|---|
```
`03_Events-Speaking/INDEX.md` also carries a section **"Workshops held in client projects"** listing
each client workshop kit and its path, so workshops are findable from Events.

## 7. Procedures

**7.1 Start a project (/new-project)**
1. Confirm stream, code and a short name with Andrew in one line (suggest them; don't make him invent).
2. **Claim the ID (no gap between steps a and b):**
   a. Query the Project Register for the highest ID now (also check `03_Projects/` and
      `04_Completed/` for a folder with a higher number).
   b. Straight away, create the Register entry with that ID + 1 (name, stream, status Active,
      folder path). This reserves the number.
   c. Query the Register again for the same ID. If two entries share it, the one created first
      keeps it; if yours is the later one, change yours to the next free ID (repeat a to c) before
      making any folder or file. Tell Andrew in one line if this happened.
3. Create the folder and the five subfolders with the correct slot 03.
4. Write `00_BRIEF.md` (label box + brief) from what Andrew has said; unknowns → `TO CONFIRM`.
5. Add a row to the stream's `INDEX.md`; add two-way `related:` links.
6. Finish the Register entry (types, themes, related) and link it to its theme page(s); create a
   theme page if new.
7. Tell Andrew in one sentence what was created and where.

**ID clash found later:** if two projects share an ID, ask Andrew which one moves; suggest moving
the one with the fewest references (files, Notion links, Claude Project docs) and the one no chat
is working on right now. Renumber its Register entry first, then the folder, file names that
carry the ID, brief, INDEX rows, related links, Notion pages and any scheduled task that names
it; note the old number in its brief. The old number is retired, never reused.

**7.2 Save or update work**
Save into the right subfolder with a correctly formed name. New version = new file with a higher
version number. Confirm before overwriting any existing file (Andrew's standing rule).

**7.3 Deliver**
Save the final as `…_final-vNN` in `04_Delivered/`, plus the clean-named copy beside it. Run
`gps-ai-brand-qa` first for anything client-facing. Note the delivery in the brief's Notes.

**7.4 Move stream** (e.g. prospect won)
Move the whole folder (e.g. `02_Prospects/` → `01_Clients/`). The ID and code do not change.
Update both INDEX files, the label box `stream:` and the Notion entry.

**7.5 Recurring cycle**
At the start of each cycle create `03_Cycles/<cycle>/`. Tag cycle workshops as type Workshop in
Notion and list them under "Workshops held in client projects" if client-delivered.

**7.6 Close a project (/close-project)**
Confirm with Andrew. Set status Completed, move the whole folder to the same stream inside
`04_Completed/`, update INDEX files and Notion. Dead or superseded work goes to `99_Archive/` instead.

**7.7 Filing audit (/file-check, and the fortnightly scheduled check)**
Check and report, suggesting fixes (change nothing without Andrew's approval):
1. Folders with no Notion Register entry, and Register entries with no folder. **Duplicate IDs**:
   two Register entries, two folders or two INDEX rows with the same ID (flag at the top of the
   report).
2. Files or folders breaking the naming rules, including a missing edition word in a project with editions.
3. Files sitting loose in stream folders or the workspace root.
4. Projects marked Completed still in `03_Projects/` (or active ones in `04_Completed/`).
5. `related:` links that are one-way or point to missing IDs.
6. Duplicates: the same file in two places, two current versions at the top of an edition folder,
   or a Kit Register row that no longer matches the folder.
7. Items pulled out of `_Unsorted-Pre-2026-10/` but not yet filed.
Save the report as `01_System/Audit-Reports/YYYY-MM-DD_Filing-Audit.md` and send Andrew a
short summary with the top fixes.

**Old items from `_Unsorted-Pre-2026-10/`:** when Andrew needs one, file it properly (existing
project or new ID), rename it to the rules, and move it out. Leave everything else untouched.

**7.8 Add an edition**
1. Confirm in one line with Andrew: the edition's name, its number and its label word
   (suggest them; don't make him invent).
2. If it is the project's second edition, set up the structure first (section 2, Editions):
   `00_Shared/`, the existing kit as `E1_`, moves and renames listed for Andrew's yes, then the
   Kit Register and the shortcuts.
3. Create `E<n>_<Name>/` with `_Superseded/`, its two shortcuts and its register view.
4. Add the edition's rows to the Kit Register as each item is approved, with the PowerPoint
   snapshot of its deck once the deck is approved.
5. Note it in `00_BRIEF.md` and on the Notion project page; handovers written earlier keep their
   old paths, so say where those files now sit.

## 8. When Claude can't reach the workspace

In a chat not linked to Andrew's computer, still produce files with correct names and tell Andrew
exactly which folder to save each one into, e.g. "Save this into
03_Projects/02_Prospects/P26-003_COL_Shire-of-Collie/02_Drafts/".

## 9. Safety

Never delete. Moves of more than a single project, and any overwrite, need Andrew's yes first.
If a rule conflicts with a specialist skill inside its workbench, the specialist skill wins inside
that folder; these rules win everywhere else.

## Skill record
- Version: 1.11 (21 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > gps-ai-filing-system
- Recent changes (last 3):
  - 1.11 (21 Dec 2026): eight Quality System IDs added to the master list for gps-ai-marketing-reviewer 1.0 (Andrew saved the reviewer, 21 Dec 2026)
  - 1.10 (19 Dec 2026): master list of IDs kept in other skills, with who holds each copy; IDs stay where they are used, this list is checked weekly by skill-optimiser (Andrew, 19 Dec 2026; portfolio review)
  - 1.9 (18 Dec 2026): campaigns are one project, diagnostic included; a diagnostic or tool splits out only when it outgrows the campaign; every campaign piece gets a Content Library row, and the project page shows linked views of its pieces and tasks (Andrew, 18 Dec 2026; P26-069)