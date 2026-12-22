# Nano Banana Prompt Guide

How to write section E of the prompt pack: one plain-language prompt that Andrew pastes into Nano Banana, Google's image model. Also covers the style block for a series and how to read an example image when matching a style.

Nano Banana takes a single written prompt. Write everything, including what to leave out, into that one prompt. Do not suggest tool settings; if Andrew mentions an option he can see in the tool, work with what he describes.

## Contents
1. What image models get wrong, and what follows from it
2. Prompt order
3. Writing the GPS-AI look into a prompt
4. Text that survives
5. Layouts that work
6. Canvas sizes
7. Series: keeping the style locked
8. Reading an example image
9. Common problems and fixes
10. Example prompt

---

## 1. What image models get wrong, and what follows from it

| Weakness | So the prompt... |
|---|---|
| Spelling inside the image, especially acronyms, dotted names and long text | Keeps text short, puts every visible word in quotation marks, and asks for it to be spelled exactly. Exact names are better as a Design build. |
| Crowded or overlapping layouts | Describes a simple grid with named sections and rough proportions. |
| Small text becomes unreadable | Asks for large, high-contrast text and limits the number of blocks. |
| Drift between similar prompts | Repeats the same style wording word for word every time (see section 7). |
| Plotting values accurately | Gives exact values as labels and keeps charts simple; exact proportions go to a Design build or `dataviz`. |
| Logos | Leaves an empty logo area; the real file is added afterwards. |

## 2. Prompt order

Write the prompt as short labelled paragraphs, in this order:

1. **Canvas:** orientation and exact pixel size ("A vertical infographic, 1080 x 1350 pixels").
2. **Overall style:** one descriptor ("clean, flat, modern corporate design with generous white space"). One style only; mixing descriptors causes drift.
3. **Layout:** the sections from top to bottom (or left to right) with rough proportions ("title band, top 15 per cent").
4. **Colours:** each colour by role, with its value and where it is used.
5. **Typography:** the font character, weights, and the size relationship (title about twice the body).
6. **Text:** every piece of visible text, in quotation marks, in reading order, labelled by section.
7. **Icons and graphics:** style, weight and colour, the same throughout.
8. **Finish:** whitespace, alignment, contrast.
9. **Leave out:** one closing sentence of what must not appear (see section 4).

## 3. Writing the GPS-AI look into a prompt

Read the current values from `gps-ai-html-design-system` (Sections 2 and 4) and write them in. Describe each by role:

```
Colours: deep navy [--navy value] for the title band, headers and dark panels;
teal [--teal value] for icons, highlights and the call to action;
amber [--amber value] only for numbers and labels sitting on navy panels;
white for numbers and labels on teal panels;
dark slate [--body value] for body text on white or pale grey [--light value] panels;
thin light grey [--rule value] dividers.
Typography: Barlow, a clean modern sans-serif; bold headings, regular body text.
```

Amber never sits on white or pale backgrounds, because it fails contrast there. Use danger red (from `gps-ai-brand-qa` visual check values) only for warnings and risks.

## 4. Text that survives

- Put each piece of visible text in quotation marks and add "spelled exactly as written".
- Keep text short: the word limits in SKILL.md exist because long text is where spelling fails.
- Place text in large, solid-coloured panels with generous padding. Text over photographs, gradients or busy graphics, small pointer labels, text wrapped around shapes, curved text and text in corners all fail more often.
- Ask for "crisp, sharp, correctly spelled, high-contrast text" in the typography paragraph.
- Close the prompt with one sentence such as: "Leave out: extra words, decorative text, misspellings, tiny labels, clutter, gradients, shadows, 3D effects, photographs of people and any colours not listed above."
- When more than about 60 words must appear, or a framework name must be exact, recommend a Design build instead.

## 5. Layouts that work

- Grids (2 x 2, 3 x 1, 1 x 3, up to 3 x 3), vertical stacks, horizontal rows, clear panels with borders or colour bands.
- Name each section and give it a share of the canvas.
- Avoid overlapping elements, irregular shapes, angled elements and free-form layouts.
- One title and 3 to 5 content blocks is the comfortable range for a single image.

## 6. Canvas sizes

