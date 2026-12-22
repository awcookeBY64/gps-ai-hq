---
name: "gps-ai-html-design-system"
description: "GPS-AI HTML design system: the single source of truth for CSS tokens, the Barlow type scale, colour rules, spacing, responsive and print rules, component patterns and the GA4 and Clarity analytics block for every GPS-AI HTML page, mobile-first. Load alongside the skill building the page, before any CSS is written; it builds no pages itself. Triggers on: GPS-AI HTML, brand tokens, CSS variables, type scale, responsive design, breakpoints, buttons, cards, pull quote, callout, analytics block, works on phone. For GPS-AI HTML tokens and components use this skill, not design:design-system or frontend-design. Not for contact details, the email chooser or call-to-action wording (gps-ai-contact-and-cta-standards), building capture forms or deploying (netlify-diagnostic-app-builder; on a GPS-AI site, meaning any named learning sprint, event, webinar or offer site, use gps-ai-public-site-builder and gps-ai-website-publish-and-verify) or checking a finished page (gps-ai-brand-qa)."
---

# GPS-AI HTML Design System

The single source of truth for how every GPS-AI HTML page looks: tokens, type, colour, spacing, responsive and print behaviour, components and analytics. It is loaded alongside the skill doing the build (`netlify-diagnostic-app-builder`, `gps-ai-prototype-builder`, `gps-ai-public-site-builder` and `gps-ai-member-hub-builder` for GPS-AI sites, the briefing builders and others) and never plans or builds a page on its own.

Copy the `:root` token block into every page first. Don't start from scratch or invent values. Every GPS-AI page is shared by link and viewed on phones, tablets and desktops, so the responsive block is required on every build, and pages without it fail brand QA.

## SECTION 1 - WHEN TO USE

Load when writing CSS or HTML for any GPS-AI page (landing page, one-pager, tool, diagnostic, briefing), answering a question about GPS-AI fonts, colours, spacing or layout, or reviewing a GPS-AI page for design consistency. Use this skill rather than `frontend-design` for anything GPS-AI branded.

Contact details, the `CONTACT` object, the email chooser and its CSS (Reference 02: `data-action="email"` buttons), Andrew's blocks and call-to-action wording come from `gps-ai-contact-and-cta-standards`. Brand voice and the final check come from `gps-ai-brand-qa`.

## SECTION 2 - MASTER CSS TOKEN BLOCK

Copy this :root block verbatim into every GPS-AI HTML page.
Never hardcode hex values, px sizes, or spacing in component CSS.

```css
:root {
  /* ── BRAND COLOURS ────────────────────────────────────────── */
  --navy:       #1F3864;   /* Primary - headers, dark sections    */
  --teal:       #007C8A;   /* Secondary - CTAs, links, accents    */
  --amber:      #F5A623;   /* Accent - amber text on --navy only  */

  /* ── SUPPORT COLOURS ──────────────────────────────────────── */
  --navy-lt:    #EAF0F8;   /* Light navy - callout backgrounds    */
  --light:      #F4F6F9;   /* Page / card backgrounds             */
  --body:       #2D3748;   /* All body text                       */
  --muted:      #64748B;   /* Secondary / caption text            */
  --rule:       #DDE3EC;   /* Borders and dividers only           */
  --white:      #FFFFFF;

  /* ── TYPOGRAPHY ───────────────────────────────────────────── */
  --font-primary:  'Barlow', sans-serif;   /* ONLY GPS-AI font   */
  --font-mono:     'JetBrains Mono', monospace;  /* Code only    */

  /* ── TYPE SCALE - DESKTOP ─────────────────────────────────── */
  --fs-display:  36px;
  --fs-h1:       28px;
  --fs-h2:       22px;
  --fs-h3:       18px;
  --fs-h4:       15px;
  --fs-body-lg:  15px;
  --fs-body:     14px;    /* ★ Default - all body/narrative copy  */
  --fs-body-sm:  13px;
  --fs-caption:  12px;
  --fs-label:    10px;    /* UPPERCASE + letter-spacing always    */
  --fs-micro:    8.5px;   /* Pills, tags - decorative only        */

  /*
   * MINIMUM BODY TEXT RULE:
   * --fs-body (14px) is the absolute minimum for narrative text.
   * --fs-micro and --fs-label are decorative - must always be
   * UPPERCASE with letter-spacing to maintain legibility.
   * On mobile body text must INCREASE - see Sections 5 and 7.
  */

  /* ── LINE HEIGHTS ─────────────────────────────────────────── */
  --lh-tight:    1.15;
  --lh-heading:  1.25;
  --lh-body:     1.75;
  --lh-relaxed:  1.85;

  /* ── FONT WEIGHTS ─────────────────────────────────────────── */
  --fw-regular:  400;
  --fw-medium:   500;
  --fw-semibold: 600;
  --fw-bold:     700;
  --fw-heavy:    800;
  --fw-black:    900;

  /* ── SPACING - 8px BASE GRID ──────────────────────────────── */
  --space-1:   4px;
  --space-2:   8px;
  --space-3:   12px;
  --space-4:   16px;
  --space-5:   20px;
  --space-6:   24px;
  --space-8:   32px;
  --space-10:  40px;
  --space-12:  48px;
  --space-16:  64px;
  --space-20:  80px;

  /* ── BORDER RADIUS ────────────────────────────────────────── */
  --radius-sm:   2px;
  --radius-md:   4px;
  --radius-lg:   8px;
  --radius-pill: 20px;

  /* ── SHADOWS ──────────────────────────────────────────────── */
  --shadow-sm:  0 2px 8px rgba(31,56,100,0.10);
  --shadow-md:  0 4px 20px rgba(31,56,100,0.14);
  --shadow-lg:  0 8px 48px rgba(0,0,0,0.18);
}
```

