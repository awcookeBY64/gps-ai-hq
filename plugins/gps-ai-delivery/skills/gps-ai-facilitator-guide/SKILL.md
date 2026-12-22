---
name: "gps-ai-facilitator-guide"
description: "Builds GPS-AI's printed slide-by-slide facilitator guide (MGI layout) for any session with a deck: workshop, webinar, solo recording, or a framework kit's 15, 30 and 60 minute facilitator notes. Use for facilitator guide, run sheet with slides, presenter guide, facilitator notes."
---

# GPS-AI Facilitator Guide

The printed guide Andrew keeps beside the laptop or lectern: a run sheet, a cut order, a before-the-day page, then two slides per page with the slide picture, its timing and what to do and say. The pattern is the MGI Emerging Leaders guide ("Leading People, Not Platforms", Facilitator Guide v3, 12 Nov 2026), reused for the three ADM webinar editions (P26-040, 13 Nov 2026).

**What it is not.** It condenses what already exists; nothing in it is new. The full spoken words stay in the deck's speaker notes (or the printed recording script), and the platform detail stays in the runbook. For a webinar this keeps `gps-ai-webinar-production-line` Correction 1 intact: the runbook (Workstream C) stays operational-only, and this guide is a printed summary of B and C, never a replacement for either.

**Who calls it.** `gps-ai-workshop-developer` (Phase 2 or 5), `gps-ai-webinar-production-line` (after Workstreams B and C are approved), `gps-ai-framework-kit-builder` (a framework kit's facilitator notes in 15, 30 and 60 minute versions), or Andrew directly ("make a facilitator run sheet like the MGI one").

**Framework kits.** A kit has no runbook, so before building, set out a short timing plan for each length (which kit slides, which page activity, how many minutes each) and get Andrew's approval: that plan stands in for the runbook in the checks below. Build one guide per length, each filed as an edition in the kit's project. The Say lines come from the speaker notes in the kit's content file; the activities are the kit's interactive page and worksheet.

## Before building: three checks

1. **Which edition and deck.** Name the deck (Claude Slides slug or file) and the edition. If a request is ambiguous ("the 60-minute one"), state the reading taken. Kit filing follows `gps-ai-filing-system` (Editions).
2. **Live sources, not old copies.** Read the deck's current speaker notes. A build script saved before the deck's latest version may be out of date: compare the deck's version time with the script's save time, and read the live slide files where the deck is newer. Read the approved runbook for timings, checkpoints, polls and chat messages.
3. **Conflicts go on the page, not into the text.** Where the notes and the approved runbook differ, follow the runbook and list the difference under "Still to confirm", so Andrew can fix the master. Never quietly pick a side.

## What each guide contains

**Front pages**
1. Run sheet table: time, section, slides, minutes, with a total row. Sections in odd numbers where the deck allows (the deck's own sections first).
2. Time bank: the cut order from the runbook's checkpoints (Cut 1, Cut 2...), what each saves where it is known, and a "Never cut" line. For a recording: pace, pauses and stumbles instead.
3. Before the day: room or platform set-up, screens, messages to paste word for word, a pre-flight timeline, "Still to confirm" (open items, conflicts, placeholders), and "How to read the slide pages". Ends with the internal-document line.

**Each slide (two per page)**
- Left, pale blue: section and its time span; the slide picture; "Slide n of N" and its minutes; clock time (or minutes into the video); running total; tags such as NEVER CUT, SKIP FIRST IF LATE or a checkpoint.
- Right: one bold line in the participant's voice (what they leave the slide with); then only the blocks that apply, in this order: Key points (three), Run it (hand-outs, Zoom actions, timed Calls), Say (one line from the notes), Ask and Expect, Watch for, If asked (approved answers only), Segue.
- Write each slide's data to fit two slides a page from the start: three key points, at most two Run it lines, one Say line, at most two Watch for lines and one If asked answer. A guide that falls to one slide a page has data that is too long; trim the data, never the layout, and render every page (Build, step 4).

**By format**

| Format | Times | Run it carries | Leave out |
|---|---|---|---|
| Room workshop | Clock, with breaks and buffers as rows | Hand-outs, what people produce, timed Calls | - |
| Zoom webinar | Clock; checkpoints as tags | Polls (launch, end, share), chat read-outs, paste messages | - |
| Solo recording | Minutes into the video, estimated from the script at about 120 words a minute (say so) | Count three on "Your turn", pause-the-recording keys at chapter ends | Ask, Expect, If asked |

## Build

1. Write a data file (`<edition>.js`, format below) from the sources. Keep every Say line to the notes' words; take If asked answers from the runbook's contingency scripts, the notes' IF ASKED lines and the Q&A bank.
2. Slide pictures: export or find the deck's PDF (Claude Slides: Share, Export, PDF; or the dated snapshot in the edition folder), then `pdftoppm -png -scale-to-x 660 -scale-to-y -1 deck.pdf thumbs/slide`. Check the page count and order match the data file. Without a PDF the builder draws a coloured card per slide (navy, white or amber): fine for a dry run, replace before final.
3. `node build_guide.js <edition>.js <out>.docx thumbs` (builder below; it imports `gps-ai-document-style-system`). It stops if the slide minutes don't add up to `expectTotal`.
4. Run the style system's verification block, render to PDF, and look at every page (two slides per page, no row split, nothing cut off).
5. File as `YYYY-MM-DD_<ID>_<Edition>-Facilitator-Guide_draft-v01` (.docx and .pdf) in the edition folder; `final` only after Andrew approves. Save the data file and builder beside the project's other build scripts so the guide can be rebuilt after dry-run fixes.

## Data file format

```javascript
module.exports = {
  coverTitle: ['Line one', 'line two'], coverLine: 'Event, date, time, platform',
  date: '13 November 2026', version: '0.1 (draft)', headerRight: 'Owner webinar  ·  24 Nov 2026',
  start: '10:00',            // clock start; null for a recording (minutes into the video)
  expectTotal: 1800,         // seconds; the build fails if the slides don't add up
  runSheetTitle: 'Run sheet: 10:00 to 10:30 am AWST', intro: ['One paragraph'], totalNote: '30 content, no buffer',
  sections: [{ name: 'Opening', from: 1, to: 5 }],
  front: [ { h2: 'Time bank: if you are running behind' }, { p: '...' }, { bullets: ['...'] },
           { section: ['02', 'Before Tuesday'] }, { h3: '...' },
           { table: { cols: ['A','B','C'], widths: [1100, 1900, 6026], rows: [['','','']] } } ],
  slides: [{
    type: 'navy' | 'white' | 'amber', kicker: 'Poll 1', title: 'On-slide title', dur: 60,  // seconds
    tags: ['Never cut'], takeaway: 'Participant-voice line.',
    key: ['', '', ''], run: [['Zoom', 'launch Poll 1...']], calls: [['3 min', '"Pens down."']],
    say: '', ask: '', expect: '', watch: [''], ifAsked: [['Question', 'Answer']], segue: '',
  }],
};
```

Table widths in `front` must add up to 9026.

## Rules that hold every time

1. Nothing new: every line traces to the notes, the runbook or the script. Reword only to shorten.
2. British English, straight quotes, no dashes, no banned words; odd-numbered lists for frameworks (data tables can have any number of rows).
3. Internal document: no signature block or booking call to action; end with the internal-document line.
4. Times must add up; the builder checks the total, and you check the section totals against the runbook.
5. Any change after a dry run goes into the deck or runbook first, then the guide is rebuilt. Never hand-edit the Word file.

## Builder script (save as build_guide.js)

```javascript
// GPS-AI facilitator guide builder. Usage: node build_guide.js <data.js> <out.docx> [thumbDir]
// thumbDir holds slide-01.png ... slide-NN.png; without it each slide shows a coloured card.
const fs = require('fs'), path = require('path'), os = require('os');
const synced = path.join(os.homedir(), '.claude/skills/synced');
const roots = [
  ...(fs.existsSync(synced) ? fs.readdirSync(synced).map(d => path.join(synced, d)) : []),
  '/mnt/skills/user', path.join(os.homedir(), '.claude/skills'),
];
const STYLE_PATH = [...roots.map(r => path.join(r, 'gps-ai-document-style-system/scripts')), './scripts']
  .find(p => fs.existsSync(path.join(p, 'brand.js')));
if (!STYLE_PATH) throw new Error('gps-ai-document-style-system scripts not found');
const brand = require(STYLE_PATH + '/brand');
const comp = require(STYLE_PATH + '/components');
const doc = require(STYLE_PATH + '/document');
const docx = require(require.resolve('docx', { paths: [STYLE_PATH] }));
const { Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  ImageRun, VerticalAlign } = docx;

const D = require(path.resolve(process.argv[2]));
const OUT = process.argv[3];
const THUMBS = process.argv[4];
const C = brand.colors;
const NONE = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const NOB = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
const LINE = { style: BorderStyle.SINGLE, size: 4, color: C.rule };
const BOX = { top: LINE, bottom: LINE, left: LINE, right: LINE };

function clock(sec) {
  const [h0, m0] = D.start.split(':').map(Number);
  const t = h0 * 3600 + m0 * 60 + sec;
  const h = Math.floor(t / 3600), m = Math.floor((t % 3600) / 60), s = t % 60;
  const hh = ((h + 11) % 12) + 1;
  return `${hh}:${String(m).padStart(2, '0')}${s ? ':' + String(s).padStart(2, '0') : ''}`;
}
function elapsed(sec) { const m = Math.floor(sec / 60), s = sec % 60; return `${m}:${String(s).padStart(2, '0')}`; }
const when = sec => (D.start ? clock(sec) : elapsed(sec));
function mins(sec) { const m = Math.floor(sec / 60), s = sec % 60; if (!m) return `${s} sec`; return s ? `${m} min ${s} sec` : `${m} min`; }
const num = sec => String(Math.round(sec / 6) / 10);

let t = 0;
D.slides.forEach((s, i) => { s.n = i + 1; s.from = t; t += s.dur; s.to = t; });
const TOTAL = t;
if (D.expectTotal && TOTAL !== D.expectTotal) throw new Error(`total ${TOTAL} != ${D.expectTotal}`);
D.sections.forEach(sec => { const ss = D.slides.filter(s => s.n >= sec.from && s.n <= sec.to); sec.start = ss[0].from; sec.end = ss[ss.length - 1].to; });
const sectionOf = n => D.sections.find(sec => n >= sec.from && n <= sec.to);

const r = (text, o = {}) => comp.run(text, o);
const para = (runs, o = {}) => new Paragraph({ spacing: { before: o.before ?? 0, after: o.after ?? 40 },
  keepNext: !!o.keepNext, shading: o.shade ? { fill: o.shade, type: ShadingType.CLEAR, color: 'auto' } : undefined, children: runs });
const label = (text, o = {}) => para([r(text, { size: 15, bold: true, color: C.teal, allCaps: true })], { before: o.first ? 0 : 70, after: 20, keepNext: true });
const bul = (runs) => new Paragraph({ bullet: { level: 0 }, spacing: { before: 0, after: 30 },
  children: (Array.isArray(runs) ? runs : [{ text: runs }]).map(x => r(x.text, { size: 18, bold: x.bold, italics: x.italics, color: x.color })) });

function slideCard(s) {
  const W = 3300, H = 1860;
  if (THUMBS) {
    const f = path.join(THUMBS, `slide-${String(s.n).padStart(2, '0')}.png`);
    if (fs.existsSync(f)) return new Paragraph({ spacing: { before: 60, after: 60 }, children: [new ImageRun({
      type: 'png', data: fs.readFileSync(f), transformation: { width: 220, height: 124 } })] });
  }
  const look = { navy: [C.navy, C.white, C.amber], amber: [C.amber, C.navy, C.navy], white: [C.white, C.navy, C.teal] }[s.type];
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], borders: NOB,
    rows: [new TableRow({ height: { value: H, rule: 'exact' }, cantSplit: true, children: [new TableCell({
      width: { size: W, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
      shading: { fill: look[0], type: ShadingType.CLEAR, color: 'auto' }, borders: s.type === 'white' ? BOX : NOB,
      margins: { top: 120, bottom: 120, left: 200, right: 200 },
      children: [ para([r(s.kicker || '', { size: 14, bold: true, color: look[2], allCaps: true })], { after: 60 }),
                  para([r(s.title, { size: 22, bold: true, color: look[1] })], { after: 0 }) ] })] })] });
}

function leftCell(s) {
  const sec = sectionOf(s.n);
  const kids = [
    para([r(sec.name, { size: 15, bold: true, color: C.teal, allCaps: true })], { after: 10 }),
    para([r(`Section: ${when(sec.start)} to ${when(sec.end)}  (${mins(sec.end - sec.start)})`, { size: 15, color: C.muted })], { after: 80 }),
    slideCard(s),
    para([r(`Slide ${s.n} of ${D.slides.length}`, { size: 22, bold: true, color: C.navy }), r(`    ${mins(s.dur)}`, { size: 22, bold: true, color: C.teal })], { before: 80, after: 20 }),
    para([r(`${when(s.from)} to ${when(s.to)}`, { size: 19, color: C.body })], { after: 10 }),
    para([r(`Running total: ${mins(s.to)} of ${mins(TOTAL)}`, { size: 15, color: C.muted })], { after: 40 }),
  ];
  (s.tags || []).forEach(tg => kids.push(para([r(tg, { size: 15, bold: true, color: C.navy, allCaps: true })], { after: 20 })));
  return kids;
}

function rightCell(s) {
  const k = [para([r(s.takeaway, { size: 21, bold: true, color: C.navy })], { after: 60 })];
  const block = (name, items, first) => { if (!items || !items.length) return; k.push(label(name, { first })); items.forEach(i => k.push(bul(i))); };
  block('Key points', s.key, true);
  if (s.run && s.run.length) { k.push(label('Run it')); s.run.forEach(([lead, text]) => k.push(bul([{ text: lead + ': ', bold: true }, { text }]))); }
  if (s.calls && s.calls.length) k.push(bul([{ text: 'Calls: ', bold: true }, ...s.calls.flatMap(([tm, txt]) => [{ text: tm + ' ', bold: true, color: C.teal }, { text: txt + '  ' }])]));
  if (s.say) block('Say', [[{ text: s.say, italics: true }]]);
  if (s.ask) { k.push(label('Ask')); k.push(bul([{ text: s.ask, italics: true }])); if (s.expect) k.push(bul([{ text: 'Expect: ', bold: true }, { text: s.expect }])); }
  block('Watch for', s.watch);
  if (s.ifAsked && s.ifAsked.length) { k.push(label('If asked')); s.ifAsked.forEach(([q, a]) => k.push(bul([{ text: `"${q}" `, italics: true }, { text: a }]))); }
  if (s.segue) k.push(para([r('SEGUE  ', { size: 15, bold: true, color: C.navy }), r(s.segue, { size: 19, italics: true, color: C.navy })], { before: 80, after: 0, shade: C.navyLt }));
  return k;
}

const slideRow = s => new TableRow({ cantSplit: true, children: [
  new TableCell({ width: { size: 3600, type: WidthType.DXA }, shading: { fill: C.navyLt, type: ShadingType.CLEAR, color: 'auto' },
    borders: BOX, margins: { top: 140, bottom: 140, left: 140, right: 140 }, children: leftCell(s) }),
  new TableCell({ width: { size: 5426, type: WidthType.DXA }, borders: BOX, margins: { top: 140, bottom: 140, left: 180, right: 160 }, children: rightCell(s) }) ] });
const slideTable = rows => new Table({ width: { size: 9026, type: WidthType.DXA }, columnWidths: [3600, 5426], rows });
const pageBreak = () => new Paragraph({ pageBreakBefore: true, spacing: { before: 0, after: 0 }, children: [new TextRun({ text: '', size: 2 })] });

const kids = [comp.sectionHeader('01', D.runSheetTitle)];
D.intro.forEach(x => kids.push(comp.p(x, { size: 19 })));
const rows = D.sections.map(sec => [`${when(sec.start)} to ${when(sec.end)}`, sec.name, sec.from === sec.to ? String(sec.from) : `${sec.from} to ${sec.to}`, num(sec.end - sec.start)]);
rows.push(['', `Total${D.totalNote ? ': ' + D.totalNote : ''}`, `${D.slides.length} slides`, num(TOTAL)]);
kids.push(comp.table(['Time', 'Section', 'Slides', 'Minutes'], rows, [2300, 4126, 1300, 1300]), comp.spacer(120));
D.front.forEach(part => {
  if (part.h2) kids.push(comp.h2(part.h2));
  if (part.h3) kids.push(comp.h3(part.h3));
  if (part.section) kids.push(comp.sectionHeader(part.section[0], part.section[1]));
  if (part.p) kids.push(comp.p(part.p, { size: 19 }));
  if (part.bullets) part.bullets.forEach(b => kids.push(comp.bullet(b, { size: 19 })));
  if (part.table) kids.push(comp.table(part.table.cols, part.table.rows, part.table.widths), comp.spacer(100));
  if (part.pageBreak) kids.push(pageBreak());
});
kids.push(comp.caption('Internal document, so it deliberately ends without a booking call to action.'));
for (let i = 0; i < D.slides.length; i += 2) { kids.push(pageBreak()); kids.push(slideTable(D.slides.slice(i, i + 2).map(slideRow))); }

const document = doc.createDocument({ title: D.coverTitle, documentLabel: 'Facilitator Guide', description: D.coverLine,
  date: D.date, version: D.version, headerLeft: 'GPS-AI  ·  Facilitator Guide', headerRight: D.headerRight, children: kids });
doc.saveDocument(document, OUT).then(p => console.log('Generated', p, 'slides', D.slides.length, 'total', TOTAL / 60, 'min'));
```

Worked examples (data files): ADM Webinar Claude Project, `claude/ADM-Owner-Facilitator-Guide-data-v1.js` (Zoom webinar), `claude/ADM-Board-Facilitator-Guide-data-v1.js` (Zoom webinar with notes and runbook conflicts), `claude/ADM-Full-Recording-Facilitator-Guide-data-v1.js` (solo recording).

## Skill record
- Version: 1.2 (25 November 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: first build, ADM owner, board and recording editions (P26-040), 13 Nov 2026
- Full history: Notion > Skills Register > gps-ai-facilitator-guide
- Recent changes (last 3):
  - 1.2 (25 Nov 2026): write each slide's data to the two-per-page fit from the start (three key points, two Run it, one Say, two Watch for, one If asked), learned when the P26-044 Protect guide first built at one slide a page (decision 122)
  - 1.1 (21 Nov 2026): framework kits added as a caller: 15, 30 and 60 minute facilitator notes, an approved timing plan in place of a runbook, one guide per length, Say lines from the kit's content file (P26-050)
  - 1.0 (13 Nov 2026): first version, from the MGI Emerging Leaders guide v3 layout and the three ADM edition guides; builder script included; formats for room workshop, Zoom webinar and solo recording