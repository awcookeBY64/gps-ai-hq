# pptx-build-standards.md - GPS-AI Presentation Build Reference (sections 1 to 5)
Owning skill: `gps-ai-brand-qa` - loaded by MODE 3B (PPTX Build) at step 1, before any slide code is written.

## Contents
1. SECTION 1 - WHEN TO USE THIS FILE, AND DECK ANATOMY
2. SECTION 2 - GPS BRAND CONSTANTS (pptxgenjs)
3. SECTION 3 - THE SLIDE TYPE SYSTEM AND THE SANDWICH RULE, APPLIED
4. SECTION 4 - THE FIVE SLIDE TEMPLATES
5. SECTION 5 - PRE-DELIVERY BUILD GATE

---

## SECTION 1 - WHEN TO USE THIS FILE, AND DECK ANATOMY

### 1.1 When to use

Load this file when Andrew asks for a new GPS-AI presentation to be built from
scratch, or when an existing deck is being rebuilt rather than patched.

Load alongside it, in this order:

| Order | File | Why |
|---|---|---|
| 1 | this file | brand constants, slide types, templates, build gate |
| 2 | `gps-ai-brand-qa/references/pptx-colour-semantics.md` | colour signal rules G1 to G8 - load BEFORE writing any slide code |
| 3 | `presentation-architect/references/pptx-icon-integration.md` | icon pipeline (react-icons plus Sharp), icon colour assignment, icon circle pattern |
| 4 | public `pptx` skill (pptxgenjs.md) | general pptxgenjs syntax beyond the templates here |
| 5 | `gps-ai-contact-and-cta-standards/SKILL.md` | canonical contact values, credential blocks, CTA rules |

Do not start from a blank pptxgenjs script. Start from Section 4 of this file.

### 1.2 Resolve colour decisions before writing code

Mode 3B requires four decisions to be made before the first `addSlide()` call:

1. Which slides are about risk, failure or hallucination? Those get Danger Red
   `C0392B`, never teal.
2. Which slides are affirmative, "IS", trust or safety content? Those get teal
   `007C8A`.
3. Which slides are timed participant activities? Those get an amber background.
4. Which icons sit on light or pale card backgrounds? Those get a coloured icon
   variant, never white.

Write the answers down as a slide plan before coding. Retrofitting colour after
the deck is built is how G1 and G5 failures happen.

### 1.3 Deck anatomy

The standard GPS-AI deck order. Every deck follows it unless Andrew specifies
otherwise.

| Position | Slide | Type | Template |
|---|---|---|---|
| 1 | Title | DARK | Section 4.1 |
| 2 | Context or "why this matters now" | WHITE | Section 4.2 |
| 3 onwards | Content, framework and activity slides, alternating | WHITE / AMBER | 4.2, 4.3, 3.4 |
| n-2 | Retrieval prompt or key takeaways | DARK | 4.2 pattern on a dark slide |
| n-1 | Credential slide (About Andrew) | DARK | Section 4.4 |
| n | Closing CTA and resources | DARK | Section 4.5 |

Fixed rules in this anatomy:

- The credential slide always comes BEFORE the CTA slide. Trust before the ask.
- Calendly is the primary CTA on the closing slide. Email is always secondary.
- Section dividers are DARK.
- Every timed activity is AMBER, without exception.

### 1.4 Canvas

`pres.layout = 'LAYOUT_WIDE'` gives a 13.33in by 7.5in canvas. All geometry in
Section 4 assumes that canvas and a 0.7in margin (`M`) on all sides.

---

## SECTION 2 - GPS BRAND CONSTANTS (pptxgenjs)

Copy this block verbatim into the top of every GPS-AI deck build script. Never
hardcode a hex value anywhere below it.

pptxgenjs takes hex **without** the leading `#`. The icon pipeline
(react-icons) takes hex **with** the `#`. Both forms are given.

