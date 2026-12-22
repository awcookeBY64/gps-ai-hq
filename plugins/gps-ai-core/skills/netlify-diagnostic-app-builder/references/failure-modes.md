# Failure modes - symptom to cause to fix

Work down the decision order before changing any code: most "the code is broken" reports are a deploy, a Mailchimp setting or a test address.

## Decision order

1. **Did the deploy register?** No function log at all after submitting means the function isn't there (F1). Check the Functions page.
2. **Did the deploy change the code?** Compare function digests (`netlify-deployment.md`, "Proving the code actually changed"). Unchanged after a verified-correct upload means F13.
3. **What does the function log say?** If it shows only a status code, add error-body logging first (F11); guessing costs more than one extra deploy.
4. **What does the Mailchimp contact show?** Status, tags, merge fields.
5. **What does the Journey report show?** Status badge, "Total started", re-entry setting.

## Symptom table

| # | Symptom | Most likely cause | Fix |
|---|---|---|---|
| F1 | No function log after submitting | Function not deployed: files in a subfolder of the zip, or the function name in `index.html` doesn't match the file | Rebuild the zip from the explicit file list; check `fetch('/.netlify/functions/<name>')` matches the file name (validator H4, Z1) |
| F2 | "Missing Mailchimp env vars" though variables are set | Variable names don't match; the retired `MC_API_KEY` is the known cause | Rename to `MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID`, `MAILCHIMP_DC`, scoped to Functions |
| F3 | "Merge fields were invalid" for everyone | Old function still running, or the name failing Mailchimp's checks | Deploy the current function with the three-attempt FNAME strategy |
| F4 | 400 on an existing contact only; new contacts fine | `LNAME` or `FNAME` marked Required on the audience | Andrew turns Required off for this audience; retest with the same address |
| F5 | Form succeeds, contact stays Archived | No Step 1b PATCH | Add the archived PATCH and redeploy |
| F6 | "Permanently deleted" error | The test address was permanently deleted in Mailchimp | Use a different test address |
| F7 | Contact subscribed but has no tag | Tags sent in the member body (ignored), or a POST create that never reaches the tag step | Apply tags through `/members/{hash}/tags`; use PUT |
| F8 | Tag present, Journey silent | Tag case differs from the trigger (mixed case makes a parallel tag); or the Journey is paused; or re-entry is off | Compare names character by character; check badge and re-entry |
| F9 | F-B: tag applied, Journey active, no email after 15 minutes | "Filter who can enter" has a condition | Empty the filter |
| F10 | Email arrives but the link says access denied | Asset not shared publicly | Share as "Anyone with the link"; test in a private window |
| F11 | Log shows only a status code | No error-body logging | Add `title`, `detail`, `errors` logging, redeploy, retest |
| F12 | Saved PDF report lacks page numbers for some users | `counter(pages)` (total pages) is unreliable in Chrome's interactive print, though it works in headless tests | Use `counter(page)` alone; "Page X of Y" needs server-side PDF generation, a separate piece of work (incident AP-5) |
| F13 | Redeploy reports success, sometimes "1 new file uploaded", but the behaviour never changes, across several verified-correct uploads | Netlify Drop function-cache lock (incident AP-6) | Rename the function file (`subscribe.js` to `subscribe-v2.js`) and the one `fetch` URL in `index.html`; deploy once; confirm the new function and digest |
| F14 | Contact carries several band tags at once | Tags not exclusive | Clear every band tag in Step 2, then apply only the current one |
| F15 | A contact's score or tier belongs to a different diagnostic | Bare `SCORE` or `TIER` shared across apps | Namespace as `{APPCODE}SCORE` / `{APPCODE}TIER` |
| F16 | Success screen never appears | Success waits for the network response | Show success as soon as the browser-side checks pass; run Mailchimp in the background |
| F17 | Journey report shows 0 deliveries but the email arrived | Report delay | Check the contact's Activity tab instead |
| F18 | Build halts on "secrets detected" | Audience ID hard-coded, a `.md` file in the zip, or legitimate key values flagged | Use environment variables; build the zip from the file list; add `SECRETS_SCAN_OMIT_KEYS` (incidents AP-1 to AP-3) |
| F19 | GA4 or Clarity shows no data | Analytics blocked by the Content Security Policy, or the script block missing | Copy `assets/netlify.toml`; check validator H1, H2, T2 (incident AP-4) |

## What not to do

- Don't rebuild the same zip a third time, or ask Andrew to re-check which file he dragged, after two verified-correct uploads left the function unchanged. Go to F13.
- Don't send Andrew looking for "Clear cache and deploy site" on a Drop site; it doesn't exist there.
- Don't keep retrying deploys from Claude's own cloud workspace after a 403.
