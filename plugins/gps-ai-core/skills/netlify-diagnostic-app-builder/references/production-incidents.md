# Production incidents - the full stories

The rules in `SKILL.md` and the other references are short; this file keeps the evidence behind the ones that cost the most, so nobody relaxes a rule without knowing why it exists.

## AP-1 - Hard-coded audience ID halts the build (May 2026)
The Mailchimp audience ID is a 10-character hex string. Netlify's secrets scanner treats it as a possible token and stops the build, even as a fallback (`process.env.X || '26ac...'`). Rule: `const listId = process.env.MAILCHIMP_LIST_ID;` with no fallback, for this and any other hex-format identifier.

## AP-2 - Documentation files in the zip (May 2026)
`zip -r site.zip .` swept `.md` notes into the deploy; they contained IDs and key-like strings and tripped the scanner. Rule: build every zip from an explicit list of the files the site needs.

## AP-3 - Legitimate key values flagged (May 2026)
The scanner also flagged the values of real environment variables (Anthropic, Mailchimp, Netlify, Resend keys). Fix without changing files: add `SECRETS_SCAN_OMIT_KEYS` as a plain-text variable listing those names, then redeploy the same zip.

## AP-4 - Analytics silently blocked (2026)
Pages shipped without GA4 and Clarity, or with the scripts but without the CSP entries that let their beacons out. Both fail silently: the page looks right and the dashboards stay empty. Rule: the analytics block from `gps-ai-html-design-system` on every page, and the CSP from `assets/netlify.toml`.

## AP-5 - "Page X of Y" missing in saved reports (18 August 2026)
Printable reports used CSS paged media for page numbers. `counter(page)` works everywhere; `counter(pages)` (the total) worked in headless Chrome PDF tests (Playwright, Puppeteer, `--print-to-pdf`) but not in Chrome's own print dialog, confirmed on Chrome 151 despite nominal support from version 131. Chrome's "Headers and footers" toggle does not control author `@page` content, so it is not the fix. Rule: `content: "Page " counter(page);` only. Verify with text extraction (`pypdf`), not by eye; the same method confirms links are clickable (`/Annots`, `/Subtype /Link`, `/A` > `/URI`).

## AP-6 - Netlify Drop function-cache lock (10 September 2026, AI Adoption Roadmap diagnostic)
A one-line fix to `subscribe.js` (one more tag) never took effect across repeated drag-and-drop redeploys (four attempts) to a Drop site. Each produced a new deploy ID and "Site is live". Attempts 1 and 2 reported "All files already uploaded by a previous deploy", suggesting the wrong file. The file was then verified byte for byte (fix present, new sha256); attempt 3 gave the same result. A harmless comment forced new bytes; attempt 4 reported "1 new file uploaded", yet the function's digest and build time read through the Netlify API were still identical to the first, pre-fix deploy hours earlier. The upload changed; the registered function did not. Drop sites offer no "Clear cache and deploy site" and no other way to force a function rebuild. Fix that worked first time: rename the function file (`subscribe.js` to `subscribe-v2.js`) and the one `fetch` URL in `index.html`, deploy once, confirm a new function name, a new digest and a build time matching the deploy's `published_at`. The old function stays listed but unused; leaving it is harmless.

## Knowledge Vault Audit build (18 August 2026)
Four linked lessons, all now rules in `mailchimp-api.md`:
- Bare `SCORE`/`TIER` merge fields and bare band tags (`risk-critical`) on a shared audience: a second diagnostic overwrote the first one's result. Now namespaced (`KVASCORE`, `kva-risk-critical`).
- Band tags only ever activated, never deactivated: a contact who retested carried every tier at once. Now exclusive.
- A Required `LNAME` blocked every merge-field update to existing contacts with a 400, while new contacts worked, so first tests passed.
- Only the status code was logged; diagnosing that 400 took three rounds of guessing. Mailchimp's error body would have named `LNAME` immediately.

## Deploying from Claude's cloud workspace (10 September 2026)
Two programmatic deploys through Netlify's tooling returned 403 Forbidden from Netlify, and a third was blocked by the workspace before reaching Netlify. Rule: hand Andrew a checked zip, or run the CLI on his own computer.
