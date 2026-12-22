# Template spec - Reference 01
## gps-ai-role-briefing-builder · template v3.4 (October 2026)

Read this only when changing or repairing the canonical template. Building a role page never needs it: `scripts/build_briefing.py build` does that.

The canonical, `assets/it-manager-ai-briefing.html`, is the literal template. Its CSS and JavaScript live only there (no copies here, because copies drift). This file records the structure, what may vary per role, what is fixed, and the content rules learned from v3.0 to v3.4.

A finished page is one self-contained HTML file (about 63 KB) with no external JavaScript other than the GA4 and Clarity tags.

## Section order (exact)

```
nav > hero (+ date stamp) > jump row + summary + stats > research > SELF-CHECK >
FFWA > help steps + CLARITY (id=how-we-help) > mandate (+ triage intro, + inline CTA) >
QUICK WINS > SWOT (+ inline CTA) > stakes > imperatives > BOARD BRIEF >
scenarios > Andrew > LEAVE-BEHIND (+ sample artefact table) > CTA box (+ share nudge) >
FAQ x8 (one item id=faq-90day) > email chooser > footer (+ version line) >
PDF button > script
```

Capitalised sections were added in v3. Fixed counts (enforced by the gate): stats 3, research 4, self-check 10, FFWA 5 per list, help 6, mandate 6, quick wins 3, SWOT 4 per cell, imperatives 5, board brief 4, scenarios 3, leave-behind 6, sample table rows 3, next steps 3, FAQ 8.

## Look and brand (v3.4)

- Tokens, Barlow and the analytics block come from `gps-ai-html-design-system` (Section 2 tokens, Section 3 fonts, Section 13 analytics). The page copies the token values without the design system's comment lines, so the file stays hyphen-only.
- Role colour is an extension of the design-system tokens: `--role`, `--role-mid`, `--role-lt` (the accent trio in `role-registry.md`). Status colours are `--good`, `--warn`, `--bad` and their light tints; the three text colours are copies of the status set owned by `gps-ai-html-design-system` Section 4 (good `#047857`, caution `#92400E`, problem `#B91C1C`). The deprecated names `--primary`, `--accent`, `--text`, `--border` and `--surface` are gone; the gate fails a page that uses them.
- Buttons: amber with navy text on dark backgrounds (nav, hero, SWOT bar, CTA box); teal with white text on light backgrounds (mandate bar). CLARITY letters are amber on navy. Amber never sits on a light background.
- `html` and `body` carry `overflow-x:clip`, never `hidden` (`gps-ai-html-design-system` `references/responsive.md` 7.7; brand QA G8): hidden turns `body` into a scroll container and the sticky nav stops sticking.
- Tap, hover and print follow `gps-ai-html-design-system` `references/responsive.md` (7.10 touch, 7.12 print): no state fades with `opacity` (amber buttons get a navy ring, teal buttons turn navy, the see-through hero button gets a white border and underline), and the print block turns the hero, CLARITY strip, footer and numbered circles black on white.
- Contrast and focus follow `gps-ai-html-design-system` (Section 4 and components 8.11): see-through white text on plain navy at .82 or more (CLARITY strip, footer); solid white on the hero and CTA box, which fade from navy into the role colour, headings included (the gradient rule; amber text is for plain navy only); the role colour must carry white text at 4.5:1 or more (Section 4's role and sector table); the focus ring is navy with a white band on links, buttons, form fields and focusable `[tabindex]` elements.
- Narrative text is 14px or larger, rising to 15px on phones. The 480px block also turns the email chooser into a bottom sheet and stacks every call-to-action button full width; the touch block sets 44px targets.
- Inline token styles became classes in v3.4 (`hero-date`, `tight-top`, `inline-cta`, `inline-cta-text`, `share-nudge`, `footer-version`). The only inline styles left are the email chooser's icon colours, which come from `gps-ai-contact-and-cta-standards` Reference 02.

## Per-role variables

Everything in `scripts/role-content-template.json` (45 fields). `examples/it-manager.content.json` fills every one. The accent trio is `a`, `am`, `al`. v3.4 removed `teal_lt` (the chooser hover now uses design-system tokens) and `tag` (role pages no longer carry a capture or re-tag call).

**Fixed, never change per role:** the 7 CLARITY card descriptions; the Andrew block after the role bridge sentence (the approved Long bio from `gps-ai-contact-and-cta-standards` Section 2, used whole; each build fills it from the contact skill, and when that form changes selftest flags the canonical: copy the current form in and run selftest again); both inline call-to-action bars; the self-check heading, intro, score bands and script messages (their #quick-wins, #faq-90day and #how-we-help links are wired); the jump-row labels; the quick-wins and leave-behind headings and intros; the sample-table title and "illustrative" note; the share-nudge sentence around `peer_label`; the email chooser; the footer structure, whose first line is the copyright default from `gps-ai-contact-and-cta-standards` Section 1, exactly as written there, with the year of the page's "current as at" date (each build fills it; when the default changes, selftest flags the canonical: copy the new line in and run selftest again); all class names; all JavaScript.

## Content rules

1. **Sourced, dated stats only.** Every stat names its source and year and is checked before use: `gps-ai-content-verifier` first, which hands dated claims to `citation-currency-checker`. A number that cannot be sourced becomes a `[verified statistic needed: topic]` placeholder until Andrew decides.
2. **No duplicated stats on one screen.** Research cards add information; they do not repeat the stats strip.
3. **Vendor claims:** frame any risk in the sample table as the organisation's unreviewed configuration ("your retention settings have not yet been reviewed"), never as a named product's flaw.
4. **Near-term scenario tense:** the first scenario reads as already emerging, not prediction, when its year is within about 18 months of `current_as_at`.
5. **No unagreed promises:** no maintenance cadences ("reviewed quarterly") unless Andrew chose them.
6. **Mandate accuracy:** the six obligations are current Australian law for the role; check them with `legislative-compliance-checker`.
7. **Every self-check band links somewhere:** low to #quick-wins, mid to #faq-90day, high to #how-we-help.
8. **Anchors** sit on `<section>` tags; the blanket `[id]{scroll-margin-top}` rule protects them, and smooth scroll respects `prefers-reduced-motion`.
9. **Sample table accessibility:** `scope="col"` on headers; the scrolling wrapper keeps `tabindex="0" role="region"` and an aria-label.
10. **House style:** British English (programme, organisation, adviser); hyphens, never em or en dashes; straight quotes; `lang="en-AU"`.
11. **Contact and calls to action:** the `CONTACT` object is the single source of the email, booking link and website; every email link opens the chooser through `openEmail()`, never a bare `mailto:`; 30-minute sessions; exactly five booking buttons.
12. **Structure:** imperatives are `.imp-item` divs, never `<ol><li>`; the FFWA fourth quadrant is labelled `🏆 Wants` (class `.ffwa-card.wins` kept as the functional name; FFWA is owned by `ai-transformation-consulting`).

## Changing the canonical

1. Edit `assets/it-manager-ai-briefing.html` (or the region map in the script).
2. Run `python3 scripts/build_briefing.py selftest`. It must report byte-identical and a full pass.
3. Rebuild `examples/it-manager.content.json` from the canonical with `extract`, then confirm `build` on it reproduces the canonical byte for byte.
4. Raise the template version in the footer anchor, the gate and every reference that names it.
