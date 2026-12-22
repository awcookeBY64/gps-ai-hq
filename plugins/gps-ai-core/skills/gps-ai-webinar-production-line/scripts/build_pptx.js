/**
 * GPS-AI deck builder - When AI Goes Wrong
 * Built to gps-ai-brand-qa/references/pptx-build-standards.md sections 1 to 5
 * and pptx-colour-semantics.md. Reads slides.json so the deck and the Gamma
 * document cannot diverge.
 */
const PptxGenJS = require('pptxgenjs');
const fs = require('fs');
const path = require('path');

const DATA = JSON.parse(fs.readFileSync('slides.json', 'utf8'));
const META = DATA.meta;
const SLIDES = DATA.slides;

// ── BRAND CONSTANTS (pptx-build-standards Section 2) ────────────────────────
const C = {
  navy: '1F3864', teal: '007C8A', amber: 'F5A623', white: 'FFFFFF',
  danger: 'C0392B', dangerBg: 'FDECEA', dangerMid: 'E57373', dangerIcon: 'B91C1C',
  light: 'F4F6F9', body: '2D3748', muted: '64748B', rule: 'DDE3EC', navyLt: 'EAF0F8',
};
const FONT = 'Calibri';
const T = { deckTitle: 40, deckSub: 24, slideTitle: 30, cardTitle: 22, body: 20, caption: 18 };
const CONTACT = {
  name: 'Andrew Cooke',
  title: 'Founder & Managing Director, GPS-AI',
  email: 'andrew.cooke@business-gps.com.au',
  calendly: 'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
  website: 'https://gps-ai.com.au',
  location: 'Bunbury / Perth, Western Australia',
  session: '30 minutes',      // prose form
  sessionAdj: '30-minute',    // adjectival form, for button copy
};
const SLIDE_W = 13.33, SLIDE_H = 7.5, M = 0.7;

// Assets: an assets/ folder beside this script first (a copied build folder),
// otherwise the skill's own assets/ folder one level up.
const ASSETS = [path.join(__dirname, 'assets'), path.join(__dirname, '..', 'assets')]
  .find((d) => fs.existsSync(d)) || path.join(__dirname, 'assets');
const LOGO_LIGHT = path.join(ASSETS, 'gpsai-logo-tight.png');          // navy on white
const LOGO_REV   = path.join(ASSETS, 'gpsai-logo-reverse-tight.png');  // transparent, for dark and amber

// ── ANDREW'S BIO (read fresh, never copied) ────────────────────────────────
// The credential slide's wording is the Presentation bio from
// gps-ai-contact-and-cta-standards Section 2, read at build time through
// gps-ai-document-style-system scripts/bio.js. If it cannot be read from the
// contact skill, the build stops: never paste a bio in from memory.
function findBioJs() {
  const os = require('os');
  const synced = path.join(os.homedir(), '.claude/skills/synced');
  let syncedRoots = [];
  try { syncedRoots = fs.readdirSync(synced).sort().map((d) => path.join(synced, d)); } catch (e) { /* none */ }
  const roots = [
    ...(process.env.GPSAI_SKILLS_ROOT ? [process.env.GPSAI_SKILLS_ROOT] : []),
    path.join(__dirname, '..', '..'),   // the skills folder this skill sits in
    ...syncedRoots,
    '/mnt/skills/user',
    path.join(os.homedir(), '.claude/skills'),
  ];
  for (const r of roots) {
    const bio = path.join(r, 'gps-ai-document-style-system', 'scripts', 'bio.js');
    if (fs.existsSync(bio) && fs.existsSync(path.join(r, 'gps-ai-contact-and-cta-standards', 'SKILL.md'))) return bio;
  }
  return null;
}
function presentationBio() {
  const stop = (why) => {
    console.error("STOPPED, nothing built: could not read Andrew's Presentation bio from " +
      'gps-ai-contact-and-cta-standards: ' + why + '. Fix that and build again.');
    process.exit(1);
  };
  const file = findBioJs();
  if (!file) stop('gps-ai-document-style-system/scripts/bio.js and the contact skill not found together');
  const bio = require(file);
  if (bio.source !== 'contact skill') stop('bio.js fell back to its spare copies');
  // Three blocks: name and title; credential lines; keynote lines.
  const blocks = bio.form('presentation').split(/\n\s*\n/)
    .map((b) => b.split('\n').map((l) => l.trim()).filter(Boolean));
  if (blocks.length !== 3 || blocks[0].length !== 2 || !blocks[2][0].startsWith('Keynote speaker:')) {
    stop('the Presentation form is not in its expected three parts');
  }
  return { name: blocks[0][0], title: blocks[0][1], credentials: blocks[1], keynote: blocks[2] };
}
const BIO = presentationBio();
const HEADSHOT   = path.join(ASSETS, 'andrew-cooke-circle.png');  // pre-masked circle

