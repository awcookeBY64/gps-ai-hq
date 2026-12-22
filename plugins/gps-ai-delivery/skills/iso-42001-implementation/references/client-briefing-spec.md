# GPS-AI ISO/IEC 42001 Client Briefing - Production Reference

## Overview

This reference file specifies the content structure, section by section, and the production
instructions for the GPS-AI ISO/IEC 42001 Client Briefing document.
The briefing is the primary business development and client education artefact for
Andrew Cooke's ISO/IEC 42001 practice.

When a user requests "create the client briefing", "produce the ISO 42001 briefing",
"build the accounting briefing", or any variant of producing this report as a Word
document, read this file in full and follow the production instructions exactly.

---

## Contact Details

Take Andrew's name, title, credentials, email, booking link, website and location from `gps-ai-contact-and-cta-standards`; never retype them and never use placeholder text. Andrew's credentials print as the Medium form (Section 2) whole, credentials line then keynote list, in the closing signature block (`comp.signatureBlock()`, which reads it through `gps-ai-document-style-system` `scripts/bio.js`); the standard cover carries his name and title only (Andrew, 13 Nov 2026). Do not print his phone number in this document. The booking link is the main way in. Other facts for this document: virtual delivery available nationally.

---

## Document Identity

| Element | Value |
|---|---|
| Document type | Confidential Client Briefing |
| File name | ISO-42001-AI-Governance-Briefing-[Sector]-[ClientName].docx |
| Look | `gps-ai-document-style-system`, exactly as every other GPS-AI Word document (Andrew, 13 Nov 2026): its page setup, Calibri, sizes, colours, cover, header and footer |

---

## Look: one rulebook

This briefing has no palette, font, page size, margins or header and footer of its own. Build it with `gps-ai-document-style-system` (`brand.js` for colours and sizes, `components.js` for text, headings, callouts and tables, `document.js` for the cover, header and footer); that skill is the only written home for the Word rules, and `gps-ai-html-design-system` Section 4 owns the contrast table and the status colours. Colour names below map to `brand.colors`: navy-light `navyLt`, amber-light `amberLt`, good `statusGood`, caution `statusCaution`, problem `statusProblem`; the rest (navy, teal, amber, body, muted, rule) as written. Never type a hex value into this build.

- **Page:** the style system's A4 page and margins. Every full-width table's column widths add up to the content width, 9026 DXA (`brand.page.content`).
- **Text sizes:** the style system's sizes (`brand.size.body`, `brand.size.table` and its heading sizes). Where this spec says "lead paragraph" it means navy text at the Heading 3 size (`brand.size.h3`), not bold. "Large bold" tile figures are `brand.size.h1`, bold; banner titles are `brand.size.h3`, bold.
- **Tables:** `comp.table()` where cells are plain text (navy header row with white bold text, white and navy-light banded rows, borders in the `rule` colour). Tables with coloured cells are built by hand to the same rules (style system, Components: Tables, and Text on pale fills): text on navy-light or amber-light is navy or body, never teal, amber or muted; teal text only in white cells.
- **Priority and status (Andrew, 13 Nov 2026):** Critical in the problem colour, High in the caution colour, Medium in plain body text, always bold and always with the word printed, so the meaning never rests on colour alone. The good colour is used only for the GPS-AI approach. No pale red, orange or green row fills.
- **Coloured number and banner cells:** navy or teal fill with white bold text; amber fill with navy bold text; problem or caution fill with white bold text. Amber is never a fill behind body text (brand QA C3).

---

## Cover, Header and Footer

Use `doc.createDocument()` with the standard cover (`coverPageReport`, which carries the white reverse logo):

