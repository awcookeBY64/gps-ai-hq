# Pages that open and close by date

Read when a page should change at a date (enrolment opening or closing, a webinar that has passed), or when checking how a page looks before, during and after.

## How it works

- The browser script works out the **phase** (`soon`, `open`, `closed`) from `enrolment.opensAt` and `closesAt` before the page draws, and adds a class such as `phase-open` to every page. Any block marked `data-phase="soon"` (or `open`, `closed`, or several) shows only in that phase, so there is no flash of the wrong state.
- Registration closes on its own once the event has ended: the form refuses and says so. There is no separate phase class for the event; the template has only the enrolment phases. The phase always follows `enrolment.opensAt` and `closesAt`, even with the enrolment route off (the section must stay, holding plain values), so on a free site do not use `data-phase`.
- The enrol function enforces the same dates on every address that is not a practice copy, so nobody can enrol outside the dates on the live site, whatever the page shows.
- Until `site.liveReady` is `true`, `main` shows only a holding page: the menu, header button and footer leave the routes out, the privacy page is still built, and `robots.txt` says Disallow (template v2.0).

## Test switches (any copy)

- `?preview=soon`, `?preview=open`, `?preview=closed`: show the enrolment page as it will look in each phase. They change only what the page shows.
- `?today=YYYY-MM-DD&at=HH:MM`: pretend it is that date and time in the site's main time zone.
- Leaving Stripe returns to the page without the switch; add it again by hand when testing.

## Building a timed change

1. Decide the phases with Andrew: what a visitor sees before, during and after.
2. Mark each block with `data-phase` (copy the pattern from `src/pages/enrol.html`). The phases follow the enrolment dates; a change keyed to another date is not supported by the template: discuss with Andrew and log it in the template's `HARVEST.md`.
3. Check all three phases on the preview build with the switches above, at desktop and phone widths.
4. If a date moves, that is a fact change: `gps-ai-website-project-page` runs the ripple; the pages follow on their own.

## Common requests

| Request | What to do |
|---|---|
| "Close enrolment now, we're full" | A fact change: `enrolment.closesAt` set to now (ripple through `gps-ai-website-project-page`) |
| "After the webinar, point the home page to enrolment" | `data-phase` blocks on the home page; on a sprint site enrolment opens just after the webinar, so `soon` shows the webinar and `open` shows enrolment |
| "Open enrolment early for partners" | Not a page change: agree with Andrew; usually a code or a direct Stripe link from `gps-ai-website-integrations` |
