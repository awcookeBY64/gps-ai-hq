---
name: "gps-ai-brand-qa"
description: "Pre-delivery brand check for any GPS-AI client-facing deliverable - HTML tools, Word documents, presentations, spreadsheets and written content - against GPS-AI's voice, contact, naming, colour and format standards, with a PowerPoint-safe gate for decks. Use before anything goes to a client or goes live, or when Andrew asks to check, QA or audit a deliverable or asks \"is this on-brand\", and for an accessibility check (screen reader, contrast, keyboard) of any GPS-AI page (for GPS-AI pages and sites use this, not design:accessibility-review or design-skills:accessibility-audit). For GPS-AI brand or voice checks use this, not marketing:brand-review or brand-voice:brand-voice-enforcement. Owns the house voice rules. Not for fact-checking (use gps-ai-content-verifier) or building (use gps-ai-html-design-system, gps-ai-document-style-system or presentation-architect)."
---

# GPS-AI Brand QA

The last gate before a deliverable reaches a client or goes live. It checks; the building skills build. Report every problem found, ranked, then offer to fix.

## House rules this skill owns

These apply to every client-facing deliverable. Other skills point here rather than copying them.

- **British English**: organise, colour, recognise, behaviour, centre, programme, analyse, licence (noun), practise (verb), adviser. Code, CSS property names and third-party product names are exempt.
- **Banned words**: game-changing, revolutionary, cutting-edge, best-in-class, disruptive, seamless, synergise, and "leverage" as a verb.
- **Signature phrases**, used exactly when used: "AI that works for people." / "Clear, safe, and usable." / "Strategy over shopping lists." Philosophy line: "AI is 20% technology, 80% psychology."
- **Odd-numbered frameworks**: lists of pillars, steps or principles have 3, 5 or 7 items. Factual counts (a 26-module programme, a two-column table) are exempt; the rule governs frameworks, not facts. Named exceptions: FFWA (four elements), ai-use-case-prioritizer's four-box grid (Priority Pilots, Strategic Investments, Opportunistic, Deprioritise), the AI Workforce Planner's six Change Action tiers (built into the app and every scored task; keep six) and RACE (Role, Action, Context, Examples), the widely used outside prompting acronym taught in AI-Ready Australia Day 4 (credited "adapted from Trust Insights"; not a GPS-AI framework; keep four). These named exceptions also pass `references/content-checklist.md` B3 and `references/shared-checks.md` V5.
- **Hyphens, never em or en dashes; straight quotes, never curly quotes.** Check the rendered output, not just the build script: autocorrect and older documents introduce them silently.
- **GPS-AI** is always hyphenated, and written out as GPS-AI (Growth & Profit Solutions AI) on first mention in a document.
- **Voice**: no vendor-speak, no fear without a way forward, no overpromising (bounded, quantified claims only), problems before platforms. Test: would a calm, deeply informed expert with a sharp mind and a distaste for hype say this?

Contact details, bio wording, session length and the phone rule come from `gps-ai-contact-and-cta-standards` Section 1 and 2, and the email chooser from its Section 3 and Reference 02. The copyright default for new documents also comes from that skill (Section 1, Copyright default; check K7). Where `references/shared-checks.md` disagrees with that skill on any of these, the contact skill wins.

## Visual check values

The values to check against. HTML builds take their tokens from `gps-ai-html-design-system`; Word and PowerPoint builds from `gps-ai-document-style-system`. If those skills ever disagree with this list, report the conflict rather than picking one.

```
--navy #1F3864  primary        --teal #007C8A  links, CTAs (trust)
--amber #F5A623 text on --navy only (never on white, --light, --navy-lt or --teal)
--danger #C0392B / --danger-bg #FDECEA  risk, warning, hallucination
--light #F4F6F9  --body #2D3748  --muted #64748B  --rule #DDE3EC  --navy-lt #EAF0F8
--rule is the border in Word, Excel and slides too (D5E2EE retired, 13 Nov 2026)
Status text: good #047857  caution #92400E  problem #B91C1C (the status set, design system Section 4)
Deprecated names: --primary --accent --text --bg --border (replace)
HTML font: Barlow (not DM Sans, Inter, Roboto, Arial). Word and PowerPoint: Calibri.
Contrast: every pair from gps-ai-html-design-system Section 4, the only GPS-AI contrast table (figures there, not here).
  Common fails: amber text off navy, teal text on navy, see-through white text on teal, on a role or sector colour or a gradient into one, or below .82 on navy (severity in html-checklist E9), a faded hover or tap state (H4).
Presentations: teal = trust, amber = activity (backgrounds; as text on navy only), navy = structure, danger red = risk.
```

