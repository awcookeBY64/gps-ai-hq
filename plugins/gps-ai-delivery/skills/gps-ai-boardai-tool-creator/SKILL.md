---
name: gps-ai-boardai-tool-creator
description: "Reviews, fixes and builds the branded one-page .docx companion tools for GPS-AI's Board AI Video Series (its 19 checklists, scorecards, templates and registers), using the fixed Board AI master template. Use when Andrew asks to fix, update, redo or check a Board AI tool, rebuild one from a different source PDF, or build the tool for Video X of the Board AI series. Not for multi-format toolkits, course companion tools or the AI Vendor Assessment Kit (gps-ai-toolkit-builder), a single gated lead magnet (gps-ai-lead-magnet-builder), diagnostic apps (netlify-diagnostic-app-builder), proposals (proposal-generator), presentations (presentation-architect), role stream documents (gps-ai-role-stream-builder) or a one-off GPS-AI Word document (gps-ai-document-style-system)."
---

# GPS-AI Board AI Video Series - Companion Tool Creator

Produces and maintains the GPS-AI branded .docx companion tools for the 26-video Board AI governance series. Every tool follows the seven-section master template defined in `GPS-AI_BoardAI_Tool_Master_Specification_v1.0.docx`. The output stays a branded .docx, not Claude's Docs type, because the point is a fixed, printable board template that looks the same across all 19 tools.

As at October 2026 the series tools are nearly all built, so most requests are fixing or redoing an existing tool; building one is still possible. Deliver the tool asked for; if a better approach exists, say so in one line and carry on as asked.

---

## Section 1 - Operating modes

| Mode | Use when | Output |
|------|----------|--------|
| **REVIEW** | An existing tool needs fixing, updating, redoing or checking against the master template | Revised .docx tool |
| **BUILD** | A tool is built from its source PDF (one or several; build them one at a time) | Finished .docx tool |

---

## Section 2 - Before you start

1. Read the `docx`, `gps-ai-document-style-system` and `gps-ai-contact-and-cta-standards` skills. The contact skill supplies the footer name, title, email and website; the generator reads them from it at build time.
2. Get the source PDF for the video (file names in Section 3). Ask Andrew to attach it, or find it in his connected folders (`gps-ai-filing-system` says where project files live). If the tool content is still unclear after the PDF, ask for the video script for that priority batch (files named `board-ai-video-scripts-*.docx`).
3. REVIEW mode: also get the existing tool .docx (and its build script, if Andrew has it).

If the source PDF cannot be found, stop and ask Andrew for it: every Section 4 item must come from the source.

---

## Section 3 - Tool inventory (all 19 tools)

All tools are board-use flagged, so all carry the template's Section 6 (board meeting prompt). Source: `gpsaiboardaivideomastertable.xlsx`.

| Video | Tool Name | Type | Source PDF |
|-------|-----------|------|------------|
| 03 | FAR-AI Accountability Register Template | Register | 03TheFinancialAccountabilityRegimeandAI.pdf |
| 04 | Privacy Act ADM Board Action Checklist | Checklist | 04TheDecember2026PrivacyActDeadline.pdf |
| 05 | ASIC AI Evidence Standards Checklist | Checklist | 05ASICsAIExpectations.pdf |
| 07 | AI Risk Framework Extension Guide | Template/Guide | 07WhyAIRiskIsCategoricallyDifferent.pdf |
| 08 | Agentic AI Authority Limits Framework Template | Template | 08AgenticAI.pdf |
| 09 | AI Cyber Risk Governance Checklist | Checklist | 09FrontierAIandCyberRisk.pdf |
| 13 | AI Risk Appetite Statement Template | Template | 13__SettingAIRiskAppetite.pdf |
| 14 | Third-Party AI Vendor Assessment Checklist | Checklist | 14ThirdPartyandSupplierAIRisk.pdf |
| 15 | Ethical AI Position Statement Template | Template | 15__AIEthicsatBoardLevel.pdf |
| 16 | Board AI Governance Maturity Self-Assessment | Scorecard | 16__BuildingtheAIReadyBoard.pdf |
| 17 | Audit Committee AI Mandate Review Template | Template | 17__TheAuditCommitteeandAI.pdf |
| 18 | AI Incident Response Protocol Template | Template | 18__WhenAIGoesWrong.pdf |
| 19 | AI Strategy Evaluation Scorecard | Scorecard | 19__EvaluatingManagementsAIStrategy.pdf |
| 20 | GenAI Governance Policy Template | Template | 20__GenerativeAI.pdf |
| 21 | Board Human Capital AI Oversight Framework | Template | 21__TheHumanDimensionofAI.pdf |
| 23 | AI Procurement Approval Checklist | Checklist | 23AIProcurementGovernance.pdf |
| 24 | D&O Insurance AI Coverage Review Checklist | Checklist | 24AIandDirectorsInsurance.pdf |
| 25 | EU AI Act Scope Assessment Template | Template/Register | 25TheEUAIAct.pdf |
| 26 | Board Chair AI Governance Checklist | Checklist | 26TheBoardChairandAI.pdf |

