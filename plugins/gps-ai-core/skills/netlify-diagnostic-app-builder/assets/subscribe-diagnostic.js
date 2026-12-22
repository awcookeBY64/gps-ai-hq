// GPS-AI Diagnostic App - Netlify Function: subscribe.js
// Template v4.0 (8 October 2026) - netlify-diagnostic-app-builder
// Place at: netlify/functions/subscribe.js   (rename the file, e.g. subscribe-v2.js,
// only to escape a stuck function on a Netlify Drop site - see failure-modes.md F13)
//
// App: [APP NAME]   Short code: [appcode]  (reserve it first in
// mailchimp-journey-builder references/06-gps-ai-defaults.md Section 2A)
//
// Netlify environment variables (scope: Functions). Exact names, no fallbacks:
//   MAILCHIMP_API_KEY   MAILCHIMP_LIST_ID   MAILCHIMP_DC
//
// Before first deploy: in Mailchimp, create every tag below (lowercase-hyphenated),
// create the merge fields [APPCODE]SCORE and [APPCODE]TIER, and make sure FNAME and
// LNAME are NOT marked Required on the audience.
//
// Order of calls (sequential - never in parallel):
//   1  PUT member (upsert, no tags in the body), three-attempt FNAME strategy
//   1b PATCH status to subscribed if the contact was archived or non-subscribed
//      (transactional); never if unsubscribed or cleaned
//   2  POST /tags - source, every band and every experiment tag inactive, so on a
//      retest the Journey trigger sees a fresh "tag added" (newsletter and
//      diagnostic-taken are never cleared)
//   3  POST /tags - source, welcome-hold (or the newsletter tag, see HAS_SERIES),
//      diagnostic-taken, any type tag, the chosen experiment and the current band
//      active (all other bands stay inactive)
// Email order (Andrew, 18 Dec 2026): the app's own series first, then the GPS-AI
// welcome, then the newsletter. This matches mailchimp-journey-builder
// references/06-gps-ai-defaults.md Section 3A, Pattern 4 (Pattern 1 if HAS_SERIES is false).

const crypto = require('crypto');

// ---- App configuration (change per app) -------------------------------------
const APP_CODE      = '[appcode]';                   // e.g. 'kva'
const MF_SCORE      = '[APPCODE]SCORE';              // e.g. 'KVASCORE' (max 10 characters)
const MF_TIER       = '[APPCODE]TIER';               // e.g. 'KVATIER'
const SOURCE_TAG    = 'source-[app-slug]';          // the usual Journey trigger
const NEWSLETTER_TAG = 'ai-business-newsletter';      // never cleared
const HAS_SERIES    = true;                         // the app has its own follow-up Journey (the usual case):
                                                      // add welcome-hold now; the welcome adds the newsletter tag later.
                                                      // false only for a form with no series of its own (Pattern 1)
const WELCOME_HOLD_TAG = 'welcome-hold';              // never cleared here; the series' last step swaps it for welcome-ready
const PERSISTENT_TAGS = ['diagnostic-taken'];         // add 'lead-magnet-diagnostic' when the
                                                      // app is a lead magnet (lead-magnet-builder Ref 09 Section I)
const BAND_TAGS = {                                   // standard GPS-AI bands (Ref 09 Section D);
  aligning: `${APP_CODE}-aligning`,                   // use the tag prefix recorded for this app
  proving:  `${APP_CODE}-proving`,                    // in the app code register
  scaling:  `${APP_CODE}-scaling`,
};
const EXPERIMENT_TAGS = {                             // leave empty {} if the app has no experiments
  // correspondence: 'exp-client-correspondence',
};
// ------------------------------------------------------------------------------

const json = (statusCode, payload) => ({
  statusCode,
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(payload),
});

async function mcError(label, res) {
  const body = await res.json().catch(() => ({}));
  console.error(`${label} failed:`, res.status,
    '| title:', body.title, '| detail:', body.detail,
    '| errors:', JSON.stringify(body.errors || []));
  return body;
}