```javascript
// ---------------------------------------------------------------------------
// GPS-AI BRAND CONSTANTS - presentations
// A code copy, guarded by the weekly stale-value check. Owners:
//   gps-ai-document-style-system "PowerPoint colour system" (slide colours,
//   colour signals, icons, deck standards);
//   gps-ai-html-design-system Section 4 (every contrast figure).
// ---------------------------------------------------------------------------

const C = {
  navy:       '1F3864',  // Primary brand colour. DARK slide backgrounds, headings.
  teal:       '007C8A',  // Action, trust, safety. CTAs, accents, IS panels.
  amber:      'F5A623',  // Action, participation. Activity backgrounds; as text, on navy only.
  white:      'FFFFFF',  // Content slide backgrounds. Text on dark.
  danger:     'C0392B',  // Danger Red. Risk, failure, hallucination, ISN'T panels.
  dangerBg:   'FDECEA',  // Pale red. Card fill on risk slides.
  dangerMid:  'E57373',  // Mid red. Card borders on risk slides.
  dangerIcon: 'B91C1C',  // Darker red for icon legibility on pale red cards.
  light:      'F4F6F9',  // Card and panel backgrounds on white slides.
  body:       '2D3748',  // Body text where a softer colour than navy is wanted.
  muted:      '64748B',  // Captions, footers, source lines.
  rule:       'DDE3EC',  // Borders and dividers.
  navyLt:     'EAF0F8',  // Callout and highlight backgrounds on white slides.
};

// Same palette in the '#RRGGBB' form the react-icons pipeline requires.
const ICON_HEX = {
  white:      '#FFFFFF',  // Rule 1 - dark or coloured background
  teal:       '#007C8A',  // Rule 2 - light background, affirmative context
  navy:       '#1F3864',  // Rule 2 - amber activity slide background
  dangerIcon: '#B91C1C',  // Rule 3 - pale red card background
};

// Typography. gps-ai-document-style-system deck standards: heading Calibri Bold, body Calibri,
// minimum body text 20pt.
const FONT = 'Calibri';

const T = {
  deckTitle:  40,   // title slide deck name
  deckSub:    24,   // title slide subtitle
  slideTitle: 30,   // content and framework slide titles
  cardTitle:  22,   // card headings, panel headings, timer labels
  body:       20,   // MINIMUM for all body and narrative text - never go lower
  caption:    18,   // ABSOLUTE FLOOR - footers, source lines, number labels only
};
// Only the 20pt body minimum and the 18pt floor are normative brand standards.
// The remaining sizes are a working scale derived from the GPS-AI worked examples.
// NOT DEFINED IN SOURCE - confirm the full presentation type scale with Andrew.

// Canonical contact values. Source: gps-ai-contact-and-cta-standards Section 1.
const CONTACT = {
  name:     'Andrew Cooke',
  title:    'Founder & Managing Director, GPS-AI',
  email:    'andrew.cooke@business-gps.com.au',
  calendly: 'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
  website:  'https://gps-ai.com.au',
  location: 'Bunbury / Perth, Western Australia',
  session:  '30 minutes',   // Discovery Session duration. Never 45 minutes.
  sessionAdj: '30-minute',  // Adjective form for button and heading copy: "Book a 30-minute Discovery Session"
};

const SLIDE_W = 13.33;   // LAYOUT_WIDE
const SLIDE_H = 7.5;
const M = 0.7;           // standard margin, all sides
```

### 2.1 Pre-validated contrast pairs

Use only these combinations. Do not recalculate, and do not invent new pairings.
The master is `gps-ai-html-design-system` SKILL.md Section 4 (same colours, same
figures): if this table ever differs from it, report it and correct this table.

| Combination | Ratio | Verdict |
|---|---|---|
| White on navy | 11.6:1 | AAA |
| Navy on white | 11.6:1 | AAA |
| Body `2D3748` on white | 12.0:1 | AAA |
| Body `2D3748` on light `F4F6F9` | 11.1:1 | AAA |
| Navy on amber | 5.7:1 | AA |
| Amber on navy | 5.7:1 | AA |
| Teal on white | 4.9:1 | AA |
| White on teal | 4.9:1 | AA |
| Amber on white | 2.0:1 | NEVER USE |
| Amber on light `F4F6F9` | 1.9:1 | NEVER USE |
| Teal text on navy | 2.35:1 | NEVER USE |
| Amber on teal | 2.4:1 | NEVER USE (even large or bold) |
| Danger red `C0392B` on white | 5.4:1 | AA |
| Danger red `C0392B` on pale red `FDECEA` | 4.8:1 | AA |
| White on danger red `C0392B` | 5.4:1 | AA |
| Muted `64748B` on light `F4F6F9`, under 18pt (24px; 14pt bold) | 4.4:1 | NEVER USE |
| White icon on pale red `FDECEA` | under 1.5:1 | NEVER USE |

Two notes on pairings:

- **Teal on navy** is never used for text (2.35:1, settled 12 Nov 2026): use
  **white** for text on navy and **amber** for highlights on navy. Teal on navy
  is for solid decorative shapes only.