**HLA courseware exception.** New Human-Led Leadership courseware (Certificate II, III and IV) uses the HLA brand pack in `document-formatting-branding`: teal 1A6B72, amber E8A020, slate 3A4A52, Arial, and "© Andrew Cooke [year]". This is a deliberate partner-programme look. Check those documents against that pack and that skill's document check instead of the values above and the Word look-and-layout checks (`references/word-checklist.md` says which). The voice, British English, banned-word, signature-phrase and dash and quote rules still apply. HLA files made before 10 October 2026 are not re-branded, so do not fail them on any look, layout or copyright item unless Andrew asks.

**Board AI tool and role stream exception.** Board AI Video Series companion tools and role stream documents keep their shipped look. Check Board AI tools against the master template in `gps-ai-boardai-tool-creator` and role stream documents against the templates in `gps-ai-role-stream-builder` `references/03-brand-and-document-types.md`, instead of the values above and the Word look-and-layout checks (`references/word-checklist.md` says which). The voice, British English, banned-word, signature-phrase and dash and quote rules are still checked in full. A Board AI tool keeps the framework counts its source video teaches: that is source fidelity, not a new framework, so it does not fail the odd-numbers rule. Likewise, shipped role stream content that is re-issued keeps its existing framework counts; new content in either follows the odd-numbers rule. The "GPS-AI (Growth & Profit Solutions AI)" first-mention rule also follows each template (the header band carries the brand).

**Series in progress keep their copyright footer.** Board AI Video Series tools and the live Legal sector briefing page (the master in `gps-ai-sector-briefing-builder`) keep their current footer until the series is complete, even when a tool is edited or reissued. Do not fail them on any footer or copyright item (K7). Apart from these, the copyright default applies to new documents and to documents built or reissued from 13 November 2026, including role stream documents (Andrew, 13 Nov 2026; `gps-ai-contact-and-cta-standards` Section 1).

## Choosing the mode

| Deliverable | Mode | Load |
|---|---|---|
| HTML page or tool (accessibility check included), including pages of a GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub), role briefing pages (`gps-ai-role-briefing-builder`) and sector briefing pages (`gps-ai-sector-briefing-builder`) | 1 | `references/shared-checks.md`, `references/html-checklist.md`, `gps-ai-contact-and-cta-standards/references/04-andrew-block-css.md` |
| Word document or its build script | 2 | `references/shared-checks.md`, `references/word-checklist.md`, the Word rules (Components and quality standards) in `gps-ai-document-style-system` |
| Presentation (.pptx) | 3, then 3C | `references/shared-checks.md`, `references/pptx-checklist.md`, `references/pptx-colour-semantics.md` |
| PowerPoint asks to repair a file | 3C | nothing extra |
| Spreadsheet (.xlsx) | 4 | `references/xlsx-build-standards.md` Section 9, `references/shared-checks.md` Section K |
| Written content (article, post, proposal text, email sequence) | 5 | `references/shared-checks.md`, `references/content-checklist.md` |
| A Claude Docs or Slides artifact | 5 | as Mode 5; view the artifact for the visual checks and skip file-format checks |
| "Quick check", short on time | 6 | nothing extra |

Load only what the mode needs. If the deliverable type is unclear, ask which it is. Say which mode you are running before you start.

Every mode runs the shared checks first (Voice, Contact, Brand name, CTA sequence), then the type checklist.

## Mode 1 - HTML audit
Run shared checks, then `html-checklist.md` sections A to H: constants, tokens, Andrew blocks, CTA, accessibility, typography, responsive, touch targets. For an accessibility check (screen reader, contrast, keyboard) of a GPS-AI page, run this mode with Sections E, G and H leading, after the shared checks: use it rather than `design:accessibility-review` or `design-skills:accessibility-audit`, whose general advice is not tied to GPS-AI's tokens and colour rules. Before Section D, work out which email chooser the page has (current, older, or a site template's own): the start of Section D says how to judge each. An older chooser passes with one "move to the 2.3 version at the next edit" warning; a template's own chooser never fails the site, and its issues go under "Template ideas". Also look for leftover internal wireframe labels showing as visible text, and claims stronger than their sources.

