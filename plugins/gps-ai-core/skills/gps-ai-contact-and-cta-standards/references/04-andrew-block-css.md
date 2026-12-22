# Andrew Credential Block CSS
## gps-ai-contact-and-cta-standards - Reference 04

Read when an HTML page or tool needs an Andrew credential block, or a Word document needs Block D. Complete CSS and HTML for the four standard blocks (A to D), the extended "About Andrew" card and the photo pattern. Copy the blocks as they are. Change only the photo `src` (the `...` placeholder must become the real data URI, section 2) and, where the page needs a different one, the email subject.

## Contents
1. Where the wording and the tokens come from
2. The photo pattern (Blocks A and B, and the About card)
3. Block A - hero card (welcome screen, dark background)
4. Block B - results card (light background)
5. Block C - persistent footer (assessment and quiz screens)
6. Block D - Word documents and print
7. Extended "About Andrew" card (gated reports, long results pages)
8. Presentations
9. Placement reminder

---

## 1. Where the wording and the tokens come from

**Wording.** `SKILL.md` Section 2 holds the master copy of each credential form. Each HTML block here carries an exact copy of one form, whole: Block A the Short form, Block B the Medium form, the About card the Extended "About Andrew" form. Block D carries no copy: its signature block points to the Medium form and its cover paragraph to the Long form. When a form changes in Section 2, change its copy here in the same edit. If a block here and Section 2 ever differ, Section 2 is right: fix the block, never the other way round.

**Tokens.** This file defines no colour, spacing or corner-size tokens of its own (the white and teal see-through tints on the dark cards are the only colour values written here). Every page copies the `:root` block from `gps-ai-html-design-system` (its Section 2) before any other CSS, and the blocks below use those tokens (`--navy`, `--teal`, `--amber`, `--body`, `--muted`, `--rule`, `--navy-lt`, `--white`, the `--space-N` set, `--radius-md`, `--radius-lg` and the `--fs-` sizes). Brand QA checks this (B1, B10, B11).

**Print and touch rules.** This file keeps none of its own. The design system's responsive block (`gps-ai-html-design-system`, `references/responsive.md` Section 12, master or minimum block) already turns the dark cards white with black text for print and resets the email chooser after a tap, so every page copies that block and the two can never drift apart. A fix to how these blocks print goes there, not here.

Translating an older build that used the old token names: `--primary` becomes `--navy`, `--accent` becomes `--teal`, `--text` becomes `--body`, `--bg` becomes `--light`, `--border` becomes `--rule`. The old `--border` (`#D5E2EE`) and `--bg` (`#F8FAFC`) hex values also differ from the current ones, so swapping the names alone is not enough: use the design system's block.

---

## 2. The photo pattern (Blocks A and B, and the About card)

Each avatar circle holds two layers, so a page works whether or not the photo loads:

1. A `<span>` with the "AC" initials, underneath.
2. An `<img>` on top, cropped to fill the circle. A small script (below) hides the initials once the photo loads, and removes the image if it fails, leaving "AC" with no broken-image icon and no layout shift.

The script replaces the old inline `onload` and `onerror` attributes, which a strict Content Security Policy blocks (the same reason the email chooser has no inline `onclick`).

### CSS (add once)

```css
.w-andrew-avatar, .r-andrew-avatar, .about-full-avatar { position: relative; overflow: hidden; }
.avatar-img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; border-radius: 50%; display: block; z-index: 2; }
.avatar-fallback-text { position: relative; z-index: 1; }
```

### HTML (inside Block A, Block B and the About card)

```html
<div class="w-andrew-avatar">
  <span class="avatar-fallback-text">AC</span>
  <img class="avatar-img" src="data:image/jpeg;base64,..." alt="Andrew Cooke">
</div>
```

### JavaScript (add once, in the page's script)

Paste it at the top level of the script, not inside another function or `DOMContentLoaded` handler. It works however the script loads, and for blocks a page adds later in code (a results screen, for example), with no extra call.

