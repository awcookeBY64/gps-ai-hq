# Mailchimp API patterns for GPS-AI Netlify apps

Read this before writing or fixing any `subscribe.js`. Most Mailchimp mistakes fail silently: the visitor sees a success screen, the function returns 200, and the contact still ends up untagged, overwritten or never emailed. Each rule below exists because it happened in production.

Templates:
- Diagnostic apps: `assets/subscribe-diagnostic.js` (tested 8 October 2026 against a simulated Mailchimp: new, archived, unsubscribed and FNAME-rejected contacts; updated 18 December 2026 for non-subscribed contacts, short first names and the opted-out result, from the Last Mile hub build, P26-070).
- Lead magnet gates (Mode F): no separate template. Adapt `assets/subscribe-diagnostic.js` to the gate pattern below (no score, band or result fields), with the tags from the Gate Build Brief (`gps-ai-lead-magnet-builder` Reference 07 Section C1). The page side is `gps-ai-html-design-system` `references/components.md` 8.13.
- Older live lead magnet pages were built from a lead-magnet-builder template retired on 8 October 2026. It creates members with POST and has no archived-contact step, so an archived contact who downloads again is not re-subscribed. When this skill fixes or deploys one of those pages, add the Step 1b PATCH below.

Account values (audience, data centre, tag conventions, app code register) are owned by `mailchimp-journey-builder/references/06-gps-ai-defaults.md`. Don't copy them into code: the audience ID always comes from an environment variable.

## Environment variables

Set on the Netlify site's Environment variables page, scoped to Functions, with exactly these names:

| Name | Holds |
|---|---|
| `MAILCHIMP_API_KEY` | The API key (ends in the data centre, for example `-us6`) |
| `MAILCHIMP_LIST_ID` | The audience ID |
| `MAILCHIMP_DC` | The data centre prefix, for example `us6` |

The old name `MC_API_KEY` is retired; it caused a real "Missing Mailchimp env vars" failure. Never hard-code the audience ID or give `process.env` a fallback value: Netlify's secrets scanner treats the 10-character hex ID as a token and stops the build (production incident AP-1).

## The subscribe pattern - diagnostic apps

```
Step 1   PUT member (upsert), no tags in the body, three-attempt FNAME strategy
Step 1b  PATCH status to subscribed if the contact came back archived or
         non-subscribed (transactional)
Step 2   POST /tags - source tag, every band tag and every experiment tag inactive
Step 3   POST /tags - source, welcome-hold (ai-business-newsletter only when
         the app has no follow-up series of its own), diagnostic-taken (plus
         lead-magnet-diagnostic for a lead magnet), the chosen experiment and
         the current band active
```

This is Pattern 4 in `mailchimp-journey-builder/references/06-gps-ai-defaults.md` Section 3A (email order: the series, then the welcome, then the newsletter; Andrew, 18 Dec 2026), or Pattern 1 (Section 3) for a form with no series of its own. Clearing the source tag in Step 2 is what lets the Journey start again when someone retests; the newsletter, `welcome-hold` and `diagnostic-taken` tags are never cleared. Bands are the standard GPS-AI three, Aligning, Proving and Scaling (`gps-ai-lead-magnet-builder/references/09-diagnostic-tools.md` Section D), unless Andrew has agreed an exception.

Run the steps in order, each awaited. Parallel calls or an early return break the chain silently: the form shows success but the Journey never fires.

## The subscribe pattern - lead magnet gates (Mode F)

```
Step 1   PUT member (upsert), no tags in the body
Step 1b  PATCH if archived or non-subscribed (transactional)
Step 2   POST /tags - every tag in the Gate Build Brief active (source-[slug],
         lead-magnet-[type], prospect, and welcome-hold when the gate has its
         own follow-up Journey, otherwise ai-business-newsletter)
```

No clearing step is needed. Show the success screen (F-A: the download) as soon as the form passes its own checks in the browser; the Mailchimp calls run afterwards in the background. For F-B the tag applied in Step 2 is what starts the delivery Journey.

## The seven rules

