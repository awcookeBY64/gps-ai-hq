# GPS-AI Brand QA - Word Document Checklist
## gps-ai-brand-qa - Reference: word-checklist.md
## Loaded by: MODE 2 (Word document audit). Run shared-checks.md first,
## then load gps-ai-document-style-system (the Word rules this checklist checks).

Applies to any `.docx` deliverable and to the docx-js build script that
produces it: proposals, reports, briefings, governance frameworks,
diagnostic reports, value propositions, companion tools, courseware.

Sections A to G, matching the Mode 2 report format.

**HLA courseware (Human-Led Leadership Certificates II, III and IV).** New HLA courseware follows the HLA brand pack in `document-formatting-branding`, a deliberate partner-programme look. For those documents, sections A, B, C, E and F and checks D1, D2 and D6 are replaced by that pack and that skill's document check. D3, D4, D5, D7, section G, the build-script checks and the shared checks (voice, British English, dashes and quotes) still apply. HLA files made before 10 October 2026 are not re-branded: do not fail them on any look, layout or copyright item unless Andrew asks.

**Board AI tools and role stream documents.** Board AI Video Series companion tools follow the master template in `gps-ai-boardai-tool-creator`, and role stream documents follow the templates in `gps-ai-role-stream-builder` `references/03-brand-and-document-types.md`; both are deliberate shipped looks. For those documents, sections A, B, C, E and F and checks D1, D2 and D6 are replaced by that template and its skill's validation. D3, D5, D7, section G, the build-script checks and the shared checks (voice, British English, dashes and quotes) still apply, and D4 applies only where the template shows page numbers. Under G6, a Board AI tool keeps the framework counts its source video teaches (source fidelity, not a new framework), and re-issued shipped role stream content keeps its existing counts; new content follows the odd-numbers rule. G4 (and shared check N2) also follows the template: the GPS-AI header band carries the brand, so the name is not spelled out on first mention unless the template already does.

Severity: **AUTO-FAIL** blocks delivery. **WARN** is recorded and fixed if
time permits.

**Dating a document for the 12 Nov 2026 cut-off** (C2, D2, E7): use the cover date or version date if there is one, otherwise `dcterms:created` in `docProps/core.xml`.

## Contents
1. HOW TO AUDIT A .DOCX MECHANICALLY
2. SECTION A - PAGE SETUP
3. SECTION B - TYPOGRAPHY
4. SECTION C - COLOUR
5. SECTION D - HEADER AND FOOTER
6. SECTION E - CALLOUT BOXES
7. SECTION F - CREDENTIALS AND COVER
8. SECTION G - VOICE IN DOCUMENTS
9. BUILD-SCRIPT CHECKS (docx-js v9.x)
10. MODE 2 REPORT FORMAT

---

## HOW TO AUDIT A .DOCX MECHANICALLY

Most checks below can be run against the unzipped OOXML rather than by eye.
Extract once, then grep:

```bash
# Unzip all document parts into one file for sweeping
unzip -p FILE.docx "word/*.xml" > /tmp/all.xml

# Extract readable text only (strips tags, unescapes entities)
python3 - <<'EOF'
import zipfile, re, html
z = zipfile.ZipFile('FILE.docx')
parts = [n for n in z.namelist()
         if re.match(r'word/(document|header\d*|footer\d*)\.xml$', n)]
txt = ''
for n in parts:
    x = z.read(n).decode('utf-8')
    x = re.sub(r'</w:p>', '\n', x)
    txt += html.unescape(re.sub(r'<[^>]+>', '', x)) + '\n'
open('/tmp/doctext.txt', 'w').write(txt)
print(len(txt), 'characters extracted')
EOF
```

Check E7 (text on pale fills) mechanically. For each run of text, the script
takes the nearest shading (the run, its paragraph, its cell, then its table)
and the run's own colour. Runs with no colour of their own take the style's
colour: they are listed for a look by eye.