## SECTION 3 - FONT LOADING

Copy verbatim into `<head>` BEFORE any CSS link tags.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,400;1,700&display=swap" rel="stylesheet">
```

Barlow is the only GPS-AI HTML font. Never substitute Inter, DM Sans, Roboto, Arial, or system fonts.

## SECTION 4 - COLOUR RULES

**This is the only GPS-AI contrast table.** `gps-ai-brand-qa` checks pages against it (E1) and keeps no copy of its own. A colour pair not listed here is worked out (WCAG 2.2 formula) and added here first, with its ratio, before any page or other skill uses it. Ratios recalculated 12 Nov 2026; pairs and the status set added 13 Nov 2026. Pass marks: 4.5:1 for text under 24px (under 19px if bold), 3:1 for larger text and for focus rings and other outlines.

### Pre-validated safe combinations

| Text            | Background  | Ratio  | WCAG   | Usage                         |
|-----------------|-------------|--------|--------|-------------------------------|
| --body #2D3748  | white       | 12.0:1 | ✅ AAA | All body copy on white        |
| --navy #1F3864  | white       | 11.6:1 | ✅ AAA | Headings on white             |
| --navy #1F3864  | --light     | 10.7:1 | ✅ AAA | Headings on light             |
| --navy #1F3864  | --navy-lt   | 10.1:1 | ✅ AAA | Headings, numbers and buttons in callouts |
| --teal #007C8A  | white       | 4.9:1  | ✅ AA  | Links, labels on white        |
| --teal #007C8A  | --light     | 4.6:1  | ✅ AA  | Links, labels on light (only just: keep teal text off anything paler or tinted) |
| white           | --navy      | 11.6:1 | ✅ AAA | Text on navy sections         |
| white           | --teal      | 4.9:1  | ✅ AA  | Buttons and text on teal (solid white only) |
| --navy #1F3864  | --amber     | 5.7:1  | ✅ AA  | Primary buttons, amber pills and avatars |
| --amber #F5A623 | --navy      | 5.7:1  | ✅ AA  | Labels/accents on navy        |
| --body #2D3748  | --light     | 11.1:1 | ✅ AAA | Body text on light bg         |
| --body #2D3748  | --navy-lt   | 10.5:1 | ✅ AAA | Body text in callouts         |
| --muted #64748B | white       | 4.8:1  | ✅ AA  | Secondary text on white       |
| white at 0.82 or more | --navy | 8.4:1 or more | ✅ AAA | Softer text on navy (see below) |
| #B91C1C (error text) | white      | 6.5:1  | ✅ AA  | Form errors (`.f-error`)      |
| #B91C1C (error text) | --light    | 6.0:1  | ✅ AA  | Form errors on light cards    |
| #B91C1C (error text) | --danger-bg #FDECEA | 5.7:1 | ✅ AA | Text in an error or danger panel |
| #C0392B (danger red) | white      | 5.4:1  | ✅ AA  | Risk headings and labels (slides, documents) |
| #C0392B (danger red) | --light    | 5.0:1  | ✅ AA  | Risk labels on light cards    |
| #C0392B (danger red) | --danger-bg #FDECEA | 4.8:1 | ✅ AA | Card titles on pale red risk cards (slides) |
| white           | #C0392B (danger red) | 5.4:1 | ✅ AA | Text on danger banners |
| --teal #007C8A  | #E6F2F3 (pale teal) | 4.3:1 | ✅ AA large only | 24px / 18pt or larger (19px / 14pt bold) only: the intro slide's card labels |
| #C8D8F0 (pale blue) | --navy     | 8.0:1  | ✅ AAA | Word cover title              |
| #D9E2F0 (pale blue) | --navy     | 8.9:1  | ✅ AAA | Pale text on navy (Word)      |
| #AABBCC (grey blue) | --navy     | 5.9:1  | ✅ AA  | Word cover author line        |
| #8FB4D8 (mid blue)  | --navy     | 5.4:1  | ✅ AA  | Word cover subtitle and date (replaces #7A9DC0, 4.1:1) |
| --navy #1F3864  | #FFF8ED (amber-light) | 11.0:1 | ✅ AAA | Labels and headings in amber callouts |
| --body #2D3748  | #FFF8ED (amber-light) | 11.4:1 | ✅ AAA | Text in amber callouts        |
| --teal #007C8A  | #FFF8ED (amber-light) | 4.7:1  | ✅ AA  | Links in amber callouts (only just) |
| --muted #64748B | #FFF8ED (amber-light) | 4.5:1  | ✅ AA  | Only just: prefer body text in amber callouts |

### Status colours (the one GPS-AI set)

Status text (risk ratings, pass or fail, red / amber / green labels) uses these three in every format: web pages, Word, Excel and slides (bare hex in code). Each passes on white and on every GPS-AI light fill, including navy-light banded rows, and carries white text when used as a cell or badge fill. Always pair the colour with a word (High, Medium, Low; Pass, Fail) so the meaning never rests on colour alone. Set by Andrew, 13 Nov 2026.

| Status | Hex | On white | On --light | On --navy-lt | On #FFF8ED | White text on it |
|---|---|---|---|---|---|---|
| Good (green, low risk, pass) | #047857 | 5.5:1 | 5.1:1 | 4.8:1 | 5.2:1 | 5.5:1 |
| Caution (amber, medium) | #92400E | 7.1:1 | 6.6:1 | 6.2:1 | 6.7:1 | 7.1:1 |
| Problem (red, high risk, fail) | #B91C1C | 6.5:1 | 6.0:1 | 5.6:1 | 6.1:1 | 6.5:1 |

Bright status colours fail as text: `#059669` 3.8:1, `#D97706` 3.2:1, `#27AE60` and `#E67E22` 2.9:1 on white. Danger red `#C0392B` stays the slide colour for risk content (table above); `#B91C1C` is the status red.

