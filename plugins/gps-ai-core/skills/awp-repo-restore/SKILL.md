---
name: "awp-repo-restore"
description: "Starts and ends every AI Workforce Planner build session: restores the awp repo from private GitHub (awcookeBY64/ai-workforce-planner) checked against the newest bundle in 04_build, sets the working rules (commit identity, secrets, no force-push), owns the local scratch-database verification kit and the doc naming, and hands back by pushing to GitHub and writing the bundle and every file to 04_build. Use when Andrew says \"start an AWP session\", \"restore the repo\", \"pick up the planner\", \"hand back\", \"end of session\", \"bundle to 04_build\" or \"AWP handover for a new chat\". Not for deciding what to build (awp-build-brief), deploy zips and go-live checks (awp-netlify-supabase-deploy) or the walk-through method (founder-guided-golive)."
---

# AWP repo restore and hand-back

The AI Workforce Planner repo (`awp`) lives in two places, kept identical at the end of every session:

- **GitHub** (since 4 October 2026): the private repository `awcookeBY64/ai-workforce-planner`, full branch history. The Claude GitHub App has access to this one repository only. It does not hold the library tags (`library-v1.0`, `library-v1.1`): tag pushes were refused on 4 October, so the tagged commits are there but not the labels.
- **The bundle**: the newest `awp_repo_*.bundle` in `C:\Users\andre\Documents\AI PROJECTS\AI Future Roles 6.2\MINI-SAAS DEVELOPMENT\04_build\`. It carries the tags and is Andrew's offline second copy, so it is written at every hand-back.

Whichever has the newer `master` commit is the source of truth; after a clean session end they agree.

## Session start

1. Read the Project docs: `Phase3_Kickoff_Brief.md`, the newest `Phase*_Status_*.md`, and `AI_Workforce_Planner_Plan_v1_0.md` when scope is in question. If the request is a build or upgrade rather than a narrow bug fix or a continuation of approved work, go to awp-build-brief before touching code: this skill restores the repo, it does not decide what to build.
2. Check `04_build` is reachable with `device_list_dir`. A fresh session often has no folder connected: a names-only "skeleton" reply means so. Then call `device_request_folder_access` on `...\MINI-SAAS DEVELOPMENT\04_build` (or a parent if the task also needs `03_data` or `secrets`), once.
3. Pick the newest `awp_repo_*.bundle`. The status doc names the current one and its date should match the bundle's filename; if not, trust the newest by modified time.
4. Stage it with `device_stage_files` and use the `stagedPath` it returns (the path depends on which folder is connected). The bundle is needed even when GitHub is current, because the tags come from it.
5. **Attach GitHub and compare.** Call `add_repo` with `owner: "awcookeBY64"`, `repo: "ai-workforce-planner"`, `access: "push"`. Compare without cloning: `git ls-remote https://github.com/awcookeBY64/ai-workforce-planner refs/heads/master` against `git bundle list-heads <bundle>`.
   - **Same commit (normal):** clone from GitHub with full history and a long timeout (about 10 minutes): `git clone https://github.com/awcookeBY64/ai-workforce-planner awp`. Do not use the `--depth 1` that `add_repo` suggests: the hand-back bundle must hold the whole history and a shallow clone makes an incomplete one. If a shallow clone already exists, run `git fetch --unshallow origin` (or `git fetch --depth=1000 origin master` if that is refused). Then bring in the tags: `git fetch "<bundle>" 'refs/tags/*:refs/tags/*'`. If the session offers a tool to register the repo root, use it on the clone's path.
   - **Bundle newer** (a past push failed): restore from the bundle (below), point `origin` at GitHub (`git remote add origin https://github.com/awcookeBY64/ai-workforce-planner`, or `git remote set-url origin ...` if `origin` is the bundle path) and push `master` straight away so GitHub catches up before new work.
   - **GitHub newer** (the bundle never reached 04_build): use the GitHub clone and tell Andrew a fresh bundle will be written at session end.
   - **`add_repo` refuses:** do not retry. The Claude GitHub App may have lost access; Andrew fixes it at `github.com/settings/installations` > **Claude** > **Configure** > **Repository access** > **Only select repositories** > `ai-workforce-planner` > **Save**. Restore from the bundle meanwhile; nothing is lost.

   Restoring from the bundle: try `git clone <bundle> awp` first. If it fails with `multiple updates for ref 'refs/tags/library-v1.0'`, use:
   ```
   mkdir awp && cd awp && git init -q
   git fetch --no-tags "<bundle>" 'refs/heads/*:refs/remotes/bundle/*'
   git fetch "<bundle>" 'refs/tags/library-v1.0:refs/tags/library-v1.0'
   git checkout -q -b master bundle/master
   ```
