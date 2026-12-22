---
name: "gps-ai-document-style-system"
description: "The single source for how GPS-AI Word documents and decks look: design tokens, components and page setup for branded Word files, plus the PowerPoint slide types, colour signals, icon rules and deck standards, and date-free handouts for programmes that run more than once. Use when building or fixing any branded GPS-AI Word document (proposal, report, board paper, participant handout, stand-alone toolkit guide) or setting a deck's colours, slide types, icons or the standard intro slide. Not for VET courseware (document-formatting-branding), writing or pricing a proposal (proposal-generator, which builds its file here), building decks (presentation-architect), checking a finished document or deck (gps-ai-brand-qa), web pages (gps-ai-html-design-system) or contact details and bio wording (gps-ai-contact-and-cta-standards)."
---

# GPS-AI Document Style System

The single source for how GPS-AI Word documents and decks look. Other skills import from here rather than redefining the brand. Contact details and bio wording are not owned here: they come from `gps-ai-contact-and-cta-standards`, and `scripts/bio.js` reads the bio forms from that skill each time a document is built, so they are never retyped.

**When a branded Word file is the point.** Use this system when Andrew asks for a Word file, or when the deliverable is a branded client document such as a proposal, report or board paper that will be sent or signed. For a document he will mainly read or edit online, Claude's own Docs type is usually the better choice unless he names Word.

## What is in the package

| File | Holds |
|---|---|
| `scripts/brand.js` | Design tokens: colours, sizes, spacing, page geometry, fonts, contact values, taglines |
| `scripts/bio.js` | Andrew's six bio and credential forms, read from `gps-ai-contact-and-cta-standards` Section 2 at build time, with spare copies and a warning if that skill cannot be found |
| `scripts/components.js` | Paragraphs, headings, section headers, bullets, callouts, tables, dividers, closing CTA, signature block |
| `scripts/document.js` | Page setup, header and footer (optional copyright line), cover page, document factory, save |
| `assets/` | The two GPS-AI logos: `gpsai-logo-reverse-tight.png` (white lockup, navy lettering, for navy) and `gpsai-logo-tight.png` (for white and light backgrounds); the same files as `gps-ai-webinar-production-line/assets/` |

**Cover logo.** The navy cover carries the reverse logo (5.6cm wide) from `assets/`. If the file cannot be found the cover prints the word GPS-AI in white instead and the build prints a NOTE; pass `logo: false` to `createDocument` to choose the word on purpose, or `logoPath` for another PNG (its proportions are kept) (Andrew, 13 Nov 2026: use the logo file where it is to hand, the word only as the fallback).

**Colours.** `brand.js` holds the Word colours as code. The border (`rule`) is `DDE3EC`, the same as the web `--rule` (one border colour everywhere, Andrew 13 Nov 2026). Status text (risk ratings, pass or fail) uses `statusGood`, `statusCaution` and `statusProblem`, copies of the status set in `gps-ai-html-design-system` Section 4, which owns every contrast figure.

The modules are written for `docx` version 9. Install it in the working folder (`npm install docx`); several build folders can share one install with `NODE_PATH=<folder>/node_modules node build.js`.

## Importing the modules

Find the scripts at run time, because the skills folder sits in a different place in different environments:

```javascript
const fs = require('fs'), path = require('path'), os = require('os');
const synced = path.join(os.homedir(), '.claude/skills/synced');
const roots = [
  ...(fs.existsSync(synced) ? fs.readdirSync(synced).map(d => path.join(synced, d)) : []),
  '/mnt/skills/user',
  path.join(os.homedir(), '.claude/skills'),
];
const STYLE_PATH = [...roots.map(r => path.join(r, 'gps-ai-document-style-system/scripts')), './scripts']
  .find(p => fs.existsSync(path.join(p, 'brand.js')));
if (!STYLE_PATH) throw new Error('gps-ai-document-style-system scripts not found');
const brand = require(STYLE_PATH + '/brand');
const comp  = require(STYLE_PATH + '/components');
const doc   = require(STYLE_PATH + '/document');
const bio   = require(STYLE_PATH + '/bio');   // only if the build prints a bio itself
```

## Andrew's bio

