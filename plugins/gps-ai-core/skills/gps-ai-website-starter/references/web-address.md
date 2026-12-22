# A custom web address (domain, DNS and SSL)

Read when a GPS-AI site should use its own address instead of `<name>.netlify.app`.

## Before starting

1. Agree the address with Andrew (for example `workshop.gps-ai.com.au`). A part-address like this (a subdomain) is simplest: one DNS record, no change to the main gps-ai.com.au site.
2. Ask Andrew where the domain is managed (the company he pays for `gps-ai.com.au`). Do not guess; the clicks differ by host.
3. For a hub: confirm no certificate has been issued yet. Certificates print `hubUrl` as a QR code, so earlier certificates would point to the old address (Netlify keeps the old address working, but the printed link changes).

## Steps

1. **Andrew, in Netlify:** the project, **Domain management**, **Add a domain**, type the address, **Verify**, **Add domain**. Netlify then shows the DNS record it needs (usually a CNAME record pointing to `<name>.netlify.app`).
2. **Andrew, at the domain host:** add that record exactly as Netlify shows it. Claude gives him the three values to copy (type, name, value), one at a time.
3. **Wait.** It can take from minutes to a few hours. Netlify then shows the domain as verified and issues the certificate (the padlock, SSL) automatically under **HTTPS**.
4. **Claude checks** the new address opens with the padlock, `/version.txt` shows the current version, and the old `.netlify.app` address still works.
5. **Claude updates the facts file**: `site.liveUrl` (public) or `hubUrl` (hub), runs the tests and publishes through `gps-ai-website-publish-and-verify`. Search details, share images and certificate QR codes follow.
6. **Settings that name the address** (hand each to its owner). With a custom address, the rule that the Netlify project name matches `liveUrl` or `hubUrl` gives way to the custom address: QR codes and search details now follow the new address.
   1. Stripe success and cancel pages follow the address the person is on; nothing to change (`gps-ai-website-integrations` confirms with a test).
   2. Hub Identity email templates use `{{ .SiteURL }}`; check one invitation in a private window (`gps-ai-member-hub-builder`).
   3. Links to the site elsewhere (emails, partner packs, the public site's `links.hub`) are on the project page's Materials list: `gps-ai-website-project-page` runs the change ripple.

## If it does not work after a few hours

Ask Andrew for a screenshot of the Netlify **Domain management** panel and of the record at the host. The usual causes are a typo in the record, the record added to the wrong domain, or an old record for the same name still there. If it fails twice, stop and explain.