// ── HELPERS ─────────────────────────────────────────────────────────────────
function newDeck() {
  const pres = new PptxGenJS();
  pres.layout = 'LAYOUT_WIDE';
  pres.author = CONTACT.name;
  // pptxgenjs 4.0.1 does not XML-escape the core document properties, so a raw
  // ampersand here produces malformed docProps/core.xml and the file will not
  // open. Pre-escape it; the property still reads as "&" in PowerPoint.
  pres.company = 'GPS-AI (Growth &amp; Profit Solutions AI)';
  pres.title = META.title;
  pres.subject = META.subtitle;
  return pres;
}

function baseSlide(pres, type) {
  const s = pres.addSlide();
  s.background = { color: type === 'DARK' ? C.navy : type === 'AMBER' ? C.amber : C.white };
  return s;
}

// Logo: reverse lockup on navy and amber, standard on white.
function addLogo(slide, type) {
  const file = (type === 'DARK' || type === 'AMBER') ? LOGO_REV : LOGO_LIGHT;
  slide.addImage({ path: file, x: SLIDE_W - M - 1.55, y: 0.34, w: 1.55, h: 0.59 });
}

// Footer colour: white on navy, navy on amber (muted is 2.35:1 there), muted on white.
function addFooter(slide, { slideNo, onDark = false, onAmber = false }) {
  const colour = onDark ? C.white : onAmber ? C.navy : C.muted;
  slide.addText(`GPS-AI  |  gps-ai.com.au`, {
    x: M, y: SLIDE_H - 0.55, w: 6.0, h: 0.32,
    fontSize: T.caption, fontFace: FONT, margin: 0,
    color: colour,
  });
  if (slideNo !== undefined) {
    slide.addText(String(slideNo), {
      x: SLIDE_W - M - 1.0, y: SLIDE_H - 0.55, w: 1.0, h: 0.32,
      fontSize: T.caption, fontFace: FONT, margin: 0, align: 'right',
      color: colour,
    });
  }
}

function notes(slide, s) {
  const bits = [];
  if (s.notes) bits.push(s.notes);
  if (s.design) bits.push('DESIGN: ' + s.design);
  bits.push(`SLIDE TYPE: ${s.type}`);
  slide.addNotes(bits.join('\n\n'));
}

// ── 4.1 TITLE (DARK) ────────────────────────────────────────────────────────
function addTitleSlide(pres, s) {
  const sl = baseSlide(pres, 'DARK');
  addLogo(sl, 'DARK');
  sl.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 2.05, w: 1.8, h: 0.10,
    fill: { color: C.amber }, line: { color: C.amber, width: 0 },
  });
  sl.addText(s.title, {
    x: M, y: 2.35, w: SLIDE_W - 2 * M, h: 1.30,
    fontSize: T.deckTitle, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });
  sl.addText(s.subtitle, {
    x: M, y: 3.70, w: SLIDE_W - 2 * M, h: 0.80,
    fontSize: T.deckSub, color: C.white, fontFace: FONT, margin: 0,
  });
  sl.addText(`${CONTACT.name}  |  ${CONTACT.title}`, {
    x: M, y: 5.55, w: SLIDE_W - 2 * M, h: 0.40,
    fontSize: T.body, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });
  sl.addText(META.dateLine, {
    x: M, y: 6.00, w: SLIDE_W - 2 * M, h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
  });
  notes(sl, s);
  return sl;
}

