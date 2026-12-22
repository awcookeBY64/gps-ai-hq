---
name: "gps-ai-website-starter"
description: "Starts a new GPS-AI site from a GPS-AI template and keeps the templates current. A GPS-AI site is any named learning sprint, event, webinar or offer site, or its member hub. Chooses the template (public site, hub or both); walks Andrew through GitHub and Netlify step by step; fills the facts file; sets the version label, practice copy and any custom domain or gps-ai.com.au subdomain. Also puts an existing site on GitHub and folds fixes into the templates. Use for \"set up a site for the Broome forum\", \"new event site\", \"set up a member area for the Growth Hub\", \"put this site on GitHub\", \"use workshop.gps-ai.com.au\", \"fold the fixes into the templates\". Not for pages on an existing site (gps-ai-public-site-builder), hub features (gps-ai-member-hub-builder), a whole sprint (gps-ai-learning-sprint-site), the Notion page (gps-ai-website-project-page), diagnostics (netlify-diagnostic-app-builder), apps beyond the templates (gps-ai-app-prd-builder), client sites or the main gps-ai.com.au website itself."
---

# GPS-AI Website Starter

Scope: deliver what was asked at the scope asked; if a better approach exists, say so in a line and carry on.

Every GPS-AI site starts from one of two template repositories on GitHub, so it starts with the hard-won fixes already in it and with every changeable fact in one file. This skill gets a new site from "facts agreed" to a working practice copy, and keeps the two templates improving as live sites teach us things.

Analogy for Andrew: the templates are a show home. We copy the show home for each new site, put the owner's furniture in (the facts file), and when we find a better tap in one house we fit it in the show home too (HARVEST).

A **GPS-AI site** is any named learning sprint, event, webinar or offer site, or its member hub, built from the templates. Andrew never needs to say "template". Client sites, the main gps-ai.com.au website itself (subdomains such as workshop.gps-ai.com.au are in scope) and course platforms are out of scope: say so and ask Andrew.

## The two templates

| Template | For | Facts file | Build pattern |
|---|---|---|---|
| `awcookeBY64/gps-ai-template-public-site` | Event or webinar registration, offer or sales site, a sprint's public site | `src/site.json` | Netlify builds `main` on every push |
| `awcookeBY64/gps-ai-template-member-hub` | Invite-only member area: a sprint's participant hub, an offer's members' area | `programme.json` (top of the `source` branch) | Edit on `source`; Claude builds and copies the output to `preview` and `main` |

Each template's README is the manual: its steps, function count, test count and settings. Read it every time and never type its counts into anything; they change with each template version. Read `references/templates.md` to choose the template and name the repository and Netlify project.

## The one rule: one fact, one place

Every fact that can change (dates, times, prices, codes, links, names, places, tag prefix, analytics IDs) lives only in the facts file. Pages and functions read it. Values that follow from a fact (a weekday, "12:00 noon AWST", the eastern-states time, a certificate line, points wording) are worked out by the template, never typed. The test suites fail if a fact is copied anywhere else. Read `references/facts-file-rules.md` before filling or checking a facts file.

## Workflow 1: Start a new site

