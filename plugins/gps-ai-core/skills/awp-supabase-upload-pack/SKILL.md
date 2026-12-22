---
name: "awp-supabase-upload-pack"
description: "Loads or refreshes the AI Workforce Planner's reference data and scored library in Supabase through the dashboard: regenerates the upload pack, rehearses it on a scratch database, delivers only the changed files to 04_build, and gives the AWP-specific order, expected results and error recovery for each SQL file and CSV import. Use when Andrew says \"load the scores into Supabase\", \"refresh the database\", \"upload pack\", \"new synonyms confirmed\", \"load the new library version\" or \"run a new data or function-only migration\". Not for deploying app code or AWP go-live checks (use awp-netlify-supabase-deploy), the one-step-at-a-time walk-through method itself (use founder-guided-golive) or re-scoring (use awp-scoring-library)."
---

# AWP Supabase upload pack

Check first whether this workspace can reach the production database (`peclakfcjuhgaisovnso`, Sydney, Pro). In October 2026 it could not (the network policy blocked database ports and `*.supabase.co` / `api.supabase.com`, and Andrew's device shell had no network), so Andrew loads everything through the Supabase dashboard. This skill makes that reliable. The picture for Andrew: migrations build the drawers and fit the locks; the pack files the folders.

## Migrations

Migrations live in `supabase/migrations/` (check the repo if they have moved), numbered in order. On a fresh project, apply every migration in number order. On a current project, apply only the new ones; the newest Phase status doc says which are already in production. A migration that only adds a function and touches no table - for example `0004_role_matcher.sql` (`match_title()`) and `0005_quick_scan_report.sql` (`quick_scan_role()`) - never touches `10_small_tables.sql`, `90_verify.sql` or the CSVs: it is a migration-only delivery, the simplest case of the reference-data-only refresh below. Each has its test in `supabase/tests/`.

## 1. Regenerate the pack

Only when the O*NET or library reference data itself changed, or synonyms were confirmed; a function-only migration needs no new pack. In the restored repo (awp-repo-restore, including the library data zips, since the score files are not in git):
```
python3 scoring/extract_titles.py <release>   # only if titles.jsonl is missing (needs the two title xlsx files staged into data/onet/<release>/)
rm -rf data/supabase_pack && python3 scoring/export_supabase_pack.py
```
Output in `data/supabase_pack/onet<release>_lib<version>/`: `README.md`, `10_small_tables.sql`, `20_onet_tasks.csv`, `30_onet_titles.csv`, `40_task_scores_part1..N.csv` (split under 18 MB), `90_verify.sql` (14 checks as of the role matcher build, including a `title_synonyms (confirmed)` count; the file is the authority), `99_set_current.sql`.

Rules baked into the exporter, keep them:
- Every SQL string literal is dollar-quoted (`$awp$...$awp$`), because the SQL editor once mangled an apostrophe and produced `relation "another" does not exist`.
- `still_disputed` comes from `needs_review`, not `review_reasons`.
- O*NET rows are upserted, never deleted.
- Band, level and savings live only in `exposure_levels`.
- `title_synonyms` is loaded from `scoring/load_supabase.py`'s `confirmed_synonyms()`: only rows Andrew has marked `status=confirmed` in `data/synonyms/title_synonyms_au_PROPOSED.csv` ever reach the pack or production.

## 2. Rehearse before Andrew touches anything

Use the scratch Postgres recipe in awp-repo-restore's local verification kit (one recipe for AWP). Load into it:
- The migrations being delivered, in order. For the role matcher or a scoring query, migration 0001 plus the function migrations is enough: 0001 holds the reference and library tables that `load_supabase.py`, `match_title()` and `quick_scan_role()` need. That is a smaller subset of awp-repo-restore's full load order; add the local auth stub and the tenancy migrations when the change touches tenancy or RLS.
- The pack: `\i` for the SQL files and `\copy <table> from '<csv>' with (format csv, header true)` for the CSVs, or more simply `python3 scoring/load_supabase.py --dsn <local dsn> --set-current`, which does the equivalent and marks the library version current (without `--set-current` no version is current and anything that defaults to "the current version" finds nothing).

What must pass: `90_verify.sql` shows every `ok` true; re-running `10_small_tables.sql` changes nothing (idempotence); `supabase/tests/rls_isolation.sql` passes on a fresh scratch database when migrations changed (it needs the local auth stub and the tenancy migrations loaded, as in awp-repo-restore's kit). Never run `rls_isolation.sql` on production: it inserts fixtures.

## 3. Deliver

Copy each file to `/mnt/user-data/outputs/` first (pack files under `supabase_pack/`), then send every file to its real home with `device_commit_files` (pack files to `04_build\supabase_pack\`, migrations to `04_build\supabase_migrations\`), following awp-repo-restore's delivery rule: a file only sent into the chat never reaches 04_build. The per-file limit is 20 MB; the exporter's split keeps every file under it. If a migration ships together with an app code change, the migration-and-deploy order check is in awp-netlify-supabase-deploy.

- **Full pack** (new O*NET release or new library version, so the task, title and score CSVs changed): every pack file.
- **Reference-data-only refresh** (a new migration or a synonym confirmation, with O*NET and library data unchanged - the usual case): only `10_small_tables.sql` and `90_verify.sql` change, plus any new migration file. Do not resend a pack of about 50 MB for a few hundred bytes of SQL. A function-only migration is just that one file.

Say plainly in the delivery message which files changed and that the rest are unchanged, so Andrew knows he does not need to redo the CSV imports.

## 4. Loading through the dashboard

Walk Andrew through it with founder-guided-golive's method (one step per message, exact clicks, what he should see). The AWP specifics:

- SQL editor: `https://supabase.com/dashboard/project/peclakfcjuhgaisovnso/sql/new`. Table editor: `.../editor`. For each SQL file: a new query, paste the whole file, Run; expect "Success. No rows returned".
- Two harmless pop-ups: "creates tables without enabling Row Level Security" - click **Run and enable RLS**; "includes destructive operations" (the pack's delete-before-refill lines) - click **Run query**.
- Order on a fresh project: every migration in number order; `10_small_tables.sql`; CSV imports via Table Editor > table > Insert > Import data from CSV for `onet_tasks` (9 columns), `onet_titles` (4) and `task_scores` (17, every part into the same table); `90_verify.sql` (every `ok` true; if any is false, stop and diagnose); `99_set_current.sql` (expect the library version and `true`).
- A later refresh: only the new migration and/or `10_small_tables.sql` + `90_verify.sql`. Skip the CSV imports when task, title and score data are unchanged. Re-run `99_set_current.sql` only when the library version changes.

Record the outcome in the Phase status doc and the Project.

## If an error appears

Ask for the exact message. Nothing partial is saved from `10_small_tables.sql` (it runs inside begin/commit). A CSV import that fails part-way: filter the table on the release or library version, delete those rows, import again. Do not tell Andrew to retry blindly.

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a full pack after a new O*NET release
- Reviewed with: skill-optimiser v1.1 (Batch 15)
- Full history: Notion > Skills Register > awp-supabase-upload-pack
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): frozen migration list replaced by "every migration in number order; status doc says what is live"; one scratch-database recipe (awp-repo-restore); walk-through method from founder-guided-golive; delivery via device_commit_files; triggers and not-for lines added
  - 1.0 (Sep 2026): created during the AWP build