**Pages that generate text** (framework kit pages, any tool with a PDF or Copy button): the dash and quote sweep covers more than the visible page. Sweep the JavaScript strings and the generated PDF and Copy text too: no curly quotes, no long dashes, no ellipsis character (generate the text and sweep it; for framework kit pages the engine's `test_page.py` does this). Check that the page's own class names do not clash with the design system's components (a badge class `num` once broke the guide cards). Warn, never fail, when a generated PDF uses a font other than Barlow: jsPDF's built-in Helvetica counts, until Barlow is embedded.

## Mode 2 - Word audit
Run shared checks, then `word-checklist.md` sections A to G: page setup, typography, colour, header and footer, callouts, credentials, voice. Run the verification block in `gps-ai-document-style-system` (dash, quote and spelling sweep on the extracted text; page-number fields) and render the document to look at every page.

## Mode 3 - Presentation audit
Run shared checks, then `pptx-checklist.md` sections A to F, then colour semantics G1 to G8 from `pptx-colour-semantics.md`, then Mode 3C. Render and look at every slide.

## Mode 3B - Build standards for presentation builders
Building is the building skill's job (`presentation-architect`, `pptx`, `gps-ai-document-style-system`). When those build a GPS-AI deck in pptxgenjs, they use `references/pptx-build-standards.md` (constants, slide types, the five slide templates, build gate) and `references/pptx-colour-semantics.md`, decided before any slide code is written. Builds and notes that work:
- `LAYOUT_WIDE`; three masters (WHITE, DARK, AMBER) with footer text and a `slideNumber` field.
- Write `pres.company` with `&amp;`.
- Cards: icon top-left, number top-right, title below the icon at full card width.
- Click-by-click builds: name each element that appears on click N with an `objectName` starting `bN_`, then run `animate.py` below on the saved file.
- Speaker notes in the GPS-AI format: LEAD, TIME, PURPOSE, SAY (with `[click]` markers), SHOW AND CLICK, LAND IT, ASK THE ROOM, WHILE THEY WORK, IF ASKED, BRIDGE, SOURCE.
- 20pt minimum, including captions and source lines that carry meaning.
Slide density (points per slide) is set by `presentation-architect`; this skill checks the 20pt minimum and the build standards.
Afterwards run Mode 3C, then Mode 3.

```python
# animate.py  usage: python3 animate.py raw.pptx final.pptx
# Adds a fade entrance per click group (bN_ names) and fixes the slide-number id clash.
import re, sys, zipfile, collections
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src); zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
pat = re.compile(r'<p:(sp|pic)>\s*<p:nv(?:Sp|Pic)Pr>\s*<p:cNvPr id="(\d+)" name="b(\d+)_[^"]*"')
for item in zin.infolist():
    data = zin.read(item.filename)
    if re.match(r'ppt/slides/slide\d+\.xml$', item.filename):
        xml = data.decode('utf8')
        ids = [int(v) for v in re.findall(r'<p:cNvPr id="(\d+)"', xml)]
        mm = re.search(r'<p:cNvPr id="(\d+)" name="Slide Number Placeholder', xml)
        if mm and ids.count(int(mm.group(1))) > 1:
            xml = xml.replace(mm.group(0), '<p:cNvPr id="%d" name="Slide Number Placeholder' % (max(ids) + 1), 1)
        groups = collections.OrderedDict(); kinds = {}
        for k, sid, n in pat.findall(xml):
            groups.setdefault(int(n), []).append(sid); kinds[sid] = k
        if groups:
            c = [2]
            def nid():
                c[0] += 1; return c[0]
            clicks = []
            for n in sorted(groups):
                effs = []
                for j, sid in enumerate(groups[n]):
                    node = 'clickEffect' if j == 0 else 'withEffect'
                    effs.append(f'<p:par><p:cTn id="{nid()}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set><p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="400"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>')
                a, b = nid(), nid()
                clicks.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>' + ''.join(effs) + '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
            bld = ''.join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for n in groups for s in groups[n] if kinds[s] == 'sp')
            timing = ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>' + ''.join(clicks) + '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>' + (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>')
            xml = xml.replace('</p:clrMapOvr>', '</p:clrMapOvr>' + timing, 1)
        data = xml.encode('utf8')
    zout.writestr(item, data)
zout.close()
```

## Mode 3C - PowerPoint-safe gate
Run after every deck build or edit, and whenever PowerPoint asks to repair a file. A file can pass the pptx validator and render perfectly in LibreOffice yet still make PowerPoint demand a repair, and a repair can silently delete content. So never let Andrew use a repaired copy: fix the source and reissue. The two known causes are a line drawn with a negative height (draw it with a positive height and `flipV: true`) and pptxgenjs giving the slide-number placeholder id 25, which clashes on slides with 24 or more objects (`animate.py` fixes this).

Run this in the unzipped final file; every check must pass:

```python
import re, glob, os
probs = []
ct = open('[Content_Types].xml').read()
for f in glob.glob('ppt/slides/slide*.xml'):
    x = open(f).read(); n = f.split('/')[-1]
    ids = re.findall(r'<p:cNvPr id="(\d+)"', x)
    if len(ids) != len(set(ids)): probs.append(n + ' S1 duplicate shape ids')
    if any(int(v) < 0 for v in re.findall(r'(?:cx|cy|x|y)="(-?\d+)"', x)): probs.append(n + ' S2 negative size/position')
    sp = set(re.findall(r'<p:sp>\s*<p:nvSpPr>\s*<p:cNvPr id="(\d+)"', x))
    for t in set(re.findall(r'spTgt spid="(\d+)"', x)):
        if t not in ids: probs.append(n + ' S3 animation targets missing shape ' + t)
    for t in re.findall(r'bldP spid="(\d+)"', x):
        if t not in sp: probs.append(n + ' S3 build entry on non-shape ' + t)
    ctn = re.findall(r'<p:cTn id="(\d+)"', x)
    if len(ctn) != len(set(ctn)): probs.append(n + ' S4 duplicate timing ids')
    r = open('ppt/slides/_rels/' + n + '.rels').read()
    for tgt in re.findall(r'Target="([^"]+)"', r):
        if not os.path.exists(os.path.normpath(os.path.join('ppt/slides', tgt))): probs.append(n + ' S5 missing part ' + tgt)
for f in glob.glob('ppt/slideLayouts/*.xml') + glob.glob('ppt/slideMasters/*.xml') + glob.glob('ppt/notesSlides/*.xml'):
    ids = re.findall(r'<p:cNvPr id="(\d+)"', open(f).read())
    if len(ids) != len(set(ids)): probs.append(f + ' S1 duplicate ids')
for m in glob.glob('ppt/media/*'):
    if 'Extension="%s"' % m.rsplit('.', 1)[1] not in ct: probs.append('S6 no content type for ' + m)
if glob.glob('**/*vba*', recursive=True): probs.append('S7 macros present')
if any('TargetMode="External"' in open(p, errors='ignore').read() for p in glob.glob('**/*.rels', recursive=True)): probs.append('S7 external links present')
print('problems:', probs or 'none')
```

S1 unique shape ids, S2 no negative sizes or offsets, S3 every animation target exists, S4 unique timing ids, S5 every relationship target exists, S6 every media type registered, S7 no macros or external links. Then run the pptx skill's validator and look at every slide. If a repair prompt still appears, ask Andrew for its exact wording and, if possible, the repaired copy to compare.

## Mode 4 - Spreadsheet audit
Run `xlsx-build-standards.md` Section 9 (X1 to X20) and shared checks Section K. Recalculate with the xlsx skill's `recalc.py` (find it with `find / -name recalc.py -path '*xlsx*' 2>/dev/null`; the path written in the reference file is out of date). Zero formula errors before delivery. Building a spreadsheet belongs to the `xlsx` skill, using Sections 1 to 8 of the same reference.

## Mode 5 - Written content audit
Run shared checks (Voice leads), then `content-checklist.md` A to F: taglines, frameworks, British English, structure, content-type rules, contact and CTA.

## Mode 6 - Quick scan
No extra files. Check only the auto-fails below that apply to the deliverable, and report in under ten lines.

## Auto-fails (any one blocks delivery)

All types:
- Wrong email or booking link, or the phone number where the contact skill's phone rule says leave it out.
- A banned word, fear without a way forward, or overpromising.
- American spelling in client content.
- An even-numbered framework.
- GPS-AI not hyphenated, or not written out on first mention.
- Any em dash, en dash or curly quote (sweep the extracted text for U+2014, U+2013, U+2018, U+2019, U+201C, U+201D; all must be zero).
- A signature phrase in altered wording.

HTML: a bare `mailto:`; an email button that opens nothing, or opens the chooser with no address; a missing `:root` token block or deprecated variable names; a font other than Barlow; amber text on white, `--light` or teal; any other NEVER USE contrast pair (`references/html-checklist.md` E1; teal or muted small text on `--navy-lt` is a warning on pages made before 12 Nov 2026); see-through white text at .62 or below on navy, or any on teal (E9); a button or tab faded with `opacity` on hover, tap or focus (warning on pages made before 13 Nov 2026; `references/html-checklist.md` H4); body text under 14px on desktop or mobile; no 768px and 480px breakpoints; a fixed page width instead of max-width; the CTA before the Andrew block (except a GPS-AI blog article that meets `references/shared-checks.md` P1's exception).

Word: `PageNumber()` instead of `SimpleField('PAGE')`; no cover page on a client deliverable; a footer without Andrew's name, teal, amber or muted text on a pale fill, or `7A9DC0` anywhere (each a warning on documents made before 12 Nov 2026; `references/word-checklist.md` D2, E7, C2); Heading 1 not navy or Heading 2 not teal (HLA courseware: per the HLA brand pack instead); no footer or page numbers (Board AI tools and role stream documents: cover, headings, footer and page numbers per their own template instead); `ShadingType.SOLID`.

Spreadsheets: any formula error; Python-calculated values where formulas belong; no navy title banner; no Instructions tab, or a wrong email on it; not recalculated.

Presentations: body text under 20pt on a content slide; teal on any risk, hallucination, data-error or ISN'T content; a white icon on a pale or white card; amber text on white; any Mode 3C failure.

Everything else found is a warning: fix before the next version and record it in the report.

## Report

```
GPS-AI BRAND QA - [deliverable] - [date] - Mode [n]
Shared: Voice [ ] Contact [ ] Brand name [ ] CTA sequence [ ]
[Type sections for this mode, each pass / fail / warn]
Result: [n] auto-fails, [n] warnings - READY / NEEDS FIXES
Fixes needed, most serious first:
1.
Warnings for the next version:
-
Not checked (and why):
-
Template ideas (site templates only; for the template's HARVEST.md, through gps-ai-website-starter):
-
```

Rank fixes in this order: PowerPoint-safe failures, wrong contact details, colour and token errors, font, colour-signal errors, layout and breakpoints, CTA order, formula errors, voice and language.

If a file cannot be opened or rendered, say so, run the text checks on whatever is available, and list the visual checks under "Not checked" rather than passing them.

## After the report

Offer to fix in place if the source is in hand; otherwise give exact find-and-replace instructions. After fixing, rerun the same mode and confirm every auto-fail is cleared. The deliverable is done when the report reads READY with nothing left under "Not checked", or Andrew has accepted what remains.

Skills that hand finished client deliverables here as their last step: `proposal-generator` (Mode 2), `thought-leadership-writer` and `email-sequence-builder` (Mode 5), `presentation-architect` (3C then 3), `netlify-diagnostic-app-builder`, `gps-ai-role-briefing-builder` and `gps-ai-sector-briefing-builder` pages, `gps-ai-public-site-builder` and `gps-ai-member-hub-builder` pages of GPS-AI sites, `gps-ai-framework-kit-builder` pages, and `gps-ai-html-design-system` builds (Mode 1), `gps-ai-framework-kit-builder` slides (3C then 3), `gps-ai-workshop-review-rebuild` (2, 3C, 3), `case-study-producer` and `real-case-study-builder` (2 or 5), `ai-transformation-consulting` deliverables (2 or 5).

## Skill record
- Version: 3.13 (21 November 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: one independent review across the leftovers round, 13 Nov 2026 (website skills set, Stage 4 loose ends, part L)
- Full history: Notion > Skills Register > gps-ai-brand-qa
- Recent changes (last 3):
  - 3.13 (21 Nov 2026): Mode 1 sweeps JavaScript strings and generated PDF and Copy text for curly quotes, long dashes and the ellipsis character, checks class-name clashes, and warns when a generated PDF uses a non-brand font; gps-ai-framework-kit-builder added to the skills that hand work here (P26-050)
  - 3.12 (13 Nov 2026): leftovers round: G8 no longer says the role briefing pages ship the `hidden`-then-`clip` `@supports` pattern (they use `clip` only since role builder 3.7; the line now reads "for example in an `@supports` block"); E9 and B8 gain the gradient rule (Andrew, 13 Nov 2026): text on a role or sector colour, or a gradient from navy into one, is solid white only, never see-through or amber, owned by `gps-ai-html-design-system` Section 4 (one warning on pages made before 13 Nov 2026 that still reach 4.5:1)
  - 3.11 (13 Nov 2026): Sweep 4b: the Word checklist's colour table (checked by C2) now allows the status set, good `047857`, caution `92400E`, problem `B91C1C`, which `brand.js` has carried since Sweep 4; without it C2 failed any Word document showing a risk rating (found while bringing the ISO 42001 client briefing onto the style system); C3 allows an amber number or letter badge with navy bold text