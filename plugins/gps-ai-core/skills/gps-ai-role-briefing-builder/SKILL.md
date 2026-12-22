---
name: gps-ai-role-briefing-builder
description: "Builds, updates and checks GPS-AI HTML role briefing pages for one SME leadership role (CFO, IT Manager, HR Director, Board Chair and others) by rendering role content into the v3.4 template with scripts/build_briefing.py and its QA gate. Use for 'role briefing', 'build the [role] page', 'update the [role] briefing', 'add another role page'. Not for the Executive Briefing inside a role stream (use gps-ai-role-stream-builder) or an industry-wide briefing (use gps-ai-sector-briefing-builder). If a request names both a role and a sector, ask which. For GPS-AI page design use this with gps-ai-html-design-system, not design-skills:design-elevation."
---

# GPS-AI Role Briefing Builder

Builds standalone HTML briefing pages for one leadership role in an Australian organisation (20 to 250 staff, the GPS-AI target range), to template v3.4. The method is a printing press: the canonical page (`assets/it-manager-ai-briefing.html`) is the plate, the role's content JSON is the ink, and `scripts/build_briefing.py` presses one into the other and checks the result against a 97-point gate. Every page is identical to the canonical except for the accent colours and the role's words.

**Scope.** Deliver the page asked for, at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop and report when the page passes. Andrew is not technical: report in plain English and ask his questions one at a time.

## Which skill

| Request is about | Skill |
|---|---|
| One leadership role ("the CFO", "IT Manager") | This skill |
| One industry or profession ("aged care", "law firms") | `gps-ai-sector-briefing-builder` |
| A role inside a GPS-AI video programme (Executive AI Implementation, Board AI Governance), including its Executive Briefing | `gps-ai-role-stream-builder` |
| A capture form, function or deploy for any page | `netlify-diagnostic-app-builder` (deploy steps with `founder-guided-golive`) |

If a request names both a role and a sector ("accounting practice managers"), ask Andrew before starting: "Do you want a page for the accounting sector as a whole, or a page for the practice manager role?"

## What to read, and when

| File | Read when |
|---|---|
| `references/role-registry.md` | Every build: accent trio, slug, UTM slug, status, conflicts |
| `references/qa-checklist.md` | Every build: what the gate checks and the 14-point manual review |
| `references/template-spec.md` | Only when changing or repairing the canonical itself |
| `examples/it-manager.content.json` | Writing content: a complete worked example |

Standards come from their owners, never from memory: contact details, the bio, the email chooser and call-to-action wording from `gps-ai-contact-and-cta-standards` (SKILL.md Sections 1 to 5; its Reference 02 for the chooser); tokens, Barlow and the GA4 and Clarity block from `gps-ai-html-design-system`; C.L.A.R.I.T.Y. and FFWA from `ai-transformation-consulting`; house voice and banned words from `gps-ai-brand-qa`. The canonical already holds the current versions; if an owner changes, update the canonical (see template-spec) rather than one page. The bio is never typed in: each build reads the Long form from the contact skill (through `gps-ai-document-style-system` `scripts/bio.js`, which needs Node) and puts it in the Andrew block, and selftest flags the canonical when that form has changed.

## Build method