```javascript
/* Andrew photo fallback (gps-ai-contact-and-cta-standards, Reference 04). No inline handlers. */
(function () {
  // Photo loaded: hide the "AC" initials. Photo failed: remove the image so "AC" shows.
  function settle(img, ok) {
    const initials = img.parentElement && img.parentElement.querySelector('.avatar-fallback-text');
    if (ok) { if (initials) initials.hidden = true; } else img.remove();
  }
  const isPhoto = (t) => t && t.matches && t.matches('.avatar-img');
  // Load and error events do not bubble, so listen in the capture phase: this also catches images added later.
  document.addEventListener('load', (e) => { if (isPhoto(e.target)) settle(e.target, true); }, true);
  document.addEventListener('error', (e) => { if (isPhoto(e.target)) settle(e.target, false); }, true);
  // Images that finished before this script ran.
  window.wireAndrewPhotos = () => document.querySelectorAll('.avatar-img').forEach((i) => { if (i.complete) settle(i, i.naturalWidth > 0); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wireAndrewPhotos); else wireAndrewPhotos();
})();
```

If the page sets a Content Security Policy, it must allow data URIs for images (`img-src 'self' data:`), or the embedded photo is blocked and "AC" shows.

### Where the `src` comes from

The photo is `andrew-cooke-square.jpg` (640 x 640), kept in `gps-ai-webinar-production-line/assets/`.

1. **Anything that ships:** embed it as a base64 data URI (`src="data:image/jpeg;base64,/9j/4AAQ..."`), so the page stays one self-contained file.
2. **Drafting only:** `src="andrew-cooke-square.jpg"` with no file beside the page fails to load, which shows "AC". Swap in the data URI before the page ships.

Never point `src` at an image hosted elsewhere: it is outside GPS-AI's control.

The "AC" initials are the permanent fallback, not a placeholder: every avatar must fall back to them. Block C stays text only (too small for a photo); Block D stays text only (Word and print do not use this pattern).

---

## 3. Block A - hero card (welcome screen, dark background)

For welcome and hero screens on `background: var(--navy)`. The amber avatar and white text only work on a dark background. Carries the **Short** form.

### CSS
```css
.w-andrew{
  display:flex;align-items:center;gap:var(--space-4);
  background:rgba(255,255,255,.09);
  border:1px solid rgba(255,255,255,.18);
  border-radius:var(--radius-lg);padding:var(--space-3) var(--space-5);
  margin:0 auto var(--space-8);max-width:480px;text-align:left;
}
.w-andrew-avatar{
  width:48px;height:48px;border-radius:50%;
  background:var(--amber);color:var(--navy);
  font-size:var(--fs-h4);font-weight:800;
  display:flex;align-items:center;justify-content:center;flex-shrink:0;
  position:relative;overflow:hidden;
}
.w-andrew-name{
  font-size:var(--fs-body);font-weight:700;color:var(--white);margin-bottom:var(--space-1);
}
.w-andrew-cred{
  font-size:var(--fs-caption);color:rgba(255,255,255,.87);line-height:1.45;
  /* .87 on the card is about 7.2:1 (9.2:1 on plain navy), AAA. House rule: .82 or more on navy
     (design system Section 4); brand QA E9 warns at .63 to .81 and fails at .62 or lower; C6 also warns below .87,
     because this line is fixed at .87. */
}
.w-andrew-email{
  display:inline-flex;align-items:center;min-height:44px;
  background:none;border:none;cursor:pointer;padding:0;font:inherit;text-align:left;
  color:rgba(255,255,255,.85);font-weight:700;text-decoration:underline;
  text-decoration-color:rgba(255,255,255,.35);overflow-wrap:anywhere;
}
.w-andrew-email:hover{color:var(--white)}
```

