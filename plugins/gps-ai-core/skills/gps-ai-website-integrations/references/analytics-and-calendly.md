# GA4, Clarity, Calendly and security headers

Read when adding or changing analytics or a booking link on a GPS-AI site, or adding any outside tool that runs in the visitor's browser.

## GA4 and Clarity

- IDs live in `site.json` `analytics` (`ga4Id`, `clarityId`) or the hub's `programme.json`. Empty means off.
- The code block itself is owned by `gps-ai-html-design-system`; the template's build writes it from the IDs, so nothing is pasted into pages.
- The build also writes the security headers (`_headers`, Content Security Policy) to allow exactly the addresses each tool needs, and only when its ID is set. Adding an ID therefore needs no header work.
- Clarity on a hub masks the whole page (participants' work is never recorded).
- Getting the IDs: GA4, **Admin**, **Data streams**, the web stream, **Measurement ID** (`G-...`); Clarity, the project, **Settings**, **Overview**, **Project ID**. GPS-AI uses one GA4 property per kind of site; ask Andrew which one before creating a new one.
- After publishing, check the tool receives a visit (GA4 **Realtime**; Clarity **Recordings** after about two hours) and that the browser console shows no blocked requests.

## Calendly

- The discovery call link is in `site.json` `links.calendly`; its wording and placement follow `gps-ai-contact-and-cta-standards`.
- A plain link needs no header change. An embedded Calendly widget does: see below.

## Adding a tool the template does not know

Any script, frame or font from a new address is blocked by the security headers until allowed.
1. List the addresses the tool needs (its documentation's Content Security Policy section).
2. Add them in the site's `scripts/build.mjs`, next to the existing GA4 and Clarity lists, switched on by a fact in the facts file, so the header changes only when the tool is in use.
3. Run `npm test`, check the practice copy's browser console shows nothing blocked, publish.
4. If the tool would help every site, log it in the template's `HARVEST.md` (`gps-ai-website-starter`).

## Watch-out

GA4 in some regions sends to `regionN.google-analytics.com` addresses beyond the one in the template's list (open Minor). If GA4 shows no data and the console shows a blocked GA address, add a wildcard `https://*.google-analytics.com` to the connect list and log it in HARVEST.
