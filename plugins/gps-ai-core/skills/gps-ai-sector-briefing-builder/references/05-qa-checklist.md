# Reference 05 - QA checklist
## gps-ai-sector-briefing-builder

Read in Phase 5. A page is ready when the validator passes, the manual review is done and `gps-ai-brand-qa` Mode 1 reads READY.

## Automated check

```bash
python3 scripts/validate-briefing.py <sector>-briefing/index.html          # final page
python3 scripts/validate-briefing.py <sector>-briefing/index.html --draft  # while placeholders remain
```

46 checks (45 with `--draft`; one fewer if the bio cannot be read, which shows as its own failure). Exit code 0 means all passed. The bio checks read the contact skill through `gps-ai-document-style-system` `scripts/bio.js`, so Node must be available (the Claude app's workspace has it).

- **Contact and calls to action (8):** email address; booking link at least five times; a UTM campaign on every booking link and the `CALENDLY` constant; website; no bare `mailto:`; `openEmail()` used; 30-minute sessions only; the current email chooser from `gps-ai-contact-and-cta-standards` Reference 02.
- **Analytics, brand and responsive (15):** GA4 and Clarity in `<head>` with the design-system IDs; Barlow only; design-system tokens plus `--sector`; `lang="en-AU"`; 768px, 480px and print blocks; the touch block; no hover, tap or focus state that fades with `opacity`; `overflow-x:clip`, never `hidden`; print turns the dark areas black on white; the focus ring (navy with a white band, never amber; Reference 02, Section 3, item 12); white text (.82 or more on navy; solid white, never see-through or amber, on the sector colour and its gradients; item 13; a failure names the rules to fix); the self-check result event.
- **Structure (14):** hero badge and credential strip; three archetypes; one-paragraph how-to-use; six stats; argument block; four regulatory cards; four SWOT tabs with 16 items; three client cards; a matrix of six or more rows; five questions; five self-check statements with three result bands; four decisions; four next steps; no "qualifying firms" wording.
- **Bio (4):** the author block carries the Long form and the hero strip the Short form, each whole and as the contact skill has them now; no credential badges; none of the removed unsourced claims (Reference 02, Section 3).
- **Copyright (1):** the first line of the footer is the copyright default from `gps-ai-contact-and-cta-standards` Section 1, exactly, with the year of the page's date label (read from the contact skill when the check runs; Reference 02, Section 3, item 8).
- **Capture form, page side (1):** the design-system trust line under the form.
- **House style (3, or 2 with `--draft`):** hyphens not dashes in visible text; British English sweep; no placeholders left.

The validator does not check the capture function or deploy (`netlify-diagnostic-app-builder` validates those), or voice and banned words (`gps-ai-brand-qa`). On the Legal master it reports 14 failures, which are exactly the out-of-date items new pages must fix (old chooser, touch block, fading buttons, overflow hidden, dark areas in print, no focus ring, faint white text, Long form, Short form strip, badges, unsourced claims, copyright line, trust line, dashes).

## Manual review

1. **Facts:** every stat and dated claim has been through `gps-ai-content-verifier` (and `citation-currency-checker` for dates); the regulatory cards through `legislative-compliance-checker`. Sources are listed in the footer.
2. **Stats sequence:** the six numbers tell the story: adoption, gap, exposure, demand, ROI, urgency.
3. **Five questions** are provocations, not directives.
4. **Vignette** is a real, confirmed, anonymised client story, or still a placeholder.
5. **Weaknesses item 3** is the right cultural tension for this sector.
6. **Opportunities item 2,** the client advisory angle, is developed properly; it is the highest-value idea on the page.
7. **Archetypes** match the real principal types in this sector.
8. **Pull quote bridge** sets up the quote correctly.
9. **Four decisions** fit this sector's journey.
10. **Leftovers:** no Legal-specific words, regulators or examples remain (search for "law", "legal", "firm", "partner", "ASIC").
11. **Phone and print:** check at 375px and 768px wide; the chooser is a bottom sheet on a phone; print shows all content with buttons hidden.

## Word version (only when Andrew asks)

Built with `gps-ai-document-style-system`, so it inherits its fonts, colours, page numbers, cover, signature and booking blocks. Run that skill's verification block after the build, then `gps-ai-brand-qa` Mode 2. This skill adds no Word styling and no Word checks of its own.