- **Muted `64748B` on white** at 18pt is acceptable for footers and captions
  only, not for body copy.

### 2.2 Source conflicts to be aware of

| Item | Source A | Source B | Rule applied here |
|---|---|---|---|
| Body text size | gps-ai-document-style-system deck standards and brand-qa AUTO-FAILs: minimum 20pt | `pptx-icon-integration.md` worked examples use 11pt to 16pt | 20pt minimum wins. The icon file is authoritative for the icon pipeline and geometry only. |
| Phone number | Settled (12 Nov 2026) | contact-and-cta-standards Section 1 holds the phone rule | Omit the phone from decks unless Andrew asks for it. |

---

## SECTION 3 - THE SLIDE TYPE SYSTEM AND THE SANDWICH RULE, APPLIED

### 3.1 The three slide types

Every slide in a GPS-AI deck is one of exactly three types. There is no fourth.

| Type | Background | Primary text | Accent | Use for |
|---|---|---|---|---|
| DARK | navy `1F3864` | white `FFFFFF` | amber `F5A623` | title, section dividers, retrieval prompts, credential slide, closing CTA |
| AMBER | amber `F5A623` | navy `1F3864` | navy | every timed participant activity, exercise, assumption audit, reflection prompt |
| WHITE | white `FFFFFF` | navy for headings, `2D3748` for body | teal `007C8A`, or Danger Red `C0392B` on risk content | all instructional content |

### 3.2 The sandwich rule

Open DARK. Alternate WHITE and AMBER through the body. Close DARK.

The deck should read navy, then white and amber alternating, then navy. A deck
that is white the whole way through has no rhythm and no signal, and the
audience stops registering slide transitions as meaningful.

### 3.3 The activity contract

AMBER is the visual signal to participants that something is expected of them. A
white activity slide blends into the content slides and loses the psychological
trigger that shifts participants from listening to doing. Never use white for an
activity slide.

### 3.4 Slide type helpers, and the AMBER activity implementation

```javascript
const PptxGenJS = require('pptxgenjs');

function newDeck() {
  const pres = new PptxGenJS();
  pres.layout = 'LAYOUT_WIDE';          // 13.33in x 7.5in
  pres.author = CONTACT.name;
  pres.company = 'GPS-AI (Growth &amp; Profit Solutions AI)';   // &amp;: a plain & makes the file invalid
  return pres;
}

function darkSlide(pres)  { const s = pres.addSlide(); s.background = { color: C.navy };  return s; }
function amberSlide(pres) { const s = pres.addSlide(); s.background = { color: C.amber }; return s; }
function whiteSlide(pres) { const s = pres.addSlide(); s.background = { color: C.white }; return s; }

// Standard footer. onDark flips the text colour for navy and amber slides.
function addFooter(slide, { slideNo, label = 'GPS-AI', onDark = false }) {
  slide.addText(`${label}  |  ${CONTACT.website.replace('https://', '')}`, {
    x: M, y: SLIDE_H - 0.55, w: 6.0, h: 0.32,
    fontSize: T.caption, fontFace: FONT, margin: 0,
    color: onDark ? C.white : C.muted,
  });
  if (slideNo !== undefined) {
    slide.addText(String(slideNo), {
      x: SLIDE_W - M - 1.0, y: SLIDE_H - 0.55, w: 1.0, h: 0.32,
      fontSize: T.caption, fontFace: FONT, margin: 0, align: 'right',
      color: onDark ? C.white : C.muted,
    });
  }
}

// AMBER ACTIVITY SLIDE - the activity contract in code.
// Navy text on amber (5.7:1, AA). Timer circle is navy, never amber on amber.
function addActivitySlide(pres, { title, instruction, minutes, slideNo }) {
  const s = amberSlide(pres);
  s.addText(title, {
    x: M, y: 0.80, w: 9.0, h: 0.80,
    fontSize: T.slideTitle, bold: true, color: C.navy, fontFace: FONT, margin: 0,
  });
  s.addText(instruction, {
    x: M, y: 1.90, w: 9.0, h: 3.60,
    fontSize: T.body, color: C.navy, fontFace: FONT,
    lineSpacingMultiple: 1.25, margin: 0, valign: 'top',
  });
  s.addShape(pres.shapes.OVAL, {
    x: 10.6, y: 2.10, w: 1.80, h: 1.80,
    fill: { color: C.navy }, line: { color: C.navy, width: 0 },
  });
  s.addText(`${minutes}\nmin`, {
    x: 10.6, y: 2.35, w: 1.80, h: 1.30,
    fontSize: T.cardTitle, bold: true, color: C.white, align: 'center',
    fontFace: FONT, margin: 0,
  });
  addFooter(s, { slideNo });
  return s;
}
```

