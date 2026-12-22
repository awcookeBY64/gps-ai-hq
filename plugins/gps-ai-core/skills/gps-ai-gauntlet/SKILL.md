---
name: "gps-ai-gauntlet"
description: "Puts a finished GPS-AI build or course item through an independent review loop before Andrew sees it: a fresh reviewer tests the work against an agreed standard, the builder fixes, a new reviewer re-checks (three reviews at most; Claude apps to a preset budget by tier), then a report, a Notion Gauntlet log row and tasks for anything unresolved. Runs by default at the end of builds by netlify-diagnostic-app-builder, gps-ai-prototype-builder, gps-ai-artifact-app-builder, sms-course-designer, gps-ai-workshop-developer, course-production-engine and gps-ai-framework-kit-builder, for a GPS-AI website template version with a new feature or changed function (gps-ai-website-starter), and on \"run the gauntlet\"; \"no gauntlet\" skips it. Writes a paste-in Gauntlet prompt when the session cannot test the work. Not for reviewing a skill (skill-optimiser), fact-checking alone (gps-ai-content-verifier), a brand check alone (gps-ai-brand-qa) or a whole-course status audit (course-audit-analyser)."
---

# GPS-AI Gauntlet

The builder builds, a fresh reviewer tries to break it, the builder fixes, and a new reviewer checks again. Nothing reaches Andrew until a review comes back clean or a stop rule fires.

Why it works this way: in the test this method comes from, three rounds of self-review passed 83 checks, then a review told to ignore the earlier report and examine the real work found 18 more issues, two of them critical (an invented price list and a sign-up form that saved nothing). GPS-AI's own pilot (October 2026) confirmed it: fresh reviewers found every known issue in a live diagnostic and an SMS course day, plus four Criticals in each that nobody had spotted. The gain comes from separating judging from building and from refusing to count anything as working without evidence. More rounds of self-checking add nothing.

**Working with Andrew.** He is not technical. Report in plain English, with an analogy where it helps. He approves once, at the start; after that the run continues to the end unless a stop rule fires. Deliver what was asked at the scope asked; stop and report when done.

## The five parts

| Part | What it settles | Source |
|---|---|---|
| Task | What is being made, for whom, what done looks like | The builder's intake |
| Standard | The checks the work must pass | Chosen from the checklists below and approved by Andrew |
| Method | Build, independent review, fix, review again | This skill |
| Evidence | Nothing counts as working or true without a test run or a named source | The reviewer shows how it tested each check |
| Report | Found, fixed, verified, still open, not tested, and a verdict | This skill, plus the Notion log |

## Step 0 - Decide what kind of run

1. **Once per run.** If this work is already inside a Gauntlet run (one builder calling another, such as a course calling `netlify-diagnostic-app-builder` for its enrolment page), do not start a second one. The outer run's Standard covers it.
2. **Course work runs once per module or batch**, not once per artefact.
3. **Run type:**
   - **Full**: new work, or any change that touches scoring, capture code, prices, legal or compliance wording, or protected content.
   - **Light**: a single-file change that touches none of those. One review of the changed parts only. Edits made after a Ready verdict (a wording tweak, a changed link, a global find and replace) count as a Light run: re-run U4 and the B2 link check on the changed parts, and read every line a find and replace touched, before publishing again.
   - **Prompt written**: the session cannot both build and test the work (for example a chat with no workspace or browser). Write the prompt from "Paste-in Gauntlet prompt" below instead of pretending to test, and give Andrew one step at a time for using it in Claude Code.
4. **Review modes stay review modes.** Where the builder is in a review mode (`netlify-diagnostic-app-builder` Mode C, `gps-ai-prototype-builder` Mode R, `sms-course-designer` QA), the run ends at the findings report and waits for Andrew. It never fixes without his go-ahead.

## Step 1 - Agree the Standard (Andrew's one stop)