// ── 4.2 CONTENT (WHITE or DARK) ─────────────────────────────────────────────
function addContentSlide(pres, s) {
  const dark = s.type === 'DARK';
  const sl = baseSlide(pres, s.type);
  addLogo(sl, s.type);
  const accent = s.tone === 'danger' ? C.danger : (dark ? C.amber : C.teal);

  sl.addText(s.title, {
    x: M, y: 0.95, w: SLIDE_W - 2 * M - 1.7, h: 1.20,
    fontSize: T.slideTitle, bold: true,
    color: dark ? C.white : C.navy, fontFace: FONT, margin: 0, valign: 'top',
  });
  sl.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 2.20, w: 1.6, h: 0.07,
    fill: { color: accent }, line: { color: accent, width: 0 },
  });
  sl.addText(
    s.bullets.map((p) => ({
      text: p, options: { bullet: { code: '25AA' }, breakLine: true },
    })),
    {
      x: M, y: 2.58, w: SLIDE_W - 2 * M, h: 3.40,
      fontSize: T.body, color: dark ? C.white : C.body, fontFace: FONT,
      lineSpacingMultiple: 1.25, paraSpaceAfter: 12, margin: 0, valign: 'top',
    }
  );
  if (s.note) {
    sl.addText(s.note, {
      x: M, y: 6.15, w: SLIDE_W - 2 * M, h: 0.35,
      fontSize: T.caption, italic: true,
      color: dark ? C.white : C.muted, fontFace: FONT, margin: 0,
    });
  }
  addFooter(sl, { slideNo: s.n, onDark: dark });
  notes(sl, s);
  return sl;
}

// ── 4.3 FRAMEWORK (WHITE, odd cards) ────────────────────────────────────────
function addFrameworkSlide(pres, s) {
  if (s.cards.length % 2 === 0) {
    throw new Error(`GPS-AI standard: frameworks must be odd-numbered. Got ${s.cards.length}.`);
  }
  const sl = baseSlide(pres, 'WHITE');
  addLogo(sl, 'WHITE');
  const accent = C.teal;

  sl.addText(s.title, {
    x: M, y: 0.95, w: SLIDE_W - 2 * M - 1.7, h: 1.20,
    fontSize: T.slideTitle, bold: true, color: C.navy, fontFace: FONT, margin: 0, valign: 'top',
  });
  sl.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 2.20, w: 1.6, h: 0.07,
    fill: { color: accent }, line: { color: accent, width: 0 },
  });

  const gap = 0.35;
  const n = s.cards.length;
  const cardW = (SLIDE_W - 2 * M - gap * (n - 1)) / n;
  const cardY = 2.62, cardH = 3.22;

  s.cards.forEach((card, i) => {
    const x = M + i * (cardW + gap);
    sl.addShape(pres.shapes.RECTANGLE, {
      x, y: cardY, w: cardW, h: cardH,
      fill: { color: C.light }, line: { color: C.rule, width: 1.5 },
    });
    // Pattern 4 is the do-this-first item. Amber marker sits on the navy number strip.
    const isPriority = i === 3;
    sl.addShape(pres.shapes.RECTANGLE, {
      x, y: cardY, w: cardW, h: 0.52,
      fill: { color: isPriority ? C.amber : C.navy },
      line: { color: isPriority ? C.amber : C.navy, width: 0 },
    });
    sl.addText(String(i + 1).padStart(2, '0'), {
      x: x + 0.16, y: cardY + 0.06, w: 0.9, h: 0.40,
      fontSize: T.caption, bold: true,
      color: isPriority ? C.navy : C.white, fontFace: FONT, margin: 0, valign: 'middle',
    });
    if (isPriority) {
      sl.addText('DO THIS FIRST', {
        x: x + 0.16, y: cardY + 0.06, w: cardW - 0.32, h: 0.40,
        fontSize: T.caption, bold: true, color: C.navy, align: 'right',
        fontFace: FONT, margin: 0, valign: 'middle',
      });
    }
    sl.addText(card.title, {
      x: x + 0.20, y: cardY + 0.78, w: cardW - 0.40, h: 1.55,
      fontSize: T.cardTitle, bold: true, color: C.navy,
      fontFace: FONT, margin: 0, valign: 'top',
    });
    sl.addText(card.body, {
      x: x + 0.20, y: cardY + 2.40, w: cardW - 0.40, h: 0.80,
      fontSize: T.body, color: C.body, fontFace: FONT,
      lineSpacingMultiple: 1.15, margin: 0, valign: 'top',
    });
  });

  addFooter(sl, { slideNo: s.n });
  notes(sl, s);
  return sl;
}