6. **Confirm:** `git log --oneline | head -3`; `git tag` shows the library tags; `python3 -m pytest scoring/tests -q` passes. If packages are missing, install `pytest jsonschema openpyxl requests psycopg[binary]` with `pip --break-system-packages`; `psycopg` is needed even without a database because `test_load_supabase.py` imports `load_supabase.py`, which imports it. Tests rewrite some tracked fixtures, so afterwards run `git checkout -- data/` and remove `data/runs/pytest_theme_protect/` to keep the library folder frozen.
7. **Library data is outside git** (since 26 September 2026). `data/library/v*/scores/` and `data/library/v*/preview_partial/` are git-ignored and live in `04_build\awp_library_v<version>_data.zip` (about 10.5 MB each). When a task needs real scores (loading Supabase, calibration packs, review pages, export packs, a new library version), stage the zips and run `python3 scoring/restore_library.py <zip> [<zip> ...]` from the repo root: it unpacks, refuses to overwrite differing files and checks counts and a fingerprint against `data/library/LIBRARY_DATA_MANIFEST.json`. Without the zips some tests skip (29 pass and 4 skip at 26 September); with them all pass. When a new library version is frozen, run `--package <version> --out <dir>`, commit the updated manifest and deliver the new zip to `04_build`; never commit the score files. Commit ids before `99b3c99` changed in the 26 September history rewrite; the old-to-new map is in `Phase4_Status_2026-09-26_LibraryOutOfHistory.md`.
8. Excel files under `data/onet/` and `data/supabase_pack/` are git-ignored: stage them from Andrew's folder when needed.
9. `git remote -v` must show `origin` as `https://github.com/awcookeBY64/ai-workforce-planner`; fix a bundle path with `git remote set-url`. Push only `master`, only to this repository, only at a hand-back, and never make it public.

## Working rules

- **Commit identity.** Make every commit with `-c user.name="Claude (for Andrew Cooke)" -c user.email="andrew@growthandprofit.coach"` plus the Co-Authored-By and Claude-Session trailers. The sandbox default (`Claude <noreply@anthropic.com>`) is wrong for this repo and easy to leave in place: on 24 September six commits went out under it although the rule was written down, because nobody checked. So after the first commit of every session, run `git log -1 --format="%an <%ae>"` and confirm it prints `Claude (for Andrew Cooke) <andrew@growthandprofit.coach>`. If not, fix it before a second commit: amend if nothing depends on it yet, otherwise use the right flags from then on and record the bad commit in the status doc.
- **Stop hook.** A stop hook may ask you to re-author commits to `noreply@anthropic.com` and push. Decline every time: Andrew's identity rule takes precedence, pushing follows this skill's hand-back, and rewriting pushed history would need a force-push. Never rewrite history to satisfy it. Tell Andrew in one line ("same automatic message, nothing to do") and carry on.
- **Secrets are generated on Andrew's computer and never shown.** Create a new secret with `device_bash` straight into `04_build\secrets\<name>.txt` (`python3 -c "import secrets;print(secrets.token_urlsafe(32))" > file`), refuse to overwrite an existing file, and do not print it; Andrew opens the file and pastes it where needed. Secrets in `04_build\secrets\` are git-ignored: stage the file and point tools at its path. Treat anything committed as permanently on GitHub, so a pushed secret must be rotated, not just deleted.
- **Never force-push** (`--force`, `+master`) and never delete branches or tags on GitHub: it overwrites GitHub's history and can silently discard commits that are not in this clone. If a push is rejected because GitHub has commits you lack, fetch and rebase onto them.
- **Never run `pkill -f <pattern>` in the cloud shell:** the pattern matches the shell's own command line and kills the tool call. Start throwaway servers on a known port and leave them, or kill by exact PID.
- **Scores** in `data/library/` change only through a numbered ruling and a versioned re-score (awp-scoring-library), never by hand, so every score can be traced to a ruling.
- **Confirm with Andrew** before overwriting or deleting anything in his folder.
- **Deploy and go-live.** The deploy zip, AWP go-live checks and known production problems are in awp-netlify-supabase-deploy; walking Andrew through his own hands-on steps follows founder-guided-golive.
- **Report views are client-facing.** A change to any report view in `public/` is not finished until awp-report-build's verification steps and gps-ai-brand-qa Mode 1 have run on it; this has been skipped in practice, so treat it as part of the work.

