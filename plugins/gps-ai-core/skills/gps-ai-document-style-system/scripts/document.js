/**
 * GPS-AI Document Style System - document.js
 * Page setup, header and footer, cover pages, document factory, save.
 *
 * PAGE NUMBERS: SimpleField('PAGE') only.
 * PageNumberElement() emits <w:pgNum/> outside <w:r>, which is invalid
 * OOXML - LibreOffice opens it, Word refuses. Verify with:
 *   grep -c '<w:pgNum/>' all.xml   -> must be 0
 *   grep -o 'fldSimple' all.xml | wc -l  -> must be 2 or more
 *   (not grep -c: the XML is one line, so grep -c counts 1)
 * Do NOT verify with grep -c "instrText": that returns 0 against correct
 * SimpleField output and produces a false failure.
 */

const docx = require('docx');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  WidthType, ShadingType, BorderStyle, AlignmentType, Header, Footer,
  SimpleField,
} = docx;
const fs = require('fs');
const path = require('path');

const b = require('./brand');
const comp = require('./components');

const NOBORDERS = comp.NOBORDERS;
const ruled = (edge) => ({
  ...NOBORDERS,
  [edge]: { style: BorderStyle.SINGLE, size: 4, color: b.colors.rule },
});

function coverLine(text, size, color, after, bold) {
  return new Paragraph({
    spacing: { before: 0, after },
    children: [new TextRun({
      text, font: b.font.primary, size, color, bold: !!bold,
    })],
  });
}

// The reverse logo (white lockup, navy lettering, transparent) for the navy
// cover. Kept in this skill's assets/ folder; the same file is in
// gps-ai-webinar-production-line/assets/. 820 x 314 px.
const LOGO_REVERSE = path.join(__dirname, '..', 'assets', 'gpsai-logo-reverse-tight.png');
const LOGO_WIDTH_PX = 212;                      // 5.6cm at 96 dpi, as the webinar covers

// Width and height of a PNG, read from its header; null if the file is not a PNG.
function pngSize(buf) {
  const sig = '89504e470d0a1a0a';
  if (buf.length < 24 || buf.toString('hex', 0, 8) !== sig) return null;
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
}

// The cover's brand line: the reverse logo when the file is to hand, otherwise
// the word GPS-AI (the marketing logo rule's fallback). logo: false forces the word.
// logoPath may name another PNG; its own proportions are kept.
function coverBrand(o) {
  const file = o.logoPath || LOGO_REVERSE;
  const data = (o.logo !== false && fs.existsSync(file)) ? fs.readFileSync(file) : null;
  const dims = data && pngSize(data);
  if (dims) {
    return new Paragraph({
      spacing: { before: 0, after: 160 },
      children: [new docx.ImageRun({
        type: 'png',
        data,
        transformation: { width: LOGO_WIDTH_PX, height: Math.round(LOGO_WIDTH_PX * dims.h / dims.w) },
        altText: { title: 'GPS-AI', description: 'GPS-AI logo', name: 'GPS-AI logo' },
      })],
    });
  }
  if (o.logo !== false) console.log('NOTE: cover logo not found or not a PNG, using the word GPS-AI: ' + file);
  return coverLine(b.contact.brand, b.size.coverBrand, b.colors.white, 80, true);
}

/**
 * Full-bleed navy cover page.
 * The row height of 16838 is REQUIRED. Without it the navy stops where the
 * text stops and the lower third of the page renders white.
 */
function coverPageReport(o = {}) {
  const amberBar = new Table({
    width: { size: 2000, type: WidthType.DXA },
    columnWidths: [2000],
    borders: NOBORDERS,
    rows: [new TableRow({
      height: { value: 130, rule: 'exact' },
      children: [new TableCell({
        width: { size: 2000, type: WidthType.DXA },
        shading: { fill: b.colors.amber, type: ShadingType.CLEAR, color: 'auto' },
        borders: NOBORDERS,
        margins: { top: 0, bottom: 0, left: 0, right: 0 },
        children: [new Paragraph({ spacing: { before: 0, after: 0 },
          children: [new TextRun({ text: ' ', size: 2 })] })],
      })],
    })],
  });

  const titleLines = Array.isArray(o.title) ? o.title : [o.title || 'Document Title'];
  const kids = [amberBar, comp.spacer(280), coverBrand(o)];

  titleLines.forEach((t, i) => kids.push(coverLine(
    t, b.size.coverTitle, b.colors.coverTitle,
    i === titleLines.length - 1 ? 140 : 0)));

  if (o.documentLabel) {
    kids.push(coverLine(o.documentLabel, b.size.coverLabel, b.colors.amber, 200, true));
  }
  if (o.description) {
    kids.push(coverLine(o.description, b.size.coverBody, b.colors.coverSubtitle, 480));
  }
  kids.push(coverLine(
    (o.advisor || b.contact.name) + '  ·  ' + b.contact.title,
    b.size.coverBody, b.colors.coverAuthor, 60));
  kids.push(coverLine(
    b.contact.entity + '  ·  ' + b.contact.location,
    b.size.table, b.colors.coverMeta, o.date ? 60 : 0));
  if (o.date) {
    kids.push(coverLine(
      o.version ? o.date + '  ·  Version ' + o.version : o.date,
      b.size.coverMeta, b.colors.coverMeta, 0));
  }

  return new Table({
    width: { size: b.page.width, type: WidthType.DXA },
    columnWidths: [b.page.width],
    borders: NOBORDERS,
    rows: [new TableRow({
      height: { value: b.page.height, rule: 'exact' },
      children: [new TableCell({
        width: { size: b.page.width, type: WidthType.DXA },
        shading: { fill: b.colors.navy, type: ShadingType.CLEAR, color: 'auto' },
        margins: { top: 3600, bottom: 0, left: 1440, right: 1440 },
        borders: NOBORDERS,
        children: kids,
      })],
    })],
  });
}