The Video 14 Third-Party AI Vendor Assessment Checklist is a Board tool and stays here. The AI Vendor Assessment Kit is a separate multi-format kit owned by `gps-ai-toolkit-builder`.

---

## Section 4 - Workflow

### Step 1 - Identify the tool
Match the request to the inventory (tool name, video number, type) and confirm the match with Andrew if the request is ambiguous.

### Step 2 - Read the sources
From the source PDF, extract:
- the core governance framework, with the count the video teaches (e.g. five dimensions, six characteristics, four pathways, three ownership areas). A Board AI tool keeps the source video's framework counts: this is source fidelity, not a new GPS-AI framework, so the odd-numbers rule does not regroup it;
- every specific item the tool should contain (criteria, checklist items, template fields, scorecard rows);
- the governance question the tool helps the board answer;
- any regulatory anchors (APRA, s180, Privacy Act, ISO 42001, CPS 230) and their dates.

REVIEW mode: read the existing tool's text, compare it with the source PDF and the rules in Sections 5 and 8, and list what needs fixing before changing anything.

### Step 3 - Draft the four variable sections (before any code)
Draft all four in plain text first. If content is uncertain, confirm it with Andrew before generating the file.

**Section 2 - Purpose Statement (two sentences, max 50 words):**
- Sentence 1: "This tool is a [form]..." - what it is
- Sentence 2: "Completing this tool enables..." - the governance outcome

**Section 3 - Instructions for Use (three bullets, max 20 words each):**
- WHEN: a specific trigger condition (a governance event, not "whenever relevant")
- WHO: a governance role (committee, chair, all directors, company secretary)
- WHAT NEXT: where the completed tool goes and what it triggers

**Section 4 - Tool Content:** built from the source PDF in the format for the tool type (Section 5). Every row, criterion or field comes from the source; no invented items.

**Section 6 - Board Meeting Prompt (max 40 words):**
"Use this [tool type] to open a conversation about [specific topic] at your next board meeting. Ask the board: [one sharp governance question.]" The question is specific to this tool, not generic.

### Step 4 - Check dated claims
Send any dated or regulatory claim in the draft (for example the Video 04 Privacy Act deadline) to `citation-currency-checker` before delivery. If something has been superseded, flag it to Andrew with what changed; do not silently alter the source content.

### Step 5 - Generate the .docx
See Section 6.

### Step 6 - Validate
See Section 7. Then hand the file to `gps-ai-brand-qa` Mode 2, which checks Board AI tools against this skill's master template (a named exception) while still checking voice, British English, banned words, signature phrases and dashes in full.

### Step 7 - Deliver
Save the file in the working folder and send it with `SendUserFile`. Confirm with Andrew before overwriting an existing tool file on his computer. Tell Andrew in one plain line what was built or fixed; the file speaks for itself.

---

## Section 5 - Section 4 content standards by tool type

