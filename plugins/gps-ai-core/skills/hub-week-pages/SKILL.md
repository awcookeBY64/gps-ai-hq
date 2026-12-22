---
name: "hub-week-pages"
description: "Builds one week's module pages for the AI Rollout Sprint participant hub, given the week number (2 to 6): drafts and critiques the pages, checks and fixes that week's participant PDFs, builds the next hub version from the GitHub source branch, rehearses it on the practice copy, publishes it and records it in Notion. Use when Andrew says \"/hub-week-pages 3\", \"build the Week 4 hub pages\" or \"hub Week N module pages\". Not for Phase B features or other hub code changes (use gps-ai-website-publish-and-verify directly), and not for writing new handouts from scratch."
---

# Hub Week Pages

One week of the participant hub, from draft to live and recorded. Andrew passes the week number; everything else is read from the project.

Analogy for Andrew: each week is a new chapter for a binder that stays locked until that week's Monday. Claude writes the chapter, checks the inserts, puts it in the practice binder for Andrew to flip through, then files it in the real binder.

**Worked examples:** Week 2, live in hub v1.6, and Week 3, live in hub v1.8 on top of Phase B (both 25 October 2026; `claude/HANDOVER-ai-rollout-sprint-hub-week3-2026-10-25.md` is the newer pattern). Page structure, file entries and the lock test are in `references/page-object-and-tests.md`; read it before Stage 2. `claude/hub-week3-apply-script.mjs` is a worked apply script to copy for week N.

## Inputs and where things are

| What | Where |
|---|---|
| Week number N | From Andrew, 2 to 6. If missing or out of range, ask. If week N already has pages, ask whether this is an edit before going on. |
| Plan, facts, materials, claims | Notion page "Websites: plan and facts" under the AI Rollout Sprint entry in the Project Register |
| Hub code | GitHub `awcookeBY64/ai-rollout-sprint-hub`: `source` (editable files, sprint.json, PDFs, tests), `preview` (practice copy), `main` (live) |
| Week N content | `sprint/sprint.json`: week N `sections`, `milestone`, items with `"page": null`, and its sessions |
| Participant PDFs | Andrew's folder `Documents\AI PROJECTS\Russell - Collaboration, 6-week Sprint\Week N` (skip facilitator guides, slides, slide outlines and content plans) |
| Handout build scripts | `_Build Kit\handouts-w1-w6\wN.js` (shared `lib.js`) |
| Last handover | The newest `claude/HANDOVER-ai-rollout-sprint-hub-week*` project doc |

Skills used along the way: `gps-ai-website-project-page` (resume and record), `gps-ai-parallel-work-and-handovers` (claim and hand over), `gps-ai-website-testing` (practice copy), `gps-ai-website-publish-and-verify` (publish and live check), `gps-ai-brand-qa` (Mode 5), `gps-ai-document-style-system` (only if a handout is rebuilt).

## Stage 1: Start

1. Read the last handover and any project docs newer than it, then the Notion page (website-project-page Workflow 2).
2. Check "Being worked on now". Drafting (Stage 2) and reading PDFs change nothing, so they need no claim. Before changing anything, claim Area "Hub", What "Week N pages"; also claim "Folder: Week N" and "Folder: _Build Kit" if handouts may change. If another chat holds Hub, tell Andrew in one line and offer the three choices: wait, work on something else, or take it over. While waiting, Stages 2 and 3 can still run, and Stage 4 can be prepared locally (apply script, PDFs, tests, build) without pushing; record it as "Queued: Hub" and write a PAUSED handover.
3. Connect Andrew's sprint folder (`device_request_folder_access` on the project folder) and attach the repository (`add_repo`, push access once Hub is yours, read before). Clone it with every branch into `ai-rollout-sprint-hub`. Read the live version with `git show origin/main:public/version.txt`. The new version is the live one plus 0.1.
4. Tell Andrew in three lines: where we are, what has changed, and the plan for Week N.

## Stage 2: Draft and critique (wait for approval)

1. Read week N in sprint.json and the participant PDFs (`pdftotext` in the device shell). Note each handout's stated minutes, dates and outcomes.
2. Write one page per item in the structure in the reference file. House rules for page text:
   - Every list is odd-numbered: `before` 3, `check` 3, `exercise.steps` 5, `idea.list`, `idea.cards` and `idea.table` rows 3, 5 or 7.
   - British English, straight quotes, no dashes, no banned words, plain words.
   - Andrew is the only facilitator: no Russell, and never "the facilitators" (plural).
   - Live times say 12:00 noon AWST. Minutes match the handouts; correct the item's `minutes` or the week's `sections.how` if they do not.
   - Describe tasks and examples in general terms; no participant or client names.
3. Critique the drafts as a busy manager in a mid-sized Australian business with about 15 minutes a day: what is weak, unclear or missing; questions the page leaves unanswered; whether each page delivers its outcome by Friday and the week's milestone. Check the milestone text in sprint.json matches the agreed one.
4. Show Andrew the full page text, the changes and the reasoning. Ask one question at a time and wait for his yes before building.