| Use | Size in pixels | Notes |
|---|---|---|
| LinkedIn feed, portrait | 1080 x 1350 | Default for a LinkedIn infographic |
| LinkedIn feed, square | 1080 x 1080 | Quote images and stat cards |
| Email newsletter image | 600 wide, height to suit | Email clients show images about 600 pixels wide; give it alt text when placing it |
| A4 print, portrait | 2480 x 3508 | 300 dpi; keep 10 mm clear at the edges |
| Slide, 16:9 | 1920 x 1080 | For an image placed in a deck |

Platform sizes change from time to time. If Andrew names a different size, use his.

## 7. Series: keeping the style locked

Write the style once as a block (colours, typography, layout grammar, icons, finish), then paste exactly the same paragraphs into every prompt in the series. Only the text, section count and series number change. Do not adjust the style mid-series; if Andrew wants a change, change the block and regenerate the items already made.

## 8. Reading an example image

When matching an example's style, record each of these in the style block:

- **Hierarchy:** how many text levels; how the title is treated (band, centred, left-aligned, overlay).
- **Grid:** columns and rows, how sections are arranged, alignment.
- **Panels:** shapes, corner rounding, borders, dividers.
- **Colour roles:** the dominant colour, the accent, the neutrals, the text colour; which backgrounds the accent sits on.
- **Type character:** geometric, humanist or condensed; weights; case.
- **Icons and illustration:** line or filled, stroke weight, level of detail, colour.
- **Density:** sparse, balanced or dense; rough share of white space.
- **Charts:** flat or styled, labelled or not.
- **Finish:** flat, shadows, gradients or texture.

Give the confidence (High, Medium or Low) and list which elements are guesses. Where the source is inconsistent (for example two icon styles), ask Andrew which to follow.

## 9. Common problems and fixes

| Problem | Likely cause | Fix |
|---|---|---|
| Misspelled or garbled words | Too much text; text over graphics; dotted acronyms | Cut text, put it on solid panels, or move to a Design build |
| Cluttered layout | Too many elements; vague layout | Name the grid and sections; cut to 3 to 5 blocks |
| Colours off-brand | Colour names without values; extra colours invented | Give each colour by role with its value; list "any colours not listed" under leave out; check the result against the tokens |
| Inconsistent style across a series | Style wording varied between prompts | Paste the identical style paragraphs into every prompt |
| Text too small | No size relationship given; too much content | State "title about twice the body text, large readable body text"; cut content or enlarge the canvas |
| Chart looks wrong | Model invented proportions | Show values as labels; use a Design build or `dataviz` for accuracy |

## 10. Example prompt

A GPS-AI job aid (Process with failure modes), matching the section C example in SKILL.md; values in square brackets are read from the design system at the time of use, and the text comes from section C.

```
A vertical infographic, 1080 x 1350 pixels, clean flat modern corporate design with generous white space.

Layout: a navy title band across the top 15 per cent; three numbered step panels stacked below, each about 22 per cent of the height, on pale grey, each with a small "avoid" note at its foot; a thin footer strip at the bottom with a small source line on the left and an empty logo area on the right.

Colours: deep navy [--navy] for the title band and step numbers; teal [--teal] for icons and the step headings; amber [--amber] only for the step numbers inside navy circles; dark slate [--body] for body text on pale grey [--light] panels; danger red [danger red value] for the small "avoid" notes and their cross icons; thin light grey [--rule] dividers.

Typography: Barlow, a clean modern sans-serif. Bold headings, regular body text, title about twice the size of the body text. Crisp, sharp, correctly spelled, high-contrast text, spelled exactly as written.

Text, in order:
Title: "Using AI for Board Papers Safely"
Step 1 heading: "Strip names first". Body: "Remove client and staff names before pasting". Avoid note: "Pasting the full draft into a public tool"
Step 2 heading: "Ask for structure, not facts". Body: "Request headings and a summary of your own notes". Avoid note: "Asking AI for figures it cannot know"
Step 3 heading: "Check every figure". Body: "Match each number to its source document". Avoid note: "Trusting a number because it looks right"
Footer: "[source line]"

Icons: one simple teal line icon per step, same stroke weight and size, left of the heading.

Finish: grid-aligned, left-aligned text, 40 to 50 per cent white space, strong contrast.

Leave out: any other words, misspellings, tiny labels, clutter, gradients, shadows, 3D effects, photographs of people and any colours not listed above.
```