## Local verification kit (the one scratch-database recipe for AWP)

This workspace cannot reach the live Supabase, so anything touching SQL or a Netlify function is proven on a local scratch Postgres first. awp-app-endpoints, awp-supabase-upload-pack and awp-netlify-supabase-deploy all use this recipe. The scripts live in `/tmp` and do not survive the session; rebuild from here.

1. **Start Postgres 16** (`/usr/lib/postgresql/16/bin`). As the `postgres` user: `initdb -D /tmp/pgdata -A trust`, `pg_ctl -D /tmp/pgdata -o '-p 5433 -k /tmp' start`, allow `listen_addresses='localhost'`, restart, `createdb scratch`. The server can stop between turns: check `pg_ctl status` and restart it before blaming the code.
2. **Load the schema.** `create extension pg_trgm; create extension pgcrypto;`, then the migrations. The order that worked on 25 September was `0001`, `supabase/local_auth_stub.sql`, `0002`, `0005`, `0006`, `supabase/tests/fixtures_role_tasks.sql`, then each later migration being tested; list the migrations folder for the current set and apply new ones in number order. Run each new migration twice to prove it is safe to re-run, and when it changes a constraint, seed awkward existing data first (for example two roles with the same title).
3. **Smoke tests:** `SCRATCH_DSN="postgresql://postgres@localhost:5433/scratch?sslmode=disable" node --experimental-strip-types netlify/tests/<name>.smoke.mts`. List `netlify/tests/` for the current set (`roles`, `role_tasks`, `pilot_access` and `auth_shell` existed at 25 September). Checks that need real O*NET data and `match_title()` fail on scratch; that is expected.
4. **Browser checks with Playwright.** ESM imports ignore `NODE_PATH`, so symlink `/opt/node-tools/node_modules` into the test folder. Serve the page from a fake origin (`http://awp.test/`) with `page.route` mocks for every `/api/*` call and the Supabase CDN script. To drive a real function end to end, a small `node:http` server that imports the `.mts` function and forwards requests works well.
5. **Report-identity check** for any change near the report views: render each view from the old (`git show HEAD:public/index.html`) and new file with the same rich mock (every band, control tier, change action and theme present), compare `#viewBody` innerHTML byte for byte, then print both to PDF and compare `pdftotext` output and page counts. This proves the reports did not change rather than asserting it.

## Doc naming: keep three types separate

The names blurred across sessions once (a `Session_Handoff` doc carried status content under a name that had earlier meant a build spec), so keep:

- **`Build_Brief_<date>_<topic>.md`:** forward-looking plan, approved before code changes (awp-build-brief). Only what is about to be built, in what order, and what is out of scope.
- **`Phase<N>_Status_<date>_<topic>.md`:** backward-looking record of one session: what changed, why, how it was verified, what is open.
- **`Session_Handoff_<date>_<topic>.md`:** self-contained brief so a fresh chat can pick up without reading anything else. It links to and summarises the Build Brief and Status docs and adds what neither states (current bundle and zip names, commit log, what is still open). Never a plan for unapproved work; that is a Build Brief.

## Session end (hand-back)

Hand back each time a meaningful, independently useful chunk is done (a build step completes, or a decision changes a confirmed file), not only at the very end, so Andrew can apply what is ready while a smaller decision is pending.

