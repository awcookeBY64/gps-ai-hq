# Reference 02 - Building a page from the master
## gps-ai-sector-briefing-builder

Contents: 1 The master · 2 Section map · 3 What to change from the master · 4 Sector substitutions · 5 Fixed design rules · 6 Finish

Read in Phase 4, with the approved content JSON beside you.

## 1. The master

`assets/legal-briefing-master.html` is an exact copy of the live Legal briefing, recovered from Netlify on 11 October 2026. It holds the full CSS, layout, components and scripts every sector page shares, so new pages are built from it rather than reinvented.

- Never edit the asset. Copy it to a working file (for example `<sector>-briefing/index.html`) and build there.
- The live Legal page stays exactly as it is until Andrew asks for it to be edited. Several things in it are now out of date (Section 3); new pages fix them, and the Legal page gets the same fixes when it is next edited.
- Tokens, fonts and the analytics block in the master match `gps-ai-html-design-system` (Sections 2, 3 and 13) plus two sector tokens, `--sector` and `--sector-lt`. If the design system has changed since, its values win.

## 2. Section map

Order is fixed. Class names are as in the master; the right-hand column is the content JSON field (Reference 01).

| # | Section | Key classes | Content |
|---|---|---|---|
| 1 | Header | `site-header`, `header-tag` | `meta.sector_label`, `meta.date_label` |
| 2 | Hero | `hero-badge`, `hero-title`, `hero-subtitle`, `hero-cred-strip`, `hero-intro`, `archetype-box` / `archetype-item` x3, `how-to-use` | `meta.audience_badge`, `hero.*` |
| 3 | Stats | `stat-grid`, `stat-card` x6, `argument-block` | `stats[]`, `argument` |
| 4 | Regulatory snapshot | `reg-banner`, `reg-grid`, `reg-card` x4 | `regulatory.*` |
| 5 | Pull quote | `pull-quote` (left-border design) | `pull_quote.*` |
| 6 | SWOT | `swot-tabs`, `swot-panel` x4, `swot-item` x16 | `swot.*` |
| 7 | What this means for your clients | `client-impl-card` x3 | `client_layer.*` |
| 8 | Matrix | `matrix-table`, `badge-high` / `badge-med` / `badge-low` | `matrix.*` |
| 9 | Five questions | `acc-item` x5 (first open), `acc-num`, `acc-label` | `imperatives.*` |
| 10 | Self-check | `diagnostic-box`, `diag-q` x5, `#diagUrgent`, `#diagReview`, `#diagGood` | `diagnostic.*` |
| 11 | What good looks like | `transform-block`, `transform-marker` x4 | `transformation.*` |
| 12 | About the author | `andrew-block`, `andrew-vignette` | Long form (no badges), `bio.vignette` |
| 13 | Call to action and capture | `cta-box`, `btn-primary`, `btn-secondary`, `capture-wrap` | `cta.*`, `meta.lead_magnet*` |
| 14 | Next steps | `next-step-card` x4 | `next_steps.*` |
| 15 | Footer | `site-footer` | `sources` |

Scripts in the master: `CONTACT` and `CALENDLY` constants, SWOT tabs (`showSwot`), accordion (`toggleAcc`), self-check (`diagAnswer`, `showDiagResult`, which fires `gtag('event','diag_result',...)`), the old capture (`submitCapture`) and the old email chooser.

## 3. What to change from the master

Make every one of these in a new page. They are what the validator checks beyond structure.