Claude apps skip this stop ("Claude apps" below). Otherwise draft the Standard: the five universal checks plus the checks that apply from the build or course checklist ("Other checklists"). Leave out checks that cannot apply and say why in one line (for example "B3 skipped: no capture form").

Add it to the builder's existing start stop (the question and result-band approval, the outline, the course profile, the scope block). Where that mode has no start stop, show this block instead:

```
Gauntlet: <what is being checked> | Run type: <full / light / prompt written>
Checks: <U1-U5, B1, B2, ...>
Time: about 8 minutes per review for an app or page; about 4 for an SMS day; up to three reviews
Not tested here: <anything that needs a live deploy or someone else's system>
```

Always include the time line, so Andrew can choose a light run or "no gauntlet". Wait for his approval. After that, do not stop again unless a stop rule fires.

## Step 2 - Build

The builder skill builds and runs its own checks exactly as it does now (validator, segment counter, five-pass review, QA checklist). Its report is kept for Andrew but never shown to the reviewer.

## Step 3 - Independent review

Start a new helper with the Agent tool (general-purpose; Opus 5.5 for apps and VET work), using the reviewer brief below. It gets:

- the approved Task and Standard;
- the files, **including any hand-over documents Andrew will follow** (deployment guides, Journey briefs, run sheets). Those are part of the work and are checked under U2 and U3; in the pilot, the only route to a "contacts silently lost" Critical was a missing step in the deployment guide;
- **the full source of truth** the work must match (for example the Production Bible's keyword handlers, the course document, the brand skill). A reviewer denied the source overrates findings;
- every earlier reviewer's findings, from the second review on;
- from the second review on, the **decisions so far**: a running "Decisions after review N" list in the run's own decisions file, passed alongside the source of truth (never written inside an original). For each earlier finding it says what was decided (fixed, left as Minor, made a placeholder, or decided by Andrew) and why, so later reviewers do not raise settled points again;
- **targeted retests**, where a fix needs them:
  - a fix that adds a guard rule (a check that refuses bad input): list the edge cases to try (the weekly-units rule took three passes without them);
  - a fix that touches code several parts share (for example one Mailchimp helper used by three functions): name every caller to retest (on 7 Nov 2026 a fix after review 1 broke something only review 3 caught).

It never gets the builder's report, reasoning, change notes or claims about what was tested or what works. In the pilot, the reviewer that saw those claims accepted a known fault as a feature. The one exception is the two lists above: they say what to test and what was decided, never what was changed or that a fix works, and the reviewer retests every finding anyway.

If the session cannot start a helper, run the review in this conversation with the same brief, and mark the review and the report **not independent**.

The reviewer calls inspector skills in report-only mode: they find and describe, but they do not fix, route work elsewhere or update the Production Dossier.

## Step 4 - Fix

The builder fixes, in this order: every Critical, then every Major, then Minor issues only where the fix is quick and risks nothing else. Unfixed Minor issues go in the report; they never trigger another review.

- Never invent to fill a gap. A missing price, statistic or claim becomes a clearly marked placeholder for Andrew.
- Change only the run's own working copies. Never overwrite Andrew's originals or any file that existed before the run.

## Step 5 - Review again, or stop

Start a new reviewer with the brief plus every earlier finding, the decisions so far and any targeted retests, so each one is retested. Before each new review, check the three stop rules:

1. **Irreversible step.** The next step would deploy, publish, send to a list or audience, or overwrite an original. Stop and ask.
2. **Clean.** The last review found no Critical or Major issues. Go to the report. Three reviews is the ceiling, not the target.
3. **Going in circles.** An issue with the same check tag has survived two fixes, or three reviews have been used. Stop and flag it: usually the approach or the tool is wrong, not the effort. Claude apps use their own budget and stop rule (below).

**Light close-out after the ceiling.** If three reviews are used and exactly one Major remains, with a clear fix, no Critical, and its check tag has not already survived two fixes (that is going in circles, rule 3): fix it only with Andrew's yes, then a fresh helper runs one light review of the changed parts only, once. It ends the run whatever it finds: anything new goes under "Still open", and a new Critical makes the verdict "Not ready". Record it in the report and the log ("Reviews used: 3 + close-out"; "Stopped because: Ceiling reached"); the ceiling of three full reviews does not change. (It worked twice on 8 Nov 2026.)

## Step 6 - Report, log, tasks

Before reporting, read the source behind every Critical yourself (one look each) and lower any that the source does not support. In the pilot this caught one overstated Critical.

Give Andrew the finished work and a one-screen report in this order:

1. **Verdict**: Ready for your spot-check; Ready with stated limits (for example "ready as a demo, needs live test after deploy", "ready for RTO validation"); or Not ready, with the reason. Ready never means ready to ship unseen.
2. **Found and fixed**: each issue with its check tag and severity.
3. **Verified, and how**: each passed check with the test or source behind it.
4. **Still open**: unresolved issues including unfixed Minor ones, what closes each, and who acts.
5. **Not tested**: what could not be tested here and why. Mark a same-chat review "not independent" here.

Say how many reviews were used and whether a close-out review or targeted re-check ran (log it as, for example, "2 + re-check").

Then log the run and raise tasks (Notion section below).

## Severity and check tags

The reviewer sets severity; the builder cannot lower it (only the source check in Step 6 can).

| Gauntlet | Meaning | Existing scales |
|---|---|---|
| Critical | Must name its consequence: lost contacts or data, a false statement to the audience, or legal or compliance exposure. Without a named consequence it is Major | Diagnostic rubric P1; `gps-ai-brand-qa` auto-fail; workshop review Critical |
| Major | Works, but would embarrass Andrew in front of the audience or fails a known standard | P2; workshop review High |
| Minor | Polish | P3; workshop review Medium and Low |

Every issue carries a check tag: the check ID plus a two-digit number (for example `B3-02`), so repeats can be matched across reviews and across runs.

## Universal checks (every run)

| ID | Check | Passing means | How to test | Inspector (report-only) |
|---|---|---|---|---|
| U1 | No invention | Every statistic, price, feature, date, quotation, named source, legal or standards claim has a named source and date, or is a clearly marked placeholder | List every factual claim and quotation, then trace each. A claim with no source is a finding, even if it sounds right | `gps-ai-content-verifier` (it passes dated claims to `citation-currency-checker` itself) |
| U2 | No untested "it works" | Nothing in the work, its notes or its hand-over documents says a feature works unless it was tested in this run; hand-over steps are complete and match what the work does | Run the feature. Where it cannot run here, list it under "not tested", never as passed. Walk each hand-over step against the files | The reviewer's own test log |
| U3 | Brief fidelity and internal consistency | Everything in the approved Task is present, and nothing was added that was not asked for (including extra data collection). Counts, names, step numbers, captions and screenshots agree with each other (for example, "a five-point plan" where the plan has five points) | Walk the Task line by line against the work; then list every count, name, caption and cross-reference and check each against what it points to | The approved Task |
| U4 | House standards | `gps-ai-brand-qa` reads READY: British English, none of its banned words, odd-numbered frameworks (3, 5 or 7), signature phrases exact, contact details and booking links from `gps-ai-contact-and-cta-standards` | Run `gps-ai-brand-qa` in the mode that fits the format | `gps-ai-brand-qa`, `gps-ai-contact-and-cta-standards` |
| U5 | Audience seat | Read as the named audience: the promised outcome is delivered, the obvious questions are answered, nothing would confuse, irritate or embarrass | Write two or three lines as the audience member, then a pre-mortem: "Three months on, this failed. Why?" Each credible answer the work does not already prevent is a finding | The reviewer |

Evidence rules: a check passes only with its evidence beside it (the command, the screen reached, the count measured, the source named). Keep verified and potential findings apart; a potential finding says what would confirm it. Quote the exact text or line for every finding.

## Claude apps: budget, preset Standard, stop rule

For runs from `gps-ai-artifact-app-builder` (small read-only apps inside Claude). These replace Step 0's after-Ready Light run, Step 1's approval stop, the three-review default and stop rule 3 for app runs only; every other run keeps them. Andrew has already said "go" on the builder's plan, so show the Step 1 block for information, with the tier and its budget in place of "up to three reviews", and carry on.

**Budget by tier** (the main type the builder named at its Step 1):

| Tier | Gauntlet reviews | Targeted re-check by a fresh helper |
|---|---|---|
| Paste-and-check | 1 (2 if the first finds a Critical) | When a Critical from the last review was fixed |
| Connected | Up to 2 (3 for the first app on a new connector) | When a Critical from the last review was fixed, or a fix changed how accounts are read |
| Saving | Up to 3, plus the close-out | When a Critical from the last review was fixed, or a fix changed the saving design |

A targeted re-check looks only at the fixed points and anything sharing their code, once. It is not a further review: anything new it finds goes under "Still open", and a new or unfixed Critical makes the verdict "Not ready". Majors still open when the budget is used go under "Still open". Changes to an existing app: wording only needs the builder's tests and Andrew's spot-check, with no run; a logic change gets one Light review.

**Preset Standard** (all tiers): U1 to U5, plus these, tested through the app's own Example data switch:
- **B1** The seven checks for the app's type (builder's `references/05-app-types.md`), re-run by the reviewer; the declaration read back with `read_declaration` matches the approved plan: only look-or-search connector tools and the planned capabilities, nothing that sends, creates, edits, moves or deletes.
- **B2** Every button and link, the Copy link fall-back, the Example data switch on and off, each source failing in turn, the AI-use cap holding.
- **B4** No overflow, overlap or cut-off text at 1280, 768 and 375 px, in all four theme modes (GPS-AI and Neutral, each light and dark: builder rule 8); anything printable passes a print preview. Test: screenshots at each width; print to PDF and look at every page.
- **B5** Keyboard-only use with visible focus; every control labelled; WCAG 2.2 AA contrast in all four theme modes; page language set; live regions only where content changes; no meaning by colour alone. Test: tab through the flow, check each text colour against its background, read the markup. Inspector: `design-skills:accessibility-audit` (report-only).
- **B6** No guessing: "Not found" where nothing exists, and never "nothing found" or "nothing waiting" after a failure or an estimate, nor clear or free after a part-read (builder trap 6).