```bash
python3 - FILE.docx <<'EOF'
import sys, zipfile
import xml.etree.ElementTree as ET
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
PALE = {'EAF0F8': {'007C8A', '64748B', 'F5A623'}, 'FFF8ED': {'F5A623'}}
root = ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('word/document.xml'))
parent = {c: p for p in root.iter() for c in p}
def fill_of(el, props):
    pr = el.find(W + props)
    shd = pr.find(W + 'shd') if pr is not None else None
    f = shd.get(W + 'fill') if shd is not None else None
    return f.upper() if f and f.lower() != 'auto' else None
def nearest_fill(run):
    f = fill_of(run, 'rPr')
    el = run
    while f is None and el in parent:
        el = parent[el]
        tag = el.tag[len(W):]
        f = fill_of(el, {'p': 'pPr', 'tc': 'tcPr', 'tbl': 'tblPr'}.get(tag, '_'))
    return f
bad, unknown = set(), 0
for run in root.iter(W + 'r'):
    text = ''.join(t.text or '' for t in run.iter(W + 't')).strip()
    if not text:
        continue
    f = nearest_fill(run)
    if f not in PALE:
        continue
    rpr = run.find(W + 'rPr')
    c = rpr.find(W + 'color') if rpr is not None else None
    col = c.get(W + 'val').upper() if c is not None else None
    if col is None:
        unknown += 1
    elif col in PALE[f]:
        bad.add((f, col, text[:30]))
print('E7 faint text on pale fills (should be none):', sorted(bad))
print('Runs on pale fills with no colour of their own (look by eye):', unknown)
EOF
```

Sweep the **text** file for voice and spelling. Sweep the **XML** file for
structure and colour. Sweeping raw XML for words like `color` or `program`
produces false positives from attribute names - always use the text
extract for language checks.

**Always render and look at it.** Convert to PDF and view every page
before signing off. Layout defects - orphaned headings, split signature
blocks, a cover page that does not fill the sheet - are invisible in XML
and obvious in a render.

```bash
soffice --headless --convert-to pdf FILE.docx --outdir ./pdf
```

---

## SECTION A - PAGE SETUP

| ID | Check | Test | Severity |
|---|---|---|---|
| **A1** | **A4 page size.** `size: { width: 11906, height: 16838 }` in DXA. US Letter is a fail. | `grep -o 'w:w="11906"' /tmp/all.xml` | AUTO-FAIL |
| **A2** | **Body margins 1440 DXA** top, left and right; **1800 DXA** bottom to give the footer room. | Inspect `w:pgMar` | AUTO-FAIL |
| **A3** | **Content width is 9026 DXA** (11906 minus 1440 twice). Every full-width table must equal this, and its `columnWidths` must sum to it. | Sum `columnWidths` in the build script | AUTO-FAIL |
| **A4** | **Cover page section uses zero margins** so the navy fills the sheet, and is a separate section from the body. | Two `sectPr` blocks present | AUTO-FAIL |
| **A5** | **The cover page fills the full sheet.** The navy table row carries an explicit height of 16838 DXA. Without it the navy stops where the text stops and the lower third of the page renders white. Verify in the PDF, not the XML. | Visual | AUTO-FAIL |
| **A6** | **Table widths use `WidthType.DXA`, never `PERCENTAGE`.** Percentage widths break when the file is opened in Google Docs. | `grep -c 'w:type="pct"'` must be 0 | AUTO-FAIL |
| **A7** | **No orphaned headings.** No section heading sits alone at the foot of a page. Fix with `keepNext: true` on the heading. | Visual | WARN |
| **A8** | **No split signature block.** The credential block does not break across a page. Fix with `keepNext: true` on every line but the last. | Visual | WARN |
| **A9** | **No near-empty final page.** A last page carrying only a few lines reads as unfinished. Tighten spacing until it fits, or add content. | Visual | WARN |

---

## SECTION B - TYPOGRAPHY

| ID | Check | Severity |
|---|---|---|
| **B1** | **Calibri throughout** (Arial as fallback only where Calibri is unavailable). No Barlow, no DM Sans - those are HTML fonts. | AUTO-FAIL |
| **B2** | **Body text 11pt** (`size: 22` half-points). | AUTO-FAIL |
| **B3** | **Heading 1: Calibri Bold 18pt** (`size: 36`), Navy `1F3864`, spacing 400 before / 160 after. | AUTO-FAIL |
| **B4** | **Heading 2: Calibri Bold 14pt** (`size: 28`), Teal `007C8A`, spacing 320 before / 120 after. | AUTO-FAIL |
| **B5** | **Heading 3: Calibri Bold 12pt** (`size: 24`), Dark Slate `2D3748`, spacing 190 before / 50 after (`gps-ai-document-style-system` `brand.js`; 240 / 80 retired 13 Nov 2026). | AUTO-FAIL |
| **B6** | **Caption text 9pt** (`size: 18`), Muted `64748B`. | WARN |
| **B7** | **Headings carry `outlineLevel`** so the navigation pane and any table of contents work. | WARN |
| **B8** | **No bold-for-emphasis scattered through body text.** Bold marks a label or a lead-in. | WARN |

