---
name: "skill-optimiser"
description: "Reviews, optimises and backs up GPS-AI's skills for Sonnet 5.5 and Opus 5.5 using five lenses, a portfolio pass and a weekly backup with health check and stale-value check. Use when Andrew asks to review, critique, audit, optimise or update a skill or its description, map how his skills connect, find skill gaps, run the weekly skills backup, or check skills for retired values. For any existing GPS-AI skill use this, not skill-creator; it replaces the retired skill-critique-framework. Not for writing a brand-new skill (use skill-creator), prompts that are not skills (use gps-ai-prompt-improvement), reviewing a finished build or course deliverable (use gps-ai-gauntlet) or reading the changelog (use skills-changelog)."
---

# Skill Optimiser

GPS-AI's single method for keeping its Claude skill library sharp, consistent and safe to rely on. It replaces `skill-critique-framework` (retired in October 2026); that skill's one unique check (walking realistic requests through a skill) now lives in Review step 2.

Three modes, chosen by what Andrew asks for:

| Mode | Use when | Output |
|---|---|---|
| **Review** | One or more named skills to assess, then optionally rewrite | Findings report, then rewritten skills as review cards or zips after approval |
| **Portfolio** | "How do my skills fit together?", gaps, overlaps, a library-wide check | Hand-off map, the five integration checks, overlap list, gap proposals, fix list ranked by risk |
| **Weekly run** | The Sunday scheduled task, "run the skills backup" or "check for stale values" | Backup, Register updates, health, integration and stale-value flags, planner tasks |

Andrew is not technical. Report in plain English, with an analogy where it helps, and keep machinery out of the report unless he asks. Ask his decisions one at a time.

## Where everything lives

| What | Where |
|---|---|
| Live skills | Synced skills folder: `ls -d ~/.claude/skills/synced/*/`, then its `manifest.json` (`name`, `description`, `source`, `updatedAt`, `skillId`). GPS-AI's own skills have `source: plugin`; ignore `anthropic` and `anthropic-example`. The folder is a read-only cache and can take a few minutes to refresh after a save. |
| Skills Register (Notion database) | Co-Work Hub › Reference Library › Skills Register. Data source `collection://e302f549-6947-491b-85ec-6beeb7a1fb0a`, title column "Skill name". One row per skill: tracking properties plus a readable copy of `SKILL.md`. |
| Skills Changelog (Notion page) | Page `3ec77be1-21fe-8123-879e-c12f2e175f07`. Append-only, newest entry at the top. The entry format is owned by `skills-changelog`, which also reads this page and logs changes made outside this skill. The weekly entry is the authoritative record of what changed. |
| GitHub vault | Private repository `awcookeBY64/gps-ai-skills-backup`: one folder per live skill at the top level, exact copies of every file; folders of skills no longer live sit in `_retired/`; `INDEX.md` lists every live skill with its version and last-changed date. Git history is the dated record of every change, and the dated weekly commits are the restore points. Attach it with `add_repo` (access `push`). |
| Retired values (Notion page) | Page `41777be1-21fe-816d-a8b8-ea1e5b595983`, under Reference Library. The one home for the "do not use" list: each row is an old value, what replaces it, its owner skill, where it is still allowed, and Stale or Check by eye. The weekly stale-value check reads it; ripple sweeps add to it (Review step 8). |
| Planner | Master Task Database, data source `collection://30577be1-21fe-8054-a81d-000baaed1342`. Link tasks to the Skills Library project, page `3f377be1-21fe-813d-86e3-c63c96b8687a`. |

Register properties: Skill name, Description, Version, Review status (Not reviewed, In review, Pending save, Optimised, Retired, Removed), Optimised for (Sonnet 5.5, Opus 5.5), Flags (New, Broken reference, Not optimised for 5.5, Pending save over 14 days, Backup failed, Stale value, Integration), Area, Optimisation summary, Source updated, Last backed up, Last reviewed, Bundled files (count, excluding `SKILL.md`), Skill ID. Fetch the data source before writing to it, in case properties have changed.

Register row body: a gray callout saying it is a readable copy and where the exact files are, then the full `SKILL.md` in one ```markdown code block, with any line inside it that starts ``` changed to start ~~~.

Platform facts that shape the workflow:
- A chat cannot save changes into Andrew's skill library. Rewritten skills go to him as review cards (`propose_skills`), and he saves them. A card carries only `SKILL.md`, at most three per call.
- A card's `description` **replaces** the saved frontmatter description, so it must hold the full description, triggers and not-for lines included. Read the live `SKILL.md` in full before writing a card, or the card is rejected. (Batch 3 lost three skills' trigger lines this way.)
- Changes to bundled files (references, scripts, assets) need a zip of the complete skill folder, sent with `SendUserFile`, which Andrew uploads. If a card does not show, send the zip instead.
- This workspace cannot attach files to Notion. The Register holds readable text only; the GitHub vault holds the exact files.

