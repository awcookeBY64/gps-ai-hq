# Responsive Patterns and Master Responsive Block
## gps-ai-html-design-system - references/responsive.md

Read when writing the responsive, touch and print CSS for any GPS-AI page.
The rules themselves are in SKILL.md Section 7; this file holds the code.

Contents
- Section 7 (7.2 to 7.12) - Responsive patterns (containers, typography, spacing, grids, touch targets, overflow, email display, bottom-sheet modals, touch states, small headers, print)
- Section 12 - Master responsive CSS block, how to customise it (12.1), and the minimum block for simple pages (12.2)

**The email chooser brings its own CSS** (`gps-ai-contact-and-cta-standards`
Reference 02: `.em-modal`, `.em-box`, `.em-opt`, `.em-close`, `.em-cancel`,
`.em-toast`), including 48px options, the bottom sheet on phones and its print
rule. Do not restyle it here. This file adds only two chooser rules: options
stop looking hovered after a tap on touch screens (7.10), and print hides the
chooser as a safety net (7.12). Pages with the older chooser (`#email-overlay`,
`.email-opt`) keep their own CSS until their next edit moves them to the
current chooser; `gps-ai-brand-qa` warns about them. On a GPS-AI site template,
keep the template's own chooser instead.

## SECTION 7 - Responsive patterns (7.2 to 7.12)

### 7.2 Container - always fluid

```css
/* ✅ CORRECT - fluid, caps at max-width */
.page { width: 100%; max-width: 900px; margin: 0 auto; }

/* ❌ WRONG - breaks on any viewport narrower than 900px */
.page { width: 900px; }
```

### 7.3 Typography scaling - GPS-AI rule

Body text scales UP on mobile. Headings scale DOWN. Floor is 14px always.

| Element         | Desktop  | Tablet   | Mobile   |
|-----------------|----------|----------|----------|
| Hero H1         | clamp()  | 28 to 34px  | 24 to 26px  |
| Section H2      | 22px     | 20 to 22px  | 20px     |
| Body large      | 15px     | 15px     | 15px ↑   |
| Body default    | 14px     | 14px     | 14px ↑   |
| Body small      | 13px     | 13px     | 14px ↑   |
| Caption         | 12px     | 12px     | 12px     |
| Section label   | 10px     | 10px     | 9.5px    |
| Hero title      | clamp()  | clamp()  | 26px min |

Rule: `body { font-size: 15px }` inside `@media (max-width: 480px)`.
Narrative text classes (`body-sm`, `swot-item-text`, `acc-body` etc.) bump to 14px.

### 7.4 Spacing - section padding reductions

| Context          | Desktop token     | Tablet token      | Mobile token      |
|------------------|-------------------|-------------------|-------------------|
| Section H pad    | --space-10 (40px) | --space-6 (24px)  | --space-4 (16px)  |
| Section V pad    | --space-12 (48px) | --space-10 (40px) | --space-8 (32px)  |
| Card inner pad   | --space-6 (24px)  | --space-5 (20px)  | --space-4 or 5    |
| Site header pad  | --space-10        | --space-6         | --space-4         |

### 7.5 Grid collapse rules

All `auto-fit` grids must collapse safely. Explicitly enforce single-column on mobile:

| Component          | Desktop          | Tablet        | Mobile       |
|--------------------|------------------|---------------|--------------|
| Stat grid (6-up)   | repeat(3, 1fr)   | repeat(2,1fr) | 1fr          |
| Card grids (3-up)  | repeat(3, 1fr)   | repeat(2,1fr) | 1fr          |
| Card grids (4-up)  | repeat(4, 1fr)   | repeat(2,1fr) | 1fr          |
| How-to-use steps   | repeat(4, 1fr)   | repeat(2,1fr) | 1fr          |
| SWOT tabs          | flex row         | flex row      | grid 2×2     |
| CTA buttons        | flex row         | flex row      | flex column  |
| Footer inner       | flex row         | flex column   | flex column  |
| Briefing pages' Andrew block (`.andrew-block`) | flex row | flex column | flex column |

### 7.6 Touch targets - minimum sizes

All tappable elements must meet WCAG 2.5.5 minimum target size.

```css
/* Apply to all interactive elements */
.btn, button, a[role="button"],
input[type="submit"], input[type="button"],
.swot-tab, .acc-btn { min-height: 44px; }

/* Primary CTA - prefer larger */
.btn-primary { min-height: 48px; }

/* The email chooser's options are 48px in its own CSS (Reference 02) */
```

