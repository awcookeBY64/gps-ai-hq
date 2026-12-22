# Netlify Forms backups

Read when setting up form detection, checking backup copies of sign-ups, reading a flagged entry, or checking that nobody was missed.

## Why every GPS-AI site has them

Every registration and enrolment is also sent to Netlify Forms, so nobody is lost if Mailchimp or Stripe fails. The page says "you're registered" only when the function or the Forms copy really kept the sign-up.

## Set up (once per site, Andrew's clicks)

The site's README (step 4) has the current click path, checked against Netlify's documentation; follow it, as Netlify moves its screens.
1. **Forms**, **Enable form detection**. New sites have it off.
2. A new deploy (forms are detected at deploy time): an empty commit to `preview`, as `gps-ai-website-publish-and-verify` says.
3. **Forms**, **Submission notifications**: an email notification to Andrew for each form (`<prefix>-registration`, `<prefix>-recording`, and `<prefix>-enrolment` if the site takes enrolments), so a sign-up kept only in Forms is never missed. The address must belong to an active member of the Netlify team, or the notification will not save. Netlify sends the alerts from `formresponses@netlify.com` to that Netlify login (andrew@growthandprofit.coach). A Gmail filter in that mailbox (from:formresponses@netlify.com, forward to andrew.cooke@business-gps.com.au) carries every site's alerts to Andrew's main inbox; set up 14 Nov 2026, so nothing is needed per site. If an alert does not reach the main inbox, check that filter first.
4. Claude checks the forms list shows every name after the deploy.

The template builds hidden copies of each form into the page so Netlify can detect them; do not remove them.

## Flagged entries

When something goes wrong part-way, the page sends a second Forms entry whose `followup` field names the problem: **needs adding to Mailchimp**, **unsubscribed earlier**, **needs follow-up** (the card step did not open) or **needs a nudge** (the `enrol-started` tag was lost). The Netlify tool gives only counts and field names: to read `followup`, open the form in the Netlify dashboard and choose **Expand all** (Andrew reads it, or Claude uses `find`, never `get_page_text`, because the page lists real people).

## Nobody missed (before each event, daily while enrolment is open, and in the go/no-go)

`gps-ai-website-testing` Workflow 5 owns this check: counts first (Forms against Mailchimp tags and Stripe customers), then each flagged entry and what it needs, then everyone tagged `<prefix>-enrol-manual`. Follow it there rather than from a copy here. One case its counts can miss: a Stripe customer for this site with no `<prefix>-enrolled` tag (they closed the tab after Stripe; `mailchimp-wiring.md`, "When a tag is not appearing" step 6), so compare the `<prefix>-enrolled` count with Stripe's customers for this `site` too. Adding anyone to Mailchimp by hand needs `mailchimp-journey-builder`'s answer on which Journey each tag starts, and Andrew's yes.

## Watch-outs

1. **The Forms copy is sent before the function refuses a late sign-up** (open Minor): after enrolment closes, a late attempt can appear in Forms although the person was told it was closed. Ignore entries dated after `enrolment.closesAt` when reconciling, and tell Andrew if any appear.
2. Forms entries can stay after testing; they are not counted anywhere that matters.
3. Netlify's allowance of form entries per month is limited, and a flagged sign-up makes two entries (template `HARVEST.md` row (e)): check the usage on a large event.
