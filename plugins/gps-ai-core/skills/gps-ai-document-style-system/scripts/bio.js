/**
 * GPS-AI Document Style System - bio.js
 * Andrew's bio and credential forms, read from the master copy at build time.
 *
 * The master is gps-ai-contact-and-cta-standards SKILL.md, Section 2. This file
 * reads each form from there whenever a document is built, so a change to a
 * form reaches every document without anyone copying it. The spare copies below
 * are used only if the contact skill cannot be found, and the build then prints
 * a warning. Other skills may borrow this file (see SKILL.md, "Andrew's bio").
 *
 *   const bio = require(STYLE_PATH + '/bio');
 *   bio.form('medium')          -> the form's text, line breaks as in the master
 *   bio.paragraphs('extended')  -> the form's paragraphs, each on one line
 *   bio.oneLine('long')         -> Short or Long on one line
 *   bio.mediumParts()           -> { credentials, keynote } for the signature block
 *   bio.source                  -> 'contact skill' or 'spare copy'
 *
 * Form names: short, medium, long, extended, summary, presentation.
 */
const fs = require('fs');
const path = require('path');
const os = require('os');

// Spare copies, taken from the contact skill on 12 Nov 2026 (contact standards 2.5).
// Used only when the master cannot be read. Refresh them when a form changes.
const SPARE = {
  short: "40 years across IBM · Oracle · EY · Australian SMEs · GAICD ·\nLondon Business School MBA · ISO 42001 AI Management Systems Lead Implementer",
  medium: "40 years in business transformation · IBM · Oracle · Ernst & Young ·\nMBA, London Business School · GAICD · ISO/IEC 42001 AI Management Systems Lead Implementer\nKeynote speaker: CA ANZ · CPA · IPA · AICD · RDA · Innovative Industries of\nthe Future 2026 (iiF2026) · South Regional TAFE · Mindshop International",
  long: "Andrew Cooke is the Founder and Managing Director of GPS-AI (Growth &\nProfit Solutions AI), a boutique AI transformation and governance\nconsultancy based in Bunbury/Perth, Western Australia. He brings 40 years\nof cross-sector experience across IBM, Oracle, Ernst & Young and Australian\nSMEs, holds an MBA from London Business School, is a Graduate of the\nAustralian Institute of Company Directors (GAICD), and is an ISO/IEC 42001\nAI Management Systems Lead Implementer. Andrew is a keynote speaker for\nCA ANZ, CPA Australia, IPA, AICD, RDA, Innovative Industries of the Future\n2026 (iiF2026), South Regional TAFE and Mindshop International, and has\nbeen published in Accountants Daily, Lawyers Weekly and The Brief (the Law\nSociety of WA).",
  extended: "After 40 years working inside IBM, Oracle and Ernst & Young, and alongside\nAustralian SMEs across professional services, manufacturing, local\ngovernment and the VET/TAFE sector, Andrew Cooke founded GPS-AI (Growth &\nProfit Solutions AI) on a simple observation: most organisations don't fail\nat AI because the technology is too hard - they fail because no one dealt\nwith the psychology, the governance, or the sequencing first.\n\nAndrew holds an MBA from London Business School, is a Graduate of the\nAustralian Institute of Company Directors (GAICD), and is an ISO/IEC 42001\nAI Management Systems Lead Implementer - the standard now underpinning how\nmid-market Australian organisations govern AI safely and defensibly. That\ncombination of boardroom experience and technical AI-governance depth is\nwhat sets GPS-AI apart from platform resellers and generalist consultancies:\nproblems first, platforms second; literacy before capability, governance\nbefore deployment.\n\nHe is a sought-after keynote speaker for CA ANZ, CPA Australia, IPA, AICD,\nRDA, Innovative Industries of the Future 2026 (iiF2026), South Regional\nTAFE and Mindshop International, and his work and commentary have been\npublished in Accountants Daily, Lawyers Weekly and The Brief (the Law\nSociety of WA).",
  summary: "About Andrew Cooke\n\nAndrew Cooke is Founder and Managing Director of GPS-AI (Growth & Profit\nSolutions AI), helping Australian mid-market organisations adopt AI with\nconfidence and good governance. With over 40 years of business and\ntransformation experience across IBM, Oracle and Ernst & Young, to Australian\nSMEs, he has an MBA from London Business School, a GAICD and ISO/IEC 42001\nLead Implementer credentials, he works with boards and leadership teams from\nBunbury and Perth, Western Australia.\n\nKeynote speaker: CA ANZ | CPA | IPA | RDA | TAFE | Innovative Industries of\nthe Future 2026 (iiF 2026) | Mindshop International | Leading the Future AI\nSummit 2026\n\nandrew.cooke@business-gps.com.au | www.gps-ai.com.au | +61 (0)401 842 673",
  presentation: "Andrew Cooke\nFounder & Managing Director, GPS-AI\n\n40 years across IBM · Oracle · EY · Australian SMEs\nGAICD · MBA, London Business School\nISO/IEC 42001 AI Management Systems Lead Implementer\n\nKeynote speaker: CA ANZ · CPA · IPA · AICD · RDA · iiF2026 ·\nSouth Regional TAFE · Mindshop International"
};

const HEADINGS = {
  short: '### Short',
  medium: '### Medium',
  long: '### Long',
  extended: '### Extended "About Andrew"',
  summary: '### Summary "About Andrew Cooke"',
  presentation: '### Presentation bio',
};