## The five lenses

Apply all five to every skill reviewed. Each finding records the lens, a severity (**Must fix**, **Should fix** or **Could fix**), the evidence (a short quote or line reference) and the proposed change. Give each lens Red, Amber or Green, then an overall verdict: Keep, Tune, Rewrite, Merge, Split or Retire.

### 1. Purpose and triggering
- The description says what the skill does, when to use it, and when not to (naming the skill to use instead). It stays under 1,024 characters, ideally under 600, and has no angle brackets.
- Trigger phrases are ones Andrew actually uses. They are distinct from neighbouring skills' triggers, including plugin and built-in skills, so two skills do not compete for the same request. Where a plugin skill would win, add a guard line ("for GPS-AI work use this, not X").
- The name is lowercase with hyphens, at most 64 characters, and contains neither "claude" nor "anthropic".

### 2. Instruction design for the 5.5 models
Current Anthropic guidance (checked October 2026) says several habits written for earlier models now hurt. Look for them:

| Remove or replace | Why | Instead |
|---|---|---|
| "Double-check", "re-verify", "use a subagent to verify" | The 5.5 models self-correct; these cause wasted verification rounds | Keep only checks that test the output (render the document, run the script, open the page) |
| "Think step by step", "think carefully" | Thinking is controlled by effort settings; these lines add delay without quality | Delete |
| "Show / write out your reasoning" | Can trigger reasoning-extraction refusals | Ask for a short explanation of the answer or a summary of actions |
| "Only report high-severity issues", "be conservative" | Followed literally, so real problems get suppressed | Report everything, ranked; filter in a separate step |
| "Minimise tool calls", "hold findings until the end" | Suppresses research and progress updates | Delete |
| Unexplained ALWAYS / NEVER / CRITICAL in capitals | Rigid and brittle; the model handles reasons better | State the rule plainly with its reason; keep firm wording only for genuine hard limits |
| Generic padding ("you are an expert", "be thorough", explanations of things Claude already knows) | Costs attention every run | Delete |

