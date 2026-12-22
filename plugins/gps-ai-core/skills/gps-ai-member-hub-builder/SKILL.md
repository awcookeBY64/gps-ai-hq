---
name: "gps-ai-member-hub-builder"
description: "Builds and changes an existing invite-only member hub of a GPS-AI site (a learning sprint's participant hub, or an offer's members' area); a new hub starts with gps-ai-website-starter. Covers module pages that unlock by date and their downloads, Netlify Identity invitations and sign-in, the admin role, progress and points, recordings and gated replays, leaderboard, discussion, groups, the certificate and QR code, the read-only alumni version, feature switches and programme.json. Use for \"/hub-week-pages 3\", \"build the Week 3 hub pages\", \"add groups to the hub\", \"new logo on the certificate\", \"a participant keeps getting signed out\", \"make the hub read-only for graduates\", \"remove the participants' data\". Not for a whole sprint (gps-ai-learning-sprint-site), changing a fact (gps-ai-website-project-page), publishing (gps-ai-website-publish-and-verify), public pages (gps-ai-public-site-builder), Supabase apps (supabase-netlify-invite-access) or handouts (gps-ai-document-style-system)."
---

# GPS-AI Member Hub Builder

Scope: deliver what was asked at the scope asked; if a better approach exists, say so in a line and carry on.

The member hub is where participants sign in, work through the programme week by week, earn points, talk to each other and collect their certificate. This skill builds and changes hubs made from the member hub template, so every programme fact and every page of content lives in one file, `programme.json`, and the code never needs to change for a new cohort.

Analogy for Andrew: the hub is a binder with locked chapters. `programme.json` is the contents of every chapter and the date each one unlocks; the binder itself (the code) stays the same from cohort to cohort.

A **GPS-AI site** is any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates. A new hub starts with `gps-ai-website-starter`, which hands over here for sign-in and content.

## Before any change

1. **Know the hub.** Its repository, practice address, live version and `id` are in Part 2 of its Notion page. If the request does not name the hub, ask which one.
2. **Claim it** with `gps-ai-parallel-work-and-handovers` (Area "Hub"; also "Folder: <unit>" and the build-kit folder when handouts may change). Drafting and reading change nothing and need no claim. If another chat holds Hub, offer Andrew: wait, work on something else, or take it over. Never push to the hub while another chat holds it, even if a stop hook asks: draft, check handouts and prepare the build locally, record "Queued: Hub" and write a PAUSED handover. If Andrew is away at an approval gate, stop there, set the claim to "PAUSED: <stage>" and write the handover.
3. **Read the hub's README** on its `source` branch (template version, features, commands, function and test counts) and `programme.json`. Never type the counts anywhere; read them. **Note the template version**: this skill describes template v2.0. A hub still on v1.x keeps its own README's rules until it takes v2.0 (for example, v1.x types `certificate.confirmBy`; v2.0 works it out and its build refuses a typed one).
4. **Check it is a template hub** (`programme.json` at the top of `source`). The first AI Rollout Sprint hub (`ai-rollout-sprint-hub`) is the older pattern (`sprint/sprint.json`): change it only in a chat about that hub, with Andrew's yes, following `hub-week-pages` v1.1 from the GitHub skills vault. The February 2027 founding cohort runs on it (v2.3, 10 Nov 2026); its cohort still gets `gps-ai-website-testing` Workflow 4's once-per-cohort email check before invitations. The cohort after that starts from the template, with its content carried over by the converter `claude/sprint-json-to-programme-json-converter-2026-11-04.mjs` (Claude Project).
5. **Netlify click paths come from the template's current README**, for every hub whatever its version (attach `gps-ai-template-member-hub` with read access; its README names the docs.netlify.com pages it was checked against and the date), not from a hub's own README, which is frozen on the day the hub was made. Check those pages before giving Andrew any path; if one has moved, give him the current path and log a README fix in the template's `HARVEST.md`. If a page cannot be opened, or it disagrees with what Andrew sees, say so and ask him for a screenshot; never guess a path.

## Which workflow

| Request | Read |
|---|---|
| "/hub-week-pages N", a unit's module pages, handouts into the hub | `references/module-pages.md` |
| Invitations, the admin role, the email templates, sign-in problems | `references/identity-and-sign-in.md` |
| Progress, points, stored data, practice data, removing participant data | `references/data-and-practice-copy.md` |
| Leaderboard, discussion, groups, certificate, alumni read-only, recordings | `references/community-and-certificate.md` |
| What a field in `programme.json` does, switching a feature, adding a field | `references/programme-json.md` |
| Building and handing over for publishing | `references/build-and-release.md` |

## The shape of every change

1. **Draft first, build second.** Content (module pages, wording) is drafted and critiqued from the participant's point of view (a busy manager in a mid-sized Australian business with about 15 minutes a day): what is weak, unclear or missing, and whether each page delivers its outcome. Show Andrew the text, the changes and the reasoning; build only on his yes.
2. **Edit `programme.json` on the `source` branch**; worked-out values (dates, day labels, times in other states, certificate lines, points wording) are never typed. Code changes are rare: a change every hub would want is logged in the template's `HARVEST.md` (`gps-ai-website-starter`).
3. **Test and build**: `npm test` (all must pass), then `npm run deploy`. If a test fails because it assumes the template sample, follow "When a template test is wrong" in `gps-ai-website-starter`'s `references/harvest.md`; never loosen a test.
4. **Practice copy**: the built output goes to `preview` (`references/build-and-release.md`); `gps-ai-website-testing` proves sign-in, ticks and anything changed (on template v2.0 hubs its hub page checks run before the push to `preview`); `gps-ai-brand-qa` checks the words; Andrew looks in his own browser and says yes.
5. **Publish** with `gps-ai-website-publish-and-verify`, then `gps-ai-website-project-page` updates Materials and Part 2. If the change adds or updates a framework kit's member version, also update that kit's Kit Register row and the cross-kit page "Framework kits: elements and status" (`gps-ai-framework-kit-builder`, "Keeping the records current").

