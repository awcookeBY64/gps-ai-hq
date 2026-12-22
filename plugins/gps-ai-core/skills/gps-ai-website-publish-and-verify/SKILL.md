---
name: "gps-ai-website-publish-and-verify"
description: "Publishes changes to a GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub) and proves the live site matches: the version label set in the facts file, the push from GitHub, then the live check against the build and the facts. Also rolls a site back to its last good version when a publish breaks something, and the drag-and-drop fallback. Use for \"publish the changes and check they're live\", \"put the changes live\", \"is the live site showing the new version?\", \"the site broke after the update, roll it back\". Not for a new site or putting a site on GitHub (gps-ai-website-starter), rehearsing and testing before opening (gps-ai-website-testing), switching Stripe or another tool to live (gps-ai-website-integrations), or going live with AI Workforce Planner and Supabase apps (founder-guided-golive)."
---

# GPS-AI Website Publish and Verify

A change is not finished when it is built. It is finished when Claude has **proved** the live site shows it. This skill exists because a built-but-unpublished version once left 12 registrants seeing the wrong webinar time.

Analogy for Andrew: GitHub is the filing cabinet; Netlify is the shop window. Claude files the new version in the cabinet, Netlify puts it in the window moments later, and Claude then walks outside and checks the window.

Works with **gps-ai-website-project-page** (after every publish, refresh that page: Part 2 from the facts file, Part 3 Materials rows, Part 1 ticks; a rehearsal site (a `zz-` tag prefix, or its hub) or a throwaway site has no Notion page, so record the publish in its Claude Project doc), **gps-ai-parallel-work-and-handovers** (claim the site before changing it) and **gps-ai-website-testing** (rehearse on the practice copy first, then clean up). New sites and moving a site onto GitHub belong to **gps-ai-website-starter**.

## The setup

- GitHub account: **awcookeBY64**. One **private** repository per Netlify site, named after the site.
- Branch **main** = exactly what is live. Branch **preview** = the practice copy at `https://preview--<site>.netlify.app` (Netlify branch deploys set to `preview` only). See gps-ai-website-testing.
- **Each repository's README is the manual**: how it builds, how many functions and tests it has, and their normal sizes. Read it every time and never type those numbers from memory; they change with each template version.
  - Public site template: Netlify builds `main` on every push.
  - Member hub template: edit on `source`; Claude builds and copies the output to `preview` and `main` (gps-ai-member-hub-builder, `references/build-and-release.md`).
  - The two older hand-built sites (`ai-rollout-sprint-site` and `ai-rollout-sprint-hub`) follow their own READMEs.
