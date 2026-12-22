# Reference 04 - Capture brief and hand-off
## gps-ai-sector-briefing-builder

Read when the page is approved and needs its email capture, Journey or deploy. This skill writes the content and the page; it does not write the sign-up function, `netlify.toml`, the Journey or the deploy steps. Those have tested owners, and an older copy kept here failed five of their checks.

## Who does what

| Work | Owner |
|---|---|
| Content, `index.html`, the page side of the form (markup and trust line) | This skill |
| The form's function, `netlify.toml`, environment variables, zip, deploy and live test | `netlify-diagnostic-app-builder` (Mode F; deploy walked through with `founder-guided-golive`) |
| Tag names, the newsletter tag, the follow-up Journey and its testing | `mailchimp-journey-builder` (Mode A, or Mode B cloning the Legal Journey) |
| The lead magnet itself (for example the checklist PDF the form promises) | `gps-ai-lead-magnet-builder` |

## The capture brief

Fill this in and hand it over with the approved `index.html`. Leave a field as "to decide" rather than guessing; the owner asks Andrew.

| Field | What to give | Example (Accounting) |
|---|---|---|
| Sector | Label and id from `assets/sector-registry.json` | Accounting, `accounting` |
| Page | File and intended Netlify site name or URL | `index.html`, `gps-ai-accounting-briefing` |
| Source tag | The registry's proposed tag, for `mailchimp-journey-builder` to confirm | `source-accounting-sector-briefing` |
| UTM campaign | The registry's slug, already on every booking link in the page | `accounting-sector-briefing` |
| Lead magnet | Name, one-line promise as shown on the page, and its link, or "not yet written" | AI Governance Checklist, "[promise]", not yet written |
| Delivery | F-A instant download on the page, or F-B email through the Journey | F-B |
| Form fields | What the form asks (the Legal page asks for email only) | Email only |
| What the Journey sends | Number of emails, what each one does, and when it stops (tag names are the owner's call) | 3 emails: deliver the checklist; two of the diagnostic questions; what a Discovery Session looks like. Stops when a session is booked |
| Page events | Analytics events the page fires, so the function keeps them | `diag_result`; a sign-up event on success |
| Replaces a live page? | Yes or no; if yes, the legacy tags below | No |

## Legacy: the live Legal page

The Legal page (live, recovered from Netlify on 11 October 2026 and kept as `assets/legal-briefing-master.html`) was built with this skill's old capture code. Its tags stay exactly as they are until the page is next edited, so its Journey keeps firing. Read from the master file and the registry:

- Tags applied by the form: `legal-governance-checklist` and `ai-business-newsletter`
- Extra body field sent to the function: `source: 'legal-sector-briefing'`
- Function path: `/.netlify/functions/subscribe`
- Sign-up analytics event: `checklist_signup`, label `legal_governance_checklist`
- Booking link campaign: `legal-sector-briefing`

`legal-governance-checklist` does not follow the `source-` convention, and the old function took tags from the browser. When the Legal page is next edited, hand it to `netlify-diagnostic-app-builder` for a Mode C review, then a Mode D change, and let `mailchimp-journey-builder` decide whether the tag is renamed (renaming it means changing the Journey trigger at the same time).
