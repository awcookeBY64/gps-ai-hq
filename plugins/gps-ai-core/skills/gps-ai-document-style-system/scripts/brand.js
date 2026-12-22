/**
 * GPS-AI Document Style System - brand.js
 * Design tokens as code. Single source of truth for GPS-AI Word output.
 *
 * This file and SKILL.md are the GPS-AI Word rules; checked by
 * gps-ai-brand-qa references/word-checklist.md.
 * Sources: gps-ai-html-design-system/SKILL.md Section 4 (the only GPS-AI contrast table)
 *         gps-ai-contact-and-cta-standards/SKILL.md Section 1 (contact values)
 *         and Section 2 (bio forms, read at build time by bio.js)
 *
 * Hex values are BARE (no # prefix) because docx-js requires that form.
 * Sizes are docx half-points: 22 = 11pt.
 * Spacing is DXA (twentieths of a point): 240 = 12pt.
 */

const bio = require('./bio');

const colors = {
  navy:      '1F3864',  // H1, table headers, cover background
  teal:      '007C8A',  // H2, callout bars, accent inline, links
  amber:     'F5A623',  // cover accent bar, amber callout bar
  navyLt:    'EAF0F8',  // table alternating rows, teal callout fill
  amberLt:   'FFF8ED',  // amber callout fill
  rule:      'DDE3EC',  // table borders, divider and header/footer rules; the same as the web --rule
                       // (one border colour everywhere, Andrew 13 Nov 2026; D5E2EE retired)
  body:      '2D3748',  // all body text - never pure black
  muted:     '64748B',  // captions, footer, secondary text
  white:     'FFFFFF',

  // Status text (risk ratings, pass or fail, RAG labels). Copies of the status
  // set owned by gps-ai-html-design-system Section 4; each passes on white and
  // on every light fill here, and carries white text when used as a fill.
  statusGood:    '047857',
  statusCaution: '92400E',
  statusProblem: 'B91C1C',

  // Cover-page tints. These exist only on the navy cover. All pass AA on navy;
  // ratios are in gps-ai-html-design-system Section 4.
  coverTitle:    'C8D8F0',
  coverSubtitle: '8FB4D8',
  coverAuthor:   'AABBCC',
  coverMeta:     '8FB4D8',  // was 7A9DC0 (4.1:1 on navy, fails AA)
};

// docx half-points
const size = {
  coverBrand:    80,  // 40pt
  coverTitle:    52,  // 26pt
  coverLabel:    30,  // 15pt
  coverBody:     22,  // 11pt
  coverMeta:     18,  //  9pt

  sectionHeader: 32,  // 16pt
  h1:            36,  // 18pt
  h2:            28,  // 14pt
  h3:            24,  // 12pt
  h4:            22,  // 11pt bold italic
  body:          22,  // 11pt
  callout:       21,  // 10.5pt
  table:         20,  // 10pt
  small:         18,  //  9pt
  micro:         17,  // 8.5pt
};

// DXA
const space = {
  sectionBefore: 260,
  sectionAfter:  150,
  h1Before:      400, h1After: 160,
  h2Before:      320, h2After: 120,
  h3Before:      190, h3After:  50,   // the rule (Andrew, 13 Nov 2026); brand QA B5 matches
  paraAfter:     118,
  bulletAfter:    92,
  calloutPad:    140,
  ruleBefore:    240,
};

// A4 in DXA
const page = {
  width:  11906,
  height: 16838,
  margin: { top: 1440, right: 1440, bottom: 1800, left: 1440 },
  zeroMargin: { top: 0, right: 0, bottom: 0, left: 0 },
  content: 9026,   // width - (1440 * 2). Full-width tables MUST equal this.
  barWidth: 120,   // callout left bar
};

const font = {
  primary:  'Calibri',   // Word and PPTX. Barlow is HTML only.
  fallback: 'Arial',
};

// Canonical. Never retype these - import them.
const contact = {
  name:     'Andrew Cooke',
  title:    'Founder & Managing Director, GPS-AI',
  brand:    'GPS-AI',
  brandFull:'GPS-AI (Growth & Profit Solutions AI)',
  entity:   'Growth & Profit Solutions AI',
  email:    'andrew.cooke@business-gps.com.au',
  website:  'gps-ai.com.au',
  websiteUrl:'https://gps-ai.com.au',
  calendly: 'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
  location: 'Bunbury / Perth, Western Australia',
  session:  '30 minutes',
};

// Andrew's credentials for the signature block: the Medium form from
// gps-ai-contact-and-cta-standards Section 2, read at build time by bio.js
// (credentials, then the keynote list). Never type them here.
const medium = bio.mediumParts();
contact.credentials = medium.credentials;
contact.keynote = medium.keynote;

const tagline = {
  short:    'AI that works for people.',
  position: 'AI is 20% technology, 80% psychology.',
  extended: 'Helping Australian organisations make AI clear, safe, and usable - without the hype.',
};

module.exports = { colors, size, space, page, font, contact, tagline, bio };