### 3.5 Icons

Icon rendering (react-icons plus Sharp plus `slide.addImage`) is implemented in
`presentation-architect/references/pptx-icon-integration.md`. Do not re-implement
it here. Three colour rules apply, and they are audited at G5 and G7:

1. Dark or coloured background (navy slide, teal panel, amber slide, danger-red
   banner) gives a **white** icon.
2. Light or pale background gives a **coloured** icon: teal on white in an
   affirmative context, navy on an amber activity slide.
3. Pale red `FDECEA` card gives a **danger red** `#B91C1C` icon.

Icons inside coloured circles need a solid `OVAL` rendered as a separate layer
behind the icon, and any number label must sit outside the circle. Some icons
have hollow centres and anything behind them shows through.

---

## SECTION 4 - THE FIVE SLIDE TEMPLATES

All five templates below are runnable pptxgenjs. They assume the constants from
Section 2 and the helpers from Section 3.4 are already in scope. Every text
element sets `fontFace` explicitly, because pptxgenjs silently falls back to
Arial when it is omitted.

### 4.1 Title slide (DARK)

White text on navy, the DARK slide type in gps-ai-document-style-system. An amber rule above the
title is the only permitted amber element, and it sits on navy.

```javascript
function addTitleSlide(pres, {
  title,
  subtitle,
  presenter = CONTACT.name,
  presenterTitle = CONTACT.title,
  dateLine,
}) {
  const s = darkSlide(pres);

  // Amber rule - amber on navy is 5.7:1 (AA). Never place it on a light panel.
  s.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 2.05, w: 1.8, h: 0.10,
    fill: { color: C.amber }, line: { color: C.amber, width: 0 },
  });

  s.addText(title, {
    x: M, y: 2.35, w: SLIDE_W - (2 * M), h: 1.30,
    fontSize: T.deckTitle, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });

  if (subtitle) {
    s.addText(subtitle, {
      x: M, y: 3.70, w: SLIDE_W - (2 * M), h: 0.80,
      fontSize: T.deckSub, color: C.white, fontFace: FONT, margin: 0,
    });
  }

  s.addText(`${presenter}  |  ${presenterTitle}`, {
    x: M, y: 5.55, w: SLIDE_W - (2 * M), h: 0.40,
    fontSize: T.body, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });

  s.addText(dateLine || CONTACT.location, {
    x: M, y: 6.00, w: SLIDE_W - (2 * M), h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
  });

  return s;
}
```

No CTA, no email address and no Calendly link on the title slide. The ask belongs
on the closing slide, after the credential slide.

### 4.2 Content slide (WHITE)

Navy title, teal rule, body at 20pt. For a dark content slide (section divider or
retrieval prompt) swap `whiteSlide` for `darkSlide`, set every text colour to
`C.white`, and pass `onDark: true` to `addFooter`.

```javascript
function addContentSlide(pres, { title, points, slideNo, note }) {
  const s = whiteSlide(pres);

  s.addText(title, {
    x: M, y: 0.55, w: SLIDE_W - (2 * M), h: 0.80,
    fontSize: T.slideTitle, bold: true, color: C.navy, fontFace: FONT, margin: 0,
  });

  // Teal accent rule under the title.
  s.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 1.38, w: 1.6, h: 0.07,
    fill: { color: C.teal }, line: { color: C.teal, width: 0 },
  });

  s.addText(
    points.map((p) => ({
      text: p,
      options: { bullet: { code: '25AA' }, breakLine: true },
    })),
    {
      x: M, y: 1.85, w: SLIDE_W - (2 * M), h: 4.20,
      fontSize: T.body, color: C.body, fontFace: FONT,
      lineSpacingMultiple: 1.25, paraSpaceAfter: 10, margin: 0, valign: 'top',
    }
  );

  if (note) {
    s.addText(note, {
      x: M, y: 6.15, w: SLIDE_W - (2 * M), h: 0.35,
      fontSize: T.caption, italic: true, color: C.muted, fontFace: FONT, margin: 0,
    });
  }

  addFooter(s, { slideNo });
  return s;
}
```

### 4.3 Framework slide (WHITE, odd-numbered cards)

