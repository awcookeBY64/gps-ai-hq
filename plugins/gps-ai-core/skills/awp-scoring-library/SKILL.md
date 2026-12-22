---
name: "awp-scoring-library"
description: "Runs or re-runs the AI Workforce Planner scoring library pipeline (O*NET task statements scored E0-E10 on Claude): full runs, a re-score after a new ruling, disputed re-scores, tie-breaks, the re-score for a new O*NET release, cost checks and freezing a new library version. Use when Andrew says \"re-score\", \"scoring run\", \"new ruling\", \"re-score the disputed tasks\", \"library version\", \"freeze the library\", \"how much will a re-score cost\" or \"score the new O*NET release\". Not for reviewing or signing off scores (use awp-score-review), downloading or diffing a new O*NET release (use onet-data-refresh) or loading scores into Supabase (use awp-supabase-upload-pack)."
---

# AWP Scoring Library

The library is the scored asset behind AI Workforce Planner by GPS-AI: every O*NET task statement carries a level E0-E10, level name, band, base savings %, Control Required, Change Action, formative flag, rationale, what AI does, what stays human, evidence flags and the three markers' levels. The first release, library v1.0 (frozen 5 Sep 2026, git tag `library-v1.0`), covers 923 occupations, 18,838 statements and 17,727 in the working set (importance >= 3.0, not suppressed), on O*NET 31.0 and Scoring Matrix v6.0. The current version is recorded in `data/library/LIBRARY_DATA_MANIFEST.json` and the version's `RELEASE.json`; check there rather than assuming v1.0.

## Where everything is

- Andrew's folder: `C:\Users\andre\Documents\AI PROJECTS\AI Future Roles 6.2\MINI-SAAS DEVELOPMENT\04_build\` - repo bundles, the library data zips (`awp_library_v<version>_data.zip`), `library_v1.0\RELEASE_NOTES.md`, `reviews\`, `secrets\` (key file).
- Restore the repo with awp-repo-restore, including the library data zips: score files are git-ignored (since 26 Sep 2026) and live only in those zips, unpacked with `scoring/restore_library.py`. Work in the restored repo (`awp` in the working directory).
- Repo layout: `scoring/` (pipeline.py, prompt_builder.py, rules.py, review_sheet.py, signoff_sample.py, signoff_import.py, evidence_crosscheck.py, consistency_sheet.py, version_library.py, build_review_page.py, config.json, priority_occupations.json, schema/, prompt/ = matrix verbatim, tests/), `data/onet/<release>/`, `data/library/v<ver>/scores/*.json` (one file per occupation), `data/runs/<run>/` (manifest, requests, results), `data/evidence/`, `review_page/`, `docs/`.
- The AWP Claude Project holds the plan, decision record and Phase status docs; the newest Phase status doc says where things stand.

## Non-negotiables

1. Scores change only through a numbered ruling and a versioned re-score, never by hand. Andrew's own decisions go through `apply-review` (override log), nothing else.
2. The API key lives in a file (`secrets/anthropic_key.txt`, staged from `04_build\secrets`), exported as `ANTHROPIC_API_KEY_FILE`. Never paste, print or commit it. The Console workspace `awp-scoring` has a monthly spend limit (USD 150 as of Sep 2026); a "workspace API usage limits" 400 means Andrew must raise it under Manage > Spend limits.
3. Estimate cost before submitting and state it. Measured: USD 0.004 per task for two passes on large runs; USD 0.007 per disputed task for the arbiter; small many-request runs cost about 3x the built-in estimate (per-request cached-prompt overhead). Ask before any submission over USD 25 unless Andrew has pre-approved a figure.
4. Never overwrite a verified occupation file (reconcile refuses unless `--subdir`). Never overwrite files in Andrew's folder without confirming.
5. Models (as configured in `scoring/config.json`, Sep 2026; check the file): passes A and B `claude-sonnet-5` (effort high, adaptive thinking - Sonnet 5 rejects `temperature`), pass C `claude-opus-5`. Do not suggest changing them: a model change changes scores, so it needs a ruling and a versioned re-score. Message Batches API; custom_id must match `^[A-Za-z0-9_-]{1,64}$`; results are JSONL.

## The commands (all `python3 scoring/pipeline.py ...`, run from the repo root with the key env var set)