1. **Never rely on tags in a member body.** Mailchimp silently drops a `tags` field in a PUT body, and a POST body's tags never reach returning contacts. Apply tags through `POST /lists/{list}/members/{hash}/tags`.
2. **Use PUT to create or update members.** PUT is an upsert. POST returns "Member Exists" for returning contacts; a POST build only works if that branch updates the merge fields and re-applies the tags itself. Prefer PUT for new builds; don't rewrite a working POST build just to match.
3. **Tag names match Mailchimp exactly.** Lowercase and hyphenated, created in Mailchimp first, matched character for character in code. Mixed case creates a second, parallel tag.
4. **The tags call returns 204, not 200.** Test success with `res.ok`; never with `status === 200`.
5. **Namespace results when the audience is shared.** GPS-AI apps share one audience, so result merge fields are `{APPCODE}SCORE` and `{APPCODE}TIER` (10 characters at most), and band tags are `{appcode}-{band}` using the tag prefix recorded for the app in the app code register (for example `kva-risk-critical`). Reserve the code in the register first. Bare `SCORE`, `TIER` or `risk-critical` let a second diagnostic overwrite the first (Knowledge Vault Audit, August 2026).
6. **Band or tier tags are exclusive.** On every submission every band tag for this app is set inactive (Step 2) and only the current one active (Step 3). Otherwise a contact who retests carries every band they have ever scored. Deactivating a tag the contact doesn't have does no harm.
7. **Log Mailchimp's error body, not just the status.** On any failed call, parse the JSON and log `title`, `detail` and `errors`. A bare "400" took three rounds of guessing to diagnose; the body named the field at once.

## Other behaviour to handle

- **Archived contacts.** `status_if_new` does not re-subscribe an archived contact. Check `status` in the PUT response and, if `archived`, PATCH `{ "status": "subscribed" }`.
- **Non-subscribed contacts** (Andrew, 18 Dec 2026). Mailchimp shows them as "Non-subscribed"; the API calls the status `transactional`: on file, but no marketing emails can reach them (people added by hand or imported, or a contact whose consent box was unticked in the contact screen). `status_if_new` only applies to brand-new contacts, so a non-subscribed contact who fills in a form stays non-subscribed: they get their download or report, are tagged, and the Journey can never email them, silently. The form's consent line is fresh, express consent, so treat them like an archived contact: PATCH `{ "status": "subscribed" }` in Step 1b. If that PATCH fails, finish the tags and return `warning` so the page alerts Andrew. The same rule is already in the GPS-AI site template (`gps-ai-website-integrations` `references/mailchimp-wiring.md`, rule 2). Found in the Last Mile hub live test, P26-070, 18 Dec 2026: a contact made non-subscribed in the contact screen was tagged but stayed non-subscribed, with no warning. To test the honest-message path for real, use a contact who unsubscribed by an email's Unsubscribe link (status `unsubscribed`), not one with consent unticked by hand.
- **Unsubscribed and cleaned contacts.** Never re-subscribe them: it breaches the Spam Act 2003. Stop after Step 1, apply no tags, and return `{ ok: true, optedOut: true }` so the page can tell the visitor the truth and alert Andrew (SKILL.md rules). Treat a 400 titled "Member In Compliance State" or "Forgotten Email Not Subscribed" the same way.
- **Journey re-triggers.** A "Tag added" Journey trigger fires only when the tag goes from absent to present. That is why Step 2 clears the source and experiment tags before Step 3 applies them again.
- **The FNAME three-attempt strategy.** A: the cleaned name, if it has 3 or more letters (letters, spaces, hyphens, apostrophes, full stops); if it is shorter, leave FNAME out of attempt A (send the other fields only), so a returning contact's saved first name is never blanked. B: a single space, only after A is rejected. C: no merge fields at all. Move to the next attempt only when the previous PUT is rejected. (Short-name fix: Gauntlet finding B3-02, Last Mile hub, 18 Dec 2026; earlier builds, the live Last Mile Scorecard included, still send a space for 1- and 2-letter names.)
- **Required name fields.** Most GPS-AI apps collect one "Name" field. If `LNAME` or `FNAME` is marked Required on the audience, every merge-field update to an existing contact fails with a 400 while brand-new contacts work, so a quick test with a fresh address looks fine. Before first deploy, turn Required off for both, for this audience only.
- **Organisation field.** Store the organisation in `COMPANY`, never `ORGNAME`.
- **Newsletter tag.** Never deactivated. A form whose sign-ups have their own follow-up Journey adds `welcome-hold` instead and the welcome adds the newsletter tag after the series (email order, Andrew, 18 Dec 2026; defaults reference Section 3A); a form with no series of its own applies `ai-business-newsletter` on every submission (Section 3).
- **Rate limiting.** On a 429, return `retryAfter` from the `Retry-After` header.
- **`require('crypto')`** goes at the top of the file, never inside the handler.
- **Header comment** names this app. A copied header naming another app has caused confusion during fixes.

## Connector scope

Where a Mailchimp connector is available, it covers campaigns only. Audience settings, merge fields and Required flags are changed by Andrew in the Mailchimp dashboard; give him the exact clicks one step at a time.