Cards are laid out evenly across the canvas and the card count is enforced as
odd. `tone: 'danger'` switches the whole slide to the Danger Red palette for
risk, failure, hallucination and "ISN'T" content - never leave that content on
the teal default.

```javascript
function addFrameworkSlide(pres, { title, cards, slideNo, icons = null, tone = 'trust' }) {
  // GPS-AI standard: frameworks are 3, 5, 7 or 9 items. Never 4, 6 or 8.
  if (cards.length % 2 === 0) {
    throw new Error(`GPS-AI standard: frameworks must be odd-numbered. Got ${cards.length}.`);
  }

  // Colour signal. Risk content must not inherit the teal trust palette.
  const accent   = tone === 'danger' ? C.danger    : C.teal;
  const cardFill = tone === 'danger' ? C.dangerBg  : C.light;
  const cardLine = tone === 'danger' ? C.dangerMid : C.rule;

  const s = whiteSlide(pres);

  s.addText(title, {
    x: M, y: 0.55, w: SLIDE_W - (2 * M), h: 0.80,
    fontSize: T.slideTitle, bold: true, color: C.navy, fontFace: FONT, margin: 0,
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 1.38, w: 1.6, h: 0.07,
    fill: { color: accent }, line: { color: accent, width: 0 },
  });

  const gap   = 0.45;
  const cardW = (SLIDE_W - (2 * M) - (gap * (cards.length - 1))) / cards.length;
  const cardY = 1.95;
  const cardH = 3.90;

  cards.forEach((card, i) => {
    const x = M + i * (cardW + gap);

    s.addShape(pres.shapes.RECTANGLE, {
      x, y: cardY, w: cardW, h: cardH,
      fill: { color: cardFill }, line: { color: cardLine, width: 1.5 },
    });

    // Number label sits in the card corner, OUTSIDE any icon circle (G8).
    s.addText(String(i + 1).padStart(2, '0'), {
      x: x + 0.22, y: cardY + 0.18, w: 0.8, h: 0.32,
      fontSize: T.caption, bold: true, color: accent, fontFace: FONT, margin: 0,
    });

    // Optional icon. Solid oval rendered as a separate layer behind the icon.
    // icons[] comes from generateAllIcons() in pptx-icon-integration.md.
    if (icons && card.icon && icons[card.icon]) {
      const circleD = 1.0;
      const circleX = x + (cardW - circleD) / 2;
      s.addShape(pres.shapes.OVAL, {
        x: circleX, y: cardY + 0.60, w: circleD, h: circleD,
        fill: { color: tone === 'danger' ? C.danger : C.navy },
        line: { color: tone === 'danger' ? C.danger : C.navy, width: 0 },
      });
      // Icon on a solid navy or danger-red circle is a DARK background: white icon.
      s.addImage({
        data: icons[card.icon],
        x: circleX + 0.24, y: cardY + 0.84, w: 0.52, h: 0.52,
      });
    }

    s.addText(card.title, {
      x: x + 0.22, y: cardY + 1.75, w: cardW - 0.44, h: 0.60,
      fontSize: T.cardTitle, bold: true,
      color: tone === 'danger' ? accent : C.navy,
      fontFace: FONT, margin: 0, valign: 'top',
    });

    s.addText(card.body, {
      x: x + 0.22, y: cardY + 2.40, w: cardW - 0.44, h: 1.30,
      fontSize: T.body, color: C.body, fontFace: FONT,
      lineSpacingMultiple: 1.2, margin: 0, valign: 'top',
    });
  });

  addFooter(s, { slideNo });
  return s;
}
```

### 4.4 Credential slide (DARK)

Wording: the Presentation bio in `gps-ai-contact-and-cta-standards` Section 2,
read at build time through `gps-ai-document-style-system` `scripts/bio.js`
(`presentationBio()` below), never typed in, so a change there reaches every new
deck. If it cannot be read, the build stops. Do not paraphrase, pad or reorder
the credential lines. The slide comes before the closing CTA slide (trust
before the ask): by default slide n-1 (section 1.3), but a skill that owns its
deck order may place it earlier (webinar decks: slide 2, see
`gps-ai-webinar-production-line`).

