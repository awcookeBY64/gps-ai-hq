# Module pages for one unit ("/hub-week-pages N")

Read when building or changing one unit's module pages (a week, or whatever `labels.unit` calls it) and getting its handouts into the hub. This is the workflow `hub-week-pages` used for the founding sprint, made general.

## Contents
1. Inputs
2. Stage 1: start
3. Stage 2: draft and critique (Andrew's yes)
4. Stage 3: check the handouts (Andrew's yes for fixes)
5. Stage 4: build
6. Stage 5: practice copy (Andrew's yes)
7. Stage 6: publish and record
8. The page object
9. File entries

## 1. Inputs

| What | Where |
|---|---|
| Unit number N | From Andrew. If missing or beyond the programme, ask. If the unit already has pages, ask whether this is an edit. |
| Content and dates | `programme.json` on `source`: `weeks[N-1]` (`sections`, `milestone`, items with `page`), and its `sessions` |
| Handouts | Andrew's project folder for the programme, unit N (skip facilitator guides, slides and plans) |
| Handout build scripts | The programme's build kit, if any (`gps-ai-document-style-system` owns them) |
| Last handover | The newest hub handover in the Claude Project |

## 2. Stage 1: start

1. Read the last handover and the Notion page (`gps-ai-website-project-page`, status).
2. Connect Andrew's project folder (`device_request_folder_access`) and attach the hub repository (read access first; push access once the hub is claimed). Read the live version from `/version.txt` on `main` (`build-and-release.md`, watch-out 3).
3. Tell Andrew in three lines: where we are, what has changed, and the plan for unit N.

## 3. Stage 2: draft and critique

1. Read unit N in `programme.json` and the participant handouts (`pdftotext`). Note each handout's minutes, dates and outcomes.
2. Write one page object per item (section 8; the template's unit 1 page is a worked example). Check the milestone text and each item's minutes against what was agreed. Check which hub features open that unit (pilot log, milestone confirmation, discussion dates) so the pages match them. Live-session items need no page (template v2.0 always shows their tick); write pages for the self-paced items. A hub converted from the older pattern (`sprint.json`) keeps its pages for the live calls (`gps-ai-learning-sprint-site` carry-forward). Both builds print "Waiting for a page: <ids>" for self-paced items still without one: clear the list for a unit at least a week before it opens. An outline unit with only a live call: ask Andrew whether to add a self-paced item, rather than adding one unasked. Never type worked-out values (days, times, minutes in other states) into page words. Lists are odd-numbered (`before` 3, `check` 3, `exercise.steps` 5, `idea` lists and table rows 3, 5 or 7). A four-part idea goes in a sentence in `intro`, not a list. Minutes match the handouts; correct the item's `minutes` if not.
3. Critique as a busy manager with about 15 minutes a day: what is weak, unclear or missing; questions left unanswered; whether each page delivers its outcome and the unit's milestone.
4. Show Andrew the full text, the changes and the reasoning. Ask one question at a time; build only on his yes.

## 4. Stage 3: check the handouts

1. Sweep each participant PDF for: a guest or partner named without Andrew's yes (for example Russell or Shifft); "facilitators" (plural); session times that disagree with `programme.json`; calendar dates (see below; the version date in the footer or on the cover, "date · Version x", and the "© Andrew Cooke <year>" footer line stay on purpose and are not flagged); dashes; banned words; anything that contradicts the hub pages or the emails.
   **Date-free handouts** for any programme that runs more than once: name the unit and the session ("the Week 4 mid-sprint webinar"), use "Friday" or "early in the week" rather than a date, and add one line pointing to the hub's Live sessions page for dates and times, so the same handouts suit every cohort (Andrew, 10 Nov 2026, AI Rollout Sprint). For a one-off programme, ask Andrew whether dates stay. The handout files themselves are built with `gps-ai-document-style-system`; `gps-ai-learning-sprint-site` carries handouts into the next cohort.
2. Choose the fix route so earlier hand edits survive (handouts are built by `gps-ai-document-style-system`):
   1. Rebuild the script's text to PDF and compare it with the current PDF. If they match apart from the fix, rebuild from the script.
   2. If they differ (hand edits after the build, or the script is behind), edit the Word file's `word/document.xml` with an exact single-match replacement, bump the version and its date on the cover (older handouts: in the footer), convert with `soffice --headless --convert-to pdf` in Claude's own workspace (LibreOffice 24.2), and make the same text fix in the build script (old script to `Superseded`) so a later rebuild does not undo it.
   3. If the new PDF gains a near-empty last page, convert the unchanged old file the same way first: if it also gains the page, the converter caused it (LibreOffice 26.2 on Andrew's computer moves page breaks), not the edit. Re-make the PDF with LibreOffice 24.2 in Claude's own workspace first. If the extra page stays, try the style system's fixes first (fold a closing note into a caption, or merge short source lines). Only then, and only with Andrew's yes, change that one file's bottom margin in its `word/document.xml` (for example `w:bottom` from 1800 to 1440 twips) and check the page breaks. Never change the brand margins in `brand.js` (`gps-ai-document-style-system`). A rebuild from the script puts the brand margin back, so note the change in the unit's Materials row Notes.
3. Before saving, check file times and any `.~lock` file beside the handout. Save each fixed handout as the next version; move the old .docx and .pdf to `Superseded` with a `_vX.Y` suffix, never delete. Sweep again and report.
4. Read the unit's Materials row Notes first: they list known fixes.

## 5. Stage 4: build

1. Work on a fresh copy of the latest `source`; `npm ci`.
2. Bring the PDFs into the workspace yourself, one file per device shell call (`base64 -w0 "<path>"`, decode, compare `sha256sum` with Andrew's copy). Put them in `programme/files/`; file names must match `^[A-Za-z0-9._-]+\.pdf$` (rename the hub copy, never Andrew's). Fallback only: Andrew drags them onto GitHub's upload page for the `source` branch, one step at a time.
3. Add the file entries and pages to `programme.json` (written back with two-space indentation and a final newline). For a long unit, a small apply script that is safe to run twice is easier to review; save it to the Claude Project.
4. `npm test`. The template's content tests already check every page is complete, every list is odd, every listed PDF is present and the language rules, so no test needs adding for a new unit. Its page tests (`tests/browser.test.mjs`) also run the hub's pages on a pretend page, which catches wording and click faults before Andrew looks; they do not replace his look in a real browser. Before he looks, also run `gps-ai-website-testing`'s other hub page checks (The kit): the changed pages drawn with this hub's own `programme.json` on the dates that matter, and the screenshots.
5. `npm run deploy`; commit and push `source`. It refuses while any content still holds template sample wording (for example in unit 1): reword that first.

## 6. Stage 5: practice copy

1. Prove the change is content only: compare each function in `deploy/functions` with the live one (`git show origin/main:functions/<name>.mjs`); only the programme content and, in `api-file`, the PDFs should differ; and every `deploy/public` file should match the live one apart from `version.txt`. If anything else differs, stop and find out why.
2. Publish the build to `preview` (`build-and-release.md`). Check `/version.txt` at the deploy's own address (`build-and-release.md`, watch-out 3), not with a query string: WebFetch ignores the query and can return its cached copy.
3. `gps-ai-brand-qa` on the unit's page text and file titles.
4. Andrew checks the practice copy **in his own browser** (Claude's browser does not share his sign-in): give him the full link (`https://preview--<hub>.netlify.app/module.html?id=<first item>&today=<unit start>`), ask him to sign in himself, then walk him through each page, saying what he should see, and ask him to open one download per page. Admins see units early whatever the date, so the locked view is proven by the tests, not by Andrew. Wait for "yes, go live".

## 7. Stage 6: publish and record

1. `gps-ai-website-publish-and-verify`: push the same commit to `main`, the live check (function count and sizes from the README and the last good deploy; `/version.txt` read at the deploy's own address (`build-and-release.md`, watch-out 3); no errors since publishing, filtered to `main`). Andrew opens a unit N page on the live hub in a fresh private window (Ctrl + Shift + R may still show the old page for up to an hour).
2. `gps-ai-website-project-page`: tick the step, Part 2 version, Materials rows for the pages and each handout.
3. Write a handover (`gps-ai-parallel-work-and-handovers`) with a ready prompt: "/hub-week-pages <N+1>". Remove spent worktrees and branches so nothing unpushed is left. Never force-push; if the deploy shows a change you did not make, ask Andrew to open Admin and confirm his data looks the same.

## 8. The page object

Each item in `weeks[n].items` has a `page`. The hub shows it top to bottom:

| Key | Shown as | Notes |
|---|---|---|
| `lead` | Opening paragraph | Open with a tension or a fact, not "This page..." |
| `outcome` | "Your outcome:" box | Lower-case start; what the person has when done |
| `action` | Button (optional) | `{label, href, note}` |
| `before` | "Before you begin", numbered | 3 items |
| `callout` | Navy box (optional) | `{title, text}` |
| `idea` | Main teaching card | `title`, then `intro`, `cards` [{title, text}], `table` with `tableHead`, `list` with optional `listTitle` and `listNote` |
| `exercise` | "Apply it to your work" | `title`, optional `intro`, `steps` (5) |
| `afterNote` | Callout under the steps | One paragraph |
| `missed` | "If you miss it:" | Live items only (pages kept from a converted hub) |
| `check` | "Ready to mark this complete?" | 3 items |
| `files` | "Downloads for this page" | File ids from the top-level `files` list; usually the item's handout plus the unit's At a Glance |

`lead`, `outcome`, `before`, `exercise` (with `steps`) and `check` are required; without them the page does not show. Words can use facts by name (`{{facilitator.first}}`, `{{length}}`; the list is `vars()` in `src/programme.mjs`).

## 9. File entries

Append to the top-level `files` list; ids unique:

```json
{ "id": "w2-matrix", "week": 2,
  "title": "Use Case Matrix and Data Safety Gut-Check",
  "detail": "PDF · worksheet to rank and safety-check your candidates",
  "file": "Week2-Use-Case-Matrix.pdf",
  "download": "<Programme>-Week-2-Use-Case-Matrix.pdf" }
```

`file` is the name in `programme/files`; `download` is the name participants save. Files are served only to signed-in participants once their unit opens.