`build --run NAME (--priority | --all | --occupations CODE... | --disputed)` -> `submit` -> `status` / `wait` -> `fetch` -> `reconcile [--subdir X]` -> `tiebreak-build` -> `submit --run NAME_tb` -> `wait` -> `tiebreak-apply --run NAME` -> `retry-failed` if any request failed -> then `python3 scoring/evidence_crosscheck.py <ver>`, `python3 scoring/signoff_sample.py build`, `python3 scoring/version_library.py --version <ver>`. `mock` runs the flow with fake results (no API). `python3 -m pytest -q` must pass before any submission.

## Modes

**FULL RUN** (new library version or new matrix): `build --run library_full --all`, submit (3 batches of <= 1,000 requests), fetch, reconcile, report queue rate / distribution / cost, tie-break, evidence cross-check, sign-off sample for Andrew (hand to awp-score-review), version. Batches can take up to 24 hours: check progress with a reminder back into this session (`send_later`) or when Andrew re-opens the chat, not a scheduled task (that starts a fresh session without this context). Never cancel and resubmit: it loses the queue position. Expect: queue 15-20% before tie-break, about 3% after, about 0.1% after a rulings re-score; markers agree within one level about 86% of the time.

**RULING -> RE-SCORE** (Andrew's review shows a repeating pattern, usually handed over by awp-score-review): write the ruling into `OUTPUT_RULES` in `scoring/prompt_builder.py` as the next R-number (British English, one paragraph, states the level and the discriminator against neighbouring levels), commit, then `build --run <name> --disputed` (only still-disputed working-set tasks; reconcile merges rows into existing files) or `--occupations` for a named set; tie-break; re-run the evidence cross-check and version. The rulings in force are in that file (R1-R14 plus an R9 clarification as of Sep 2026); read it before adding.

**NEW O*NET RELEASE** (handed over by onet-data-refresh with the new release folder and its change report in `03_data\onet_<ver>_change_report`): copy `scoring/extract_31_0.py` for the new release, extract, confirm the counts match the change report exactly, bump `onet_release` and `library_version` in `config.json`, then either a FULL RUN (about USD 100) or, preferred once built, a change-only run of added and reworded tasks with reviewed decisions carried forward. Tie-break, sign-off with awp-score-review, version, then load with awp-supabase-upload-pack (a full pack).

**COST CHECK**: `build` prints an estimate; for small runs multiply by 3. Total spend so far is summed by `version_library.py` from run manifests.

**VERSION**: `version_library.py` writes `RELEASE.json` and `RELEASE_NOTES.md`; commit, `git tag -a library-vX.Y` (tags travel in the bundle only), package the new library data zip with `scoring/restore_library.py --package <version> --out <dir>` and commit the updated manifest (never the score files). If a build zip is wanted, exclude .git, secrets, node_modules, .netlify, runs/*.jsonl, onet xlsx and __pycache__. Hand back with awp-repo-restore (bundle, GitHub push, every file written to `04_build`) and update the Phase status doc in `docs/` and the Project.

## Known quirks (already handled in code; know them when debugging)

One malformed reply per about 1,000 requests (stray space in a key, invented flag names such as `human_keeper`, a `_duplicate` suffix): the parser normalises keys and drops unknown flags; anything else goes to `retry-failed`. U+FFFD in model text breaks Artifact publishing (build_review_page strips it). Freshly written files can refuse staging for about 20 seconds (hardlink sync). Network from this workspace (Sep-Oct 2026; check first): api.anthropic.com is reachable; `*.netlify.app`, `api.netlify.com`, `huggingface.co` and onetcenter.org are blocked, so Andrew downloads those by hand.

## Reporting to Andrew

Plain business language; milestones only (submitted, batch ended, reconciled with queue rate and cost, tie-break result, versioned). Run the mode asked for at the scope asked; if a cheaper or safer route exists, say so in a line and carry on. Flag ALIGN -> PROVE -> SCALE misalignment. Close a phase with his seven points: what was built, how to run and test it, decisions, how it was verified, what is incomplete or uncertain, the three best next improvements, anything else.

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for full library runs and new O*NET release re-scores
- Reviewed with: skill-optimiser v1.1 (Batch 15)
- Full history: Notion > Skills Register > awp-scoring-library
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): triggers and not-for lines added; restore now via awp-repo-restore with the library data zips; current library version read from the manifest; models and spend limit labelled as config facts; progress checks by reminder, not scheduled task; mutual hand-offs with onet-data-refresh and awp-score-review
  - 1.0 (Sep 2026): created during the AWP build