```javascript
// Andrew's Presentation bio, read whole from the contact skill (never typed in).
// Three blocks: name and title; credential lines; keynote lines.
function presentationBio() {
  const fs = require('fs'), path = require('path'), os = require('os');
  const synced = path.join(os.homedir(), '.claude', 'skills', 'synced');
  let syncedRoots = [];
  try { syncedRoots = fs.readdirSync(synced).sort().map((d) => path.join(synced, d)); } catch (e) { /* none */ }
  // If it stops with "not found", set GPSAI_SKILLS_ROOT to the folder holding both skills.
  const roots = [process.env.GPSAI_SKILLS_ROOT, ...syncedRoots, '/mnt/skills/user',
    path.join(os.homedir(), '.claude', 'skills')].filter(Boolean);
  const root = roots.find((r) => fs.existsSync(path.join(r, 'gps-ai-document-style-system', 'scripts', 'bio.js'))
    && fs.existsSync(path.join(r, 'gps-ai-contact-and-cta-standards', 'SKILL.md')));
  if (!root) throw new Error('STOPPED: bio.js and the contact skill not found together; never type the bio in');
  const bio = require(path.join(root, 'gps-ai-document-style-system', 'scripts', 'bio.js'));
  if (bio.source !== 'contact skill') throw new Error('STOPPED: bio.js fell back to its spare copies');
  const blocks = bio.form('presentation').split(/\n\s*\n/)
    .map((b) => b.split('\n').map((l) => l.trim()).filter(Boolean));
  if (blocks.length !== 3 || !blocks[2][0].startsWith('Keynote speaker:')) {
    throw new Error('STOPPED: the Presentation form is not in its expected three parts');
  }
  return { credentials: blocks[1], keynote: blocks[2] };
}
const BIO = presentationBio();

function addCredentialSlide(pres, { slideNo }) {
  const s = darkSlide(pres);

  // Left column - AC initials circle. Replace with a headshot image if supplied.
  s.addShape(pres.shapes.OVAL, {
    x: M, y: 2.10, w: 2.20, h: 2.20,
    fill: { color: C.teal }, line: { color: C.teal, width: 0 },
  });
  s.addText('AC', {
    x: M, y: 2.62, w: 2.20, h: 1.10,
    fontSize: 54, bold: true, color: C.white, align: 'center', fontFace: FONT, margin: 0,
  });

  // Right column - credentials.
  const colX = M + 2.20 + 0.70;
  const colW = SLIDE_W - colX - M;

  s.addText('ANDREW COOKE', {
    x: colX, y: 1.15, w: colW, h: 0.70,
    fontSize: 34, bold: true, color: C.amber, fontFace: FONT, margin: 0,
  });
  s.addText(CONTACT.title, {
    x: colX, y: 1.85, w: colW, h: 0.45,
    fontSize: T.cardTitle, color: C.white, fontFace: FONT, margin: 0,
  });
  // Credential lines: the Presentation bio (BIO, above): the first in bold,
  // the rest as bullets, each line whole. The bullet box fits two lines; if the
  // form grows, enlarge it and move the keynote box down.
  s.addText(BIO.credentials[0], {
    x: colX, y: 2.45, w: colW, h: 0.40,
    fontSize: T.body, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });

  s.addText(
    BIO.credentials.slice(1).map((t) => ({ text: t, options: { bullet: { code: '25AA' }, breakLine: true } })),
    {
      x: colX, y: 2.90, w: colW, h: 1.00,
      fontSize: T.body, color: C.white, fontFace: FONT,
      lineSpacingMultiple: 1.2, margin: 0, valign: 'top',
    }
  );

  s.addText(BIO.keynote.join('\n'), {
    x: colX, y: 3.95, w: colW, h: 0.85,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0, valign: 'top',
  });

  s.addText(CONTACT.email, {
    x: colX, y: 5.05, w: colW, h: 0.40,
    fontSize: T.body, bold: true, color: C.amber, fontFace: FONT, margin: 0,
  });
  s.addText(CONTACT.website.replace('https://', ''), {
    x: colX, y: 5.45, w: colW, h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
    hyperlink: { url: CONTACT.website },
  });

  addFooter(s, { slideNo, onDark: true });
  return s;
}
```

Notes on this template:

- No phone number. Contact standards treat the phone as unpublished in
  client-facing outputs unless Andrew asks for it on a specific deck.
- Amber is used for the name and the email because amber on navy is 5.7:1 (AA).
  Body text stays white.
- The email is plain text with no `mailto:`. The email chooser standard applies
  to HTML tools only.

### 4.5 Closing slide (DARK, Calendly primary)

