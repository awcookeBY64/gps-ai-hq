---
name: "awp-build-brief"
description: "Plan-before-code gate for the AI Workforce Planner (AWP): writes a Build_Brief for each approved stage, or a short in-chat brief for a small fix, and gets Andrew's explicit go-ahead before any code changes. Structural work starts with a PRD change in gps-ai-app-prd-builder. Use when Andrew says \"add a feature to the planner\", \"change the planner\", \"change the AWP report\", \"build the team view\", \"upgrade AWP\" or brings beta feedback to fix. Not for apps other than AWP (use gps-ai-app-prd-builder alone), for building a fix or stage Andrew has already approved (awp-report-build or awp-app-endpoints), or for deploying (awp-netlify-supabase-deploy)."
---

# AWP build brief - plan before you build

Andrew asked for a hard gate: plan first, every time, and wait for his explicit go-ahead before any code changes, rather than planning internally and showing him afterwards. This skill is that gate. It runs after `awp-repo-restore` has the repo open (so the plan reflects what exists) and before `awp-report-build` or `awp-app-endpoints` (the implementation skills).

AWP is in beta testing as an invitation-only pilot. Triage beta tester feedback into a small fix (short in-chat brief) or a build (PRD change first); nothing reaches the live pilot without Andrew's yes.

## How this fits with gps-ai-app-prd-builder

