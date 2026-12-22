---
name: "skills-changelog"
description: "Reads and adds to the GPS-AI Skills Changelog in Notion and owns its entry format. Use when Andrew asks what skills he added, changed or removed, what's new in his skills or how many he has, or says \"update the changelog\" or \"log this skill update\", including for a new skill made with skill-creator or a skill he edited himself. Not for the weekly backup or for reviewing or rewriting a skill (use skill-optimiser)."
---

# Skills Changelog

Answers "what has changed in my skills?" and records changes that happened outside `skill-optimiser`. It is the reader and the logbook keeper, not a second change detector: `skill-optimiser`'s Sunday weekly run compares the live skills against the GitHub vault and writes the authoritative entry each week, and its Review mode logs every rewrite it makes. Running a separate comparison here would log the same changes twice.

## Where things live

| What | Where |
|---|---|
| Skills Changelog (append-only, newest entry at the top) | Notion page `3ec77be1-21fe-8123-879e-c12f2e175f07` (Co-Work Hub › Reference Library) |
| Skills Register (one row per skill: version, area, review status, readable copy) | Notion data source `collection://e302f549-6947-491b-85ec-6beeb7a1fb0a`, title column "Skill name" |
| Live skill list | Synced skills folder: `ls -d ~/.claude/skills/synced/*/`, then `manifest.json` (`name`, `description`, `source`, `updatedAt`). `source: plugin` is GPS-AI's own; `anthropic` and `anthropic-example` are Anthropic's standard skills. `updatedAt` is when a skill last changed, never when it was added. |
| Skills Baseline (child page of the Changelog) | Frozen on 9 October 2026 and no longer updated; kept as history. The Register and the vault now do its job. |

## Modes

### 1. Read (default)
Triggered by "what's new in my skills?", "what changed since …?", "what did I add last month?".
1. Fetch the Changelog and summarise the entries in the period asked (default: since the newest entry Andrew is likely to have seen, or the last 7 days). Name skills, versions and what changed, in plain English.
2. If the question is about one skill, also read its Register row.
3. Check whether the live list has moved without being logged: any GPS-AI skill whose `updatedAt` is later than its Register row's Source updated date and that no Changelog entry already covers (a skill logged as "pending save" by `skill-optimiser` counts as covered), or any name missing from the Register. Report these as "changed, not yet logged" and offer to log them (Mode 3).
4. If the newest weekly-run entry is more than 7 days old, say so and offer to run `skill-optimiser`'s weekly run.

### 2. Status
Triggered by "how many skills do I have?", "list my skills", "show me my skills".
Read the Register: totals for GPS-AI's own skills, grouped by Area, with counts by Review status (Optimised, Not reviewed, Retired and so on). Mention Anthropic's standard skills in one line from the manifest.

### 3. Log
Triggered by "log that I updated X", "add a note to the changelog", "update the changelog", or a hand-off from another skill (`gps-ai-app-prd-builder` or `onet-data-refresh` recording a change).
Use this for changes made outside `skill-optimiser`: a new skill built with `skill-creator`, a skill Andrew edited or uploaded himself, a skill he removed.
1. Check the Changelog first. If `skill-optimiser` has already logged the change, say so and stop.
2. Read the skill's current `SKILL.md` (and its manifest entry) so the description of the change is accurate.
3. Write one entry at the top of the Changelog, just under the intro paragraph and its divider, in the format below.
4. Keep the Register in step:
   - New skill: create a row with Review status Not reviewed, Flags New and Not optimised for 5.5, Area best-guessed, Description and Version from the skill, and the readable copy as the row body (a gray callout saying it is a readable copy, then the full `SKILL.md` in one ```markdown code block, with any inner line starting ``` changed to start ~~~).
   - Changed skill: refresh Description, Version, Source updated and the readable copy. Leave Review status alone unless the change undid an optimisation; then flag Not optimised for 5.5.
   - Removed skill: set Review status Removed (Retired if Andrew retired it on purpose). Never delete the row.
5. Show the new entry in the chat as well.

## Entry format

This is the one format for every entry, whoever writes it (`skill-optimiser` uses it too). Leave out any section that has nothing in it.

```markdown
## YYYY-MM-DD - <short summary, e.g. "1 skill added, 2 updated" or "Batch 5 saved and live">

### Decisions
- what Andrew decided, and why if he said

### Added
- `skill-name` **vX.Y** - one-line description in plain English

### Updated
- `skill-name` **vX.Y** - what changed (add "(pending save)" until the change is live)

### Removed or retired
- `skill-name` - reason if known

### Backup
- GitHub vault commit `abc1234`; Register rows updated

### Flags and follow-ups
- broken references, pending saves over 14 days, work left for a later batch
```

Group long lists by area (for example AI Workforce Planner; App building and go-live; Brand, quality and operations; Content, marketing and sales; Video and webinars; Courses and training; Strategy and thinking). List Anthropic's standard skills in one line, separately.

## Rules

1. **Append-only.** Never edit or delete an earlier entry. A correction is a new entry that says what it corrects.
2. **Write to Notion directly** with the Notion tools (fetch the page, then insert). Do not ask Andrew to save files.
3. **If Notion is not connected**, say so in one line, show the entry in the chat, and add it to Notion in the next session that has Notion.
4. Plain English, British English, hyphens rather than em or en dashes, one line per skill.

## Skill record
- Version: 2.1 (11 October 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > skills-changelog
- Recent changes (last 3):
  - 2.1 (11 Oct 2026): ai-role-analyst-maintainer removed from the Log hand-off list (retired, Batch 15)
  - 2.0 (9 Oct 2026): becomes a reader and logbook keeper; its own diff and Reset Baseline mode retired (skill-optimiser's weekly run is the authoritative record); Baseline page frozen; Status reads the Register; Log keeps the Register in step; owns the single entry format; frozen references/CHANGELOG.md and baseline.txt removed
  - 1.1 (1 Oct 2026): changelog and baseline moved to Notion; live list read from the synced skills folder's manifest.json