```javascript
function addClosingSlide(pres, { heading, subheading, slideNo }) {
  const s = darkSlide(pres);

  s.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 1.10, w: 1.8, h: 0.10,
    fill: { color: C.amber }, line: { color: C.amber, width: 0 },
  });

  s.addText(heading, {
    x: M, y: 1.40, w: SLIDE_W - (2 * M), h: 0.90,
    fontSize: 34, bold: true, color: C.white, fontFace: FONT, margin: 0,
  });

  if (subheading) {
    s.addText(subheading, {
      x: M, y: 2.35, w: 8.6, h: 0.90,
      fontSize: T.body, color: C.white, fontFace: FONT,
      lineSpacingMultiple: 1.2, margin: 0, valign: 'top',
    });
  }

  // PRIMARY CTA - Calendly. Teal panel. White text on teal is 4.9:1 (AA).
  // Never Danger Red for a CTA - that colour signals caution, not action.
  s.addShape(pres.shapes.RECTANGLE, {
    x: M, y: 3.55, w: 6.40, h: 1.05,
    fill: { color: C.teal }, line: { color: C.teal, width: 0 },
  });
  s.addText(`Book a ${CONTACT.sessionAdj} Discovery Session`, {
    x: M, y: 3.55, w: 6.40, h: 1.05,
    fontSize: T.cardTitle, bold: true, color: C.white, align: 'center',
    valign: 'middle', fontFace: FONT, margin: 0,
    hyperlink: { url: CONTACT.calendly },
  });
  s.addText(CONTACT.calendly, {
    x: M, y: 4.70, w: 9.0, h: 0.36,
    fontSize: T.caption, color: C.white, fontFace: FONT, margin: 0,
    hyperlink: { url: CONTACT.calendly },
  });

  // SECONDARY - email. Always second, never the only option.
  s.addText(`Or email Andrew: ${CONTACT.email}`, {
    x: M, y: 5.30, w: 9.0, h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
  });

  s.addText(`${CONTACT.name}  |  ${CONTACT.title}  |  ${CONTACT.location}`, {
    x: M, y: 5.75, w: SLIDE_W - (2 * M), h: 0.40,
    fontSize: T.body, color: C.white, fontFace: FONT, margin: 0,
  });

  addFooter(s, { slideNo, onDark: true });
  return s;
}
```

CTA copy must name the reader's situation and a specific next step. Replace
`heading` and `subheading` per deck. "Learn more" and "Ready to build an AI
strategy?" are not acceptable.

### 4.6 Assembling a deck

```javascript
async function build() {
  const pres = newDeck();

  addTitleSlide(pres, {
    title: 'AI Governance for Australian Boards',
    subtitle: 'What directors must ask before the next board pack lands',
    dateLine: 'August 2026  |  Bunbury / Perth, Western Australia',
  });

  addContentSlide(pres, {
    title: 'Where boards are exposed today',
    slideNo: 2,
    points: [
      'AI decisions are already being made below board level, without a mandate.',
      'Directors duties do not change because the tool is new.',
      'Evidence of oversight is what regulators ask for, not intent.',
    ],
    note: 'Source: APRA and ASIC guidance, 2026.',
  });

  addFrameworkSlide(pres, {
    title: 'Three questions that expose the gap',
    slideNo: 3,
    cards: [
      { title: 'Who decided?', body: 'Name the accountable executive for every AI system in production.' },
      { title: 'What changed?', body: 'Record what the system altered in the decision path, and when.' },
      { title: 'Who checked?',  body: 'Show the human review step and the evidence it produced.' },
    ],
  });

  addActivitySlide(pres, {
    title: 'Assumption audit',
    slideNo: 4,
    minutes: 5,
    instruction: 'List the three AI systems you believe are running in your organisation right now. Beside each, write the name of the person accountable for it. If you cannot name a person, mark it with a cross.',
  });

  addCredentialSlide(pres, { slideNo: 5 });

  addClosingSlide(pres, {
    heading: 'Where to start',
    subheading: 'One conversation, one page of findings, no obligation.',
    slideNo: 6,
  });

  // Write into the working directory; the finished file is then sent with SendUserFile.
  await pres.writeFile({ fileName: 'gps-ai-deck.pptx' });
  console.log('Deck written');
}

build();
```

Dependencies: `npm install pptxgenjs` for the templates above; add
`react react-dom react-icons sharp` only if the deck uses icons.

---

## SECTION 5 - PRE-DELIVERY BUILD GATE

Run every step. A deck that has not passed this gate does not go to a client.

### 5.1 Build gate steps

