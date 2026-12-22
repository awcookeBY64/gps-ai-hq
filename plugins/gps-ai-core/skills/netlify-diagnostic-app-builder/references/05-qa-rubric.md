# QA rubric - GPS-AI Netlify apps

48 checks: 39 run automatically by `scripts/validate_app.py` (IDs H, S, T, Z) and 9 done by reading (IDs M). The validator runs only the checks that apply to the files it is given, so its total varies. Checks marked "keyword" only look for the right words in the code; confirm them by reading. Use the whole rubric for Mode C reviews and after every build or change.

Severity: **P1** blocks deployment. **P2** fix before this version ships unless Andrew accepts it. **P3** improvement for the next version.

## Automated - index.html (H)

| ID | Sev | Check |
|---|---|---|
| H1 | P1 | GA4 Measurement ID `G-M5GSBDZSF5` present (every page) |
| H2 | P1 | Clarity Project ID `wzp681748c` present (every page) |
| H3 | P1 | No bare `mailto:` links; email links use `openEmail()` from `gps-ai-contact-and-cta-standards` |
| H4 | P1 | The form calls `/.netlify/functions/<name>` and that function file exists |
| H5 | P2 | No `_redirects` reference; redirects live in `netlify.toml` |
| H6 | P2 | `window.open(url, '_blank', 'noopener,noreferrer')` |
| H7 | P2 | `progressPct` (camelCase), never `progress_pct` |
| H8 | P2 | Result badge colour comes from a design token, never `info.color` |
| H9 | P2 | `r-email-notice` is not hard-coded with class `show` |
| H10 | P2 | One `freshStart()` function, no `startFresh()` wrapper |
| H11 | P2 | `:root` token block with current names (`--navy`, `--teal`); no deprecated `--primary`, `--accent`, `--text`, `--bg`, `--border` |
| H12 | P2 | Barlow font loaded |
| H14 | P2 | Every Calendly link in an `href` carries utm tags (`gps-ai-contact-and-cta-standards` Section 1) |
| H18 | P2 | Print CSS uses `counter(page)` only, never `counter(pages)` |

## Automated - subscribe.js (S)

| ID | Sev | Check |
|---|---|---|
| S1 | P1 | `require('crypto')` at the top level, outside the handler |
| S2 | P1 | Environment variables are exactly `MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID`, `MAILCHIMP_DC` |
| S3 | P1 | No hard-coded audience ID and no fallback after `process.env` |
| S4 | P1 | Tags applied through the `/members/{hash}/tags` endpoint |
| S5 | P1 | No `tags` field inside a PUT member body |
| S15 | P2 | Tags in a POST member body are also applied through `/tags` for returning contacts |
| S6 | P2 | Members upserted with PUT (or POST with a Member Exists branch that updates and re-tags) |
| S7 | P1 | Responses tested with `res.ok`, never `status === 200` |
| S8 | P1 | Archived contacts re-subscribed with an explicit PATCH (keyword) |
| S9 | P1 | Unsubscribed contacts never re-subscribed (keyword) |
| S10 | P1 | Mailchimp error body (`title`, `detail`, `errors`) logged on failure (keyword) |
| S11 | P2 | Organisation in `COMPANY`, never `ORGNAME` |
| S12 | P1 | Result merge fields namespaced (`{APPCODE}SCORE`, `{APPCODE}TIER`), never bare |
| S13 | P2 | Band or tier tags exclusive: all cleared, current one applied (keyword) |
| S14 | P2 | Tag names lowercase-hyphenated |
| S16 | P2 | Source and experiment tags cleared before they are applied again (keyword) |

## Automated - netlify.toml (T) and the deploy zip (Z)

| ID | Sev | Check |
|---|---|---|
| T1 | P1 | `node_bundler = "esbuild"`, never `zisi` |
| T2 | P1 | Content Security Policy allows GA4 and Clarity in `script-src`, `connect-src` and `img-src` |
| T3 | P1 | `api.mailchimp.com` absent from the CSP (Mailchimp is called server-side) |
| T4 | P2 | Separate headers block for `/` so a redeploy shows at once |
| Z1 | P1 | `index.html` and `netlify.toml` at the root of the zip |
| Z2 | P1 | No `.md` files in the zip |
| Z3 | P1 | Function files inside `netlify/functions/` |
| Z4 | P2 | No `_redirects` file |
| Z5 | P1 | No stray system files or `.env` files |

## Manual (M)

| ID | Sev | Check |
|---|---|---|
| M1 | P1 | Every question is a statement where 5 is best practice and a higher score always means better practice |
| M2 | P1 | No binary trigger phrases: have you, do you, has, does, are there, at least one, any |
| M3 | P1 | Every question passes the midpoint test (`SKILL.md` Step 2) |
| M4 | P2 | Questions, result text, flags and calls to action are specific to this concept; none could sit unchanged in another app |
| M5 | P1 | The localStorage prefix is unique in the series (the validator lists the keys) |
| M6 | P2 | Form validation: one boolean per field, one `setFieldError(field, message)` call per field, one early return after all checks; `scrollIntoView` called once, after the loop, on the first error |
| M7 | P2 | `aria-live` only on regions whose content changes |
| M8 | P2 | The `subscribe.js` header names this app, and its short code is in the app code register |
| M9 | P1 | Andrew's credential blocks and the call to action follow `gps-ai-contact-and-cta-standards` (content, then Andrew block, then CTA; booking first) |

## Mode C report template

```
REVIEW - [app name] - [date]
Validator: [n] checks run; [n] P1 failures, [n] P2 warnings
Manual: [n] of 9 passed

Must fix before deploying (P1):
1. [ID] [what is wrong, in plain words] - [proposed fix]
Should fix (P2):
-
Could improve later (P3):
-
Not checked, and why:
-

Proposed next step: apply the P1 and P2 fixes once Andrew approves.
```