B3 and B7 are skipped: an app captures no contacts and carries no tracking code. The reviewer never uses Andrew's real accounts or documents; anything only provable there goes under "Not tested" for his first live check. Worked example: the Follow-ups run (14 and 15 Dec 2026: 7 Critical, 10 Major, 19 Minor found and fixed).

**Stop rule for apps.** Stop the run, before any further review, when an issue with the same check tag is found a second time, or when a finding is really a choice (two workable designs, a trade-off only Andrew can make). Write it as one question: the options, recommended first, each with its cost, including the cost of changing it later. Record his answer in the decisions list; the builder applies it and fixes that review's other Criticals and Majors as in Step 4; a fresh helper runs one targeted re-check of those points. Then report. Never a fourth review. Log a repeat or a choice as "Going in circles", naming the tag or the decision under Recurring fault.

## Other checklists

- Diagnostics, gates, thank-you pages, printable tools, website templates, framework kits and articles: `references/01-build-checklist.md` (B1 to B7 and the starting Standard for each).
- SMS courses, workshops and course modules, including HLA: `references/02-course-checklist.md` (C1 to C7).

Read the one the run needs at Step 1.

## Reviewer brief

Fill in the brackets and give this to each new reviewer, with nothing else.

```
You are an independent reviewer for GPS-AI. You did not build this work and you will not fix it. Your job is to find what is wrong with it before Andrew Cooke sees it.

TASK: [approved Task: what was meant to be made, for whom, what done looks like]

STANDARD (check every item that applies; say which you skip and why):
[the approved check rows, U1-U5 plus the B or C rows, copied in full]

FILES TO REVIEW, including hand-over documents Andrew will follow: [paths]
SOURCE OF TRUTH the work must match: [paths]
EARLIER FINDINGS TO RETEST: [tag, severity, one line each; second review onwards]
DECISIONS SO FAR: [what was decided about each earlier finding (fixed, left as Minor, placeholder, or decided by Andrew) and why, one line each; never what was changed or that a fix works; second review onwards]
TARGETED RETESTS: [edge cases for any new guard rule; every caller of any shared code a fix touched; or "none"]

How to work:
- Test, don't opine. A check passes only with evidence beside it.
- Use the named inspector skills in report-only mode: find and describe; do not fix, route or update any tracker.
- Read as the named audience at least once, and run the pre-mortem.
- Do not edit, move or deploy any file. Copy into your own scratch folder if a test needs to change something.
- Before calling a step, setting or path in an outside product (Netlify, Stripe, Mailchimp, Zoom) unsupported or wrong, search that product's current documentation: they often document more than one route. A claim you could not check is a potential finding, not a verified one.
- Respect the decisions so far (if listed): do not raise a settled point again unless you have new evidence.
- Try every edge case and retest every caller the brief lists.

Report, most severe first, under 900 words:
1. Each issue: check tag (e.g. B3-01), severity, the element, what is wrong, the evidence, the fix you recommend.
2. Verified and potential issues in separate lists.
3. Each check passed, with its evidence in one line.
4. What you could not test here, and what would test it.
5. Earlier findings: fixed, not fixed, or made worse.
6. One line: is this ready for Andrew's spot-check?

Severity: Critical must name its consequence (lost contacts or data, a false statement to the audience, legal or compliance exposure); otherwise Major. Major = works but would embarrass Andrew or fails a known standard. Minor = polish.
```