### 7.7 Overflow and scroll prevention

```css
/* Required on every page - prevents horizontal scroll on mobile.
   Clip, never hidden: hidden breaks a sticky navigation bar. */
html { scroll-behavior: smooth; overflow-x: clip; }
body { overflow-x: clip; }
img, video, iframe, embed, object { max-width: 100%; height: auto; }

/* On mobile - prevent text overflow */
@media (max-width: 480px) { * { word-break: break-word; } }
```

### 7.8 Email address display on mobile

Long email addresses (`andrew.cooke@business-gps.com.au`) break layout on
narrow viewports if displayed inline. The email buttons in contact standards
Reference 04's blocks already wrap in their own CSS (`overflow-wrap: anywhere`).
The rules below are for the role and sector briefing pages' own Andrew block
(`.andrew-email-btn`):

```css
.andrew-email-btn {
  word-break: break-all;   /* Allow break mid-word for emails */
  width: 100%;             /* Full width on mobile */
  text-align: center;
}
@media (max-width: 480px) {
  .andrew-email-btn { min-height: 48px; display: flex; align-items: center; justify-content: center; }
}
```

### 7.9 Modal - bottom sheet on mobile

The email chooser already slides up from the bottom on phones in its own CSS
(Reference 02). Any other modal on a GPS-AI page does the same (native mobile
UX pattern). Do not centre it - it covers the keyboard.

```css
@media (max-width: 480px) {
  .modal-overlay { align-items: flex-end; }
  .modal {
    width: 100%; max-width: 100%;
    border-radius: var(--radius-lg) var(--radius-lg) 0 0;
    padding: var(--space-6) var(--space-5) var(--space-8);
  }
}
```

### 7.10 Touch device enhancements

```css
@media (hover: none) and (pointer: coarse) {
  /* Remove hover-only states that have no equivalent on touch */
  .swot-tab:hover   { border-color: var(--rule); color: var(--muted); }
  /* Email chooser: keep the keyboard focus style, drop the sticky hover */
  .em-opt:hover:not(:focus-visible):not(:active) { border-color: var(--rule); color: var(--navy); }

  /* Active tap feedback - visible state change on press. Never by fading
     (opacity): a faded button drops its text below AA (amber button at 0.82 is
     3.8:1). Use an outline, a solid tint or a colour change that stays in
     SKILL.md Section 4. */
  .swot-tab:active  { background: var(--light); color: var(--navy); }
  .acc-btn:active   { background: var(--light); }
  .btn-primary:active { box-shadow: inset 0 0 0 3px var(--navy); }
  .btn-secondary:active { border-color: var(--white); text-decoration: underline; text-underline-offset: 3px; }
  .em-opt:active    { background: var(--navy-lt); border-color: var(--teal); color: var(--navy); }
  .btn-outline-teal:hover:not(:active) { background: none; color: var(--teal); }
  .btn-outline-teal:active { background: var(--teal); color: var(--white); }
}
```

### 7.11 Header on very small screens

The header tag line (`Strategic Intelligence Briefing · June 2026`) is
long and will wrap or overflow on phones under 380px. Hide it on mobile:

```css
@media (max-width: 480px) { .header-tag { display: none; } }
```

### 7.12 Print media

Every GPS-AI HTML page must include print styles. Recipients may print
briefings, tools, or reports from desktop or mobile browsers.

```css
@media print {
  /* Hide interactive/navigational elements */
  .site-header, .hero-badge, .swot-tabs, .acc-arrow,
  .cta-btns, .em-modal, .em-toast, #email-overlay { display: none !important; }

  /* Show all content that tabs/accordions normally hide */
  .swot-panel  { display: block !important; }
  .acc-body    { display: block !important; }

  /* Reset to print-safe colours */
  body         { font-size: 11pt; color: #000; background: #fff; }
  .hero        { background: #fff; padding: 0; }
  .hero-title  { color: #000; }

  /* Print URLs after links */
  a[href]::after { content: " (" attr(href) ")"; font-size: 9pt; color: #666; }

  /* Andrew's dark cards (contact standards Reference 04): printers usually drop
     dark backgrounds, which would leave white text on white paper */
  .w-andrew, .about-full { background: #fff !important; border: 1px solid #999; }
  .about-full::after     { display: none; }
  .w-andrew-name, .w-andrew-cred, .w-andrew-email,
  .about-full-name, .about-full-title, .about-full-para { color: #000 !important; }
  .about-email-btn       { display: none !important; }
  /* Block B's "AC" initials are amber on a navy circle: amber prints at 2.0:1 on white */
  .r-andrew-avatar       { background: #fff !important; color: #000 !important; border: 1px solid #999; }

  /* Dark sections (components 8.5, 8.6, 8.8, 8.9, 8.12): same problem, and their amber
     and see-through white text would print near-invisible. Print them black on white. */
  .insight-band, .cta-section, .aps-section, .about-inner, .pull-quote {
    background: #fff !important; border-top: 1px solid #999; border-right: 1px solid #999; border-bottom: 1px solid #999; }
  .insight-band *, .cta-section *, .aps-section *, .about-inner *, .pull-quote * {
    color: #000 !important; }
  .about-inner::after    { display: none; }
}
```

