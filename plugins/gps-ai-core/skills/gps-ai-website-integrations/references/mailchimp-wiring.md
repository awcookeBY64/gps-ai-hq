# Mailchimp wiring on GPS-AI sites

Read when a GPS-AI site's form should tag people in Mailchimp, a tag is not appearing, the question is who gets emails (consent and opt-outs), or the newsletter tick is in question. Tag naming rules, the tag register and the Journeys that start from tags belong to `mailchimp-journey-builder`; this file covers the site's side only.

## How the site writes tags

- One shared helper, `netlify/functions/lib/mailchimp.js`, adds or updates the contact and writes tags in one call. It never blocks a sign-up: if Mailchimp fails, the Netlify Forms copy still holds the person.
- Tags are built from `mailchimp.tagPrefix` in `site.json`. **The site's README lists them all under "Mailchimp tags"**: read it rather than memory, because the list grows with each template version. On template v2.0, three are easy to miss: `<prefix>-ref-test` (`?ref=test` gets its own tag; any other unknown `?ref=` shares `<prefix>-ref-other`), `<prefix>-recording` (the "Get the recording" form) and the newsletter tag `mailchimp.newsletterTag` (when `registration.newsletter` is `true`). No Journey may start from `<prefix>-enrol-manual`.
- Netlify Forms backup copies are named `<prefix>-registration`, `<prefix>-recording` and `<prefix>-enrolment` (`netlify-forms.md`).

## Who gets emails (template v2.0)

Andrew's decisions (6 and 7 Nov 2026), built into `lib/mailchimp.js`. They are not legal advice.

1. **A new contact who ticks the consent box** is added as Subscribed for the site's own emails.
2. **A contact Mailchimp lists as Non-subscribed** who ticks the box is set to Subscribed: fresh, express consent. If Mailchimp will not subscribe them, nothing is written and the registration is flagged "needs adding to Mailchimp" (the log says "Non-subscribed contact could not be subscribed").
3. **Anyone who unsubscribed keeps the opt-out** (Spam Act 2003), including an archived contact Mailchimp will not take back. Registration and recording requests write no tags; the page tells them to email Andrew, and a second Forms entry is flagged "unsubscribed earlier". Enrolment still writes its tags for the record without changing their status (`stripe.md` watch-out 6). Any other archived contact is set back to Subscribed.
4. **The failure rule**: only a clear "no" from Mailchimp counts as an opt-out, not a busy or broken connection (technically: a 4xx answer other than 429, or a 200 that leaves the contact archived or unsubscribed). Anything else is a failure: a registration is kept in Forms and flagged "needs adding to Mailchimp"; on enrolment and payment the tags are still written.
5. **The consent wording** (the pages in `src/pages/` are the final word):
   - Registration: "Yes, send me the joining details, reminders and recording, and follow-up about <site name>", plus the newsletter's name when `registration.newsletter` is on, then "I can unsubscribe at any time." Newsletter consent shares this one tick box (watch-out 1).
   - Registration on the Zoom route: "Yes, send me a reminder and the recording, and follow-up about <site name>. I can unsubscribe at any time."
   - Recording form: "Yes, send me the recording and follow-up about <site name>. I can unsubscribe at any time."
   - Enrolment: "I agree to the terms and to receive emails about <site name>." In save-a-card mode it goes on to say the card is saved today and charged after charge day unless they cancel by the cancel-by date.
6. **Known gap** (template `HARVEST.md` row (g); logged, not fixed): an archived contact whose earlier unsubscribe was recorded by import or by hand is re-subscribed when they tick again. Mailchimp blocks only people who unsubscribed themselves by the email link, and it hides an archived contact's earlier status, so the site cannot tell the two apart. A contact still showing Unsubscribed (not archived) keeps the opt-out either way.
7. **Also waiting** (row (a)): contacts Mailchimp lists as bounced ("cleaned") or pending are still told an email is coming.

## Settings

`MAILCHIMP_API_KEY`, `MAILCHIMP_DC`, `MAILCHIMP_LIST_ID` (see `environment-variables.md`). GPS-AI's audience is "GPS Mailing List v1", data centre `us6`. Without these the site still works and sign-ups land in Netlify Forms only.

## Before the first sign-up on a new site

1. Register the prefix and its tags with `mailchimp-journey-builder`.
2. Ask `mailchimp-journey-builder` which Journeys start from which tag. Know before testing which tags send real emails (on the AI Rollout Sprint (`ars`), `ars-enrolled` sent a live confirmation).
3. Rehearsal sites use a `zz-` prefix; prove no Journey listens to it before the first test form.
4. Before the site goes live, `mailchimp-journey-builder` builds the recording Journey on `<prefix>-recording` (every registration page offers the recording, and people can ask before the event, so the Journey holds each request until the recording exists).
5. On the Zoom route (`zoom.registerUrl` set), the day-before reminder carries the Zoom registration link, for anyone who stopped after the site's own form (`zoom.md`).

## When a tag is not appearing

First, three facts: is the site built from the GPS-AI template (it has `src/site.json`)? Older hand-built sites wire Mailchimp differently, so read that site's own function. Is there a flagged Netlify Forms entry for the person (`netlify-forms.md`)? The flag usually names the cause. And is the person in Mailchimp at all? Not there at all points to the function or settings (steps 2 and 3); there but untagged points to step 1 or 3. Then work down the list; stop at the first that explains it.
1. **The contact unsubscribed earlier**: registration tags are skipped on purpose (the log says "opt-out honoured"). Check the contact's status in Mailchimp; never re-subscribe them.
2. **Settings missing or changed without a redeploy**: Netlify function logs show "Mailchimp settings missing". Add the settings, then rebuild (`environment-variables.md` rule 3).
3. **The function failed**: Netlify, the project, **Logs**, **Functions**, the function name, around the time of the sign-up. Look for "Mailchimp save failed", "Mailchimp tagging failed" or "Mailchimp did not answer the subscribe request", with a status code.
4. **The tag name is not what was expected**: compare with the README's list and the prefix in `site.json`; partner tags exist only for partners in `site.json` and `test` (others share `-ref-other`).
5. **A Non-subscribed contact Mailchimp would not subscribe**: nothing is written and the registration is flagged "needs adding to Mailchimp" (log: "Non-subscribed contact could not be subscribed"). Follow the flag (`netlify-forms.md`).
6. **Enrolled but no `enrolled` tag**: the tag is written when the thank-you page loads after Stripe. Someone who closed the tab first has a Stripe customer but no tag. First check their status in Mailchimp: if unsubscribed, archived, cleaned or pending, add nothing and Andrew sends the joining details (`stripe.md` watch-out 6); otherwise add it by hand (with the Journey check below).
7. **Practice copy test with a reused test address**: the contact may already hold the tag from an earlier test, so a Journey may not start again.

The person's details are always recoverable from Netlify Forms. Adding a tag by hand starts any Journey that listens to it (usually the confirmation they should have had): check with `mailchimp-journey-builder` which Journey that is, get Andrew's yes, then add it and tell him who and why. Netlify keeps function logs only for a short time on most plans, so look the same day.

## Watch-outs

1. **Newsletter consent** shares the one registration tick box in the template (waiting row in `HARVEST.md`): get Andrew's legal check before a site relies on it, and log any change in the template's HARVEST. The recording form has no privacy note yet (row (c), also a legal check).
2. The Mailchimp connector cannot list draft campaigns, and draft share links 404: use Chrome and the editor's Preview.
3. Tags from a test must be cleaned up: `gps-ai-website-testing` archives test contacts the same day (joins-the-audience emails reach them within minutes).