- `title`: `['ISO/IEC 42001', 'AI Management System']`
- `documentLabel`: `Confidential briefing for [Client or sector name]` (printed in amber, which passes on navy)
- `description`: `What it is, why it matters, and what your firm must do now`
- `date`: `[Month Year]`
- The cover's name, title, business and location lines come from the style system; Andrew's credentials (the Medium form) print whole in the closing signature block (Appendix).
- `headerLeft`: `GPS-AI - ISO/IEC 42001 AI Governance Briefing`; `headerRight`: `[Sector] - Confidential`
- `copyright: true`: the standard footer (the contact skill's Block D line, no phone, with the page number) plus the copyright default from `gps-ai-contact-and-cta-standards` Section 1, printed by `document.js` (Andrew, 13 Nov 2026).

---

## Document Structure - Complete Section Map

### Cover Page

The standard cover above; no other content on it.

---

### Executive Summary (page break before)

Heading 1 "Executive Summary" (`comp.h1`).

**Three metric tiles** (one row, three equal cells of 3008, 3009 and 3009 DXA, borders in the `rule` colour):
- Tile 1 (navy-light): "2023" - navy, large bold; "Year Published" - navy bold; caption - body italic
- Tile 2 (navy-light): "80%" - navy, large bold; "People & Psychology" - navy bold; caption - body italic
- Tile 3 (amber-light): "90" - navy, large bold; "Days to Foundation" - navy bold; caption - body italic

**Intro sentence** (body italic): what the briefing covers and who it was prepared for, including the client descriptor (for example "a 20-staff accounting practice").

**Lead paragraph** (navy, `size.h3`): establishes the core problem immediately.

**Body paragraphs** (2): current risk statement + what ISO 42001 provides.

**H2: "What This Briefing Covers"**
Seven bullet points, one for each of the seven sections.

**H2: "The Three Things You Need to Know"**
Three-row table (650 DXA number cell + 8376 DXA content cell; content cells white, navy bold statement then body text):
- Row 1: number "1" on a problem fill, white bold | Critical risk statement + explanation
- Row 2: number "2" on a caution fill, white bold | Financial case statement + explanation
- Row 3: number "3" on a teal fill, white bold | Opportunity statement + explanation

---

### Section 1: What Is ISO/IEC 42001? (page break before)

`comp.sectionHeader(1, 'What Is ISO/IEC 42001?')`; Sections 2 to 7 open the same way.

**Lead**: What it is, the ISO 9001/27001 analogy, when published.

**H2: "What ISO/IEC 42001 Is NOT"**
Five bullet points on what it is not.

**H2: "How the Standard Is Structured"**
One paragraph on Annex SL.

**Seven-row table** (Clause | Title | What It Means for Your Practice):
- Column widths: 840, 2040, 6146
- Header row navy, white bold; data rows banded white and navy-light
- Clause and Title cells: navy bold
- Each row translates the clause into plain language for the sector

**H2: "Annex A - The 38 Governance Controls"**
One paragraph explaining Annex A and the SoA mechanism.

**GPS-AI Philosophy callout**: `comp.tealCallout(lines, 'The GPS-AI philosophy on ISO/IEC 42001')`, body text explaining governance as an accelerator.

---

### Section 2: Why This Matters Now (page break before)

**Lead**: AI adoption outpacing governance.

**H2: "The AI Reality in Your Practice"**
One body paragraph on inventory findings.

**Three-column table** (AI Tool | How It's Used | Governance Status), five rows:
- Column widths: 3150, 2960, 2916
- Tool cells: navy bold
- Status cells: "Ungoverned" variants in the problem colour, bold, with the word

**H2: "Five Reasons This Is Urgent"**
Five H3 sub-sections, each with one substantive paragraph:
1. Regulatory obligations already exist - and are being engaged today
2. Professional indemnity exposure is growing
3. Client expectations are shifting - now
4. Competitive differentiation is available - but time-limited
5. Regulation is coming - regardless of voluntary posture

---

### Section 3: The Regulatory Landscape (page break before)

**Lead**: Complex professional regulatory framework; ISO 42001 makes compliance systematic.

**H2: "Professional Body Obligations"**

**H3: "CA ANZ - Chartered Accountants Australia and New Zealand"**
Body paragraph + five-row table (Principle | How AI Use Creates an Obligation):
- Column widths: 1850, 7176
- Five CAANZ principles: Integrity, Objectivity, Competence & Care, Confidentiality, Professional Behaviour

**H3: "CPA Australia"**
Body paragraph + three or five bullets, whichever the content needs (odd-numbered lists only; Andrew, 13 Nov 2026).

**H3: "Institute of Public Accountants (IPA)"**
One body paragraph.

**H2: "Tax and Revenue Obligations"**

**H3: "Tax Practitioners Board - Code of Professional Conduct"**
Body + four-row table (Code Provision | Obligation | AI Risk):
- Column widths: 1670, 2040, 5316
- Provisions: s30-10(1) Honesty, s30-10(5) Confidentiality, s30-10(7) Competence, s30-10(8) Supervision

**H3: "Australian Taxation Office"**
Body + three bullets (TFN protection, lodgment responsibility, record-keeping).

**H2: "Privacy and Data Protection Obligations"**

**H3: "Privacy Act 1988 (Cth) and Australian Privacy Principles"**
Body + five-row table (Principle | Obligation | Risk Scenario):
- Column widths: 1110, 2780, 5136
- APPs: 1 (transparency), 3 (lawful collection), 6 (use/disclosure), 8 (cross-border), 11 (security)

Body paragraph on Privacy Act reform proposals.

**H2: "Corporate and Financial Services Obligations"**
Two H3 sections:
- Corporations Act 2001 (s.180, s.181) - one body paragraph: the two directors' duties (care and diligence; good faith) in one plain sentence, then what they mean for AI decisions; no list (Andrew, 13 Nov 2026)
- ASIC Guidance - one body paragraph

**H2: "Regulatory Obligations Summary"**
Nine-row master table (Regulator | Key Obligation | Primary ISO 42001 Control | Risk Level):
- Column widths: 1850, 4210, 1670, 1296
- Risk Level cells: Critical, High or Medium, coloured by the priority rule above
- Rows: CA ANZ, CPA, IPA, TPB, Privacy Act, ATO, Corporations Act, ASIC, EU AI Act

---

### Section 4: Your Current Governance Position (page break before)

**Lead**: Assessment basis and framing (not a judgement).

**H2: "Overall Maturity Assessment"**
Three-tile table (same cell widths as the Executive Summary tiles, all navy-light):
- Tile 1: maturity score - large bold, with its label
- Tile 2: maturity band - large bold, with its label
- Tile 3: gap count - large bold, navy, with its label
- Score and band take the colour of the result by the priority rule above: problem for a Critical result, caution for High, body text for Medium or better

**H2: "Clause-by-Clause Scorecard"**
Seven-row table (Clause | Governance Area | Rating | What This Means in Practice | Priority):
- Column widths: 1000, 2400, 1000, 2910, 1716
- Rating and Priority cells: by the priority rule above (Critical, High, Medium)
- "What This Means" in body italic - plain English translation

**H2: "Key Control Gaps - Annex A Sample"**
Eight-row table (Control | Title | Status | Gap Description):
- Column widths: 1300, 2400, 1100, 4226
- Status: "None" in the problem colour, "Partial" in the caution colour, both bold
- Controls: A.2.1, A.2.2, A.3.1, A.5, A.7, A.8.4/5, A.9.2, A.10

---

### Section 5: Implications and Impact (page break before)

**Lead**: Framing paragraph - this is a typical starting position.

**Five H2 sections** (one paragraph each):
1. Client Confidentiality - Current Breach Risk
2. Professional Indemnity - Measurable Exposure
3. Competitive Position - Time-Limited Opportunity
4. Regulatory Preparedness - Inevitable Requirement
5. Staff Exposure - Underestimated and Unfair

**Financial case callout**: `comp.tealCallout(lines, 'The financial case in plain terms')`: $25K-$40K governance vs. 10× that for a claim.

---

### Section 6: Your 90-Day Action Plan (page break before)

**Lead**: GPS-AI does the heavy lifting, partners provide context and approval.

**Body**: What the firm will have at Day 90.

Each phase opens with a full-width, one-cell banner (9026 DXA) holding the phase title in bold. Phase 1's subtitle follows as a body paragraph.

**Phase 1 banner** (navy fill, white bold): "Phase 1: Days 1-30 - Governance Foundation"
Subtitle: "Establish the structure, create the policies, get governance on the agenda"

**Phase 1 table** (# | Action | Who Leads | GPS-AI Involvement):
- Column widths: 560, 3700, 2320, 2446
- Number cells: navy fill, white bold
- Action cells: navy bold title + body description
- GPS-AI cells: navy bold heading + body italic effort estimate
- Four actions: AI Council, AI System Inventory, Internal AI Use Policy, Staff Communication

**Phase 2 banner** (teal fill, white bold): "Phase 2: Days 31-60 - Policy and Public Commitment"

**Phase 2 table** (same structure):
- Number cells: teal fill, white bold
- Four actions: AI Policy (public), Client Disclosure Approach, ASIA × 3, Risk Register Integration

**Phase 3 banner** (amber fill, navy bold): "Phase 3: Days 61-90 - Controls, Capability, and First Review"

**Phase 3 table** (same structure):
- Number cells: amber fill, navy bold
- Four actions: Supporting Policies, Staff Awareness Training, SoA Scoping Workshop, First Management Review

**H2: "What You Will Have at Day 90"**
Ten-row table (01-10 | Deliverable description):
- Column widths: 650, 8376
- Number cells: teal fill, white bold
- Description cells banded white and navy-light

---

### Section 7: About GPS-AI and Your Next Step (page break before)

**Lead**: GPS-AI specialist practice introduction.

**H2: "About Andrew Cooke"**
Nine-row table (Credential | Value):
- Column widths: 2220, 6806
- Label cells: navy-light, navy bold
- Rows: Credential, Education, Experience, Specialisation, Methodology, Philosophy, Sector Focus, Location, Published
- Credential, Education, Experience, Location and Published from `gps-ai-contact-and-cta-standards` (Sections 1 and 2), never retyped; Methodology, Philosophy and Sector Focus from `gps-ai-42001-methodology.md`

**H2: "What Makes GPS-AI Different"**
Header row + six-row comparison table:
- Column widths: 4513, 4513
- Header row navy, white bold: "How Most Consultants Approach This" | "The GPS-AI Approach"
- Left cells: body text (the usual approach)
- Right cells: bold, in the good colour (the GPS-AI approach)
- Rows banded white and navy-light
- Six contrasts: documentation-first, certification goal, enterprise frameworks, IT ownership, generic templates, fear-based

**H2: "Engagement Options"**
Five-row table (Engagement | What's Included | Investment Range):
- Column widths: 2410, 4070, 2546
- Engagement cells: navy bold
- Investment cells: navy bold
- Five options: Discovery (complimentary), Partners Briefing ($2.5K-$3.5K), Gap Assessment ($5K-$8K), 90-Day ALIGN ($25K-$40K), Monthly Retainer ($3K-$5K/month)

**H2: "Your Next Step - Three Options"**
Three-row table (650 DXA letter cell + 8376 DXA title and description, navy bold title then body text):
- A: navy letter cell, white bold + navy-light content - Discovery Session (complimentary)
- B: teal letter cell, white bold + navy-light content - Partners' Briefing
- C: amber letter cell, navy bold + amber-light content - Gap Assessment

**H2: "Contact Andrew Cooke"**
Six-row table (Label | Value):
- Column widths: 2220, 6806
- Label cells: navy fill, white bold
- Value cells: banded white and navy-light, navy bold
- Rows: Booking link, Email, Website, LinkedIn, Location, Availability (booking first, as `gps-ai-contact-and-cta-standards` Section 5 requires; all values from that skill)

---

### Appendix: Key Terms Explained (page break before)

Heading 1 "Appendix: Key Terms Explained". One body paragraph intro.

Thirteen-row glossary table (Term | Plain English Explanation):
- Column widths: 2410, 6616
- Term cells: navy bold
- Definition cells: banded white and navy-light
- Terms: AIMS, ASIA, Annex A Controls, AI Council, AI Policy, Internal AI Use Policy, SoA,
  ALIGN→PROVE→SCALE, Maturity Scale, APPs, Third-Party AI, EU AI Act, Professional Indemnity

**Disclaimer paragraph** (`comp.caption`): not legal advice, confirm obligations with professional advisers.

**Close**: `...comp.signatureBlock()` then `...comp.closingCTA()` (style system quality standard 3: client-facing documents end this way). The signature block prints Andrew's name, title, the Medium form whole (credentials, then keynote list), email, website and location.

---

## Production Instructions

### How to build it
Build with `gps-ai-document-style-system`: its import snippet, `doc.createDocument()` with the cover, header and footer settings above, its components, and its quality standards. Read the `docx` skill's SKILL.md as well for the library itself. For tables, follow the style system's Tables rule and brand QA's build-script checks. Three tables carry deliberate fills instead of banded rows (the metric tiles, The Three Things You Need to Know, and Your Next Step): brand QA C5 warns on them, which is expected.

### Variable substitution required
Before generating, confirm and substitute:
- `[SECTOR]` - the client's industry sector (default: "Australian Accounting Practices")
- `[CLIENT_NAME]` - firm name if known, or generic sector description
- `[STAFF_COUNT]` - firm size (default: "20 Staff")
- `[MONTH_YEAR]` - current month and year
- `[MATURITY_SCORE]` - from gap assessment if run (default: 1.1 / 4.0)
- `[MATURITY_BAND]` - from gap assessment (default: Initial)
- `[GAP_COUNT]` - number of critical gaps (default: 5)
- All contact details from the Contact Details table above

### Sector adaptation
The regulatory section (Section 3) must be adapted per sector. Current sector packs:
- **Accounting** (complete): CA ANZ, CPA, IPA, TPB, ATO, Privacy Act, Corporations Act, ASIC
- **Manufacturing** (adapt): WHS Act, ISO 9001, product liability, OT integration
- **Local Government** (adapt): GIPA, Anti-Discrimination Act, AIA, Ombudsman oversight
- **Education/TAFE** (adapt): ASQA, student data, Privacy Act, academic integrity

### Quality gates before presenting
- [ ] All contact details confirmed and correct
- [ ] All placeholder text removed
- [ ] Sector name consistent throughout
- [ ] The style system's verification passed, the file rendered and every page looked at (the verification's copyright line shows the current year: this briefing carries it, Andrew 13 Nov 2026)
- [ ] Pandoc content check shows no empty table cells
- [ ] File named correctly: ISO-42001-AI-Governance-Briefing-[Sector]-[Client].docx
- [ ] `gps-ai-brand-qa` Mode 2 (Word) passed

---

## Engagement Pricing Reference

| Engagement | Included | Investment |
|------------|----------|------------|
| Discovery Session | 2-hour context and gap discussion | Complimentary |
| Partners Briefing | 1-hour structured presentation to leadership | $2,500-$3,500 + GST |
| Gap Assessment | Full maturity assessment, report, roadmap | $5,000-$8,000 + GST |
| 90-Day ALIGN Foundation | Full 12-action implementation plan | $25,000-$40,000 + GST |
| Monthly Retainer (PROVE) | Ongoing implementation, training, audit prep | $3,000-$5,000/month + GST |

---

## Mode 8 - Client Briefing (Word Document)
*Added to the skill's mode table*

**Trigger phrases:** "create the client briefing", "produce the ISO 42001 briefing",
"build the accounting briefing", "client-ready briefing document", "briefing report",
"produce the briefing for [sector/client]"

**Load:** This file (client-briefing-spec.md) + australian-regulatory-context.md + gps-ai-42001-methodology.md

**Process:**
1. Read this file completely
2. Confirm or collect: sector, client name, staff count, contact details
3. Read `gps-ai-document-style-system` and the docx skill's SKILL.md
4. Build the Word document following the section map above, with the style system
5. Run the style system's verification, render the file and look at every page; then `gps-ai-brand-qa` Mode 2
6. Present to Andrew

**Key principle:** This is a premium business development document. It must be polished,
complete, and ready to hand to a prospect without any further editing.
