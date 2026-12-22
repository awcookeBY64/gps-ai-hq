---
name: "awp-report-build"
description: "Builds or fixes AI Workforce Planner (AWP) report views in public/: the four role reports (Board & Executive, HR & Workforce Planning, Line Manager, Role Holder), the Team report, the Organisation roll-up and the Register of freed-capacity decisions. Covers house conventions, the print-CSS gotchas that keep recurring, and the jsdom plus Playwright method for proving a layout change before calling it done. Use when Andrew says \"the report looks wrong\", \"fix the print layout\", \"change the board report\" or \"add a section to the team report\", once a fix or build is approved. Not for planning the change (awp-build-brief), back-end data or new endpoints (awp-app-endpoints), or deploying (awp-netlify-supabase-deploy)."
---

# AWP report build and fix

AWP's report views are plain HTML, CSS and JavaScript in `public/`, with no build step or component framework. The four role views (Board & Executive, HR & Workforce Planning, Line Manager, Role Holder) are each rendered by a `render*View(data)` function (for example `renderBoardView`, `renderHRView`, `renderManagerView`, `renderRoleHolderView`) in the inline `<script>` in `public/index.html`. The app also has a Team report, an Organisation roll-up and a Register of freed-capacity decisions; check where those views live in `public/` before editing (list the folder and search for their render functions). The conventions, print checks and verification below apply to every report view.

This skill is the implementation layer: `awp-build-brief` has produced an approved plan (or an approved small-fix brief) and `awp-repo-restore` has the repo open (the restored repo).

## Before writing any HTML or CSS

Read the whole render function for the view you are touching, not just the section that looks broken. Past builds reused shared components (`focusMatrixHtml()`, `categoryPanelHtml()`, the cover, How-to-Read and disclaimer templates) rather than rebuilding them, and every print fix so far traced back to a shared component or a global CSS rule, not to the section that looked wrong.

## House conventions for this app

- **Show every category, zero included.** Control required (5 tiers), Change action (6 tiers) and the Theme x Control heatmap (5 control tiers) render every category every time, with an explicit 0. Do the same for any new categorical breakdown: a reader needs to see a real zero to trust the numbers that are not zero.
- **GPS-AI house style** from `gps-ai-brand-qa`: British English, odd-numbered frameworks except the named exceptions recorded there, hyphens not em or en dashes, straight quotes. Change Action's six tiers are one of those named exceptions; keep six.
- **Board and Role Holder never show the O*NET occupation code**; HR and Line Manager do. This is deliberate; do not make it consistent.
- **Design tokens** are owned by `gps-ai-html-design-system`. The page uses its tokens (for example `--navy`, `--teal`, `--amber`); use the existing variables rather than new colours.

## How figures are presented

Rules for any view that shows exposure, control or change figures.

- **Exposure and control stay separate.** Exposure (E0-E10: how much AI can do) and Control required (how much human checking remains) are never collapsed into one score. A task can be highly exposed and heavily controlled; wherever either appears, show or explain both.
- **Every exposure figure carries a plain task example**, so "52% exposed" reads as something like "about half of this role's tasks, such as reconciling routine transactions, are ones AI can now mostly draft".
- **Say which kind of change a figure describes:** a data update (the same tasks re-scored on better evidence), a scenario (a hypothetical, not decided) or a redesign (a deliberate choice to restructure the role); mixing these up is the most common error in workforce-impact work. Label measured figures apart from projected ones. Use the labels the app already uses: check `public/` and the newest Phase status doc before adding new ones.
- **Roll-ups name their basis.** When role figures aggregate to team or organisation, say which basis is used (headcount, task importance or time), because each tells a different story from the same data. The basis is defined in the app: check `netlify/functions/`, `supabase/migrations/` and `public/` for how the Team report and Organisation roll-up actually weight roles, and state that; do not invent one. If no basis is defined, raise it with Andrew through `awp-build-brief`.

## Print-CSS gotchas (each cost a real debugging session)

**Unscoped column selectors leak across every table.** `th:nth-child(2)`, `td:first-child` and similar with no class prefix apply to every table in the document. On 25 September five bare width rules meant for the 5-column task-detail table crushed a 7-column heatmap's columns to 13px. Scope any column rule keyed by `nth-child`, `first-child` or `last-child` to a class on that table (see `.task-table` against `.matrix-wrap table`).

**A `position:fixed` element in print (Playwright/Chromium) anchors reliably only at `top:0` or `bottom:0`.** A negative `top`, a negative `margin-top` or `transform: translateY()` all move it to the opposite edge of the page instead. The working `.print-footer` uses bare `bottom:0`. A repeating print header built this way was abandoned in favour of letting the cover flow under a normal, non-fixed header on page 1.

