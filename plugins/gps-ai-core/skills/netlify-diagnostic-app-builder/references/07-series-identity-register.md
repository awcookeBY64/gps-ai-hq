# Reference 07 - Series identity register

What every GPS-AI Netlify app in a series shares, and where each value is owned. `gps-ai-lead-magnet-builder` reads this file for consistent tagging in the AI Deskilling Series. Rebuilt 8 October 2026: earlier versions of this file were referred to but missing from the package.

## Who owns what

Copy values from their owner at build time; never retype them here or in code.

| Value | Owner |
|---|---|
| App short codes, tag naming convention, merge-field namespacing, newsletter tag, Mailchimp audience and data centre | `mailchimp-journey-builder/references/06-gps-ai-defaults.md` (Section 2A holds the app code register) |
| Colour tokens, typography, components, analytics IDs and head block, localStorage unlock pattern | `gps-ai-html-design-system` |
| Email, booking link, utm tags, Andrew's credential blocks, call-to-action wording | `gps-ai-contact-and-cta-standards` |
| House voice rules | `gps-ai-brand-qa` |

## Per-app identity (decide at intake, record in the app code register)

| Item | Convention | Example (Knowledge Vault Audit) |
|---|---|---|
| Short code | 2 to 4 lowercase letters, unique in the register | `kva` |
| Source tag | `source-{app-slug}` | check the live app |
| Band or tier tags | `{appcode}-{band}`, using the prefix recorded in the register; standard bands are aligning, proving, scaling | `kva-risk-critical` (built before the standard bands) |
| Result merge fields | `{APPCODE}SCORE`, `{APPCODE}TIER` (10 characters at most) | `KVASCORE`, `KVATIER` |
| localStorage keys | `gps-ai-{tool-slug}-...` as in `gps-ai-html-design-system`, unique in the series | check the live app |
| Function | `netlify/functions/subscribe.js` (renamed only to escape a stuck function, `failure-modes.md` F13) | check the live app |
| utm campaign | `{tool-slug}` as `utm_campaign` on every booking link | check the live app |
| Persistent tags | `diagnostic-taken` and `welcome-hold` (or `ai-business-newsletter` for a form with no series of its own; email order, 18 Dec 2026), never cleared by the form; `lead-magnet-diagnostic` too when the app is a lead magnet | - |

## AI Deskilling Series

One shared Mailchimp audience. Status as recorded in the app code register on 8 October 2026:

| No. | App | Short code | Built to the namespacing standard? |
|---|---|---|---|
| 01 | Productivity Paradox | not assigned | No |
| 02 | Skills Debt Diagnostic | not assigned | No |
| 03 | Institutional Knowledge Risk (Knowledge Vault Audit) | `kva` | Yes (v11, live) |
| 04 | The Workslop Problem | not assigned | No |
| 05 | Who Is Most at Risk | not assigned | No |
| 06 | The Training Gap | not assigned | No |
| 07 | Master Diagnostic (multi-concept, Mode B) | not assigned | No |

When an older app is next changed, assign its code in the register first and move it to namespaced fields and exclusive band tags in the same change.

## Experiment tags in use

The experiment (`exp-`) tags carried forward from earlier versions of this skill. Confirm which app uses them before reusing; clear them all before applying one (`mailchimp-api.md`).

```javascript
const EXPERIMENT_TAGS = {
  correspondence: 'exp-client-correspondence',
  meetings:       'exp-meeting-notes',
  queries:        'exp-client-queries',
  research:       'exp-tax-research',
  workpapers:     'exp-workpaper-drafts',
};
```

## Series navigation

Record each live app's URL here when it is confirmed, so apps can link to each other. Until a URL is recorded, ask Andrew for it rather than guessing a Netlify address.

| No. | Live URL |
|---|---|
| 01 to 07 | To confirm with Andrew |
