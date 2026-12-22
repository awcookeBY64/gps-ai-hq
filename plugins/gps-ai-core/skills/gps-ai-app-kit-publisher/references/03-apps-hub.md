# 03 - The Apps hub (apps.gps-ai.com.au)

How the live Apps site is changed, published and checked. The site's current facts (repository, file list, `netlify.toml`, deploy log, standing decisions) are in the Claude Apps project doc `claude/APPS-HUB-SITE.md`; read it first and update it last.

Contents: 1 Shape · 2 The golden rule · 3 Adding or changing an app · 4 Switches and scheduled go-live · 5 Publishing a change · 6 Live check · 7 Rolling back · 8 Records · 9 Boundaries

## 1. Shape (decided by Andrew, 14 to 16 December 2026)

- **Home page** = the Apps overview: what the apps are, why they matter, how to use them, then one card per app (picture, one or two sentences, labels, a link on the name, the picture and the button). Booking button: Getting the Most from AI, `utm_campaign=apps-hub`.
- **One folder per app**: `/<app-slug>/index.html` with its pictures in `/<app-slug>/img/`. Exception: Meeting Prep's pictures sit in `/img/meeting-prep/` (first page; leave them there). Card pictures sit in `/img/apps/`.
- **Hosting**: Netlify project `gps-ai-apps`, published automatically from the private GitHub repository `awcookeBY64/gps-ai-apps`, branch `main` (since 16 Dec 2026). One DNS record points the subdomain at Netlify. The main site's Resources > Apps menu item links here.
- **Repository layout** (since 16 Dec 2026): `site/` holds every website file, including pages that are switched off; `apps.json` is the switch panel (section 4); `build/build-site.mjs` builds `dist/` from `site/` and `apps.json` at every publish and preview, and `dist/` is what Netlify publishes; `netlify/functions/golive-check.mjs` is the 5:00am go-live check; `netlify.toml` (top level) sets the build command, `publish = "dist"`, the functions folder, the security headers and picture caching; `apps-source/` is a private backup of each app's own code (never published); `README.md` explains the process in plain English, including switching (never published).
- **Build hook**: "Scheduled go-live (5am check)" for branch `main`; its address is in the secret Netlify environment variable `BUILD_HOOK_URL` (Production). Never write the hook address in a record, a message or the repository.
- **Netlify settings**: production branch `main`; branch deploys for the production branch only; Deploy Previews for any pull request against `main`.
- **Claims**: work on the site is claimed on the Notion page P26-065 "Apps hub (apps.gps-ai.com.au)" before any change.

## 2. The golden rule

**`main` is the live site, and nothing reaches `main` without Andrew's yes on that change.** Analogy: a printer's proof. Claude prepares the proof (a branch and its Deploy Preview), Andrew signs it off, and only then does it go to print. Never commit or push straight to `main`; never force-push.

## 3. Adding or changing an app

1. Mode K has produced the guide page artifact, the card wording and the card picture, and Andrew has approved the kit bundle (page and hub card, prompt, posts, tracking name, go-live date); the Deploy Preview shows the card in place before his yes.
2. The tracking name `build-your-app-<app-name>` is registered in `gps-ai-contact-and-cta-standards` (approved in the bundle).
3. Claim P26-065. One pull request carries the page and its `apps.json` entry set to the approved date; Andrew's yes on it is the go-live approval.
4. Nothing in another app's folder changes, apart from a change Andrew asked for.
5. When an app's own code changes (a new artifact version), copy its `index.html` into `apps-source/<app-slug>/` in the same pull request, and check its sha256 matches the artifact's (`list_files`).
6. A new app always arrives switched off or scheduled (section 4), never straight on.

## 4. Switches and scheduled go-live (Andrew, 16 December 2026)

Analogy: `apps.json` is a panel of light switches by the front door, one per guide page. The switch covers the guide page and its card only; the apps themselves run inside Claude.