1. **Email chooser.** The master builds an older chooser in JavaScript (an `emailModal` overlay with a bare `mailto:` option and a wrong Yahoo parameter). Replace its CSS, HTML and script with the current chooser from `gps-ai-contact-and-cta-standards` Reference 02 (`#email-overlay`, `.email-opt`, `openEmail()`, `openDefault()`, `copyEmail()`, `closeEmail()`). Keep the page's `openEmail(address, subject)` calls; write subjects with hyphens, following that reference's subject conventions.
2. **Bio.** Use the **Long** form from `gps-ai-contact-and-cta-standards` Section 2, whole (Andrew, 13 Nov 2026: the same form as the role briefing pages). In the author block: put the Long form in place of the first `andrew-bio` paragraph, as one paragraph; delete the second `andrew-bio` paragraph (the one after the vignette); keep `andrew-title-line`, which is the contact skill's title; keep the "In Practice" vignette (`bio.vignette`). Remove the credential badges (`cred-badges`) altogether, and with them the master's unsourced claims: the "rare in Australia" opening, the line calling ISO/IEC 42001 the only global standard referenced in 2026 APRA and ASIC letters, and the APRA and ASIC "aligned framework" badge. For the photo, put the pattern from the contact skill's Reference 04, section 2, inside `.andrew-avatar` (the `AC` fallback text plus `img.avatar-img` with the base64 photo, and its small fallback script), and give the avatar `position: relative; overflow: hidden`. The hero credential strip carries the name, then the **Short** form whole on one line, never fragments: `<span class="hero-cred-name">Andrew Cooke</span><span class="hero-cred-sep">·</span><span class="hero-cred-item">[Short form, one line]</span>`. Take both forms from the contact skill as they stand when you build (in code, `gps-ai-document-style-system` `scripts/bio.js`: `oneLine('long')`, `oneLine('short')`), with `&` written as `&amp;`; the validator compares them with the contact skill (line wrapping does not matter).
3. **Trust line under the form.** Use the wording owned by `gps-ai-html-design-system` (components 8.13), which reads: "Handled in accordance with the Australian Privacy Act 1988 and the Spam Act 2003. No spam. Unsubscribe any time."
4. **Capture wiring.** Keep the form's markup (`capture-wrap`) and its promise, but not the master's `submitCapture()` code or its tags: `netlify-diagnostic-app-builder` writes the function and the call to it from the capture brief (Reference 04), and the success message shows at once, per the design system's form-gate rule.
5. **Hyphens, not dashes,** in all visible text, including number ranges ("2026-2027"), headings, email subjects and the script's messages. British English throughout.
6. **Touch block.** The master has the 768px, 480px and print blocks but no touch block. Add `@media (hover: none) and (pointer: coarse)` from `gps-ai-html-design-system` `references/responsive.md` (7.10, and Section 12 for the full block), with the chooser's bottom sheet at 480px (7.9).
7. **Placeholders.** Any statistic, quote or story Andrew has not confirmed stays as a bracketed placeholder (Reference 01) until he decides; the validator blocks a final page that still has one.
8. **Copyright line.** The master's footer reads "© 2026 GPS-AI. All rights reserved." Replace that first line of `footer-copy` with the copyright default from `gps-ai-contact-and-cta-standards` Section 1, exactly as written there (nothing added), with the year of the page's date label, for example "© Andrew Cooke 2026" (Andrew, 13 Nov 2026). The validator reads the line from the contact skill and checks it.
9. **No fading buttons.** The master fades three buttons on hover with `opacity` (`.diag-cta`, `.btn-primary`, `.capture-submit`), which drops their text below the contrast mark. Use the hover and tap patterns from `gps-ai-html-design-system` (`references/components.md` buttons; `references/responsive.md` 7.10): a navy ring on amber buttons, a navy fill on teal or sector-coloured ones (Andrew, 13 Nov 2026). The form button's `:disabled` state uses a solid grey instead of its fade (`background:var(--muted)`; white text 4.8:1).
10. **Clip, never hidden.** The master sets `overflow-x:hidden` on `html` and `body`; use `overflow-x:clip` (`references/responsive.md` 7.7).
11. **Dark areas print black on white.** Printers usually drop dark backgrounds, leaving white or amber text near-invisible. In the print block, turn the hero, argument block, regulatory banner, transformation block, author block, CTA box, footer, matrix header row and the navy question numbers (`.hero`, `.argument-block`, `.reg-banner`, `.transform-block`, `.andrew-block`, `.cta-box`, `.site-footer`, `.matrix-table th`, `.acc-num`) white with black text, including everything inside them (for example `.hero *{color:#000 !important}`), and a thin grey border, as `references/responsive.md` 7.12 does for dark sections. Hiding an area in print (`display:none`) also passes.
12. **Focus ring.** The master has no focus style, so a keyboard user cannot see where they are. Add the accessibility base styles from `gps-ai-html-design-system` `references/components.md` 8.11: a navy ring with a white band on links, buttons, form fields and focusable `[tabindex]` elements. Never an amber ring (2.0:1 on white).
13. **White text strong enough.** The master uses see-through white text as faint as .4 (header tag, hero subtitle and credentials, vignette, web link, CTA process line, footer tagline, copyright and sources, and the inline style on the footer link), and see-through white on the sector colour and its gradients (hero intro, archetype items, regulatory banner, transformation text, CTA body). Follow `gps-ai-html-design-system` Section 4: on plain navy (header, argument block, author block, footer), .82 or more; on the sector colour and on gradients from navy into it (hero, including its archetype items; regulatory banner; transformation block; CTA box), solid white only (the gradient rule, Andrew, 13 Nov 2026). The amber labels there turn solid white too (hero badge, archetype titles, regulatory banner label, transformation labels and numbers): amber text is for plain navy only. The sector accent must carry white text at 4.5:1 or more (Section 4's role and sector table). See-through white stays fine for borders, dividers, tints and the separator dots between credentials.

## 4. Sector substitutions

From the content JSON and `assets/sector-registry.json`:

- `--sector` to the registry accent; `--sector-lt` to a pale tint of the same hue.
- Header tag, title and meta description: sector label and date label.
- `utm_campaign=` in the `CALENDLY` constant and on every booking link in the HTML: the registry's UTM campaign.
- Audience badge, matrix column term ("Practice Area", "Service Line" and so on), lead magnet name and promise.
- Self-check section label: "Where does your firm sit?" or the sector's word for an organisation.
- Every Legal-specific word, regulator and example. Search the finished page for "law", "legal", "firm", "partner" and "ASIC" to catch leftovers.

## 5. Fixed design rules

- How-to-use is one paragraph, never a numbered list.
- Stats keep the narrative order in Reference 01; each card names its source.
- SWOT colours are fixed across sectors (as in the master); the four tabs use the master's icons.
- Imperatives are questions, never directives; the first item is open.
- Each self-check result band has a booking link with the UTM campaign.
- Next steps read as a progression, not a menu; no "qualifying firms" wording.
- 30-minute sessions only; booking first, email second (`gps-ai-contact-and-cta-standards` Sections 1 and 3 to 5).
- Amber text on plain navy only: never on teal (2.4:1 fails), the sector colour or a gradient into it (`gps-ai-html-design-system` Section 4).

## 6. Finish

Run `python3 scripts/validate-briefing.py <page>.html` (add `--draft` while placeholders remain). On the Legal master it reports 14 failures, the out-of-date items in Section 3 (old chooser, touch block, fading buttons, overflow hidden, dark areas in print, no focus ring, faint white text, Long form, Short form strip, badges, unsourced claims, copyright line, trust line, dashes); a correct new page passes every check. Then do the manual review in Reference 05.
