# Environment variables (keys and settings in Netlify)

Read whenever a key or setting is added, changed or checked on a GPS-AI site, including the functions region.

## The rules

1. **Names in the repository, values only in Netlify.** `.env.example` lists the names; nobody types a value into a file, a chat or a document.
2. **Andrew pastes values himself.** Claude tells him the name, where to find the value, which contexts, and what he should see. If a key ever appears in a chat or screenshot, tell Andrew to roll (replace) it at once.
3. **A setting applies only after a new deploy.** Rebuild as `gps-ai-website-publish-and-verify` says: an empty commit to `preview`, and to `main` only with Andrew's yes once the site is live (a live setting change reaches people). Netlify's **Trigger deploy** button rebuilds only the live branch, so it does not refresh the practice copy.
4. **Contexts**: Netlify can hold a different value per deploy context. Production is the live site; Branch deploys covers `preview`; Deploy previews covers pull requests.

## Public site template

| Name | Contexts | Where Andrew finds it |
|---|---|---|
| `MAILCHIMP_API_KEY` | All | Mailchimp, **Profile**, **Extras**, **API keys** |
| `MAILCHIMP_DC` | All | The end of the API key (for example `us6`) |
| `MAILCHIMP_LIST_ID` | All | Mailchimp, **Audience**, **Settings**, **Audience name and defaults** |
| `STRIPE_SECRET_KEY` | Live key in Production only; test key in every other context | Stripe, **Developers**, **API keys** (Test mode on for the test key) |
| `ZOOM_JOIN_URL` | All (optional) | Zoom meeting invite link (`zoom.md`) |
| `EXTRA_CODES` | As needed (optional) | Agreed codes, comma-separated (`partners-and-codes.md`) |

The site's own README is the final word on its names; read it if it differs.

## The functions region (both templates)

Not a variable, but a setting with the same rebuild rule. GPS-AI's functions run in **Asia Pacific (Sydney)**: Australian data stays in Australia (Andrew, 6 Nov 2026). New Netlify projects run functions in US East (Ohio) until it is changed (a Pro plan feature). Sign-ups still pass to Mailchimp and Stripe in the United States, as the privacy policy says.
1. **Andrew**: the project, **Cloud compute**, **Functions**, **Region**, **Configure**, **Asia Pacific (Sydney)**, **Save**. The site's README (step 5) has the click path as last checked against Netlify's documentation; follow it if it differs.
2. Rebuild (rule 3). Old deploys keep the region they were built with.
3. `gps-ai-website-publish-and-verify` confirms it in the live check: `get-deploy-for-site` shows `functions_region` `syd` (Ohio shows `cmh`). If it is anything else, tell Andrew; change it only with his yes.

## Member hub template

No keys. Netlify Identity and Blobs are switched on in the dashboard (`gps-ai-member-hub-builder`).

## Adding a variable (Andrew's clicks)

1. Netlify, the project, **Project configuration**, **Environment variables**, **Add a variable**, **Add a single variable**.
2. Key: the exact name. Values: **Same value for all deploy contexts**, or **Different value for each deploy context** for Stripe.
3. Paste the value, **Create variable**.
4. Claude rebuilds (rule 3); Andrew should see the new deploy go green on the **Deploys** page.
5. Claude checks the function logs show no "Mailchimp settings missing" message on the next test.
