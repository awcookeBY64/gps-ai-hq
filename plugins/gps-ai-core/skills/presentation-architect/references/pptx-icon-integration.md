# GPS-AI PPTX Icon Integration

Reference for adding icons to GPS-AI slide decks built with pptxgenjs. Load when Mode 3B (PPTX Build) requires icon implementation, or whenever building a GPS-AI presentation that includes icons.

Colour assignment rules are defined in `gps-ai-document-style-system` ("PowerPoint colour system", the Icons paragraph); contrast figures in `gps-ai-html-design-system` Section 4. This file covers implementation only. Type sizes in the worked examples are for layout only: the 20pt body minimum in the style system's deck standards wins.

---

## Dependencies

```bash
npm install pptxgenjs react react-dom react-icons sharp
```

Install all four in the project directory, not globally. `react` and `react-dom` provide server-side rendering; `react-icons` supplies SVGs; `sharp` converts them to PNG for pptxgenjs.

---

## The generateIcon Function

Converts any react-icons component to a base64 PNG data URI suitable for `slide.addImage()`. Call once per icon before building slides.

```javascript
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');

/**
 * @param {[IconComponent, string]} def - [IconComponent, hexColour]
 * @param {number} sizePx - render size in pixels (default 64)
 * @returns {Promise<string>} base64 PNG data URI
 */
async function generateIcon([IconComponent, color], sizePx = 64) {
  const svgString = ReactDOMServer.renderToStaticMarkup(
    React.createElement(IconComponent, { color, size: sizePx })
  );
  const pngBuffer = await sharp(Buffer.from(svgString)).png().toBuffer();
  return `data:image/png;base64,${pngBuffer.toString('base64')}`;
}
```

---

## Icon Colour Assignment Rules

Copied from `gps-ai-document-style-system` ("PowerPoint colour system", Icons) for quick use while coding; the style system wins if they differ. Three rules — select based on the background the icon sits on.

**Rule 1 — Dark or coloured background** (navy slide, teal panel, danger-red banner) → **WHITE** icon. On an amber activity slide, use a navy icon (white on amber is 2.0:1).

```javascript
brain: [FaBrain, '#FFFFFF']
```

**Rule 2 — Light or pale background** (white content slide, pale card) → **COLOURED** icon matching context

```javascript
check:    [FaCheckCircle, '#007C8A']   // teal — positive/affirmative context
graduate: [FaUserGraduate, '#007C8A'] // teal — neutral/educational context
clock:    [FaClock, '#1F3864']         // navy — amber activity slide background
```

**Rule 3 — Pale danger/red background** (`#FDECEA`) → **DANGER RED** icon

```javascript
warningRed: [FaExclamationTriangle, '#B91C1C']  // dark red on pale red card
```

**Never** white icon on a pale/light background — contrast below 1.5:1, effectively invisible.
**Never** teal icon in a danger context — colour signal contradicts content.

---

## Pre-Generating All Icons

Build the complete `icons` object before the slide loop. Avoids async complexity inside slide builders.

```javascript
async function generateAllIcons(iconDefs) {
  const icons = {};
  for (const [name, def] of Object.entries(iconDefs)) {
    icons[name] = await generateIcon(def);
  }
  console.log(`✅ Icons generated: ${Object.keys(icons).length}`);
  return icons;
}

// In your main async function, before building any slides:
const icons = await generateAllIcons(iconDefs);

// Use throughout the script:
slide.addImage({ data: icons.brain, x: 0.5, y: 1.0, w: 0.6, h: 0.6 });
```

---

## GPS-AI Icon Set

Complete starting set for GPS-AI workshop and strategy decks. Each entry is `[IconComponent, hexColour]`. The colour encodes the background context the icon is designed for.

