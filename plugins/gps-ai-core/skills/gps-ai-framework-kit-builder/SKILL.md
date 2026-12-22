---
name: "gps-ai-framework-kit-builder"
description: "Turns a framework (FFWA, one of Andrew's own frameworks, or an outside lens such as an empathy map, SCARF, jobs to be done or ADKAR) into a GPS-AI framework kit: one content file driving eight outputs (interactive page, click-by-click slides, short animated video, infographic, LinkedIn carousel, printable worksheet, narrated video, facilitator notes), wrapped for workshop, take-home, public lead magnet, client or AI & Business Growth Hub member use. Builds the page, slides and video itself and hands the other five to specialist skills. Use for \"turn FFWA into a kit\", \"make C.L.A.R.I.T.Y. an interactive tool\", \"add the SCARF lens\", \"build a client version of the FFWA page\", \"add an edition\", \"update the kit's examples\". Not for Word and Excel document kits (gps-ai-toolkit-builder), one gated lead magnet and its funnel (gps-ai-lead-magnet-builder), scored diagnostic apps (netlify-diagnostic-app-builder) or a general deck (presentation-architect)."
---

# GPS-AI Framework Kit Builder

A framework kit is one framework told eight ways, all from **one content file**. The page, the slides, the video, the infographic, the carousel, the worksheet, the narrated video and the facilitator notes all read the same file, so a change made once shows up everywhere and the outputs never drift apart.

This skill owns the content file, the three outputs it builds (interactive page, click-by-click slides, short animated video), the use modes, the AI switch, the linked lenses and the order of work. It hands the other five outputs to the specialist skills and does not copy their rules.

The first worked example is FFWA (Frustrations, Fears, Wants, Aspirations), project P26-050, with three editions: leading people through AI change, through any workplace change, and understanding customers.

Andrew is not technical. Explain what is happening in plain words, give hands-on steps one at a time, and show him the plan for a new kit before building it.

**Not this skill:**
- Word and Excel document kits: gps-ai-toolkit-builder.
- One gated lead magnet with its landing page and email funnel: gps-ai-lead-magnet-builder (this skill supplies the page; that skill wraps it).
- A scored diagnostic app: netlify-diagnostic-app-builder.
- A general slide deck: presentation-architect.
- What goes inside a workshop that uses the kit: gps-ai-workshop-developer.

---

## The kit engine (where the parts live)

