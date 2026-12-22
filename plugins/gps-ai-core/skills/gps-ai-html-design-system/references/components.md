# Component Patterns
## gps-ai-html-design-system - references/components.md

Read when building a page that uses these components. Copy-paste ready; use the
exact patterns.

Contents
- 8.1 Base reset and body · 8.2 Section label · 8.3 Buttons · 8.4 Receive cards grid
- 8.5 Insight band · 8.6 Teal discovery CTA · 8.7 Final CTA row · 8.8 ALIGN / PROVE / SCALE footer
- 8.9 About Andrew (navy card) · 8.10 Email chooser (pointer) · 8.11 Accessibility base styles
- 8.12 Pull quote · 8.13 Lead magnet form gate (page side only; the function is built by netlify-diagnostic-app-builder)

### 8.1 Base reset and body

```css
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
/* overflow-x: clip on BOTH html AND body - prevents horizontal scroll on mobile.
   Clip, never hidden: hidden breaks a sticky navigation bar. */
html { scroll-behavior: smooth; overflow-x: clip; }
body {
  font-family: var(--font-primary);
  font-size: var(--fs-body);
  color: var(--body);
  line-height: var(--lh-body);
  background: #d0d4db;
  display: flex; justify-content: center;
  align-items: flex-start;
  min-height: 100vh; padding: 28px 16px;
  overflow-x: clip;
  -webkit-font-smoothing: antialiased;
}
/* Prevent any media from overflowing its container on narrow viewports */
img, video, iframe, embed, object { max-width: 100%; height: auto; }
.page { width: 100%; max-width: 900px; background: var(--white); box-shadow: var(--shadow-lg); }
```

### 8.2 Section label

```css
.section-label {
  font-size: var(--fs-label); font-weight: var(--fw-heavy);
  color: var(--teal); text-transform: uppercase;
  letter-spacing: 2.5px; margin-bottom: 20px;
}
```

### 8.3 Buttons

```css
.btn {
  display: inline-flex; align-items: center;
  font-family: var(--font-primary); font-weight: var(--fw-heavy);
  text-decoration: none; cursor: pointer;
  border-radius: var(--radius-sm); min-height: 44px;
  padding: 12px 24px; white-space: nowrap;
  transition: background 0.15s, color 0.15s, box-shadow 0.15s;   /* never fade with opacity (SKILL.md Section 4) */
}
.btn-primary  { background: var(--amber); color: var(--navy); border: none; font-size: 14px; }
.btn-primary:hover { box-shadow: inset 0 0 0 2px var(--navy); }   /* not opacity: 0.88 fades the text to 4.35:1 */
.btn-secondary { background: none; border: 2px solid rgba(255,255,255,0.65); color: var(--white); font-size: 13px; }
.btn-secondary:hover { border-color: var(--white); text-decoration: underline; text-underline-offset: 3px; }   /* no white tint: on teal it drops white text to 4.15:1 */
.btn-outline  { background: none; border: 2px solid var(--navy); color: var(--navy); font-size: 13px; }
.btn-outline:hover { background: var(--navy); color: var(--white); }
/* Teal outline: on white or --light only, always with .btn (which gives 44px). On --navy-lt use btn-outline; on navy or teal sections use btn-secondary. The email button in contact standards Reference 02 uses it. */
.btn-outline-teal { background: none; border: 2px solid var(--teal); color: var(--teal); font-size: 13px; }
.btn-outline-teal:hover { background: var(--teal); color: var(--white); }
@media (max-width: 480px) { .btn { width: 100%; justify-content: center; font-size: 15px; padding: 15px; } }
```

### 8.4 Receive cards grid

```css
.receive-section { padding: var(--space-8) var(--space-10); border-bottom: 1px solid var(--rule); }
.receive-grid    { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--space-4); }
.receive-card    { background: var(--light); border-top: 3px solid var(--teal); padding: 18px; border-radius: var(--radius-sm); }
.receive-card-dot  { width: 10px; height: 10px; border-radius: 50%; background: var(--amber); margin-bottom: var(--space-3); }
.receive-card-text { font-size: var(--fs-body-sm); color: var(--body); line-height: var(--lh-body); font-weight: var(--fw-medium); }
@media (max-width: 768px) { .receive-grid { grid-template-columns: 1fr 1fr; } }
@media (max-width: 480px) { .receive-grid { grid-template-columns: 1fr; } .receive-card-text { font-size: 15px; } }
```

### 8.5 Insight band