1. **Statuses**: `"on"`; `"off"`; or a date `"YYYY-MM-DD"`, live at 05:00 Perth that morning. Off or not yet live = no card, no page, no pictures; the address returns 302 to the home page, so there is nothing for search engines to list.
2. **A new app's entry**: `slug`, `name`, `status` and `files`, listing every file and folder that belongs only to that app (its folder, its card picture, any pictures elsewhere). Mark its home-page card with `<!-- app:<slug> -->` and `<!-- /app:<slug> -->`, each on its own line, around the `<article class="app-card">` block.
3. **Flipping a switch**: a one-line change on a branch named `switch/<slug>-<on|off|date>`, pull request, Deploy Preview (a scheduled page shows as it will look before its date), Andrew's yes, merge. Never by any other route.
4. **What stops a build** (and leaves the live site as it was): a typo in a status, a date that does not exist, a card with no switch, a switch with no card, or a page linking to a page that is off. `APPS_NOW` (a test clock) works only in previews and local runs.
5. **The morning check** runs at 5:00, 5:15 and 5:30 Perth and republishes `main` through the build hook only when a page's go-live time has passed within the last three hours and the live build lacks it; otherwise it does nothing.
6. **On a go-live morning** (about 5:05am Perth): check the function log (Netlify > Functions > golive-check: "asked Netlify to publish main") and the deploy list ("Scheduled go-live: <slug>"), then run the live check for that page. If the check did not fire, publish `main` by hand (Deploys > Trigger deploy > Deploy project), tell Andrew, and record it.
7. **Cost**: each go-live is one production deploy (15 credits on Andrew's Pro credit plan, 5,000 a month); the check itself costs next to nothing; previews and rollbacks are free.

## 5. Publishing a change

1. **Get the repository.** Attach it with `add_repo` (owner `awcookeBY64`, repo `gps-ai-apps`, push access) and clone it. If GitHub refuses, Andrew adds the repository to the Claude GitHub app (github.com/settings/installations > Claude > Configure).
2. **Make the change on a branch** named after it (for example `add/sharing-check` or `fix/home-card-wording`): the new app folder in `site/<app-slug>/` (the guide page artifact's `index.html` and pictures, read with `read_file` using `paths`), with the live-page standards applied (blueprint section 6: title, canonical and preview tags), the new card in `site/index.html` and the card picture in `site/img/apps/`.
3. **Check**: run `node build/build-site.mjs` (it prints which apps are on, off or scheduled), then `scripts/prepare_deploy.py --snapshot dist --netlify-toml netlify.toml --check-only` (run from the repository root; `dist/`, not `site/`). It fails on a link to a missing file, a claude.ai artifact link on a public page or a missing `netlify.toml`, and warns when a page lacks the page standards. Also run `git diff --stat main` and confirm that no live file was deleted unless Andrew asked. Scan for keys and passwords. Fix every failure; report every warning to Andrew.
4. **Push the branch and open a pull request** with the REST API (GraphQL is not available): `gh api repos/awcookeBY64/gps-ai-apps/pulls -f title='...' -f head='<branch>' -f base='main' -f body='...'`. Netlify builds a **Deploy Preview** in under a minute at `https://deploy-preview-<n>--gps-ai-apps.netlify.app`; read its state from the commit statuses (`gh api repos/awcookeBY64/gps-ai-apps/commits/<sha>/statuses`).
5. **Check the preview yourself** (Claude in Chrome: pages, pictures, links, page standards), then show Andrew the preview link and what changed, and ask in one line whether to put it live.
6. **On Andrew's yes, merge**: `gh api -X PUT repos/awcookeBY64/gps-ai-apps/pulls/<n>/merge -f merge_method=merge -f commit_title='Merge #<n> (approved by Andrew, <date>)'`. Netlify publishes `main` within about a minute. Read the deploy with the Netlify connector (project `gps-ai-apps`, site id `72a583c7-dfb5-46f1-8b2a-d3a569d6f27a`): `state: ready`, the merge commit, and a summary that says **"2 header rules processed"** and **"1 function deployed"** (and "N redirect rules processed" when an app is off or not yet live).
7. **No change goes live by any other route.** Drag-and-drop is retired: use it only if GitHub or the Netlify link is broken, with Andrew's yes, dragging a zip of the built `dist/` folder (from `node build/build-site.mjs`, which writes `_redirects` for any app that is off) checked by `prepare_deploy.py`. A drag-and-drop deploy carries no morning check, so a scheduled page would need publishing by hand.

**Netlify clicks** (settings, rollback): use Andrew's **Green A** Chrome browser (green A profile circle, signed in as andrew@growthandprofit.coach; Claude in Chrome deviceId starting 2d8be80e on 19 Dec 2026). It is signed in to Andrew's Netlify team and GitHub. His other browser, **Purple A** (andrew.cooke@business-gps.com.au), may show a different, empty Netlify account. The names "Browser 1" and "Browser 2" swap between screens and sessions, so select Green A by its deviceId (`list_connected_browsers`, then `select_browser`) before any Netlify step, never by its name, and ask Andrew if unsure. GitHub may ask Andrew to confirm a settings change with GitHub Mobile ("sudo mode"); that step is always his.

## 6. Live check (after every merge)

1. Every page and picture opens at the real address over https and matches the build: fetch each file in Claude in Chrome on `https://apps.gps-ai.com.au/` and compare its sha256 with `dist/` from `node build/build-site.mjs` (the snapshot script run again also gives the full list). On a Deploy Preview, Netlify adds a review toolbar (`<div ... data-netlify-deploy-id ...>`) to the end of every page; strip it before comparing fingerprints.
2. The security headers (CSP, Permissions, Referrer, X-Content-Type-Options) are on every file; `/img/*` has the one-week cache; `netlify.toml`, `apps.json`, `build/`, `apps-source/` and `README.md` return 404; `/.netlify/functions/golive-check` returns 403 to visitors.
3. For every app that is off or not yet live: no card on the home page, and its address returns 302 to `/`.
4. Every link works, including the booking button with the right `utm_campaign`, the newsletter link with the right `utm_content`, the privacy link and the home link.
5. Copy the prompt shows "Copied. Now paste it into Claude." and the fall-back selects the text.
6. GA4 and Clarity load and send (network requests to `googletagmanager.com/gtag/js`, `clarity.ms/tag` and their collect calls); the console shows no security-setting (CSP) errors from the site's own code (Andrew's browser extensions can cause harmless `data:` blocks; say so if you see them).
7. The page reads correctly at 375 px and in dark mode (check the Deploy Preview before merging if the live window cannot be resized, and say so).
8. No claude.ai artifact link appears in any public place.
9. After a change to the build step or the morning check: Netlify > Functions > golive-check > **Run now** logs "Go-live check ... nothing due" (or the page it would publish).

## 7. Rolling back

1. **Fastest (one click, a minute):** in Netlify (Green A browser), project `gps-ai-apps` > **Deploys** > click the last good deploy > **Publish deploy** > **Publish**. The live site switches back at once.
2. Current Netlify does **not** lock auto publishing when an older deploy is published (tested 16 Dec 2026); it offers **Lock to stop auto publishing** instead. If the fix will take a while, or a page is scheduled to go live in the next few days, click it so a stray merge or the 5:00am check cannot republish the broken version, and unlock when the fix is merged. Rolling back to a deploy from before 16 Dec 2026 also removes the morning check until a newer deploy is published again.
3. **Then make the repository match:** open a pull request that reverses the bad change (Andrew's yes, as always), so the next publish does not bring it back. If auto publishing was locked, unlock it once that pull request is live.
4. Last resort: the newest `BACKUP-...` snapshot zip in Andrew's Downloads (from `scripts/site-snapshot.js`) holds the site's public files as they were; take a fresh one before any risky change.

## 8. Records (after every merge)

1. `claude/APPS-HUB-SITE.md`: the file list if it changed, the deploy line (date, pull request number, merge commit, Netlify deploy id, what changed, live check result), keeping the last five entries, and any new standing decision.
2. `claude/APPS-REGISTER.md`: the app's line (page, switch, next step) and the "Guide page switches" line at the top; the app file's Kit section (date live, switch, last checked).
3. Notion P26-065: the "Where we are" callout, a work log line, the claim removed; Inbox tasks for what is left.
4. If hub work is unfinished, replace the hub handover in the Claude Apps project (`gps-ai-parallel-work-and-handovers`).

## 9. Boundaries

The hub is not a "GPS-AI site" in the sense of `gps-ai-website-starter` (an event, webinar, sprint or offer site with a facts file), so those skills' facts-file, version-label, practice-copy and testing steps do not apply; it has no `preview` branch, because each pull request gets its own Deploy Preview. If the hub grows to need a member area, sign-in or payments, plan it through `gps-ai-app-prd-builder` first.
