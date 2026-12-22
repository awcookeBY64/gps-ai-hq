# `site.json`: the fields

Read when writing or reviewing a page, adding a field, or editing `site.json` at `gps-ai-website-project-page`'s request. The conventions (dates with offsets, nothing worked-out typed, the copy scan) are in `gps-ai-website-starter`'s `references/facts-file-rules.md`. The full list of placeholder names is `derive()` in `netlify/functions/lib/facts.js`; read it rather than guessing a name.

## Contents
1. The sections
2. Adding a field
3. After an edit

## 1. The sections

| Section | Holds | Notes |
|---|---|---|
| `site` | id, type (`event`, `offer`, `sprint`), name, tagline, liveUrl, version, published, versionNote, liveReady, lastUpdated | `id` is written into Stripe and checked before tagging; `liveUrl` must match the Netlify project name, or the custom address once one is set; `version` feeds `version.txt` |
| `timezone` | primary, secondary | Australia/Perth and Australia/Sydney for GPS-AI |
| `facilitator` | name, title, photo, email, website, bio, location | Andrew only; wording from `gps-ai-contact-and-cta-standards` |
| `event` | title, summary, start (with offset), minutes, where, kind | Optional on an offer site with registration off |
| `routes` | registration, enrolment, terms | `routes.md` |
| `registration` | roles (odd-numbered set: key and label), newsletter | Each role becomes a tag `<prefix>-role-<key>` |
| `enrolment` | mode (`setup` or `pay`), opensAt, closesAt, places, startsAt, chargeAt, cancelBy | `places` is shown, not counted. Terms use `cancelBy` in both modes; in pay mode it must not be before `closesAt` (a facts test) |
| `pricing` | currency, gstInclusive, first, extra, future, maxPeople, packages | Whole dollars including GST |
| `codes` | code, off, oncePer, partner | Server-only; `gps-ai-website-integrations` owns adding them |
| `partners` | ref, name, commission | As above |
| `mailchimp` | tagPrefix, newsletterTag, newsletterName | Prefix registered with `mailchimp-journey-builder` |
| `zoom` | registerUrl | Empty means no Zoom step; the site's own form shows either way |
| `links` | calendly, hub, healthCheck | Empty means no button |
| `analytics` | ga4Id, clarityId | Empty means off; headers follow |
| `legal` | brand, supplier, abn, tradingName, termsVersion | Supplier and ABN confirmed by Andrew (4 Nov 2026); `tradingName` (Blue Sky GPS, the name on Stripe checkout) is new at template v2.0: keep it out of `supplier`, because the terms and privacy pages add ", trading as" themselves |
| `nav` | key, label, path, optional route | Menu order |

## 2. Adding a field

1. Ask whether it is really a fact (it changes between sites or over time). Wording that never changes stays in the page.
2. Add it to `site.json` and, if pages need it worked out or formatted, to `derive()` in `lib/facts.js`.
3. Use it as `{{name}}` in the page. The copy scan and the change-every-fact test then cover it automatically.
4. If every site would want it, log it in the template's `HARVEST.md` (`gps-ai-website-starter`).

## 3. After an edit

`npm test`, the preview build, then the lifecycle: practice copy, testing where forms or prices are affected, publish and verify, and `gps-ai-website-project-page` refreshes Part 2 from the file (the file is the master).
