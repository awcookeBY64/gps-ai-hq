# Zoom

Read when setting up Zoom registration for a GPS-AI event, the joining link shown after registration, the Zoom route, a recurring series for cohort sessions, or pausing registration.

GPS-AI runs every webinar and cohort session on Andrew's own Zoom account. Webinar reminders, attendance and no-show follow-up belong to `gps-ai-webinar-production-line`; this file covers the link between Zoom and the site. The site's README is the final word on how its template version behaves.

## Three patterns

| Pattern | When | Where the link lives |
|---|---|---|
| Site registration, joining link shown after | Free webinar or event registered on the GPS-AI site (people are tagged in Mailchimp) | `ZOOM_JOIN_URL` environment variable: shown on the page after registration and in its add-to-calendar text |
| The Zoom route | When Zoom must hold the attendee list (personal join links, attendance reports for the three attendance streams) | `zoom.registerUrl` in `site.json` |
| One recurring series, one link | Cohort sessions (the sprint ran all its sessions as one series) | The hub's `programme.json` Zoom field (`gps-ai-member-hub-builder`); personal join links if registration is on |

The route is chosen per webinar in `gps-ai-webinar-production-line`'s Session Spec (or agreed with Andrew for an event). The joining link is a setting rather than a fact in `site.json`, so it only appears to people who have registered.

## How the Zoom route works (template v2.0)

It is two steps, on purpose (decided 6 to 7 Nov 2026):
1. **The site's own form stays**: name, email, organisation, role and the consent tick ("Yes, send me a reminder and the recording, and follow-up about <site name>. I can unsubscribe at any time."). The person is tagged in Mailchimp and kept in Netlify Forms as usual.
2. **The thank-you step asks them to register on Zoom too**: "Nearly done: please register on Zoom too." with a **Register on Zoom** button. Zoom sends the join link; the site promises only the reminder and the recording.
3. **Some people will stop after step 1**, so the day-before reminder email must carry the Zoom registration link. For a webinar the reminder is owned by `gps-ai-webinar-production-line`, whose ZOOMLINK value (its Session Spec, Correction 4 and scheduling rule 1) sets which link each route uses (Zoom route: the Zoom registration link; site's own form route: the joining link). The consent tick promises "a reminder", so on the Zoom route the day-of reminder is skipped until the template's wording says "reminders" (Andrew, 11 Nov 2026). For any other event, ask Andrew who builds it.
4. **The recording**: every registration page also has a "Get the recording" form (tag `<prefix>-recording`, form `<prefix>-recording`). `mailchimp-journey-builder` builds the recording Journey before the site goes live, holding early requests until the recording exists.
5. **A live build refuses** registration with no `zoom.registerUrl` and no venue (`event.where`). `ZOOM_JOIN_URL` does not count, so on the first pattern fill in `event.where` (for example "Online, on Zoom").

## Setting up a meeting or series

The Zoom connector refused to create meetings (10 Nov 2026), so meetings are made in the Zoom web portal: by Andrew, one step at a time, or by Claude in Chrome with his yes.
1. **Meetings**, **Schedule a Meeting**. Topic: the event title from `site.json`; date and time from `event.start` (or the session's start in the hub's `programme.json`); duration from `event.minutes`. If Zoom's screens have moved, ask Andrew for a screenshot.
2. **A series with mixed days or lengths**: tick **Recurring meeting** and set the recurrence for the commonest pattern (for example weekly on the call day). Save. Then delete the extra occurrences **one at a time**, then edit single occurrences (a different day, time or length) one at a time.
3. **Never edit and re-save the whole series** once single occurrences have been changed or deleted: it can bring back removed dates (found 9 Nov 2026). Check the occurrence list against the facts after every change.
4. Registration: **Required** only for the Zoom route or a cohort series that needs personal links ("register once and attend all occurrences" for a series).
5. **Save**, then copy the **Invite link** (or **Registration link**) and send it to Claude in the chat. A Zoom link is not a secret key, but treat it as private until the event.

## Wiring it

- Joining link (first pattern): Andrew adds `ZOOM_JOIN_URL` in Netlify, all contexts, then a new deploy (`environment-variables.md`). Test with a `+test` registration on the practice copy.
- Registration link (the Zoom route): Claude puts it in `zoom.registerUrl`, runs `npm test`, publishes. An empty value shows no Zoom step (never a dead button).
- Update Part 2 of the Notion page with the meeting ID and link (`gps-ai-website-project-page`).

## Pausing registration

To stop new Zoom registrations without deleting anything (for example when a cohort moves), Andrew opens the meeting's registration settings and switches approval to **Manually Approve**; existing registrants keep their links. Switch back to automatic approval when it reopens. The site's own registration form has no pause switch in template v2.0: it has no registration dates and closes on its own when the event ends (`gps-ai-public-site-builder`, `references/timed-pages.md`). If it must stop earlier, ask Andrew what the page should do meanwhile, and log a pause switch as a template idea in part 1 of the public template's `HARVEST.md`, unless a row is already there (`gps-ai-website-starter`).

## Watch-outs

1. If the time changes, change it in Zoom **and** in the facts file, then run the project page's change ripple for emails and PDFs that state it.
2. Some page wording assumes Zoom even when a programme has no live calls (hub Minor, owned by `gps-ai-member-hub-builder`).
3. Recordings for a hub: the replay plan belongs to `gps-ai-webinar-production-line`; adding them to the hub belongs to `gps-ai-member-hub-builder`.