```css
.insight-band   { background: var(--navy); border-left: 6px solid var(--amber); padding: var(--space-6) var(--space-10); }
.insight-label  { font-size: var(--fs-label); font-weight: var(--fw-heavy); color: var(--amber); text-transform: uppercase; letter-spacing: 2px; margin-bottom: var(--space-3); }
.insight-quote  { font-size: var(--fs-body-lg); font-style: italic; color: rgba(255,255,255,0.92); line-height: var(--lh-relaxed); }
@media (max-width: 768px) { .insight-band { padding: var(--space-5) var(--space-6); } }
@media (max-width: 480px) { .insight-quote { font-size: 14px; } }
```

### 8.6 Teal discovery CTA section

Text on teal is solid white: full white is only 4.9:1 on teal, so any see-through white fails (SKILL.md Section 4).

```css
.cta-section  { background: var(--teal); padding: var(--space-8) var(--space-10); display: flex; align-items: center; justify-content: space-between; gap: var(--space-8); flex-wrap: wrap; }
.cta-label    { font-size: var(--fs-label); font-weight: var(--fw-heavy); color: var(--white); text-transform: uppercase; letter-spacing: 2px; margin-bottom: var(--space-2); }
.cta-headline { font-size: var(--fs-h3); font-weight: var(--fw-black); color: var(--white); line-height: var(--lh-heading); }
.cta-sub      { font-size: var(--fs-body-sm); color: var(--white); margin-top: var(--space-2); line-height: var(--lh-body); }
.cta-buttons  { display: flex; gap: var(--space-3); flex-wrap: wrap; flex-shrink: 0; }
@media (max-width: 768px) { .cta-section { flex-direction: column; align-items: flex-start; padding: var(--space-6); } .cta-buttons { width: 100%; } }
@media (max-width: 480px) { .cta-sub { font-size: 14px; } .cta-buttons { flex-direction: column; } }
```

### 8.7 Final CTA row

```css
.final-cta         { background: var(--light); border-top: 3px solid var(--navy); border-bottom: 3px solid var(--navy); padding: var(--space-6) var(--space-10); display: flex; align-items: center; justify-content: space-between; gap: var(--space-6); flex-wrap: wrap; }
.final-cta-heading { font-size: 15px; font-weight: var(--fw-black); color: var(--navy); margin-bottom: var(--space-2); line-height: var(--lh-heading); }
.final-cta-sub     { font-size: var(--fs-body-sm); color: var(--body); line-height: var(--lh-body); }
.final-cta-sub a, .final-cta-sub .inline-email-btn { background: none; border: none; cursor: pointer; font-family: inherit; font-size: var(--fs-body-sm); font-weight: var(--fw-semibold); color: var(--teal); padding: 0; text-decoration: underline; text-underline-offset: 2px; }
.final-cta-buttons { display: flex; gap: var(--space-3); flex-wrap: wrap; flex-shrink: 0; }
@media (max-width: 768px) { .final-cta { flex-direction: column; align-items: flex-start; padding: var(--space-5) var(--space-6); } .final-cta-buttons { width: 100%; } }
@media (max-width: 480px) { .final-cta { padding: var(--space-5) var(--space-4); } .final-cta-sub { font-size: 14px; } .final-cta-buttons { flex-direction: column; } }
```

### 8.8 ALIGN / PROVE / SCALE footer

On navy: amber or white text only, with see-through white at 0.82 or more; never teal (2.35:1).

```css
.aps-section    { background: var(--navy); padding: var(--space-8) var(--space-10); }
.aps-meta       { font-size: var(--fs-label); font-weight: var(--fw-bold); color: rgba(255,255,255,0.82); text-transform: uppercase; letter-spacing: 1.8px; margin-bottom: var(--space-5); display: flex; align-items: center; gap: var(--space-3); flex-wrap: wrap; }
.aps-meta-label { color: var(--amber); font-weight: var(--fw-heavy); }
.aps-grid       { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--space-8); }
.aps-num        { font-size: var(--fs-label); font-weight: var(--fw-heavy); color: var(--amber); text-transform: uppercase; letter-spacing: 2px; margin-bottom: 4px; }
.aps-stage      { font-size: 17px; font-weight: var(--fw-black); color: var(--white); text-transform: uppercase; margin-bottom: 4px; }
.aps-subtitle   { font-size: var(--fs-label); font-weight: var(--fw-bold); color: rgba(255,255,255,0.87); text-transform: uppercase; letter-spacing: 1px; margin-bottom: var(--space-3); font-style: italic; }
.aps-desc       { font-size: var(--fs-caption); color: rgba(255,255,255,0.82); line-height: var(--lh-body); }
@media (max-width: 768px) { .aps-grid { grid-template-columns: 1fr 1fr; gap: var(--space-5); } .aps-section { padding: var(--space-6); } }
@media (max-width: 480px) { .aps-grid { grid-template-columns: 1fr; } .aps-desc { font-size: 13px; } }
```

