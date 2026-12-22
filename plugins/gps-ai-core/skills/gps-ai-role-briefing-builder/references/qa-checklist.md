# QA checklist - Reference 03
## gps-ai-role-briefing-builder · template v3.4 (October 2026)

Every page passes the automated gate and the manual review below, then `gps-ai-brand-qa` Mode 1, before delivery or deployment.

## Automated gate (97 checks)

The gate is `qa(html, utm)` in `scripts/build_briefing.py`. It runs on every `build` and `selftest` and exits non-zero on any failure. To run it on its own:

```python
import importlib.util
spec = importlib.util.spec_from_file_location('bb', 'scripts/build_briefing.py')
bb = importlib.util.module_from_spec(spec); spec.loader.exec_module(bb)
html = open('<role>-ai-briefing.html', encoding='utf-8').read()
passed, failed = bb.qa(html, '<role>-briefing')
print(('PASS' if not failed else 'FAIL'), f'{len(passed)}/{len(passed)+len(failed)}')
for x in failed: print(' FAIL:', x)
```

What the checks cover:
- **Contacts and calls to action (10):** email, booking link and website; `CONTACT` object; no bare `mailto:`; 30-minute sessions, never 45; exactly five booking buttons; both inline buttons wired.
- **CLARITY (9):** the 7-card grid, the 7 fixed descriptions, no v1 remnants.
- **FFWA (2):** the `🏆 Wants` label and heading.
- **Core sections (19):** every template class present.
- **Andrew (2):** the Long bio whole and current, as read from `gps-ai-contact-and-cta-standards` Section 2 at build time, and no unsourced "rarity" claim.
- **Brand and analytics (11):** Barlow loaded and no other font, design-system tokens, no deprecated token names, GA4 and Clarity in `<head>` with the real IDs, the UTM slug, no hidden capture or email re-tag call, the caution colour from the status set (`--warn:#92400E`), the focus ring (navy with a white band, never amber; `gps-ai-html-design-system` components 8.11), and white text (.82 or more on plain navy; solid white, never see-through or amber, on the hero, CTA box and next-step cards, which sit on gradients; design system Section 4; a failure names the rules to fix).
- **Responsive and print (7):** 768px and 480px blocks, touch block, print block, `overflow-x:clip` and never `hidden`, no hover, tap or focus state that fades with `opacity`, dark areas (hero, CLARITY strip, footer, numbered circles) printed black on white.
- **v3 structures (11):** 10 self-check items with live score and aria-live, 3 quick wins, 6 leave-behind artefacts, mandate 6 plus board brief 4, 8 FAQs, sample table (3 rows, 4 scoped headers, scrollable region), jump row.
- **v3 wiring (14):** the 7 anchor ids; band links to #quick-wins (3), #how-we-help (2) and #faq-90day (2); scroll offset; reduced motion; FAQ deep-link opening; focus restore.
- **Page furniture (7):** `lang="en-AU"`, date stamp, v3.4 version line, old privacy footer line gone, the footer's copyright line (the copyright default from `gps-ai-contact-and-cta-standards` Section 1, exactly, with the page's year), share nudge, print hides the jump row and live score.
- **Integrity and house style (5):** no duplicate ids; British English in visible prose (programme, adviser, organisation); hyphens not dashes; straight quotes; balanced section, div and table-row tags.

Counting rule: count elements with `re.findall(r'class="name"', html)`, never `html.count('name')`, which also counts CSS selectors and false-fails. Prose checks strip `<style>`, `<script>` and `style="..."` first, so code spellings such as `align-items:center` are not flagged.

## Self-test (after any canonical or script edit)

```
python3 scripts/build_briefing.py selftest
```

Extracts the canonical's content, rebuilds it and requires byte-identity plus a full pass. If it fails, the build and extract pair has drifted from the canonical: fix that before building any role.

## Manual review (what the gate cannot see)

1. The accent trio reads well in the hero gradient, the CTA box and the stat and step colours, especially dark accents; the accent is in `gps-ai-html-design-system` Section 4's role and sector table with white text at 4.5:1 or more (about 5.5:1, since the next-step cards put a pale tint on it).
2. The accent is distinct from neighbouring roles (registry conflict notes).
3. Emoji render: badge, FFWA, SWOT, stakes.
4. All five booking buttons open the booking link with the right `utm_campaign`.
5. The email chooser opens, lists Gmail, Yahoo, Outlook, default app and copy, shows the right address, takes keyboard focus and returns it on close; on a phone it is a bottom sheet.
6. Jump-row links land with headings clear of the sticky nav.
7. Self-check: ticking updates the score; each band's link goes to the right place; the #faq-90day link opens that item.
8. Accordion: one open at a time; the longest answer is not clipped.
9. The sample table scrolls sideways on a phone and reads in greyscale print.
10. Content is true to the role from end to end; search the page for the cloned role's name and phrases so nothing leaked.
11. The mandate list is current Australian law for the role (`legislative-compliance-checker`).
12. Every stat names a source and year and has been through `gps-ai-content-verifier`; unsourced numbers are placeholders.
13. Print or PDF: nav, buttons and chooser hidden; jump row and live score hidden; footer credit line present; sections not split.
14. Phone at 480px or narrower: CLARITY in two columns, grids stacked, buttons full width, text at least 14px.
