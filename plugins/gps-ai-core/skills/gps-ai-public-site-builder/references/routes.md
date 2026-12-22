# Routes: which pages a site has, and what each needs

Read when deciding which pages a site needs, or building or changing one of them.

A route is a switch in `site.json` `routes`. Switching one off removes its page, its menu item, every link to it, and its function. Leave the facts section behind a switched-off route in place, holding plain values without the word "sample" (Part 2 of the Notion page marks them "not used").

| Route | Pages | Function | Needs in `site.json` | Typical site |
|---|---|---|---|---|
| (always) | `/` home, `/privacy/`, 404 | none | `site`, `facilitator`, `legal`, `nav` | every site |
| `registration` | `/register/` (form, confirmation in place) | `register` (Mailchimp tags, Zoom link, recording requests) | `event`, `registration`, `mailchimp`, optional `zoom` | free event or webinar; a sprint's launch webinar |
| `enrolment` | `/enrol/`, `/enrol/thanks/` | `enrol`, `enrol-confirm` (Stripe) | `enrolment`, `pricing`, `codes`, `partners`, `mailchimp` | paid workshop; sprint enrolment; offer sign-up |
| `terms` | `/terms/` | none | `legal`, `enrolment`, `pricing` | required whenever enrolment is on |

## By kind of site

1. **Free event or webinar**: registration on, enrolment off, terms off. Home page carries the event, the host and the call to register.
2. **Paid workshop**: enrolment on (mode `pay`), terms on; registration usually off.
3. **Sprint public site**: registration on (launch webinar), enrolment on (mode `setup`, save a card and charge later), terms on. Home page leads to the webinar until it is over, then to enrolment (timed: `timed-pages.md`).
4. **Offer or sales site** (for example the AI Growth Hub): home page as the offer page; enrolment on if people pay on the site; a link to the member hub (`links.hub`) once one exists. Without an `event`, registration must be off.

## Page needs, route by route

- **Registration page**: event title, date and time in both time zones, length, where, what they get, the form (name, email, role from `registration.roles`, consent), what happens next. The confirmation shows only when the sign-up was really kept. On the Zoom route the confirmation adds the "register on Zoom too" step; every registration page also has the "Get the recording" form (template v2.0). It hides once the visitor has registered (they get the recording anyway) and stays open after the event, when registration has closed.
- **Enrolment page**: what is included, the price table (from `pricing`, packages worked out), the code box (codes are checked only on the server), the dates (`enrolment.opens`, closes, charge and cancel-by), the terms link, then Stripe. In save-a-card mode, say plainly that nothing is charged today.
- **Thank-you page**: reached only from Stripe; never indexed; says what happens next and when.
- **Terms**: supplier, ABN, payment, cancelling, minimum numbers, refunds as agreed with Andrew. Andrew checks before the first live enrolment.
- **Privacy and collection notice**: what is collected, why, which services hold it (Mailchimp, Stripe, Netlify, Google Fonts, analytics if on), how to ask for removal. Words from the copy specialist; Andrew checks. The template's privacy page does not mention Zoom: on the Zoom route, tell Andrew, and log the gap for the template's `HARVEST.md` through `gps-ai-website-starter`.
- **A diagnostic inside the site** (for example a Health Check): the diagnostic itself belongs to `netlify-diagnostic-app-builder`; this skill adds the link (`links.healthCheck` or a new link field) and any landing wording.