### Role and sector colours (white text on them)

Each briefing page has its own accent colour (role pages: `--role`, from `gps-ai-role-briefing-builder` `references/role-registry.md`; sector pages: `--sector`, from `gps-ai-sector-briefing-builder` `assets/sector-registry.json`). On role pages the hero and call-to-action box fade from navy into it; on sector pages the hero and transformation block fade into it and the regulatory banner and call-to-action box are filled with it; step circles are filled with it too. So it must carry solid white text at 4.5:1 or more (see the gradient rule below). A pale white tint on the accent (cards at 0.07 to 0.12, such as role next-step cards and sector transformation markers) lowers white text by about a sixth, so an accent behind such cards needs about 5.5:1: `#007C8A`, `#1A7A4A`, `#0E7490`, `#047857` and `#1E8449` fall short there (about 3.8 to 4.5:1, depending on the tint), so give those pages navy-tinted cards or a deeper accent. Worked out 13 Nov 2026; add a new accent here, with its ratio, before any page uses it.

| Accent | Used for | White text on it | Result |
|---|---|---|---|
| #006064 | Role: IT Manager (the canonical) | 7.3:1 | ✅ AAA |
| #007C8A | Role: CEO (GPS-AI teal) | 4.9:1 | ✅ AA |
| #1A7A4A | Role: COO | 5.3:1 | ✅ AA |
| #9B1C1C | Role: Sales Director | 8.2:1 | ✅ AAA |
| #1b5e20 | Role: Finance Director | 7.9:1 | ✅ AAA |
| #bf360c | Role: WHS Manager | 5.6:1 | ✅ AA |
| #6B21A8 | Role: Marketing Director | 8.7:1 | ✅ AAA |
| #01579b | Role: Admin Director | 7.4:1 | ✅ AAA |
| #880e4f | Role: Customer Service Manager | 9.4:1 | ✅ AAA |
| #3730a3 | Role: Project Manager | 9.9:1 | ✅ AAA |
| #047857 | Role: Business Development Manager | 5.5:1 | ✅ AA |
| #6d28d9 | Role: L&D Manager | 7.1:1 | ✅ AAA |
| #4a0e0e | Role: Board Chair | 15.4:1 | ✅ AAA |
| #0E7490 or #37474f | Role: Operations Manager (not yet settled) | 5.4:1 or 9.6:1 | ✅ AA either way |
| #2C5F8A | Sector: Legal | 6.8:1 | ✅ AA |
| #1A5276 | Sector: Accounting | 8.4:1 | ✅ AAA |
| #0E6655 | Sector: Healthcare | 6.9:1 | ✅ AA |
| #784212 | Sector: Construction | 8.1:1 | ✅ AAA |
| #6C3483 | Sector: Aged Care | 8.5:1 | ✅ AAA |
| #17202A | Sector: Manufacturing | 16.5:1 | ✅ AAA |
| #1B4F72 | Sector: Education / RTO | 8.7:1 | ✅ AAA |
| #2E4053 | Sector: Government | 10.6:1 | ✅ AAA |
| #1E8449 | Sector: Not-for-Profit | 4.7:1 | ✅ AA (only just; not behind tinted cards) |
| #1A237E | Sector: Technology | 13.2:1 | ✅ AAA |
| #4A235A | Sector: Resources / Mining | 12.5:1 | ✅ AAA |
| #196F3D | Sector: Agriculture | 6.2:1 | ✅ AA |
| #922B21 | Sector: Retail | 8.1:1 | ✅ AAA |
| #e65100 | Roles: People Director and Legal Counsel | 3.8:1 | ❌ NEVER - re-hue before the page is next built |
| #ef6c00 | Role: People Director (mid-tone; suggested once as a re-hue) | 3.1:1 | ❌ NEVER as an accent |