### HTML
```html
<div class="w-andrew">
  <div class="w-andrew-avatar">
    <span class="avatar-fallback-text">AC</span>
    <img class="avatar-img" src="data:image/jpeg;base64,..." alt="Andrew Cooke">
  </div>
  <div>
    <div class="w-andrew-name">Andrew Cooke - Founder &amp; MD, GPS-AI</div>
    <div class="w-andrew-cred">
      40 years across IBM · Oracle · EY · Australian SMEs · GAICD ·
      London Business School MBA · ISO 42001 AI Management Systems Lead Implementer<br>
      <button type="button" class="w-andrew-email" data-action="email" data-subject="GPS-AI Enquiry">
        andrew.cooke@business-gps.com.au
      </button>
    </div>
  </div>
</div>
```

---

## 4. Block B - results card (light background)

For results screens, after the results and before the call to action: trust before the ask. Carries the **Medium** form.

### CSS
```css
.r-andrew{
  background:var(--white);border-radius:var(--radius-lg);
  padding:var(--space-6) var(--space-6) var(--space-5);margin-bottom:var(--space-4);
  border:1.5px solid var(--rule);
  display:flex;align-items:flex-start;gap:var(--space-5);
}
.r-andrew-avatar{
  width:56px;height:56px;border-radius:50%;
  background:var(--navy);color:var(--amber);
  font-size:var(--fs-h3);font-weight:800;
  display:flex;align-items:center;justify-content:center;flex-shrink:0;
  position:relative;overflow:hidden;
}
.r-andrew-body{flex:1;min-width:0}
.r-andrew-name{
  font-size:var(--fs-h3);font-weight:700;color:var(--navy);margin-bottom:var(--space-1);
}
.r-andrew-title{
  font-size:var(--fs-body-sm);color:var(--muted);margin-bottom:var(--space-2);line-height:1.4;
}
.r-andrew-creds{
  font-size:var(--fs-caption);color:var(--body);line-height:1.6;
  padding:var(--space-2) var(--space-3);background:var(--navy-lt);
  border-radius:var(--radius-lg);margin-bottom:var(--space-3);
}
.r-andrew-email{
  display:inline-flex;align-items:center;gap:var(--space-1);min-height:44px;
  font-family:inherit;font-size:var(--fs-body-lg);font-weight:700;color:var(--teal);
  background:none;border:0;padding:0;cursor:pointer;text-align:left;
  text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:3px;
  overflow-wrap:anywhere;
}
.r-andrew-email:hover{color:var(--navy)}
.r-andrew-links{
  display:flex;gap:var(--space-4);align-items:center;margin-top:var(--space-2);flex-wrap:wrap;
}
.r-andrew-site{font-size:var(--fs-body-sm);color:var(--muted)}
.r-andrew-site a{color:var(--muted);font-weight:600;text-decoration:none}
.r-andrew-site a:hover{color:var(--navy)}
```

### HTML
```html
<div class="r-andrew">
  <div class="r-andrew-avatar">
    <span class="avatar-fallback-text">AC</span>
    <img class="avatar-img" src="data:image/jpeg;base64,..." alt="Andrew Cooke">
  </div>
  <div class="r-andrew-body">
    <div class="r-andrew-name">Andrew Cooke</div>
    <div class="r-andrew-title">
      Founder &amp; Managing Director, GPS-AI ·
      Bunbury / Perth, Western Australia
    </div>
    <div class="r-andrew-creds">
      40 years in business transformation · IBM · Oracle · Ernst &amp; Young ·
      MBA, London Business School · GAICD · ISO/IEC 42001 AI Management Systems Lead Implementer<br>
      Keynote speaker: CA ANZ · CPA · IPA · AICD · RDA · Innovative Industries of
      the Future 2026 (iiF2026) · South Regional TAFE · Mindshop International
    </div>
    <button class="r-andrew-email"
            type="button" data-action="email" data-subject="AI Strategy Conversation">
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none"
           aria-hidden="true">
        <rect x="1" y="3" width="14" height="10" rx="1.5"
              stroke="currentColor" stroke-width="1.5"/>
        <path d="M1 5l6.2 4.2a1.5 1.5 0 001.6 0L15 5"
              stroke="currentColor" stroke-width="1.5"/>
      </svg>
      andrew.cooke@business-gps.com.au
    </button>
    <div class="r-andrew-links">
      <div class="r-andrew-site">
        <a href="https://gps-ai.com.au" target="_blank"
           rel="noopener noreferrer">gps-ai.com.au</a>
      </div>
    </div>
  </div>
</div>
```