**Print-only elements need a default hidden state OUTSIDE `@media print`.**
Any element that exists purely for the printed page - a print-only
header/footer, a print-only logo strip - must be given `display: none` (or
equivalent) in the page's normal CSS, with `@media print` overriding it
back to visible. If an element's only `display` rule lives inside
`@media print`, it renders on every normal screen view too, using
whatever unstyled default layout the browser gives it. See Anti-Pattern 9
in `references/anti-patterns.md` for a confirmed production case.

## SECTION 12 - Master responsive CSS block (mandatory)

Copy this block verbatim into every GPS-AI HTML page. Place it at the END of
your `<style>` block, AFTER all component CSS. Customise only the component
names in each rule to match your actual class names - the breakpoints,
typography rules, touch rules, and print rules are fixed GPS-AI standards.

This block is the production-tested implementation of the rules in SKILL.md Section 7.
Do NOT write responsive CSS from scratch - extend this block.

```css
/* ══════════════════════════════════════════════════════════════
   GPS-AI MASTER RESPONSIVE BLOCK - v2.1
   Mandatory on every GPS-AI HTML page.
   Place at end of <style>, after all component CSS.
   Customise class names only. Rules are GPS-AI brand standards.
   Source: gps-ai-html-design-system references/responsive.md Section 12
   ══════════════════════════════════════════════════════════════ */

/* ── TABLET (≤768px) ──────────────────────────────────────────── */
@media (max-width: 768px) {

  /* Section padding */
  .section         { padding: var(--space-10) var(--space-6); }
  .site-header     { padding: var(--space-3)  var(--space-6); }
  .hero            { padding: var(--space-10) var(--space-6) var(--space-8); }
  .site-footer     { padding: var(--space-8)  var(--space-6); }

  /* Header tag - shrink, don't hide yet */
  .header-tag      { font-size: 9px; letter-spacing: 1px; }

  /* Hero typography */
  .hero-title      { font-size: clamp(24px, 5vw, 34px); }
  .hero-subtitle   { font-size: var(--fs-body); }
  .hero-intro      { font-size: var(--fs-body); padding-left: var(--space-4); }

  /* Section headings */
  h2.section-title { font-size: 20px; }

  /* Grids - collapse to 2-column on tablet */
  .stat-grid,
  .next-steps-grid { grid-template-columns: repeat(2, 1fr); }

  /* How-to-use steps - 2-column */
  .how-steps       { grid-template-columns: 1fr 1fr; }

  /* SWOT tabs - equal-width, tap-friendly */
  .swot-tab        {
    font-size: var(--fs-body-sm);
    padding: var(--space-3) var(--space-4);
    flex: 1 1 auto;
    text-align: center;
    min-height: 44px;
    display: flex; align-items: center; justify-content: center;
  }

  /* SWOT panel content */
  .swot-panel-inner { padding: var(--space-6); }
  .swot-item-title  { font-size: var(--fs-body); }
  .swot-item-text   { font-size: var(--fs-body-sm); }

  /* Accordion */
  .acc-btn         { padding: var(--space-4) var(--space-5); min-height: 52px; }
  .acc-label       { font-size: var(--fs-body); }
  .acc-body        {
    padding: 0 var(--space-5) var(--space-4) calc(28px + var(--space-5) + var(--space-3));
    font-size: var(--fs-body-sm);
  }

  /* Briefing pages' Andrew block (role and sector briefing masters) - stack vertically.
     Contact standards Reference 04 blocks need no rules here. */
  .andrew-block    { flex-direction: column; gap: var(--space-4); padding: var(--space-6); }
  .andrew-avatar   { width: 56px; height: 56px; font-size: 20px; align-self: flex-start; }
  .andrew-bio      { font-size: var(--fs-body-sm); }
  .andrew-email-btn { min-height: 44px; width: 100%; }
  .andrew-links    { flex-direction: column; gap: var(--space-2); }

  /* CTA box */
  .cta-box         { padding: var(--space-8) var(--space-6); }
  .cta-heading     { font-size: var(--fs-h3); }
  .cta-body        { font-size: var(--fs-body); }
  .btn-primary,
  .btn-secondary   { padding: var(--space-4) var(--space-6); min-height: 48px; }

  /* Pull quote */
  .pull-quote      { padding: var(--space-4) var(--space-5); }
  .pull-quote p    { font-size: var(--fs-body); }

  /* Purpose/about grid - single column on tablet */
  .purpose-grid    { grid-template-columns: 1fr; gap: var(--space-6); }

  /* Footer */
  .footer-inner    { flex-direction: column; gap: var(--space-6); }
  .footer-sources  { max-width: 100%; }
}

/* ── MOBILE (≤480px) ──────────────────────────────────────────── */
@media (max-width: 480px) {

  /* Body text SCALES UP - GPS-AI mandatory rule */
  body             { font-size: 15px; }

  /* Narrative text classes bump to 14px minimum */
  .swot-item-text,
  .acc-body,
  .next-step-body,
  .andrew-bio,
  .stat-label,
  .pull-quote cite,
  .how-step-text,
  .hero-intro,
  .cta-body        { font-size: 14px; }

  /* Prevent text overflow */
  *                { word-break: break-word; }

  /* Section padding - tighter on mobile */
  .section         { padding: var(--space-8) var(--space-4); }
  .site-header     { padding: var(--space-3) var(--space-4); }
  .hero            { padding: var(--space-8) var(--space-4) var(--space-6); }
  .site-footer     { padding: var(--space-6) var(--space-4); }

  /* Header tag - hide on very small screens */
  .header-tag      { display: none; }

  /* Hero */
  .hero-title      { font-size: 26px; line-height: 1.18; }
  .hero-subtitle   { font-size: 14px; }
  .hero-badge      { font-size: 9px; letter-spacing: 1.5px; }

  /* Section headings */
  h2.section-title { font-size: 20px; }
  .section-label   { font-size: 9.5px; letter-spacing: 2px; }

  /* Grids - force single column on mobile */
  .stat-grid,
  .next-steps-grid,
  .how-steps,
  .purpose-grid    { grid-template-columns: 1fr; }

  /* Stat cards - horizontal layout (icon + num + label side by side) */
  .stat-card {
    flex-direction: row; align-items: center;
    gap: var(--space-4); flex-wrap: wrap;
    padding: var(--space-5) var(--space-4);
  }
  .stat-num        { font-size: 34px; }
  .stat-label      { flex: 1; min-width: 160px; font-size: 14px; }
  .stat-source     { width: 100%; font-size: 11px; }

  /* SWOT tabs - 2×2 grid on mobile */
  .swot-tabs       { display: grid; grid-template-columns: 1fr 1fr; gap: var(--space-2); }
  .swot-tab        {
    font-size: 10px; padding: var(--space-3) var(--space-2);
    letter-spacing: 0.05em; min-height: 44px; flex: none;
    text-align: center; display: flex; align-items: center; justify-content: center;
  }

  /* SWOT items - stack vertically */
  .swot-panel-inner { padding: var(--space-5) var(--space-4); border-left-width: 3px; }
  .swot-item        { flex-direction: column; gap: var(--space-2); }
  .swot-item + .swot-item { padding-top: var(--space-4); }
  .swot-num         { align-self: flex-start; margin-top: 0; }
  .swot-item-title  { font-size: 15px; }
  .swot-item-text   { font-size: 14px; }

  /* Accordion - remove deep left-indent (overflows on narrow) */
  .acc-btn          { padding: var(--space-4); gap: var(--space-3); min-height: 56px; }
  .acc-label        { font-size: 15px; }
  .acc-body         { padding: 0 var(--space-4) var(--space-4) var(--space-4); font-size: 14px; }

  /* Briefing pages' Andrew block (not Reference 04) */
  .andrew-block     { padding: var(--space-5); }
  .andrew-avatar    { width: 48px; height: 48px; font-size: 17px; }
  .andrew-name      { font-size: 17px; }
  .andrew-title     { font-size: 12px; }
  .andrew-email-btn {
    font-size: 13px; width: 100%; min-height: 48px;
    padding: var(--space-3) var(--space-4);
    text-align: center; word-break: break-all;
  }

  /* CTA - stack buttons full-width */
  .cta-box          { padding: var(--space-6) var(--space-4); }
  .cta-heading      { font-size: 18px; }
  .cta-btns         { flex-direction: column; align-items: stretch; gap: var(--space-3); }
  .btn-primary      {
    text-align: center; font-size: 15px;
    padding: var(--space-4) var(--space-5); min-height: 52px;
    display: flex; align-items: center; justify-content: center;
  }
  .btn-secondary    {
    text-align: center; font-size: 15px;
    padding: var(--space-4) var(--space-5); min-height: 52px;
    display: flex; align-items: center; justify-content: center;
  }

  /* Pull quote */
  .pull-quote       { padding: var(--space-4); border-left-width: 3px; }
  .pull-quote p     { font-size: 14px; }

  /* Next steps */
  .next-step-card   { padding: var(--space-5); }
  .next-step-num    { font-size: 28px; }
  .next-step-title  { font-size: 15px; }
  .next-step-body   { font-size: 14px; }

  /* Footer */
  .footer-inner     { gap: var(--space-5); }
  .footer-sources,
  .footer-copy      { font-size: 11px; }

  /* The email chooser's bottom sheet is in its own CSS (Reference 02) */
}

/* ── TOUCH DEVICE ENHANCEMENTS ────────────────────────────────── */
@media (hover: none) and (pointer: coarse) {
  /* Remove hover states - they don't apply on touch */
  .swot-tab:hover   { border-color: var(--rule); color: var(--muted); }
  .em-opt:hover:not(:focus-visible):not(:active) { border-color: var(--rule); color: var(--navy); }

  /* Enforce touch targets (the email chooser sets its own, 48px options; Reference 04's
     Andrew block buttons carry their own 44px; .andrew-email-btn is the briefing pages') */
  .swot-tab, .acc-btn, .btn-primary, .btn-secondary,
  .btn-outline, .btn-outline-teal, .andrew-email-btn, .em-cancel { min-height: 44px; }

  /* Tap feedback - visible state change on press */
  .swot-tab:active      { background: var(--light); color: var(--navy); }
  .acc-btn:active       { background: var(--light); }
  .btn-primary:active   { box-shadow: inset 0 0 0 3px var(--navy); }
  .btn-secondary:active { border-color: var(--white); text-decoration: underline; text-underline-offset: 3px; }
  .em-opt:active        { background: var(--navy-lt); border-color: var(--teal); color: var(--navy); }
  .btn-outline-teal:hover:not(:active) { background: none; color: var(--teal); }
  .btn-outline-teal:active { background: var(--teal); color: var(--white); }
}

/* ── PRINT ────────────────────────────────────────────────────── */
@media print {
  /* Hide interactive/navigational elements */
  .site-header, .hero-badge, .swot-tabs, .acc-arrow, .cta-btns,
  .em-modal, .em-toast, #email-overlay { display: none !important; }

  /* Show all content that tabs/accordions normally hide */
  .swot-panel { display: block !important; }
  .acc-body   { display: block !important; }

  /* Print-safe colours */
  body                { font-size: 11pt; color: #000; background: #fff; }
  .hero               { background: #fff; padding: 0; }
  .hero-title         { color: #000; font-size: 22pt; }
  .hero-intro         { color: #333; border-left: 2px solid #999; }
  h2.section-title    { color: #000; }
  .swot-panel-inner   { border-left: 2px solid #999; background: #f9f9f9; }
  .andrew-block       { background: #f0f0f0; }   /* briefing pages' Andrew block */
  .andrew-name, .andrew-title, .andrew-title-line, .andrew-bio,
  .andrew-vignette-label, .andrew-vignette-text,
  .andrew-web-link    { color: #000 !important; }

  /* Andrew's dark cards (contact standards Reference 04): printers usually drop
     dark backgrounds, which would leave white text on white paper */
  .w-andrew, .about-full { background: #fff !important; border: 1px solid #999; }
  .about-full::after     { display: none; }
  .w-andrew-name, .w-andrew-cred, .w-andrew-email,
  .about-full-name, .about-full-title, .about-full-para { color: #000 !important; }
  .about-email-btn       { display: none !important; }
  /* Block B's "AC" initials are amber on a navy circle: amber prints at 2.0:1 on white */
  .r-andrew-avatar       { background: #fff !important; color: #000 !important; border: 1px solid #999; }

  /* Dark sections (components 8.5, 8.6, 8.8, 8.9, 8.12): same problem, and their amber
     and see-through white text would print near-invisible. Print them black on white. */
  .insight-band, .cta-section, .aps-section, .about-inner, .pull-quote {
    background: #fff !important; border-top: 1px solid #999; border-right: 1px solid #999; border-bottom: 1px solid #999; }
  .insight-band *, .cta-section *, .aps-section *, .about-inner *, .pull-quote * {
    color: #000 !important; }
  .about-inner::after    { display: none; }

  /* Print URLs after hyperlinks */
  a[href]::after { content: " (" attr(href) ")"; font-size: 9pt; color: #666; }
}

/* ── END GPS-AI MASTER RESPONSIVE BLOCK ───────────────────────── */
```