| Step | Action | Blocks delivery |
|---|---|---|
| 1 | The script runs clean and writes the .pptx with no thrown errors | yes |
| 2 | The file opens in PowerPoint, not only in a converter | yes |
| 3 | Font sweep returns Calibri only | yes |
| 4 | Size sweep returns no value below 1800, and nothing below 2000 that is not a footer, caption, source line or number label | yes |
| 5 | Slide 1 is navy with white text | yes |
| 6 | Every activity slide is amber with navy text | yes |
| 7 | Every risk, failure or hallucination slide uses the Danger Red palette, not teal | yes |
| 8 | No white icon sits on a white, pale or light card background | yes |
| 9 | Every framework on every slide has an odd number of items | yes |
| 10 | Credential slide is present and precedes the closing slide | yes |
| 11 | Contact sweep: email, Calendly URL and "30 minutes" are exact | yes |
| 12 | Language sweep: British English, no vendor-speak, no em dashes or en dashes | yes |
| 13 | Sandwich rule holds - opens DARK, alternates, closes DARK | no, warn |
| 14 | Speaker notes carry the same voice standard as the slides | no, warn |
| 15 | Run the full Mode 3 audit: `pptx-checklist.md` sections A to F, then `pptx-colour-semantics.md` G1 to G8 | yes |

### 5.2 Machine checks

```bash
DECK=gps-ai-deck.pptx   # in the working directory; send the finished file with SendUserFile

# Step 3 - fonts. Expect Calibri only.
unzip -p "$DECK" 'ppt/slides/slide*.xml' | grep -o 'typeface="[^"]*"' | sort -u

# Step 4 - font sizes, in hundredths of a point. 20pt is sz="2000".
# Strip the non-numeric characters first: piping sz="2000" straight into
# `sort -un` collapses every value to one line and hides the failures.
unzip -p "$DECK" 'ppt/slides/slide*.xml' | grep -o 'sz="[0-9]*"' | sed 's/[^0-9]//g' | sort -un

# Step 5 - title slide colours. Expect 1F3864 and FFFFFF.
unzip -p "$DECK" ppt/slides/slide1.xml | grep -o 'srgbClr val="[0-9A-Fa-f]*"' | sort -u

# Steps 11 and 12 - text sweep.
mkdir -p /tmp/deckqa && unzip -o -q "$DECK" -d /tmp/deckqa
grep -rho '<a:t>[^<]*</a:t>' /tmp/deckqa/ppt/slides /tmp/deckqa/ppt/notesSlides 2>/dev/null \
  | sed 's/<[^>]*>//g' > /tmp/deckqa/text.txt

grep -c 'andrew.cooke@business-gps.com.au' /tmp/deckqa/text.txt          # must be 1 or more
grep -nE 'andrew@|@gps-ai\.com' /tmp/deckqa/text.txt                     # must return nothing
grep -n '45[ -]min' /tmp/deckqa/text.txt                                 # must return nothing
grep -nE 'optimiz|color|organiz|prioritiz|analyz' /tmp/deckqa/text.txt   # must return nothing
grep -niE 'cutting.edge|best.in.class|leverag|synergi' /tmp/deckqa/text.txt  # must return nothing

# em and en dashes - must return nothing. Use Python; grep -P rejects
# the \x{2014} syntax on some builds.
python3 - <<'PYEOF'
lines = open('/tmp/deckqa/text.txt', encoding='utf-8').read().split('\n')
DASHES = ('\u2013', '\u2014')   # en dash, em dash
bad = [(i + 1, l) for i, l in enumerate(lines) if any(d in l for d in DASHES)]
print(bad if bad else 'PASS - no en or em dashes found')
PYEOF

# Calendly URL is stored in the relationship parts, not the slide text.
unzip -p "$DECK" 'ppt/slides/_rels/*.rels' | grep -o 'https://calendly.com[^"]*' | sort -u
```

### 5.3 Visual check

Machine checks cannot see overlap, overflow or an invisible icon. Render the deck
to images and look at every slide before delivery.

```bash
soffice --headless --convert-to pdf "$DECK" --outdir /tmp/deckqa
pdftoppm -png -r 90 /tmp/deckqa/gps-ai-deck.pdf /tmp/deckqa/slide
```

Look for: text running past a card edge, an icon that has vanished into its
background, a number showing through a hollow icon centre, and any amber text
that has ended up on a light surface.

### 5.4 Hand-off line

When the gate is passed, record it:

```
Brand QA passed - Mode 3B build, Mode 3 audit run on output.
[N] AUTO-FAILs resolved, [N] WARNs noted for the next version.
```