---

## 5. Block C - persistent footer (assessment and quiz screens)

Shown on every question screen: small and unobtrusive, just enough to say who built the tool and how to reach Andrew. Text only. The email link sits inside a sentence, so it keeps its text style: links inside a sentence are exempt from the tap-size minimum (WCAG 2.2, 2.5.8).

### CSS
```css
.assess-contact{
  margin-top:var(--space-8);padding-top:var(--space-4);
  border-top:1px solid var(--rule);
  text-align:center;font-size:var(--fs-caption);color:var(--body);line-height:1.8;
  /* --body, not --muted: muted is only 4.40:1 on --light at 12px, under AA */
}
.assess-contact a{color:var(--teal);font-weight:600}
.assess-contact .inline-email-btn{
  background:none;border:none;cursor:pointer;padding:0;
  font:inherit;color:var(--teal);font-weight:600;
  text-decoration:underline;
  text-decoration-color:rgba(0,124,138,.4);
}
```

### HTML
```html
<div class="assess-contact">
  Built by <strong>Andrew Cooke</strong> · Founder &amp; MD, GPS-AI ·
  Questions?
  <button class="inline-email-btn"
          type="button" data-action="email" data-subject="Question about [Tool Name]">
    andrew.cooke@business-gps.com.au
  </button>
</div>
```

---

## 6. Block D - Word documents and print

For Word footers, proposal signature blocks, report headers and briefing footers. No styling: it takes the document's styles (built with `gps-ai-document-style-system`). No photo.

### Signature block (end of a proposal or briefing)
The **Medium** form from `SKILL.md` Section 2 goes after the title, whole: its credentials line, then its keynote list (two lines, or wrapped as the page needs; never shortened or spliced). Credentials stay in the Word sign-off (Andrew, 12 Nov 2026). Code builds read the form at build time (`gps-ai-document-style-system`, `scripts/bio.js`, `signatureBlock()`); anything typed by hand copies it from Section 2.
```
Andrew Cooke
Founder & Managing Director, GPS-AI
[Medium form, SKILL.md Section 2: credentials line]
[Medium form, SKILL.md Section 2: keynote list]
andrew.cooke@business-gps.com.au
gps-ai.com.au
Bunbury / Perth, Western Australia
```

### Compact footer line (page footer in multi-page documents)
```
GPS-AI  |  Andrew Cooke  |  andrew.cooke@business-gps.com.au  |  gps-ai.com.au
```

### Cover paragraph (cover pages and introductions)
Use the **Long** form from `SKILL.md` Section 2, whole.

---

## 7. Extended "About Andrew" card (gated reports, long results pages)

Where a fuller bio fits, for example a gated report or an extended results page. It sits after the main results and before any closing call to action, like Block B. Carries the **Extended "About Andrew"** form, whole, one paragraph per `<p>`.

### CSS
```css
.about-full{
  background:var(--navy);border-radius:var(--radius-lg);padding:var(--space-6) var(--space-8);
  position:relative;overflow:hidden;isolation:isolate;margin-bottom:var(--space-6);
}
.about-full::after{
  content:'';position:absolute;right:-50px;bottom:-50px;width:200px;height:200px;
  border-radius:50%;background:rgba(0,124,138,0.14);z-index:0;pointer-events:none;
}
.about-full-header{
  display:flex;align-items:center;gap:var(--space-4);margin-bottom:var(--space-4);
  position:relative;z-index:1;flex-wrap:wrap;
}
.about-full-avatar{
  width:56px;height:56px;border-radius:50%;background:var(--amber);color:var(--navy);
  font-weight:800;font-size:var(--fs-h3);display:flex;align-items:center;justify-content:center;
  flex-shrink:0;position:relative;overflow:hidden;
}
.about-full-name{font-size:var(--fs-h3);font-weight:800;color:var(--white)}
.about-full-title{font-size:var(--fs-caption);color:var(--amber);font-weight:600;margin-top:var(--space-1)}
/* Amber, not teal: teal on navy is only 2.35:1 (Andrew, 12 Nov 2026) */
.about-full-para{
  font-size:var(--fs-body);color:rgba(255,255,255,0.9);line-height:1.6;
  position:relative;z-index:1;margin:0 0 var(--space-3);
}
.about-full-contact{margin-top:var(--space-4);position:relative;z-index:1}
.about-email-btn{
  position:relative;z-index:1;display:inline-flex;align-items:center;min-height:44px;
  background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.25);
  color:var(--white);font-family:inherit;font-weight:600;font-size:var(--fs-body);
  padding:var(--space-2) var(--space-4);border-radius:var(--radius-md);cursor:pointer;
}
```