### 12.1 How to customise this block

1. **Copy the entire block** into your `<style>` tag after all component CSS
2. **Match class names** - rename any class in the block to match your actual component classes. The rules are correct; only the names need matching.
3. **Remove unused rules** - if your page has no `.stat-card` grid, delete those rules. Keep the typography, overflow, and print rules always.
4. **Add page-specific rules** - add extra `@media (max-width: 480px)` rules for any components not covered above. Follow the same patterns.
5. **Never modify the breakpoints** - 768px and 480px are GPS-AI standards. The `hover: none` and `print` blocks are fixed.

### 12.2 Minimum viable responsive block (simple pages)

If your page is simple (just text, a CTA, and a contact block), use this
stripped-down version. Always expand toward the full block above as needed.

```css
/* GPS-AI Minimum Responsive - simple pages only */
html, body { overflow-x: clip; }
img, video, iframe { max-width: 100%; height: auto; }

@media (max-width: 768px) {
  .section         { padding: var(--space-10) var(--space-6); }
  .footer-inner    { flex-direction: column; }
  .andrew-block    { flex-direction: column; }   /* briefing pages' Andrew block only */
  .andrew-email-btn { width: 100%; min-height: 44px; }
  .cta-box         { padding: var(--space-8) var(--space-6); }
}

@media (max-width: 480px) {
  body             { font-size: 15px; }
  *                { word-break: break-word; }
  .section         { padding: var(--space-8) var(--space-4); }
  .header-tag      { display: none; }
  .cta-btns        { flex-direction: column; align-items: stretch; }
  .btn-primary,
  .btn-secondary   { text-align: center; min-height: 52px; }
}

@media (hover: none) and (pointer: coarse) {
  .btn-primary:active  { box-shadow: inset 0 0 0 3px var(--navy); }
  .btn-secondary:active { border-color: var(--white); text-decoration: underline; text-underline-offset: 3px; }
  .em-opt:hover:not(:focus-visible):not(:active) { border-color: var(--rule); color: var(--navy); }
  .em-opt:active       { background: var(--navy-lt); border-color: var(--teal); color: var(--navy); }
  .btn-outline-teal:hover:not(:active) { background: none; color: var(--teal); }
  .btn-outline-teal:active { background: var(--teal); color: var(--white); }
}

@media print {
  .em-modal, .em-toast, #email-overlay, .cta-btns { display: none !important; }
  body { font-size: 11pt; color: #000; }
  /* Andrew's dark cards (contact standards Reference 04): printers usually drop
     dark backgrounds, which would leave white text on white paper */
  .w-andrew, .about-full { background: #fff !important; border: 1px solid #999; }
  .about-full::after     { display: none; }
  .w-andrew-name, .w-andrew-cred, .w-andrew-email,
  .about-full-name, .about-full-title, .about-full-para { color: #000 !important; }
  .about-email-btn       { display: none !important; }
  /* Block B's "AC" initials are amber on a navy circle: amber prints at 2.0:1 on white */
  .r-andrew-avatar       { background: #fff !important; color: #000 !important; border: 1px solid #999; }

  /* Dark sections (components 8.5, 8.6, 8.8, 8.9, 8.12): same problem, and their amber
     and see-through white text would print near-invisible. Print them black on white. */
  .insight-band, .cta-section, .aps-section, .about-inner, .pull-quote {
    background: #fff !important; border-top: 1px solid #999; border-right: 1px solid #999; border-bottom: 1px solid #999; }
  .insight-band *, .cta-section *, .aps-section *, .about-inner *, .pull-quote * {
    color: #000 !important; }
  .about-inner::after    { display: none; }
}