The templates and build scripts live inside this skill, in its `engine/` folder (engine v1.13, moved here from Andrew's laptop on 19 Dec 2026). The weekly skill backup keeps a copy with everything else. Find the folder next to this SKILL.md wherever the skill is installed (for example `~/.claude/skills/.../gps-ai-framework-kit-builder/engine/`), and run the scripts from there. The old laptop copy at `Documents\GPS-AI-Workspace\02_Context\References\Framework-Kit-Engine\` is now only a superseded record: do not build from it or change it.

| File in `engine/` | What it is |
|---|---|
| `README.md` | How to run each script, in order, what each machine needs, and the engine's change log |
| `content-schema.md` | What goes in a content file, field by field |
| `examples/ffwa.content.json` | The FFWA content file: the worked example |
| `page_template.html`, `page_template_sequence.html` | The interactive page (quadrant and sequence layouts), with the mode switch and the reserved AI slot |
| `build_page.py` | Content file + template + use mode → one self-contained HTML page |
| `build_slides.py`, `slides_quadrant.py`, `slides_sequence.py`, `animate_slides.py` | Click-by-click slides from the GPS-AI base slide |
| `gate.py` | The PowerPoint-safe check on a built deck |
| `render_video.py`, `video_sequence.py` | The short animated video |
| `build_worksheet.js` | The printable worksheet (Word, then PDF), looked up from gps-ai-document-style-system at run time |
| `build_social.py` | The infographic and the LinkedIn carousel |
| `test_page.py` | Browser tests at five widths |
| `use-modes.md` | What each use mode switches on and off |
| `ai-switch.md` | The governance checklist for turning AI on |
| `lenses.md` | The lens set, where each plugs into FFWA, and their credits |
| `backlog.md` | Future options, not to build yet |
| `blocks/` | Verbatim copies of the Andrew card, booking call to action, email chooser, contact constants, GA4 and Clarity, and Andrew's photo, each stamped with its source skill. Never edit them there; when gps-ai-contact-and-cta-standards or gps-ai-html-design-system changes, copy them again |
| `assets/` | `kit-base.pptx` (the GPS-AI title band and slide number the slides are built on), a local jsPDF copy for the tests, `pdf/` (PDF branding) and `social/` (infographic and carousel assets) |

Every script finds its own templates, blocks and assets next to itself and takes the content file and output paths as settings, so it runs from the skill folder and writes into any project folder. Never write outputs into `engine/`. What each step needs (Python, python-pptx, matplotlib, ffmpeg, Node with docx, Playwright) is in the engine README; the page tests, worksheet and social builds need Claude's cloud workspace.

**Changing the engine.** Make the change in a copy of the whole skill folder, re-run the FFWA example through every step it touches, add a row to the change log in `engine/README.md`, then give Andrew the updated skill folder as a zip to upload (Settings > Capabilities > Skills). A SKILL.md-only proposal cannot carry engine files.

**Layouts.** The engine has the **quadrant** layout (two by two: FFWA, the empathy map). Frameworks shaped as a sequence (SCARF, ADKAR, C.L.A.R.I.T.Y., ALIGN → PROVE → SCALE) need a **sequence** layout added to the template and scripts the first time one is built. Plan that with Andrew, re-run the FFWA example afterwards to prove nothing broke, and log the change in `engine/README.md`.

**If the `engine/` folder is missing** (an old copy of the skill): you can still plan the kit and write the content file. Stop before building, tell Andrew the skill needs updating to version 1.6 or later. Never rebuild the scripts from memory.

---

## The order of work: seven steps

### 1. Set up
Load gps-ai-filing-system and follow it:
- One project ID per framework kit (next ID from the Notion Project Register). A lens is its own kit and its own project.
- Workbench folders: `00_Shared/Source/` for the content file and any kit-specific settings, then one `E<n>_<Name>/` folder per edition, each with `_Superseded/`.
- Notion: the Project Register entry, a theme page in Themes, the Kit Register on the project page with a view per edition, and the `.url` shortcuts in each edition folder.
- The framework's entry in the IP Asset Register (its one home), linked from Reference Library > Frameworks & Tools. Add it if missing; update it when the wording changes.
- The kit on the cross-kit page **Framework kits: elements and status** (Notion > Themes > GPS-AI interactive tools, the KIT theme; https://app.notion.com/p/42377be121fe81c98cbbff3dc4f2c1b6): a row in the status grid, a section below it, and the project linked to the KIT theme.

Then show Andrew a one-screen plan: the framework, the editions, the use modes needed first, and which lens links apply. Wait for his yes.

### 2. Write the content file
One JSON file per framework, saved as `00_Shared/Source/<code>.content.json`, following `content-schema.md`. It holds:
- elements, their order, the axes and the logic between elements (arrows, compounding);
- the editions, each with examples by industry and stage;
- question ladders (open, go deeper, check), and why, when and how to use the framework;
- common mistakes, the practice task and the planner fields;
- speaker notes and facilitator wording;
- lens links and use-mode settings.

Rules:
- **Approved wording first.** Take the framework's wording from its IP Asset Register entry (its one home; FFWA's was created on 21 Nov 2026), the project brief or Andrew's confirmed frameworks notes. Mark anything new `TO CONFIRM` and ask; never invent his framework wording.
- **All content in the file.** Scripts read the file; they never hold content. If you find content inside a script, move it into the file.
- **Plain characters.** Straight quotes, no dashes or "..." in the file. It saves cleaning later.
- British English, Andrew's voice rules (gps-ai-brand-qa owns them), WHY → WHAT → HOW → NEXT.
- **Odd numbers.** Lists of steps, pillars and tips in odd numbers (3, 5 or 7). FFWA's four elements are a named exception. Other frameworks follow the rule unless Andrew names an exception.

### 3. Build the three outputs this skill owns
Run the scripts in `engine/` (see `engine/README.md`). For each edition:
- **Interactive page** with build_page.py, then test_page.py.
- **Slides** with build_slides.py and animate_slides.py, then gate.py.
- **Short video** with render_video.py (render in frame ranges if a session times out; it encodes once the last frame exists).

File each output in its edition folder with a correct name (for example `2026-11-19_P26-050_AI-Change-Interactive_draft-v05.html`), move the previous version to `_Superseded/`, and update the records (see "Keeping the records current").

### 4. Wrap the page for each use mode
Build once, then set the mode in build_page.py. Details in `use-modes.md`.

| Mode | What the page needs |
|---|---|
| Workshop (on screen) | Clear projection, simple controls, PDF and Copy |
| Participant take-home | Works without Andrew there; ends with a next step |
| Public lead magnet | GA4 and Clarity, the Andrew block, the call to action; optional email gate (gps-ai-lead-magnet-builder, netlify-diagnostic-app-builder) |
| Client version | Client name and client examples; private, never published publicly |
| AI & Business Growth Hub member resource | Sits in the member hub (gps-ai-member-hub-builder) |

Contact details, the Andrew block and the call to action come from gps-ai-contact-and-cta-standards. Brand tokens, GA4 and Clarity come from gps-ai-html-design-system. Any page published on Netlify needs GA4 and Clarity: lead magnet pages get them automatically; add `--analytics` for a take-home page going on Netlify.

### 5. Hand off the other five outputs
Give each specialist skill the content file and the edition, and let it apply its own rules. When its output is filed, update the records (see "Keeping the records current"):

| Output | Skill |
|---|---|
| Infographic | infographic-ideation |
| LinkedIn carousel | branded-carousel-generator |
| Printable worksheet (Word or PDF) | gps-ai-document-style-system |
| Narrated video | slide-narration-video-builder, Script only route (Andrew's AI voice in Descript; one video per edition, from the kit's click-by-click deck and its speaker notes) |
| Facilitator notes: 15, 30 and 60 minute versions | gps-ai-facilitator-guide |

All eight outputs are standard for every kit. If Andrew wants to pause one, record it in the Kit Register as "Not yet" rather than dropping it.

### 6. Link the lenses
Each lens is its own kit, built by this skill, that works alone. The framework's page points to the right lens at the right moment. Details and credits in `lenses.md`.

| Lens (build order) | Where it plugs into FFWA |
|---|---|
| 1. Empathy map | The warm-up before FFWA: says and does feed Frustrations; thinks and feels feed Fears. Build on stakeholder-empathy-mapping |
| 2. SCARF | Inside Fears and Aspirations |
| 3. Jobs to be done | Inside Wants, customer edition |
| 4. ADKAR | The "what next" step after FFWA, for change work |

- **Answers travel with the user** when the tools sit on the same website: the link carries the planner entries after `#from=`. Build the receiving side with the first lens kit. On another website, answers go by the Copy button.
- **A "which approach when" guide page** maps the whole set. Update it whenever a lens or framework kit is added.
- **Credit every lens to its source**, checked with gps-ai-content-verifier before publishing. ADKAR is a Prosci trademark: use the stage names with credit and write GPS-AI's own questions. SCARF is David Rock's. Credit the empathy map and jobs to be done originators as the verifier confirms.

### 7. Check and finish
1. gps-ai-brand-qa: Mode 1 on the page and text, Mode 3 (including the PowerPoint-safe gate, 3C) on the slides.
2. gps-ai-gauntlet on the finished kit.
3. Publish pages privately as claude.ai artifacts when Andrew wants to review them; put the links in the brief and the Notion entry.
4. Update the brief and the Project Register notes, then the records below.

### Keeping the records current
Whenever any kit output is filed, replaced, goes live or is paused, in this order:
1. **The kit's Kit Register** (the master for versions and where files live): the row's Status, Version, Folder copy and Updated.
2. **The cross-kit page, in the same step:** the kit's cell in the status grid (built, partly done, not started), any line in its section that has changed, and the "Last checked" date at the top.
3. **When another skill does the work** (a lead magnet going live, a hand-off output arriving), the chat doing that work makes both updates.

If Notion cannot be reached, list both updates in the handover so the next chat makes them.

---

## The AI switch

No AI inside the pages for now, but every page is built so it can be switched on later:
- A setting in the content file, `ai.enabled`, off by default.
- A reserved place in the layout for a "Help me draft" button, hidden while the setting is off.
- `ai-switch.md` holds the five checks to work through with Andrew before it is ever switched on: privacy, confidentiality, cost, governance, and sign-off and review.

Do not build the AI feature itself. If Andrew asks for it, work through `ai-switch.md` with him first, then plan the build with gps-ai-app-prd-builder.

---

## Lessons from P26-050 (follow these; they cost a round each to learn)

**Every kit explains itself (Andrew, P26-052 review, 21 Nov 2026)**
- **One order everywhere.** Show the parts in the order people use them, numbered, with arrows between them, on the page, the slides and the video alike. Never a display order that differs from the working order.
- **Explain every framework name before it is needed.** One plain line near the top for any framework the page mentions (for example what FFWA stands for and does).
- **Explain every button that leaves the page or hands work on.** Next to it, say what it does, when to use it, how it works in this build (link, or copy and paste) and why it helps; after the click, say what happened and what to do next. Never assume the user knows.
- **Show where it fits.** A "Where this fits" panel: this tool marked "You are here", the next tool, and planned tools marked "Coming soon", with credits. Link only tools that exist.
- **Draw links between tools as a grid, not crossing arrows** (parts against quadrants, marked Now, Later or Evidence).
- **The fill-in area guides the user:** each part shows its opening question and its own hint; the tag key says what each tag means; the page ends with "When your map is done".
- **Protect the user's work:** loading an example or clearing needs a second click once anything is typed; links that leave the page open in a new tab; the map is kept for the browser tab session.
- **Customer editions** get their own wording for why, how, mistakes and part descriptions (never "the change"), and carried notes must read as good English inside FFWA's positioning statement.
- **Check before showing Andrew:** three independent review passes (customer clarity; UI at every width, keyboard and contrast; every control and every carry path end to end), fixing between passes.
- **Hand-offs sort by line, not by guesswork:** every fill-in line shows where it goes ("Goes to Frustrations"); where a part feeds two places, give it a "now" line and a "later" line, and write each example so it belongs where it lands (P26-052 Gauntlet, 21 Nov 2026).

**Interactive page**
- **Patterns that work:** "whole map" and "walk in order" modes with the flow arrows; industry and stage pickers; question ladders; a "getting inside their head" guide; the fill-in planner; the customer positioning statement builder (customer editions); PDF and Copy of the user's own input.
- **PDF:** jsPDF from cdnjs. When published as a claude.ai artifact, save through the downloads capability (declare it before publishing); elsewhere, a normal download.
- **Quotes in code:** write quote characters inside JavaScript strings as `\x27` and `\x22`; never curly characters. Run a `clean()` step on all PDF and Copy text that turns curly quotes, dashes and "..." into plain characters and keeps line breaks.
- **Class names:** check for clashes with the design system (a badge class `num` broke the guide cards; it became `seqn`).
- **Testing (test_page.py):** widths 1280, 900, 768, 390 and 375 pixels (768 and 375 are the design system's post-build checks). No page errors; the PDF downloads; no curly quotes, dashes or "..." in the page or in the PDF and Copy text. In the cloud container cdnjs is blocked, so route the jsPDF request to a local copy.

**Brand fixes we had to make**
- Copy the design system's full `:root` block verbatim (gps-ai-html-design-system).
- Barlow; nothing under 14px; breakpoints only at 768 and 480; never muted text on a light background.
- "GPS-AI (Growth & Profit Solutions AI)" on first mention; footer "GPS-AI. AI that works for people."

**Slides**
- python-pptx, built on `engine/assets/kit-base.pptx` (the GPS-AI title band and slide number). Swap in the GPS-AI PowerPoint master template once it exists. Never build from a client's deck.
- Click groups are named `bN_`. Shapes whose names contain `_c_` wipe in; everything else fades. Give arrows and connectors a `_c_` name when they should wipe.
- Connectors are supported. Copy the notes placeholder when the notes master lacks one.
- Every piece of slide text that carries meaning is 20pt or more, labels and credits included (Andrew, 21 Nov 2026, matching gps-ai-brand-qa). Give labels room or a shorter slide version (`common.slides.feeds_label`) rather than shrinking them; the footer from the base slide stays as it is.
- Sequence kits get seven slides: hook, why it matters, the parts in order, a worked example, opening questions, how it feeds the next framework (grid), where it fits plus a practice task. Write speaker notes with one line per [click], matching the click groups, in the edition's own wording.
- Run gate.py after every build.

**Video**
- matplotlib frames at 1920x1080 with the Carlito font.
- ffmpeg: libx264, `-preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart`.

**Narrated video** (batch 5, 27 Nov 2026; the method lives in slide-narration-video-builder)
- Get the slide wording final before narrating: a wording change afterwards means a new deck, a new stepped PDF and a new video. (The Tasks change deck went to v02 first.)
- Write the narration for members, clear and concise without losing the key details, from the deck's speaker notes. Show one edition's script as the pattern and get Andrew's approval before writing the rest, then show one finished video before building the others.
- No AI voice disclosure inside kit videos; the AI & Business Growth Hub members' area carries the note (Andrew, 27 Nov 2026).
- File the video and its `_captions.srt` in the edition folder, and the working files in `03_Assets/00_Shared/Source/narrated-video/<label>/` (script, Descript paste file, stepped deck and manifest, `pictures/` for the stepped PDF, `audio/` for the WAV and SRT, timing log). Expect about four to six minutes per edition.

---

## Ideas backlog (record, do not build)

See `backlog.md`. Current items: live workshop mode (the room answers on phones and the map fills in on screen); an FFWA self-check lead magnet; a micro-course built from a kit; Andrew's own frameworks as kits (C.L.A.R.I.T.Y., ALIGN → PROVE → SCALE, AI Performance), wording confirmed before use.

---

## Skill record
- Version: 1.6 (19 December 2026)
- Optimised for: Opus 5.5, Sonnet 5.5
- Built from: P26-050 FFWA Toolkit (19 to 21 Nov 2026), with skill-creator
- Engine: v1.13, inside this skill at `engine/` (moved from 02_Context/References on 19 Dec 2026; page and slides through the gate re-run from the skill folder)
- Full history: Notion > Skills Register > gps-ai-framework-kit-builder
- Recent changes (last 3):
  - 1.6 (19 Dec 2026): kit engine v1.13 moved into the skill's `engine/` folder so it is backed up with the skill and runs anywhere (Andrew, portfolio review); laptop copy now superseded; how to change the engine
  - 1.5 (27 Nov 2026): narrated video lessons from batch 5 (slide wording final first; member-ready scripts, one edition approved as the pattern; no in-video AI disclosure; source folder layout); hand-off row names slide-narration-video-builder's Script only route
  - 1.4 (25 Nov 2026): cross-kit page "Framework kits: elements and status" (KIT theme) added to set-up; new "Keeping the records current" step: Kit Register first, then the cross-kit page, whenever any kit output changes, including work done through other skills (Andrew, 25 Nov 2026)
