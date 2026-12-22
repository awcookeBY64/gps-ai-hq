# GPS-AI Lead Magnet Builder — Reference Load Order Guide

Read this file first. It says which files to load for each mode and where each section is.

## FILE LOAD TABLE

| # | File | Purpose | Load condition |
|---|------|---------|----------------|
| 00 | `00-toc.md` | Load order guide | Always |
| 01 | `01-brand-and-voice.md` | GPS-AI brand, voice, audience profiles | Always |
| 02 | `02-content-standards.md` | Format guide and copywriting frameworks 1 to 6 | Whenever copy is produced (Modes A, B, C, E) |
| 06 | `06-email-sequence-templates.md` | 11 email variants (1+3+3+1 structure) | Modes A, E |
| 07 | `07-deployment-and-funnel.md` | Tags, Gate Build Brief, Journey hand-off, funnel flow, discovery call | Modes A, C, D, E |
| 08 | `08-compliance-and-qa.md` | Spam Act 2003, funnel-side QA rubric, deploy checklist | Modes A, C, D, E |
| 09 | `09-diagnostic-tools.md` | Diagnostic tool spec: instrument, bands, gating tiers, Word doc, app hand-off | Whenever Q1 = "Diagnostic tool" |
| 10 | `10-audit-template-word-doc.md` | Audit Template Word doc build pattern | Whenever Q1 = "Audit template" |

Numbers 03 to 05 are retired. Pages, gates and their functions are built only by
`netlify-diagnostic-app-builder` (its `assets/`, the gate pattern in
`references/mailchimp-api.md` and the design system's components), from this
skill's briefs.

## MODE → FILE MAPPING

```
Build new funnel from scratch     → Mode A → 00, 01, 02, 06, 07, 08
Just write the content            → Mode B → 00, 01, 02
PDF exists, need the landing page → Mode C → 00, 01, 02, 07, 08
Audit or improve existing funnel  → Mode D → 00, 01, 02, 07, 08
Clone existing to new topic       → Mode E → 00, 01, 02, 06, 07, 08
(+ 09 if type = Diagnostic tool; + 10 if type = Audit template)
```

## INTERNAL TABLE OF CONTENTS — REF 02

| Section | Title |
|---------|-------|
| A | Lead Magnet Format Guide (4 formats) |
| B | Framework 1: Headline Formula |
| C | Framework 2: Value Bullets |
| D | Framework 3: CTA Button Text |
| E | Framework 4: Email Subject Lines |
| F | Framework 5: Preview Text |
| G | Framework 6: Social Share Copy |

## INTERNAL TABLE OF CONTENTS — REF 07

| Section | Title |
|---------|-------|
| A | Tag Naming Convention |
| B | Merge Field Register |
| C | Gate Build Brief and Journey Hand-off |
| D | Post-Email-4 Journey and Discovery Call Framework |
| E | Diagnostic App Integration Points |
| F | CTA Mapping by Lead Magnet Type |
| G | Netlify Site Naming Convention |
| H | Measurement Benchmarks |
| I | Existing GPS-AI Lead Magnet Inventory |
| J | PDF Hosting Options |

## NOTES

- Ref 06 holds email content only; Ref 07 holds operational guidance only.
- This skill never writes index.html, subscribe.js or netlify.toml, for any lead
  magnet type. Pages and gates are built by `netlify-diagnostic-app-builder` from
  the Gate Build Brief (Ref 07 Section C1) or the Diagnostic App Build Brief
  (Ref 09 Section H); Journeys by `mailchimp-journey-builder` (Ref 07 Section C2).