// ── 3.4 ACTIVITY (AMBER) ────────────────────────────────────────────────────
function addActivitySlide(pres, s) {
  const sl = baseSlide(pres, 'AMBER');
  addLogo(sl, 'AMBER');
  sl.addText(s.title, {
    x: M, y: 1.15, w: 9.4, h: 1.20,
    fontSize: T.slideTitle, bold: true, color: C.navy, fontFace: FONT, margin: 0, valign: 'top',
  });
  sl.addText(
    s.bullets.map((p) => ({
      text: p, options: { bullet: { code: '25AA' }, breakLine: true },
    })),
    {
      x: M, y: 2.55, w: 9.4, h: 3.10,
      fontSize: T.body, color: C.navy, fontFace: FONT,
      lineSpacingMultiple: 1.3, paraSpaceAfter: 8, margin: 0, valign: 'top',
    }
  );
  sl.addShape(pres.shapes.OVAL, {
    x: 10.9, y: 2.65, w: 1.75, h: 1.75,
    fill: { color: C.navy }, line: { color: C.navy, width: 0 },
  });
  sl.addText(s.minutes, {
    x: 10.9, y: 3.10, w: 1.75, h: 0.90,
    fontSize: T.cardTitle, bold: true, color: C.white, align: 'center',
    fontFace: FONT, margin: 0, valign: 'middle',
  });
  addFooter(sl, { slideNo: s.n, onAmber: true });
  notes(sl, s);
  return sl;
}

// ── STATEMENT (DARK, low density) ───────────────────────────────────────────
function addStatementSlide(pres, s) {
  const sl = baseSlide(pres, 'DARK');
  addLogo(sl, 'DARK');
  sl.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 2.20, w: 1.8, h: 0.10,
    fill: { color: C.amber }, line: { color: C.amber, width: 0 },
  });
  sl.addText(s.title, {
    x: M, y: 2.55, w: SLIDE_W - 2 * M, h: 1.20,
    fontSize: 34, bold: true, color: C.white, fontFace: FONT, margin: 0, valign: 'top',
  });
  if (s.bullets && s.bullets.length) {
    sl.addText(
      s.bullets.map((p) => ({ text: p, options: { breakLine: true } })),
      {
        x: M, y: 3.90, w: SLIDE_W - 2 * M, h: 1.80,
        fontSize: T.body, color: C.white, fontFace: FONT,
        lineSpacingMultiple: 1.35, paraSpaceAfter: 10, margin: 0, valign: 'top',
      }
    );
  }
  addFooter(sl, { slideNo: s.n, onDark: true });
  notes(sl, s);
  return sl;
}

