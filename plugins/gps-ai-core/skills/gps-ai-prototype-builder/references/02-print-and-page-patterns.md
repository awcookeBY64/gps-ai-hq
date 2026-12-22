# Reference 02 - Print and Page Patterns

Read before writing any HTML in this skill. Tokens, fonts (Barlow only), the
analytics head block, responsive rules and components come from
`gps-ai-html-design-system`; contact details and calls to action from
`gps-ai-contact-and-cta-standards`. This file holds only the patterns specific
to this skill's pages: printable tools and countdowns.

## Print CSS for multi-page tools

Apply only inside `@media print {}`.

```css
@media print {
  @page { margin: 15mm 12mm; size: A4 portrait; }

  /* overflow:hidden or min-height clips content and creates blank pages */
  .page, .worksheet-page, .tool-page, [class*="page"] {
    overflow: visible !important;
    min-height: unset !important;
    height: auto !important;
  }

  /* break-before on pages 2+ only; break-after causes blank pages */
  .page + .page,
  .worksheet-page + .worksheet-page { break-before: page !important; }

  /* inputs print white, not dark */
  input, textarea, select, [contenteditable="true"] {
    background: #FFFFFF !important;
    border: 1px solid #999 !important;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }

  .no-print, nav, .nav, header, footer, .cta-block, button { display: none !important; }
  body, p, li, td, th, h1, h2, h3, h4 { color: #000000 !important; }
}
```

Print-only elements (a print header or footer) also need `display: none`
outside `@media print` (design system Anti-Pattern 9).

## Countdown timer

```javascript
const EVENT_DATE = new Date('YYYY-MM-DDTHH:MM:SS+08:00'); // AWST unless told otherwise
function tick() {
  const diff = EVENT_DATE - new Date();
  if (diff <= 0) { showEnded(diff > -3600000 ? 'Starting now' : 'This event has ended'); return; }
  // calculate and render days, hours, minutes; never show negative values
}
```
