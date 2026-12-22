---
name: document-formatting-branding
description: "Builds and fixes branded Word files for VET courseware, for any course: learner workbooks, facilitator guides, session plans, assessment tools, mapping matrices in Word and other unit documents. Holds one brand pack per course (the HLA brand pack for all three Human-Led Leadership levels), the build and patch method on top of the docx skill, and the document check before delivery. Use when building, fixing, re-branding on request or finalising a VET courseware document for HLA (52939WA, 52933WA, 52938WA), Thinking Alongside AI or another VET course. Not for other GPS-AI Word documents such as proposals, reports or toolkit guides (gps-ai-document-style-system), the HLA build plan or artefact set (hla-course-builder), teaching content (learning-resource-developer), mapping content (assessment-mapping-specialist), Standards checks (rto-compliance-checker) or general Word editing (docx)."
---

# VET courseware documents: build and brand

This skill is the print shop for VET courseware. Other skills write the content; this skill turns approved content into a branded Word file, or fixes an existing one, and checks the file before it goes to Andrew. It works for any VET course: each course has its own brand pack.

## Rules

1. **Which course?** Ask if it is not clear, then use that course's brand pack (below). For a course with no pack yet, ask Andrew for the look (or the partner RTO's template) and record it in the course's Production Dossier brand pack (`course-production-engine`, `references/pack-brand.md`). Once a pack is agreed and in regular use, propose adding it to this skill next to the HLA pack.
2. **New documents only take the brand pack.** When fixing an existing file, change only what Andrew asked for. Do not restyle it, re-brand it or change its copyright line unless he asks (decision of 10 October 2026). Many existing Cert III files use Word's default styles; that is expected.
3. **Content arrives approved.** Do not rewrite teaching or assessment content while formatting; if something looks wrong (a missing performance criterion, a wrong unit title), flag it to Andrew and the owning skill.
4. Confirm before overwriting any file. British English; hyphens, not em or en dashes, in new text.

## Brand packs

### HLA brand pack (all three Human-Led Leadership levels; new documents from 10 October 2026)

A deliberate partner-programme look, separate from the main GPS-AI palette in `gps-ai-document-style-system`. `gps-ai-brand-qa` checks HLA courseware against this pack, not against the main palette.

| Token | Hex | Use |
|---|---|---|
| TEAL | 1A6B72 | H1, section banners, header and footer rules, cover meta table label rows |
| DARK TEAL | 0D5258 | Alternate cover meta table label rows |
| AMBER | E8A020 | Document type banner, amber callout border |
| SLATE | 3A4A52 | H2 and H3, footer text, data table header rows |
| LIGHT GREY | F2F5F6 | Alternating table rows |
| MID GREY | D0D8DB | Table grid lines where used |
| TEAL TINT | EAF3F4 | Teal callout fill |
| AMBER TINT | FEF6E7 | Amber callout fill |
| BLACK and WHITE | 000000, FFFFFF | Body text; text on dark fills |

