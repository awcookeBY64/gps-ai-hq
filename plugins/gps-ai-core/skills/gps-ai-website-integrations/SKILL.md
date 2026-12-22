---
name: "gps-ai-website-integrations"
description: "Sets up, takes live and fixes the outside tools in a GPS-AI site (any named learning sprint, event, webinar or offer site): Stripe (save a card or pay now), charge day, refunds, Mailchimp tagging and consent, Netlify Forms, Zoom registration and series, Calendly, GA4 and Clarity IDs, partner links, discount codes, environment variables and keys. Use for \"switch Stripe to live for cohort 2\", \"refund a participant's enrolment\", \"add a partner link for Premiumisation\", \"the sprint sign-up form works but the contact isn't tagged\", \"set up Zoom registration\", \"add Clarity to the site\". For Zoom registration or refunds on a GPS-AI site use this, not zoom-plugin skills or small-business:ticket-deflector. Not for testing before opening (gps-ai-website-testing), pages or words (gps-ai-public-site-builder), hub sign-in (gps-ai-member-hub-builder), tags and Journeys (mailchimp-journey-builder), diagnostic or lead magnet apps (netlify-diagnostic-app-builder) or webinar reminders (gps-ai-webinar-production-line)."
---

# GPS-AI Website Integrations

Scope: deliver what was asked at the scope asked; if a better approach exists, say so in a line and carry on.

The outside tools on a GPS-AI site (Stripe, Mailchimp, Netlify Forms, Zoom, Calendly, GA4, Clarity, partner links and codes) are where small mistakes cost real money or lose real people. This skill sets each one up the same proven way, switches it to live only after a test, and knows the problems already met.

Analogy for Andrew: the site is the shop; these tools are the till, the mailing list and the booking diary. This skill wires them in, tests them with play money, then swaps in the real till roll.

A **GPS-AI site** is any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates (`gps-ai-website-starter`). The public site template (v2.0, 8 November 2026) does the wiring in code already; most work here is settings, facts and checks, not new code. **The site's own README is the final word** on its tags, settings and set-up clicks: read it rather than memory. Older hand-built sites (for example the AI Rollout Sprint public site) wire things differently: read their own README and functions.

## Which tool, which reference

| Request is about | Read |
|---|---|
| Taking payment, saving cards, charge day, refunds, cancellations, receipts | `references/stripe.md` |
| Tags from registration, recording or enrolment forms, a tag not appearing, who gets emails (consent and opt-outs), the newsletter tick | `references/mailchimp-wiring.md` |
| Backup copies of sign-ups, form detection, form alerts, flagged entries | `references/netlify-forms.md` |
| Zoom registration link, joining link, the Zoom route, recurring series, pausing registration | `references/zoom.md` |
| Partner links (`?ref=`), discount codes, commission | `references/partners-and-codes.md` |
| GA4, Clarity, Calendly, security headers when a tool is added | `references/analytics-and-calendly.md` |
| Any key or setting in Netlify (names, contexts, the functions region, the rebuild rule) | `references/environment-variables.md` |

## The pattern for every tool

1. **Facts in the facts file, secrets in Netlify.** Anything that is a fact (a code, a price, a Zoom registration link, an analytics ID, a partner) goes in `src/site.json` (or `programme.json` for a hub) and nowhere else. Anything secret (an API key) goes only in Netlify environment variables, pasted by Andrew. Never ask for, type or store a key.
2. **Set up on the practice copy first** (any address with `--` in it, for example `preview--name.netlify.app`). Test keys there; the live key only in Production.
3. **Prove it** with `gps-ai-website-testing` (its test scripts and clean-up), using `+test` addresses only.
4. **Switch to live** only after the test passes and Andrew says yes; then a new deploy (settings apply only after one) and the live check with `gps-ai-website-publish-and-verify`, which also confirms the functions run in Sydney.
5. **Record it.** New or changed facts go to Part 2 of the site's Notion page through `gps-ai-website-project-page`; new tags go to the register in `mailchimp-journey-builder`.

## Rules