The two skills split the work like an architect and a site foreman:
- `gps-ai-app-prd-builder` (the architect) owns what is built and in what order: the AWP PRD, the staged build plan, the decision log, and the security, AI governance and running-cost assessments.
- This skill (the foreman's gate) owns how each approved stage is built: the Build_Brief for that stage, the files and functions it touches, and Andrew's go-ahead before code changes.

Route by size of change:
1. **Small, self-contained fix** (a specific defect with a clear cause, one section): a short in-chat brief from this skill (Step 2). No PRD work.
2. **Multi-step or structural work** (a new report section or view, a schema or endpoint change, anything touching more than one file or more than about an hour of build time): run `gps-ai-app-prd-builder` in Change mode first, so the change is in the AWP PRD with its requirements, checks and risks and broken into approved stages. Then write a Build_Brief here for each stage (or a group of small consecutive stages).
3. **Where the PRD lives:** the retrofit PRD (v1.0 approved 1 October 2026) is in the repo's `docs/` (the master copy: PRD, `Build_Plan.md`, `Decision_Log.md`), copied to `04_build\prd\` and to the Project (`claude/prd/`). If a structural change is genuinely urgent and the PRD change cannot come first, carry on with this skill alone, say so in one line, and update the PRD straight after. Urgent work is never blocked on paperwork.

When an approved PRD and build plan exist, the Build_Brief references them (stage number, requirement numbers, risk IDs) rather than restating them, and does not re-decide anything they settled.

## When this applies

Any request to add, change, restructure or upgrade something in AWP: a new report section, field, view, endpoint or schema change. "Build the task themes into the line manager report" is a build request. "This table is garbled" is a bug report about something meant to work already: fix it through the small-fix route, then record the root cause and fix in the session's status doc. If it is genuinely unclear which it is, ask Andrew one question.

## Step 1 - understand the ask before drafting

Before planning, classify a change request that affects figures or roles as one of three kinds, and say which in the plan (the brief's "What this build is", or the first line of a small-fix brief):
- a **data update**: the same tasks re-scored on better evidence; no work moves;
- a **scenario**: a hypothetical "what if" that has not been decided;
- a **redesign**: a deliberate choice to restructure a role (tasks added, removed or reassigned).

Mixing these up is the most common error in workforce-impact work. Where the app already models or labels them, check `netlify/functions/`, `supabase/migrations/`, `public/` and the newest Phase status doc and use its terms rather than inventing new ones. If it is unclear which kind a request is, ask Andrew one question.

Read what is already decided: the PRD, Build_Plan and Decision_Log in the repo's `docs/`, and the newest relevant `Decision_Record_*.md`, `Build_Brief_*.md` or concept doc in the Project. Do not reopen settled scope. If the request conflicts with a confirmed decision, say so and ask which wins, one question at a time, before drafting.

Then read the code the build will touch, not just the docs. A brief written from docs describes the app as planned, not as it is: on 25 September reading the code showed that a workspace could hold only one role per O*NET occupation and that nothing yet saved roles, and both changed the brief. If the code contradicts the PRD, say so and update the PRD through `gps-ai-app-prd-builder` rather than quietly building to one or the other.

## Step 2 - write the brief, scaled to the change

**Multi-step or structural work:** write `Build_Brief_<date>_<topic>.md`, modelled on `Session_Handoff_2026-09-23_FourReportFrontMatter_BuildAndDeploy.md` in the Project (despite its name it is the model for this output; `awp-repo-restore` now reserves the Session_Handoff name for cross-session continuity). When a PRD and build plan exist, put one header line under the title: "Implements Build Plan Stage <n> - PRD requirements R<x>-R<y> - risks S<a>, S<b>".

1. **What this build is** - one or two plain paragraphs: what changes and why.
2. **Build items, in order** - each scoped, naming the files and functions it touches and the shared components it reuses rather than rebuilds.
3. **What not to build** - the adjacent things that look like part of this request but are not (start from the PRD's out-of-scope list and later stages). Scope creep is easier to stop in the brief than to undo in code.
4. **What stays untouched** - for example the scoring pipeline, the Supabase schema, named unrelated views, so the verification pass has something concrete to check.
5. **Acceptance checklist** - reused at the end as the verification checklist. When a PRD exists, use its "How we'll know it works" checks for this stage's requirements and the tests for its security items; add only code-level checks they miss.
6. **Deployment steps** - Andrew's hands-on steps in the order he will do them (SQL first or zip first, and whether a gap between them is safe), the AWP go-live checks that apply from `awp-netlify-supabase-deploy` (it owns that list), and the rollback point (the previous bundle zip) from the build plan. The hand-back follows `awp-repo-restore`; the walk-through at go-live follows `founder-guided-golive`.

If the build needs Andrew's decisions, end the brief with **Decisions needed before approval**: each in plain words, with options and a recommendation. Ask them one at a time with the question tool, recommended option first and labelled "(Recommended)", each option's consequence spelled out. Record each answer in a "Decisions (answered <date>)" block above the original wording (which stays for the record), and add it to the Decision_Log.

A brief may pull work forward from a later stage when a decision makes it matter now (on 25 September the role-per-title migration moved into the App frame build, the first build to save roles). Make that one of the decisions and update the build plan to match; do not reorder the plan quietly.

Write the brief to the repo's `docs/`, to the Project (`project_write`) and to `04_build` before approval, with a status line that moves through: "DRAFT - awaiting approval", "DRAFT - decisions answered; awaiting go-ahead", "APPROVED and BUILT - see <status doc>", then (in the status doc) "deployed and confirmed live".

**Small, self-contained fix:** a short brief in the chat is enough, with no separate file and no PRD work: what is broken, the root cause if found, the intended fix, and what you will check afterwards. A one-line "planning to fix X by doing Y - go ahead?" is enough for a genuinely small fix. It is still the gate: do not edit code until Andrew says to proceed.

## Step 3 - get explicit approval before touching code

Wait for a real yes (or a correction) before creating or editing any file; "sounds right" or silence is not approval. If Andrew is not responding and you are working unattended, do only preparatory work that commits to nothing irreversible, per the standing rule in `Phase3_Kickoff_Brief.md`: "no deploy, purchase, credential use or irreversible change without Andrew's approval." Approval of the PRD or build plan is not approval to touch code; each Build_Brief needs its own yes.

## Step 4 - hand off to the implementation skills

`awp-report-build` for report views in `public/`. `awp-app-endpoints` for a new or changed Netlify Function. `awp-repo-restore` for the hand-back once built. `awp-netlify-supabase-deploy` for the zip and AWP go-live checks, with `founder-guided-golive` for walking Andrew through his steps. This skill's job ends at "approved and handed off".

Gaps found mid-build or at go-live are small fixes, not scope creep. On 25 September go-live showed that Andrew's account had no membership, the admin token had never been created and an email had been typed into a workspace-name box. Fix what this build needs with a short in-chat brief, and turn anything bigger (such as a permanent answer to provisioning) into its own brief, and into a PRD change if structural. Never widen the approved build silently.

## Step 5 - close the loop

The build's status doc (`Phase<N>_Status_<date>.md`, per `awp-repo-restore`) walks through the brief's acceptance checklist and says pass or fail on each item. If anything in the brief proved wrong once the code was open (a field name, a component that did not exist yet), say so plainly so the next brief is better.

When a PRD and build plan exist, update them too: the stage's status and date in `Build_Plan.md`, the passed requirement checks in the PRD, any security items the stage closed in the risk register, and new decisions or corrections in `Decision_Log.md`. They are only useful while they match the real app.

## Skill record
- Version: 2.1 (12 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for multi-stage structural briefs with several open decisions
- Reviewed with: skill-optimiser v1.1 (Batch 18)
- Full history: Notion > Skills Register > awp-build-brief
- Recent changes (last 3):
  - 2.1 (12 Oct 2026): Step 1 now classifies a change request as a data update, a scenario or a redesign and says so in the plan (folded in from the retired workforce-transformation-strategist)
  - 2.0 (11 Oct 2026): triggers and not-for lines added; beta feedback triage note; deployment steps point to awp-netlify-supabase-deploy and founder-guided-golive instead of restating go-live checks; stories compressed; changelog replaced by this record
  - 1.1 (1 Oct 2026): linked to gps-ai-app-prd-builder (structural work starts with a PRD change; this skill writes the Build_Brief per stage); records where the approved AWP retrofit PRD lives