- Font: Arial throughout. Body 10 pt; tables 9 pt; footer 8 pt; H1 14 pt bold teal; H2 12 pt bold slate; H3 11 pt bold slate; cover unit code 20 pt bold teal; cover title 14 pt slate.
- Page: A4 (11,906 x 16,838 DXA), margins 1,080 DXA all round, content width 9,746 DXA.
- Cover, in order: document type banner (amber, white bold 12 pt); unit code and title; qualification name; meta table; then these lines:
  - "A GPS-AI programme | Delivered by [partner RTO]"
  - "AQF Level [2, 3 or 4] | [N] Nominal Hours | Version [x]" (the level from the course profile in `hla-course-builder`; the unit's hours from the course document: the `training-package-analyzer` copy for Cert III, the Curriculum Guide PDFs for Cert II and IV; never assume Level 2)
  - "© Andrew Cooke [year]. All rights reserved."
- Assessment tool covers add learner name, learner ID, organisation, assessor name, assessment date and attempt (1st, 2nd, 3rd).
- Header (every page after the cover): unit code and document title left, qualification name centre, partner RTO right; teal bottom rule.
- Footer (every page): "Version [x] | © Andrew Cooke [year]" left, "A GPS-AI programme" centre, page number right; teal top rule.
- Copyright: "© Andrew Cooke [year]" in the cover and footer lines is the copyright default owned by `gps-ai-contact-and-cta-standards` Section 1, with the current year. "All rights reserved." on the cover and any RTO licensing wording are this pack's own, a difference that skill names. If the default changes there, change these two lines to match.
- Components: teal section banner (full-width one-cell table, teal fill, white bold 12 pt); callouts (one-cell table, tint fill, 8 pt left border in teal or amber); cover meta table (label column 38% in teal or dark teal with white bold text, value column 62% alternating light grey and white, no borders); data tables (slate header row with white bold text, alternating light grey and white rows, no borders, cell margins 70 top and bottom, 110 left and right).
- Cert II document types and their cover fields: `hla-course-builder`, `references/cert-ii-document-specs.md`.

### Other courses

Capture before the first build: colours, font, logo, cover lines, copyright line, partner RTO and its regulator, header and footer, and whether the partner RTO requires its own template (if it does, its template wins). Record them in the course's brand pack. For Thinking Alongside AI, ask Andrew; no pack is agreed yet.

## Building a new document

1. Read the `docx` skill's SKILL.md and follow its method for creating a document with docx-js (it lists the current gotchas and script paths).
2. Put the brand pack's tokens and the component functions in one shared helpers file for the course, so every document in the set uses the same values.
3. Build each section as a function and assemble the document. Use real Word headings, tables and list numbering, never typed markdown symbols.
4. Validate with the docx skill's `scripts/office/validate.py`, then render pages 1 to 3 to images with its `scripts/office/soffice.py` and `pdftoppm`, and look at them.
5. Run the document check (below), then deliver the file to Andrew. If his computer is linked and he names a course folder, save it there as a new file; never overwrite without his yes.

## Fixing an existing document

1. Follow the `docx` skill's method for editing an existing file: unzip, remove symlink entries, merge runs, edit `word/document.xml` in place without reformatting, zip, validate with `--original`.
2. If the text contains markdown left over from another tool (double asterisks, `+----+` table borders, `\[ \]` boxes), report it to Andrew and clean it only if he agrees or asked for a clean-up. Clean only those characters inside text runs. Example:

```python
import re
def strip_markdown_artifacts(xml):
    def clean(m):
        tag, text = m.group(1), m.group(2)
        text = re.sub(r'\*\*', '', text)
        text = re.sub(r'(?<!\w)\*(?!\w)', '', text)
        text = text.replace('\\[', '☐').replace('\\]', '')
        text = re.sub(r'  +', ' ', text)
        return f'<{tag}>{text}</w:t>'
    return re.sub(r'<(w:t[^>]*)>([^<]*)</w:t>', clean, xml)
```

3. Check the XML still parses, re-validate, render pages 1 to 3 and look at them.

## Document check before delivery

Check these by reading the document text and looking at the rendered pages:

1. No markdown leftovers anywhere in the text (`**`, `+----+`, `\[ \]`, `---` shown as text).
2. The docx skill's validation passes, and pages 1 to 3 render correctly (tables, banners, no overflow).
3. New documents: the brand pack is applied, and the cover, header and footer carry its required lines with the right level, hours and version for this course.
4. Assessment tools: learner and assessor fields present; assessor-only sections (marking guides, model answers) absent from learner copies; every row of a learner instructions table filled in.
5. Knowledge checks are labelled formative and are not used as summative evidence.

Content checks belong to the owning skills: coverage of performance criteria, performance evidence and knowledge evidence (`assessment-mapping-specialist`), Standards (`rto-compliance-checker`), the HLA artefact set and the Five HLL Principles (`hla-course-builder`).

## Common faults

| Symptom | Cause | Fix |
|---|---|---|
| `**text**` visible in Word | Built by a markdown converter | Clean text runs (above) or rebuild with docx-js |
| `+----+` table notation visible | Markdown table not converted | Rebuild the table with docx-js |
| `\[ \]` visible | Markdown checkbox | Replace with ☐ |
| Blank cells in an instructions table | Empty runs with no text node | Add a text node with the value |
| Validation fails after an edit | A paragraph left unclosed | Check the XML parses; close the tag |
| Page number field fails | Unsupported page number constructor | Use a simple PAGE field |

## File names

Follow the course's naming convention (HLA Cert II: the naming section of `cert-ii-document-specs.md`). `module-asset-naming-linter` checks a set of names.

## Skill record
- Version: 2.1 (13 November 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 11)
- Full history: Notion > Skills Register > document-formatting-branding
- Recent changes (last 3):
  - 2.1 (13 Nov 2026): HLA brand pack names the owner of its copyright line (gps-ai-contact-and-cta-standards Section 1); wording unchanged; "All rights reserved." and RTO licensing wording recorded as the pack's own (Sweep 2)
  - 2.0 (10 Oct 2026): works for any VET course with one brand pack per course; HLA brand pack for all three levels with "© Andrew Cooke" and the level taken from the profile; new documents only, existing files left as they are; build and edit steps now follow the docx skill (the old unpack and pack scripts no longer exist); 2015 Standards and the separate AMM layout removed; Cert II document specifications moved to hla-course-builder
  - 1.0 (June 2026): HLA Certificate II formatting and 12-point audit