## Paste-in Gauntlet prompt (run type "prompt written")

Andrew's skills may not be loaded where the prompt runs, so write every check into it in full. For a Claude app, write in the tier budget, the preset Standard and the app stop rule in place of METHOD steps 1, 6 and 7. Steps for Andrew, one at a time: open Claude Code in the folder that holds the project files; paste the prompt as the first message and press Enter; when it shows the Standard, reply "approved" or say what to change; when it finishes, copy its final report back into this conversation so the run can be logged.

```
GAUNTLET RUN

TASK: [what is being made or checked, for whom, what done looks like]

STANDARD: [every check that applies, in full: ID, check, passing means, how to test]

METHOD
1. Show me the Standard and wait for my approval. This is the only time you stop for me, unless a stop rule below needs my yes. Tell me roughly how long each review will take.
2. Build or change the work as the Task says, and run any existing checks.
3. Start a separate helper agent as the reviewer. Give it the Task, the Standard, the files (including any guides I will follow), the source documents the work must match, and any earlier findings. Never give it your own report or claims about what works. If you cannot start a helper, review in this conversation with the same limits and mark it "not independent".
4. The reviewer tests, does not fix, and reports each issue with a tag (check ID plus number), a severity, evidence and a recommended fix. Critical must name its consequence: lost data, a false statement to the audience, or legal exposure.
5. Fix every Critical, then every Major; Minor only if quick and safe. Never invent a fact, price or result: mark it as a placeholder for me.
6. Start a new reviewer with the brief plus all earlier findings, what was decided about each (fixed, left as Minor, made a placeholder, or decided by me) and any targeted retests (edge cases for a new guard rule; every caller of shared code a fix touched). Keep the decisions in your own run file, never inside my original documents. Tell the reviewer only what to test and what was decided, never what you changed or that a fix works. Stop when a review finds no Critical or Major issue, after three reviews, or if the same tagged issue survives two fixes.
7. Close-out, only if three reviews leave exactly one Major, with a clear fix, no Critical, and a tag that has not survived two fixes: ask me first; with my yes, fix it, then a fresh helper reviews the changed parts only, once. That ends the run whatever it finds: anything new goes under Still open, and a new Critical makes the verdict Not ready.

RULES
- Never deploy, publish, send to a mailing list, or overwrite any file that existed before this run. Ask me first.
- Nothing counts as working unless you tested it here. List everything you could not test.
- Before calling a step or setting in an outside product unsupported or wrong, search its current documentation.

REPORT (plain English, one screen)
1. Verdict: Ready for my spot-check / Ready with stated limits / Not ready, and why.
2. Found and fixed (tag and severity).
3. Verified, and how.
4. Still open, what closes each, and who acts.
5. Not tested, and why.
Also: reviews used (and whether a close-out ran), whether each was independent, and why the run stopped.
```

