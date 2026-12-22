---
name: gps-ai-sector-briefing-builder
description: "Builds GPS-AI Sector Intelligence Briefings for one Australian industry or profession (accounting, legal, healthcare, aged care and others): researched sector content as an HTML briefing page built from the Legal master design, a capture brief for its sign-up form, and a Word version only when Andrew asks. Use for 'briefing for [sector]', 'build me a [industry] briefing', 'sector intelligence', 'Word version of the briefing'. Not for a single leadership role page (use gps-ai-role-briefing-builder) or sector content inside a course or learning product (use au-sector-content-specialist). If a request names both a role and a sector, ask which. For GPS-AI page design use this with gps-ai-html-design-system, not design-skills:design-elevation."
---

# GPS-AI Sector Intelligence Briefing Builder

Builds a briefing page for one Australian industry: researched statistics, the regulatory picture, a SWOT, a practice-area matrix, five provocative questions, a 60-second self-check and a route to a Discovery Session. Think of it as a recipe with a master dish: the live Legal briefing (`assets/legal-briefing-master.html`) is the dish every new sector copies, and this skill supplies the sector's ingredients and the few changes the recipe has had since Legal was made.

**Scope.** Deliver the briefing asked for, at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop and report when the page passes its checks. Andrew is not technical: report in plain English, share the content for approval before building, and ask questions one at a time.

## Which skill

| Request is about | Skill |
|---|---|
| One industry or profession ("aged care", "law firms") | This skill |
| One leadership role in an SME ("the CFO", "IT Manager") | `gps-ai-role-briefing-builder` |
| A role inside a GPS-AI video programme, including its Executive Briefing | `gps-ai-role-stream-builder` |
| Sector lessons inside a course (SMS Day 3 variants, cultural safety reviews) | `au-sector-content-specialist` |
| The sign-up function, deploy, or a live form problem | `netlify-diagnostic-app-builder` |
| The follow-up Journey or tag names | `mailchimp-journey-builder` |

If a request names both a role and a sector ("accounting practice managers"), ask before starting: "Do you want a page for the accounting sector as a whole, or a page for the practice manager role?"

## What it produces