Never type Andrew's credentials or bio into a build. `bio.js` reads the six forms (`short`, `medium`, `long`, `extended`, `summary`, `presentation`) from `gps-ai-contact-and-cta-standards` Section 2 each time a document is built:

- `brand.contact.credentials` and `brand.contact.keynote` already hold the Medium form, so `signatureBlock()` prints it whole (credentials, then the keynote list) with no extra step.
- `bio.form(name)` returns a form with its line breaks (use it for Summary and Presentation, which keep their heading and lines); `bio.paragraphs('extended')` returns its paragraphs; `bio.oneLine('long')` or `bio.oneLine('short')` returns that form on one line (for example the Long form in a cover paragraph); `bio.mediumParts()` returns the Medium form's credentials and keynote list. Use one form whole, never spliced (the contact skill's rule).
- If the contact skill cannot be found, or a form there cannot be read cleanly (each must be a plain fenced block, contain "42001", and Medium its "Keynote speaker:" line), `bio.js` uses its spare copies for all six and prints a WARNING. Check the bio against the contact skill before sending that document. If the build warns that the contact skill and the spare copies differ, check which is right: if a form was changed in the contact skill, refresh the spare copies at the next edit of this skill.
- Other skills that build Word or slides in code may borrow `bio.js` through the same import path, rather than keeping their own copy.

## Example

```javascript
async function generate() {
  const document = doc.createDocument({
    title: ['Board AI Governance', 'Development Programme'],
    documentLabel: 'Value Proposition',
    description: 'An independent, evidence-based AI governance programme.',
    date: '6 August 2026',
    version: '1.0',
    headerLeft: 'GPS-AI - Value Proposition',
    headerRight: 'BAIG',
    children: [
      comp.sectionHeader('01', 'About GPS-AI'),
      comp.p('Growth & Profit Solutions AI (GPS-AI) is an independent Australian AI governance practice.'),
      comp.tealCallout([{ text: brand.tagline.position, bold: true, color: brand.colors.navy, size: 26 }], 'GPS-AI positioning'),
      comp.spacer(140),
      comp.h3('Clarity'),
      comp.bullet([{ text: 'Directors', bold: true }, { text: ' who approve AI decisions.' }]),
      comp.table(['Module', 'Obligation', 'Tool'], [['V03', 'Financial Accountability Regime', 'FAR Register']], [2000, 4026, 3000]),
      ...comp.signatureBlock({}),
      ...comp.closingCTA({}),
    ],
  });
  return await doc.saveDocument(document, './output.docx');
}
generate().then(p => console.log('Generated: ' + p));
```

Import, compose with components, save, then verify. The signature block comes before the CTA: trust before the ask.

## Components

This section, `brand.js` and the quality standards below are the GPS-AI Word rules. `ai-transformation-consulting` `references/word-brand-standards.md` is now only a pointer here, and `gps-ai-brand-qa` `references/word-checklist.md` checks finished documents against them.

- **Text:** `comp.p(text or runs, opts)`, `comp.run(text, opts)`, `comp.spacer(dxa)`, `comp.caption(text)`. Any `p` or `bullet` accepts an array of run objects for mixed formatting, for example `[{text: 'Normal '}, {text: 'bold', bold: true}]`.
- **Headings:** `comp.h1`, `h2`, `h3` (text, opts), `comp.h4(text)`, `comp.sectionHeader(num, title)`.
- **Lists:** `comp.bullet(text or runs, opts)`.
- **Blocks:** `comp.tealCallout(lines, label)`, `comp.amberCallout(lines, label)`, `comp.calloutBox(lines, {variant, label})`, `comp.table(columns, rows, columnWidths)`, `comp.divider()`.
- **Closing:** `comp.signatureBlock(opts)` and `comp.closingCTA(opts)` return arrays, so spread them.

**Callouts.** Teal means framework, insight, positioning or recommendation. Amber means gap, risk, action or warning, and is never used for positive content, because it reads as a warning whatever the words say. Never open a section with a callout, and never put two callouts back to back.

**Tables.** Column widths must add up to `brand.page.content` (9026). The component quietly corrects a mismatch on the last column, so get it right in the caller. Cells take plain strings only. Widths are always DXA, never percentage, because percentage widths break when the file is opened in Google Docs; a cell's width matches its column, and cell margins are padding inside the cell, not extra width. A table built by hand follows the same rules.