## Notion

- **Gauntlet log**: Co-Work Hub > Reference Library > Gauntlet log (beside the Skills Register), data source `collection://088980dd-b72f-4cda-a478-1e023c1598a5`. One row per run: Date, Deliverable (no client-confidential detail), Builder skill (relation to the Skills Register), Run type, Independent (yes/no), Reviews used, Critical, Major and Minor found, Unresolved, Stopped because (Clean, Ceiling reached, Going in circles, Irreversible step, Review only), Recurring fault (check tag). Fetch the data source before writing, in case properties have changed.
- **Tasks**: Master Task Database, data source `collection://30577be1-21fe-8054-a81d-000baaed1342`. One task per unresolved Critical or Major issue, titled `Gauntlet: <deliverable> - <issue>`: Critical is Priority 🔴 High, Bucket 🔥 Now; Major is 🟡 Medium, ⏭️ Next; Source Claude chat, Category Build, Status Not Started, Due Date the coming Monday. If an open task with the same title exists, update it instead.
- **Notion unreachable**: say so in the report and list the log row and tasks there, for the weekly review to add.

## Hand-offs

| Need | Skill |
|---|---|
| Building or fixing a diagnostic, gate or capture form | `netlify-diagnostic-app-builder` |
| Building or fixing a thank-you page or printable tool | `gps-ai-prototype-builder` |
| SMS scripts and their QA | `sms-course-designer` |
| Workshops | `gps-ai-workshop-developer` |
| Framework kits: the content file, interactive pages, click-by-click slides and short video | `gps-ai-framework-kit-builder` |
| Claude apps inside Claude (connected, paste-and-check, saving) | `gps-ai-artifact-app-builder` |
| Build Your App guide pages and the Apps hub (a kit gets one reader-seat review there, not a Gauntlet run) | `gps-ai-app-kit-publisher` |
| GPS-AI website templates: new versions, HARVEST and the practice-copy trial | `gps-ai-website-starter` |
| Courses, including HLA through `hla-course-builder` | `course-production-engine` |
| Reviewing a skill rather than a deliverable | `skill-optimiser` (one independent review per skill; not a Gauntlet run) |

## Skill record
- Version: 2.1 (19 December 2026)
- Optimised for: Opus 5.5 (reviews of apps and VET work); Sonnet 5.5 for light runs
- Reviewed with: Gauntlet Design Pack and a two-item pilot; skill-optimiser v1.5 with one independent review (apps process changes, 17 Dec 2026)
- Full history: Notion > Skills Register > gps-ai-gauntlet
- Recent changes (last 3):
  - 2.1 (19 Dec 2026): U4 points to gps-ai-brand-qa's banned words instead of a partial copy (portfolio review, one home per rule)
  - 2.0 (17 Dec 2026): Claude apps run to a preset budget by tier (paste-and-check, connected, saving) with a preset Standard and no approval stop; app stop rule (a repeated check tag or a finding that is really a choice becomes one question for Andrew, then one targeted re-check; never a fourth review); a targeted re-check for every fixed Critical; build and course checklists moved to references 01 and 02 (approved apps process proposal, 17 Dec 2026)
  - 1.4 (15 Dec 2026): gps-ai-artifact-app-builder added as a default builder, with a starting Standard for Claude apps and hand-off rows for the app builder and app kit publisher