1. The content JSON (the briefing's words, approved by Andrew).
2. `index.html`, built from the master: the page and the page side of its sign-up form.
3. A capture brief for the owners of the form's function and Journey (Reference 04).
4. A Word version only when Andrew asks for one (see below).

## Reference files

| File | Read when |
|---|---|
| `references/03-sector-research-guide.md` | Phase 1: sources, research steps, SWOT, questions, self-check, pull quote, archetypes |
| `references/01-content-schema.md` | Phase 2: the content JSON, the Legal example, field rules, placeholders |
| `references/02-building-from-the-master.md` | Phase 4: section map, what to change from the master, substitutions |
| `references/05-qa-checklist.md` | Phase 5: what the validator checks and the manual review |
| `references/04-capture-brief.md` | Phase 6: the capture brief and the Legal page's legacy tags |
| `assets/sector-registry.json` | Every build: accent colour, UTM campaign, audience badge, matrix term, proposed tag |

## Workflow

**Phase 0: intake.** Ask only what the request has not answered, one question at a time: the sector; who the readers are (principals, CEOs, boards); whether the lead magnet the form offers already exists; the month the content is current to.

**Phase 1: research.** Follow Reference 03. Web-search primary sources for six statistics, four regulatory obligations, the SWOT, six matrix rows, five questions and five self-check statements.

**Phase 2: content.** Fill the content JSON (Reference 01). Write tightly: each card says one thing, with no filler or repeated summaries. British English, hyphens never dashes, no banned words (`gps-ai-brand-qa` holds the list).

**Phase 3: facts and approval.**
- Run `gps-ai-content-verifier` on every statistic and claim; it hands dated claims to `citation-currency-checker`. Run `legislative-compliance-checker` on the four regulatory cards.
- Anything without a verified source becomes a bracketed placeholder (`[verified statistic needed: topic]`, `[source needed: claim]`), and the vignette stays `[real anonymised client story]` until Andrew supplies a real one with permission. Never invent a figure, quote or client.
- Show Andrew a short summary of the content and the open placeholders, and wait for his approval before building.

**Phase 4: build.** Copy the master to a working file and follow Reference 02: replace the Legal content with the sector's, apply the sector substitutions, and make every change in its Section 3 (current email chooser, approved bio, trust line, capture wiring left to its owner, hyphens, touch block, copyright line). Never edit the master itself.

**Phase 5: check.** Run `python3 scripts/validate-briefing.py <page>.html` (`--draft` while placeholders remain) and fix every failure; do the manual review in Reference 05; then run `gps-ai-brand-qa` Mode 1 and clear every auto-fail. If Andrew has no confirmed client story for the vignette, ask him whether to remove the vignette block so the page can pass; never invent one.

**Phase 6: hand-off and finish.**
- Write the capture brief (Reference 04) and hand it, with the page, to `netlify-diagnostic-app-builder` (function, deploy and live test, walked through with `founder-guided-golive`) and `mailchimp-journey-builder` (tag names and the Journey).
- If the lead magnet the form promises does not exist yet, hand it to `gps-ai-lead-magnet-builder`.
- Update the sector's row in `assets/sector-registry.json` (status, built date).
- Done means: the validator passes with no placeholders, brand QA reads READY, and the capture brief has gone to its owners. Give Andrew the page and one line on what happens next.

## Word version (only when asked)

Build it with `gps-ai-document-style-system` (its brand, components and document modules), from the same approved content JSON, in the same section order. Do not add styling of its own. Run that skill's verification block, then `gps-ai-brand-qa` Mode 2. The older Word generator in this skill was removed in v2.0 because it reproduced off-brand styling (its own colours and fonts, an old page-number pattern, a "confidential" header and an unapproved bio).

## Standards owned elsewhere

Point to these; never copy their values into a page from memory, because copies drift.

- Contact details, the bio forms, the email chooser and call-to-action rules: `gps-ai-contact-and-cta-standards` (SKILL.md Sections 1 to 5; Reference 02 for the chooser code). The bio comes from its Section 2, used whole.
- Tokens, Barlow, the analytics block, responsive and touch rules, the form trust line: `gps-ai-html-design-system`.
- House voice, banned words, signature phrases and the final check: `gps-ai-brand-qa`.
- Tag naming and the newsletter tag: `mailchimp-journey-builder`.
- C.L.A.R.I.T.Y. and other GPS-AI frameworks: `ai-transformation-consulting`.

## Sector accent colours

`assets/sector-registry.json` is the only list. Each sector has its own accent (used as `--sector`); no two active sectors share one. To add a sector, take a reserved row or add a row with a new accent that is distinct from the others and from GPS-AI navy, teal and amber, and that carries white text at 4.5:1 or more (about 5.5:1 if the page keeps its pale tinted cards on the accent; add it to `gps-ai-html-design-system` Section 4's role and sector table first), and record its UTM campaign (`<sector>-sector-briefing`) and proposed source tag (`source-<sector>-sector-briefing`).

## The live Legal page

The Legal briefing is live and stays exactly as it is until Andrew asks for it to be edited. Its capture uses tags from before v2.0 (`legal-governance-checklist` and `ai-business-newsletter`), recorded as legacy in the registry and Reference 04 so its Journey keeps working. When it is next edited, rebuild it with this skill's changes and hand its capture to `netlify-diagnostic-app-builder` for review.

## Scripts and assets

- `scripts/validate-briefing.py` checks a finished page (46 checks; Reference 05), reading the bio forms (needs Node) and the copyright line from the contact skill. Tested on 13 November 2026: the Legal master fails the 14 out-of-date items (old chooser, touch block, fading buttons, overflow hidden, dark areas in print, no focus ring, faint white text, Long form, Short form strip, badges, unsourced claims, copyright line, trust line, dashes), and placeholders fail unless `--draft` is given.
- `assets/legal-briefing-master.html` is the master design (exact copy of the live page).
- `assets/sector-registry.json` holds the sector rows.
- Removed in v2.0: the HTML shell generator (it produced placeholder CSS and pointed to a master that no longer existed; building from the master replaces it), the Word generator (off-brand), and the skill's own sign-up function, `netlify.toml` and Journey design (now owned by `netlify-diagnostic-app-builder` and `mailchimp-journey-builder`).

## Files

```
gps-ai-sector-briefing-builder/
├── SKILL.md
├── assets/
│   ├── legal-briefing-master.html     the master design (live Legal page, exact copy)
│   └── sector-registry.json           accents, UTM campaigns, badges, legacy and proposed tags
├── references/
│   ├── 01-content-schema.md
│   ├── 02-building-from-the-master.md
│   ├── 03-sector-research-guide.md
│   ├── 04-capture-brief.md
│   └── 05-qa-checklist.md
└── scripts/
    └── validate-briefing.py
```

## Skill record
- Version: 2.5 (13 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a full build (research through hand-off)
- Reviewed with: skill-optimiser v1.5 and one independent review, 13 Nov 2026 (website skills Stage 4 loose ends, part G); one independent review across the leftovers round for 2.5 (website skills set, Stage 4 loose ends, part L)
- Full history: Notion > Skills Register > gps-ai-sector-briefing-builder
- Recent changes (last 3):
  - 2.5 (13 Nov 2026): leftovers round: Reference 02 Section 3 gains items 12 (the design system's navy-and-white focus ring; the master has none) and 13 (white text .82 or more on navy, solid white on the sector colour and its gradients, amber labels there included, the gradient rule, Andrew, 13 Nov 2026; the master has 16 see-through rules, one inline footer link and five amber labels to fix); the validator checks both (46 checks, was 44; the Legal master, kept as the live-page record, now fails 14 known items, was 12)
  - 2.4 (13 Nov 2026): Sweep 5 (print and touch): the Legal master stays an exact copy of the live page (Andrew, 13 Nov 2026); Reference 02 Section 3 gains items 9 to 11 for new pages: no hover or tap state that fades with `opacity`, `overflow-x:clip` never `hidden`, and dark areas printed black on white, each pointing to `gps-ai-html-design-system`; the validator checks all three (44 checks, was 41; the Legal master now fails 12 known items, was 9)
  - 2.3 (13 Nov 2026): Sweep 4 (colour guides): the master's build rule says amber text on navy only, never on teal (2.4:1 fails), pointing to design system Section 4