**Text on pale fills.** On `EAF0F8` (teal callouts and shaded table rows) and `FFF8ED` (amber callouts), text is navy or body only, links included; never amber on `FFF8ED`. Teal accent text is for white backgrounds (brand QA E7). `calloutBox` already does this; hand-built tables and callouts must too.

**Headers.** Pass `headerLeft` and `headerRight` to `createDocument`. The left side is the document name in navy bold; the right side is the classification in muted grey:

| Document type | `headerLeft` | `headerRight` |
|---|---|---|
| Proposal | GPS-AI - Proposal | CONFIDENTIAL |
| Governance framework | GPS-AI - [Client] AI Governance Framework | CONFIDENTIAL - GPS-AI |
| Diagnostic report | GPS-AI - [Instrument] Report (for example AI Readiness Report) | [Client Name] - Confidential |
| Board briefing | GPS-AI - Board Briefing | CONFIDENTIAL |
| Workshop materials | GPS-AI - Workshop | [Date] (leave blank on date-free handouts, below) |

Other document types follow the same pattern: "GPS-AI - [document name]" on the left, the classification on the right. Extra spaces around the dash, or a middle dot in its place, are fine.

**Counted lists.** Frameworks follow the house odd-number rule (3, 5 or 7). If content honestly groups into four, regroup to three or five where that is genuine; otherwise give each item an unnumbered `comp.h4(title)` plus `comp.p(body)`, so it reads as headed prose rather than a counted list. Data tables (a run sheet, a question bank) can have any number of rows.

## Quality standards for every Word build

1. Use tokens from `brand.js`, components from `components.js` and page setup from `document.js`. No hard-coded colours, fonts, sizes or one-off styling.
2. British English, hyphens never em dashes, straight quotes never curly quotes, GPS-AI voice (full house rules in `gps-ai-brand-qa`).
3. Client-facing documents (letters, take-homes, value propositions) end with `signatureBlock()` then `closingCTA()`. Proposals end with `signatureBlock()` and no `closingCTA()`, because signing is the call to action (`proposal-generator`).
   Participant handouts are client-facing, but only the week's summary handout (for example a Week at a Glance) and the running workbook end with `signatureBlock()` then `closingCTA()`; every other handout ends without them, and without the internal-document line below, so the booking ask is not repeated on every page (Andrew, 11 Nov 2026).
4. Internal documents (status notes, decision records, critiques, run sheets, answer keys, working memos) keep the full branded page setup but leave out both closing components, since a booking call to action makes no sense addressed to Andrew. End with one line saying so: "Internal document, so it deliberately ends without a booking call to action." If unsure whether a document is internal, ask.
5. Run the script, run the verification below, render the document and look at every page.
6. Hand client-facing documents, every participant handout included, to `gps-ai-brand-qa` Mode 2 before delivery.

## Verification after every Word build

```bash
export DOC=output.docx
unzip -p "$DOC" "word/*.xml" > /tmp/all.xml
grep -c '<w:pgNum/>' /tmp/all.xml          # must be 0: this element stops Word opening the file
grep -o 'fldSimple' /tmp/all.xml | wc -l   # must be 2 or more: page number fields present
python3 - <<'EOF'
import os, zipfile, re, html
z = zipfile.ZipFile(os.environ['DOC'])
parts = [n for n in z.namelist() if re.match(r'word/(document|header\d*|footer\d*)\.xml$', n)]
t = ''.join(html.unescape(re.sub(r'<[^>]+>', '', z.read(n).decode())) for n in parts)
print('em/en dashes :', t.count(chr(8212)) + t.count(chr(8211)))
print('curly quotes :', sum(t.count(c) for c in '‘’“”'))
print('US spellings :', re.findall(r'\b(organiz|recogniz|analyz|behavior|center|color)\w*', t, re.I))
print('banned words :', re.findall(r'game-chang|revolutionar|cutting-edge|best-in-class|disruptiv|seamless|synergis|leverag', t, re.I))
print('email ok     :', 'andrew.cooke@business-gps.com.au' in t)
print('calendly ok  :', 'gps-ai-discovery-session' in t)
print('full name n  :', t.count('GPS-AI (Growth & Profit Solutions AI)'))
print('copyright    :', re.findall(chr(169) + r' Andrew Cooke \d{4}', t))
print('GAICD shown  :', 'GAICD' in t)
EOF
soffice --headless --convert-to pdf "$DOC" --outdir ./pdf
```