### Forbidden - never use

| Text    | Background | Ratio  | Rule                                  |
|---------|------------|--------|---------------------------------------|
| --amber | white      | 2.0:1  | ❌ NEVER - fails at every size        |
| --amber | --light    | 1.9:1  | ❌ NEVER - fails at every size        |
| --amber | --navy-lt  | 1.8:1  | ❌ NEVER - fails at every size        |
| --amber | #FFF8ED (amber-light) | 1.9:1 | ❌ NEVER - fails at every size |
| --amber | --teal     | 2.4:1  | ❌ NEVER - fails at every size, even large or bold |
| --amber | a role or sector colour, or a gradient from navy into one | 1.9 to 3.6:1 on most accents (3.6:1 on `#006064`, 3.3:1 on `#2C5F8A`) | ❌ NEVER for text: solid white there (gradient rule) |
| --teal  | --navy     | 2.35:1 | ❌ NEVER - fails at every size        |
| --navy  | --teal     | 2.35:1 | ❌ NEVER - fails at every size        |
| --teal  | --navy-lt  | 4.3:1  | ❌ NEVER for text under 24px (under 19px if bold): fails AA |
| --muted | --light    | 4.4:1  | ❌ NEVER for text under 24px (under 19px if bold): fails AA |
| --muted | --navy-lt  | 4.2:1  | ❌ NEVER for text under 24px (under 19px if bold): fails AA |
| --muted | --navy     | 2.4:1  | ❌ NEVER - fails at every size        |
| white icon | --danger-bg (presentations only) | under 1.5:1 | ❌ NEVER - invisible |
| white below 0.82 | --navy | under 8.4:1 (0.45 is 3.7:1) | ❌ NEVER for text |
| white below 1.0  | --teal | under 4.9:1 (0.88 is 4.2:1) | ❌ NEVER for text: solid white only on teal |
| white below 1.0  | a role, sector or teal colour, or a gradient from navy into one | depends on the colour (0.7 is 4.46:1 on `#006064`, just short; 2.6:1 on `#e65100`) | ❌ NEVER for text: solid white only on these |

**Amber rule:** amber text is permitted on `--navy` only. Amber as a fill (buttons, pills, avatars) carries `--navy` text. Never amber text on white, `--light`, `--navy-lt` or `--teal`, nor on a role or sector colour or a gradient from navy into one (labels there are solid white: the gradient rule; Andrew, 13 Nov 2026).

**See-through white rule:** softer white text on navy uses at least `rgba(255,255,255,0.82)`; on teal, text is solid white, because full white already only reaches 4.9:1 there. See-through white is fine for borders, dividers and background tints, which are not text.

