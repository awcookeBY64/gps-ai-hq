/**
 * Framework Kit Engine - build_worksheet.js
 * Printable worksheet for one edition of a framework kit, from the kit's content file.
 * Look and page set-up come from gps-ai-document-style-system; every word comes from
 * the content file (common.worksheet, with an edition's own worksheet block on top).
 *
 * Usage: node build_worksheet.js --content <kit.content.json> --edition E1 --out <file.docx>
 * Then render the PDF with LibreOffice: soffice --headless --convert-to pdf <file.docx>
 */
const fs = require('fs'), path = require('path'), os = require('os');

/* ---------- find the document style system ---------- */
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
const docx = doc.docx;
const { Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  AlignmentType, VerticalAlign, HeightRule } = docx;

/* ---------- arguments ---------- */
const arg = n => { const i = process.argv.indexOf('--' + n); return i > -1 ? process.argv[i + 1] : null; };
const K = JSON.parse(fs.readFileSync(arg('content'), 'utf8'));
// Engine kits (quadrant, sequence) have editions; the Tasks change kit (timeline, P26-053) is one edition with its own schema.
const LAYOUT = K.kit ? K.kit.layout : 'timeline';
const V = K.editions ? K.editions.find(e => e.key === (arg('edition') || 'E1')) : K;
if (!V) throw new Error('edition not found');
const C = K.common || {};
const W = Object.assign({}, C.worksheet || {}, K.editions ? (V.worksheet || {}) : (K.worksheet || {}));
const OUT = arg('out') || 'worksheet.docx';

/* ---------- tokens ---------- */
const col = brand.colors, sz = brand.size, CONTENT = brand.page.content;
const FONT = brand.font.primary;
const NONE = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const NOB = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
const line = (c = col.rule, s = 6) => ({ style: BorderStyle.SINGLE, size: s, color: c });
const WRITE = col.muted;           // write-on rules: muted grey, darker than the table rule so they print
const r = (text, o = {}) => new TextRun({ text, font: FONT, size: o.size || sz.body, bold: !!o.bold,
  italics: !!o.italics, color: o.color || col.body });
const para = (runs, o = {}) => new Paragraph({
  spacing: { before: o.before || 0, after: o.after === undefined ? 100 : o.after, line: o.line },
  alignment: o.align, keepNext: !!o.keepNext, keepLines: true, pageBreakBefore: !!o.pageBreak,
  children: (Array.isArray(runs) ? runs : [runs]).map(x => typeof x === 'string' ? r(x, o) : x),
});
const cell = (children, o = {}) => new TableCell({
  width: { size: o.w, type: WidthType.DXA },
  borders: o.borders || { top: NONE, bottom: NONE, left: NONE, right: NONE },
  shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: 'auto' } : undefined,
  margins: o.margins || { top: 60, bottom: 60, left: 100, right: 100 },
  verticalAlign: o.valign || VerticalAlign.TOP, columnSpan: o.span,
  children,
});
const table = (widths, rows, o = {}) => new Table({
  width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
  columnWidths: widths, borders: o.borders || NOB, rows,
});
const row = (cells, o = {}) => new TableRow({ cantSplit: true, children: cells,
  height: o.h ? { value: o.h, rule: o.exact ? HeightRule.EXACT : HeightRule.ATLEAST } : undefined });

/* headings */
/* headings as the style system's comp.heading (H1 navy 18pt, H2 teal 14pt, outline levels), plus a page-break option */
const H = (text, o = {}) => {
  const lv = o.level || 2, S = brand.space;
  const st = lv === 1 ? { size: sz.h1, color: col.navy, before: S.h1Before, after: S.h1After } : { size: sz.h2, color: col.teal, before: S.h2Before, after: S.h2After };
  return new Paragraph({ spacing: { before: o.before === undefined ? st.before : o.before, after: o.after === undefined ? st.after : o.after },
    keepNext: true, outlineLevel: lv - 1, pageBreakBefore: !!o.pageBreak, children: [r(text, { size: st.size, bold: true, color: st.color })] });
};
const lead = (head, text, o = {}) => para([r(head + '  ', { bold: true, color: col.navy, size: o.size }), r(text, { size: o.size })],
  { after: o.after || 90 });

