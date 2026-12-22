# CSS Anti-Patterns (production-confirmed failures)
## gps-ai-html-design-system - references/anti-patterns.md

Read before relaxing any rule in SKILL.md, or when a page renders wrongly. Each
pattern caused a visible failure on a deployed GPS-AI page.

Contents
1. Decorative ::before/::after with position:absolute and no z-index
2. Amber text on white, --light, --navy-lt or --teal backgrounds
3. Form success gated on network response
4. Inline styles for design token values
5. Missing overflow-x: clip (or using hidden)
6. Grids without explicit mobile collapse
7. CTA buttons that stay flex-row on mobile
8. Body-small text staying 13px on mobile
9. Print-only element with no default hidden state
10. Global word-break forcing mid-word splits in narrow fixed-width cells


These patterns caused visible rendering failures in deployed GPS-AI pages.
Each is prohibited. Use the safe alternative shown.

### Anti-Pattern 1: Decorative ::before/::after with position:absolute and no z-index

**What failed:** A callout box used `::before` with `position: absolute` to
render a large decorative quotation mark behind the quote text. No explicit
`z-index` on the `::before`. In some browsers (Safari, some Chrome versions),
the pseudo-element rendered above the white text, making the quote unreadable.

**Why it fails:** Without explicit z-index on a positioned `::before`, stacking
order depends on browser paint order, which varies. The text element's `z-index: 1`
is not guaranteed to win. The failure is browser-specific and visually silent
in dev environments - it only surfaces in production.

```css
/* ❌ FRAGILE - will fail in some browsers */
.callout::before {
  content: '\201C';
  position: absolute;    /* Requires explicit z-index management */
  top: -20px; left: 20px;
  font-size: 120px;
  color: rgba(0,124,138,0.2);
  /* z-index missing - text overlay in Safari and some Chrome versions */
}
.callout-text { position: relative; z-index: 1; color: var(--white); }

/* ✅ SAFE OPTION A - explicit z-index on pseudo-element */
.callout { position: relative; overflow: hidden; isolation: isolate; }
.callout::before {
  content: '\201C';
  position: absolute; top: -20px; left: 20px; font-size: 120px;
  color: rgba(0,124,138,0.2);
  z-index: 0;          /* Explicit - always below content */
}
.callout-text { position: relative; z-index: 1; color: var(--white); }

/* ✅ SAFE OPTION B (preferred) - left border, no stacking at all */
/* See `references/components.md` 8.12 */
```

**Rule for all GPS-AI HTML:** Decorative elements behind text must use one of:
- Background CSS properties (not pseudo-elements)
- `::before`/`::after` with `z-index: 0` AND parent with `isolation: isolate`
- Left/right border accent design (preferred - zero stacking complexity)

---

### Anti-Pattern 2: Amber text on white, --light, --navy-lt or --teal backgrounds

```css
/* ❌ Fails WCAG at all sizes */
.stat-number { color: var(--amber); }  /* on white background */
.inside-num  { color: var(--amber); }  /* on --navy-lt background */

/* ✅ Use teal on white, navy on --navy-lt */
.stat-number { color: var(--teal); }   /* on white: 4.9:1 ✅ */
.inside-num  { color: var(--navy); }   /* on --navy-lt: 10.1:1 ✅ (teal there is 4.3:1 and fails) */
```

Amber text is safe on --navy only (5.7:1); on --teal it is 2.4:1 and fails at every size. SKILL.md Section 4 holds the only contrast table.

---

### Anti-Pattern 3: Form success gated on network response

```javascript
// ❌ WRONG - user blocked if function missing, slow, or erroring
const resp = await fetch('/.netlify/functions/subscribe', { ... });
if (resp.ok) { showSuccess(); }

// ✅ CORRECT - show immediately, network in background
showSuccess();
fetch('/.netlify/functions/subscribe', { ... }).catch(console.warn);
```

The user validated their email and consented. Their access to the download must
never depend on a backend network call. Show success immediately. API captures
in background. See `references/components.md` 8.13.

---

### Anti-Pattern 4: Inline styles for design token values

```css
/* ❌ Hardcoded values bypass the token system */
<div style="color: #1F3864; font-size: 28px; margin: 16px;">

/* ✅ Use CSS classes with token references */
<div class="section-heading">
```

Only permitted exception: `display: none` for JS-toggled visibility.

---

### Anti-Pattern 5: Missing overflow-x: clip (or using hidden)

```css
/* ❌ Any component wider than viewport causes horizontal scroll on mobile */
html { scroll-behavior: smooth; }
body { font-family: var(--font-primary); ... }

/* ✅ Both html AND body must have overflow-x: clip */
html { scroll-behavior: smooth; overflow-x: clip; }
body { font-family: var(--font-primary); overflow-x: clip; ... }
```