## Stage 3: Check and fix the PDFs

1. Sweep each participant PDF for: Russell or Shifft; "facilitators"; times other than 12:00 noon AWST; en or em dashes; banned words; anything that contradicts the hub pages, sprint.json or the email kit.
2. Show the fixes needed and get Andrew's yes (part of the Stage 2 approval if found then).
3. Fix in the way that keeps earlier hand edits:
   - Rebuild a script's text to PDF and diff it against the current PDF. If they match apart from the fix, rebuild from `wN.js` (date and version in the item, e.g. `date: '25 October 2026'`, `version: '2.1'`).
   - If they differ (hand edits made after the build, or the script's version is behind the PDF's), edit the Word file's `word/document.xml` directly with an exact single-match replacement, bump the cover line ("25 October 2026  ·  Version 2.2"), convert with `soffice --headless --convert-to pdf`, and make the same text fix in `wN.js` (old script to `_Build Kit\handouts-w1-w6\Superseded`).
   - Compare page counts. If the new PDF gains a nearly empty last page, first convert the unchanged old .docx the same way: if it also gains the page, it is LibreOffice 26.2, not your edit. Fix it in the document, for example by bringing the main section's bottom margin from 1800 to 1440 twips in `w:pgMar`, and check the page breaks fall where they did.
4. Save each fixed handout as the next version. First check file times and any `.~lock` file beside it; move the old .docx and .pdf to `Week N\Superseded` with a `_vX.Y` suffix. Never delete.
5. Run the sweep again on the new PDFs and report it.

Read the week's "Hub: Week N module pages" Materials row first: its Notes list known fixes (on 25 October, plural "facilitators" in Week 4 and 6 handouts; Week 3 done in v2.2).

## Stage 4: Build on the source branch

1. Work in a fresh worktree of the latest `source` (`git fetch`, `git worktree add ../hub-source origin/source`, then `git checkout -b source`); run `npm ci`. If an older local worktree exists from a paused run, start fresh rather than reuse it.
2. Get the PDFs into the container yourself, one file per device shell call: `base64 -w0 "<path to pdf>"`. The long output is saved to a local tool-results file; decode it with `tr -d '\n\r ' < <file> | base64 -d > <name>.pdf` and compare each sha256 with the one in Andrew's folder (`sha256sum` in the device shell). Copy them into `sprint/files`. File names must match `^[A-Za-z0-9._-]+\.pdf$`: rename the hub copy if the handout's name has `&` or spaces (Andrew's own file keeps its name). Only if this fails, fall back to Andrew dragging the PDFs onto `github.com/awcookeBY64/ai-rollout-sprint-hub/upload/source/sprint/files` in his Chrome, one step at a time, with Claude committing.
3. Write an apply script for week N (copy `claude/hub-week3-apply-script.mjs`): it adds the week's `files` entries and pages to `sprint/sprint.json`, written back with `JSON.stringify(data, null, 2) + '\n'`, and extends `tests/hub.test.mjs` (reference file): week N in the page-completeness test, the week N lock test, and the every-PDF-present test if missing. Make it safe to run twice. Save it to the project as `claude/hub-weekN-apply-script.mjs`.
4. `npm test` (runs both test files; all must pass), then `node scripts/build-deploy.mjs`.
5. Commit and push `source`, including `public/assets/app.js` if the build refreshed it. Fetch first so the push is a fast-forward.

## Stage 5: Practice copy (wait for approval)

1. Before copying anything, prove the change is only content: compare every function in `hub-source/deploy/functions` with the live one (`git show origin/main:functions/<name>.mjs`), with the sprint section stripped (and in api-file the PDFs section); script in the reference file, with the function list read from `deploy/functions` rather than fixed. Since Phase B there are six functions; all must match. If one does not, stop and find out why. Also check every `deploy/public` file matches the live one.
2. In the main checkout, branch from whichever of `origin/main` and `origin/preview` is newer. Copy `deploy/public/` and `deploy/functions/` over it, write `public/version.txt` (version, date, one-line note), and confirm only `public/`, `functions/`, `netlify.toml`, `README.md` and `.gitignore` are tracked: source, tests and PDFs never go on `preview` or `main`.
3. Commit and push to `preview`. Check the practice copy's `/version.txt` with WebFetch and a query string (for example `?v=19a`) so a cached copy is not returned.
4. Run `gps-ai-brand-qa` Mode 5 on the week's page text and file titles (a script sweep of sprint.json week N for dashes, curly quotes, banned words, American spelling, Russell and even lists, plus a read for voice); fix any auto-fail.
5. Andrew checks the practice copy **in his own Chrome window**, because Claude's Chrome tab group does not share his sign-in. Give him the full link to paste (`https://preview--ai-rollout-sprint-hub.netlify.app/module.html?id=<first item>&today=<Monday>`), and ask him to sign in himself (never type his password; his admin account is fine). Then walk him through each page, one at a time: say exactly what he should see (title, day, minutes, opening words, navy box, table or list, steps, tick boxes, downloads, session card time for live items) and ask him to open one download per page and send a screenshot. Admins see weeks early whatever the date, so the locked view is proven by the week N lock test, not by Andrew. Since v1.7 the practice copy keeps its own practice data, so ticks there are harmless. Wait for "yes, go live".

## Stage 6: Publish and verify

1. Fetch `main` and re-read its `public/version.txt`. If main has moved since you branched:
   - If only files outside `public/`, `functions/` and `netlify.toml` changed (often a README edit): merge it, confirm `git diff <checked commit> HEAD -- public functions netlify.toml` is empty, and push the merge to `preview` too.
   - If published files changed or the version moved (another chat published): stop. Tell Andrew, then rebuild from the merged `source`, take the next version number, and rehearse again.
2. Push to `main` as a fast-forward. Never force-push.
3. Run the five-point live check (website-publish-and-verify Workflow 3):
   - Netlify `get-project`, then `get-deploy-for-site`: branch main, your commit, state ready. `get-project` can show the previous deploy for a minute or two after the push; check again rather than worrying.
   - `/version.txt` shows the new version. Read it at `https://main--ai-rollout-sprint-hub.netlify.app/version.txt?check=<anything>`; the plain live address can return a stale copy to WebFetch.
   - Six functions; five about 0.38 MB, api-file about 2.3 MB (25 Oct) and growing only by the new PDFs (Netlify reports zipped sizes).
   - No errors since publishing: Netlify observability `get-counts` (status_codes), filtered by Branch `main` so practice-copy traffic is left out, and `get-request-logs` for any 4xx or 5xx. A robots.txt 404 from your own check and Netlify Identity's own `/.netlify/identity/user` 400s (expired saved logins) are not hub errors.
   - Andrew opens a week N page on the live hub (the link without `preview--`, `?today=<Monday>`) after Ctrl + Shift + R and confirms. If the deploy record shows a change you did not make (for example the functions or data region), also ask him to open Admin and confirm his data looks the same.

## Stage 7: Record and hand over

1. Notion: tick the week's Stage 6 step, update Part 2 (hub version), refresh the callout, update Materials rows (the "Hub: Week N module pages" row to Done with version and notes; each handout row's version, date, lives in and notes), and replace your claim with "Nothing right now" if it was the last line. Note the backslash before underscores in the claim table when matching text.
2. Write `claude/HANDOVER-ai-rollout-sprint-hub-weekN-<YYYY-MM-DD>.md` (parallel-work Workflow 4): Done, Next, Decisions made, Watch-outs, and a paste-ready prompt: "/hub-week-pages <N+1>" plus the three start steps. Remove local worktrees and branches you no longer need, so nothing unpushed is left behind.
3. Tell Andrew in a few lines what is live, any trade-off (for example a PDF that gained a page), and what is next.