### 8.9 About Andrew (navy card)

```css
.about-section { padding: var(--space-8) var(--space-10); }
.about-inner   { background: var(--navy); padding: 32px 36px; border-radius: var(--radius-sm); position: relative; overflow: hidden; }
/* Decorative circle - z-index:0 so it NEVER covers text */
.about-inner::after { content: ''; position: absolute; right: -40px; bottom: -40px; width: 180px; height: 180px; border-radius: 50%; background: rgba(0,124,138,0.12); pointer-events: none; z-index: 0; }
/* All content in about card must have z-index:1 to stay above ::after */
.about-header  { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: var(--space-5); gap: var(--space-5); position: relative; z-index: 1; }
.about-name    { font-size: 17px; font-weight: var(--fw-black); color: var(--white); line-height: var(--lh-tight); }
.about-title   { font-size: 12px; font-weight: var(--fw-semibold); color: var(--amber); margin-top: 5px; }
/* Amber, not teal: teal on navy is 2.35:1 (same as contact standards Reference 04's About card) */
.about-pillars { display: flex; gap: var(--space-2); flex-wrap: wrap; align-self: flex-start; }
.about-pill    { font-size: var(--fs-label); font-weight: var(--fw-bold); letter-spacing: 1px; text-transform: uppercase; color: var(--navy); background: var(--amber); padding: 4px 10px; border-radius: var(--radius-pill); white-space: nowrap; }   /* 10px (was 8.5px, 13 Nov 2026): these pills name the pillars, so they use --fs-label, not --fs-micro */
.about-divider { border: none; border-top: 1px solid rgba(255,255,255,0.12); margin-bottom: var(--space-4); position: relative; z-index: 1; }
.about-para    { font-size: var(--fs-body-sm); color: rgba(255,255,255,0.9); line-height: var(--lh-relaxed); margin-bottom: var(--space-3); position: relative; z-index: 1; }
.about-para:last-child { margin-bottom: 0; }
.about-para strong { color: var(--amber); font-weight: var(--fw-bold); }
@media (max-width: 768px) { .about-section { padding: var(--space-6); } .about-inner { padding: 24px; } .about-header { flex-direction: column; gap: var(--space-3); } }
@media (max-width: 480px) { .about-para { font-size: 14px; } }
```

### 8.10 Email chooser

Not held here. The chooser's CSS, script and email buttons all come from
`gps-ai-contact-and-cta-standards` Reference 02 (`references/02-email-chooser-code.md`):
every email link is a button with `data-action="email"` (`btn btn-outline-teal` for a
button, `inline-email-btn` inside text), and `openEmail({ subject, body })` is called
only for a subject worked out in code. It opens new tabs safely
(`rel="noopener noreferrer"`). The `CONTACT` object comes from that skill's
`references/01-contact-constants.md`, with no phone number. On a GPS-AI site template,
use the template's own chooser.

### 8.11 Accessibility base styles

```css
/* Focus ring: navy outer ring with a white band inside it. The navy shows on white and light
   backgrounds (11.6:1 on white, 10.7:1 on --light), the white band on navy (11.6:1) and teal (4.9:1). Rings need 3:1;
   the old amber ring was 2.0:1 on white and 2.4:1 on teal. */
a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, [tabindex]:not([tabindex="-1"]):focus-visible {
  outline: 3px solid var(--navy); outline-offset: 3px;
  box-shadow: 0 0 0 3px var(--white);   /* no border-radius here: the ring follows each element's own shape */
}
/* A link that wraps onto two lines keeps the white band at its broken ends */
a:focus-visible { -webkit-box-decoration-break: clone; box-decoration-break: clone; }
@media print { body { background: var(--white); padding: 0; } .page { box-shadow: none; width: 100%; max-width: 100%; } .em-modal, .em-toast, #email-overlay, .cta-buttons, .final-cta-buttons { display: none !important; } }
```

### 8.12 Pull Quote - Safe Left-Border Design

**Use this pattern. Do NOT invent a pull quote using ::before with position:absolute.**
See Anti-Pattern 1 in `references/anti-patterns.md` for why the alternative fails.

```html
<div class="pull-quote">
  <p>The quote text here - ::before and ::after add the typographic marks inline.</p>
  <cite>Attribution, GPS-AI</cite>
</div>
```

