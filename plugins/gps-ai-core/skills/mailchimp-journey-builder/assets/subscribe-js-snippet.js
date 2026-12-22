// assets/subscribe-js-snippet.js
// Pattern 1 tag steps for a GPS-AI Netlify function feeding a Journey
// (Reference 06 Section 3). An illustration for reading and fixing
// functions during Mode D and E: the full, tested function is
// netlify-diagnostic-app-builder assets/subscribe-diagnostic.js, which
// owns all GPS-AI Netlify and Mailchimp code. If the two ever differ,
// that template wins.
//
// The calls run in order, each awaited:
//   Step 1   PUT member (upsert, no tags in the body)
//   Step 1b  PATCH status to subscribed if archived or non-subscribed (transactional);
//            never if unsubscribed or cleaned (netlify-diagnostic-app-builder template)
//   Step 2   clear the source tag and every band tag      (below)
//   Step 3   apply source, newsletter, diagnostic-taken and current band (below)
//            Pattern 4 (a sign-up with its own series, the default from 18 Dec 2026):
//            welcome-hold in place of the newsletter tag (06-gps-ai-defaults.md 3A)
//
// Why clear first: a "Tag added" Journey trigger only fires when the tag
// goes from absent to present, so a retest restarts the Journey only if
// Step 2 removed the source tag. Clearing every band keeps band tags
// exclusive. The newsletter and diagnostic-taken tags are never cleared.
//
// Left out here for brevity, but in the full template: clearing and
// applying experiment tags, and the persistent lead-magnet-diagnostic tag
// when the app is a lead magnet.

const APP_CODE       = '[appcode]';                 // reserve in Reference 06 Section 2A first
const SOURCE_TAG     = 'source-[product-slug]';
const NEWSLETTER_TAG = 'ai-business-newsletter';
const BAND_TAGS = {                                 // standard GPS-AI bands, app-prefixed
  aligning: `${APP_CODE}-aligning`,
  proving:  `${APP_CODE}-proving`,
  scaling:  `${APP_CODE}-scaling`,
};

async function postTags(base, headers, tags) {
  const res = await fetch(`${base}/tags`, { method: 'POST', headers, body: JSON.stringify({ tags }) });
  if (!res.ok) {                                    // the tags endpoint returns 204 on success
    const body = await res.json().catch(() => ({}));
    console.error('Tags call failed:', res.status, '| title:', body.title,
      '| detail:', body.detail, '| errors:', JSON.stringify(body.errors || []));
  }
  return res.ok;
}

const bandKey = String(band || '').toLowerCase();   // 'Aligning' -> 'aligning'
if (!BAND_TAGS[bandKey]) console.warn('Unrecognised band, no band tag applied:', band);

// Step 2: clear
await postTags(base, headers, [
  { name: SOURCE_TAG, status: 'inactive' },
  ...Object.values(BAND_TAGS).map(name => ({ name, status: 'inactive' })),
]);

// Step 3: apply
await postTags(base, headers, [
  { name: SOURCE_TAG,         status: 'active' },
  { name: NEWSLETTER_TAG,     status: 'active' },
  { name: 'diagnostic-taken', status: 'active' },
  ...(BAND_TAGS[bandKey] ? [{ name: BAND_TAGS[bandKey], status: 'active' }] : []),
]);
