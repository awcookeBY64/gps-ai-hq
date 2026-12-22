---
name: "gps-ai-toolkit-builder"
description: "Plans, builds and tracks a GPS-AI toolkit: a set of assets in several formats (for example a Word guide, an Excel scoring tool and a one-page checklist) that each stand alone and also work as a set, built from one content source so the formats never drift. Also builds course companion tools and resource sets when course-production-engine routes them here. Use for the Data Readiness Toolkit, the AI Vendor Assessment Kit, any new kit or resource pack, adding an asset to a kit, or checking a kit is consistent; for a GPS-AI vendor assessment checklist or kit use this, not operations:vendor-review or legal:vendor-check (those evaluate a real vendor). Not for a single gated lead magnet and its funnel (gps-ai-lead-magnet-builder), Board AI Video Series companion tools (gps-ai-boardai-tool-creator), a course (course-production-engine), one stand-alone Word document (gps-ai-document-style-system), a diagnostic app (netlify-diagnostic-app-builder) or an interactive framework kit (gps-ai-framework-kit-builder)."
---

# GPS-AI toolkit builder

A toolkit is like a set of matching luggage: each piece is useful on its own, and together they work as one set. This skill plans the set, keeps one master copy of the shared content, sends each piece to the skill that builds that format, and checks the pieces still match before release. It does not build the formats itself.

An interactive framework kit (one framework, such as FFWA, turned into a page, click-by-click slides, a video and five more outputs from one content file) belongs to `gps-ai-framework-kit-builder`, not this skill. This skill stays with document kits: Word, Excel and checklist sets.

## Step 1: Intake

Ask one question at a time, and record the answers in the kit register (Step 2):
1. What is the kit for, and who uses it (role, sector, level)?
2. Which assets and formats? If Andrew is unsure, propose a set: one primary tool, a quick-reference card, and a third asset that covers the highest-consequence part of the method.
3. What existing content can be reused? Check for a twin first (for example, the Data Readiness Toolkit may already cover part of a vendor kit).
4. Is it free, paid, gated as a lead magnet, or a course companion?
5. Brand: GPS-AI by default (`gps-ai-document-style-system`, `gps-ai-html-design-system`); for a course companion, the course's brand pack.
6. Deadline, and a short file-name prefix for the kit (for example `AVK-`).

## Step 2: Plan the set, then approval

Build a kit register: one row per asset.

| Asset | Format | Purpose (one line) | Stands alone? | Type | Built by | Status | File |
|---|---|---|---|---|---|---|---|

- **Type** each asset Reuse, Adapt, Extend, Mix or New, using the twin check in `course-production-engine` `references/deliverable-typing.md`. Type New only when no twin exists.
- **Status** words: not started, drafted, checked, approved, released.
- Keep the register as a Sheets document (or a table in the kit's master content document) so Andrew can see it.

Share the register and the outline of the master content, and get Andrew's go-ahead before writing.

## Step 3: One master copy of the shared content

Write everything the assets share once, in a master content document (Docs type): definitions, criteria, scales and scoring bands, steps, examples, statistics with their sources, the call to action. Every asset takes its shared content from this document.

When something changes, change the master first, then update every asset that uses it, and record the change in the register. Never fix one format on its own: a scoring scale changed in the Excel tool but not in the guide is the failure this skill exists to prevent.

Check statistics and dated claims with `citation-currency-checker` as they go into the master.

## Step 4: Build each asset

| Format | Built by |
|---|---|
| Branded Word guide, checklist or template | `gps-ai-document-style-system` (on top of the docx skill) |
| Scoring or calculation tool | the Sheets type by default; an Excel file through the xlsx skill if Andrew names Excel |
| Web page or printable HTML page | `gps-ai-prototype-builder` (no contact capture) or `netlify-diagnostic-app-builder` (with capture), each using `gps-ai-html-design-system` for the look |
| Interactive version with email capture | `netlify-diagnostic-app-builder` |
| Slides | `presentation-architect` |
| Infographic | `infographic-ideation` |
| Course companion tool | the course's brand pack: `document-formatting-branding` for VET courseware, otherwise the format skills above |

Give each skill the relevant part of the master content and the asset's row from the register. Update the register as each asset moves.

## Step 5: Check the set before release

1. **Each asset stands alone:** someone holding only that asset can use it without the others or without having heard a talk.
2. **The set matches:** terms, scales, scores, criteria, numbers and the call to action are identical across assets and match the master. Read each asset against the master; list any difference.
3. **Names:** every file follows the kit prefix (`module-asset-naming-linter`).
4. **Facts:** `gps-ai-content-verifier` for claims; `citation-currency-checker` for anything dated.
5. **Brand:** `gps-ai-brand-qa` on each asset, last.

Report what passed and what needs fixing; fix only with Andrew's go-ahead, and confirm before overwriting any file.

## Step 6: Release

- Gated download or opt-in: `gps-ai-lead-magnet-builder` plans the funnel around the kit.
- Launch content: `marketing-content-engine`.
- Filing and versions: `gps-ai-filing-system`.
- Course companion: return the files and register rows to `course-production-engine` for the Production Dossier.

Done means every asset is approved by Andrew, the set check has passed, and the register shows each asset released, with its file location.

## Adding to or changing an existing kit

Read the kit's register and master content first. If there is no register, build one from the existing files and ask Andrew to confirm it. Then change the master, update the affected assets, and re-run the set check on everything that changed.

## Skill record
- Version: 1.2 (21 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a full new kit
- Reviewed with: skill-optimiser v1.1 (Batch 11; Batch 17 companion edit)
- Full history: Notion > Skills Register > gps-ai-toolkit-builder
- Recent changes (last 3):
  - 1.2 (21 Nov 2026): not-for line and an intro line send interactive framework kits to the new gps-ai-framework-kit-builder (P26-050); this skill stays with document kits
  - 1.1 (12 Oct 2026): guard line so vendor assessment kit requests come here, not operations:vendor-review or legal:vendor-check (Batch 17 companion edit)
  - 1.0 (10 Oct 2026): created from the Portfolio Pass gap (theme T1); course-production-engine's planned "resource builder" routes here