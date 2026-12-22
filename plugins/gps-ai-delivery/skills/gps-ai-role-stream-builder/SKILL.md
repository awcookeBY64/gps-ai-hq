---
name: gps-ai-role-stream-builder
description: "Edits, fixes and re-issues GPS-AI role streams in the locked-blueprint video programmes (Executive AI Implementation Programme, EAII; Board AI Governance Development Programme, BAIG): the Stream Production Package, Lesson and Tool documents and the Executive Briefing, built as branded .docx files with bundled scripts. Use when Andrew says \"fix the CRO stream\", \"redo the CAIO-2 Lesson\", \"add the Executive Briefing to the COO stream\" or \"finish the half-built stream\". No new roles are planned: confirm before starting one, then run the full discovery workflow. Not for a new course or VET build (course-production-engine), standalone Board AI tools (gps-ai-boardai-tool-creator), HTML role briefing pages (gps-ai-role-briefing-builder) or the final brand check (gps-ai-brand-qa)."
---

# GPS-AI Role Stream Builder

Packages the process used to build the CAIO/CDO role stream (Executive AI Implementation Programme, July 2026). A role stream has to fit the programme's existing structure without repeating a sibling role's territory, and its branded build is precise, repetitive and easy to get subtly wrong by hand, so the scripts do the document assembly.

## Scope as at October 2026

The streams already exist and no new roles are planned. Most requests will be one of:
- resume a partially built stream;
- add a missing Executive Briefing to an older stream (its `stream.json` may already exist: reuse it and add the `executive_briefing` key);
- redo one Lesson, Tool or Briefing, or re-issue a stream after a fix.

For these, read the existing files and `stream.json` first, change only what was asked, and skip to the step that applies (usually Step 3 or Step 5). If Andrew asks for a brand-new role, say no new roles were planned as at October 2026, confirm he wants one, then follow the whole workflow from Step 1. Deliver what was asked at the scope asked; if a better approach exists, say so briefly and carry on as asked.

