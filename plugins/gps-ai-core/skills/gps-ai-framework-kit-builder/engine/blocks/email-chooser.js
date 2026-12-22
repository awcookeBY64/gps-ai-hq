/* COPIED VERBATIM from contact standards Reference 02 s4. Do not edit here: change the source skill, then re-copy. */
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
