# Email chooser - complete implementation
## gps-ai-contact-and-cta-standards - Reference 02

Read when an HTML page or tool needs an email link. Copy the three blocks below unchanged; set only the address (from Reference 01), the subject and, where useful, the message on each button.

Version 2.3 (11 November 2026), built from the GPS-AI member hub template's chooser (`gps-ai-template-member-hub`, `src/app.js` `emailBtn` and `emailChooser`; reviewed in the hub gauntlet, 8 Nov 2026), plus the public template's keyboard handling. The code is unchanged in skill version 2.4 (12 November 2026), which added the touch-screen note in Section 3. The two GPS-AI site templates already ship a chooser: on a template site, use the template's own, never this copy (see "On the GPS-AI site templates" below).

## Contents
1. Why it exists
2. What it does
3. CSS
4. JavaScript
5. Using it on a page
6. Subject line and message conventions
7. On the GPS-AI site templates
8. Known quirks

---

## 1. Why it exists

A bare `mailto:` link opens the computer's default mail program, which on Windows is usually Outlook. GPS-AI's audience (Australian SME leaders) mostly uses Gmail and other webmail, so a bare `mailto:` breaks the path to a conversation for most visitors. The chooser offers every common route instead. It is the GPS-AI standard: a bare `mailto:` in an HTML page is an automatic fail in `gps-ai-brand-qa` (check D1).

## 2. What it does

1. Offers **Gmail, Yahoo Mail, Outlook.com, the default mail app, Copy email address** and, when there is a subject, **Copy subject line**.
2. Fills in the **subject and the message** (`body`) on every option, so the reader only has to press Send.
3. **Keyboard and screen readers:** focus moves into the chooser when it opens, Tab stays inside it, Escape or Cancel closes it, and focus returns to the button that opened it. Each webmail option says "(opens in a new tab)" to screen readers.
4. **If copying fails** (some browsers block it), the chooser stays open with the text selected in a box, so the reader can copy it by hand.
5. **Coloured letter tiles** (G, Y!, O), never company logos: logos are trademarks (Andrew, 8 Nov 2026). The tiles are dark enough for white letters to pass WCAG 2.2 AA contrast (Gmail `#C5221F`, Yahoo `#6001D2`, Outlook `#0067B8`).
6. **No inline `onclick`.** Buttons carry `data-` attributes; one listener on the page handles them, so the page works under a strict Content Security Policy.

## 3. CSS

Add to the page's `<style>` block. It uses the GPS-AI tokens from `gps-ai-html-design-system`, with the token's value as a fallback so it still works on a page without them.

```css
/* Email chooser (gps-ai-contact-and-cta-standards, Reference 02) */
.em-modal { position: fixed; inset: 0; z-index: 1000; display: flex; align-items: center; justify-content: center; padding: 16px; }
.em-backdrop { position: absolute; inset: 0; background: rgba(31,56,100,0.65); }
.em-box { box-sizing: border-box; position: relative; width: 100%; max-width: 400px; max-height: calc(100vh - 32px); overflow-y: auto; background: var(--white, #FFFFFF); border-radius: var(--radius-lg, 8px); box-shadow: 0 12px 32px rgba(0,0,0,0.2); padding: 24px; font-family: var(--font-primary, 'Barlow', sans-serif); }
.em-eyebrow { margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--teal, #007C8A); }
.em-box h2 { margin: 4px 0; font-size: 20px; font-weight: 900; color: var(--navy, #1F3864); }
.em-addr, .em-subj { margin: 0; font-size: 14px; color: var(--muted, #64748B); word-break: break-all; }
.em-close { position: absolute; top: 12px; right: 12px; width: 44px; height: 44px; border-radius: 22px; border: 2px solid var(--rule, #DDE3EC); background: transparent; color: var(--navy, #1F3864); font-size: 20px; cursor: pointer; }
.em-opts { display: flex; flex-direction: column; gap: 8px; margin-top: 16px; }
.em-opt { box-sizing: border-box; display: flex; align-items: center; gap: 12px; width: 100%; min-height: 48px; padding: 0 16px; border: 2px solid var(--rule, #DDE3EC); border-radius: var(--radius-md, 4px); background: var(--white, #FFFFFF); font: inherit; font-size: 15px; font-weight: 700; color: var(--navy, #1F3864); text-decoration: none; text-align: left; cursor: pointer; }
.em-opt:hover, .em-opt:focus-visible { border-color: var(--teal, #007C8A); color: var(--teal, #007C8A); }
.em-icon { flex: none; width: 24px; height: 24px; border-radius: 4px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 800; color: var(--navy, #1F3864); }
.em-gmail { background: #C5221F; color: #FFFFFF; }
.em-yahoo { background: #6001D2; color: #FFFFFF; }
.em-outlook { background: #0067B8; color: #FFFFFF; }
.em-cancel { min-height: 44px; border: 0; background: transparent; font: inherit; font-size: 14px; color: var(--muted, #64748B); cursor: pointer; }
.em-cancel:hover { color: var(--navy, #1F3864); }
.em-fail { display: flex; flex-direction: column; gap: 8px; font-size: 14px; font-weight: 700; color: var(--navy, #1F3864); }
.em-fail input { width: 100%; min-height: 44px; padding: 0 12px; border: 2px solid var(--teal, #007C8A); border-radius: var(--radius-md, 4px); font: inherit; font-size: 16px; box-sizing: border-box; }
.em-toast[hidden] { display: none; }
.em-toast { position: fixed; left: 50%; bottom: 24px; transform: translateX(-50%); background: var(--navy, #1F3864); color: var(--white, #FFFFFF); padding: 12px 20px; border-radius: var(--radius-md, 4px); font-weight: 700; z-index: 1001; }
.sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0; }
@media (max-width: 480px) { .em-modal { align-items: flex-end; padding: 0; } .em-box { max-height: 92vh; border-radius: var(--radius-lg, 8px) var(--radius-lg, 8px) 0 0; } }
@media print { .em-modal, .em-toast { display: none !important; } }
```