Dashes and curly quotes must be 0. On an internal document, or a participant handout without closing components, "calendly ok" correctly reads False. "copyright" should show the current year on a participant handout and is empty on other documents. "GAICD shown" is True wherever the signature block or a bio form is printed; if it is False there, the bio came from an old copy. The build's console must show no bio WARNING, and no cover-logo NOTE unless the word GPS-AI was chosen with `logo: false`. Then look at every rendered page for orphaned headings, split signature blocks, a cover page that doesn't fill the sheet, table rows split across pages and near-empty last pages.

**Page numbers.** Use `new SimpleField('PAGE', '1')` and `new SimpleField('NUMPAGES', '1')`; `document.js` already does. Never use `PageNumberElement()`: it writes `<w:pgNum/>` in an invalid place, which LibreOffice forgives but Word refuses. Count `fldSimple` with `grep -o ... | wc -l`, not `grep -c`, because the extracted XML sits on one line and `grep -c` counts lines.

## Lessons from multi-document builds

- **Shared facts first.** When several documents and a deck must say the same thing, write one file of exact facts and phrases first and have every build script follow it; fix errors there, then everywhere that copied it.
- **Apostrophes in JavaScript strings.** Escape them (`\'`) or use a template literal. A curly apostrophe typed to dodge a syntax error ends up in the document as a curly quote.
- **Rows splitting across pages.** For forms and question banks, use a local helper that sets `cantSplit: true` on each row with `tableHeader: true`, styled like `comp.table`.
- **New page for separate audiences.** Set `pageBreakBefore: true` on the heading paragraph through a small helper, then check the render.
- **Editing a .docx directly.** Use python-docx and change `run.text` (never `paragraph.text`, which strips formatting), or replace text inside `<w:t>` nodes only; re-render to confirm the page count. If a build script exists, make the same text fix in the script too, or the next rebuild undoes it (the Week 4 and Week 5 sprint scripts fell behind their hand-edited Word files in October 2026). For participant handouts, `gps-ai-member-hub-builder` `references/module-pages.md` (Stage 3) sets out how to choose between rebuilding and editing.
- **LibreOffice 26.2 moves page breaks.** If a re-rendered file gains a near-empty last page, convert the unchanged old file the same way first: if it gains the page too, the converter caused it, not the edit. Check this before cutting or folding content (see the near-empty last page lesson below), and never change the brand margins in `brand.js` to fit. Prefer LibreOffice 24.2 in Claude's own workspace (24.2.7.2) to the 26.2 on Andrew's computer.
- **Fitting a one-pager.** Fewer section headers saves the most space (about 0.55 inch each); the signature and CTA blocks move as one unit, so a few millimetres over pushes both to page 2.
- **A near-empty last page.** Fold a closing note into a caption or merge short source lines before adding content elsewhere.
- **Parallel builders.** Give each one the import snippet, the shared facts file and the verification block, and send fixes back to the same builder.

## Handouts for programmes that run more than once

Participant handouts for a programme that runs more than once (a learning sprint, a repeated workshop) are **date-free**, so the same files suit every cohort (Andrew, 10 Nov 2026, AI Rollout Sprint):
- Name the unit and the session ("the Week 4 mid-sprint webinar"), never a calendar date.
- Use "Friday" or "early in the week" rather than a date.
- Add one line pointing to the hub's Live sessions page for dates and times.

Keep the version date and the copyright line: the existing sprint handouts carry both in their footers. With this package, pass the version date as `date` together with `version`, which prints on the cover as "date · Version x", and pass `copyright: true` to `createDocument`, which adds "© Andrew Cooke <year>" as a second footer line, with the year worked out in Perth time when the file is built (Andrew, 11 Nov 2026). No other calendar date goes anywhere in the handout. For a one-off programme, ask Andrew whether dates stay. The same rule is in `gps-ai-member-hub-builder` (`references/module-pages.md`) and `gps-ai-learning-sprint-site` (`references/carry-forward.md`), which send handouts here to be built.

## PowerPoint colour system