### HTML
```html
<div class="about-full">
  <div class="about-full-header">
    <div class="about-full-avatar">
      <span class="avatar-fallback-text">AC</span>
      <img class="avatar-img" src="data:image/jpeg;base64,..." alt="Andrew Cooke">
    </div>
    <div>
      <div class="about-full-name">Andrew Cooke</div>
      <div class="about-full-title">Founder &amp; Managing Director, GPS-AI</div>
    </div>
  </div>
  <p class="about-full-para">After 40 years working inside IBM, Oracle and Ernst &amp; Young, and alongside Australian SMEs across professional services, manufacturing, local government and the VET/TAFE sector, Andrew Cooke founded GPS-AI (Growth &amp; Profit Solutions AI) on a simple observation: most organisations don't fail at AI because the technology is too hard - they fail because no one dealt with the psychology, the governance, or the sequencing first.</p>
  <p class="about-full-para">Andrew holds an MBA from London Business School, is a Graduate of the Australian Institute of Company Directors (GAICD), and is an ISO/IEC 42001 AI Management Systems Lead Implementer - the standard now underpinning how mid-market Australian organisations govern AI safely and defensibly. That combination of boardroom experience and technical AI-governance depth is what sets GPS-AI apart from platform resellers and generalist consultancies: problems first, platforms second; literacy before capability, governance before deployment.</p>
  <p class="about-full-para">He is a sought-after keynote speaker for CA ANZ, CPA Australia, IPA, AICD, RDA, Innovative Industries of the Future 2026 (iiF2026), South Regional TAFE and Mindshop International, and his work and commentary have been published in Accountants Daily, Lawyers Weekly and The Brief (the Law Society of WA).</p>
  <div class="about-full-contact">
    <button class="about-email-btn" type="button" data-action="email" data-subject="Question about my report">Email Andrew <span aria-hidden="true">→</span></button>
  </div>
</div>
```

---

## 8. Presentations

Use the **Presentation bio** from `SKILL.md` Section 2 on the standard intro slide ("Your facilitator today", slide 2 of every deck Andrew presents). The master slide, its colours and how decks are built belong to `gps-ai-document-style-system` and `presentation-architect`. A real photo goes straight onto the slide; the HTML fallback pattern above is not needed there.

---

## 9. Placement reminder

| Screen or section | Block | Photo? |
|---|---|---|
| HTML welcome hero (dark background) | Block A | Yes |
| HTML welcome hero (light background) | Block A with inverted colours: navy card on white | Yes |
| HTML assessment or quiz, every question | Block C | No, text only |
| HTML results screen | Block B, before the call to action | Yes |
| HTML gated report or extended results | Extended "About Andrew" card, before the call to action | Yes |
| Word proposals and briefings | Block D signature block, Medium form after the title | No, text only |
| Word page footer | Block D compact footer line | No, text only |
| Presentations | Standard intro slide with the Presentation bio | Real photo on the slide |

- Andrew appears before the call to action on any results screen.
- Andrew is visible at all three stages of a multi-stage tool (A, then C, then B).
- Never Block C alone on a results screen: it is too small to carry the trust a booking request needs.
- Every avatar has the "AC" fallback wired in: never a bare `<img>` in Block A, Block B or the About card.
