# Deploying GPS-AI Netlify apps

Andrew deploys; Claude prepares and checks. Deploys from Claude's own cloud workspace through Netlify's API or proxy tooling are not reliable (two genuine attempts returned 403 Forbidden on 10 September 2026, and a third was blocked before reaching Netlify), so don't try variations of that route.

## Choosing the method

| Situation | Method |
|---|---|
| The default | Claude builds and checks a deploy zip; Andrew drags it into the site's **Deploys** page, one step at a time with `founder-guided-golive` |
| Andrew already has the Netlify command line set up on his computer, or asks for it | The CLI commands below, run on his computer |

A Netlify Drop site (deployed by dragging files, no git connection) shows "Netlify Drop" or "Build from drop deployment" on its Deploys page. Drop sites have **no** "Trigger deploy > Clear cache and deploy site" option; that exists only on git-linked sites. Don't send Andrew looking for it.

## Building the zip

Build from an explicit list of the files the site needs. Never zip the whole folder: documentation files can carry IDs that trip Netlify's secrets scanner (production incident AP-2), and stray files bloat the deploy.

```bash
cd app-folder
zip -r ../appname-deploy-YYYY-MM-DD.zip index.html netlify.toml \
  netlify/functions/subscribe.js            # add thank-you.html, package.json and any other functions the app has
unzip -l ../appname-deploy-YYYY-MM-DD.zip   # first entries must be index.html and netlify.toml, at the root
python3 <skill>/scripts/validate_app.py --html index.html --sub netlify/functions/subscribe.js \
  --toml netlify.toml --zip ../appname-deploy-YYYY-MM-DD.zip
```

Files inside a subfolder (`my-app/index.html`) is the most common historical failure: Netlify never finds `netlify.toml`, never registers the function, and quietly keeps serving the old site.

## The command line route (when available)

```bash
npm install -g netlify-cli            # once
netlify link                          # once per project folder
netlify deploy --dir=. --functions=netlify/functions          # preview, not live
netlify deploy --dir=. --functions=netlify/functions --prod   # live
```

## Confirming a deploy worked

1. Deploys page: the new deploy shows **Published**.
2. Functions page: `subscribe` (or the app's function name) is listed.
3. Open the function's real-time log before running the test protocol.

## Proving the code actually changed

"Published" and a new deploy ID prove a deploy happened, not that the running function changed. With the Netlify connector (deploy reader):

1. `get-project` for the site; the current deploy ID is `currentDeploy.currentDeploy.id`.
2. `get-deploy-for-site` with that ID; note each `available_functions[]` entry's `d` (content digest) and `c` (build time).
3. Compare with the previous deploy. Identical `d` and `c` mean the function did not change, whatever the dashboard says. A new `d` and a `c` matching the deploy's `published_at` mean it rebuilt.

Do this before asking Andrew to re-check which file he dragged. If two uploads that are verified correct both leave the function unchanged, it is the function-cache lock: `failure-modes.md` F13.

## Secrets scanner stops the build

If Netlify's scanner flags the values of legitimate keys (production incident AP-3), Andrew adds one environment variable, saved as plain text, not as a secret:

| Name | Value |
|---|---|
| `SECRETS_SCAN_OMIT_KEYS` | `ANTHROPIC_API_KEY,MAILCHIMP_API_KEY,NETLIFY_API_TOKEN,RESEND_API_KEY,MAILCHIMP_LIST_ID` |

Then redeploy the same zip; no file changes are needed.

## Environment variables checklist for every new site

`MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID`, `MAILCHIMP_DC`, scoped to Functions. Claude never asks Andrew to paste a key into the chat; he enters it directly in Netlify.