1. **Intake.** Ask only what the request has not given, one question at a time: the role title, anything specific about the audience, and the "current as at" month.
2. **Registry.** In `role-registry.md`, confirm or assign the accent trio, emoji, slug and UTM slug. Add a row for a new role.
3. **Content.** Copy `scripts/role-content-template.json` and fill every field (the counts are fixed; one FAQ item carries the id `faq-90day`). Write tightly: each card says one thing, with no filler or repeated summaries. House style is British English, hyphens never dashes, straight quotes.
4. **Facts.** Every stat names its source and year. Check stats and dated claims with `gps-ai-content-verifier`, which hands dated claims to `citation-currency-checker`; check the six mandate obligations with `legislative-compliance-checker`. A number that cannot be sourced becomes `[verified statistic needed: topic]` until Andrew decides.
5. **Build.** `python3 scripts/build_briefing.py build <role>.json --out <folder>` (in the Claude app, the outputs folder). It renders the page, fills the Andrew block with the Long bio and the footer with the copyright line (the contact skill's copyright default, with the year of the page's "current as at" date), both read from the contact skill at that moment, and runs the gate; any failure exits non-zero. If either cannot be read, nothing is built; if the message says Node is not installed, run the build where Node is available (the Claude app's workspace has it). Fix the JSON and rebuild.
6. **Manual review.** The 14 points in `qa-checklist.md`.
7. **Brand QA.** `gps-ai-brand-qa` Mode 1 on the page; clear every auto-fail.
8. **Finish.** Set the registry row to ✅ v3.4 and hand Andrew the page. For deploying, hand to `netlify-diagnostic-app-builder`, which walks him through it with `founder-guided-golive`.

**Never hand-edit a role page.** Hand surgery is how defects entered v3.1 and v3.2 (a duplicated stat; an anchor that scrolled under the sticky nav). Edit the JSON and rebuild. If the template itself must change, change the canonical, run `selftest`, and raise the version.

## Other commands

- `python3 scripts/build_briefing.py selftest` - run after any edit to the canonical or the script. It must report byte-identical and 97/97.
- `python3 scripts/build_briefing.py extract <page.html> <out.json>` - turns a v3.4 page back into editable JSON. Pages built on older templates cannot be extracted (the script says so plainly).

## Older pages

Live pages built on v1 to v3.3 stay as they are until they are next edited; then rebuild them on v3.4. Their content is the starting text: copy it into a copy of the content template, write the fields v3.4 adds, and build. The v2.2 content files in `examples/legacy-v2.2/` are source text for four roles; `build` refuses them with a plain list of the missing fields rather than an error. Their old Mailchimp tags are recorded in the registry as legacy.

## What a v3.4 page contains

Nav, hero with date stamp, jump row, summary and 3 stats, 4 research cards, a 10-item self-check with live score, FFWA (Frustrations, Fears, Wants, Aspirations), 6 help steps and the 7-card C.L.A.R.I.T.Y. strip, 6 mandate obligations with an inline call to action, 3 quick wins, SWOT with an inline call to action, stakes, 5 imperatives, a 4-point board brief, 3 scenarios, the Andrew block (role bridge sentence plus the approved Long bio), 6 leave-behind artefacts with a sample register table, the CTA box with 3 next steps and a share nudge, 8 FAQs, the email chooser, footer and PDF button.

Fixed rules: 30-minute sessions; exactly five booking buttons; every email link through `openEmail()`, never a bare `mailto:`; GA4 and Clarity on every page; vendor risks framed as the organisation's unreviewed configuration, never a product flaw; no promises Andrew has not agreed; `lang="en-AU"`.

## Files

```
gps-ai-role-briefing-builder/
├── SKILL.md
├── assets/it-manager-ai-briefing.html     the v3.4 canonical (the literal template)
├── references/
│   ├── role-registry.md                   roles, accents, status, conflicts, legacy tags
│   ├── qa-checklist.md                    the 97-point gate and manual review
│   └── template-spec.md                   structure and rules, for changing the canonical
├── scripts/
│   ├── build_briefing.py                  build, extract and selftest
│   └── role-content-template.json         the content schema (45 fields)
└── examples/
    ├── it-manager.content.json            worked example; rebuilds the canonical byte for byte
    └── legacy-v2.2/                       four v2.2 content files (source text only)
```

## Skill record
- Version: 3.8 (13 November 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.4 (website skills Stage 4 loose ends, part G); one independent review across the leftovers round for 3.8 (part L)
- Full history: Notion > Skills Register > gps-ai-role-briefing-builder
- Recent changes (last 3):
  - 3.8 (13 Nov 2026): leftovers round: the canonical's focus ring is the design system's navy ring with a white band (components 8.11), also on form fields and focusable `[tabindex]` elements (the amber ring was 2.0:1 on white); white text follows design system Section 4: .82 on plain navy (CLARITY descriptions and footer, were .75) and solid white on the hero and CTA box gradients (Andrew, 13 Nov 2026: hero text, hero date, CTA text, next-step text and share nudge, were .7 to .88; the next-step headings were amber, 3.6:1); the gate's white-text check also catches see-through white in any colour syntax, inline styles and media blocks, and amber text on the gradients; gate 97 checks (was 95); the registry says the role colour must carry white text at 4.5:1 and that orange `#e65100` and `#ef6c00` fail
  - 3.7 (13 Nov 2026): Sweep 5 (print and touch): the canonical follows `gps-ai-html-design-system` `references/responsive.md`: tap and hover never fade (amber buttons get a navy ring, the teal inline button turns navy, the see-through hero button gets a white border and underline; was `opacity:.82` and `.9`); `overflow-x:clip` only (the `hidden` fallback and the gate's check for it are gone); print turns the hero, CLARITY strip, footer and numbered circles black on white; caution colour `--warn` is the status set's `#92400E` (was `#B45309`, 4.4:1 on navy-light); gate 95 checks (was 92); template-spec names the owners
  - 3.6 (13 Nov 2026): the footer's copyright line is read, never copied: build fills it with the copyright default from gps-ai-contact-and-cta-standards Section 1 and the year of the page's "current as at" date (stops if it cannot be read); canonical footer now "© Andrew Cooke 2026" (was the Growth & Profit Solutions AI form with "All rights reserved."); gate 92 checks (Andrew, 13 Nov 2026; Sweep 2)
