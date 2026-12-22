# Which template, and what to call things

Read when choosing a template for a new site, or naming its repository, Netlify project or hub `id`.

## Choosing

| The site | Template(s) | Notes |
|---|---|---|
| Free event or webinar (registration, confirmation) | Public | Routes: registration on, enrolment off, terms off unless something is sold |
| Paid event or workshop | Public | Enrolment on; `enrolment.mode` `pay` (pay now) or `setup` (save a card, charge later) |
| Offer or sales site (for example the AI Growth Hub) | Public | Add the member hub only if members sign in to something |
| Members' area with sign-in (an offer, a course, alumni) | Member hub | Feature switches turn off what the offer does not need (leaderboard, discussion, groups, pilot log, certificate, alumni). The hub's last unit is treated as 7 days long (see the hub template's HARVEST), so a rolling membership keeps the next unit listed, and the certificate needs weekly units, so a monthly or quarterly membership switches it off (`gps-ai-member-hub-builder`) |
| Learning sprint cohort | Both | Hand the whole run to `gps-ai-learning-sprint-site`; it calls this skill for the set-up. The AI Rollout Sprint's February 2027 founding cohort runs on the older hand-built sites; the templates start with the cohort after |
| A diagnostic or lead magnet | Neither | `netlify-diagnostic-app-builder`; the public site links to it from `links.healthCheck` or similar |
| Anything the templates do not cover (a new kind of app) | Neither | `gps-ai-app-prd-builder` |

If the site is unclear (for example "a site for the Broome forum" could be a free talk page or a paid workshop), ask Andrew one question: is anyone paying, and does anyone sign in?

## Naming

1. **Repository and Netlify project share one name**, lower case with hyphens, named after the site, not the template: `gps-ai-<event-or-offer>` for a public site; for its hub, the same name plus `-hub` (for example `gps-ai-test-workshop` and `gps-ai-test-workshop-hub`). A hub whose name already ends in "hub", or a hub with no public site, takes a plain name instead (for example `gps-ai-growth-hub-members`, never `gps-ai-growth-hub-hub`). The live sprint site broke this rule (repository `ai-rollout-sprint-site`, Netlify `ai-rollout-sprint`); do not copy it.
2. **Owner** `awcookeBY64`, always **Private**.
3. **Hub `id`**: short, lower case, hyphens, unique per cohort of a sprint or one for the life of a membership (for example `ars-c2`, `agh-members`). Keep it to 30 characters or fewer: stored-data names add a suffix and must stay under 64, and the hub template (v2.0) refuses a longer one. Never reuse an `id`.
4. **`site.id` (public)** is written into every Stripe checkout and checked before the `enrolled` tag is written, so it must be unique per site.
5. **Tag prefix** (`mailchimp.tagPrefix`): short and unique per site or cohort (for example `ars2`). A rehearsal site uses `zz-` plus a name. Register it with `mailchimp-journey-builder` before the first sign-up.

## Versions

- A site's own version label lives in the facts file (`site.version` on public sites, `version` on hubs); the build writes `version.txt` from it, so never edit that file. `v1.0` at launch, decimals for changes, a new first number for a new cohort or major change (`gps-ai-website-publish-and-verify` owns the label).
- The template's version is in its `package.json` and README first line. Note in the new site's README which template version it started from, so later HARVEST work knows what it already has.

## What a fresh copy holds

- Each template's README lists the example sites its `npm run bake` check uses (`tests/bake/`).
- **Public**: a sample "sprint" site with every route switched on, sample codes and a `zz-template` tag prefix. The build refuses to put it live until every sample value is replaced and the prefix is not `zz-`.
- **Hub** (v2.0): a three-week Sample Programme (a module page and a handout in Week 1 and in Week 2, live sessions without pages, an outline Week 3) and an `id` containing `template-sample`. `npm run deploy` refuses to build while it does.
