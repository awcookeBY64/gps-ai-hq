---
name: "gps-ai-master-checklist"
description: "Builds and maintains one combined production and launch tracker for a GPS-AI programme, covering course content, platform packaging and marketing assets side by side, and names what is actually blocking launch. Optional weekly scheduled scan of the programme folder keeps it current. Use when Andrew asks \"is this course ready to launch?\", for a programme launch status report, a master checklist or a whole-project launch view. For GPS-AI programmes use this, not operations:status-report or product-management:stakeholder-update. Not for Thinkific packaging detail on its own (thinkific-launch-packaging-checklist), course content status or whether the content is complete or good enough (course-audit-analyser), course content itself (course-production-engine) or writing marketing assets (marketing-content-engine)."
---

# GPS-AI Master Checklist

## Purpose

The Production Dossier (from `course-production-engine`) tracks course content in detail, and `thinkific-launch-packaging-checklist` tracks platform packaging in detail. Neither shows the whole picture: content can be validated and the platform on track while nobody has built the marketing assets, or nobody can say which workstream is holding everything up. This skill gives that one combined view and names the blocker. The pattern comes from the ACGP master checklist (September 2026), the first time all three workstreams were tracked in one document.

## The one rule that matters most

Course-content rows are a roll-up status only, pointing to the Production Dossier; they never re-list its item-by-item detail. Platform rows follow `thinkific-launch-packaging-checklist`'s own items rather than a second version. This tracker is the one place that shows the three workstreams side by side; it is not a fourth source of truth. If it disagrees with the Dossier or the platform checklist on a workstream's detail, that workstream's own document wins and this tracker is corrected.

## Confirm scope before building

Ask Andrew, one question at a time:

1. **Scope.** Whole project (content rolled up from the Dossier, plus platform and marketing) or platform and marketing only.
2. **Updating.** Updated at the end of sessions that touch this programme; a weekly scheduled scan as well; or accurate as of today only. The scan adds to the end-of-session habit; it never replaces it.
3. **Format.** By default the tracker is made as the Sheets type, so Andrew can edit statuses himself and share it. Make Excel, Word or Markdown files only if he names them.

## Structure

Sections in this order, using only those the confirmed scope needs:

1. **Course content.** One row group per module (and per cluster knowledge check or orientation item): a content-status roll-up row pointing to the Dossier, plus one row per outstanding production step, naming the real tools the platform pack specifies (for example Gamma for slides and Descript for video).
2. **Capstone, certification and course-level tools.**
3. **Platform packaging**, using `thinkific-launch-packaging-checklist`'s items (or the equivalent for another platform).
4. **Marketing and campaign assets**, one row per deliverable from `marketing-content-engine`'s Asset Pack (each LinkedIn post, each email, each landing page variant), so a partly scheduled series is visible.

Each row holds: item, file(s), type, module or area, status, software needed, notes.

Lead with **"What's blocking launch right now"**: the specific gates nothing else can pass, typically an open decision of Andrew's (a free/paid boundary, a price, a launch date) and the single largest block of outstanding production work. Not a re-list of every incomplete item.

**If Andrew asks for file formats:** keep one data source (a list of sections and rows) and small generator scripts that render each requested format, and edit only the data source, never the rendered files. The same discipline `course-production-engine` uses for the Dossier with `scripts/dossier_update.py`; it is what makes an automated scan safe. Before handing over a file, follow the xlsx or docx skill's own checks (recalculate formulas, render and look at it) and run `gps-ai-brand-qa`.

## The weekly scan (only when Andrew confirms it)

Set it up as a scheduled task with `create_trigger`, with `requires_local_device` set because it reads Andrew's folders. Do not use the local cron tools: they schedule only inside the current session. Each run is a fresh session, so its prompt must stand alone. It should:

- confirm the computer and programme folder are reachable;
- list the programme folder and read the tracker and its last-updated date;
- match files changed since then to rows by naming pattern and module or area, updating a status only on a confident match and adding a dated note rather than overwriting earlier notes;
- list anything ambiguous as "unmatched files" for Andrew instead of guessing;
- never close a decision gate itself, only flag that something suggests it may be resolved;
- update the tracker only if something changed (for a Sheets tracker, follow that type's own instructions for updating rows; for file formats, edit the data source and regenerate);
- never touch any file in the programme folder other than the tracker's own files.

## Where this skill stops

It does not draft course content (`course-production-engine`), judge whether content is complete or good enough (`course-audit-analyser`), set Thinkific configuration (`thinkific-launch-packaging-checklist`) or write marketing assets (`marketing-content-engine`). It never performs a live, billed or public platform action; it gives Andrew the exact next step instead.

## Skill record
- Version: 2.0 (12 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 17)
- Full history: Notion > Skills Register > gps-ai-master-checklist
- Recent changes (last 3):
  - 2.0 (12 Oct 2026): tracker defaults to the Sheets type, files only on request; launch-status triggers and a guard against generic status-report plugins; scope questions one at a time; weekly scan described as a scheduled task; ACGP story compressed
  - 1.0 (10 Oct 2026): version before review (built from the ACGP master checklist); not-for lines added in Batch 11