---
name: onet-data-refresh
description: "Checks a new O*NET release for the AI Workforce Planner: confirms Andrew has downloaded it, diffs it against the release the scoring library was built on, saves the change report, judges whether the library needs re-scoring, hands the re-score to awp-scoring-library and keeps the refresh history. Use when Andrew says \"new O*NET release\", \"O*NET 31.1\", \"O*NET 32.0\", \"quarterly data check\", \"is O*NET current\" or \"what changed in O*NET\", or when a release month arrives (February, May, August, November). Not for re-scoring the library (use awp-scoring-library) or loading data into Supabase (use awp-supabase-upload-pack)."
---

# O*NET Data Refresh (AI Workforce Planner)

The AI Workforce Planner's scoring library is built on one O*NET release (library v1.0 on O*NET 31.0: 18,838 statements, 17,727 in the working set). This skill finds out what a newer release changes and starts the right follow-up. The release the current library uses is `onet_release` in `scoring/config.json` in the restored repo (awp-repo-restore); check it rather than assuming 31.0.

## Facts that shape the work

- O*NET publishes quarterly: February, May, August, November (the archive page at onetcenter.org/db_releases.html is authoritative). The substantive task-data updates usually come in the August cycle. The next release is expected in November 2026.
- The download is always a human step: this workspace and the device shell cannot reach onetcenter.org. Ask Andrew (or his VA) to download the Excel release and unzip it.
- Andrew keeps one subfolder per release, ZIP never renamed: `AI Future Roles 6.2\O-NET <ver>\` (31.0 is in `O-NET 31.0\db_31_0_excel`). In the repo, `data/onet/<release>/` holds the Excel files but is git-ignored, so stage them from his folder when needed.

## Workflow

**1. CHECK** (default when a new release exists)
1. Confirm the new release folder exists. If not, stop and ask Andrew to download it.
2. Run the diff against the release the library uses: `python3 scripts/onet_refresh_check.py <current-release-folder> <new-release-folder>` (needs `openpyxl`; `scripts/onet_data.py` must sit beside it, since it loads the files by their official names). It reads Occupation Data, Task Statements, Task Ratings and Job Zones from each folder, so stage at least those four files of each release if running in this workspace.
3. Save the printed report as `MINI-SAAS DEVELOPMENT\03_data\onet_<ver>_change_report` with `device_commit_files` (as for 31.0).
4. Report to Andrew in plain words: occupations added, removed or retitled; tasks added, removed or reworded; IM rating changes and IM>=3.0 threshold flips (tasks entering or leaving the working set); Job Zone changes; and your verdict.

**2. Verdict.** The script's last line says "Library update needed" or "No scored tasks affected". Read the counts behind it:
- A new library version is needed when tasks are added (score them), reworded (re-score them), removed (drop them) or cross the IM>=3.0 threshold (the working set changes; tie-break or review any task entering it that is not yet settled).
- IM rating changes that do not cross 3.0, and Job Zone changes: record them in the change report; no re-score.
- The script lists only the first 25 affected occupations; the counts are complete.
- Nothing scored is affected: tell Andrew the library does not need re-scoring, record the result in the history, and ask him whether he wants the new release adopted anyway.
- Retitled occupations or a restructured Job Titles file (as in 31.0) also need the matcher's synonym layer reviewed; new synonyms reach production only once Andrew confirms them (awp-supabase-upload-pack).

**3. Hand over the re-score** to awp-scoring-library's NEW O*NET RELEASE mode, passing the release folder and the change report. That mode extracts the release, confirms the counts match the change report, bumps the config, runs a change-only or full re-score with reviewed decisions carried forward, tie-breaks, gets Andrew's sign-off through awp-score-review and versions the library. Loading follows with awp-supabase-upload-pack.

**4. HISTORY.** Append one row per cycle to `references/refresh_history.md`: date, release, verdict, flips, action taken (including the library version produced). It is a bundled file, so the change reaches the live skill through skill-optimiser's zip route.

## Verification gate

The new release goes live only when all of these hold; any failure stops the cycle and the current library stays live:
1. The release folder is complete: the four files the diff reads, Job Titles (or its successor, for the matcher) and whatever the extract script in `scoring/` reads (check it).
2. The diff ran and the change report is saved in `03_data`.
3. Extracted counts equal the change report (awp-scoring-library).
4. `python3 -m pytest -q` passes in the repo.
5. After loading, `90_verify.sql` shows every check ok (awp-supabase-upload-pack).
6. Every report cites the library version and the O*NET release it was scored on; the citation follows the data on the day it goes live.

## Hard rules

- Never rename release files: `scripts/onet_data.py` maps them by name (`FILE_MAP`). When O*NET renames or restructures a file (30.3 did for Job Titles, Software Skills and Essential/Transferable Skills; 31.0 restructured Job Titles), extend the map and the matcher's synonym layer instead.
- If O*NET changes its content model (watch the release notes), treat it as a design review with Andrew, not a routine refresh.

## Related

awp-scoring-library (re-score), awp-score-review (Andrew's sign-off), awp-supabase-upload-pack (loading), awp-repo-restore (repo and delivery to 04_build), skills-changelog (log changes to this skill). The Notion SOP GPS-AI_ONET_Rebuild_Verification_SOP was written for the retired Role Analyst; reissue it for AWP with sop-generator only if Andrew wants one.

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 when a release restructures files or the content model
- Reviewed with: skill-optimiser v1.1 (Batch 15)
- Full history: Notion > Skills Register > onet-data-refresh
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): AWP-only; Role Analyst data pack, 4-pass gate, citation-line and version-control steps removed with role_match.py, extract_role_tasks.py and the data pack manifest; AWP verification gate added; re-score handed to awp-scoring-library; 31.0 recorded in the history
  - 1.0 (Jul 2026): download-diff-replace cycle for the AI Role Analyst data pack
