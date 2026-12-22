/**
 * GPS-AI Document Style System - components.js
 * Reusable Word components. Import these rather than styling inline.
 *
 * Every function returns a docx Paragraph or Table, ready to drop into a
 * document children array.
 */

const {
  Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, AlignmentType, ExternalHyperlink,
} = require('docx');

const b = require('./brand');

const NONE = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const NOBORDERS = {
  top: NONE, bottom: NONE, left: NONE, right: NONE,
  insideHorizontal: NONE, insideVertical: NONE,
};

function run(text, o = {}) {
  return new TextRun({
    text,
    font: o.font || b.font.primary,
    size: o.size || b.size.body,
    color: o.color || b.colors.body,
    bold: !!o.bold,
    italics: !!o.italics,
    allCaps: !!o.allCaps,
  });
}

/** Body paragraph. Pass a string, or an array of {text, bold, color} runs. */
function p(content, o = {}) {
  const runs = Array.isArray(content)
    ? content.map(r => run(r.text, { ...o, ...r }))
    : [run(content, o)];
  return new Paragraph({
    spacing: { before: o.before ?? 0, after: o.after ?? b.space.paraAfter },
    alignment: o.alignment,
    keepNext: !!o.keepNext,
    children: runs,
  });
}

function spacer(after) {
  return new Paragraph({
    spacing: { before: 0, after },
    children: [new TextRun({ text: '', size: 2 })],
  });
}

function heading(text, level, o = {}) {
  const map = {
    1: { size: b.size.h1, color: b.colors.navy,  before: b.space.h1Before, after: b.space.h1After },
    2: { size: b.size.h2, color: b.colors.teal,  before: b.space.h2Before, after: b.space.h2After },
    3: { size: b.size.h3, color: b.colors.body,  before: b.space.h3Before, after: b.space.h3After },
  };
  const s = map[level];
  return new Paragraph({
    spacing: { before: o.before ?? s.before, after: o.after ?? s.after },
    keepNext: o.keepNext !== false,
    outlineLevel: level - 1,
    children: [run(text, { size: s.size, color: s.color, bold: true })],
  });
}

const h1 = (t, o) => heading(t, 1, o);
const h2 = (t, o) => heading(t, 2, o);
const h3 = (t, o) => heading(t, 3, o);

/** Heading 4 - subsection label. Bold italic dark slate, no style entry. */
function h4(text) {
  return new Paragraph({
    spacing: { before: 160, after: 60 },
    keepNext: true,
    children: [run(text, { size: b.size.h4, bold: true, italics: true })],
  });
}

/** Caption - table and figure labels, footnote text. */
function caption(text) {
  return new Paragraph({
    spacing: { before: 0, after: 80 },
    children: [run(text, { size: b.size.small, color: b.colors.muted })],
  });
}

/** Numbered section header with a teal rule beneath. */
function sectionHeader(num, title) {
  return new Paragraph({
    spacing: { before: b.space.sectionBefore, after: b.space.sectionAfter },
    keepNext: true,
    outlineLevel: 0,
    border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: b.colors.teal, space: 6 } },
    children: [
      run(num + '   ', { size: b.size.sectionHeader, bold: true, color: b.colors.teal }),
      run(title,       { size: b.size.sectionHeader, bold: true, color: b.colors.navy }),
    ],
  });
}

/** Bullet. Pass a string, or an array of {text, bold} runs. */
function bullet(content, o = {}) {
  const runs = Array.isArray(content)
    ? content.map(r => run(r.text, { ...o, ...r }))
    : [run(content, o)];
  return new Paragraph({
    bullet: { level: o.level ?? 0 },
    spacing: { before: 0, after: o.after ?? b.space.bulletAfter },
    children: runs,
  });
}

function cellBorder(color) {
  const s = { style: BorderStyle.SINGLE, size: 1, color };
  return { top: s, bottom: s, left: s, right: s };
}

/**
 * Callout box. Left colour bar plus filled content cell, borders NONE.
 * variant 'teal'  = framework, insight, positioning, recommendation
 * variant 'amber' = gap, risk, action required, warning
 * Amber is NEVER used for positive content.
 */
function calloutBox(lines, o = {}) {
  const amber = o.variant === 'amber';
  const bar  = amber ? b.colors.amber : b.colors.teal;
  const fill = amber ? b.colors.amberLt : b.colors.navyLt;
  const kids = [];

  if (o.label) {
    kids.push(new Paragraph({
      spacing: { before: 0, after: 70 },
      // Navy label: amber on the cream fill is about 2:1 and teal on the pale-blue
      // fill 4.3:1, both under AA at 9pt (design system Section 4).
      children: [run(o.label, { size: b.size.small, bold: true, color: b.colors.navy, allCaps: true })],
    }));
  }
  lines.forEach((l, i) => {
    const item = typeof l === 'string' ? { text: l } : l;
    kids.push(new Paragraph({
      spacing: { before: 0, after: i === lines.length - 1 ? 0 : 80 },
      children: [run(item.text, {
        size: item.size || b.size.callout,
        bold: !!item.bold,
        // Teal, amber and muted text fail on the pale fills under 24px
        // (design system Section 4), so they become navy or body here.
        color: ({ [b.colors.teal]: b.colors.navy, [b.colors.amber]: b.colors.navy,
                  [b.colors.muted]: b.colors.body })[item.color] || item.color || b.colors.body,
      })],
    }));
  });

  return new Table({
    width: { size: b.page.content, type: WidthType.DXA },
    columnWidths: [b.page.barWidth, b.page.content - b.page.barWidth],
    borders: NOBORDERS,
    rows: [new TableRow({ children: [
      new TableCell({
        width: { size: b.page.barWidth, type: WidthType.DXA },
        shading: { fill: bar, type: ShadingType.CLEAR, color: 'auto' },
        borders: NOBORDERS,
        children: [new Paragraph({ children: [new TextRun({ text: ' ', size: 2 })] })],
      }),
      new TableCell({
        width: { size: b.page.content - b.page.barWidth, type: WidthType.DXA },
        shading: { fill, type: ShadingType.CLEAR, color: 'auto' },
        margins: { top: b.space.calloutPad, bottom: b.space.calloutPad, left: 200, right: b.space.calloutPad },
        borders: NOBORDERS,
        children: kids,
      }),
    ] })],
  });
}