/* write-on lines: n rows with a rule under each; optional right-hand text (for A H O) */
function writeLines(n, width, o = {}) {
  const right = o.right ? 1150 : 0;
  const rows = [];
  for (let i = 0; i < n; i++) {
    const b = { top: NONE, left: NONE, right: NONE, bottom: line(WRITE, 4) };
    const cells = [cell([para('', { after: 0 })], { w: width - right, borders: b, margins: { top: 0, bottom: 0, left: 0, right: 0 } })];
    if (right) cells.push(cell([para([r(o.right, { size: sz.small, color: col.navy, bold: true })], { after: 0, align: AlignmentType.RIGHT })],
      { w: right, borders: b, valign: VerticalAlign.BOTTOM, margins: { top: 0, bottom: 20, left: 0, right: 0 } }));
    rows.push(row(cells, { h: o.h || 380, exact: true }));
  }
  return table(right ? [width - right, right] : [width], rows);
}
/* a label followed by write-on lines */
const field = (label, n, o = {}) => [para([r(label, { bold: true, color: col.navy, size: sz.callout })], { before: o.before || 100, after: 0, keepNext: true }),
  writeLines(n, CONTENT, o)];

/* circle-one options: label, then the options set out in equal columns */
function options(label, opts, o = {}) {
  const LW = o.lw || 3100, ow = Math.floor((CONTENT - LW) / opts.length);
  const widths = [LW, ...opts.map((_, i) => i === opts.length - 1 ? CONTENT - LW - ow * (opts.length - 1) : ow)];
  return table(widths, [row([
    cell([para([r(label, { bold: true, color: col.navy, size: sz.callout })], { after: 0 })], { w: LW, margins: { top: 40, bottom: 40, left: 0, right: 80 } }),
    ...opts.map((t, i) => cell(t.map((x, j) => para([r(x, { size: j ? sz.small : sz.callout, color: col.body })], { after: 0 })),
      { w: widths[i + 1], margins: { top: 40, bottom: 40, left: 80, right: 80 } })),
  ])]);
}