// ── 4.4 CREDENTIAL (DARK) ───────────────────────────────────────────────────
function addCredentialSlide(pres, s) {
  const sl = baseSlide(pres, 'DARK');
  addLogo(sl, 'DARK');

  // Photo: a pre-masked circular PNG (assets/andrew-cooke-circle.png) rather
  // than pptxgenjs rounding:true, which emits a preset geometry LibreOffice
  // cannot open. On slides the real photo goes straight on; no "AC" fallback.
  sl.addImage({ path: HEADSHOT, x: M, y: 2.10, w: 2.20, h: 2.20 });

  const colX = M + 2.20 + 0.70;
  const colW = SLIDE_W - colX - M;

  // Wording: the Presentation bio, read whole from the contact skill (BIO,
  // above), one line per line of the form. Email and website shown; phone
  // number not (contact skill, Presentation bio).
  const lines = (arr) => arr.map((t, i) => (i < arr.length - 1
    ? { text: t, options: { breakLine: true } } : { text: t }));
  sl.addText(BIO.name, {
    x: colX, y: 1.15, w: colW, h: 0.70,
    fontSize: 34, bold: true, color: C.amber, fontFace: FONT, margin: 0,
  });
  sl.addText(BIO.title, {
    x: colX, y: 1.85, w: colW, h: 0.45,
    fontSize: T.cardTitle, color: C.white, fontFace: FONT, margin: 0,
  });
  sl.addText(lines(BIO.credentials), {
    x: colX, y: 2.50, w: colW, h: 1.30,
    fontSize: T.body, color: C.white, fontFace: FONT,
    lineSpacingMultiple: 1.1, margin: 0, valign: 'top',
  });
  sl.addText(lines(BIO.keynote), {
    x: colX, y: 3.95, w: colW, h: 0.90,
    fontSize: T.body, color: C.white, fontFace: FONT,
    lineSpacingMultiple: 1.1, margin: 0, valign: 'top',
  });
  sl.addText(CONTACT.email, {
    x: colX, y: 5.10, w: colW, h: 0.40,
    fontSize: T.body, bold: true, color: C.amber, fontFace: FONT, margin: 0,
  });
  sl.addText('www.gps-ai.com.au', {
    x: colX, y: 5.52, w: colW, h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
    hyperlink: { url: CONTACT.website },
  });

  addFooter(sl, { slideNo: s.n, onDark: true });
  notes(sl, s);
  return sl;
}

// ── 4.5 CLOSING (DARK, Calendly primary) ────────────────────────────────────
function addClosingSlide(pres, s) {
  const sl = baseSlide(pres, 'DARK');
  addLogo(sl, 'DARK');
  sl.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 1.10, w: 1.8, h: 0.10,
    fill: { color: C.amber }, line: { color: C.amber, width: 0 },
  });
  sl.addText(s.title, {
    x: M, y: 1.40, w: SLIDE_W - 2 * M, h: 0.90,
    fontSize: 34, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });
  sl.addText(s.subheading, {
    x: M, y: 2.35, w: 9.6, h: 0.95,
    fontSize: T.body, color: C.white, fontFace: FONT,
    lineSpacingMultiple: 1.2, margin: 0, valign: 'top',
  });
  sl.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 3.55, w: 6.40, h: 1.05,
    fill: { color: C.teal }, line: { color: C.teal, width: 0 },
  });
  sl.addText(`Book a ${CONTACT.sessionAdj} Discovery Session`, {
    x: M, y: 3.55, w: 6.40, h: 1.05,
    fontSize: T.cardTitle, bold: true, color: C.white, align: 'center',
    valign: 'middle', fontFace: FONT, margin: 0,
    hyperlink: { url: CONTACT.calendly },
  });
  sl.addText(CONTACT.calendly, {
    x: M, y: 4.70, w: 9.6, h: 0.36,
    fontSize: T.caption, color: C.white, fontFace: FONT, margin: 0,
    hyperlink: { url: CONTACT.calendly },
  });
  sl.addText(`Or email Andrew: ${CONTACT.email}`, {
    x: M, y: 5.28, w: 9.6, h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
  });
  sl.addText(`${CONTACT.name}  |  ${CONTACT.title}  |  ${CONTACT.location}`, {
    x: M, y: 5.74, w: SLIDE_W - 2 * M, h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
  });
  addFooter(sl, { slideNo: s.n, onDark: true });
  notes(sl, s);
  return sl;
}