Every GPS-AI deck uses three slide types. Building and checking decks is covered by `presentation-architect`, the `pptx` skill and `gps-ai-brand-qa` Modes 3B, 3C and 3.

| Type | Background | Text | Use |
|---|---|---|---|
| DARK | Navy `#1F3864` | White | Title, section dividers, breaks, closing CTA, retrieval prompts, live demos |
| AMBER | Amber `#F5A623` | Navy | Every timed participant activity |
| WHITE | White | Navy body, teal `#007C8A` accents | Instructional content |

**Sandwich rule:** open DARK, alternate WHITE and AMBER through the body, close DARK.

**Activity contract:** amber tells participants something is expected of them; an activity on a white slide blends into the content and loses that cue. A layout that works: three numbered steps with minutes, a navy timer circle, a line saying what participants produce and where it is in the workbook, and a "Larger firm?" stretch prompt.

| Colour | Signals | Use for | Never for |
|---|---|---|---|
| Teal `#007C8A` | Trust, safety, affirmation | IS panels, positive highlights, CTAs, ticks | Risk, hallucination, ISN'T panels, errors |
| Amber `#F5A623` | Action, participation | Activity backgrounds, timers, highlights on navy | Text on white, light backgrounds, teal or danger red |
| Navy `#1F3864` | Authority, structure | Dark slides, main headings | Content meant to feel warm |
| Danger red `#C0392B` | Risk, caution | Hallucination slides, ISN'T panels, warnings, failure cards | Trust content, CTAs, general emphasis |

Any slide about risk, failure, hallucination or data errors uses danger red, not teal; teal there signals safety for a topic that needs caution.

```javascript
const C = { navy: '1F3864', teal: '007C8A', amber: 'F5A623', white: 'FFFFFF',
            danger: 'C0392B', dangerBg: 'FDECEA', dangerMid: 'E57373' };
slide.addShape(pres.shapes.RECTANGLE, { x, y, w, h,
  fill: { color: C.dangerBg }, line: { color: C.dangerMid, width: 1.5 } });
slide.addText(cardTitle, { color: C.danger, bold: true, fontSize: 20, fontFace: 'Calibri' });
```

**Icons:** white icons on dark or coloured backgrounds (navy, teal panel, danger banner); on amber, navy icons (white on amber is 2.0:1). On white or pale backgrounds use a coloured icon: teal for positive content, `#B91C1C` for risk content, navy on amber slides. Never a white icon on a pale background (invisible), and never a teal icon in a risk context. The icon rendering pipeline (react-icons plus Sharp) is in `presentation-architect/references/pptx-icon-integration.md`; its examples use 11 to 16pt type, but the GPS-AI 20pt minimum wins.

**Deck standards:** apply the slide types and sandwich rule; respect the colour signals and icon rules; Calibri Bold headings and Calibri body, with `fontFace` set on every text element (pptxgenjs silently falls back to Arial); body text at least 20pt, including captions that carry meaning; define the three types as masters with `defineSlideMaster`; pass the PowerPoint-safe gate (`gps-ai-brand-qa` Mode 3C) before delivery, since a clean LibreOffice render does not prove PowerPoint will open the file.

**Standard intro slide.** Andrew's "Your facilitator today" slide is a fixed brand asset; `presentation-architect` puts it at slide 2 of every deck he presents. Master: `Documents\GPS-AI-Workspace\02_Context\Brand\GPS-AI-Intro-Slide-Andrew-Cooke_v01.pptx`, build script in `Intro-Slide-Source/`, Notion page under Voice & Brand. Spec, for rebuilding it in Slides, Gamma or another size:
- 16:9 (13.33 x 7.5 in), white background. Left navy panel (about a third of the width, full height): photo `andrew-cooke-square.jpg` cropped to a circle in an amber ring; name in white Calibri Bold 34pt; "Founder & Managing Director" white 20pt; "GPS-AI" and "(Growth & Profit Solutions AI)" amber bold 20pt; "AI that works for people." amber bold italic 22pt at the foot.
- Right side: "Your facilitator today" navy Calibri Bold 38pt with the navy GPS-AI logo (`gpsai-logo-tight.png`) top right. Three pale-teal (`E6F2F3`) rounded cards, each with a white icon in a teal circle and a teal bold label at 20pt or larger (teal on `E6F2F3` is 4.3:1, so large text only; design system Section 4): Experience, Qualifications, Keynote speaker, carrying the Presentation bio from `gps-ai-contact-and-cta-standards` with no other wording. Then the navy italic line "Helping Australian mid-market businesses adopt AI with confidence and good governance." and a teal bold contact line: email and www.gps-ai.com.au, each with a teal icon.
- Email (mailto) and website are clickable but keep their teal and carry no underline. All colours and fonts are fixed on the slide, not taken from the theme, so the slide survives being pasted into another deck with Keep Source Formatting.
- Speaker notes: "1 minute", then a short script: who Andrew is in three points, "AI is 20% technology, 80% psychology", then hand the focus back to the room.