1. **Mailchimp tags start real emails.** Practice copies share the real audience, and a tag can start a live Journey. Every tag prefix is registered with `mailchimp-journey-builder` before the first sign-up; rehearsal sites use a `zz-` prefix that no Journey may listen to. Before the first rehearsal form, prove that no Journey listens to the rehearsal tags.
2. **The live Stripe key never runs on a practice copy**, and the template refuses it. A test key on the live site is not used either (the person is followed up by hand), except on a rehearsal site (`zz-` prefix).
3. **Never enter a real card in a test**, and never a test card unless Stripe's page shows its test label.
4. **Every change to a key or setting needs a new deploy** before it works, the functions region included. Rebuild as `gps-ai-website-publish-and-verify` says: an empty commit to `preview`, and to a live `main` only with Andrew's yes. Functions run in Sydney: Australian data stays in Australia (Andrew, 6 Nov 2026; `references/environment-variables.md`).
5. **Know which site before touching anything.** If the request does not name the site, or it could be a rehearsal (`zz-` prefix) or a live site, ask Andrew which one. Live sites in use are changed only in a chat about that site; if a fix for one turns up elsewhere, stop and tell Andrew.
6. **Money and people's records**: refunds, charges and deleting customers (a live-mode test customer included) are Andrew's clicks after his explicit yes; Claude prepares the list and the steps.
7. **If a step fails twice, stop** and explain in plain words what happened, with options.
8. **Who gets emails is Andrew's decision.** The consent wording and contact-status rules in `references/mailchimp-wiring.md` are his recorded decisions, not legal advice; the newsletter tick still waits for his legal check. Never change who is emailed, or add someone by hand, without his yes.
9. Andrew is not technical: one hands-on step at a time, exact clicks, what he should see. British English, plain words.
10. **Someone who unsubscribed earlier is never told "something went wrong"** (Andrew, 2 Dec 2026, after a director was turned away from the ADM board briefing form on 30 Nov). Mailchimp answers such a sign-up with a 400 "Member In Compliance State" (unsubscribed, bounced or complained). On every GPS-AI form, including older hand-built sites such as the ADM public site, that answer must (a) show this approved message, adapted only for the form's purpose: "We couldn't add this email address. It looks like it was unsubscribed from our mailing list at some point, so our system can't add it back automatically. We've passed your details to Andrew, and he'll email you the joining details (or the recording) himself. If you'd rather, you can also email Andrew directly." with "email Andrew directly" linking to the email chooser; (b) get the person's details to Andrew automatically, as a flagged Netlify Forms entry ("unsubscribed earlier") with Netlify's email notification to Andrew switched on, so he follows up the same day; (c) write no tags and never re-subscribe them. Do not offer the newsletter sign-up page as a way back in from an event or recording form: it asks for wider consent than the form promised. Andrew follows up personally instead.

## Hand-offs

- `mailchimp-journey-builder`: tag naming rules, the tag register, which Journey a tag starts (ask before adding any tag by hand), merge fields, and the recording Journey a site needs before it goes live.
- `gps-ai-website-testing`: test scripts, test identities, the go/no-go check, clean-up, Workflow 5 "nobody missed" (Netlify Forms against Mailchimp and Stripe, and what each flagged entry needs), and Workflow 4's once-per-cohort email check (after enrolment closes, before hub invitations).
- `gps-ai-website-publish-and-verify`: publishing, the rebuild after a setting change, and the live check (including the Sydney functions region).
- `gps-ai-website-project-page`: recording facts in Part 2 and the change ripple for copies outside the site.
- `gps-ai-public-site-builder`: the page around a form or button (words, layout, routes); adding online payment to a site starts there, and Stripe itself is set up here.
- `gps-ai-webinar-production-line`: the webinar's registration route (its Session Spec), reminder emails (on the Zoom route, carrying the Zoom registration link) and the recording plan.
- `gps-ai-contact-and-cta-standards`: the Calendly link's wording and placement.
- `gps-ai-member-hub-builder`: hub sign-in (Netlify Identity) and stored data (Netlify Blobs); the hub needs no keys.
- `gps-ai-html-design-system`: the analytics code block itself.

## Skill record

- Version: 2.3 (14 November 2026)
- Optimised for: Opus 5.5 and Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 4 wrap-up)
- Built from: AI Rollout Sprint public site (Stripe setup mode, Mailchimp tags, Netlify Forms, Zoom, partners, Sept to Oct 2026) and the public site template v2.0 (8 November 2026)
- Full history: Notion > Skills Register > gps-ai-website-integrations
- Recent changes (last 3):
  - 2.3 (14 Nov 2026): `references/netlify-forms.md`: form alerts come from `formresponses@netlify.com` to the Netlify login (andrew@growthandprofit.coach); a Gmail filter there forwards them to Andrew's main inbox for every site, so nothing is set per site (Andrew, 14 Nov 2026, P26-044 Phase 3 tools chat)
  - 2.2 (11 Nov 2026): Stripe watch-out 6 points to testing Workflow 4's once-per-cohort email check (Andrew's decision, 11 Nov) instead of calling it proposed; stale sprint wording: description example says partner link (codes retired 10 Nov), "founding sprint" becomes the AI Rollout Sprint, newest Stripe Pack, live field `charge_on_19_feb_aud`; charge day and the email check say how to find customers on a hand-built site; a missing `enrolled` tag is added only after a status check; the hand-off to testing names the email check
  - 2.1 (11 Nov 2026): Zoom: the site's own registration has no pause switch in template v2.0 (closes when the event ends; a pause switch is a template idea for HARVEST); reminder points to the webinar skill's ZOOMLINK value and the skipped day-of reminder on the Zoom route; partners: stale Shifft example removed, partner facts read from the site's facts file and Notion page, code steps only on sites that use codes, code-decides-a-clash kept for those sites; commission worked out on the GST-exclusive amount (it was on the GST-inclusive amount)