1. **Claim and check the facts.** Use `gps-ai-parallel-work-and-handovers` to claim the work. Facts come from Part 2 of the site's Notion page (`gps-ai-website-project-page` sets it up if it does not exist yet). A rehearsal site (a `zz-` tag prefix, or its hub) or a throwaway site gets no Notion page (Andrew, 6 Nov 2026): take its facts from Andrew and keep them in a Claude Project doc (`gps-ai-website-project-page` says what goes in it), and claim it on the board of the project it is for (if none fits, ask Andrew which board). If a fact the template needs is missing, ask Andrew for it, one question at a time; never invent one. Ask facts and names first; give the GitHub clicks once the name is agreed. For a hub, ask once about any feature Andrew did not mention (leaderboard, discussion, groups, pilot log, certificate, alumni), with a recommendation. If the certificate is on, ask once for its three steps (the layout has exactly three; `gps-ai-member-hub-builder` keeps the rule, and `gps-ai-learning-sprint-site` asks instead when it runs the set-up), and say that the certificate needs weekly units, so a monthly or quarterly membership cannot have one yet (nor a programme where no two units start exactly 7 days apart, such as two weeks with a break between them).
2. **Choose the template**, or both (`references/templates.md`). A sprint gets both; most events get the public template only.
3. **Andrew makes the repository and gives Claude access** (`references/andrew-clicks.md`, steps A1 and A2). One step at a time, saying what to click and what he should see.
4. **Claude fills the facts file** on a clone: every sample value replaced (the build refuses a site that still holds the sample), dates written once with their time zone offset, routes or features the site does not use switched off, and the version set to `v1.0` (the build writes `version.txt` from it). Sample page wording stays for now: `gps-ai-public-site-builder` (with the copy specialist) or `gps-ai-member-hub-builder` replaces it. Then `npm test`. If a test fails because of the facts, fix the facts; if it fails because the test itself assumes the template sample, that is a template fault: never edit the test to pass, stop and follow "When a template test is wrong" in `references/harvest.md`. Run the copy scan in `references/facts-file-rules.md`.
5. **Claude publishes the first version** to the branches the README names and makes the `preview` branch (the practice copy). Draft and test on a scratch copy before Andrew's yes; push only after it.
6. **Andrew links Netlify** (`references/andrew-clicks.md`, step A3, and the README's Netlify step for that template). The Netlify project name must match `site.liveUrl` or `hubUrl` exactly.
7. **Hand on, in this order:**
   1. `mailchimp-journey-builder` to register the site's tag prefix before the first sign-up (public sites only; hubs write no tags). A rehearsal site is also proved silent before the first test form: no Journey starts from its `zz-` tags or any other tag its form adds, and `registration.newsletter` is off (`mailchimp-journey-builder`, "Proving a rehearsal is silent");
   2. `gps-ai-website-integrations` for keys and outside tools (Mailchimp, Stripe, Zoom, form detection);
   3. `gps-ai-member-hub-builder` for Identity sign-in and email templates (hubs only);
   4. `gps-ai-website-testing` to prove the practice copy;
   5. `gps-ai-website-publish-and-verify` for the live check;
   6. `gps-ai-website-project-page` to record the repository, addresses and version (a rehearsal or throwaway site: the Claude Project doc instead).

**Done when** the practice copy shows the site's own facts, every test passes, the copy scan is clean and the project page (or, for a rehearsal or throwaway site, its Claude Project doc) records the new site. Going live is a later decision (`site.liveReady` on public sites), taken with Andrew after testing. A rehearsal public site never goes live: its build refuses a `zz-` prefix live.

## Workflow 2: Put an existing GPS-AI site on GitHub

For a site that was built by hand or by drag and drop. This moved here from `gps-ai-website-publish-and-verify` (its old Workflow 4).

1. **Andrew** makes an empty private repository named after the Netlify project and gives Claude access (`references/andrew-clicks.md`, steps B1 and B2).
2. **Claude** attaches it with push access, copies the exact live files (from the newest upload folder on Andrew's computer, through the device bridge), compares fingerprints with the originals, scans for secret keys, commits to `main`, keeps anything not meant to be published on a `source` branch, and makes `preview` from `main`.
3. **Andrew** links the repository in Netlify (`references/andrew-clicks.md`, step B3). Reassure him first that links, QR codes, settings, sign-ins and saved data are not affected.
4. **Claude** runs the live check with `gps-ai-website-publish-and-verify` (Netlify should report every file already uploaded and unchanged function fingerprints), pushes a version label as the first automatic publish and checks it appears, and hands the practice copy set-up to `gps-ai-website-testing`. If Andrew asks whether anything else is linked, check the other Netlify sites' latest deploys.

A hand-built site keeps its own layout. Moving it onto a template is a rebuild: offer it to Andrew as a separate decision, never as part of this workflow.

## Workflow 3: A custom web address

When a site should use its own address (for example `workshop.gps-ai.com.au`) instead of `<name>.netlify.app`. Read `references/web-address.md`. Andrew adds the domain in Netlify and the DNS record at the domain host; Claude checks the certificate, then updates `site.liveUrl` or `hubUrl` and checks everything that names the old address (the reference lists them). A hub's address is printed in its certificate QR codes, so change it only before the first certificate is issued.

## Workflow 4: Fold fixes back into the templates

When Andrew says "fold the fixes into the templates", or a live site's fix is logged in a template's `HARVEST.md`. Read `references/harvest.md`. In short: review the "Waiting to be folded in" table, agree with Andrew which to fold, make each fix in the template with a test that proves it, then **bake it**: run the tests and a live build for every example site in the template's `tests/bake/` (`npm run bake` on both templates). A version is ready only when every example passes, because checks that pass on the template's own sample can still fail on a real site. For the member hub template that includes the guard test "a non-admin first sign-in with no dates in the sign-in still gets the hub" (`tests/hub.test.mjs`): it runs in every bake and is never removed or loosened, because testing as admin hid the ADM attendee hub's "access has ended on first sign-in" fault (9 Nov 2026). Then bump the version. Larger changes (a new feature, a changed function) go through `gps-ai-gauntlet` before Andrew approves the new version. A new whole-number version also gets a **practice-copy trial** on a rehearsal site, with Andrew's eyes on what participants see, before it is published (optional for small fixes; on 8 Nov 2026 the trial found the milestone emails and the email chooser). Then publish and move the rows to "Already folded in".

Any chat that fixes a live GPS-AI site and thinks the fix would help every site adds a row to the right template's HARVEST table. That is the only template change other skills make.

## Rules

1. **Live sites stay untouched unless the work is about them.** Read live repositories read-only when copying from them. Never push to a live repository while setting up a new site.
2. **Secrets never go in a repository, a chat or a file.** Andrew pastes keys into Netlify himself; `.env.example` holds names only.
3. **Practice copies are addresses containing `--`** (for example `preview--name.netlify.app`). Payments there use test keys, but sign-ups reach the real Mailchimp audience: test only with `+test` addresses, and give rehearsal sites a `zz-` tag prefix.
4. **A hub's `id` is permanent once anyone is invited**: progress, posts and certificates are stored under it. Each new cohort of a sprint gets a new `id` on purpose; a rolling membership (for example the Growth Hub) keeps one `id` for its whole life.
5. **Nothing is deleted or overwritten without Andrew's yes.** An old folder goes to Superseded; an old repository is archived on GitHub (with his yes), never deleted.
6. **If a step fails twice, stop** and explain in plain words what happened, with options.
7. Andrew is not technical: one hands-on step at a time, exact clicks, what he should see. British English, plain words.

## Skill record

- Version: 1.4 (11 November 2026)
- Optimised for: Opus 5.5 and Sonnet 5.5
- Built from: GPS-AI website skills set, Stages 1 to 4 (public template v1.3 and hub template v1.1, 4 November 2026; both templates v2.0, 8 November 2026); Workflow 2 moved from `gps-ai-website-publish-and-verify` v1.1
- Recent changes (last 3):
  - 1.4 (11 Nov 2026): rehearsal and throwaway sites get no Notion page: facts from Andrew kept in a Claude Project doc, claimed on the board of the project they are for, rehearsal proved silent before the first test form (no Journey on its tags, newsletter off), recorded in the Claude Project doc; a rehearsal public site never goes live; Trigger deploy rebuilds `main` only and needs Andrew's yes on a live site (matches `gps-ai-website-publish-and-verify` 2.2)
  - 1.3 (11 Nov 2026): Stage 4 rehearsal loose ends: HARVEST guide updated (hub bake script, check every waiting row, reviewer checks rows written during a gauntlet, practice-copy trial and light review before a new whole-number version); set-up clicks from the template README with the Sydney functions step and the branch snag (H2, H3, H4, F6); certificate steps asked at set-up (H10); template facts brought up to v2.0; guests named only with Andrew's yes
  - 1.2 (9 Nov 2026): the member hub bake must include the non-admin, no-dates first sign-in guard test (from the ADM attendee hub fault)