- Every site carries a **version label** at `/version.txt`. On a template site it is set in the facts file (`site.version` in `site.json`, `version` in `programme.json`, with its note); the build writes `version.txt` from it, so never edit `version.txt` by hand.
- **Anything not meant to be published stays off main.** For sites with server functions, Netlify packs extra files on main into every function (proved 25 Oct: hub functions grew from 0.37 MB to 1.6 MB). Editable source, tests and handout PDFs go on a separate branch called **source**.
- Secret keys and passwords never go in files. They live in Netlify environment variables and Identity settings, which are untouched by publishing.
- **A Netlify setting change (an environment variable, the functions region) applies only after a new deploy.** Push an empty commit (`git commit --allow-empty`) to `preview`, and to `main` once Andrew says yes (a live site's setting change reaches people), or to both on a site that is not live yet; the functions region covers both branches. Then confirm the new deploy as in Workflow 3 checks 1 and 2.
- How to drive Netlify, WebFetch and Claude in Chrome during these checks (finding a deploy id, reading logs, frozen tabs): `gps-ai-website-testing`, `references/tools-and-tips.md`.

## Workflow 1: Publish a change (the normal route)

1. **Check for other sessions first.** Check the "Being worked on now" box and claim the site (`gps-ai-parallel-work-and-handovers`; a rehearsal or throwaway site is claimed on the board of the project it is for; if none fits, ask Andrew). Fetch main, read the newest project docs and the live `/version.txt` (at the current deploy's own address, as in Workflow 3 check 2). If live is newer than expected, stop and reconcile before editing.
2. **Make the change** in a clone of the repository, following its README (for a template hub: edit on `source`, `npm test` until all pass, `npm run deploy`, copy the built output across).
3. **Set the version label**: next number (v2.1 to v2.2; a new cohort or major change moves the first number), today's date, one-line note. On a template site set it in the facts file (`site.version`, `site.published` and `site.versionNote` in `site.json`; `version` and `versionNote` in `programme.json`). On the two older hand-built sites, edit `version.txt` itself as their README says (repository root, or `public/version.txt` when `publish = "public"`; lines: name, `version:`, `published:`, `source:`, `note:`).
4. **Rehearse on the practice copy** for anything prospects or participants will see: push to `preview`, check it, show Andrew, get his yes (gps-ai-website-testing, Workflow 1). Invisible fixes can skip this.
5. **Push to main** (the same commit, fast-forward) with a plain-English message. Never force-push; never rewrite main's history.
6. **Run the live check** (Workflow 3). Only then tell Andrew it is live.

Andrew's only part in this route is looking at the practice copy and saying yes. Afterwards tell him in one line what changed and that it is live and checked, and remove the claim.

## Workflow 2: Fallback (drag and drop)

Use only if GitHub or the Netlify link is broken. Drag-and-drop still works on a linked site; the next push to main replaces it.

1. Claude prepares the upload folder (the built output the README names) in Andrew's project folder, named `<Site>_v<N> (drag this folder to Netlify)`, and moves the previous one to `Superseded`.
2. Andrew, one step at a time: open `app.netlify.com/projects/<site>/deploys`, drag the **folder, not the zip**, onto the drop area (a zip drops the functions), wait for **Published**.
3. Claude runs the live check, then **commits the same files to main** so GitHub and live match again.

## Workflow 3: The live check (always, after every publish)

Run all five checks. Report the result to Andrew in five lines at most; say exactly what failed if anything did.

1. **Right copy is live.** Netlify reader `get-project` gives the current deploy (it can show the previous one for a minute or two after a push: check again); `get-deploy-for-site` must show `branch: main` and the `commit_ref` Claude just pushed, state `ready`, and for a site with functions `functions_region` Sydney (shown as `syd`; Ohio, Netlify's default, shows as `cmh`). Australian data stays in Australia (Andrew, 6 Nov 2026): if the region is anything else, tell Andrew and, with his yes, set it as the site's README says (Andrew's click), rebuild, and check again. **Finding the deploy id:** for live, `get-project` gives the current deploy. For a practice copy (a branch deploy), read it from the Deploys page (Claude in Chrome: `find` "Go to deploy details"; or Andrew reads it out), or from the request logs (observability `get-topk` with `urls_with_query`, about 95 seconds after the push) when an address there carries it. Then confirm it with `get-deploy-for-site`. Never guess an id.
2. **Version label.** Read `/version.txt` at the deploy's own address, `https://<deploy id>--<site>.netlify.app/version.txt`, which is new for every deploy. WebFetch keeps its own copy of an address for about 15 minutes and ignores a `?check=` query, so the plain address or a query can show the old version (Stage 4 finding F1). It shows the new version and date. The workspace shell cannot reach netlify.app; use WebFetch. If WebFetch fails, or its approval goes unanswered, ask Andrew to open `/version.txt?check=1` on the site's usual address (or the `preview--` address for the practice copy) in his own browser (a browser does respect the query) or to send a screenshot of the deploy list, instead of retrying.
3. **Functions.** The deploy lists the number of functions the README states (or, failing that, the last good deploy), with sizes in the range the README and the last good deploy show (the public site template's README gives the size Netlify reports, about 285 KB a function; a hub's README gives no size, so compare with the last good deploy). A size jump means unwanted files were packed in: fix before going further. Same fingerprint (`d`) as the last good deploy means byte-identical, but a function's fingerprint changes whenever the facts change, so that comparison proves something only when the facts file did not change.
4. **Facts on the page.** WebFetch the pages that show facts (dates, times, prices, codes, links), one fetch at a time while Andrew is at the screen (an approval card times out after about a minute), and compare with the facts file and Part 2 of the project page (a rehearsal or throwaway site: its Claude Project doc). WebFetch sees only visible text, and some pages decide their content in the browser:
   1. **Never take an enrolment status** ("open", "opens soon", "closed") from WebFetch: every banner is in the page and the browser picks one, so WebFetch reads all three (finding F3). Check it in Chrome or ask Andrew.
   2. Hidden parts (thank-you steps, the hidden Forms copy) need a look in Chrome or a local build (`npm run build`, then read `public/`).
   3. Timed opening and sign-in pages: check in Chrome or ask Andrew to look.
5. **No errors.** Netlify observability `get-topk` (functions) and `get-counts` (status_codes) for the minutes since publishing show no error counts (filter by `Branch` to separate practice copy from live). A `robots.txt` 404 is normal on a member hub (the hub template makes no such file), on public sites made before public-site template v2.0 and on the two older hand-built sites; on a v2.0 public site it is a fault. For sign-in sites, if function code changed, ask Andrew to sign in in a fresh private window (a browser can run the old page script for up to an hour after a publish, and Ctrl + Shift + R may not be enough) and confirm his home page and Admin page, then recheck the logs. Then prove a non-admin too, because admins skip the checks participants meet: Andrew signs in on the live site with a `+test` non-admin account (he sets its password; Claude never types it) and confirms he sees the content, with a future access-end date where the site has one; delete the account the same day (gps-ai-website-testing, Workflow 3).

Then update the project page: refresh Part 2 from the facts file (live version and date); Materials rows (Version, Last changed); tick the Part 1 step. A rehearsal or throwaway site: record the version and check results in its Claude Project doc instead.

## Workflow 4: Roll back to the last good version

When a publish breaks something people can see, put the last good version back first and find the cause second.

1. **Tell Andrew straight away**, in plain words: what is broken and that the last good version is going back. A rollback never waits for a claim: glance at the "Being worked on now" box and, if another chat holds the site, name it to Andrew.
2. **Put it back.** Claude reverts the faulty commit on main with a new commit (never force-push or rewrite history) and pushes; Netlify publishes the earlier state. If Claude cannot push, or the site must come back faster, Andrew clicks one step at a time: `app.netlify.com/projects/<site>/deploys`, the last deploy marked as working, **Publish deploy**. Claude then reverts main to match, so the next push does not bring the fault back. On a template hub, `main` holds only built output: also revert the change on `source` and bring `preview` back in line, or the next build brings the fault back (how: `gps-ai-member-hub-builder`, `references/build-and-release.md`).
3. **Run the live check** (Workflow 3) on the restored version, update the project page (or the Claude Project doc), and tell Andrew what happened, what was restored and what the fix will be. If the fix would help every site, log it in the template's HARVEST list (gps-ai-website-starter).

## Rules

- Never say "live" until the live check passes.
- Never paste, request or store secret keys; if one appears in a screenshot or chat, tell Andrew to roll (replace) it.
- Confirm before deleting or overwriting anything on Andrew's computer; old upload folders go to Superseded.
- One change, one push, one check. Batch only small related changes.
- If a step fails twice, stop and explain in plain words what happened, with options.
- British English, plain words, no jargon in anything said to Andrew.

## Skill record

- Version: 2.3 (11 November 2026)
- Optimised for: Opus 5.5 and Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > gps-ai-website-publish-and-verify
- Recent changes (last 3):
  - 2.3 (11 Nov 2026): rehearsal and throwaway sites record publishes in their Claude Project doc, not a Notion page; Workflow 1 step 1 claims the site with gps-ai-parallel-work-and-handovers (a rollback never waits for a claim)
  - 2.2 (11 Nov 2026): Stage 4 rehearsal loose ends: the live check reads `/version.txt` at the deploy's own address instead of `?check=` (F1), confirms the Sydney functions region, rebuilds after a setting change, never takes an enrolment status from WebFetch (F3), reads function sizes and fingerprints correctly (F4), treats a `robots.txt` 404 as a fault on v2.0 public sites (F5), and checks in a fresh private window
  - 2.1 (9 Nov 2026): live check 5 adds a `+test` non-admin sign-in on the live site when function code changed (from the ADM attendee hub "access has ended on first sign-in" fault)