// ── BUILD ───────────────────────────────────────────────────────────────────
const pres = newDeck();
const counts = { DARK: 0, AMBER: 0, WHITE: 0 };

SLIDES.forEach((s) => {
  counts[s.type] = (counts[s.type] || 0) + 1;
  switch (s.layout) {
    case 'title':      addTitleSlide(pres, s); break;
    case 'framework':  addFrameworkSlide(pres, s); break;
    case 'activity':   addActivitySlide(pres, s); break;
    case 'statement':  addStatementSlide(pres, s); break;
    case 'credential': addCredentialSlide(pres, s); break;
    case 'closing':    addClosingSlide(pres, s); break;
    default:           addContentSlide(pres, s);
  }
});

// ── BUILD GATE (pptx-build-standards Section 5) ─────────────────────────────
const seq = SLIDES.map((s) => s.type);
const gate = [
  ['Slide count is 18', SLIDES.length === 18],
  ['Amber never used as a slide-type outside activities',
    SLIDES.filter((s) => s.type === 'AMBER').every((s) => s.layout === 'activity')],
  ['Opens DARK', seq[0] === 'DARK'],
  ['Closes DARK', seq[seq.length - 1] === 'DARK'],
  ['Only three slide types used', Object.keys(counts).every((k) => ['DARK', 'AMBER', 'WHITE'].includes(k))],
  ['Every activity is AMBER', SLIDES.filter((s) => s.layout === 'activity').every((s) => s.type === 'AMBER')],
  ['Credential slide present', SLIDES.some((s) => s.layout === 'credential')],
  ['Credential slide is slide 2, straight after the title', SLIDES.length > 1 && SLIDES[1].layout === 'credential'],
  ['Credential before CTA',
    SLIDES.findIndex((s) => s.layout === 'credential') < SLIDES.findIndex((s) => s.layout === 'closing')],
  ['Frameworks odd-numbered',
    SLIDES.filter((s) => s.cards).every((s) => s.cards.length % 2 === 1)],
  ['Every slide has speaker notes', SLIDES.every((s) => s.notes && s.notes.length > 40)],
  // C9: every framework, list or model on a slide is odd-numbered.
  ['All lists odd-numbered (C9)',
    SLIDES.every((s) => !s.bullets || s.bullets.length === 0 || s.bullets.length % 2 === 1)],
  // Density guidance, not a brand auto-fail. The credential block is the
  // canonical seven-line wording and is exempt.
  ['Content slides <= 5 items (credential exempt)',
    SLIDES.every((s) => s.layout === 'credential' || !s.bullets || s.bullets.length <= 5)],
];

console.log('\n--- GPS-AI PPTX BUILD GATE ---');
let failed = 0;
gate.forEach(([label, ok]) => { if (!ok) failed++; console.log((ok ? 'PASS  ' : 'FAIL  ') + label); });
console.log(`\nSlide types: DARK ${counts.DARK}, AMBER ${counts.AMBER}, WHITE ${counts.WHITE}`);
console.log('Sequence:', seq.join(' '));
if (failed) { console.error(`\n${failed} gate failure(s).`); process.exit(1); }

pres.writeFile({ fileName: 'GPS-AI_When-AI-Goes-Wrong_Deck.pptx' })
  .then((f) => console.log(`\nWritten: ${f}`));