```javascript
const {
  FaBrain, FaDice, FaBan, FaExclamationTriangle, FaCheckCircle,
  FaDesktop, FaUserGraduate, FaUserTie, FaClock, FaChartLine,
  FaLightbulb, FaBook, FaUsers, FaArrowRight, FaCheck,
  FaBuilding, FaClipboardCheck, FaShieldAlt, FaBolt
} = require('react-icons/fa');

const iconDefs = {
  // WHITE — dark or coloured backgrounds (navy slides, coloured circles)
  brain:       [FaBrain,              '#FFFFFF'],  // AI learning — dark slides, navy circles
  dice:        [FaDice,               '#FFFFFF'],  // Probabilistic outputs — dark slides
  ban:         [FaBan,                '#FFFFFF'],  // Doesn't know/think — coloured circles
  warning:     [FaExclamationTriangle,'#FFFFFF'],  // Warnings — dark/danger-red banners ONLY
  desktop:     [FaDesktop,            '#FFFFFF'],  // Demo, screen share — dark slides
  graduate:    [FaUserGraduate,       '#FFFFFF'],  // Intern analogy — dark slides
  bolt:        [FaBolt,               '#FFFFFF'],  // AI speed/scale — dark slides

  // NAVY — amber activity slide backgrounds
  clock:       [FaClock,              '#1F3864'],  // Timer graphic — amber slides

  // TEAL — white or light card backgrounds (positive/affirmative context)
  checkCircle: [FaCheckCircle,        '#007C8A'],  // IS content, takeaways — white cards
  tie:         [FaUserTie,            '#007C8A'],  // Business owner role — white cards
  chart:       [FaChartLine,          '#007C8A'],  // Value / ROI / outcomes — white cards
  lightbulb:   [FaLightbulb,          '#007C8A'],  // Insights / aha moments — white cards
  book:        [FaBook,               '#007C8A'],  // Resources — white cards
  users:       [FaUsers,              '#007C8A'],  // Team / stakeholders — white cards
  building:    [FaBuilding,           '#007C8A'],  // Organisation / company — white cards
  clipboard:   [FaClipboardCheck,     '#007C8A'],  // Governance / checklist — white cards
  shield:      [FaShieldAlt,          '#007C8A'],  // Safety / ISO 42001 — white cards
  arrowRight:  [FaArrowRight,         '#007C8A'],  // Next steps / progression — white cards
  checkMark:   [FaCheck,              '#007C8A'],  // Numbered takeaways — white cards

  // DANGER RED — pale red card backgrounds (#FDECEA) only
  warningRed:  [FaExclamationTriangle,'#B91C1C'],  // Hallucination/risk cards
};
```

---

## Icon Circle Pattern

Icons inside coloured circles must use a **solid filled shape as a separate layer** behind the icon. Critical: some icons have hollow centres (FaBan, FaTimesCircle, ring shapes) — any element rendered behind them shows through.

```javascript
// ✅ CORRECT — solid oval behind icon; number label outside the circle
slide.addShape(pres.shapes.OVAL, {
  x: cardX + 0.55, y: 1.80, w: 1.10, h: 1.10,
  fill: { color: C.navy }, line: { color: C.navy, width: 0 }
});
slide.addImage({ data: icons.brain, x: cardX + 0.68, y: 1.93, w: 0.84, h: 0.84 });

// Number label as a small element in the card corner — NEVER inside the circle
slide.addText('01', {
  x: cardX + 0.20, y: 1.55, w: 0.45, h: 0.28,
  fontSize: 11, bold: true, color: C.teal, fontFace: 'Calibri', margin: 0
});

// ❌ WRONG — text placed behind a hollow-centre icon shows through
slide.addShape(pres.shapes.OVAL, {
  x: cardX + 0.55, y: 1.80, w: 1.10, h: 1.10,
  fill: { color: C.amber }
});
slide.addText('03', { x: cardX + 0.75, y: 2.10, ... }); // visible through FaBan's hollow
slide.addImage({ data: icons.ban, x: cardX + 0.68, y: 1.93, ... });
```

---

## Sizing Reference

| Icon size on slide | Recommended sizePx |
|---|---|
| 0.3–0.4 inch (small inline) | 48px |
| 0.4–0.6 inch (standard card icon) | 64px (default) |
| 0.6–0.9 inch (feature icon) | 80px |
| 0.9–1.2 inch (hero icon) | 96px |

Sharp renders at exactly `sizePx`. Use larger values for larger icons — do not rely on pptxgenjs upscaling a small raster image.

---

## Full Working Example

Three-slide example demonstrating all three icon colour rules.