function cleanName(raw) {
  const s = String(raw || '').trim().replace(/[^A-Za-zÀ-ɏ .'-]/g, '').slice(0, 50);
  return s.length >= 3 ? s : '';
}

const OPTED_OUT_TITLES = ['Member In Compliance State', 'Forgotten Email Not Subscribed'];

exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { ok: false, error: 'Method not allowed' });

  let input;
  try { input = JSON.parse(event.body || '{}'); } catch { return json(400, { ok: false, error: 'Invalid JSON' }); }

  const { name, email, score, band, experiment } = input;
  const company = input.company ?? '';
  const bandKey = band ? String(band).toLowerCase() : '';
  if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254) {
    return json(400, { ok: false, error: 'Invalid email' });
  }
  if (String(company).length > 150) return json(400, { ok: false, error: 'Input too long' });

  const apiKey = process.env.MAILCHIMP_API_KEY;
  const listId = process.env.MAILCHIMP_LIST_ID;
  const dc     = process.env.MAILCHIMP_DC;
  if (!apiKey || !listId || !dc) {
    console.error('Missing Mailchimp env vars: need MAILCHIMP_API_KEY, MAILCHIMP_LIST_ID, MAILCHIMP_DC');
    return json(500, { ok: false, error: 'Config error' });
  }

  const headers = {
    Authorization: `Basic ${Buffer.from(`anystring:${apiKey}`).toString('base64')}`,
    'Content-Type': 'application/json',
  };
  const addr = email.toLowerCase().trim();
  const hash = crypto.createHash('md5').update(addr).digest('hex');
  const base = `https://${dc}.api.mailchimp.com/3.0/lists/${listId}/members/${hash}`;

  const resultFields = {};
  if (score !== undefined && score !== null) resultFields[MF_SCORE] = String(score);
  if (band) resultFields[MF_TIER] = String(band);
  const commonFields = { COMPANY: String(company).trim(), ...resultFields };

  // Step 1 - PUT upsert with the three-attempt FNAME strategy
  // A name under 3 letters is left out of attempt A, never sent as a space first, so a
  // returning contact's saved first name is not blanked (18 Dec 2026).
  const fname = cleanName(name);
  const attempts = [
    fname ? { FNAME: fname, ...commonFields } : { ...commonFields }, // A: cleaned name (or the other fields only)
    { FNAME: ' ', ...commonFields },                   // B: single space, only if A was rejected
    null,                                              // C: no merge fields at all
  ];

  let member = null;
  let usedNoFields = false;
  for (const mf of attempts) {
    const body = { email_address: addr, status_if_new: 'subscribed' };
    if (mf) body.merge_fields = mf;
    const res = await fetch(base, { method: 'PUT', headers, body: JSON.stringify(body) });
    if (res.status === 429) return json(429, { ok: false, retryAfter: parseInt(res.headers.get('Retry-After') || '60', 10) });
    if (res.ok) { member = await res.json(); usedNoFields = !mf; break; }
    // (attempt A with no FNAME counts as a normal save, so no warning for a short name)
    const err = await mcError('Step 1 PUT', res);
    if (OPTED_OUT_TITLES.includes(err.title)) {
      console.log('Contact unsubscribed earlier or deleted (' + err.title + ') - no re-subscribe, no tags');
      return json(200, { ok: true, optedOut: true });   // the page tells the truth and alerts Andrew
    }
  }
  if (!member) return json(200, { ok: true, warning: 'Saved locally; Mailchimp update failed' });
  console.log('Step 1 PUT 200, status:', member.status);

  // Never re-subscribe someone who unsubscribed or bounced (Spam Act 2003)
  if (member.status === 'unsubscribed' || member.status === 'cleaned') {
    console.log('Contact is ' + member.status + ' - no re-subscribe, no tags applied');
    return json(200, { ok: true, optedOut: true });     // the page tells the truth and alerts Andrew
  }

  // Step 1b - archived and non-subscribed ("transactional") contacts are not subscribed by
  // status_if_new, which only applies to brand-new contacts. The form's consent line is fresh,
  // express consent, so subscribe them; otherwise the Journey can never email them (18 Dec 2026).
  let subscribeWarning = '';
  if (member.status === 'archived' || member.status === 'transactional') {
    const was = member.status;
    const res = await fetch(base, { method: 'PATCH', headers, body: JSON.stringify({ status: 'subscribed' }) });
    if (!res.ok) {
      const err = await mcError('Step 1b PATCH', res);
      if (OPTED_OUT_TITLES.includes(err.title)) {          // they opted out before: never tag or re-add
        console.log('Step 1b refused (' + err.title + ') - treated as opted out, no tags');
        return json(200, { ok: true, optedOut: true });
      }
      subscribeWarning = 'Could not subscribe (' + was + ' contact)';
    }
    else console.log('Step 1b PATCH 200 (' + was + ' contact subscribed)');
  }

  // Step 2 - clear source, band and experiment tags (never newsletter or persistent tags)
  const clear = [SOURCE_TAG, ...Object.values(BAND_TAGS), ...Object.values(EXPERIMENT_TAGS)]
    .map(n => ({ name: n, status: 'inactive' }));
  const clearRes = await fetch(`${base}/tags`, { method: 'POST', headers, body: JSON.stringify({ tags: clear }) });
  if (!clearRes.ok) await mcError('Step 2 clear tags', clearRes);
  else console.log('Step 2 tags cleared', clearRes.status);

  // Step 3 - apply: source, welcome-hold (or newsletter), persistent, chosen experiment, current band
  const tags = [SOURCE_TAG, HAS_SERIES ? WELCOME_HOLD_TAG : NEWSLETTER_TAG, ...PERSISTENT_TAGS].map(n => ({ name: n, status: 'active' }));
  if (experiment && EXPERIMENT_TAGS[experiment]) tags.push({ name: EXPERIMENT_TAGS[experiment], status: 'active' });
  if (bandKey && Object.prototype.hasOwnProperty.call(BAND_TAGS, bandKey)) {
    tags.push({ name: BAND_TAGS[bandKey], status: 'active' });
  } else if (band) {
    console.warn('Unrecognised band - no band tag applied:', band);
  }
  const tagRes = await fetch(`${base}/tags`, { method: 'POST', headers, body: JSON.stringify({ tags }) });
  if (!tagRes.ok) {
    await mcError('Step 3 apply tags', tagRes);
    return json(200, { ok: true, warning: (subscribeWarning ? subscribeWarning + '; ' : 'Subscribed but ') + 'tagging failed' });
  }
  console.log('Step 3 tags applied', tagRes.status + ':', tags.map(t => t.name).join(', '));
  if (subscribeWarning) return json(200, { ok: true, warning: subscribeWarning });   // the page alerts Andrew
  if (usedNoFields) {
    console.warn('Saved without merge fields (attempt C): check Required fields and that', MF_SCORE, 'and', MF_TIER, 'exist');
    return json(200, { ok: true, warning: 'Contact saved without score or tier' });
  }
  return json(200, { ok: true });
};