### CHECKLIST
Two-column table. Column 1 (checkbox): 360 DXA, each cell "[ ]". Column 2 (item): 8712 DXA. Full-width navy header row. White / light (#F4F6F9) alternating rows. All cells bordered (single, 4pt, #DDE3EC). Group items by category using sub-header rows (navy, white text, no checkbox).

### SCORECARD (Scorecard type)
Four-column table. Headers: "Criterion" | "Requires attention (1-2)" | "Developing (3-4)" | "Strong (5)". Navy header row. Each row is one assessable criterion drawn from the source PDF. White / light alternating. 5-8 criteria maximum for single-page fit.

### TEMPLATE (statement, policy, protocol, framework)
Structured bordered tables with navy header rows (white, bold) and white / light alternating body rows. Each table corresponds to one structural element of the document (e.g. "No-Go Zones" | "Conditions of Use" | "Oversight Requirements" for the Ethical AI Position Statement Template). Placeholder instructional text in muted italic in each cell.

### REGISTER / MAPPING TOOL
Three-to-four column table. Column headers name the mapping relationship (e.g. "AI System" | "FAR Accountable Person" | "Accountability Statement Updated" | "Reviewed Date"). 5-8 data rows with placeholder text. Navy header row. White / light alternating rows. All cells bordered.

### TEMPLATE / GUIDE (multi-section document)
A series of named tables, one per section of the guide. Each table has a full-width navy header row naming the section, then rows for the content fields within it. Keep to 2-4 tables for single-page fit.

---

## Section 6 - Generator script

`scripts/generate-tool.js` holds the whole shipped template: header, footer, teal board-meeting band, version log, page setup and helpers. Only `TOOL_CONFIG` and `buildSection4()` change per tool.

1. In a working folder: `npm init -y && npm install docx` (docx v9).
2. Copy `scripts/generate-tool.js` from this skill's folder into the working folder.
3. Fill in `TOOL_CONFIG` from the Step 3 draft. Leave `versionDate` as `null` to stamp today's date; set it only to keep an existing tool's date.
4. Replace `buildSection4()` with the tool's content in the Section 5 format. The example inside it is a two-group checklist.
5. Run `node generate-tool.js [output-folder]` (default: the current folder).

The footer's name, title, email and website are read from `gps-ai-contact-and-cta-standards` Section 1 at build time, and the copyright year is the current year, so nothing in the footer is typed by hand. If the script cannot find the contact skill, set `GPSAI_CONTACT_SKILL` to the path of its `SKILL.md`. The contact skill does not set a copyright form, so the shipped "© GPS-AI [year]. All rights reserved." line stays.

REVIEW mode with no build script: rebuild the tool with the generator, carrying over the existing tool's content and fixing what Step 2 found.

---

## Section 7 - Validation checklist

Run `python3 scripts/validate_tool.py <path-to-tool.docx>` (from this skill's folder). It runs ten checks: valid file, navy header, amber tool name in the header, footer email and website (read from `gps-ai-contact-and-cta-standards`), teal section labels, teal board-meeting band, WHEN/WHO/WHAT NEXT labels, no em or en dashes, no bare mailto links. Do not deliver until all ten pass.

Then render the file to PDF and look at it: confirm it fits one page (or the two pages Andrew approved) with nothing split or cut off.

---

## Section 8 - Rules

**Content rules:**
- Every Section 4 item comes from the source PDF; no invented criteria.
- Section 2: exactly two sentences, max 50 words, no bullets, begins "This tool is a...".
- Section 3: exactly three bullets, max 20 words each, bold WHEN/WHO/WHAT NEXT labels.
- Section 6: present in all 19 tools (all are board-use flagged).
- Section 7: always the last body element, marked INTERNAL USE ONLY.

**Design rules (the shipped Board AI look; keep it as is):**
- Header pattern: one navy three-cell table - "GPS-AI" in white over "Board AI Video Series" in teal (left), tool name in amber 16pt (centre), video number and version date in white (right).
- Footer: three centred white lines on navy - name and title, email and website, copyright with the current year.
- Calibri throughout.
- Amber (#F5A623) in the header only, never on white or light backgrounds, because it fails contrast there.
- Hyphens, never em or en dashes.
- British English throughout (organisation, recognise, practise as a verb, adviser).
- No bold body text for emphasis; restructure the sentence instead.
- The footer is the same on every tool.

**Node docx rules (each prevents a file Word cannot open or a broken layout):**
- Never use `PageNumber()` or `PageNumberElement()`; use `new SimpleField('PAGE')` if a page number is needed.
- Include `numbering: { config: [...] }` in every Document.
- No `\n` inside a TextRun; use separate Paragraph elements.
- `ShadingType.CLEAR`, never `ShadingType.SOLID`.
- Tables need dual widths: the `columnWidths` array and a `width` on each cell.
- Table width equals the sum of `columnWidths`.

**Delivery rules:**
- Single-page target: flag to Andrew before building any tool that needs page 2.
- Output filename format: `GPS-AI_BoardAI_VXX_[ToolNameSlug]_v1.0.docx`.

---

## Section 9 - Common tool patterns (quick reference)

**Checklist with category groups** (Videos 04, 05, 09, 14, 23, 24, 26): navy sub-header rows inside the checklist table act as category dividers, spanning both columns with navy fill and white bold text. Group items logically from the source PDF (e.g. "Pre-Deployment" / "Ongoing Monitoring" / "Governance Trail" for the ASIC checklist).

**Two-page template documents** (Videos 13, 15, 17, 18, 20): if content genuinely needs a second page, flag to Andrew first. When approved, add a PageBreak paragraph between page 1 and page 2 content; the header and footer repeat automatically.

**Scorecard with narrative rows** (Videos 16, 19): after the four-column scorecard table, add a "Board Assessment Notes" free-text row spanning all columns, with a light fill and extra height (minimum row height on the TableRow if needed) for handwritten notes at board meetings.

**Register/mapping tools** (Video 03): each register row is one AI system or accountability item. 8-10 placeholder rows with instructional italic text. A "How to use this register" note in muted italic above the table.

**Multi-section framework templates** (Videos 08, 21, 25): a separate titled table for each section or dimension of the framework, using the standard navy header row pattern. Keep each table to 4-6 rows for single-page fit.

## Skill record
- Version: 2.0 (12 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 17)
- Full history: Notion > Skills Register > gps-ai-boardai-tool-creator
- Recent changes (last 3):
  - 2.0 (12 Oct 2026): description narrowed to the Board AI Video Series with not-for lines; REVIEW mode leads, BATCH folded into BUILD; generator and validator moved to scripts/ with output path as an argument (header bracket typo fixed); footer contact details read from gps-ai-contact-and-cta-standards, copyright year and version date computed; dated claims through citation-currency-checker; brand QA named exception and source framework counts recorded; stale paths and present_files removed
  - 1.0 (20 May 2026): seven-section master template, 19-tool inventory, inline generator and ten-check validator
