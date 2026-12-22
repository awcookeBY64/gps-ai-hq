# QC Checklist

Run at workflow step 6, after each series item, and when Andrew brings back an image from Nano Banana. Fix what fails before delivery and say what was changed in one line. If two requirements cannot both be met (for example "full detail" and "minimal text"), put the choice to Andrew as one question.

## Contents
1. Content
2. Hierarchy and legibility
3. Colour and contrast
4. Consistency
5. Numbers and charts
6. Prompt pack complete
7. The generated image
8. Brand check and hand-off

---

## 1. Content
- [ ] Every block within its word limit (or the calling skill's limit); framework names and signature phrases verbatim.
- [ ] One clear takeaway, suited to the audience and goal.
- [ ] Fragments rather than sentences; numerals and symbols; numbers rounded.
- [ ] Framework lists have 3, 5 or 7 items.
- [ ] Every number is from the source or Andrew, with its source kept; everything else is a bracketed placeholder; no added targets, benchmarks or causes.
- [ ] British English; hyphens, not dashes; straight quotes; no banned words (list in `gps-ai-brand-qa`).
- [ ] Contact and call-to-action lines from `gps-ai-contact-and-cta-standards`; testimonials have the client's permission.

## 2. Hierarchy and legibility
- [ ] Three text levels: title about twice body size, headers about one and a half times; bold headers, regular body.
- [ ] Most important element largest and highest contrast; the eye path is clear.
- [ ] Readable at phone width (about 375 pixels across) and as a small thumbnail.
- [ ] White space 40 to 50 per cent; the layout fits a simple grid.
- [ ] One icon style, weight and colour treatment throughout.

## 3. Colour and contrast
- [ ] GPS-AI work uses the design-system roles; client work uses its style block.
- [ ] Only safe combinations from `gps-ai-html-design-system` Section 4; amber text on navy only (amber on teal is 2.4:1 and fails).
- [ ] Colour is never the only signal (icons, shapes or labels as well); red and green never the only difference.
- [ ] Danger red only on warnings and risks.

## 4. Consistency
- [ ] One visual language: no mix of flat and 3D, line and filled icons.
- [ ] Series: the style paragraphs are identical in every prompt; canvas size, numbering and template family consistent; content builds in the approved order.
- [ ] Client style: palette, type character, spacing, icons and finish match the style block.

## 5. Numbers and charts
- [ ] The data was checked for dates, duplicates, gaps, outliers and units, and Andrew was told what was found.
- [ ] One headline number and no more than three supporting numbers.
- [ ] Exact values written as labels; currency and dates in the agreed format.
- [ ] Causes, forecasts and recommendations only where Andrew gave them, marked `[Andrew to confirm]`.
- [ ] Anything needing exact proportions offered as a Design build or sent to `dataviz`.

## 6. Prompt pack complete
- [ ] Parts A to F present and nothing extra.
- [ ] Section E gives the canvas size, one style descriptor, named sections, colours by role with current values, every visible word in quotation marks, and a closing "leave out" sentence.
- [ ] Logo area left empty in the layout.
- [ ] Section F lists every placeholder and what Andrew should check in the image.

## 7. The generated image
When Andrew brings back an image (or for a Design build, after rendering it):
- [ ] Every word spelled exactly, letter by letter for framework names, acronyms and Andrew's name.
- [ ] Every number matches section C.
- [ ] Colours match the roles; AI image generation can introduce off-brand accent colours even when briefed against them, so compare against the tokens.
- [ ] No extra words, invented labels or stray text.
- [ ] Logo area clear (or the real logo placed correctly).
- [ ] Quick tests: view it as a thumbnail; view it in greyscale (hierarchy still clear); give it five seconds (main point obvious); view it at phone width.

If the text is garbled after one retry with shorter text, recommend a Design build rather than repeated regeneration.

## 8. Brand check and hand-off
- [ ] `gps-ai-brand-qa` Mode 5 run on the text (for a Design build, view the artifact for the visual checks).
- [ ] Published numbers passed through `gps-ai-content-verifier`.
- [ ] Caption or post text, if needed, handed to `linkedin-content-optimizer`.
