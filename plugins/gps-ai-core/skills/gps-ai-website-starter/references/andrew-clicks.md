# Andrew's clicks

Read when Andrew has to do something on GitHub, Netlify or a domain host. Give him one step at a time: where to go, exactly what to click, and what he should see. Wait for his "done" before the next step. He pastes keys himself; never ask him to send a key to you.

The template README holds each template's own Netlify steps; this file adds the access steps the README assumes and what Andrew should see.

## Contents
- A. New site from a template
- B. Existing site onto GitHub
- C. Snags seen before

## A. New site from a template

**A1. Make the repository.**
- Go to `github.com/awcookeBY64/gps-ai-template-public-site` (or `...-member-hub`).
- Click the green **Use this template** button, then **Create a new repository**.
- Hub only: tick **Include all branches** (the `source` branch is needed). It is easy to miss: if the new repository has only `main`, Claude creates them itself once it has access (A2): `source` from the template's `source` branch, `preview` from `main`.
- Owner `awcookeBY64`; name as agreed (`references/templates.md`); tick **Private**; click **Create repository**.
- He should see the new repository's file list, with "generated from awcookeBY64/gps-ai-template-..." under its name.

**A2. Give Claude access.**
- Go to `github.com/settings/installations`, click **Configure** next to Claude.
- Under **Repository access**, choose the new repository from **Select repositories**, click **Save**.
- Claude then attaches it (`add_repo`, push access). Claude cannot see a new repository until this is done.

**A3. Link Netlify.** Follow the template's current README (its Netlify step names the docs.netlify.com pages it was checked against and the date; check them first, and if a screen differs, ask Andrew for a screenshot rather than guess), one click at a time. Points to stress:
- Public: build command `npm run build`, publish directory `public` (both already in `netlify.toml`).
- Hub: leave the build command empty (the branch is already built).
- Change the project name to the name in `site.liveUrl` or `hubUrl` exactly, then open the address to check.
- Branch deploys: **Let me add individual branches**, add `preview` only. Never "All branches" (a hub's `source` branch must never be published).
- Claude then pushes to `preview` so Netlify builds the practice copy (adding the branch does not build it).
- **Functions in Sydney** (both templates; Andrew's rule, 6 Nov 2026, that Australian data stays in Australia): new projects run functions in Ohio. Andrew sets the region as the README says, then Claude redeploys `main` and `preview` (an empty commit to each; before the site is live this needs no separate yes) and checks `functions_region` shows `syd` (`gps-ai-website-publish-and-verify`, live check 1). On the public template the settings (environment variables, README step 5) come after this: they too need a redeploy once `gps-ai-website-integrations` has added them.
- He should see a green **Published** deploy and the practice bar on `preview--<name>.netlify.app`.

Then the README's remaining steps (form detection, settings, Identity) belong to the skills that own them: `gps-ai-website-integrations` for form detection and keys, `gps-ai-member-hub-builder` for Identity.

## B. Existing site onto GitHub

**B1. Make an empty repository.** `github.com/new`; name = the Netlify project name; **Private**; no README; **Create repository**.

**B2. Give Claude access** as in A2.

**B3. Link the repository in Netlify.** `app.netlify.com/projects/<name>/configuration/deploys`, **Link repository**, **GitHub**. The first time, Netlify asks to be allowed on selected repositories: keep the existing ticks and add the new one. Pick the repository; check the publish and functions folders match the site's `netlify.toml`; add no environment variables; click **Deploy**.

Before B3, reassure Andrew: links, QR codes, environment variables, sign-ins and saved data are not affected by linking.

## C. Snags seen before

| What happens | Why | What to do |
|---|---|---|
| Settings change does nothing | Netlify applies environment variables and the functions region only on a new deploy | Claude pushes an empty commit to `preview`. On a live site, `main` is rebuilt only once Andrew says yes, either by Claude's empty commit or by Andrew clicking **Deploys**, **Trigger deploy** (it rebuilds `main` only, never `preview`; docs.netlify.com "Manage deploys", checked 11 Nov 2026). Before the site is live, Claude pushes to both with no separate yes. Then confirm the new deploy (`gps-ai-website-publish-and-verify`, Workflow 3 checks 1 and 2) |
| Forms copy of sign-ups missing | Form detection is off on new sites | **Forms**, **Enable form detection**, then redeploy (public template README, step 4) |
| No email when a sign-up arrives | Form alerts were never set, or moved | **Forms**, **Submission notifications**; the address must belong to an active member of the Netlify team (public template README, step 4) |
| New hub repository has only `main` | "Include all branches" was not ticked | Claude creates `source` (from the template's `source` branch) and `preview` (from `main`) once it has access |
| Drag-and-drop lost the functions | The zip was dragged, not the folder | Drag the folder (fallback only; GitHub is the normal route) |
| Claude cannot open the `.netlify.app` address | The workspace cannot reach netlify.app; WebFetch caches a failure for a few minutes | Use the Netlify deploy list, or ask Andrew for a screenshot |
| QR codes on certificates go nowhere | Netlify project name differs from `hubUrl` | Rename the project to match `hubUrl` |