```javascript
const PptxGenJS = require('pptxgenjs');
const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const { FaBrain, FaExclamationTriangle, FaCheckCircle, FaClock } = require('react-icons/fa');

// Copied from gps-ai-document-style-system "PowerPoint colour system"; it wins if it differs.
const C = {
  navy: '1F3864', teal: '007C8A', amber: 'F5A623', white: 'FFFFFF',
  danger: 'C0392B', dangerBg: 'FDECEA', dangerMid: 'E57373',
};

async function generateIcon([Component, color], sizePx = 64) {
  const svg = ReactDOMServer.renderToStaticMarkup(
    React.createElement(Component, { color, size: sizePx })
  );
  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return `data:image/png;base64,${png.toString('base64')}`;
}

async function main() {
  // Pre-generate all icons before building slides
  const icons = {
    brain:      await generateIcon([FaBrain,              '#FFFFFF']),  // Rule 1: white on dark
    warningRed: await generateIcon([FaExclamationTriangle,'#B91C1C']),  // Rule 3: dark red on pale red
    check:      await generateIcon([FaCheckCircle,        '#007C8A']),  // Rule 2: teal on white
    clock:      await generateIcon([FaClock,              '#1F3864']),  // Rule 2: navy on amber
  };
  console.log(`✅ Icons generated: ${Object.keys(icons).length}`);

  const pres = new PptxGenJS();
  pres.layout = 'LAYOUT_WIDE';  // 13.33" × 7.5"

  // SLIDE 1 — DARK: white brain icon in teal circle (Rule 1)
  const s1 = pres.addSlide();
  s1.background = { color: C.navy };
  s1.addShape(pres.shapes.OVAL, {
    x: 1.0, y: 1.5, w: 1.2, h: 1.2,
    fill: { color: C.teal }, line: { color: C.teal, width: 0 }
  });
  s1.addImage({ data: icons.brain, x: 1.12, y: 1.62, w: 0.96, h: 0.96 });
  s1.addText('AI Demystified', {
    x: 2.5, y: 1.8, w: 8.5, h: 0.8,
    fontSize: 40, bold: true, color: C.white, fontFace: 'Calibri', margin: 0,
  });

  // SLIDE 2 — AMBER activity: navy clock icon (Rule 2)
  const s2 = pres.addSlide();
  s2.background = { color: C.amber };
  s2.addShape(pres.shapes.OVAL, {
    x: 8.8, y: 2.8, w: 1.5, h: 1.5,
    fill: { color: C.navy }, line: { color: C.navy, width: 0 }
  });
  s2.addImage({ data: icons.clock, x: 8.93, y: 2.93, w: 1.24, h: 1.24 });
  s2.addText('5\nmin', {
    x: 9.0, y: 4.4, w: 1.1, h: 0.5,
    fontSize: 14, bold: true, color: C.navy, align: 'center', fontFace: 'Calibri', margin: 0,
  });
  s2.addText('Assumption Audit', {
    x: 0.5, y: 0.9, w: 7.0, h: 0.7,
    fontSize: 28, bold: true, color: C.navy, fontFace: 'Calibri', margin: 0,
  });

  // SLIDE 3 — WHITE: danger-red warning icon on pale card (Rule 3) + teal check on white (Rule 2)
  const s3 = pres.addSlide();
  // Danger card — warningRed icon on pale red background
  s3.addShape(pres.shapes.RECTANGLE, {
    x: 0.5, y: 1.1, w: 9.3, h: 0.78,
    fill: { color: C.dangerBg }, line: { color: C.danger, width: 2 },
  });
  s3.addImage({ data: icons.warningRed, x: 0.70, y: 1.28, w: 0.42, h: 0.42 }); // ✅ Rule 3
  s3.addText('Hallucination: when AI states something false with complete confidence.', {
    x: 1.24, y: 1.28, w: 8.4, h: 0.46,
    fontSize: 15, bold: true, color: C.danger, fontFace: 'Calibri', margin: 0,
  });
  // Positive point — teal check on white background
  s3.addImage({ data: icons.check, x: 0.50, y: 2.2, w: 0.40, h: 0.40 }); // ✅ Rule 2
  s3.addText('Human review is always required — not optional.', {
    x: 1.02, y: 2.22, w: 9.0, h: 0.40,
    fontSize: 16, bold: true, color: C.navy, fontFace: 'Calibri', margin: 0,
  });

  await pres.writeFile({ fileName: '/mnt/user-data/outputs/icon-example.pptx' });
  console.log('✅ Saved: icon-example.pptx');
}

main();
```