**A sub-section that does not start a fresh page can split its heading from its content.** `.page-start` forces a new page, but a smaller sub-heading flows on, so its table can split mid-row and strand rows away from the heading that introduces them. Wrap heading, explanation and table in one container with `break-inside: avoid; page-break-inside: avoid;` (see `.theme-control-block`) for any such grouping that is not already a `.page-start` section.

**Long all-caps headers in narrow print columns need explicit soft hyphens.** `hyphens: auto` is unreliable in this print engine for narrow, uppercase, `text-transform` headers. Insert a literal soft hyphen (U+00AD) at a natural syllable break before escaping (see `MATRIX_HEADER_HYPHENS` and `matrixHeaderLabel()`); it stays invisible unless the break is needed.

## Verifying a layout or print change

jsdom checks structure and text but cannot tell you a column is 13px wide. Use both tools:

1. **jsdom for structure and content.** Extract the `<style>` and `<script>` blocks from the page into standalone files, append a `window.__test = { ...the render functions this check needs }` hook after `init();` inside the closing `})();`, load them into a jsdom document built from the static shell (`body.html`) with `dom.window.eval(appJs)`, call the render functions with realistic mock data and assert on the returned `outerHTML` (is the column present, are headings in order, has superseded text gone).
2. **Playwright for print and PDF.** Playwright is pre-installed outside the repo: run it with `NODE_PATH=/opt/node-tools/node_modules node <script>`. jsdom is a repo dependency, so jsdom scripts use `NODE_PATH=<restored repo>/node_modules`; do not mix the two. Build a full page mirroring the real DOM (site header, `#scanCard` with `#scanTitle`, `#scanCode` and `#scanStatus`, `#printHeader`, `#viewBody` holding the rendered view, `.print-footer`; for the team, organisation or decisions views, mirror their own containers), call `page.emulateMedia({media:'print'})`, then either `page.pdf()` with `pdftoppm -png -r 150` and `pdfinfo` (poppler-utils) to inspect pages, or `page.evaluate()` with `getBoundingClientRect()` and `scrollWidth` to measure overflow (for example `scrollWidth > Math.ceil(rect.width) + 1` for every header cell of the worst-case table).
3. **Test the worst realistic case.** The column-crushing and hyphenation bugs appeared only when every control tier or every change-action tier was present at once (an 8-column table); a normal 15-task mock never showed them. Build a synthetic dataset that forces every category to appear whenever a change affects a variable number of columns. For roll-up views, include several roles or teams.
4. **The harness is scratch.** It lives under `/tmp` (for example `/tmp/awptest/`) and does not survive the session; rebuild it from this recipe. For proving a change left other reports untouched, use the report-identity check in `awp-repo-restore`'s local verification kit.

## Before calling a report change done

1. Re-run the previous session's jsdom checks and regression suite, if the newest status doc names them. A couple of expected failures from deliberately superseded content are fine; a new failure is not.
2. `python3 -m pytest scoring/tests -q` stays green; the report layer never touches scoring, so this number should not move.
3. Revert the fixtures pytest rewrites under `data/` (`git checkout -- data/`, plus any test folders `awp-repo-restore` says to remove) so the diff stays scoped to the change.
4. Run `gps-ai-brand-qa` Mode 1 (HTML audit) on the change. The report views are a client-facing deliverable, so Andrew's standing rule to run `gps-ai-brand-qa` before finalising one applies; it was missed across several September builds, so it is part of done, not an optional extra.
5. Hand back through `awp-repo-restore`'s session-end steps.

## Skill record
- Version: 2.1 (12 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for changes spanning several report views or the roll-up views
- Reviewed with: skill-optimiser v1.1 (Batch 18)
- Full history: Notion > Skills Register > awp-report-build
- Recent changes (last 3):
  - 2.1 (12 Oct 2026): "How figures are presented" rules folded in from the retired workforce-transformation-strategist (exposure and control kept separate, a task example for every exposure figure, data update vs scenario vs redesign and measured vs projected labels, roll-up basis stated from the repo)
  - 2.0 (11 Oct 2026): covers all report views (Team report, Organisation roll-up, Register of freed-capacity decisions as well as the four role views); Change Action's six tiers stated as a named exception owned by gps-ai-brand-qa; tokens referenced from gps-ai-html-design-system; one repo path; triggers and not-for lines added
  - 1.0 (Sep 2026): created during the AWP build (print-CSS gotchas, always-show-every-category, jsdom plus Playwright verification)