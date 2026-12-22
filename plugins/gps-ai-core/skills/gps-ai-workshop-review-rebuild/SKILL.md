---
name: "gps-ai-workshop-review-rebuild"
description: "Reviews an existing GPS-AI workshop from the paying participant's seat (deck, speaker notes, take-homes, run sheet, marketing) and produces a prioritised critique; after Andrew approves, rebuilds the deck, notes and documents to one verified, PowerPoint-safe standard. Use when Andrew says review my workshop, critique this workshop as a participant, rebuild the deck, build v2 or v3, or improve the slides and speaker notes of an existing workshop. Includes an Australian Accounting Pack for accountant audiences. Not for a new deck (use presentation-architect), a new workshop (use gps-ai-workshop-developer), a webinar (use gps-ai-webinar-production-line) or .pptx file mechanics alone (use pptx)."
---

# GPS-AI Workshop Review and Rebuild

A two-stage method, proven on "The Judgement Edge" (CPA Australia, Perth, Oct 2026):

1. **Review**: critique an existing workshop (deck, speaker notes, take-homes, run sheet, marketing) as the paying participant would experience it, and produce a prioritised critique document.
2. **Rebuild** (only after Andrew approves): build the next version of the deck and every affected document from one shared source of truth, check it independently, and save it into a standard folder layout.

Works for any audience. When the audience is accountants, load the Australian Accounting Pack in Section 9.

Andrew is not technical. Explain progress in plain words, ask questions one at a time, and give hands-on steps one at a time (what to click, what he should see).

---

## 1. When to use

