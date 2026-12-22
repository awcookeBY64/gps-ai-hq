# Production test protocol

Run after every deploy, before telling Andrew the app is live. Andrew does the clicking; give him one step at a time, saying what to click and what he should see.

## Before every test

1. Open the function's log in real-time mode (Netlify > Functions > the function > logs).
2. Use a clean test email: not one ever permanently deleted from Mailchimp, and no `+alias` addresses.
3. Use a name of 3 or more letters, no numbers or symbols.
4. Submit, then watch the log at once.

## Part A - Diagnostic apps

| Check | Where | Expect |
|---|---|---|
| Form | The app | Results screen and success message |
| Function | Function log | Step 1 PUT 200; Step 2 and Step 3 tags 204 |
| Contact | Mailchimp > Audience > search the email | Subscribed; the source tag, the right band tag only, `diagnostic-taken` and `welcome-hold` (or `ai-business-newsletter` for a form with no series of its own); no welcome email until the series ends |
| Merge fields | The contact's profile | `{APPCODE}SCORE` and `{APPCODE}TIER` filled; another app's fields untouched |
| Journey | Journey > View report | The contact counted in "Total started" |

Then retest **the same email** with different answers: the band tag must switch (old band inactive) and the Journey must start again after 5 minutes. A retest is where Required name fields and missing tag exclusivity show up.

## Part B - Lead magnet gate, instant download (F-A)

| Check | Where | Expect |
|---|---|---|
| Form | Landing page | Download appears immediately |
| Function | Function log | Step 1 PUT 200; Step 2 tags 204 |
| Contact | Mailchimp | Subscribed, with the lead magnet tag in lowercase |
| Repeat visit | Reload the page | Download shown without the form |

## Part C - Email delivery (F-B and Mode G)

| Check | Where | Expect |
|---|---|---|
| Form | Landing page | Success message (no download on screen) |
| Function | Function log | Step 1 PUT 200; Step 2 tags 204 |
| Contact | Mailchimp | Subscribed, with the trigger tag |
| Journey | Journey > View report | "Total started" up by one |
| Email | Inbox, within 5 to 15 minutes | The email arrives and its link opens for someone not signed in |

## Printable reports

If the app offers "Print or save my report", save a PDF from Chrome's own print dialog (not only a headless render) and check page numbers and links by extracting the text and link annotations, for example with Python `pypdf` (`page.extract_text()`, and `/Annots` entries with `/Subtype /Link`). Looking at the preview is not enough: see `failure-modes.md` F12.

## Report back to Andrew

One short message: what passed, anything that failed with its likely cause from `failure-modes.md`, and the live URL. Plain English, no log extracts unless he asks.