Why both? `html` and `body` can each independently create a scroll container.
Setting only one of them is insufficient on some browsers (especially mobile Safari).

Why `clip`, not `hidden`: `overflow-x: hidden` stops the sideways wobble on phones but makes the element a scroll container, which breaks a sticky (stay-at-the-top) navigation bar. `clip` stops the same wobble without that side effect. Andrew's role pages already use `clip`. Do not change it back to `hidden`.

---

### Anti-Pattern 6: Grids without explicit mobile collapse

```css
/* ❌ auto-fit with minmax looks fine on desktop but creates 2-column
   layouts on 375px phones (e.g. minmax(230px) → 1 × 375px = 1 col,
   but minmax(160px) → 2 × 180px = 2 cols - too narrow for readable text) */
.stat-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); }

/* ✅ Always add explicit single-column override for mobile */
.stat-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); }
@media (max-width: 480px) { .stat-grid { grid-template-columns: 1fr; } }
```

---

### Anti-Pattern 7: CTA buttons that stay flex-row on mobile

```css
/* ❌ Two full-width-ish buttons side by side on a 375px screen - both truncate */
.cta-btns { display: flex; gap: 16px; justify-content: center; }

/* ✅ Stack to column on mobile, stretch to full width */
.cta-btns { display: flex; gap: var(--space-4); justify-content: center; flex-wrap: wrap; }
@media (max-width: 480px) {
  .cta-btns { flex-direction: column; align-items: stretch; }
  .btn-primary, .btn-secondary { text-align: center; min-height: 52px; }
}
```

---

### Anti-Pattern 8: Body-small text staying 13px on mobile

```css
/* ❌ 13px on a phone screen - fails readability and WCAG intent */
.swot-item-text { font-size: var(--fs-body-sm); }  /* = 13px - stays 13px on mobile */

/* ✅ Bump body-small to 14px in the mobile block */
@media (max-width: 480px) {
  .swot-item-text,
  .acc-body,
  .next-step-body,
  .stat-label,
  .pull-quote cite { font-size: 14px; }
}
```

GPS-AI rule: 14px is the absolute minimum at any viewport size.
13px (`--fs-body-sm`) is a desktop-only size. Always bump to 14px on mobile.

---

### Anti-Pattern 9: Print-only element with no default hidden state

**What failed (AI Workforce Planner, 7 September 2026):** A `.print-footer`
element (a repeating branded footer meant only for printed/exported pages)
had its only `display` rule inside `@media print`. On every normal screen
view it fell back to the browser default for its tag, rendering as an
oversized, unstyled GPS-AI logo strip at the bottom of the live page,
visible to every visitor, not just print/PDF output.

```css
/* ❌ WRONG - only ever hidden inside @media print */
@media print {
  .print-footer, .print-header { display: flex; }
}
/* No default rule outside @media print - renders unstyled on screen */

/* ✅ CORRECT - hidden by default, shown only when printing */
.print-footer, .print-header { display: none; }
@media print {
  .print-footer, .print-header { display: flex; }
}
```

**Rule for all GPS-AI HTML:** Any element that exists purely for the printed
or exported page must be given an explicit `display: none` in the page's
normal (non-media-query) CSS. `@media print` may turn it back on; it must
never be the only place a print-only element's visibility is decided. Catch
this by reviewing a full-page screenshot at normal scroll height before
delivery, not just the visible fold - this bug sat below the fold and was
missed by a narrow-viewport check.

---

### Anti-Pattern 10: Global word-break forcing mid-word splits in narrow fixed-width cells

**What failed (AI Workforce Planner, 7 September 2026):** The mandatory
mobile rule `* { word-break: break-word }` (SKILL.md Section 7) is required to stop
horizontal overflow, but combined with a table column or pill sized just
under its longest label's natural wrap width, it forces the browser to
split a whole word mid-letter (e.g. "augmented" rendering as "augmente" /
"d" on two lines) rather than wrapping at a word boundary or hyphen.

```css
/* ❌ Column too narrow for its longest label to wrap on a word boundary */
.col-band { width: 62px; }
/* Longest label "Advanced AI (human judgement critical)" splits mid-word */

/* ✅ Widen the column to the longest label's natural break point */
.col-band { width: 100px; }
```

**Rule for all GPS-AI HTML:** Never remove the global `word-break: break-word`
rule - it is still required to prevent horizontal overflow elsewhere on the
page. Instead, size any fixed-width column, pill or badge that holds a known
set of text labels (a status pill, a table header) to fit the longest label
at a natural word or hyphen break. Check by rendering with the longest real
label in place, not a short placeholder.