const tealCallout  = (lines, label) => calloutBox(lines, { variant: 'teal',  label });
const amberCallout = (lines, label) => calloutBox(lines, { variant: 'amber', label });

/**
 * Standard GPS-AI table. Navy header row with white bold text,
 * alternating navy-light data rows, rule-coloured borders.
 * columnWidths MUST sum to brand.page.content.
 */
function table(columns, rows, columnWidths) {
  const widths = columnWidths ||
    columns.map(() => Math.floor(b.page.content / columns.length));
  const sum = widths.reduce((a, c) => a + c, 0);
  if (sum !== b.page.content) widths[widths.length - 1] += (b.page.content - sum);

  return new Table({
    width: { size: b.page.content, type: WidthType.DXA },
    columnWidths: widths,
    rows: [
      new TableRow({
        tableHeader: true,
        children: columns.map((col, i) => new TableCell({
          width: { size: widths[i], type: WidthType.DXA },
          shading: { fill: b.colors.navy, type: ShadingType.CLEAR, color: 'auto' },
          margins: { top: 80, bottom: 80, left: 120, right: 120 },
          borders: cellBorder(b.colors.navy),
          children: [new Paragraph({
            spacing: { before: 0, after: 0 },
            children: [run(col, { size: b.size.table, bold: true, color: b.colors.white })],
          })],
        })),
      }),
      ...rows.map((r, ri) => new TableRow({
        children: r.map((cell, i) => new TableCell({
          width: { size: widths[i], type: WidthType.DXA },
          shading: {
            fill: ri % 2 === 0 ? b.colors.white : b.colors.navyLt,
            type: ShadingType.CLEAR, color: 'auto',
          },
          margins: { top: 70, bottom: 70, left: 120, right: 120 },
          borders: cellBorder(b.colors.rule),
          children: [new Paragraph({
            spacing: { before: 0, after: 0 },
            children: [run(String(cell), { size: b.size.table })],
          })],
        })),
      })),
    ],
  });
}

function divider() {
  return new Paragraph({
    spacing: { before: b.space.ruleBefore, after: 120 },
    border: { top: { style: BorderStyle.SINGLE, size: 4, color: b.colors.rule, space: 8 } },
    children: [new TextRun({ text: '', size: 2 })],
  });
}

/**
 * Closing CTA. Calendly is ALWAYS primary; email is ALWAYS secondary.
 * Credentials appear before the ask - trust before the ask.
 */
function closingCTA(o = {}) {
  return [
    p(o.heading || 'Next step', { bold: true, color: b.colors.navy, size: b.size.h3, before: 200, after: 100 }),
    p(o.bodyText || 'A 30-minute Discovery Session, no obligation.', { after: 120 }),
    new Paragraph({
      spacing: { before: 0, after: 100 },
      children: [
        run('Book a 30-minute Discovery Session:  ', { bold: true, color: b.colors.navy }),
        new ExternalHyperlink({
          link: b.contact.calendly,
          children: [run(b.contact.calendly.replace('https://', ''), { color: b.colors.teal })],
        }),
      ],
    }),
  ];
}

/** Block D - print and Word credential block. Stays together on one page. */
function signatureBlock(o = {}) {
  const line = (children, last) => new Paragraph({
    spacing: { before: 0, after: last ? 0 : 40 },
    keepNext: !last,
    children,
  });
  return [
    new Paragraph({
      spacing: { before: o.before ?? 180, after: 110 },
      keepNext: true,
      border: { top: { style: BorderStyle.SINGLE, size: 4, color: b.colors.rule, space: 8 } },
      children: [new TextRun({ text: '', size: 2 })],
    }),
    line([run(b.contact.name, { size: b.size.h3, bold: true, color: b.colors.navy })]),
    line([run(b.contact.title, { size: b.size.body })]),
    // Medium form from the contact skill (bio.js): credentials, then keynote list.
    // A build that sets brand.contact.credentials itself (for example the whole
    // Medium form on one line) still works: the keynote line is then left out.
    line([run(b.contact.credentials, { size: b.size.table, color: b.colors.muted })]),
    // The keynote line goes only with the Medium credentials line, never with another form.
    ...(b.contact.keynote && b.contact.credentials === b.bio.mediumParts().credentials
      ? [line([run(b.contact.keynote, { size: b.size.table, color: b.colors.muted })])] : []),
    line([
      new ExternalHyperlink({
        link: 'mailto:' + b.contact.email,
        children: [run(b.contact.email, { size: b.size.table, color: b.colors.teal })],
      }),
      run('  ·  ', { size: b.size.table, color: b.colors.muted }),
      new ExternalHyperlink({
        link: b.contact.websiteUrl,
        children: [run(b.contact.website, { size: b.size.table, color: b.colors.teal })],
      }),
    ]),
    line([run(b.contact.location, { size: b.size.table, color: b.colors.muted })], true),
  ];
}

module.exports = {
  run, p, spacer, heading, h1, h2, h3, h4, caption, sectionHeader, bullet,
  calloutBox, tealCallout, amberCallout, table, divider, closingCTA,
  signatureBlock, cellBorder, NONE, NOBORDERS,
};