**Touch screens.** Also include the touch block from `gps-ai-html-design-system` (`references/responsive.md`: the `@media (hover: none) and (pointer: coarse)` block in its master or minimum responsive block). It supplies the `.em-opt` hover reset and tap feedback, so an option does not stay highlighted after a tap. Those two rules live in the design system, not here, so the two copies cannot drift; brand QA checks for them (H4).

## 4. JavaScript

Add once, inside the page's `<script>` block (or its one script file). Nothing else is needed: no HTML block, because the chooser builds itself when opened.

```javascript
/* Email chooser (gps-ai-contact-and-cta-standards, Reference 02). Never a bare mailto. */
(function () {
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  let ctx = null, opener = null;

  async function copyText(text) {
    try { await navigator.clipboard.writeText(text); return true; } catch (e) { /* older browsers: below */ }
    try {
      const ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;opacity:0;top:0;left:0';
      document.body.appendChild(ta); ta.select(); const ok = document.execCommand('copy'); ta.remove(); return ok;
    } catch (e) { return false; }
  }
  // One status area, made once, so screen readers announce each message and messages never stack.
  let status = null, statusTimer = null;
  function toast(text) {
    if (!status) {
      status = document.createElement('div');
      status.className = 'em-toast'; status.setAttribute('role', 'status'); status.hidden = true;
      document.body.appendChild(status);
    }
    clearTimeout(statusTimer);
    status.textContent = ''; status.hidden = false;
    setTimeout(() => { status.textContent = text; }, 50);
    statusTimer = setTimeout(() => { status.hidden = true; status.textContent = ''; }, 2500);
  }
  function close(restore) {
    const m = document.querySelector('.em-modal');
    if (!m) return;
    m.remove(); document.body.style.overflow = '';
    if (restore !== false && opener && opener.focus) opener.focus();
  }
  // The address comes from Reference 01's CONTACT block on the page; a button may name another with data-to.
  const defaultTo = () => (typeof CONTACT !== 'undefined' && CONTACT.email) || '';
  function open(arg, oldSubject) {
    // Also accepts the old call, openEmail(address, subject), so pages built before 2.3 keep working.
    if (typeof arg === 'string') arg = { to: arg, subject: oldSubject || '' };
    const { to = defaultTo(), subject = '', body = '', failed = '' } = arg || {};
    close(false);
    if (!failed) opener = document.activeElement;
    ctx = { to, subject, body };
    const e = encodeURIComponent;
    // The query after the address: the subject (Gmail calls it su) and the message, each only when there is one.
    const q = (key) => [subject ? key + '=' + e(subject) : '', body ? 'body=' + e(body) : ''].filter(Boolean).map((x) => '&' + x).join('');
    const opts = [
      ['Gmail', 'G', 'em-gmail', 'https://mail.google.com/mail/?view=cm&fs=1&to=' + e(to) + q('su')],
      ['Yahoo Mail', 'Y!', 'em-yahoo', 'https://compose.mail.yahoo.com/?to=' + e(to) + q('subject')],
      ['Outlook.com', 'O', 'em-outlook', 'https://outlook.live.com/mail/0/deeplink/compose?to=' + e(to) + q('subject')]
    ];
    const m = document.createElement('div');
    m.className = 'em-modal';
    m.innerHTML = '<div class="em-backdrop" data-action="email-close"></div>'
      + '<div class="em-box" role="dialog" aria-modal="true" aria-labelledby="em-h">'
      + '<p class="em-eyebrow">Send an email</p><h2 id="em-h">Send email via...</h2>'
      + '<p class="em-addr">' + esc(to) + '</p>' + (subject ? '<p class="em-subj">Subject: ' + esc(subject) + '</p>' : '')
      + '<button type="button" class="em-close" data-action="email-close" aria-label="Close">&times;</button>'
      + '<div class="em-opts">'
      + (failed ? '<label class="em-fail">Your browser would not copy it. Copy it by hand: it is selected below (Ctrl+C, or Cmd+C on a Mac).<input type="text" readonly value="' + esc(failed) + '" data-em-select></label>' : '')
      + opts.map(([label, icon, cls, href]) => '<a class="em-opt" href="' + esc(href) + '" target="_blank" rel="noopener noreferrer" data-action="email-close"><span class="em-icon ' + cls + '" aria-hidden="true">' + esc(icon) + '</span>' + esc(label) + '<span class="sr-only"> (opens in a new tab)</span></a>').join('')
      + '<a class="em-opt" href="' + esc('mailto:' + to + q('subject').replace('&', '?')) + '" data-action="email-close"><span class="em-icon" aria-hidden="true">&#9993;</span>Default mail app</a>'
      + '<button type="button" class="em-opt" data-action="email-copy" data-copy="' + esc(to) + '" data-done="Email address copied"><span class="em-icon" aria-hidden="true">&#10697;</span>Copy email address</button>'
      + (subject ? '<button type="button" class="em-opt" data-action="email-copy" data-copy="' + esc(subject) + '" data-done="Subject line copied"><span class="em-icon" aria-hidden="true">&#10697;</span>Copy subject line</button>' : '')
      + '<button type="button" class="em-cancel" data-action="email-close">Cancel</button>'
      + '</div></div>';
    document.body.appendChild(m);
    document.body.style.overflow = 'hidden';
    const sel = m.querySelector('[data-em-select]');
    if (sel) { sel.focus(); sel.select(); } else m.querySelector('.em-opt').focus();
  }

  document.addEventListener('click', async (ev) => {
    const el = ev.target.closest('[data-action^="email"]');
    if (!el) return;
    const a = el.dataset.action;
    if (a === 'email') { ev.preventDefault(); open({ to: el.dataset.to || defaultTo(), subject: el.dataset.subject || '', body: el.dataset.body || '' }); }
    else if (a === 'email-close') close();          // links still open their app or tab; the chooser just closes
    else if (a === 'email-copy') {
      // If the browser will not copy, keep the chooser open with the text selected, to copy by hand.
      if (await copyText(el.dataset.copy)) { close(); toast(el.dataset.done); } else open(Object.assign({}, ctx, { failed: el.dataset.copy }));
    }
  });
  document.addEventListener('keydown', (ev) => {
    const m = document.querySelector('.em-modal');
    if (!m) return;
    if (ev.key === 'Escape') { close(); return; }
    if (ev.key !== 'Tab') return;
    // Keep the keyboard inside the chooser while it is open.
    const f = [...m.querySelectorAll('a[href], button, input')].filter((x) => x.offsetParent !== null);
    if (!f.length) return;
    if (ev.shiftKey && document.activeElement === f[0]) { ev.preventDefault(); f[f.length - 1].focus(); }
    else if (!ev.shiftKey && document.activeElement === f[f.length - 1]) { ev.preventDefault(); f[0].focus(); }
  });
  window.openEmail = open;   // for subjects worked out in code, e.g. openEmail({ subject: 'AI Matrix - ' + qd.name })
  window.closeEmail = close;
})();
```