```css
.pull-quote {
  background: var(--navy);
  border-left: 5px solid var(--amber);
  border-radius: 0 var(--radius-lg) var(--radius-lg) 0;
  padding: var(--space-8) var(--space-8) var(--space-8) var(--space-10);
  margin-top: var(--space-6);
}
.pull-quote p {
  font-size: 18px;
  font-weight: var(--fw-bold);
  color: var(--white);     /* White on navy: 11.6:1 ✅ AAA */
  line-height: 1.65;
  margin-bottom: var(--space-3);
}
.pull-quote p::before { content: '\201C'; }   /* Inline - no stacking risk */
.pull-quote p::after  { content: '\201D'; }
.pull-quote cite {
  font-size: var(--fs-body-sm);
  color: var(--amber);     /* Amber on navy: 5.7:1 ✅ AA */
  font-style: normal;
  font-weight: var(--fw-semibold);
  display: block;
}
@media (max-width: 768px) { .pull-quote { padding: var(--space-6); } }
@media (max-width: 480px) { .pull-quote p { font-size: 16px; } }
```

### 8.13 Lead Magnet Form Gate

For pages that gate a downloadable asset behind an email capture form.
**Fundamental rule: show success immediately, network calls in background.**

```html
<!-- Gate section - visible by default -->
<div id="gateSection">
  <form id="captureForm" name="[form-slug]" method="POST"
        data-netlify="true" netlify-honeypot="bot-field" novalidate>
    <input type="hidden" name="form-name" value="[form-slug]">
    <!-- Honeypot - bots fill this, humans cannot see it -->
    <p class="ohnohoney">
      <label>Do not fill this: <input name="bot-field" tabindex="-1" autocomplete="off"></label>
    </p>
    <!-- form fields as the build brief specifies; GPS-AI lead magnet default:
         first name, email, organisation (optional, COMPANY). Adapt the script below. -->
    <button type="submit" id="submitBtn">Get the [Asset Name] →</button>
    <!-- Trust line: owned by this skill. Use this wording exactly; other skills point here. -->
    <p class="privacy-note">
      Handled in accordance with the Australian Privacy Act 1988 and the Spam Act 2003.
      No spam. Unsubscribe any time.
    </p>
  </form>
</div>

<!-- Success section - hidden until form submits -->
<div id="successSection" style="display:none">
  <a href="[PDF-URL]" target="_blank" rel="noopener noreferrer" class="btn-download">
    Download the PDF
  </a>
</div>
```

```css
.ohnohoney { display: none !important; }

/* Form field error state */
.f-group.has-error input { border-color: #D64045; }
.f-error { font-size: var(--fs-caption); color: #B91C1C; display: none; }
.f-group.has-error .f-error { display: block; }
```

```javascript
// ── On page load: bypass gate if already unlocked ─────────
// localStorage persists across sessions - use over sessionStorage
document.addEventListener('DOMContentLoaded', function() {
  try {
    if (localStorage.getItem('gps-ai-[tool-slug]-unlocked') === '1') {
      showSuccess();
    }
  } catch(e) {}
});

// ── Show success: persist unlock, reveal download ──────────
function showSuccess() {
  try { localStorage.setItem('gps-ai-[tool-slug]-unlocked', '1'); } catch(e) {}
  document.getElementById('gateSection').style.display    = 'none';
  document.getElementById('successSection').style.display = 'block';
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ── Form submit: validate, show success, background calls ──
const form      = document.getElementById('captureForm');
const submitBtn = document.getElementById('submitBtn');

form.addEventListener('submit', function(e) {
  e.preventDefault();

  const fname = document.getElementById('fname').value.trim();
  const lname = (document.getElementById('lname').value || '').trim();
  const email = document.getElementById('email').value.trim();

  // Client-side validation
  let ok = true;
  if (!fname) { showFieldError('grp-fname', true); ok = false; }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { showFieldError('grp-email', true); ok = false; }
  if (!ok) return;

  submitBtn.disabled = true;

  // ✅ Show success IMMEDIATELY - never gate on network response
  showSuccess();

  // Background: Netlify Function → Mailchimp (primary)
  fetch('/.netlify/functions/subscribe', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ fname, lname, email }),
  }).catch(err => console.warn('[subscribe] Mailchimp error:', err.message));

  // Background: Netlify Forms (backup lead record)
  const body = Object.entries({ 'form-name': '[form-slug]', fname, lname, email })
    .map(([k,v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`).join('&');
  fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body })
    .catch(err => console.warn('[subscribe] Forms backup error:', err.message));
});

function showFieldError(groupId, show) {
  const g = document.getElementById(groupId);
  if (!g) return;
  g.classList.toggle('has-error', show);
  const inp = g.querySelector('input');
  if (inp) inp.classList.toggle('input-error', show);
}
```