## Watch-outs

- **Handouts built on Andrew's computer** need the style system copied to `~/.claude/skills/gps-ai-document-style-system/scripts` and `NODE_PATH=/opt/cowork-node-tools/node_modules`. Editing the Word file's XML and converting with `soffice` needs neither, and is usually the quicker route for a few wording fixes.
- **Hub builds** happen in the container clone (npm works there; the device shell has no network).
- **Practice copy:** it has its own practice data, but shares the live sign-ins; create users there only with a `+test` address that is cleaned up the same day.
- **Weeks open** at 12:00 am on their Monday, Perth time; the server withholds unopened weeks except from admins.
- **Since 25 Oct the hub's functions and data run in Sydney** (deploy region ap-southeast-2); pages load faster than before.

## Rules

- Deliver what is asked at the scope asked; if a better approach exists, say so in a line and carry on. Phase B and other code changes are separate jobs.
- Approval gates: page text before building; PDF fixes before saving; the practice copy before going live. If Andrew is away at a gate, stop there: change your claim's What to "PAUSED: <stage>, see <handover>" and write the handover (parallel-work Workflow 3).
- Never push to the hub repository while another chat holds Hub, even if a stop hook asks; explain why and leave the work prepared locally and in the project.
- Confirm before overwriting; never delete; old versions go to Superseded.
- One hands-on step at a time for Andrew, in plain words, saying what to click and what he will see.

## Skill record
- Version: 1.1 (25 October 2026)
- Optimised for: Opus 5.5 (seven interdependent stages); Sonnet 5.5 can run Stages 4 to 7 from an approved draft
- Reviewed with: skill-optimiser v1.2 (lenses applied at creation)
- Full history: Notion > Skills Register > hub-week-pages
- Recent changes (last 3):
  - 1.1 (25 Oct 2026): from the Week 3 build (hub v1.8): Claude copies PDFs from Andrew's folder itself (base64 through the device shell; GitHub drag-and-drop now the fallback); Andrew checks the practice copy in his own window with Claude describing each page; updated for Phase B (six functions, practice data kept separate, two test files); apply-script pattern; queue-and-prepare when Hub is held; page-gain fix for LibreOffice 26.2; Netlify lag and stale version.txt workarounds; Sydney region noted
  - 1.0 (25 Oct 2026): created from the Week 2 build (hub v1.6), including the PDF upload bridge, practice copy rehearsal and the merge-if-main-moved step