## 5. Using it on a page

Every email link is a button with `data-action="email"`. The page must include Reference 01's `CONTACT` block; the chooser takes the address from `CONTACT.email`, so the address is never typed into a button. (Add `data-to` only for a different address, copied from Reference 01.)

```html
<!-- In a sentence -->
<button type="button" class="inline-email-btn" data-action="email"
        data-subject="Question about the AI Matrix">Email Andrew</button>

<!-- As a secondary call to action (outline style; the booking button stays primary: SKILL.md Section 3) -->
<button type="button" class="btn btn-outline-teal" data-action="email"
        data-subject="AI Matrix - Discovery Conversation"
        data-body="I've just finished the AI Matrix and would like to talk about my results.">Email Andrew</button>
```

For a subject worked out in code (a result band, a quadrant), call `openEmail({ subject, body })` from the page's own script. The old call `openEmail(CONTACT.email, 'Subject')` still works, so pages built before version 2.3 keep working; new pages use the button pattern above.

**A page with its own `data-action` handler** (a single-page app such as the member hub): plug the chooser into that handler instead of adding a second listener, as the hub's `src/app.js` does. Keep the chooser's `email`, `email-copy` and close actions as they are here.

**Inline email button styles** for a page that has none:

```css
.inline-email-btn { background: none; border: none; cursor: pointer; padding: 0; font: inherit; color: var(--teal, #007C8A); font-weight: 700; text-decoration: underline; }
.inline-email-btn:hover { color: var(--navy, #1F3864); }
/* On a light callout, teal falls just under 4.5:1: use navy. On a navy banner, teal is only 2.35:1: use the light navy. */
.callout .inline-email-btn { color: var(--navy, #1F3864); }
.hero .inline-email-btn { color: var(--navy-lt, #EAF0F8); text-decoration-color: rgba(234,240,248,0.5); }
```