/* ---------- FFWA (quadrant) wording helpers ---------- */
const SEQ = ['fr', 'fe', 'wa', 'as'];
const NUM = { fr: 1, fe: 2, wa: 3, as: 4 };
const PAIN = k => k === 'fr' || k === 'fe';
const qfill = k => PAIN(k) ? col.navy : col.teal;
const axis = k => { // "Pain, now" from the content file's axes
  const c = (k === 'fr' || k === 'fe') ? C.cols[0][0] : C.cols[1][0];
  const rw = (k === 'fr' || k === 'wa') ? C.rows[0][0] : C.rows[1][0];
  return c + ', ' + rw.toLowerCase();
};
const WALK = Object.fromEntries(V.steps_walk || []);
const dot = s => /[.!?]["']?$/.test(s) ? s : s + '.';

/* ---------- page 1: what it is, why, when, how (the PDF opening, in the page's order) ---------- */
function openingBlock(o) {
  const out = [];
  out.push(para([r(W.label.toUpperCase(), { size: sz.small, bold: true, color: col.teal })], { after: 40 }));
  out.push(H(o.title, { level: 1, before: 0, after: 60 }));
  if (o.subtitle) out.push(para([r(o.subtitle, { size: sz.h3, italics: true, color: col.teal })], { after: 40 }));
  out.push(para([r(o.brand || '', { size: sz.small, color: col.body })], { after: 160 }));
  out.push(H(W.what_heading, { before: 60 }));
  out.push(para(o.what, { after: 80 }));
  (o.whatMore || []).forEach(t => out.push(para(t, { after: 80 })));
  out.push(H(o.whyHead || W.why_heading));
  o.why.forEach(([h, t]) => out.push(lead(dot(h), t)));
  out.push(H(o.whenHead || W.when_heading));
  o.when.forEach(([h, t]) => out.push(lead(/[,.!?]$/.test(h) ? h : h + '.', t)));
  out.push(H(o.howHead));
  if (o.howIntro) out.push(para(o.howIntro, { after: 100 }));
  o.how.forEach(([h, t], i) => out.push(lead((i + 1) + '. ' + dot(h), t)));
  (o.after || []).forEach(x => out.push(x));
  if (o.credit) out.push(para([r(o.creditHead + '. ', { bold: true, color: col.navy, size: sz.small }), r(o.credit, { size: sz.small })], { before: 140, after: 0 }));
  return out;
}
function opening() { // FFWA
  const how = W.how_heading + ': ' + W.how_title.charAt(0).toLowerCase() + W.how_title.slice(1);
  return openingBlock({ title: V.page_title, subtitle: V.title, brand: W.brand_line || (C.slides || {}).brand_line,
    what: V.lede, why: V.why, when: V.when, howHead: how, howIntro: W.how_intro, how: V.guide || V.steps,
    creditHead: W.credit_heading, credit: V.background });
}

/* ---------- page 2: questions, quadrant by quadrant ---------- */
function questions() {
  const L = W.q_labels, out = [];
  out.push(H(W.questions_heading, { level: 1, pageBreak: true, before: 0 }));
  out.push(para(W.questions_intro, { after: 140 }));
  const LW = 2000, RW = CONTENT - LW;
  SEQ.forEach(k => {
    const q = V.q[k];
    const left = [
      para([r(String(NUM[k]), { size: 36, bold: true, color: col.white })], { after: 0 }),
      para([r(C.names[k], { size: sz.h3, bold: true, color: col.white })], { after: 40 }),
      para([r(axis(k), { size: sz.small, color: col.white })], { after: 0 }),
      para([r(C.depth[k], { size: sz.small, color: col.white, italics: true })], { after: 0 }),
    ];
    const S = sz.table;
    const right = [
      para([r(dot(V.desc[k]) + ' ', { size: S, bold: true, color: col.navy }), r(WALK[k] || '', { size: S })], { after: 70 }),
      para([r(L.open + '  ', { size: S, bold: true, color: col.navy }), r(q.open, { size: S })], { after: 30 }),
      para([r(L.deeper + '  ', { size: S, bold: true, color: col.navy }), r(q.deeper, { size: S })], { after: 30 }),
      para([r(L.check + '  ', { size: S, bold: true, color: col.navy }), r(q.check, { size: S })], { after: 70 }),
      para([r(L.respond + ':  ', { size: S, bold: true, color: col.navy }), r(L.fit + ' ', { size: S, bold: true, color: col.statusGood }), r(q.fit + '  ', { size: S }),
        r(L.miss + ' ', { size: S, bold: true, color: col.statusProblem }), r(q.miss, { size: S })], { after: 0 }),
    ];
    const bd = { top: line(), bottom: line(), left: line(), right: line() };
    out.push(table([LW, RW], [row([
      cell(left, { w: LW, fill: qfill(k), borders: bd, margins: { top: 100, bottom: 100, left: 140, right: 100 } }),
      cell(right, { w: RW, borders: bd, margins: { top: 100, bottom: 100, left: 160, right: 140 } }),
    ])]));
    out.push(para('', { after: 120 }));
  });
  return out;
}

/* ---------- page 3: the map ---------- */
function map() {
  const out = [];
  out.push(H(W.map_heading, { level: 1, pageBreak: true, before: 0, after: 100 }));
  out.push(para(W.map_intro, { after: 100 }));
  { const n = W.map_steps.length, w = Math.floor((CONTENT - 120 * (n - 1)) / n), ws = [];
    W.map_steps.forEach((_, i) => { ws.push(i === n - 1 ? CONTENT - (w + 120) * (n - 1) : w); if (i < n - 1) ws.push(120); });
    const cs = [];
    W.map_steps.forEach(([h, t], i) => {
      cs.push(cell([para([r((i + 1) + '. ' + h, { bold: true, color: col.navy, size: sz.small })], { after: 20 }), para([r(t, { size: sz.small })], { after: 0 })],
        { w: ws[cs.length], fill: col.navyLt, margins: { top: 60, bottom: 60, left: 110, right: 110 } }));
      if (i < n - 1) cs.push(cell([para('', { after: 0 })], { w: 120, margins: { top: 0, bottom: 0, left: 0, right: 0 } }));
    });
    out.push(table(ws, [row(cs)])); }
  out.push(para([r(W.key_label + '  ', { bold: true, color: col.navy, size: sz.callout }),
    ...W.key.flatMap(([a, n, m], i) => [r(a + ' = ' + n, { bold: true, color: col.navy, size: sz.callout }), r(' ' + m + (i < W.key.length - 1 ? '     ' : ''), { size: sz.callout })])],
    { before: 100, after: 0 }));
  out.push(...field(W.who_label, 1));
  out.push(...field(W.change_label, 1));
  out.push(para('', { after: 20 }));
  out.push(options(W.stage_label, V.stages.map(s => [s[1], '(' + s[2] + ')']), { lw: 2700 }));
  out.push(para('', { after: 20 }));

  // the 2 x 2 grid: columns Pain | Gain, rows Now | Later
  const half = CONTENT / 2 - 60, GAP = 120;
  const quad = k => {
    const head = table([half], [row([cell([
      para([r(NUM[k] + '  ' + C.names[k], { bold: true, color: col.white, size: sz.h3 })], { after: 0 }),
      para([r(axis(k) + '; ' + C.depth[k].toLowerCase(), { color: col.white, size: sz.small })], { after: 0 }),
    ], { w: half, fill: qfill(k), margins: { top: 40, bottom: 40, left: 120, right: 100 } })])]);
    return [head, writeLines(3, half, { right: 'A   H   O', h: 410 })];
  };
  const gridRow = (a, b) => row([
    cell(quad(a), { w: half, margins: { top: 0, bottom: 40, left: 0, right: 0 } }),
    cell([para('', { after: 0 })], { w: GAP, margins: { top: 0, bottom: 0, left: 0, right: 0 } }),
    cell(quad(b), { w: half, margins: { top: 0, bottom: 40, left: 0, right: 0 } }),
  ]);
  out.push(table([half, GAP, half], [gridRow('fr', 'wa'), gridRow('fe', 'as')]));

  out.push(options(W.future_label, W.future_options.map(t => [t])));
  out.push(...field(W.why_label, 1, { before: 80 }));
  out.push(...field(W.next_label, 1));
  out.push(para([r(W.count_label + ':   ', { bold: true, color: col.navy, size: sz.callout }),
    r(W.key.map(k => k[1] + ' ______').join('      '), { size: sz.callout })], { before: 140, after: 20 }));
  out.push(para(W.count_help, { size: sz.small, after: 80 }));
  return out;
}


/* ---------- shared: a coloured side panel next to a text panel ---------- */
function sideBlock(left, right, fill, o = {}) {
  const LW = o.lw || 2000, RW = CONTENT - LW;
  const bd = { top: line(), bottom: line(), left: line(), right: line() };
  return [table([LW, RW], [row([
    cell(left, { w: LW, fill, borders: bd, margins: { top: 90, bottom: 90, left: 140, right: 100 } }),
    cell(right, { w: RW, borders: bd, margins: { top: 90, bottom: 90, left: 160, right: 140 } }),
  ])]), para('', { after: o.gap === undefined ? 100 : o.gap })];
}
const lab = (t, S, c) => r(t, { size: S, bold: true, color: c || col.navy });
const txt = (t, S) => r(t, { size: S });
const S10 = sz.table;
/* a write-on line with a small label above it */
const labelledLine = (label, width, o = {}) => [
  para([r(label, { size: sz.micro + 1, color: col.body })], { after: 0, before: o.before || 40, keepNext: true }),
  writeLines(1, width, { right: o.right, h: o.h || 360 })];
/* circle-one options over several rows */
function optionRows(label, opts, perRow, o = {}) {
  const out = [];
  for (let i = 0; i < opts.length; i += perRow) {
    const chunk = opts.slice(i, i + perRow);
    while (chunk.length < perRow) chunk.push(['']);
    out.push(options(i === 0 ? label : '', chunk, o));
  }
  return out;
}

/* ---------- FFWA customers edition (E3) ---------- */
function questionsC() {
  const L = W.q_labels, out = [];
  out.push(H(W.questions_heading, { level: 1, pageBreak: true, before: 0 }));
  out.push(para(W.questions_intro, { after: 140 }));
  SEQ.forEach(k => {
    const q = V.q[k];
    const left = [
      para([r(String(NUM[k]), { size: 36, bold: true, color: col.white })], { after: 0 }),
      para([r(C.names[k], { size: sz.h3, bold: true, color: col.white })], { after: 40 }),
      para([r(axis(k), { size: sz.small, color: col.white })], { after: 0 }),
      para([r(C.depth[k], { size: sz.small, color: col.white, italics: true })], { after: 0 }),
    ];
    const right = [
      para([lab(dot(V.desc[k]) + ' ', S10), txt(WALK[k] || '', S10)], { after: 70 }),
      para([lab(L.ask + '  ', S10), txt(q.ask, S10)], { after: 30 }),
      para([lab(L.see + '  ', S10), txt(q.see.join('; ') + '.', S10)], { after: 70 }),
      para([lab(L.fit + ' ', S10, col.statusGood), txt(q.fit + '  ', S10), lab(L.miss + ' ', S10, col.statusProblem), txt(q.miss, S10)], { after: 0 }),
    ];
    out.push(...sideBlock(left, right, qfill(k), { gap: 120 }));
  });
  return out;
}
function mapC() {
  const out = [];
  out.push(H(W.map_heading, { level: 1, pageBreak: true, before: 0, after: 100 }));
  out.push(para(W.map_intro, { after: 60 }));
  out.push(...field(W.niche_label, 1));
  out.push(...field(W.short_label, 1));
  out.push(para('', { after: 60 }));
  const half = CONTENT / 2 - 60, GAP = 120;
  const quad = k => [table([half], [row([cell([
      para([r(NUM[k] + '  ' + C.names[k], { bold: true, color: col.white, size: sz.h3 })], { after: 0 }),
      para([r(W.hints[k], { color: col.white, size: sz.small })], { after: 0 }),
    ], { w: half, fill: qfill(k), margins: { top: 50, bottom: 50, left: 120, right: 100 } })])]),
    writeLines(W.lines_per_quadrant || 6, half, { h: 420 })];
  const gridRow = (a, b) => row([
    cell(quad(a), { w: half, margins: { top: 0, bottom: 120, left: 0, right: 0 } }),
    cell([para('', { after: 0 })], { w: GAP, margins: { top: 0, bottom: 0, left: 0, right: 0 } }),
    cell(quad(b), { w: half, margins: { top: 0, bottom: 120, left: 0, right: 0 } }),
  ]);
  out.push(table([half, GAP, half], [gridRow('fr', 'wa'), gridRow('fe', 'as')]));
  return out;
}
function sayC() {
  const out = [];
  out.push(H(W.say_heading, { level: 1, pageBreak: true, before: 0, after: 100 }));
  out.push(para(W.say_intro, { after: 120 }));
  const LW = 1900, RW = CONTENT - LW;
  out.push(table([LW, RW], W.frame.map(([h, t], i) => row([
    cell([para([r(h, { bold: true, color: col.white, size: sz.callout })], { after: 0 })],
      { w: LW, fill: i < 4 ? qfill(SEQ[i]) : col.navy, borders: { top: line(col.white, 12), bottom: line(col.white, 12), left: NONE, right: NONE }, margins: { top: 90, bottom: 90, left: 120, right: 100 } }),
    cell([para([r(t, { size: sz.callout })], { after: 0 })],
      { w: RW, borders: { top: line(), bottom: line(), left: NONE, right: line() }, margins: { top: 90, bottom: 90, left: 160, right: 140 } }),
  ]))));
  out.push(H(W.fear_check_heading, { before: 280, after: 80 }));
  [1, 2, 3].forEach(i => {
    out.push(table([CONTENT - 3600, 3600], [row([
      cell([para([r(W.fear_label + ' ' + i + ':', { size: sz.callout, bold: true, color: col.navy })], { after: 0 })], { w: CONTENT - 3600, borders: { top: NONE, left: NONE, right: NONE, bottom: line(WRITE, 4) }, valign: VerticalAlign.BOTTOM, margins: { top: 0, bottom: 30, left: 0, right: 0 } }),
      cell([para([r(W.fear_check_row + '  ', { size: sz.small }), r(W.fear_check_options.join('   /   '), { size: sz.small, bold: true, color: col.navy })], { after: 0, align: AlignmentType.RIGHT })], { w: 3600, borders: { top: NONE, left: NONE, right: NONE, bottom: line(WRITE, 4) }, valign: VerticalAlign.BOTTOM, margins: { top: 0, bottom: 30, left: 0, right: 0 } }),
    ], { h: 480, exact: true })]));
  });
  out.push(para(W.fear_check_help, { size: sz.small, before: 100, after: 200 }));
  return out;
}

/* ---------- sequence layout (empathy map) ---------- */
const FILL = (K.kit && (K.kit.fill_order || K.kit.elements)) || [];
const PR = Object.assign({}, C.prompts || {}, V.prompts || {});
const FD = Object.assign({}, C.feeds || {}, V.feeds || {});
const FLAB = Object.assign({}, C.feeds_label || {}, V.feeds_label || {});
const destOf = (k, i) => { const to = FD[k]; return to[Math.min(i, to.length - 1)]; };
const destName = q => q === 'ev' ? C.dest_ev : C.ffwa_names[q];
const hintOf = (k, i) => { const p = PR[k]; return Array.isArray(p) ? (p[i] || p[p.length - 1]) : (i === 0 ? p : C.prompt_more); };
function openingS() {
  return openingBlock({ title: V.page_title, subtitle: V.title, brand: W.brand_line || C.brand_line, what: V.lede,
    whatMore: [V.ffwa_line || '', C.two_tools || ''].filter(Boolean), why: V.why, when: V.when,
    howHead: W.how_heading, how: V.how, creditHead: W.credit_heading, credit: V.background });
}
function partsS() {
  const L = W.q_labels, out = [];
  out.push(H(C.map_heading, { level: 1, pageBreak: true, before: 0 }));
  out.push(para(C.order_hint + ' ' + W.parts_intro_tail, { after: 120 }));
  FILL.forEach((k, i) => {
    const q = V.q[k];
    const left = [
      para([r(String(i + 1), { size: 32, bold: true, color: col.white })], { after: 0 }),
      para([r(C.names[k], { size: sz.h3, bold: true, color: col.white })], { after: 0 }),
    ];
    const right = [
      para([lab(dot(V.desc[k]), S10)], { after: 40 }),
      para([lab(L.feeds + '  ', S10, col.teal), txt(FLAB[k], S10)], { after: 50 }),
      para([lab(L.open + '  ', S10), txt(q.open, S10)], { after: 20 }),
      para([lab(L.deeper + '  ', S10), txt(q.deeper, S10)], { after: 20 }),
      para([lab(L.check + '  ', S10), txt(q.check, S10)], { after: 0 }),
    ];
    out.push(...sideBlock(left, right, col.navy, { gap: 90, lw: 1900 }));
  });
  return out;
}
function mapS() {
  const out = [];
  out.push(H(W.map_heading, { level: 1, pageBreak: true, before: 0, after: 100 }));
  out.push(para((V.rule ? V.rule + ' ' : '') + W.map_intro, { after: 60 }));
  out.push(para([r(W.key_label + '  ', { bold: true, color: col.navy, size: sz.callout }),
    ...C.tag_key.flatMap(([n, m], i) => [r(W.letters[n] + ' = ' + n, { bold: true, color: col.navy, size: sz.callout }), r(' ' + m + (i < C.tag_key.length - 1 ? '     ' : ''), { size: sz.callout })])],
    { after: 0 }));
  out.push(...field(W.who_label, 1));
  out.push(...field(W.change_label, 1));
  out.push(para('', { after: 60 }));
  const LW = 1900, RW = CONTENT - LW;
  FILL.forEach((k, i) => {
    const q = V.q[k];
    const left = [
      para([r(String(i + 1), { size: 28, bold: true, color: col.white })], { after: 0 }),
      para([r(C.names[k], { size: sz.callout, bold: true, color: col.white })], { after: 0 }),
    ];
    const right = [para([lab((V.ask_label || C.ask_label) + ':  ', sz.small), txt(q.open, sz.small)], { after: 0 })];
    [0, 1].forEach(j => right.push(...labelledLine(C.dest_label + ' ' + destName(destOf(k, j)) + ':  ' + hintOf(k, j), RW - 300, { right: 'A   H   O', h: 380, before: 30 })));
    out.push(table([LW, RW], [row([
      cell(left, { w: LW, fill: col.navy, margins: { top: 80, bottom: 80, left: 120, right: 80 } }),
      cell(right, { w: RW, margins: { top: 50, bottom: 60, left: 150, right: 150 } }),
    ])], { borders: { top: line(), bottom: line(), left: line(), right: line(), insideHorizontal: NONE, insideVertical: NONE } }));
    out.push(para('', { after: 60 }));
  });
  out.push(...field(C.next_q_label, 1, { before: 60 }));
  out.push(H(C.after_heading, { before: 200, after: 60 }));
  V.after.forEach(([h, t], i) => out.push(lead((i + 1) + '. ' + dot(h), t, { size: sz.callout, after: 40 })));
  // how each part feeds FFWA: the page's grid, so notes can be carried across by hand
  const FM = Object.assign({}, C.feeds_matrix, V.feeds_matrix || {}), Q = ['fr', 'fe', 'wa', 'as'];
  out.push(H(C.feeds_heading, { before: 260, after: 60 }));
  out.push(para(C.feeds_intro, { size: sz.callout, after: 100 }));
  out.push(comp.table([W.feeds_part_col, ...Q.map(q => C.ffwa_names[q])],
    FILL.map((k, i) => [(i + 1) + '. ' + C.names[k], ...Q.map(q => FM[k] && FM[k][q] ? C.feeds_marks[FM[k][q]] : '')]),
    [CONTENT - 4 * 1600, 1600, 1600, 1600, 1600]));
  out.push(para(C.feeds_legend.map(x => x[1]).join('.  ') + '.', { size: sz.small, before: 80, after: 200 }));
  return out;
}

/* ---------- timeline layout (Tasks change before jobs do, P26-053) ---------- */
const PI = (K.pdf || {}).intro || {};
const workIn = t => t.replace(/"\{work\}"/g, W.work_word).replace(/\{work\}/g, W.work_word);
function openingT() {
  const layers = [H(W.layers_heading)];
  layers.push(table([600, 2000, CONTENT - 2600], K.layers.map((l, i) => row([
    cell([para([r(String(i + 1), { bold: true, color: col.white, size: sz.callout })], { after: 0, align: AlignmentType.CENTER })], { w: 600, fill: i < 2 ? col.teal : col.navy, borders: { top: line(col.white, 12), bottom: line(col.white, 12), left: NONE, right: NONE }, valign: VerticalAlign.CENTER }),
    cell([para([r(l.name, { bold: true, color: col.navy, size: sz.callout })], { after: 0 })], { w: 2000, borders: { top: NONE, bottom: line(), left: NONE, right: NONE }, valign: VerticalAlign.CENTER, margins: { top: 70, bottom: 70, left: 140, right: 80 } }),
    cell([para([r(l.desc, { size: sz.callout })], { after: 0 })], { w: CONTENT - 2600, borders: { top: NONE, bottom: line(), left: NONE, right: NONE }, valign: VerticalAlign.CENTER, margins: { top: 70, bottom: 70, left: 80, right: 80 } }),
  ]))));
  return openingBlock({ title: K.title, brand: W.brand_line, what: K.lede,
    whyHead: PI.whyHead, why: PI.why, whenHead: PI.whenHead, when: PI.when,
    howHead: PI.howHead, how: W.how, after: layers });
}
function clockT() {
  const out = [];
  out.push(H(W.clock_heading, { level: 1, pageBreak: true, before: 0 }));
  out.push(para(W.clock_intro, { after: 120 }));
  out.push(comp.table(K.pdf.cols, K.stages.map((st, i) => [st.label, K.pdf.stageMsgs[i], st.action]), [1450, 4050, CONTENT - 5500]));
  out.push(para(K.note, { size: sz.small, before: 100, after: 0 }));
  out.push(H(W.layer_actions_heading, { before: 220 }));
  out.push(comp.table([K.pdf.cols[0] === 'Stage' ? 'Layer' : 'Layer', K.pdf.cols[2]], K.layers.map(l => [l.name, workIn(K.layerActions[l.id])]), [1450, CONTENT - 1450]));
  out.push(H(W.fits_heading, { before: 200, after: 40 }));
  K.fits.forEach(f => out.push(para([r(((W.fits_state || {})[f.state] || f.state) + ': ', { bold: true, color: col.teal, size: sz.small }), r(f.name + '. ', { bold: true, color: col.navy, size: sz.small }), r(f.text, { size: sz.small })], { after: 30 })));
  return out;
}
function mapT() {
  const out = [];
  out.push(H(W.map_heading, { level: 1, pageBreak: true, before: 0, after: 100 }));
  out.push(para(W.map_intro, { after: 0 }));
  out.push(...field(W.work_label, 1));
  out.push(para('', { after: 40 }));
  out.push(options(W.layer_label, K.layers.map(l => [l.name]), { lw: 2300 }));
  out.push(para('', { after: 40 }));
  out.push(...optionRows(W.stage_label, K.stages.map(st => [st.label]), 4, { lw: 2300 }));
  out.push(...field(W.who_label, 1, { before: 80 }));
  out.push(H(K.pdf.actionsHead, { before: 220, after: 40 }));
  W.actions.forEach(([h, t], i) => {
    out.push(para([r((i + 1) + '. ' + h + ':  ', { bold: true, color: col.navy, size: sz.callout }), r(t, { size: sz.small })], { before: 80, after: 0, keepNext: true }));
    out.push(writeLines(1, CONTENT, { h: 400 }));
    out.push(table([CONTENT / 2, CONTENT / 2], [row([K.pdf.who, K.pdf.byWhen].map(lbl =>
      cell([para([r(lbl, { size: sz.small, bold: true, color: col.navy })], { after: 0 })], { w: CONTENT / 2, borders: { top: NONE, left: NONE, right: NONE, bottom: line(WRITE, 4) }, valign: VerticalAlign.BOTTOM, margins: { top: 0, bottom: 20, left: 0, right: 200 } })), { h: 400, exact: true })]));
  });
  out.push(H(K.pdf.questionsHead, { before: 240, after: 60 }));
  K.pdf.questions.forEach((q, i) => out.push(lead((i + 1) + '.', q, { size: sz.callout, after: 50 })));
  out.push(H(K.pdf.checkInHead, { before: 200, after: 40 }));
  out.push(para(K.pdf.checkIn, { size: sz.callout, after: 0 }));
  out.push(table([2600, CONTENT - 2600], [row([
    cell([para([r(K.pdf.checkInDate, { size: sz.small, bold: true, color: col.navy })], { after: 0 })], { w: 2600, borders: { top: NONE, left: NONE, right: NONE, bottom: line(WRITE, 4) }, valign: VerticalAlign.BOTTOM, margins: { top: 0, bottom: 20, left: 0, right: 200 } }),
    cell([para([r(K.pdf.checkInWhere, { size: sz.small, bold: true, color: col.navy })], { after: 0 })], { w: CONTENT - 2600, borders: { top: NONE, left: NONE, right: NONE, bottom: line(WRITE, 4) }, valign: VerticalAlign.BOTTOM, margins: { top: 0, bottom: 20, left: 200, right: 0 } }),
  ], { h: 440, exact: true })]));
  out.push(para([r(K.pdf.sourcesHead + '. ', { bold: true, color: col.navy, size: sz.small }), r(K.sources.map(x => x.text).join(' '), { size: sz.small })], { before: 200, after: 0 }));
  return out;
}

/* ---------- close: next step ---------- */
function close(ns) {
  ns = ns || V.next_step || K.settings.next_step;
  const bd = { top: NONE, bottom: NONE, right: NONE, left: { style: BorderStyle.SINGLE, size: 24, color: col.teal } };
  return [table([CONTENT], [row([cell([para([r(ns.heading + ':  ', { bold: true, color: col.navy, size: sz.callout }), r(ns.body, { size: sz.callout })], { after: 0 })],
    { w: CONTENT, fill: col.navyLt, borders: bd, margins: { top: 90, bottom: 90, left: 180, right: 140 } })])])];
}

/* ---------- build ---------- */
let children;
if (LAYOUT === 'quadrant') children = V.statement ? [...opening(), ...questionsC(), ...mapC(), ...sayC(), ...close()] : [...opening(), ...questions(), ...map(), ...close()];
else if (LAYOUT === 'sequence') children = [...openingS(), ...partsS(), ...mapS(), ...close()];
else children = [...openingT(), ...clockT(), ...mapT()];
const document = doc.createDocument({
  cover: null,
  title: (V.page_title || V.title) + ': worksheet',
  description: V.lede,
  headerLeft: W.header_left,
  headerRight: W.header_right || V.label,
  copyright: true,
  children,
});
doc.saveDocument(document, OUT).then(p => console.log('Generated: ' + p));