Role stream documents stay branded `.docx` (not Claude's Docs type) because the fixed shipped template is the point.

## Relationship to other skills

This skill is the Stage 3 (per-module production) executor of `course-production-engine` for a role stream inside the locked self-paced video blueprint. Use the parent instead when there is no existing programme to attach to, or the build is VET-aligned, SMS, hybrid or workshop rather than self-paced video.

Hand off to:
- `descript-video-producer`: recording, editing, captioning or publishing the video. This skill writes the script as text only.
- `gps-ai-brand-qa`: the independent brand check before delivery. It owns the banned words, signature phrases ("AI is 20% technology, 80% psychology." used exactly), British English and the odd-numbers rule. Role stream documents are a named exception there: they are checked against their own established look in `references/03-brand-and-document-types.md`, while voice, spelling, banned words, signature phrases and dashes are checked in full.
- `gps-ai-document-style-system`: the house standard for other GPS-AI Word documents. The three templates in `scripts/gpsai_brand.py` are the shipped role stream look, kept deliberately; do not restyle a role stream to the house standard.
- `gps-ai-contact-and-cta-standards`: owns contact details, the title ("Founder & Managing Director, GPS-AI") and bio wording. Andrew's written credentials are read at build time (the Medium form, through `gps-ai-document-style-system` `scripts/bio.js`; Node needed) and never typed in; spoken introductions in video scripts are voice. The contact values coded into the scripts and the example are copies of it; if they differ, that skill wins.
- `citation-currency-checker`: date-checks every regulatory anchor; fact checks start at `gps-ai-content-verifier`.
- `module-asset-naming-linter`: owns the programme prefix list (BAIG, EAII, ACGP). Existing role stream files keep their `GPSAI_ExecAI_...` names.
- `gps-ai-boardai-tool-creator` and `gps-ai-role-briefing-builder`: standalone Board AI Video Series tools and HTML role briefing pages. Different artefacts and templates; not this skill.

Load a reference file only when the step tells you to.

## The workflow

### Step 1 - Orient: find the programme's existing structure

Before writing content, find what already exists. Guessing here is the most expensive mistake because overlap stays invisible until a sibling role's owner or the client notices it.

Read `references/01-discovery-and-mece.md`. It lists what to find (the master module map, the course outline, sibling role folders and, where there is one, the companion board course's numbered video master table) and how to request device folder access. Do this even when the request sounds simple ("just build the CRO stream"): the point is to surface the sibling streams and spine modules the role must not repeat before anything is written. For an edit to an existing stream, read that stream's own files and its nearest siblings.

### Step 2 - Design: propose the module topics and get sign-off (new role only)

A role stream is three modules on an ALIGN -> PROVE -> SCALE arc (foundation, assurance or delivery, value or scale), each mapped to:
- one or two anchors in the companion board course, if one exists (a numbered video, for example "Board V15");
- a regulatory or professional anchor relevant to the module (a specific APRA prudential instrument, a named ASIC regulatory guide, ISO/IEC 42001, the Privacy Act automated decision-making reforms), cited by its specific instrument and date-checked with `citation-currency-checker`;
- a stage (ALIGN, PROVE or SCALE) and a C.L.A.R.I.T.Y. letter, explained in `references/02-artefact-set-spec.md`.

Topic selection for a new role is a real decision for Andrew, not a proposal to skim. Ask Andrew (AskUserQuestion where available) with the three proposed module topics and a one-line MECE justification against each sibling stream from Step 1, before drafting. Three modules of scripts, tools and checks are a lot to redo if the scope is wrong.

### Step 3 - Draft: the eight artefacts per module, plus the Executive Briefing

Read `references/02-artefact-set-spec.md` for the locked spec (the same artefact set as `course-production-engine`'s video blueprint: teleprompter script, Think/Feel/Do arc, slide outline, production notes, companion tool spec, three scenario knowledge checks, outro prompt, tracker row). Match the teleprompter pause-marker density shown there: Andrew has said more than once that the recorded audio must sound like natural, unhurried speech, not a fast, flat read.

The role-level Executive Briefing is a standard output, drafted alongside the modules, not a follow-up Andrew has to request. Its fixed section order is set in `references/03-brand-and-document-types.md` and the schema in `references/05-content-schema.md`, so no outline-first conversation is needed. Map each Regulatory Anchor and Action Plan entry to a specific module (CRO-1, CRO-2, CRO-3) so the briefing and modules stay visibly linked.

New frameworks follow `gps-ai-brand-qa`'s odd-numbers rule. The shipped CAIO example's even counts (a four-part standard, four dimensions, six self-assessment questions) are shipped content kept as is, not a pattern to copy.

Write the content yourself. The scripts only assemble and brand what you supply; they have no judgement about regulatory accuracy, module sequencing or whether a check tests application rather than recall.

### Step 4 - Four-pass review

Before building, review the drafted modules and the Executive Briefing against the four passes in `references/02-artefact-set-spec.md` (source fidelity, domain and audience precision, house style, fresh-eyes MECE). Record what each pass found and fixed; this becomes the review log in the Stream Production Package.

### Step 5 - Build the branded documents

Structure the content as the JSON in `references/05-content-schema.md` (read `assets/example_stream.json` alongside it), then run the scripts. They need `python-docx` (`pip install python-docx --break-system-packages` if missing) and Node, plus `gps-ai-document-style-system` and `gps-ai-contact-and-cta-standards` installed alongside, to read Andrew's bio (the Claude app's workspace has all of these):

```bash
python scripts/build_stream_package.py <stream.json> <out_dir>
python scripts/build_lesson.py <stream.json> <out_dir>              # one file per module
python scripts/build_tool.py <stream.json> <out_dir>                # one file per module
python scripts/build_executive_briefing.py <stream.json> <out_dir>  # role-level, standard output
python scripts/qa_checks.py <out_dir>
```

Run all five for a full stream. Skip the briefing only if Andrew says he wants module-level files alone; `build_executive_briefing.py` stops with an error if the key is missing. For a single-document fix, run only the script for that document, then `qa_checks.py`.

`references/03-brand-and-document-types.md` explains which of the three templates each output uses (navy header band for the Stream Production Package and Tool docs, plain Calibri for Lesson docs, cover page plus running header for the Executive Briefing). Each was reverse-engineered from a real shipped file, so match it rather than improvising. `references/04-file-naming-and-folder-structure.md` gives the filenames and folder layout.

### Step 6 - QA and check visually

`scripts/qa_checks.py` is a quick mechanical pass: em and en dashes, a short banned-word list, American spellings and the OOXML page-number bug. It fails the run on those and prints warnings that do not fail it (practice/practise and licence/license, where the noun is correct, and "leverage", which is banned only as a verb): check each warning by reading the sentence. It cannot judge content quality; that was Step 4.

Render each .docx to PDF and look at it, because this has caught layout bugs a text check missed:

```bash
soffice --headless --convert-to pdf <file>.docx
pdftoppm -png -r 100 <file>.pdf page
```

Read the PNGs with the Read tool, then run `gps-ai-brand-qa` as the independent check.

### Step 7 - Deliver

Send the files with `SendUserFile`. If a device folder mirrors the programme's role folders (see `references/04-file-naming-and-folder-structure.md`), ask before writing into it: Andrew's standing rule is to confirm before any file is written or overwritten on his computer, and a full stream is eight files at once. Say how many files are new and how many replace existing ones. If the role folder does not exist yet, create it as part of that same confirmed write.

If more roles or documents are queued, say so and stop rather than carrying on uninvited (the CAIO/CDO build was paused for review before CRO, CAE and CCO were started).

## When something does not fit

This skill records what worked for real builds. If a role or programme breaks an assumption (a different artefact count, no companion board course, a role that needs four modules), say what does not fit, propose the adaptation and confirm before building at scale.

## Skill record
- Version: 2.3 (13 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a full new role stream (Steps 1 to 4)
- Reviewed with: skill-optimiser v1.5 and one independent review, 13 Nov 2026 (website skills Stage 4 loose ends, part G); one independent review across Sweep 4 for 2.3 (website skills set, Stage 4 loose ends, part J)
- Full history: Notion > Skills Register > gps-ai-role-stream-builder
- Recent changes (last 3):
  - 2.3 (13 Nov 2026): Sweep 4 (colour guides): status colours are the design system's status set (`047857`, `92400E`, `B91C1C`; the old bright green and orange failed at 2.9:1) in `scripts/gpsai_brand.py` and reference 03, with `status_cell_color` using the status red; callout fill `EAF0F8` (the old value was a typo)
  - 2.2 (13 Nov 2026): copyright line is the contact skill's default, "© Andrew Cooke [year]", read at build time (`gpsai_brand.copyright_line()`; the build stops if it cannot be read; year in Perth), in Template A (was the GPS-AI form with "All rights reserved.") and at the start of the briefing's running footer, now followed by the programme name only (no comma; the build drops the comma from an older stream.json and stops if the field starts any other way); documents built or reissued from 13 Nov 2026, delivered files unchanged (Andrew, 13 Nov 2026; Sweep 2)
  - 2.1 (13 Nov 2026): written credentials are the Medium bio, read at build time through bio.js (`gpsai_brand.medium_bio()`; the build stops if it cannot be read) in the production package sign-offs and the Executive Briefing sign-off; `credential_line_1` removed from the schema and example (ignored if present); spoken introductions stay as voice (Andrew, 13 Nov 2026)
