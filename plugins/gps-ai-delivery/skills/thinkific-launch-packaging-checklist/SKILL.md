---
name: "thinkific-launch-packaging-checklist"
description: "Tracks everything still needed to take a GPS-AI course programme from content-complete to live on Thinkific: module lessons, quizzes, capstone and certificate, landing page and Mailchimp journeys, with the one item currently blocking launch. Never performs a platform action itself; Andrew does the clicking. Use when Andrew asks for a Thinkific launch checklist, what's left on the platform side before launch, how to configure Thinkific for a named programme (BAIG, EAII, ACGP or a new one), or what the Mailchimp launch journeys still need. Not for whether the content is complete or good enough (course-audit-analyser), one combined tracker across content, platform and marketing (gps-ai-master-checklist), building the Mailchimp journeys (mailchimp-journey-builder) or writing landing page copy (gps-ai-landing-page-copy-specialist)."
---

# Thinkific Launch Packaging Checklist

## Purpose

A programme's content can be finished and still be months from live, because platform set-up, quiz import and email journeys are a separate workstream that stalls quietly. This skill tracks that workstream as one checklist per programme, so "content complete" and "launch ready" are never confused. It gathers what other skills produce (journeys from `mailchimp-journey-builder`, pages from `gps-ai-landing-page-copy-specialist` and `netlify-diagnostic-app-builder`) into one place; it does not do their work.

Scope stays on Thinkific packaging. If Andrew wants course content, marketing assets and platform items in one view, use `gps-ai-master-checklist`, which reuses this checklist for its platform section. If it is unclear which he wants, ask before building: this boundary was once left unstated and the work had to stop to ask.

## The one rule that matters most

This skill never uploads to Thinkific, sends a Mailchimp campaign or publishes a page. Those actions are live, billed or visible to the public and cannot be undone, so they stay with Andrew. The skill produces the checklist, drafts the set-up material he needs (module thumbnail specs, the quiz-import spreadsheet), and tells him exactly what to click, one step at a time.

## Programmes

Each programme gets its own checklist, because each reaches this stage on its own timeline. Current programmes: Board AI Governance Development Programme (BAIG), Executive AI Implementation Programme (EAII) and AI & Cyber Governance Programme (ACGP). File prefixes are owned by `module-asset-naming-linter`.

For a new programme, confirm four things before building its checklist: the naming prefix, the module and cluster structure, the free-versus-paid boundary, and the capstone question count and pass mark. Everything else below is the Thinkific module-build template proven on the Board programme.

## The checklist

Track each item as not started, in progress or done; module items get one row per module.

**Module build** (per module)
- Teaching lesson uploaded (multimedia lesson with its defined content blocks)
- Native quiz configured where the module has one. Default: 60% pass mark, 2 of 3 questions, unlimited attempts; a programme may confirm its own equivalent.
- Module thumbnail set
- Free preview or drip setting applied, matching the confirmed free/paid boundary

**Capstone and certification** (once per programme)
- Capstone imported through Thinkific's quiz-import spreadsheet, at the confirmed question count and pass mark
- Certificate of Completion set to issue on passing
- CPD or other accreditation portfolio wired up, only where that market needs it

**Platform-adjacent** (once per programme)
- Landing page copy ready for Andrew to publish (written by `gps-ai-landing-page-copy-specialist`)
- Mailchimp enrolment journey ready (built by `mailchimp-journey-builder`)
- Mailchimp completion journey ready
- Email launch sequence ready (written by `email-sequence-builder`; in a whole-project view these emails also appear as rows from `marketing-content-engine`'s Asset Pack)

## Output

A status table per programme: module rows grouped under module build, then capstone and platform-adjacent items, then one line naming what is blocking launch right now. That line is the item nothing else can get past, not a list of everything incomplete.

For a quick check, give the table in the reply. For a tracker Andrew will keep, make it as the Sheets type unless he names a file format. If he wants it kept current automatically or combined with content and marketing, that is `gps-ai-master-checklist`.

## Where this skill stops

- Module content and the course review: `course-production-engine`.
- Whether the content is complete or good enough: `course-audit-analyser`, which reads the Production Dossier.
- File names: `module-asset-naming-linter`.
- Marketing assets or a whole-project view: `gps-ai-master-checklist`.

## Skill record
- Version: 2.0 (12 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 17)
- Full history: Notion > Skills Register > thinkific-launch-packaging-checklist
- Recent changes (last 3):
  - 2.0 (12 Oct 2026): Board prefix corrected to BAIG (prefixes now owned by module-asset-naming-linter); ACGP confirmed; quiz defaults confirmed by Andrew; landing page copy, journeys and launch emails routed to their owning skills; kept tracker as the Sheets type; anecdote compressed
  - 1.0 (9 Oct 2026): companion edit removing the retired gps-ai-operations-orchestrator (Batch 6)