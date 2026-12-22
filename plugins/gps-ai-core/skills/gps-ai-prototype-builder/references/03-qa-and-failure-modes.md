# Reference 03 - QA Checklist and Failure Modes

## Pre-delivery checklist

Run every item before handing files over. Fix any fail.

| # | Check | Pass |
|---|---|---|
| 1 | Design system | `:root` tokens, Barlow and the analytics head block from `gps-ai-html-design-system`; no hard-coded brand values |
| 2 | No capture | No form posts an email anywhere and no Mailchimp call (otherwise the page belongs to `netlify-diagnostic-app-builder`) |
| 3 | Contact | Contact details and email chooser from `gps-ai-contact-and-cta-standards`; no phone number unless Andrew asked |
| 4 | Print (tools that print) | `overflow: visible`, `min-height: unset`, `break-before` only, inputs white; print-only elements hidden on screen |
| 5 | Countdown (if any) | Shows "Starting now" or "This event has ended"; never negative |
| 6 | Mobile | Renders at 375px; buttons stack and stay usable |
| 7 | Links | Every `target="_blank"` link has `rel="noopener noreferrer"` |
| 8 | Brand QA | `gps-ai-brand-qa` Mode 1 reads READY |

## Known failures

**C1 - Content clipped in print.** `overflow: hidden` or `min-height` on page
containers. Fix: `overflow: visible !important; min-height: unset !important` in `@media print`.

**C2 - Blank page between printed pages.** `break-after: page`. Fix: `break-before: page`
on pages 2+ only.

**C3 - Dark input backgrounds in print.** Fix: white background with
`print-color-adjust: exact` on all inputs in `@media print`.

**C4 - Countdown shows negative values.** No expiry check. Fix: stop and show the
ended state when the difference is zero or less.

**C5 - Layout breaks on a phone.** Fixed widths or grids with no mobile collapse.
Fix: the design system's responsive block.