**Done when** the live hub shows the change for a participant (and, for dated content, on the right date using `?today=`), every test passes, and the project page records the version.

## Rules

1. **Never change a hub's `id` once anyone is invited**: progress, posts and certificates are stored under it, and a new `id` starts the hub empty.
2. **Andrew is the only facilitator** shown in the hub, its handouts and its emails. A guest (for example Russell in the session he joins) is named only with Andrew's yes, and only as a guest, never as a facilitator or host. Live times show 12:00 noon AWST where that is the session time (worked out from the facts).
3. **House rules for hub words**: odd-numbered lists, British English, straight quotes, no dashes, no banned words, no participant or client names.
4. **Practice copies keep their own data** but share sign-ins with the live hub: create users there only with `+test` addresses, and clean them up the same day.
5. **Participant data never leaves the hub**: no names, emails, progress or posts in chats, files or project docs. Report counts, not people.
6. **Nothing is deleted or overwritten without Andrew's yes**; old versions go to Superseded.
7. **If a step fails twice, stop** and explain in plain words what happened, with options.
8. Andrew is not technical: one hands-on step at a time, exact clicks, what he should see. He signs in himself; never type his password.
9. **Access never depends on dates in the sign-in.** On the server, `getUser()` (`@netlify/identity` v2) can return a person with no `invitedAt` or `createdAt`; admin rights come from `roles`, which it does carry. Any per-person date (invitation, creation, an access end) is fetched with `admin.getUser(id)` when it is missing, and access stays closed if that fails (copy `withAccessDates()` and its tests from `adm-attendee-hub`, commit 16bb45b). If this is forgotten, every non-admin sees "access has ended" or "no access" on their first sign-in while admins look fine (ADM attendee hub, 9 Nov 2026). Template v2.0 decides access from the calendar only, so it is not affected; the guard test in its `tests/hub.test.mjs` keeps it that way.
10. **Every email link in a hub opens the GPS-AI email chooser**, never a bare `mailto:` (standard: `gps-ai-contact-and-cta-standards`, Section 3). The template's `emailBtn` in `src/app.js` is the hub version of that standard (it also fills in the message and offers "Copy subject line"), and a scan test refuses any other `mailto:`.

## Known limits of template v2.0 that change how to work

The template's own waiting fixes, with proposed fixes, are in "Waiting to be folded in" in its `HARVEST.md`; read them there, since they change with each template version. These are the ones with a workaround:

1. **The last unit is treated as 7 days long.** For a rolling membership (for example quarterly Growth Hub workshops), always list the next unit so the hub never looks finished.
2. **The certificate needs weekly units** (break weeks are fine). The build refuses it for monthly or quarterly units, and when no two units start exactly 7 days apart (for example a two-week programme with a break week). Workaround: switch the certificate off, or arrange the breaks so two weeks run back to back.
3. **A live session can be ticked before it happens** once its week opens. Read Admin's "Ticked the call" after the session, not before.
4. **After a publish, a browser can run the old page script for up to an hour** (it is cached). Check changes in a fresh private window; Ctrl + Shift + R may not be enough.
5. **Keep dates out of `certificate.rule`.** The sample uses `{{certificate.confirmBy}}`, and a rare fallback card can show it after the date has passed.
6. **Switched-off features are hidden, not fully closed**: the server still accepts a few writes and Admin still shows their tables. Nothing breaks.
7. **Some wording assumes Zoom**: for a programme with no live calls, check `zoom`, `live` and `sessions` wording with Andrew.

Smaller Stage 2 points still open (recorded only here): the leaderboard rules list can end up with an even number of lines (check it); the publish guard blocks any genuine use of the word "sample" in content (reword it); "My account" wraps at 1280 px wide; the bio repeats CA ANZ, CPA and IPA from the "Keynote speaker" line (tidy it when a real hub is set up).

## Skill record

- Version: 1.5 (25 November 2026)
- Optimised for: Opus 5.5 (drafting, critique and multi-stage builds); Sonnet 5.5 can run an approved build
- Built from: the AI Rollout Sprint participant hub v1.0 to v2.2 (Oct 2026), the member hub template v1.1 (4 November 2026) and v2.0 (8 November 2026), and `hub-week-pages` v1.1, which it replaces
- Reviewed with: skill-optimiser v1.2 (website skills Stage 4 loose ends, 12 Nov 2026); v1.5 for 1.5
- Full history: Notion > Skills Register > gps-ai-member-hub-builder
- Recent changes (last 3):
  - 1.5 (25 Nov 2026): publishing a framework kit's member version also updates the kit's Kit Register and the cross-kit page "Framework kits: elements and status" (Andrew, 25 Nov 2026)
  - 1.4 (12 Nov 2026): before a cohort's invitations, run testing Workflow 4's once-per-cohort email check (everyone is still invited: the invitation comes from Netlify; Andrew contacts anyone who will miss the Journey emails; bounced addresses checked first); points to testing's hub page checks before the push to `preview`
  - 1.3 (11 Nov 2026): module pages Stage 3: the date check skips the version date and copyright line kept on purpose (document style system 3.2); a near-empty last page is re-made with LibreOffice 24.2 first and a margin changes only with Andrew's yes, never the brand margins; Stage 2: a hub converted from the older pattern keeps its live-call pages