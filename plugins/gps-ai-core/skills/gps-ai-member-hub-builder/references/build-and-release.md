# Building a hub and handing it over for publishing

Read when a change on `source` is ready to go to the practice copy and then live. The live check itself belongs to `gps-ai-website-publish-and-verify`.

## Branches

- `source`: everything editable (programme.json, handouts, certificate files, code, tests). Never published.
- `preview` (practice copy) and `main` (live): only the built output from `deploy/` (`public/`, `functions/`, `netlify.toml`, `README.md`, `.gitignore`). Keeping source, tests and PDFs off them keeps every function small (on the founding hub, extra files once grew each function from 0.37 MB to 1.6 MB).
- Netlify branch deploys: `preview` only, never "All" (`source` must not publish).

## Steps

1. On `source`: set `programme.json` `version` to the live version plus 0.1 (a new first number for a new cohort) and write `versionNote`; `npm test` (all must pass), then `npm run deploy`. It refuses a hub that still holds the template sample, and prints the Identity email subjects.
2. If the email subjects changed, Andrew pastes the printed ones into Netlify (`identity-and-sign-in.md`).
3. Commit and push `source` (fetch first so the push is a fast-forward).
4. Branch from whichever of `origin/main` and `origin/preview` is newer; replace everything except `.git` with the contents of `deploy/`; confirm only the five built items are tracked; commit and push `preview`.
5. Practice checks (`gps-ai-website-testing`) and Andrew's yes.
6. `gps-ai-website-publish-and-verify`: push the same commit to `main` as a fast-forward, then the live check. If `main` moved since you branched, re-check: README-only changes can be merged; published changes mean stop, tell Andrew, rebuild from the merged `source` and rehearse again.

## Watch-outs

1. Function count and sizes come from the README and the last good deploy; never from memory. A size jump means unwanted files were packed in.
2. `get-project` can show the previous deploy for a minute or two after a push; check again rather than worrying.
3. Read `/version.txt` at the deploy's own address, `https://<deploy id>--<hub>.netlify.app/version.txt`. Finding the deploy id: for live, `get-project` gives the current deploy; for the practice copy, read it from the Deploys page (Claude in Chrome: `find` "Go to deploy details"; or Andrew reads it out), or from the request logs (observability `get-topk` with `urls_with_query`, about 95 seconds after the push) when an address there carries it. Then confirm it with `get-deploy-for-site`. Never guess an id. WebFetch keeps its own copy of an address for about 15 minutes and ignores a `?check=` query, so the plain address or a query can show the old version (Stage 4 finding F1; method in `gps-ai-website-publish-and-verify`, Workflow 3). Andrew's own browser does respect a query: he can open `/version.txt?check=1` if the deploy address cannot be read.
4. Identity's own `/.netlify/identity/user` 400 responses (expired saved logins) and a `robots.txt` 404 from your own check are not hub errors.
5. Hub builds run in the workspace clone (npm works there; the device shell has no network).
