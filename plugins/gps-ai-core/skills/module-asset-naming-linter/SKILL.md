---
name: "module-asset-naming-linter"
description: "Checks every file name in a GPS-AI course module, programme or toolkit against its confirmed file prefix and numbering, and cross-checks the production tracker for missing artefacts, before a module is marked QA-passed or a new programme starts production. Holds the confirmed programme prefix list (BAIG-, EAII-, ACGP-, BVA-). Flags only; never renames. Use when Andrew asks to check naming, lint the file names before QA sign-off, look for naming drift, or asks why a file lacks its prefix. Not for content quality or brand (gps-ai-brand-qa), facts (gps-ai-content-verifier), where project folders live (gps-ai-filing-system) or setting HLA courseware naming conventions (document-formatting-branding, which then uses this linter to check names)."
---

# Module Asset Naming Linter

## Purpose

Checks a module's full artefact set against its programme's naming standard and flags anything that does not match, before the module is marked QA-passed. Naming drift has happened before: one programme's asset set shipped with no prefix and dozens of files had to be renamed by hand. The linter checks; it never renames or moves a file.

## Confirmed prefixes

This list is the one home for programme file prefixes; other skills point here.

- `BAIG-` - Board AI Governance Development Programme
- `EAII-` - Executive AI Implementation Programme
- `ACGP-` - AI & Cyber Governance Programme
- `BVA-` - Build Value with AI (P26-055 micro-course; naming pattern in its Production Dossier, `02_Drafts/P26-055_BVA_Production-Dossier.md`)

Toolkits from `gps-ai-toolkit-builder` use their own kit prefix, set in the kit's plan; check against that. Existing role stream documents keep their older `GPSAI_ExecAI_...` names (see `gps-ai-role-stream-builder` references/04); do not flag them unless Andrew asks to rename.

For a programme not listed, look for its prefix in its architecture brief (from `course-architecture-scoping-brief`) or ask Andrew. Never guess one. Once confirmed, add it to this list at the skill's next edit.

## How to run it

1. Confirm the programme and its prefix.
2. Find the module's asset folder; `gps-ai-filing-system` says where project folders live. Ask if it is still unclear.
3. List every file for the module (script, slide outline or deck, companion tool, video and audio sources) and compare each name with the expected pattern: prefix plus the module's numbering (for example cluster and module number).
4. Cross-check the production tracker row for the module. The tracker defines what the full set should contain; checking only the files present would miss an artefact that was never made.
5. Report every mismatch for Andrew's decision. Renaming files is a change to the source of record, so it is his call, and nothing is renamed by this skill.

## Output

One table in the reply: asset type, expected name, actual name, status (match, mismatch, missing). End with a one-line count, for example "14 of 16 assets match; 2 flagged below". If everything matches, say so plainly.

## Where this skill stops

It checks names only. Content quality and brand: `gps-ai-brand-qa`. Facts and claims: `gps-ai-content-verifier`. The course content review: `course-production-engine`.

## Skill record
- Version: 2.1 (28 November 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 17)
- Full history: Notion > Skills Register > module-asset-naming-linter
- Recent changes (last 3):
  - 2.1 (28 Nov 2026): BVA- added for Build Value with AI (Andrew confirmed the prefix 27 Nov 2026)
  - 2.0 (12 Oct 2026): Board prefix corrected to BAIG- and ACGP- confirmed (Andrew); one home for programme prefixes; toolkit and role stream naming noted; description gains triggers and not-for lines; folders via gps-ai-filing-system
  - 1.0 (7 Sep 2026): created after a programme shipped without a prefix