function standardHeader(left, right) {
  const RIGHT_W = 3200;
  return new Header({ children: [new Table({
    width: { size: b.page.content, type: WidthType.DXA },
    columnWidths: [b.page.content - RIGHT_W, RIGHT_W],
    borders: ruled('bottom'),
    rows: [new TableRow({ children: [
      new TableCell({
        width: { size: b.page.content - RIGHT_W, type: WidthType.DXA },
        borders: ruled('bottom'),
        margins: { top: 0, bottom: 60, left: 0, right: 0 },
        children: [new Paragraph({ spacing: { before: 0, after: 60 },
          children: [comp.run(left || b.contact.brand,
            { size: b.size.small, bold: true, color: b.colors.navy })] })],
      }),
      new TableCell({
        width: { size: RIGHT_W, type: WidthType.DXA },
        borders: ruled('bottom'),
        margins: { top: 0, bottom: 60, left: 0, right: 0 },
        children: [new Paragraph({
          alignment: AlignmentType.RIGHT, spacing: { before: 0, after: 60 },
          children: [comp.run(right || '', { size: b.size.micro, color: b.colors.muted })] })],
      }),
    ] })],
  })] });
}

// The year in Perth when the file is built, so a handout built on
// 1 January gets the new year even though the build machine runs on UTC.
function currentYear() {
  return new Intl.DateTimeFormat('en-AU', { timeZone: 'Australia/Perth', year: 'numeric' })
    .format(new Date());
}

// "(c) Andrew Cooke 2026", with the year worked out at build time.
function copyrightLine() {
  return '\u00A9 ' + b.contact.name + ' ' + currentYear();
}

/**
 * Standard footer. Pass { copyright: true } to add a second line with the
 * copyright notice (participant handouts); otherwise unchanged.
 */
function standardFooter(opts = {}) {
  const RIGHT_W = 1800;
  const small = { size: b.size.micro, color: b.colors.muted };
  const left = [new Paragraph({ spacing: { before: 80, after: 0 },
    children: [comp.run(
      // Block D compact footer line (gps-ai-contact-and-cta-standards Reference 04).
      b.contact.brand + '  |  ' + b.contact.name + '  |  ' + b.contact.email + '  |  ' + b.contact.website,
      small)] })];
  if (opts.copyright) {
    left.push(new Paragraph({ spacing: { before: 20, after: 0 },
      children: [comp.run(copyrightLine(), small)] }));
  }
  return new Footer({ children: [new Table({
    width: { size: b.page.content, type: WidthType.DXA },
    columnWidths: [b.page.content - RIGHT_W, RIGHT_W],
    borders: ruled('top'),
    rows: [new TableRow({ children: [
      new TableCell({
        width: { size: b.page.content - RIGHT_W, type: WidthType.DXA },
        borders: ruled('top'),
        margins: { top: 60, bottom: 0, left: 0, right: 0 },
        children: left,
      }),
      new TableCell({
        width: { size: RIGHT_W, type: WidthType.DXA },
        borders: ruled('top'),
        margins: { top: 60, bottom: 0, left: 0, right: 0 },
        children: [new Paragraph({
          alignment: AlignmentType.RIGHT, spacing: { before: 80, after: 0 },
          children: [
            comp.run('Page ', small),
            new SimpleField('PAGE', '1'),
            comp.run(' of ', small),
            new SimpleField('NUMPAGES', '1'),
          ] })],
      }),
    ] })],
  })] });
}

/**
 * Document factory. Produces a two-section document: a zero-margin cover
 * section, then the body section with header and footer.
 * Pass cover: null to produce a body-only document.
 */
function createDocument(o = {}) {
  const sections = [];

  if (o.cover !== null) {
    sections.push({
      properties: { page: {
        size: { width: b.page.width, height: b.page.height },
        margin: b.page.zeroMargin,
      } },
      children: [o.cover || coverPageReport(o)],
    });
  }

  sections.push({
    properties: { page: {
      size: { width: b.page.width, height: b.page.height },
      margin: b.page.margin,
    } },
    headers: { default: standardHeader(o.headerLeft, o.headerRight) },
    footers: { default: standardFooter({ copyright: o.copyright }) },
    children: o.children || [],
  });

  return new Document({
    creator: o.creator || b.contact.brandFull,
    title: o.title
      ? (Array.isArray(o.title) ? o.title.join(' ') : o.title)
      : 'GPS-AI Document',
    description: o.description || '',
    numbering: { config: [] },   // required on EVERY document, even bullet-free
    styles: { default: { document: { run: {
      font: b.font.primary, size: b.size.body, color: b.colors.body,
    } } } },
    sections,
  });
}

async function saveDocument(document, outPath) {
  const buf = await Packer.toBuffer(document);
  fs.writeFileSync(outPath, buf);
  return outPath;
}

module.exports = {
  docx, createDocument, coverPageReport, standardHeader, standardFooter,
  copyrightLine,
  saveDocument,
};