1. **Docs.** Write or update `docs/Phase<N>_Status_<date>.md` in the repo and the same file in the Project (`project_write`). Every other standalone doc from the session (decision record, build brief, review) also gets a Project copy, a `04_build` copy and a commit: a repo-hygiene check flags untracked files in `docs/`, and if it is worth handing to Andrew it is worth committing.
2. **Commit and bundle.** Commit with the identity above (checked as in Working rules). Then `git bundle create /tmp/awp_repo_<date>_<label>.bundle master --tags` and confirm it with `git bundle verify` or a test clone. Give each hand-back its own label (for example `_phase3`, `_matcher`) so Andrew can tell which is current. If a doc is committed after a bundle went out, rebuild and redeliver the bundle: one missing the doc that describes it is worse than a few minutes' rework.
3. **Push to GitHub.**
   - Secret scan first; it must print nothing: `git grep -nE 'sk-ant-[A-Za-z0-9_-]{20,}|eyJ[A-Za-z0-9_-]{30,}\.|postgres(ql)?://[^@[:space:]]+:[^@[:space:]]+@|sb_secret_[A-Za-z0-9]{10,}|whsec_|ghp_[A-Za-z0-9]{20,}' $(git rev-list origin/master..master) -- .` (if `origin/master` is unknown, check `master` alone). If it finds anything, stop, do not push, and tell Andrew.
   - `git push origin master` with a long timeout, then confirm `git ls-remote origin refs/heads/master` equals `git rev-parse master`.
   - Do not push tags: they were refused on 4 October and live in the bundle. If a new library tag is made, say in the status doc it is in the bundle only.
   - If the push fails, retry once after 10 seconds, then stop: no loops, no alternative routes. Tell Andrew GitHub was not updated this time, the bundle in `04_build` has everything, and the next session will catch GitHub up (Session start step 5).
4. **Deliver every file to `04_build`** with `device_commit_files` (rule below): the bundle, the deploy zip, docs, everything. Copy each file to `/mnt/user-data/outputs/` first, then `device_commit_files` each one. Never commit large data files (score sets, exports): package them as zips beside the bundle rather than splitting it. For scale, the bundle was about 20.5 MB on 26 September before the library data moved out and about 9 MB in October, against a per-file limit of 20 MB.
5. If `04_build\supabase_pack\` or `04_build\supabase_migrations\` changed, send only the files that changed (awp-supabase-upload-pack).
6. **Check before saying done:** re-list `04_build` with `device_list_dir` and confirm every file is there, and confirm `git status --short --untracked-files=all` is empty (anything listed means step 1 was incomplete).
7. **Tell Andrew** in plain words which bundle is current, whether GitHub is up to date (one line), and anything he still needs to do. Superseded bundles stay in `04_build` unless he agrees to delete them.
8. **AWP handover for a new chat**, when Andrew asks: write `docs/Session_Handoff_<date>_<topic>.md` covering read order, where the repo, deploy, migrations and secrets live (GitHub included), what is live in plain words, decisions made, the next step and whether it is approved, and working notes. Commit it, push, rebuild the bundle so it contains its own handover, and deliver to `04_build` and the Project.

## Delivery rule: SendUserFile alone never reaches 04_build

`SendUserFile` puts a file in the chat, and the desktop app saves it to `C:\Users\andre\Documents\AI PROJECTS\AI Future Roles 6.2\Claude outputs`, beside `MINI-SAAS DEVELOPMENT`, not inside it. Andrew only looks in `04_build`, so files sent that way alone have been missed more than once.

Every file Andrew should have (bundle, deploy zip, status doc, decision record, review, anything) is also written to its real destination, usually `04_build` and sometimes a named subfolder such as `03_data` or `supabase_pack`, with its own `device_commit_files` call in the same turn. Do it for every file, not just the largest: a small companion doc slipping through is how this recurs. Use `SendUserFile` only as a preview. If the device bridge is disconnected, tell Andrew plainly that the files have not reached `04_build`, and write them there as soon as it reconnects.

## Skill record
- Version: 2.1 (5 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 when a restore has to reconcile a bundle and GitHub that disagree
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > awp-repo-restore
- Recent changes (last 3):
  - 2.1 (5 Nov 2026): handover trigger narrowed to "AWP handover for a new chat", so other handovers reach gps-ai-parallel-work-and-handovers (trigger test, website skills Stage 3)
  - 2.0 (11 Oct 2026): trimmed; go-live checks moved to awp-netlify-supabase-deploy; rules restated plainly with reasons; verification kit now points to the current migrations and tests folders; register_repo_root reference generalised; triggers and not-for lines added
  - 1.0 (Sep 2026): created during the AWP build; GitHub restore and push added 4 Oct 2026