function findMaster() {
  try {
    const synced = path.join(os.homedir(), '.claude/skills/synced');
    let syncedRoots = [];
    try { syncedRoots = fs.readdirSync(synced).map((d) => path.join(synced, d)); } catch (e) { /* none */ }
    const roots = [
      path.join(__dirname, '..', '..'),   // the skills folder this skill sits in
      ...syncedRoots,
      '/mnt/skills/user',
      path.join(os.homedir(), '.claude/skills'),
    ];
    for (const r of roots) {
      const f = path.join(r, 'gps-ai-contact-and-cta-standards', 'SKILL.md');
      if (fs.existsSync(f)) return f;
    }
  } catch (e) { /* fall through to the spare copies */ }
  return null;
}

// The plain-text forms sit in fences with no language tag. Walk the lines,
// tracking fences, and return the first untagged block's text. A tagged
// example (```html) is skipped whole, so its closing fence is never taken
// for an opening one.
function firstPlainBlock(text) {
  const lines = text.split('\n');
  let inside = null, buf = [];
  for (const line of lines) {
    const fence = line.match(/^```(\S*)\s*$/);
    if (inside === null) {
      if (fence) { inside = fence[1]; buf = []; }
    } else if (/^```\s*$/.test(line)) {
      if (inside === '') return buf.join('\n');
      inside = null;
    } else {
      buf.push(line);
    }
  }
  return null;
}

// Simple checks that a form read from the master is the real thing.
function looksRight(k, t) {
  if (!t || t.includes('```') || !t.includes('42001')) return false;
  if (k === 'medium' && !t.includes('Keynote speaker:')) return false;
  if (k === 'summary' && !t.includes('andrew.cooke@business-gps.com.au')) return false;
  return true;
}

// Read every form from Section 2 of the master. Returns null if any form is
// missing or fails the checks, so a half-read master never mixes with the
// spare copies and never gives a wrong form silently.
function readMaster(file) {
  try {
    const s = fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
    const a = s.indexOf('\n## Section 2');
    const z = s.indexOf('\n## Section 3', a + 1);
    if (a < 0 || z < 0) return null;
    const sec = s.slice(a, z);
    const out = {};
    for (const [k, h] of Object.entries(HEADINGS)) {
      const i = sec.indexOf('\n' + h + '\n');
      if (i < 0) return null;
      let rest = sec.slice(i + h.length + 2);
      const next = rest.search(/\n### /);
      if (next >= 0) rest = rest.slice(0, next);
      // The Summary form's plain-text copy follows its "Plain text" line.
      if (k === 'summary') {
        const pt = rest.indexOf('Plain text');
        if (pt < 0) return null;
        rest = rest.slice(pt);
      }
      const t = firstPlainBlock(rest);
      if (!looksRight(k, t)) return null;
      out[k] = t;
    }
    return out;
  } catch (e) {
    return null;
  }
}

const masterFile = findMaster();
const master = masterFile ? readMaster(masterFile) : null;
const FORMS = master || SPARE;
const source = master ? 'contact skill' : 'spare copy';

if (!master) {
  console.warn('[gps-ai-document-style-system] WARNING: could not read Andrew\'s bio forms from ' +
    'gps-ai-contact-and-cta-standards (' + (masterFile ? 'Section 2 not readable' : 'skill not found') +
    '). Using the spare copies in bio.js, which may be out of date. Check the bio against the contact skill before sending.');
} else {
  const stale = Object.keys(SPARE).filter((k) => SPARE[k] !== master[k]);
  if (stale.length) {
    console.warn('[gps-ai-document-style-system] WARNING: bio read from the contact skill, but it differs from ' +
      'the spare copies in bio.js for: ' + stale.join(', ') + '. Check which is right. If the contact skill is right ' +
      '(a form was changed there), refresh the spare copies at the next edit of this skill.');
  }
}

function form(name) {
  if (!(name in FORMS)) throw new Error('Unknown bio form: ' + name + ' (use ' + Object.keys(HEADINGS).join(', ') + ')');
  return FORMS[name];
}

// The form split into paragraphs (blank lines in the master), each paragraph's
// wrapped lines joined with a space. Lines inside a paragraph are wrapped only.
function paragraphs(name) {
  return form(name).split(/\n\s*\n/)
    .map((p) => p.split('\n').map((l) => l.trim()).filter(Boolean).join(' '))
    .filter(Boolean);
}

// One line of text, for the one-paragraph prose forms only (Short and Long).
// Medium has a real break before "Keynote speaker:" (use mediumParts);
// Extended has paragraphs (use paragraphs); Summary and Presentation keep
// their heading and line breaks (use form).
function oneLine(name) {
  if (name !== 'short' && name !== 'long') {
    throw new Error('bio.oneLine is for short and long only; use mediumParts, paragraphs or form for ' + name);
  }
  return paragraphs(name).join(' ');
}

// The Medium form for the Word signature block: the credentials, then the keynote list.
function mediumParts() {
  const t = paragraphs('medium').join(' ');
  const i = t.indexOf('Keynote speaker:');
  return i < 0 ? { credentials: t, keynote: '' }
    : { credentials: t.slice(0, i).trim(), keynote: t.slice(i).trim() };
}

module.exports = { form, paragraphs, oneLine, mediumParts, source, SPARE };