**Gradient rule:** text on a role, sector or teal colour, or on a gradient that runs from navy into one (the briefing pages' hero, call-to-action box, transformation block and regulatory banner), is solid white, never see-through and never amber (labels and headings included), and that colour must reach 4.5:1 with white (the role and sector table above). See-through white text is for plain navy only. Set by Andrew, 13 Nov 2026.

**Teal rule:** teal text goes on white or `--light` only, never on `--navy` or `--navy-lt`. On navy cards, use amber or white for titles.

**States keep the contrast too.** Hover, tap and focus states must stay within this table: never fade a button or tab with `opacity` (the amber button at 0.82 is 3.8:1; white text at 0.85 on teal is 4.0:1). Use an outline, a solid tint or a colour change instead (`references/responsive.md` 7.10).

**Print:** printers usually drop background colours, so the insight band, teal CTA section, ALIGN / PROVE / SCALE footer, About card, pull quote, Reference 04's dark cards and Block B's navy "AC" circle print black on white (`references/responsive.md` 7.12).

## SECTION 5 - TYPE SCALE RULES

### Desktop (>768px)
```
Display / Hero H1  36px  weight 900  UPPERCASE  letter-spacing: 1px
Page H1            28px  weight 900
Section H2         22px  weight 800
Sub-heading H3     18px  weight 900
Card heading H4    15px  weight 800
Body large         15px  weight 400 to 500  line-height: 1.8
Body default       14px  weight 400 to 500  line-height: 1.75  ← MINIMUM
Body small         13px  weight 400 to 500  line-height: 1.7
Italic quote       15px  italic  weight 400  line-height: 1.85
Caption            12px  weight 500
Section label      10px  weight 800  UPPERCASE  letter-spacing: 2.5px
Pills / tags       8.5px weight 700  UPPERCASE  (10px, --fs-label, where a pill names something the reader needs, as on the About card)
```

### Mobile (≤480px) - body text scales UP
```
Hero H1            24px   (headings reduce)
Hero body          15px   (UP from 14px)
Body default       14px   (hold - never go below)
Body small         14px   (UP from 13px)
RULE: On mobile, narrative text INCREASES 1 to 2px. Headings reduce. 14px floor.
```

## SECTION 6 - SPACING RULES

- Use ONLY values from the --space-N token set
- Never use arbitrary values (7px, 11px, 15px, etc.)
- Section horizontal padding: --space-10 (40px) desktop / --space-6 (24px) mobile
- Section vertical padding: --space-12 (48px) desktop / --space-6 (24px) mobile
- Card inner padding: --space-6 (24px) desktop / --space-4 (16px) mobile

## SECTION 7 - RESPONSIVE AND PRINT RULES (MANDATORY)

Body text scales up on mobile and headings scale down, with a 14px floor at every size. Grids collapse to one column on phones, call-to-action buttons stack full width, modals become bottom sheets (the email chooser does this in its own CSS), and every page has touch and print styles. The code for each rule is in `references/responsive.md` under the same numbers (7.2 container, 7.3 typography, 7.4 spacing, 7.5 grids, 7.6 touch targets, 7.7 overflow, 7.8 email display, 7.9 bottom-sheet modals, 7.10 touch states, 7.11 small headers, 7.12 print), with the master responsive block in Section 12 of that file.

**Andrew's blocks.** The blocks from `gps-ai-contact-and-cta-standards` Reference 04 (`.w-andrew`, `.r-andrew`, `.assess-contact`, `.about-full`) already wrap on phones in their own CSS; they need only the print rules in 7.12, which keep their dark cards readable on paper. The `.andrew-*` rules in the master block are for the role and sector briefing pages' own Andrew block (`.andrew-block`, from those builders' master pages), not for Reference 04.

### 7.1 Breakpoints

```css
@media (max-width: 768px) { ... }   /* Tablet - iPads, large phones landscape */
@media (max-width: 480px) { ... }   /* Mobile - phones portrait               */
@media (hover: none) and (pointer: coarse) { ... }  /* Touch devices           */
@media print { ... }                /* Print - always include                */
```

### 7.13 Mandatory per-page checklist

The items below MUST be present in every GPS-AI HTML page. They are also
in Section 9 (pre-build checklist) and enforced by gps-ai-brand-qa.

```
□ html { overflow-x: clip } and body { overflow-x: clip }  (clip, never hidden: see Section 9 note)
□ img/video/iframe: max-width: 100%; height: auto
□ @media (max-width: 768px) block - at minimum: section padding, grids, nav
□ @media (max-width: 480px) block - body font-size: 15px, all grids → 1 col
□ @media (hover: none) and (pointer: coarse) - touch active states
□ @media print - content visible, interactive chrome hidden
□ Print-only elements (print header/footer) default to display:none OUTSIDE @media print
□ Fixed-width columns/cells sized to fit their longest label without mid-word breaks
□ All buttons/links: min-height: 44px (48px preferred for primary CTA)
□ CTA buttons: flex-direction: column on mobile (full width)
□ Footer: flex-direction: column on mobile
□ Modal: bottom-sheet pattern on mobile
□ Email addresses: word-break: break-all on mobile
□ Header tag: hidden on ≤480px if it would overflow
□ Copy the master block in `references/responsive.md` Section 12 and customise it - do not write from scratch
```

## SECTION 8 - COMPONENTS

Copy-paste patterns are in `references/components.md`: base reset, section label, buttons, receive cards, insight band, teal discovery CTA, final CTA row, ALIGN / PROVE / SCALE footer, About Andrew card, accessibility styles, pull quote and the lead magnet form gate (page side only; its function is built by `netlify-diagnostic-app-builder`). The email chooser is not held here: use `gps-ai-contact-and-cta-standards` Reference 02.

**Interactive framework pages** (FFWA and other framework kits) are built by `gps-ai-framework-kit-builder` from its engine template (`engine/page_template.html` inside that skill, moved there from the laptop on 19 Dec 2026), which follows this system. Four rules learned building them (P26-050, Nov 2026) apply to any GPS-AI page with JavaScript:
- Quote characters inside JavaScript strings are written as `\x27` and `\x22` escapes, never curly characters.
- Text a page generates for a PDF or the Copy button goes through a `clean()` step that turns curly quotes, long dashes and the ellipsis character into plain ones and keeps line breaks.
- PDF and Copy of the user's own input: jsPDF from cdnjs; on a claude.ai artifact, save through the downloads capability (declared before publishing), with a normal download as the fallback elsewhere.
- Check new class names against the components here before using them: a badge class `num` broke the guide cards (renamed `seqn`).

**Trust line under forms (single owner).** This skill owns the one line shown under every GPS-AI capture form. The exact wording is in `references/components.md` 8.13 (class `privacy-note`): "Handled in accordance with the Australian Privacy Act 1988 and the Spam Act 2003. No spam. Unsubscribe any time." Other skills point here and never copy or reword it.

## SECTION 9 - PRE-BUILD CHECKLIST

Before writing any component CSS, confirm ALL of the following:

**Brand tokens & fonts**
- [ ] :root token block copied verbatim from Section 2
- [ ] Barlow Google Fonts preconnect + link in `<head>`
- [ ] GA4 script block in `<head>` (Measurement ID: `G-M5GSBDZSF5`) - after fonts, before CSS
- [ ] Clarity script block in `<head>` (Project ID: `wzp681748c`) - after GA4, before CSS
- [ ] netlify.toml CSP includes all GA4 and Clarity domains (Section 13)
- [ ] `CONTACT` object and email chooser from `gps-ai-contact-and-cta-standards` (no phone number)

**Layout & container**
- [ ] `.page` uses `width: 100%; max-width: 900px` (never fixed width)
- [ ] `html` and `body` both have `overflow-x: clip`
- [ ] `img, video, iframe` have `max-width: 100%; height: auto`

**Responsive - MANDATORY for every page**
- [ ] Master responsive block (`references/responsive.md` Section 12) copied and customised
- [ ] `@media (max-width: 768px)` block present: section padding, grids, header, nav
- [ ] `@media (max-width: 480px)` block present: `body { font-size: 15px }`, all grids → 1 col
- [ ] `@media (hover: none) and (pointer: coarse)` block present: touch active states
- [ ] `@media print` block present: interactive chrome hidden, all content visible
- [ ] Dark sections and Block B's navy "AC" circle print black on white (the master block's print rules); tap states use no `opacity` fade
- [ ] Any print-only element (print header/footer) defaults to `display: none` OUTSIDE `@media print` (anti-pattern 9)
- [ ] CTA buttons: `flex-direction: column; align-items: stretch` on mobile
- [ ] Footer: `flex-direction: column` on mobile
- [ ] Modal: bottom-sheet pattern on mobile (align-items: flex-end, full-width, top-radius only)
- [ ] Email addresses: `word-break: break-all` on mobile
- [ ] `.header-tag` or equivalent: hidden on ≤480px if overflow risk exists

**Touch targets**
- [ ] All interactive elements will be ≥44px tall
- [ ] Primary CTA: min-height 48px or larger

**Colour & accessibility**
- [ ] Every text and background pair is in the Section 4 safe table (amber text on navy only; no teal text on navy or `--navy-lt`; see-through white text at 0.82 or more on plain navy; solid white on teal, on a role or sector colour, and on a gradient from navy into one)
- [ ] No hardcoded hex values in component CSS (all use var(--token))
- [ ] No arbitrary spacing values (all use var(--space-N))
- [ ] Focus styles defined: the navy ring with a white band from `references/components.md` 8.11 (shows on every GPS-AI background)

**Text & content**
- [ ] Mobile body text will INCREASE from desktop values (14px floor, bump to 15px on mobile)
- [ ] `word-break: break-word` applied globally on mobile (`* { word-break: break-word }`)
- [ ] Any fixed-width table column or pill sized to fit its longest label at a natural break point - never so narrow that the global `word-break: break-word` rule forces a mid-word split (anti-pattern 10)
- [ ] Hero headline uses `clamp()` or explicit mobile size reduction

**Contact & CTAs**
- [ ] No bare mailto: links: every email link is a `data-action="email"` button (contact skill Reference 02); `openEmail({ subject, body })` only for a subject worked out in code
- [ ] All CTA buttons have descriptive aria-label attributes
- [ ] Calendly link correct: `https://calendly.com/growth-and-profit/gps-ai-discovery-session`

**Patterns**
- [ ] `html { scroll-behavior: smooth }` present
- [ ] Any decorative ::before/::after behind text: z-index explicit OR use left-border design
- [ ] Pull quote uses the left-border pattern (`references/components.md` 8.12)
- [ ] Form gates show success immediately after validation - not after network response

**Why clip, not hidden.** `overflow-x: hidden` stops the sideways wobble on phones but turns the page into a scroll container, which breaks a sticky (stay-at-the-top) navigation bar. `overflow-x: clip` stops the same wobble without that side effect. Do not change it back to `hidden`.

**Post-build**
- [ ] After build: run gps-ai-brand-qa Mode 1 audit
- [ ] Test at 375px viewport width (iPhone SE) - minimum mobile test
- [ ] Test at 768px viewport width (tablet) - minimum tablet test
- [ ] Framework kit pages: run the engine's `test_page.py` (1280, 900, 768, 390 and 375 px; page errors, PDF download, clean Copy and PDF text)

## SECTION 10 - DEPRECATED VALUES (replace if found)

```
Variable names:
  --primary  →  --navy
  --accent   →  --teal
  --text     →  --body
  --bg       →  --light
  --border   →  --rule

Fonts:
  DM Sans / Inter / Roboto / Arial  →  Barlow

Layout patterns:
  width: 900px                      →  width: 100%; max-width: 900px
  href="mailto:..."                 →  data-action="email" button (contact skill Reference 02)
  Older chooser (#email-overlay, .email-opt,
    onclick="openEmail(address, subject)") →  Reference 02 script and data-action="email"
                                       buttons at the page's next edit (not on a GPS-AI
                                       site template: keep the template's own chooser)
  .email-btn                        →  .inline-email-btn (contact skill Reference 02)
  font-size < 14px (body text)      →  minimum 14px for body copy
  Amber text on light/white/navy-lt/teal → amber text on navy only
  Teal text on navy or navy-lt      →  amber or white on navy; teal on white or --light only
  rgba(255,255,255,<0.82) text on navy →  0.82 or more
  See-through white text on teal    →  solid white
  See-through white text on a role or sector colour, or a gradient into one →  solid white
  outline: 3px solid var(--amber) (focus) → navy ring with white band (components 8.11)

Mobile anti-patterns (replace on sight):
  Missing overflow-x: clip          →  add to both html and body
  overflow-x: hidden                →  change to overflow-x: clip
  body font-size stays same on mobile → add body { font-size: 15px } in 480px block
  body-sm stays 13px on mobile      →  bump to 14px in 480px block
  Fixed-px button heights           →  use min-height: 44px minimum
  Buttons: flex-direction not set on mobile → add flex-direction: column for CTAs
  Email address without word-break  →  add word-break: break-all on mobile
  Modal centred on mobile           →  bottom-sheet: align-items: flex-end
  Grids not collapsing on mobile    →  explicit grid-template-columns: 1fr in 480px block
  No @media print block             →  add print styles (`references/responsive.md`)
  No touch active states            →  add @media (hover: none) block (`references/responsive.md`)
  header-tag visible and overflowing → display: none in 480px block
  Print-only element with no default display:none → hide by default outside @media print (`references/responsive.md`)
```

## SECTION 11 - ANTI-PATTERNS

Each of these broke a deployed GPS-AI page; the stories and the safe alternatives are in `references/anti-patterns.md`. Read it before relaxing any rule here.

1. Decorative `::before`/`::after` behind text with no explicit z-index (use a left-border design)
2. Amber text on white, `--light`, `--navy-lt` or `--teal` (amber text on navy only)
3. Form success that waits for the network (show success at once; calls run in the background)
4. Inline styles for token values
5. `overflow-x: clip` missing on `html` or `body` (or `hidden` used instead of `clip`)
6. Grids with no explicit one-column rule on phones
7. Call-to-action buttons that stay side by side on phones
8. Body-small text left at 13px on phones
9. Print-only elements with no `display: none` outside `@media print`
10. Fixed-width cells too narrow for their longest label, so words split mid-word

## SECTION 12 - MASTER RESPONSIVE CSS BLOCK (MANDATORY)

Copy the master block from `references/responsive.md` Section 12 into every page, at the end of the `<style>` block, and customise only the class names (12.1). Simple pages may start from the minimum block (12.2) and grow toward the full one. Breakpoints, typography, touch and print rules in it are fixed.

## SECTION 13 - ANALYTICS STANDARD

Every GPS-AI HTML page deployed on Netlify **must** include both GA4 and Microsoft
Clarity. This is non-negotiable. Omitting either is a silent failure - the page
looks and functions correctly but no behavioural data is captured. There is no
error or warning.

On a GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates), the template stamps this block in from the facts file (`analytics.ga4Id`, `analytics.clarityId` in `site.json`, or the hub's `programme.json`). A site may use its own GA4 property (ask Andrew which); the IDs below are the default for every other GPS-AI page. `gps-ai-website-integrations` sets those IDs and the matching security headers, and the site is published with `gps-ai-website-publish-and-verify`; do not paste the block into those pages by hand.

### GPS-AI Analytics IDs (permanent constants - do not change)

| Service | ID | Dashboard |
|---|---|---|
| Google Analytics 4 | `G-M5GSBDZSF5` | analytics.google.com |
| Microsoft Clarity | `wzp681748c` | clarity.microsoft.com |

The script blocks use these IDs as literal strings, because they run before any
page script defines constants.

### Canonical Analytics `<head>` Block

Copy verbatim into every GPS-AI HTML page. Position: **after font preconnects,
before `<style>` tags.** Never place after CSS - analytics must load early.

```html
<!-- Google Analytics 4 - GPS-AI Measurement ID: G-M5GSBDZSF5 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M5GSBDZSF5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-M5GSBDZSF5');
</script>

<!-- Microsoft Clarity - GPS-AI Project ID: wzp681748c -->
<script type="text/javascript">
  (function(c,l,a,r,i,t,y){
    c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
    t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
    y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
  })(window, document, "clarity", "script", "wzp681748c");
</script>
```

### What each tool provides

| Tool | What it measures | Why it matters for GPS-AI |
|---|---|---|
| **GA4** | Traffic sources, page views, sessions, conversions, UTM attribution | Proves which channels drive diagnostic completions; connects to Mailchimp UTM data |
| **Clarity** | Session recordings, heatmaps, scroll depth, rage clicks, dead clicks | Shows exactly how visitors interact with diagnostic forms and lead magnet gates; diagnoses drop-off |

### Required netlify.toml CSP Additions

The Netlify Content Security Policy must include these domains or both tools
will be silently blocked. Add to every GPS-AI `netlify.toml`:

**`script-src`** additions:
```
https://www.googletagmanager.com
https://www.google-analytics.com
https://www.clarity.ms
```

**`connect-src`** additions:
```
https://www.google-analytics.com
https://analytics.google.com
https://region1.google-analytics.com
https://www.clarity.ms
https://c.bing.com
```

**`img-src`** additions:
```
https://www.google-analytics.com
https://www.clarity.ms
```

Note: `api.mailchimp.com` remains absent from `connect-src` - Mailchimp calls
are server-side (Netlify Function) and must never appear in client-side CSP.

### `<head>` order for GPS-AI pages

1. `meta charset`, `meta viewport`, `<title>Page Title - GPS-AI</title>`
2. The Barlow font links (Section 3)
3. The analytics block above (GA4, then Clarity)
4. The page `<style>`: tokens first, components, then the responsive block last

### Verification After Deploy

**GA4 (immediate):**
1. Open the deployed page in a browser
2. Go to analytics.google.com → property → Reports → Real-Time
3. You should see 1 active user within 30 seconds
4. If nothing appears after 60 seconds: check CSP in netlify.toml

**Clarity (delayed - 2 hour processing lag):**
1. Open the deployed page and interact with it
2. Go to clarity.microsoft.com → GPS-AI project
3. Session recordings appear in the dashboard within 2 hours
4. If no data after 24 hours: check CSP in netlify.toml and confirm script block is present

## Reference files

| File | Read when |
|---|---|
| `references/responsive.md` | Writing responsive, touch or print CSS; it holds the master responsive block |
| `references/components.md` | Building with any of the standard components |
| `references/anti-patterns.md` | A page renders wrongly, or before relaxing a rule |

## Skill record
- Version: 2.9 (19 December 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: one independent review across the leftovers round, 13 Nov 2026 (website skills set, Stage 4 loose ends, part L)
- Full history: Notion > Skills Register > gps-ai-html-design-system
- Recent changes (last 3):
  - 2.9 (19 Dec 2026): Section 8 points to the framework kit engine template inside gps-ai-framework-kit-builder (`engine/`), no longer the laptop folder (skills portfolio review)
  - 2.8 (21 Nov 2026): Section 8 points interactive framework pages to gps-ai-framework-kit-builder and its engine template, with four rules for pages with JavaScript (quote escapes, the clean() step for PDF and Copy text, the PDF and Copy pattern, class-name clashes); post-build checklist line for the engine's tests (P26-050)
  - 2.7 (13 Nov 2026): leftovers round: gradient rule (Andrew, 13 Nov 2026): text on a role, sector or teal colour, or on a gradient from navy into one, is solid white, never see-through and never amber (labels included), and that colour must reach 4.5:1 with white (about 5.5:1 behind pale tinted cards); the amber rule says the same; Section 4 gains the role and sector colours with white text on each (orange `#e65100` 3.8:1 and `#ef6c00` 3.1:1 never), forbidden rows for see-through white and amber text on these colours, a pre-build checklist line and an anti-pattern line