**Exception: the Gauntlet.** `gps-ai-gauntlet` and the Gauntlet lines in builder skills (`netlify-diagnostic-app-builder`, `gps-ai-prototype-builder`, `sms-course-designer`, `gps-ai-workshop-developer`, `course-production-engine`, `hla-course-builder`, `gps-ai-website-starter`) are not re-verify habits. Up to three independent reviews by fresh helpers, each testing the output, is their method, and its Light run type is a single review of a small change (used, for example, after the starter's practice-copy trial) (approved by Andrew, October 2026, after a pilot). So is the Gauntlet's "Light close-out after the ceiling": only when three reviews leave exactly one Major with a clear fix and no Critical; with Andrew's yes; changed parts only; once; the ceiling of three stays (approved by Andrew, 11 November 2026, `gps-ai-gauntlet` 1.1). Do not remove or shorten them under this lens. Self-review rounds stay banned everywhere.

Add where missing:
- A **scope line**: deliver what was asked, at the intended scope; say so briefly if a better approach exists, then carry on as asked; stop and report when done; give ideas when ideas are asked for.
- **Length guidance** for written outputs: cover the substance without filler sections or repeated summaries.
- **Positive examples** of the wanted style, rather than lists of things to avoid. For visual design, name the specific patterns to avoid.
- A **delegation cap** where the skill uses subagents: only for large, independent work, or one independent review of high-stakes output before release (up to three for `gps-ai-gauntlet`, plus its conditional close-out review with Andrew's yes); never repeated self-checks.
- For skills that run unattended: keep working through the checklist and do not stop at a milestone; stop only for a risky or irreversible step.

Model fit: write so Sonnet 5.5 can execute without guessing, and so Opus 5.5 finds nothing over-explained. Set the target model in the Skill record: Sonnet 5.5 by default; add Opus 5.5 when the skill runs three or more interdependent phases or relies on heavy judgement.

### 3. Workflow and outputs
- Steps are in order, and decision points say how to choose.
- Approval gates match Andrew's rules: share findings, options and reasoning before acting; confirm before deleting or overwriting; ask before anything irreversible; ask questions one at a time.
- The output format suits the current Claude app. A skill that hard-codes a Word or PowerPoint file may now clash with Claude's own Docs and Slides types. Prefer "the Docs or Slides type unless Andrew names a file format", unless the file format is the point (for example a branded `.docx` built with `gps-ai-document-style-system`).
- Missing inputs, unavailable tools and conflicting evidence each have a stated fallback.
- There is a clear completion check: what "done" looks like, and where the output goes.

### 4. Structure and resources
- `SKILL.md` stays under 500 lines, and shorter is better. Detail lives in reference files, linked one level deep, each saying when to read it. Reference files over 100 lines start with a contents list.
- No stale paths (such as `/mnt/skills/user/`), retired tools or dead links. Tool names are fully qualified (for example `Notion:notion-fetch`).
- Terms are consistent: one word per concept.
- Dated facts ("as of August 2026") are isolated in an "Older notes" block or removed. Long version histories move out: the full text survives in the GitHub vault, and the last three changes sit in the Skill record.
- Scripts and assets are referenced from `SKILL.md`, used, and documented.

### 5. Ecosystem fit
- Every skill named in the text exists under that exact name (check against the live list).
- Hand-offs are mutual where they need to be: if A hands to B, B knows what it receives from A.
- Overlaps with neighbouring skills are resolved with "not for X, use Y" lines in both descriptions.
- Shared standards (contact details, the bio, brand tokens, CTA wording, house voice) have one owning skill, since copies drift. The house rules for copies (Andrew, 13 November 2026):
  - Guides and rulebooks never repeat a rule: they point to the owner.
  - Code reads from the owner's file where one exists (as `gps-ai-document-style-system` `scripts/bio.js` does for the bio); otherwise it may hold a copy, which the weekly stale-value check guards.
  - Checklists (such as `gps-ai-brand-qa`) may name the values they check, but say which skill they come from.
  The one-home map (project doc `claude/website-skills-one-home-map-v1.0-2026-11-13.md`) lists each shared rule's owner and the copies found.
- Gaps (work that falls between skills, or a hand-off to a skill that does not exist) are logged for the portfolio pass.

## Mode: Review

1. **Load.** Read the full `SKILL.md`, list its bundled files and read any that the findings depend on. Read its Register row and the descriptions of every skill it names or overlaps with. Set Register status to In review.
2. **Assess** with the five lenses. Then walk 3 to 5 realistic requests through the skill, including one that belongs to a neighbouring skill, and note where it would misfire (lens 1) or stall, guess or loop (lens 3). For a batch, use one subagent per skill only when the batch is larger than three; otherwise review them yourself in sequence. Problems handed over by `session-audit` (something that went wrong in a session) count as Must fix findings.
3. **Report**, then stop for approval. For each skill: the verdict, the lens ratings, the three to five findings that matter most with their proposed changes, and an estimate of the size change. For a batch, open with a one-table summary. Plain English throughout. Then ask Andrew's decisions one at a time.
4. **Rewrite** only what Andrew approves:
   - Keep the name and the decisions, standards and hard-won fixes the skill records. Do not invent requirements.
   - Apply the approved changes, the lens 2 fixes and the house rules below. Aim for shorter, not longer.
   - Replace any old changelog or version-history section with the Skill record block (below), with the version raised: a whole number for a rewrite or changed behaviour, a decimal for small fixes.
5. **Independent review** (high-stakes work: a batch of rewrites, or any zip). One fresh subagent that did not write the changes reads the originals, the approved decisions and the rewrites, and reports Must fix, Should fix and Could fix items. Fix the Must fix items before release and offer the rest to Andrew (fixing those that change no decision). One review only; the writer does not re-check its own work in rounds.
6. **Deliver.** `SKILL.md`-only changes: `propose_skills`, `kind: improvement`, `target` set to the skill name, at most three proposals per call, each carrying the full description. Bundled-file changes: the complete updated folder as a zip in the workspace, sent with `SendUserFile`, with one-step-at-a-time upload instructions. Deleting or retiring anything needs Andrew's explicit approval first.
7. **Log.** Update the Register: Version, Optimised for, Optimisation summary (one line on what changed and why), Review status **Pending save**, Last reviewed. Clear the Not optimised flag. Add a dated "Updated (pending save)" entry to the Skills Changelog.
8. **Confirm** once Andrew has saved. Compare the live copy with the intended files (wait a few minutes if the cache has not refreshed; a quoted name line or a different final newline is cosmetic). Back up to the vault with `cp -a` (not rsync), commit and push, ending the commit message with the attribution lines the session specifies. Set the Register rows to Optimised, refresh their readable copies, descriptions, bundled-file counts and dates, and add a "saved and live" Changelog entry with the commit reference. If the change retired a value (a colour, a function, a phrase or a file path), add a row for it to the Retired values page and run the stale-value script once by hand to check the row finds what it should and nothing else. If Andrew does not save in this session, the next weekly run confirms it.
   - **Same-day backup.** This applies to any session that delivers a skill change Andrew then saves (a fix card from Portfolio mode, a hand-off fix, a new skill), not only Review mode: back the changed skill folders up to the vault the same day, with a commit message naming the skills and versions. If the Register cannot be updated in that session, back up anyway; the weekly run refreshes the Register.

## Mode: Portfolio

1. Build the hand-off map from the live skills: for every `SKILL.md`, list the skills it names, ignoring the Skill record block and version-history lines (nearly every skill names skill-optimiser there, which is not a hand-off). Use the reference scan script and the integration checks script below, then confirm each candidate by reading the line. Group skills by working area and report the links between areas and the most-named skills, since a change to those ripples furthest.
2. Report the five integration checks (below), each with its count and the findings that matter most. Then report four lists:
   - broken references: names that do not exist;
   - one-way hand-offs that should be mutual;
   - overlaps: pairs whose descriptions compete for the same requests, including plugin and built-in skills;
   - gap candidates, each with its evidence and a suggested skill name and purpose.
3. Rank gap candidates by how often the work recurs and the cost of not having the skill. Create a 💡 Idea task in the Master Task Database only for gaps Andrew approves.
4. Close with one fix list ranked by risk (how likely the weakness is to bite, times what it costs when it does), with the skills affected and the fix. Fixes go to Andrew as Review-mode proposals, at most three cards at a time.

### The five integration checks

The test of whether the skills work as one system rather than as separate tools (agreed with Andrew, 19 December 2026):

1. **Everything named exists.** Every skill and file a skill names is there. A file borrowed from another skill's folder is written as owner skill plus path (`sms-course-designer` `references/production-bible.md`), so a rename is caught.
2. **Each rule lives in one place.** Shared values (Notion IDs, booking links, voice, frameworks, content pillars, brand tokens) have one owning skill; others point to it. Copies kept in code or checklists are guarded by the Retired values page. Notion IDs are the exception (Andrew, 19 Dec 2026): skills keep the IDs they use, and every Notion ID a skill holds is on gps-ai-filing-system's master list with that skill named in its row.
3. **Hand-offs work both ways.** If skill A sends work to skill B, B says what it receives from A. Shared-services skills (brand QA, contact standards, style systems, verifier, Gauntlet, filing, changelog, voice) are exempt: everyone calls them.
4. **It runs everywhere needed, or says where it can't.** A skill that needs the laptop, a browser, code or a connector says so and gives the fallback. Parts it depends on live inside the skill (and so in the GitHub vault), not only on the laptop.
5. **One real job end to end each month.** Andrew picks one live job and it runs through a whole skill chain; any stalled hand-over becomes a Must fix finding. This one needs Andrew, so the weekly run only schedules it.

## Mode: Weekly run (unattended)

This runs from a scheduled task with nobody watching. Work through every step; do not stop at a milestone to report or ask. Never rewrite a skill in this mode, never delete anything in Notion or GitHub, and stop only if a step would be irreversible.

1. **Read the live list** from the manifest (GPS-AI skills only).
2. **Back up to GitHub.** Attach and clone the vault. Copy each live skill folder over its vault folder with `cp -a`, so it mirrors the current files exactly. A vault folder whose skill is no longer live moves into `_retired/` with `git mv` (history follows it), only when its Register row is Retired or Removed; never delete a folder. Rewrite `INDEX.md`: a table of every live GPS-AI skill (name, Version from its Skill record or "none", last changed from the manifest `updatedAt`), sorted by name, with a line saying when it was written and that the Skills Register holds areas and status. No monthly tags (Andrew, 19 Dec 2026: the dated weekly commits are the restore points; add a one-off tag only before a big, risky change). Run `git status --porcelain` to get the changed, new and missing skills. Commit with the message `Weekly backup YYYY-MM-DD: N changed, N new` and push. If the push fails, retry once; then record Backup failed and continue with the Notion steps.
3. **Update the Register** for each changed or new skill only:
   - Changed: refresh the readable copy (row body format above). Refresh Description, Source updated, Last backed up, Bundled files, and Version from the skill's Skill record block if it has one.
   - New: create a row the same way unless one already exists (skills-changelog may have made it, in which case refresh it), with Area best-guessed, Review status Not reviewed, and Flags New plus Not optimised for 5.5.
   - Missing from the live list: set Review status Removed (or leave Retired if it already is). Never delete the row.
   - Pending save rows whose skill changed after Last reviewed: set Optimised and clear the flag.
4. **Health check.** Run the reference scan and confirm each candidate before flagging Broken reference. Flag Pending save over 14 days where it applies. Count rows with no Optimised for value as awaiting optimisation.
   - **Integration checks 1 to 4.** Run the integration checks script below. Compare its output with last week's Changelog entry and look only at what is new. Confirm each new item by reading the line: a missing file is Broken reference; a new one-way hand-off, a Notion ID not on gps-ai-filing-system's master list (or held by a skill its row does not name), a new copy of a shared value, or a new dependency on a place outside the skill with no stated fallback is Integration. Clear the Integration flag from rows that no longer have an item. Files in website or AWP repositories, and paths a skill clearly marks as in Andrew's workspace, are not missing.
   - **Check 5.** On the first Sunday of the month, add the monthly chain-test task in step 7.
5. **Stale-value check.** Fetch the Retired values page, save its text to a file with real line breaks (not the escaped fetch result), and run the stale-value script below on the synced skills folder; it reads only. Add the Stale value flag to the Register row of each skill with a Stale match, and clear it from rows that no longer have one. Check by eye matches are listed in the Changelog, not flagged. If the page cannot be fetched or the script finds no list table, skip this step and say so in the Changelog entry and the final message.
6. **Changelog.** Add one entry at the top of the Skills Changelog, in the `skills-changelog` format: what was backed up, added, changed and removed, the commit reference, the flag counts, and a "Stale values" line (Stale matches by skill with file and line; Check by eye matches the same way; any WARNING lines the script printed about rows on the page; or "none"). If nothing changed and nothing is stale, write a one-line entry saying so.
7. **Planner tasks** in the Master Task Database, linked to the Skills Library project, with Source Claude chat, Category Build, Status Not Started and Due Date the coming Monday:
   - One summary task, titled `Skills weekly review YYYY-MM-DD: N changed, N new, N broken, N awaiting optimisation`, with Priority 🟢 Low (🟡 Medium if anything is broken or new), Bucket ⏭️ Next, Time Estimate 15, and the Register linked in Notes. If last week's summary task is still Not Started, update it with this week's title, notes and date instead of adding another.
   - One task per broken skill or failed backup, titled `Fix skill: <name> - <problem>`, with Priority 🔴 High and Bucket 🔥 Now. Skip it if an open task with the same title already exists.
   - If the integration checks found anything new, one task titled `Integration checks YYYY-MM-DD: N new items`, with Priority 🟡 Medium, Bucket ⏭️ Next, Time Estimate 30, and the items listed in Notes. If last week's is still Not Started, update it instead of adding another.
   - On the first Sunday of the month, one task titled `Monthly skill chain test YYYY-MM`, with Priority 🟡 Medium, Bucket ⏭️ Next, Time Estimate 45, and in Notes a suggested chain (rotate through areas, for example meeting-intelligence, gps-ai-diagnostic-analyser, proposal-generator, gps-ai-brand-qa) and the line: "Pick one real job, run it through the chain, and note where a hand-over stalled. Results go in the Skills Changelog."
   - If the stale-value check found anything, one task titled `Clear stale values YYYY-MM-DD: N stale matches, N to check`, with Priority 🟡 Medium, Bucket ⏭️ Next, Time Estimate 30, and the matches listed in Notes. Notes end: "For a Check by eye match that is fine, add its file to that row's Also allowed in on the Retired values page, so it stops coming back." If last week's is still Not Started, update it instead of adding another.
8. **Finish** with a short message: what was backed up, what changed, how many new integration items, stale and check-by-eye matches were found, and what needs Andrew.

If Notion is unreachable, still do the GitHub backup, then report the failure in the final message. If GitHub is unreachable, do the Notion steps and raise the Backup failed task.

### Reference scan script

Lists likely skill references that do not match a live skill. Its output is candidates only: confirm each one before reporting it.

```python
import glob, json, os, re, sys
M = sys.argv[1]  # synced skills folder
own = {s['name'] for s in json.load(open(os.path.join(M, 'manifest.json')))['skills']}
# Built-in and plugin skills installed elsewhere also count as valid targets
live = own | {os.path.basename(d.rstrip('/')).split(':')[-1] for d in glob.glob('/mnt/skills/*/*/')} \
    | {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.expanduser('~/.claude/plugins/**/SKILL.md'), recursive=True)}
quoted = re.compile(r'`([a-z0-9]+(?:-[a-z0-9]+)+)`')
# Unquoted names are only checked when they end like a skill name, to keep noise down
bare = re.compile(r'(?<![\w/.`-])([a-z][a-z0-9]*(?:-[a-z0-9]+)*-(?:builder|engine|designer|generator|'
                  r'analyser|analyzer|checker|mastery|writer|optimizer|optimiser|specialist|producer))(?![\w/.`-])')
cue = re.compile(r'skill|integrat|hand.?off|route|chain|upstream|downstream|use ', re.I)
for n in sorted(own):
    p = os.path.join(M, n, 'SKILL.md')
    if not os.path.exists(p):
        continue
    for i, line in enumerate(open(p, encoding='utf-8'), 1):
        if not cue.search(line):
            continue
        for t in set(quoted.findall(line)) | set(bare.findall(line)):
            if t not in live and t != n:
                print(f'{n}:{i}: {t} | {line.strip()[:120]}')
```

### Integration checks script

Checks 1 to 4 of the five integration checks. Its output is candidates only: confirm each one before reporting or flagging it. Run `python3 -I integration_checks.py <synced skills folder>`. Tested on 19 December 2026 against all 123 GPS-AI skills.

```python
#!/usr/bin/env python3
"""Integration checks for GPS-AI skills (skill-optimiser: Portfolio mode and weekly run).

Usage: python3 -I integration_checks.py <synced skills folder>
Reads only. Prints candidates for checks 1-4; confirm each by reading the line before reporting it.
"""
import glob, json, os, re, sys
from collections import defaultdict

M = sys.argv[1]
man = json.load(open(os.path.join(M, "manifest.json")))["skills"]
own = sorted(s["name"] for s in man if s.get("source") == "plugin")
names = {s["name"] for s in man} | {os.path.basename(os.path.dirname(p)) for p in
         glob.glob(os.path.expanduser("~/.claude/plugins/**/SKILL.md"), recursive=True)}
SERVICE = {"gps-ai-brand-qa", "gps-ai-contact-and-cta-standards", "gps-ai-document-style-system",
           "gps-ai-html-design-system", "gps-ai-content-verifier", "gps-ai-gauntlet", "gps-ai-filing-system",
           "skill-optimiser", "skills-changelog", "andrew-voice", "citation-currency-checker",
           "gps-ai-parallel-work-and-handovers", "module-asset-naming-linter"}
NAME = re.compile(r"(?<![\w/.-])([a-z][a-z0-9]*(?:-[a-z0-9]+)+)(?![\w-])")
PATH = re.compile(r"(?<![\w.-])((?:[a-z0-9-]+/)?(?:references|scripts|assets|templates|examples)/[\w./-]*\w\.\w{1,6})")
HAND = re.compile(r"hand(s|ed)?[ -]?(off|over|to)|feeds?|receives?|upstream|downstream|routes|then (run|use|call)", re.I)
OUTSIDE = re.compile(r"Documents\\|C:\\|OneDrive|/mnt/user-data|/mnt/skills/user/[a-z]")
NOTION_ID = re.compile(r"(?<![0-9a-f])[0-9a-f]{8}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{12}(?![0-9a-f])")
NEEDS = re.compile(r"Claude in Chrome|built-in browser|computer use|\bnpm\b|python3? |\bgit (push|clone)|Documents\\|Remote Control")
FALLBACK = re.compile(r"not available|unavailable|can't|cannot|not testable|fallback|only (in|on|from) ", re.I)
HISTORY = re.compile(r"^\s*-\s*v?\d+\.\d+[a-z]? \(\d")

def files(skill):
    for d, _, fs in os.walk(os.path.join(M, skill)):
        for f in sorted(fs):
            p = os.path.join(d, f)
            try:
                yield os.path.relpath(p, os.path.join(M, skill)), open(p, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue

text, edges, ids = {}, defaultdict(dict), defaultdict(set)
out = defaultdict(list)
for s in own:
    text[s] = ""
    for rel, t in files(s):
        text[s] += t
        live = t.split("\n## Skill record")[0]
        for n, line in enumerate(live.splitlines(), 1):
            if HISTORY.match(line):
                continue
            where = f"{s}/{rel}:{n}"
            for p in set(PATH.findall(line)):
                head, _, rest = p.partition("/")
                if head == s:
                    p, head = rest, ""
                if head in names:
                    if not os.path.exists(os.path.join(M, head, rest)):
                        out["1 missing"].append(f"{where} {p} (not in {head})")
                elif not (os.path.exists(os.path.join(M, s, p)) or
                          os.path.exists(os.path.join(M, s, os.path.dirname(rel), p))):
                    owner = [o for o in sorted(names) if os.path.exists(os.path.join(M, o, p))]
                    if owner:
                        out["1 lives in another skill"].append(f"{where} {p} -> {', '.join(owner)}")
                    else:
                        out["1 missing"].append(f"{where} {p}")
            for i in ([] if rel.endswith(".min.js") else NOTION_ID.findall(line)):
                ids[i.replace("-", "")].add(s)
            if OUTSIDE.search(line):
                out["4 kept outside the skill"].append(f"{where} {line.strip()[:110]}")
            if rel == "SKILL.md":
                for b in set(NAME.findall(line)):
                    if b in own and b != s:
                        edges[s].setdefault(b, []).append(line)
# Check 2: every Notion ID a skill holds must be on gps-ai-filing-system's master list, with that skill named in its row.
LIST = {}
fs = text.get("gps-ai-filing-system", "")
if "### Master list of IDs" in fs:
    for row in fs.split("### Master list of IDs", 1)[1].split("\n## ", 1)[0].splitlines():
        cells = row.split("|")
        if len(cells) > 3:
            for i in NOTION_ID.findall(cells[2]):
                LIST[i.replace("-", "")] = set(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+", cells[3]))
else:
    out["2 master list of IDs missing"].append("gps-ai-filing-system has no 'Master list of IDs' section")
for i, users in ids.items():
    users = users - {"gps-ai-filing-system"}
    if not users:
        continue
    if i not in LIST:
        out["2 Notion ID not on the master list"].append(f"{i}: {', '.join(sorted(users))}")
    else:
        extra = users - LIST[i]
        if extra:
            out["2 copy not named on the master list"].append(f"{i}: {', '.join(sorted(extra))}")
for a in own:
    for b, lines in edges[a].items():
        if b not in SERVICE and any(HAND.search(l) for l in lines) and a not in text[b]:
            out["3 one-way hand-off"].append(f"{a} -> {b} ({b} never mentions {a})")
    if NEEDS.search(text[a]) and not FALLBACK.search(text[a]):
        out["4 no stated fallback"].append(f"{a} needs a browser, code or the laptop and says nothing for where it can't run")
for k in sorted(out):
    print(f"\n== Check {k}: {len(out[k])}")
    for x in out[k]:
        print("  " + x)
```

### Stale-value script

Searches every GPS-AI skill for the values on the Retired values page and applies the page's rules (allowed places, history, lines that rule a value out, "only counts near"). Its output is the report: Stale matches need a fix in the next ripple sweep; Check by eye matches need a person to look; WARNING lines name rows on the page it could not read. Save the fetched page text to a file first, then run `python3 -I stale_values.py <synced skills folder> <page text file>`.

```python
#!/usr/bin/env python3
"""Stale-value check for GPS-AI skills (skill-optimiser, weekly run).

Usage: python3 stale_values.py <synced skills folder> <retired-values page text file>

The page text is the Notion "Retired values" page as fetched (its list table).
Prints one line per match that counts, then a summary. Reads only; changes nothing.
"""
import html, json, os, re, sys

RULE_OUT = re.compile(r"\b(retired|resolved|was|replaces?|replaced|never|instead of|(?<!:)not|avoid|fails?|banned)\b|n't\b", re.I)
HISTORY_LINE = re.compile(r"^\s*(?:[-*]\s*v?\d+\.\d+[a-z]?\s*\(|\|\s*v\d+\.\d+|\|\s*\d+\.\d+[a-z]?\s*\|\s*\d{1,2} [A-Za-z]{3,9} \d{4})")
HISTORY_FILE = re.compile(r"changelog|history|harvest", re.I)
HEX = re.compile(r"[0-9A-Fa-f]{6}")
CODE_FILE = re.compile(r"\.(py|js|mjs|cjs|ts|html?|css|sh)$", re.I)
COMMENT = re.compile(r"(^|\s)#\s|(?<!:)//|/\*|<!--")
WINDOW = 5  # most lines above a match that "Only counts near" may look at


def items(cell):
    found = re.findall(r"<code>(.*?)</code>", cell) or re.findall(r"`([^`]+)`", cell)
    return [html.unescape(re.sub(r"\\(.)", r"\1", f)).strip() for f in found if f.strip()]


def read_rows(page_file):
    text = open(page_file, encoding="utf-8").read()
    lines = [l for l in text.splitlines() if l.strip().startswith("|")]
    header = next((l for l in lines if "Search for" in l), None)
    if not header:
        sys.exit("No list table found in the page text (no 'Search for' column).")
    cols = [c.strip() for c in header.strip().strip("|").split("|")]
    def col(name):
        return next(i for i, c in enumerate(cols) if c.lower().startswith(name))
    i_id, i_old, i_find, i_near, i_allow, i_res = (col("#"), col("old value"), col("search for"),
                                                    col("only counts near"), col("also allowed"), col("result"))
    rows, warnings = [], []
    for l in lines:
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if not re.match(r"^\d+[a-z]?$", cells[0] if cells else ""):
            continue
        if len(cells) != len(cols):
            warnings.append(f"WARNING row {cells[0]} skipped: {len(cells)} cells, expected {len(cols)} (a | inside a cell?)")
            continue
        if not items(cells[i_find]):
            warnings.append(f"WARNING row {cells[i_id]} skipped: no search text in code format")
            continue
        rows.append({"id": cells[i_id], "old": re.sub(r"<[^>]+>", "", html.unescape(cells[i_old])),
                     "find": items(cells[i_find]), "near": items(cells[i_near]),
                     "allow": items(cells[i_allow]), "result": cells[i_res]})
    return rows, warnings


def near_window(lines, i):
    """The match line, plus the lines above it back to the start of the same style rule.

    Walks up from the match: stops at a line with "{" (included) or before a line with "}".
    If no "{" is found within WINDOW lines, only the match line counts (prose, one-line rules).
    """
    if "{" in lines[i]:
        return lines[i]
    for j in range(i - 1, max(-1, i - 1 - WINDOW), -1):
        if "}" in lines[j]:
            break
        if "{" in lines[j]:
            k = j  # a selector list may run over several lines ending in commas
            while k > 0 and lines[k - 1].rstrip().endswith(",") and "}" not in lines[k - 1]:
                k -= 1
            return "\n".join(lines[k:i + 1])
    return lines[i]


def norm(text):
    """Ignore spaces after a colon and a leading 0 before a decimal point: opacity:.82 = opacity: 0.82."""
    return re.sub(r"(?<![\d.])0\.(?=\d)", ".", re.sub(r":\s+", ":", text))


def rule_out_part(line, rel):
    """Prose: the whole line. Code: only its comment, so code words such as :not( or 'if not' never hide a match."""
    if not CODE_FILE.search(rel):
        return line
    if line.lstrip().startswith("*"):
        return line
    m = COMMENT.search(line)
    return line[m.start():] if m else ""


def own_skills(folder):
    m = json.load(open(os.path.join(folder, "manifest.json")))
    return sorted(s["name"] for s in m["skills"] if s.get("source") == "plugin")


def text_files(folder, skill):
    root = os.path.join(folder, skill)
    for d, _, fs in os.walk(root):
        for f in sorted(fs):
            p = os.path.join(d, f)
            try:
                yield os.path.relpath(p, folder), open(p, encoding="utf-8").read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue


def main(folder, page_file):
    rows, warnings = read_rows(page_file)
    hits = []
    for skill in own_skills(folder):
        for rel, lines in text_files(folder, skill):
            in_record = False
            history_file = bool(HISTORY_FILE.search(os.path.basename(rel)))
            for n, line in enumerate(lines, 1):
                if line.startswith("## Skill record"):
                    in_record = True
                if in_record or history_file or HISTORY_LINE.match(line):
                    continue
                for r in rows:
                    if any(rel == a or rel.startswith(a.rstrip("/") + "/") for a in r["allow"]):
                        continue
                    matched = [f for f in r["find"]
                               if (norm(f).lower() in norm(line).lower() if HEX.search(f) else norm(f) in norm(line))]
                    if not matched or RULE_OUT.search(rule_out_part(line, rel)):
                        continue
                    if r["near"] and not any(c.lower() in near_window(lines, n - 1).lower() for c in r["near"]):
                        continue
                    hits.append((r["id"], r["result"], skill, f"{rel}:{n}", line.strip()[:140]))
    for w in warnings:
        print(w)
    for h in hits:
        print(" | ".join(h))
    stale = sorted({h[2] for h in hits if h[1].lower() == "stale"})
    eye = sorted({h[2] for h in hits if h[1].lower() != "stale"})
    print(f"\nSUMMARY: {len(rows)} retired values checked ({len(warnings)} rows skipped with a warning); "
          f"{sum(h[1].lower() == 'stale' for h in hits)} stale matches in {len(stale)} skills; "
          f"{sum(h[1].lower() != 'stale' for h in hits)} check-by-eye matches in {len(eye)} skills")
    print("STALE SKILLS: " + (", ".join(stale) or "none"))
    print("CHECK BY EYE SKILLS: " + (", ".join(eye) or "none"))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
```

## House rules

- Outputs a skill produces for clients follow GPS-AI standards: British English, odd-numbered frameworks (3, 5 or 7), none of the banned words listed in `gps-ai-brand-qa`, signature phrases used exactly, and `gps-ai-brand-qa` before delivery.
- A skill's own internal structure follows what is genuinely MECE: four modes is fine if four is the honest number.
- British English throughout every skill. Hyphens, not em or en dashes, in skill text.

## Skill record block

Every reviewed skill ends with this block, kept to the last three changes, with the same version and date as its Register row:

```
## Skill record
- Version: 2.0 (14 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for full multi-phase runs
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > <skill-name>
- Recent changes (last 3):
  - 2.0 (14 Oct 2026): <what changed>
  - 1.3 (2 Jul 2026): <what changed>
  - 1.2 (18 May 2026): <what changed>
```

## Skill record
- Version: 1.8 (21 December 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for Portfolio mode and reviews of four or more skills
- Reviewed with: skill-optimiser v1.5 Portfolio review, 19 Dec 2026
- Full history: Notion > Skills Register > skill-optimiser
- Recent changes (last 3):
  - 1.8 (21 Dec 2026): integration check 2 now flags any Notion ID not on gps-ai-filing-system's master list, or held by a skill its row does not name (Andrew chose keep in place, list and guard); monthly restore-point tag dropped (Andrew), dated weekly commits are the restore points; banned-word list on the client-outputs line replaced by a pointer to gps-ai-brand-qa; minified library files skipped by the ID check
  - 1.7 (19 Dec 2026): vault tidy-up agreed with Andrew: same-day backup by any session whose skill change is saved; retired skill folders move to `_retired/`; weekly `INDEX.md`; monthly restore-point tag; Check 5 now points at step 7 (planner tasks)
  - 1.6 (19 Dec 2026): the five integration checks (named things exist, one home per rule, two-way hand-offs, runs everywhere or says where it can't, monthly end-to-end chain test) added to Portfolio mode and the weekly run, with a tested integration checks script, an Integration flag and two planner tasks; hand-off map ignores Skill record lines; reference scan also reads the Claude Code plugins folder