# Carrying a cohort forward

Read at close-out, and when starting a cohort from an earlier one.

## At close-out (stage 10)

1. **Debrief**: `gps-ai-website-project-page` Workflow 5 records "What we'd change" and marks the page Completed.
2. **Clean up test records** with `gps-ai-website-testing` (test contacts, Stripe test customers, `+test` Identity users).
3. **Fixes for the templates**: any fix made to this cohort's sites that would help every site becomes a row in the right template's `HARVEST.md` (`gps-ai-website-starter`). Ask Andrew whether to fold them in before the next cohort starts.
4. **Participant data**: on the date agreed with Andrew (and stated on the privacy page), `gps-ai-member-hub-builder` removes it, with Andrew's yes at each step. Graduates keep their accounts until then. Stripe and Mailchimp records are kept or removed as Andrew decides (Stripe keeps payment records for tax). If no date was agreed, ask Andrew to set one (and have it stated on the privacy page) rather than assuming a period, and offer a scheduled reminder for that date.
5. **Loose ends**: what the public site shows until the next cohort (a waiting list or "next cohort" wording, `gps-ai-public-site-builder`); the partner commission list (`gps-ai-website-integrations`); alumni tags and stopping the cohort's Journeys (`mailchimp-journey-builder`).
6. **Start the next cohort's page**: `gps-ai-website-project-page` duplicates this one with facts reset to "To confirm".

## Starting a cohort from an earlier one

1. **Public site**: carried on (recommended): the next cohort is a set of fact changes in `site.json` (dates, prices, codes, tag prefix, `site.version` to a new first number), made through the project page's ripple. Check returning partners and codes with Andrew.
2. **Hub**: new, through `gps-ai-website-starter`, with a new `id`, `hubUrl` and certificate prefix. `gps-ai-member-hub-builder` carries the content over (from a template hub by copying the earlier units; from the older `sprint.json` hub with its converter), then every date and cohort fact is checked against Part 2. A hub converted from the older pattern keeps its pages for the live calls; a new programme needs none, because live sessions need no page in template v2.0.
3. **Handouts and emails** that state dates or cohort facts are on the Materials list; their owners update them (`gps-ai-document-style-system` for handouts, `email-sequence-builder` and `mailchimp-journey-builder` for emails). Handouts for a programme that runs more than once are date-free: they name the unit and session ("the Week 4 mid-sprint webinar") and point to the hub's Live sessions for dates, so they carry forward unchanged.
4. **Template version**: if a template has moved on since the earlier cohort's sites were made, ask Andrew whether to bring the new version in (a rebuild on the new template, checked with the bake and the tests) or keep the earlier one.
