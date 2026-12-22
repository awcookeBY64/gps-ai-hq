# Facts file rules and the copy scan

Read before filling, checking or reviewing a facts file (`src/site.json` on public sites, `programme.json` on hubs). The field-by-field meaning of each file belongs to the builder skills: `gps-ai-public-site-builder` for `site.json`, `gps-ai-member-hub-builder` for `programme.json`.

## Contents
1. The conventions
2. Filling a new facts file
3. The copy scan
4. Which copy of a fact wins

## 1. The conventions

1. **One fact, one place.** A fact that can change is written once, in the facts file. Pages, functions, emails and tests read it.
2. **Worked-out values are never typed.** Weekdays, "12:00 noon AWST", the eastern-states time (daylight saving included), week end dates, certificate lines, the certificate's confirm-by date (hub template v2.0), points wording and price totals are calculated by the template from the facts. Typing one in breaks the change-every-fact test.
3. **Dates and times** are written once, in full, with their offset: `2027-02-19T12:00:00+08:00`. Never a bare date for something that happens at a time.
4. **Prices** are whole dollars, GST-inclusive, as numbers (`400`, not `"$400"`).
5. **Words can use a fact by name** with `{{...}}` placeholders. The list of names is `derive()` in `netlify/functions/lib/facts.js` (public) or `vars()` in `src/programme.mjs` (hub). A name that does not exist stops the build, so a typo never ships as a blank.
6. **Switches, not deletions.** Turn a route (public) or feature (hub) off with its switch; leave its section in the file so the tests still check the code behind it.
7. **Empty link, no button.** An empty Zoom or other link draws no button rather than a dead one.
8. **Facilitator** is Andrew only on anything participants or prospects see. Contact details and bio come from `gps-ai-contact-and-cta-standards`.

## 2. Filling a new facts file

1. Start from the agreed facts in Part 2 of the site's Notion page.
2. Replace every sample value, including the ones that look harmless (`site.id`, tag prefix, version note, codes, partner names).
3. Leave secrets out: keys live only in Netlify environment variables.
4. Run `npm test`. Read failures in plain terms; fix the file, never the test.
5. Run the copy scan (below).

## 3. The copy scan

The template tests already include `tests/one-fact.test.mjs`, which searches the repository for copies and then changes every fact at once to prove everything follows. On top of that, after filling a new site:

1. Search the repository for each old sample value and each fact's value as text (dates in both `2027-02-19` and "19 February" forms, prices with and without `$`, codes, the tag prefix). Every hit outside the facts file is a copy to remove.
2. Search for template leftovers: `template-sample`, `gps-ai-sample`, `Sample`, `SAMPLE50`, `sample-partner`, `zz-template`, `+livetest`, `+practice`, any email address other than Andrew's, and `sk_live`, `sk_test`, `api_key`. Founding-cohort names (a returning partner, the sprint's own name or tag prefix) are fine where they are this site's own facts. Andrew is the only facilitator shown on participant-facing pages; a guest (for example Russell) is named only with Andrew's yes, and only as a guest.
3. Report the result to Andrew in one line: "Copy scan clean" or what was found and fixed.

Facts copied outside the repository (Mailchimp emails, PDFs, partner packs, decks) are not this scan's job: `gps-ai-website-project-page` lists them in Materials and runs the change ripple.

## 4. Which copy of a fact wins

The facts file in the repository is the master. Part 2 of the Notion page mirrors it, and `gps-ai-website-project-page` refreshes Part 2 after every publish. Andrew can still change a fact by telling Claude or editing Part 2; Claude carries the change into the file through the project page's ripple.
