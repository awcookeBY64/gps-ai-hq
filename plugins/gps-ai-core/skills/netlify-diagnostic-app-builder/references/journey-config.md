# Journey checks for Netlify apps

The Netlify side of a Mailchimp Journey: what must be true in Mailchimp for an app's tags to start the right emails. Designing, writing, cloning and fully testing Journeys belongs to `mailchimp-journey-builder` (its references 02 to 05); account defaults are in `mailchimp-journey-builder/references/06-gps-ai-defaults.md`.

## Pre-launch checklist (every Journey an app feeds)

- [ ] Status: **Active** (green badge)
- [ ] Trigger: **"Contact tagged"** with the app's trigger tag, exact match
- [ ] Filter who can enter: **empty**
- [ ] First email schedule: **"Every day as soon as possible"**
- [ ] Re-entry: **on**, minimum **5 minutes**
- [ ] Gaps: **1 week** between emails in a diagnostic sequence; **none** for delivery-only Journeys
- [ ] Every tag the app applies already exists in Mailchimp (trigger tag, band tags, `welcome-hold`, `welcome-ready`, `ai-business-newsletter`)

## The two most common Journey failures

- **Journey paused.** It accepts tagged contacts silently and sends nothing. Check the badge first.
- **Re-entry off.** Each contact can enter once, ever, so every retest after the first looks broken.

## Analytics check before every deploy

Analytics belong to `gps-ai-html-design-system` (IDs, the head block and the CSP list). Before deploying, confirm:

- [ ] The GA4 block (Measurement ID `G-M5GSBDZSF5`) is in the `<head>` of `index.html` and of `thank-you.html` if there is one.
- [ ] The Microsoft Clarity block (Project ID `wzp681748c`) is in the same places.
- [ ] `netlify.toml` allows both in its Content Security Policy (copy `assets/netlify.toml`).
- [ ] After deploy, GA4's Realtime report shows the visit within about 30 seconds. Clarity takes up to 2 hours to show sessions.

`validate_app.py` checks the IDs and the CSP automatically (H1, H2, T2).