**Links on slides that must keep their colour.** pptxgenjs writes hyperlink runs with `hlinkClr val="tx"`, so the run's own colour wins over the theme's link colour, but it also adds an underline (`u="sng"`). For an unchanged look, change those runs to `u="none"` in `ppt/slides/slideN.xml` after building, repack, and confirm the links survive with a PDF export. Also strip ZIP folder entries (`zip -dq deck.pptx '*/'`), which stop some cloud services opening the file.

## Extending the system

- New token: add it to `brand.js` and to the component list above.
- New component: add it to `components.js`, export it, list it above, and use it in a real build before relying on it.
- New document type: build it from existing components in the calling skill; promote a pattern into `document.js` only after three documents have used it. Current candidates: a no-split table, a page-break heading, ruled fill-in lines and a checkbox item.
- Changes to the scripts need the skill re-uploaded as a zip; a review card only changes this file.

## Skill record
- Version: 3.5 (13 November 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: one independent review across the skills of Sweep 4, 13 Nov 2026 (website skills set, Stage 4 loose ends, part J)
- Full history: Notion > Skills Register > gps-ai-document-style-system
- Recent changes (last 3):
  - 3.5 (13 Nov 2026): Sweep 4 (colour guides): the cover carries the reverse logo from the new `assets/` folder (the webinar line's two logo files), with the word GPS-AI as the fallback and `logo: false` to choose it (Andrew, 13 Nov 2026); `brand.js` border `rule` is `DDE3EC`, the web `--rule` (one border colour everywhere; `D5E2EE` retired) and gains the status set `statusGood` `047857`, `statusCaution` `92400E`, `statusProblem` `B91C1C` (owned by design system Section 4); the intro slide's teal on `E6F2F3` names Section 4; amber highlights on navy only and navy icons on amber (white on amber is 2.0:1); verification checks for no cover-logo NOTE
  - 3.4 (13 Nov 2026): now the only written home for the Word rules (consulting's `word-brand-standards.md` is a pointer here): Components gains the header wording by document type, the table width rules (DXA, never percentage) and the text-on-pale-fills rule; Heading 3 spacing 190 before / 50 after confirmed as the rule (Andrew, 13 Nov 2026; brand QA B5 matches, 240 / 80 retired); `brand.js` no longer names the Word guide as its source and its cover-tint note says the tints are in design system Section 4; `document.js` opening comment counts `fldSimple` with `grep -o | wc -l`
  - 3.3 (12 Nov 2026): new `scripts/bio.js` reads Andrew's six bio forms from gps-ai-contact-and-cta-standards Section 2 at build time (spare copies with a WARNING if that skill cannot be found), so no build retypes them; `brand.js` takes the Medium form from it (adds GAICD, current keynote order) and the signature block prints it whole as credentials then keynote list (Andrew, 12 Nov: credentials stay in the Word sign-off); the hand-typed credentials step removed from the import snippet; footer is the contact skill's Block D line with Andrew's name; callout labels navy (amber on cream and teal on pale blue failed AA); cover date line `#7A9DC0` (4.1:1) now `#8FB4D8`; source names point to design system Section 4; verification checks GAICD; the bio reader checks each form (plain fence, "42001", Medium's keynote line) and warns rather than guessing; pale-fill callout text kept navy or body. Follow-ups: brand QA word-checklist D2 (footer with Andrew's name) and F5 (date colour `8FB4D8`); contact skill Block D sign-off gains the Medium form; design system Section 4 gains the cover pale blues and navy and body on `FFF8ED`