---

## SECTION C - COLOUR

Word takes bare hex strings with no `#` prefix. The values come from `gps-ai-document-style-system` `scripts/brand.js`; contrast figures from `gps-ai-html-design-system` Section 4. If they ever differ from this table, they win: report it and correct this table.

| Element | Hex |
|---|---|
| Heading 1, table header fill, cover background | `1F3864` |
| Heading 2, teal callout border, accent inline | `007C8A` |
| Cover accent bar, amber callout border | `F5A623` |
| Table alternating row, teal callout fill | `EAF0F8` |
| Table border, divider rule, footer rule | `DDE3EC` |
| Body text | `2D3748` |
| Caption, footer, muted text | `64748B` |
| Amber callout fill | `FFF8ED` |
| Status text (risk ratings, pass or fail; also a cell fill with white text): `statusGood`, `statusCaution`, `statusProblem` in `brand.js`, the status set from `gps-ai-html-design-system` Section 4 | `047857`, `92400E`, `B91C1C` |
| White text on navy, white table rows | `FFFFFF` |

| ID | Check | Severity |
|---|---|---|
| **C1** | **No pure black `000000` anywhere.** Body text is `2D3748`. | AUTO-FAIL |
| **C2** | **No colour outside the palette above.** Sweep `w:color w:val=` and `w:fill=` in the document, header and footer parts only (`word/document.xml`, `word/header*.xml`, `word/footer*.xml`), not `styles.xml` or the theme, which carry unused Office defaults. Compare in upper case. The only permitted additions are pale blues used as text on navy (the cover, and the webinar line's call-to-action box): `C8D8F0`, `D9E2F0`, `8FB4D8` and `AABBCC`. `7A9DC0` is retired because it fails contrast on navy: WARN on a document made before 12 Nov 2026, AUTO-FAIL from then (`shared-checks.md` Section 0, conflict 6). | AUTO-FAIL |
| **C3** | **Amber is never a background for body text**, only for a heading, a rule, an accent bar, or a number or letter badge with navy bold text (design system Section 4 amber rule). | AUTO-FAIL |
| **C4** | **Table header rows are navy fill with white bold text.** | AUTO-FAIL |
| **C5** | **Table data rows alternate** white and `EAF0F8`. | WARN |
| **C6** | **Table borders are `DDE3EC`**; header-row cell borders are navy. A document built before 13 Nov 2026 may show `D5E2EE`, the retired Word border: WARN and fix at its next edit. | WARN |

---

## SECTION D - HEADER AND FOOTER

| ID | Check | Test | Severity |
|---|---|---|---|
| **D1** | **Header is a two-column table** with a bottom rule in `DDE3EC`. Left carries the document identity, right the classification or programme name. | Inspect `header1.xml` | WARN |
| **D2** | **Footer is a two-column table** with a top rule in `DDE3EC`. Left is the compact footer line from `gps-ai-contact-and-cta-standards` Reference 04 Block D, `GPS-AI \| Andrew Cooke \| andrew.cooke@business-gps.com.au \| gps-ai.com.au` (spacing around the bars may vary); right is `Page X of Y`. A footer without Andrew's name is a WARN on a document made before 12 Nov 2026 and an AUTO-FAIL from then. | Inspect `footer1.xml` | AUTO-FAIL |
| **D3** | **`PageNumberElement` is never used.** It emits `<w:pgNum/>` outside a `<w:r>`, which is invalid OOXML. LibreOffice opens the file anyway; Word refuses. This is the hardest class of bug to catch, because a PDF render will look correct. | `grep -c '<w:pgNum/>' /tmp/all.xml` **must return 0** | AUTO-FAIL |
| **D4** | **Page numbers use `new SimpleField('PAGE')` and `new SimpleField('NUMPAGES')`**, which emit `<w:fldSimple w:instr="PAGE"/>` - valid OOXML inside `<w:p>`. Pass a cached value as the second argument (`new SimpleField('PAGE', '1')`) so the number renders before the reader updates fields. | `grep -o 'fldSimple' /tmp/all.xml \| wc -l` must be 2 or more (not `grep -c`: the extracted XML is one line) | AUTO-FAIL |
| **D5** | **Beware the false failure.** Both page-number field forms are valid OOXML: `fldSimple` (from `SimpleField`) and `fldChar` with `instrText`. Only `<w:pgNum/>` is broken (D3). An `instrText` count of 0 is correct for `SimpleField` output, so never "fix" a working document because of it; count `fldSimple` as D4 does. | - | AUTO-FAIL if acted on |
| **D6** | **Header and footer are suppressed on the cover page** by putting the cover in its own section with no header or footer defined. | Visual | WARN |
| **D7** | **`w:pgNumType` in `sectPr` is not a defect.** It is a valid section property and will show up in a naive `pgNum` grep. Match on the literal `<w:pgNum/>` element, not the substring. | - | WARN |

---

## SECTION E - CALLOUT BOXES

Both callout types use the same left-border table pattern: a 120 DXA
coloured bar cell, then a filled content cell, with all table borders set
to NONE.

| Type | Bar | Fill | Signals |
|---|---|---|---|
| Teal | `007C8A` | `EAF0F8` | Framework, insight, positioning, recommendation |
| Amber | `F5A623` | `FFF8ED` | Gap, risk, action required, warning |

| ID | Check | Severity |
|---|---|---|
| **E1** | **Amber is never used for positive content.** It reads as a warning regardless of what the text says. | AUTO-FAIL |
| **E2** | **Key insights, frameworks and positioning statements sit in a callout**, not in an undifferentiated body paragraph. | WARN |
| **E3** | **A callout never opens a section.** Body text establishes context first. | WARN |
| **E4** | **Callouts are never stacked consecutively.** At least one body paragraph separates them. | WARN |
| **E5** | **All borders on the callout table are NONE.** A visible table grid around a callout is a build error. | AUTO-FAIL |
| **E6** | **The Tier 2 positioning line, where present, is in a callout** and not inline. Cross-reference `content-checklist.md` A2. | AUTO-FAIL |
| **E7** | **No faint text on a pale fill.** On `EAF0F8` (teal callouts, shaded table rows), teal, muted and amber text, links included, fail under 18pt (14pt bold); use navy or body. On `FFF8ED` (amber callouts), amber text fails at any size; teal and muted pass. Callout labels are navy. Contrast follows `gps-ai-html-design-system` Section 4. Test with the E7 script above. WARN on a document made before 12 Nov 2026, AUTO-FAIL from then. | AUTO-FAIL |

---

## SECTION F - CREDENTIALS AND COVER

| ID | Check | Severity |
|---|---|---|
| **F1** | **Cover page carries the amber accent bar** at top-left, above the brand name. | AUTO-FAIL |
| **F2** | **The navy cover carries the white reverse logo** (`gpsai-logo-reverse-tight.png`, about 5.6cm wide, from `gps-ai-document-style-system` `assets/`). A build with `logo: false`, or one whose logo file was missing, shows `GPS-AI` in Calibri Bold 40pt white (`size: 80`) instead: PASS, but check the build printed no cover-logo NOTE unless the word was chosen. | AUTO-FAIL |
| **F3** | **Document title in Calibri 26pt** (`size: 52`), light blue `C8D8F0`. | AUTO-FAIL |
| **F4** | **Author block present**: `Andrew Cooke · Founder & Managing Director, GPS-AI`, then `Growth & Profit Solutions AI · Bunbury / Perth, Western Australia`. | AUTO-FAIL |
| **F5** | **Date present** where the document is dated, below the location line, 9pt `8FB4D8` (`7A9DC0` is retired: see C2). | WARN |
| **F6** | **Signature block (Block D) at the end** of proposals, cover letters and value propositions, with a `DDE3EC` rule line above it. | AUTO-FAIL |
| **F7** | **Signature block order**: name (12pt bold navy), title (11pt slate), credentials (10pt muted; the Medium form from `gps-ai-contact-and-cta-standards` Section 2, whole: its credentials, then its keynote list, on two lines or one; never spliced or shortened. This is Block D as `gps-ai-contact-and-cta-standards` Reference 04 sets it from version 2.6: Andrew, 12 Nov 2026), contact (10pt teal), location (10pt muted). | WARN |
| **F8** | **Email in a Word document may be a normal hyperlink.** The email chooser requirement applies to HTML pages and tools only. Word's native mail handling is appropriate here. | - |

---

## SECTION G - VOICE IN DOCUMENTS

Section V of `shared-checks.md` is the full voice test. These are the
checks that only apply once the words are inside a `.docx`.

| ID | Check | Test | Severity |
|---|---|---|---|
| **G1** | **No em dashes or en dashes** anywhere in the extracted text, including headers, footers and the cover page. | `python3 -c "t=open('/tmp/doctext.txt').read(); print(t.count(chr(8212)), t.count(chr(8213)), t.count(chr(8211)))"` must print `0 0 0` | AUTO-FAIL |
| **G2** | **British English in the extracted text**, not the XML. Sweep `/tmp/doctext.txt` only. | `grep -oiE '\b(organiz\|recogniz\|analyz\|behavior\|center\|color)\w*' /tmp/doctext.txt` must be empty | AUTO-FAIL |
| **G3** | **No forbidden buzzwords** in the extracted text. | `grep -oiE 'cutting-edge\|game-chang\|revolutionar\|disruptiv\|seamless\|leverag' /tmp/doctext.txt` must be empty | AUTO-FAIL |
| **G4** | **`GPS-AI` expanded on first mention** as `GPS-AI (Growth & Profit Solutions AI)` or, for programme attribution, `from Growth & Profit Solutions AI (GPS-AI)`. | Search the text extract | AUTO-FAIL |
| **G5** | **Canonical contact values present and correct.** Cross-reference `shared-checks.md` K1 to K3. | Search the text extract | AUTO-FAIL |
| **G6** | **Odd-numbered frameworks.** Count every bulleted set and every numbered set of pillars or steps. | Manual | AUTO-FAIL |
| **G7** | **Document metadata set**: `creator`, `title` and `description` on the `Document` constructor. An untitled document shows a filename in Word's properties pane. | Inspect `docProps/core.xml` | WARN |

---

## BUILD-SCRIPT CHECKS (docx-js v9.x)

Where a build script is available, audit it as well as its output. These
faults produce files Word cannot open, or silent data loss.

| ID | Check | Severity |
|---|---|---|
| **S1** | `PageNumber()` and `PageNumberElement()` are absent. See D3. | AUTO-FAIL |
| **S2** | `AlignmentType` values are passed bare, never wrapped in an object. | AUTO-FAIL |
| **S3** | Spacing values are explicit integers. Never an empty `{}`. | AUTO-FAIL |
| **S4** | No IIFEs inside a document `children` array. | AUTO-FAIL |
| **S5** | `numbering: { config: [] }` is present on every `Document`, even one with no numbered lists. | AUTO-FAIL |
| **S6** | The script has actually been run, the output file exists, and it has been opened or rendered. Unrun code is not a deliverable. | AUTO-FAIL |
| **S7** | Cell `width` matches its `columnWidths` entry; table `width` equals their sum. | AUTO-FAIL |
| **S8** | Colours come from named constants at the top of the script, not hardcoded at each use. | WARN |

---

## MODE 2 REPORT FORMAT

```
GPS-AI WORD DOCUMENT BRAND AUDIT
Document: [name]   Date: [today]   Mode: 2

SHARED: [V] [K] [N] [P]
WORD:   [A] Page setup  [B] Typography  [C] Colour  [D] Header/footer
        [E] Callouts  [F] Credentials  [G] Voice
BUILD:  [S] Script checks (where a build script is available)

SUMMARY
Passed: n   Failed: n   Warnings: n
Status: READY TO SEND / NEEDS FIXES

REQUIRED FIXES (priority order)
1.
2.

RECOMMENDED IMPROVEMENTS
-
```

**Priority order for fixes:** file-opens-in-Word faults first (D3, S1 to
S5), then page setup (A1 to A6), then contact and voice AUTO-FAILs, then
colour and typography, then layout WARNs.