## 6. Subject line and message conventions

Subject lines are pre-filled and land in Andrew's inbox: make them say the context at a glance. Never blank, never just "Hello" or "Enquiry".

| Context | Subject line |
|---|---|
| Matrix results, any quadrant | `AI Matrix - [Quadrant Name]` |
| Matrix results, set in code | `'AI Matrix - ' + qd.name` |
| General workshop or tool enquiry | `GPS-AI Enquiry` |
| ISO 42001 | `ISO 42001 - Enquiry` |
| Workshop booking (when not using Calendly) | `Workshop Enquiry` |
| Proposal follow-up | `Re: [Proposal Title]` |
| A question part-way through a tool | `Question about [Tool Name]` |

**The message** (`data-body`) is optional. Use it where it saves the reader typing the context (the result they got, the milestone and week they are writing about). One or two plain sentences in the reader's voice. Never put the reader's own answers, scores or personal details into it unless they can see and edit them first: webmail opens the text for them to change, but it should never surprise them.

## 7. On the GPS-AI site templates

The public site template (`src/site.js`, `src/layout.html`, `src/styles.css`) and the member hub template (`src/app.js`, `src/static/assets/styles.css`) each ship a chooser wired into the site. On a template site, change neither the site's copy nor this one to match the other: a change to how the chooser works goes into the template through `gps-ai-website-starter` (its `HARVEST.md`). As of 11 Nov 2026 the public template's chooser (v2.0) has the keyboard handling but is otherwise the older design: no message or "Copy subject line"; the old calling form and markup (`openEmail(subject)`, `#email-overlay`); the old tile colours (Gmail `#EA4335` is 3.92:1, below the AA minimum for white text); no "(opens in a new tab)" for screen readers; and a failed copy shown as a success. All are a HARVEST idea for the next public template version.

## 8. Known quirks

1. **Gmail and Outlook.com** need the reader to be signed in to that webmail in the same browser; otherwise they show a sign-in page first. That is expected; the other options cover everyone else.
2. **The default mail app** does nothing visible on a computer with no mail program set up. The copy options are the fallback.
3. **The hub template** narrows its chooser with the CSS `:has()` selector, which Firefox older than version 121 ignores (it shows the chooser 640 px wide; cosmetic, logged in the hub's `HARVEST.md`). This stand-alone version sets the width directly, so it has no such quirk.