- "Review this workshop / deck / presentation as a participant would"
- "Critique the workshop; what is missing, what objections will come up, how can the flow and timing improve"
- "Improve the slides and speaker notes"; "build v3"; "rebuild the deck"
- Any request to write a prompt for the above (write the prompt using this skill's structure, then offer to run it)

Load alongside: `gps-ai-document-style-system` (Word and PPTX brand), `gps-ai-brand-qa` (Mode 2, Mode 3B build and Mode 3C PowerPoint-safe gate), `gps-ai-contact-and-cta-standards`, `gps-ai-content-verifier` for claims, and the public `pptx` and `docx` skills for library mechanics.

---

## 2. Non-negotiables

- **The live ticket page is the source of truth** for title, date, times, venue, price, seats, inclusions and promises. Internal documents drift (on The Judgement Edge, the deck said 30 seats, $500 and a 9:00 start while Eventbrite said 36, $660 and 8:30 arrival). Fetch it first and list every discrepancy for Andrew.
- **The ticket title is a promise.** If the title says "How leading firms are...", the day must visibly deliver real (anonymised) examples. Check this first.
- **Disclose commercial relationships up front** (organiser, credits, co-facilitator's product). Never script "we are not selling anything" if a vendor relationship exists.
- **Never invent** firm examples, client outcomes, statistics, quotes or regulatory positions. Use clearly marked placeholders: `[CASE 1 - TO BE SUPPLIED BY DREW]`.
- **Never overwrite originals.** New versions get new names (`_v2`, `_v3`). Confirm before overwriting or deleting anything.
- **Stop after the critique** and get Andrew's approval and answers before building.
- **Verify date-sensitive law and data with web search** every time; never rely on memory. Cite source and date.
- **Be honest about limits** in the final report (for example, "on-screen words fell only 17%, but are now revealed a step at a time").

---

## 3. Stage 1: questions before reviewing (one at a time)

Ask only what changes the output. Typical set:

1. Where will this run? (here with folder access is the default)
2. Timing: does the ticket start time mean arrival or content start?
3. Any commercial relationship (organiser, product, credits): how should it feature? (disclosed, shown as one option, or not mentioned)
4. What real examples can be drawn on? (named, anonymised, or none yet)
5. Who is in the room? (pick 2-4 personas)
6. Output: critique then build (recommended), critique only, or straight to build
7. Redesign depth: keep PowerPoint and rebuild from scratch (Andrew's default), light touch, or edit in place
8. What do the speaker notes mean to them? (on The Judgement Edge: a spoken script that makes the content land, not a handout)
9. Who leads each slide? (suggest a split per slide)
10. Biggest worries (overloaded, not practical enough, compliance depth, ticket value)

---

## 4. Stage 1: the review method

### 4.1 Fact base first, opinion second

Extract every slide's text and notes (python-pptx), render every slide (LibreOffice to PDF, then pdftoppm; contact sheets with ImageMagick `montage`). Measure:

- visible vs hidden slides; words on screen per slide (exclude footer, kicker, slide number), checked against the density rule owned by `presentation-architect`
- text-only slides; animations present (or builds faked with duplicate slides)
- smallest font size; speaker-note word counts; notes containing builder commentary ("not in the original deck", colour rationale, image briefs)
- footer slide numbers typed rather than a field (they drift)
- **timing arithmetic**: content minutes plus breaks must equal the day; then check the load inside each block (slides per minute, teaching hidden inside activity blocks)
- **promise map**: every ticket promise, where the deck delivers it, status

### 4.2 Independent walk-throughs (parallel subagents)

Write a shared `context.md` (event facts, run sheet, file list, personas, worries). Then launch in ONE message, so they run in parallel and none sees the others:

- 2-3 **persona reviewers** (for accountants: partner of a 2-20 person firm; senior manager sent by the firm; mid-tier director). Each returns: a moment log (slide + CONFUSED / OVERLOADED / BORED / SCEPTICAL / SO WHAT / ENGAGED / VALUE + why), promise check, top questions in their own voice with timing, what they would take back on Monday, strengths, ranked changes, and readability problems.
- a **technical sceptic** (statement-by-statement accuracy, exercise and scenario technical check, missing compliance content)
- a **regulatory/data verifier** (web research on every date-sensitive item, with sources, dates and status VERIFIED / SECONDARY / UNVERIFIED)

Re-verify any single load-bearing claim yourself before relying on it.

### 4.3 Synthesis: eight dimensions

1. Promise against delivery
2. Substance: strengths, weaknesses, gaps
3. Value and key messages (name 5 lines to repeat and tie each to a take-home)
4. Flow and timing (revised minute-by-minute run sheet with arithmetic; "if running late, drop in this order")
5. Questions and objections (bank with when, pre-emption, model answer of 60 words or fewer)
6. Slides: readability and visuals (a change for every slide)
7. Speaker notes (format in 6.2)
8. Knock-on changes to every linked document

Severity: Critical (damages trust/credibility), High (materially reduces value), Medium (noticeable), Low (polish).

### 4.4 The critique document

GPS-AI branded Word document via `gps-ai-document-style-system`, INTERNAL (no signature, no CTA), saved to `Reviews/`. Sections:

01 Executive summary (verdict, top 10 changes with severity and effort S/M/L, strengths to protect) - 02 How the review was done, deck in numbers, timing arithmetic, promise map - 03 Findings by dimension, revised run sheet - 04 Compliance and technical accuracy (corrections table, scenario fixes, answer-key outline, content to add) - 05 Objection bank - 06 Slide standard and change for every slide - 07 Speaker notes format and two worked examples (one teaching slide, one activity) - 08 Knock-on changes - 09 Open questions (odd number), capture templates, next step, sources.

Then post a short summary and STOP for approval.

---

## 5. Stage 2: the rebuild

### 5.1 Lock a canon file before building anything

Write `v3_canon.md`: the single source of truth every builder must follow word for word. Sections that proved necessary:

Event facts (exact times, breaks, price, seats, CPD wording, recording yes/no, follow-up offer and whether per firm or per attendee) - facilitators and lead split - exact disclosure wording - five key messages - obligations wording - safe habits - data/tool tiers - scope decision tree - insurer framing - frameworks with examples - Model Task / Human Task - checklist labels - differentiators - team rollout moves - payback data with caveats - plan method - placeholders for missing cases - exercise scenario facts with real dates and amounts - the revised run sheet - every prompt and script line used on the day, verbatim - terminology (e.g. "check-in partner" for peers vs "one 30-day check-in per firm" for the facilitator follow-up).

When anyone finds an error in the canon, fix the canon first, then every file that copied it.

### 5.2 Build in parallel

- **Deck: build it yourself** (it needs the most judgement). Rebuild from scratch in pptxgenjs using the GPS-AI build pattern and PowerPoint-safe gate in `gps-ai-brand-qa` Mode 3B and 3C. Reuse photos extracted from the old deck's `ppt/media` (compress to about 1600px JPEG).
- **Hand the documents to 3 parallel subagents**, each given the canon path, the style-system path, the credential override, the verification block, and a precise file list: (a) take-home tools, (b) the exercise pack (workbook, answer key DRAFT, model answer DRAFT, fallback pack, facilitator answers), (c) facilitator and support (run sheet with slide numbers, pre-event email, case-capture template, landing page and briefing fixes).
- Send follow-up fixes back to the same subagent with SendMessage; it keeps its build context.

### 5.3 Independent QA, then fix

A fresh subagent that built nothing runs four passes: participant walk-through of the new deck; top-10 check (RESOLVED / PARTLY / NOT); consistency of every file against the canon (facts, labels, prompts word for word, timings across deck notes, workbook and run sheet; quotes checked word for word against the source PDF); brand and finish (dashes, curly quotes, placeholders list, visual defects). Fix everything it finds, then re-check the per-block timing sums in the deck notes.

Issues this QA caught on The Judgement Edge (check for them every time):
- per-slide minutes in notes not adding up to the run-sheet blocks
- deck, workbook and run sheet describing the same activity differently (demo order, who swaps with whom, model answer on screen vs printed)
- a participant pack that contained its own answer page
- a wrong Code item number in an answer key
- a landing page overstating sources
- caveat text below 20pt
- "for the next hour" claims that did not match the timing
- "emailed within 48 hours" promised for handwritten work

### 5.4 Final sweep (run on every file)

Extract text from every docx (document, headers, footers), pptx (slides and notes), html and txt, and count: em/en dashes (U+2013/2014) = 0; curly quotes (U+2018/2019/201C/201D) = 0; US spellings; buzzwords; banned phrases for the job (on The Judgement Edge: "binding", "tool-agnostic", "Code of Conduct", old prices, old seat counts, recordings promises). List every remaining `[PLACEHOLDER]` by file for the handover. Run the PowerPoint-safe gate (`gps-ai-brand-qa` Mode 3C) on every deck.

**Curly quotes slip in through quick fixes**: never type a curly apostrophe to escape a JS single-quoted string; use `\'`. When editing an existing docx, replace curly quotes only inside `<w:t>` text nodes. Lightly edited files inherited from earlier work are the most likely to carry them.

### 5.5 Save and record

Standard workshop folder layout (Andrew-approved):

- **Main folder**: the deck to present (+ PDF), Files Overview (new version each time), landing page and briefing updates
- **Tools/**: participant handouts (workbook, templates, cards, plans, prompt library, exercise packs, model answers)
- **Facilitator/**: run sheet, answer keys, facilitator answer sheets, pre-event email (.docx and .txt), case-capture templates
- **Reviews/**: critiques and the prompts that produced them
- **Pictures/**: images

Write a new Files Overview listing where everything is and a numbered "still to resolve before the day" list. Record decisions and build lessons in the claude.ai Project doc. If the computer link drops (common), send a zip that mirrors the folder layout plus the deck, and save to the folder when it reconnects; never claim it is saved until a write succeeds.

---

## 6. Standards

### 6.1 Slides

- One idea per slide; the headline is the point (about 10 words), not a topic label
- Points per slide follow the density rule owned by `presentation-architect`; full sentences go in the notes
- Body text 20pt minimum (24pt preferred) including captions, caveats and source lines that carry meaning; nothing smaller except footer and kicker labels
- Every framework builds one element per click (Fade); no duplicate-slide fake builds
- Activity slides (amber): three numbered steps with minutes, a timer circle, what participants produce, the workbook section, and a "Larger firm?" stretch prompt
- Section dividers and breaks: navy, with "Back at [time]"
- One road diagram for the day's framework, shown once
- Stock-photo check: no cloned faces, no images that could be mistaken for the facilitators
- Close: the five key messages, one per click; one next-steps slide; one CTA with a QR code instead of a raw URL

### 6.2 Speaker notes format (every slide)

`LEAD` (Andrew or Drew) - `TIME` (minutes; must sum to the block) - `PURPOSE` (what the audience should think, feel, do) - `SAY` (natural spoken script, short sentences, `[click]` markers) - `SHOW AND CLICK` - `LAND IT` (the line to repeat) - `ASK THE ROOM` - `WHILE THEY WORK` (activities) - `IF ASKED` (question plus model answer) - `BRIDGE` (segue and hand-over line) - `SOURCE` (for any fact). No builder commentary. Keep five anchor analogies, not sixteen.

### 6.3 Exercises

- Scenario facts with real dates and amounts; client and adviser briefs on separate pages; the adviser brief never leaks the answer
- A recording-consent line modelled in any recorded role-play
- A fallback pack (transcript plus an example AI summary with deliberate errors); the answers live in a separate facilitator sheet
- A DRAFT answer key and a DRAFT model answer, both marked for the subject expert's sign-off; the model answer is printed and handed out at the swap
- A live demo before each exercise; side-by-side tool comparisons judged on stated criteria by the non-vendor facilitator
- Plan activities worked backwards (90, then 60, then 30) with a team section and a check-in partner

---

## 7. Question bank starters (adapt per audience)

Is this a sales pitch? / Which firms are these? / Does the Privacy Act apply to small firms? / My staff use free AI tools: is that a breach? / Do I need client consent; what goes in the engagement letter? / Can I record client meetings? / Does my PI cover AI errors? / Who is liable when the AI is wrong? / We already have Copilot. / Where does the vendor keep our data? / What does it cost and return? / How will juniors learn? / What about staff who will not use it? / Does APRA/ASIC apply? / Will it count for CPD? / Do we get slides and recordings?

---

## 8. Payback slide pattern

Hours saved a week x charge-out rate x 46 working weeks = capacity a year, shown as an illustration, with the ticket payback in weeks. Qualify every survey figure as a forecast or a measurement, with source and date.

---

## 9. Australian Accounting Pack (re-verify before use; status as at October 2026)

**TPB(GS) 55/2026** (final, 22 July 2026) is guidance; it creates no new obligations. Never call it "binding". Never quote it as saying AI "does not reduce or transfer professional responsibility" (it does not). Key paragraphs:
- para 8: practitioners "are still ultimately responsible for the tax agent services they provide to their clients"
- para 9: factors to consider
- paras 12-13: competency obligations
- para 16: verify throughout each step and document each step (links to s30 and s40)
- paras 19-24: confidentiality; client permission before client information goes to a third party, which can include AI tools depending on configuration; the engagement letter is one route
- para 25: due diligence
- para 26: TFN Rule
- paras 30-31: check whether the Privacy Act applies

**Code items (TASA s30-10)**, numbered correctly:
- 6: confidentiality
- 7: competent services
- 8: knowledge and skills
- 9: reasonable care with the client's affairs
- 10: reasonable care applying the tax law
- 12: advise clients of their rights and obligations
- 13: PI insurance

Item 10 is NOT CPE. Say "Code of Professional Conduct", never "Code of Conduct".

**Code Determination 2024**: s15 false or misleading statements; s30 records (prompts, outputs and verification notes are part of the record; 5 years); s35 supervision and competence of people working on your behalf; s40 documented, enforced quality management (the hook for an AI policy); s45 keeping clients informed.

**Privacy**:
- small business exemption ($3m), but the TFN Rule binds every TFN recipient
- AML/CTF Tranche 2 from 1 July 2026 brings designated-service information under the Privacy Act regardless of size
- statutory privacy tort from 10 June 2025
- APP 1 automated-decision transparency from 10 December 2026 (APP entities)
- Tranche 2 reform at exposure draft (Aug-Sep 2026; does not remove the exemption)
- OAIC guidance on commercially available AI products (Oct 2024, updated Jan 2025)
- APP 8 cross-border disclosure for offshore tools

**Recording**: WA Surveillance Devices Act 1998 s5 generally needs the consent of every principal party; get consent at the start and note it on the file. Other states differ.

**Scope decision tree**:
- SMSF or financial product advice needs an AFSL (ASIC); SMSF accounting alone does not
- registered SMSF or company auditors: ASIC
- AML/CTF designated services: AUSTRAC from 1 July 2026
- APRA-regulated clients: contractual CPS 230/234, not a direct APRA relationship

**Professional standards**:
- APES 110 technology revisions, effective 1 January 2025
- APES 305 (engagement terms)
- APES 320 (quality management)
- APESB Technical Alert on AI (October 2025)

**CPD**:
- CPA Australia and CA ANZ: 120 hours a triennium, minimum 20 a year
- TPB CPE: tax agents 120 hours over 3 years (minimum 20 a year), relevant to services provided
- Say "[n] hours of structured learning; record it under your body's rules"
- Do not claim accreditation unless confirmed

**PI**: present insurer questions about AI as an emerging trend; PI generally responds to the professional failure; minimum cover starts at $2m and rises with fees and services.

**Tax currency**: the Treasury Laws Amendment (Tax Reform No. 1) Act 2026 replaces the 50% CGT discount with indexation plus a 30% minimum tax for gains accruing after 1 July 2027 (ATO page updated 29 June 2026). This is ideal for demonstrating confident hallucination by AI tools trained before mid-2026.

**Adoption data used**:
- ABS (25 June 2026): 24% of professional services businesses used AI in 2024-25
- CPA Australia Business Technology Report 2025: 71% plan to increase AI use in 2026
- Thomson Reuters Future of Professionals 2025: about 5 hours a week expected saving, a forecast

**Government**: Guidance for AI Adoption (National AI Centre, 21 October 2025, six practices) supersedes the Voluntary AI Safety Standard in practice; the National AI Plan (December 2025) paused mandatory guardrails.

---

## 10. Reusable assets from The Judgement Edge

Prompts (verbatim in that project's canon): assumptions prompt, research prompt (primary sources, section numbers, currency date, flag 2026+ changes, list uncertainties), red-team prompt, recording-consent line. Exercise: the Ellison CGT scenario (former home rented since 2019, renovation while tenanted, incorrect immediate deductions, sale either side of 30 June 2027). Templates: case capture (firm profile, friction, what they tried, what happened in numbers, what went wrong, lesson, permission).

---

## Skill record
- Version: 1.1 (9 October 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0
- Full history: Notion > Skills Register > gps-ai-workshop-review-rebuild
- Recent changes (last 3):
  - 1.1 (9 Oct 2026): description now has triggers and not-for lines; slide density follows presentation-architect instead of its own 25-word rule; Skill record added
  - 1.0 (Oct 2026): review and rebuild method proven on The Judgement Edge