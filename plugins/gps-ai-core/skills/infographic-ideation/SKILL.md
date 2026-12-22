---
name: "infographic-ideation"
description: "Plans single-image infographics, cheat sheets, job aids, one-pagers, quote images and poster-style visuals in the GPS-AI look, as a Nano Banana prompt pack (content blocks, hierarchy, image prompt) or a Design build when exact wording matters. Also covers series in one style, long reports or transcripts, matching an example's style, client style blocks and simple charts inside an infographic. Triggers: infographic, cheat sheet, job aid, one-pager, poster-style visual, infographic series, turn this report into infographics, match this style. Not for carousels or LinkedIn document posts (branded-carousel-generator), real charts, plots or dashboards (dataviz), multi-page documents or logos. For GPS-AI visuals use this and gps-ai-html-design-system, not design-skills:design-elevation."
---

# Infographic Ideation

Turns source material into a single-image infographic plan, in the GPS-AI look unless Andrew supplies a client brand, and hands Andrew a prompt pack he pastes into Nano Banana (Google's image model). It also covers a series of infographics, long sources, matching an example's style, client style blocks and simple charts inside an infographic.

Andrew is not technical and makes infographics only now and then. Give him the finished pack and one plain next step; keep the working out of view.

**Scope.** Deliver what was asked, at the scope asked. If a better route exists (for example a Design build because a framework name must be spelled exactly), say so in one sentence, then carry on as asked unless he switches. Stop when the pack or build is delivered and checked. When he asks for ideas, give ideas rather than a finished pack.

## Use this, not

| Request | Goes to |
|---|---|
| Carousel, LinkedIn document post, or several quotes as one swipeable post | `branded-carousel-generator` |
| A real chart, plot or dashboard, or a chart for a document, deck or board paper | `dataviz`; `data:create-viz` for a chart image; `data:build-dashboard` or the Dashboard type for dashboards |
| Multi-page document, or a cheat sheet or checklist Andrew wants to edit as text | Claude Docs type; branded Word via `gps-ai-document-style-system`; lead magnets via `gps-ai-lead-magnet-builder` |
| Slide deck | `presentation-architect` |
| Logo or brand identity | Out of scope |
| Caption or post text to go with the image | `linkedin-content-optimizer` |

For GPS-AI visuals use this skill and `gps-ai-html-design-system`, not `design-skills:design-elevation`, `canvas-design` or `frontend-design`.

## Questions to Andrew

Ask one question at a time, and only when the answer cannot be inferred. Audience, goal and template usually follow from the source and the request. The question most often needed is where the infographic will be used, when the request does not say. If the source has fewer than about 50 words, ask once whether to add more, make a stat card or quote image, or combine it with related content.

## Workflow: one infographic

1. **Read** the source and the request. If another skill sent a spec, treat it as the brief (see Receives from).
2. **Choose the template.** Name the goal: Teach, Decide, Align, Persuade or Summarise. Read that section of `references/template-library.md` and pick the template that fits the content's shape. Note one alternative.
3. **Write the content blocks** within the limits below.
4. **Apply the look:** the GPS-AI default, or the client style block Andrew supplied.
5. **Write the prompt pack** in the format below, using `references/nano-banana-prompt-guide.md` for section E.
6. **Check** against `references/qc-checklist.md` and fix what fails. Run `gps-ai-brand-qa` Mode 5 on the text before delivery.
7. **Deliver** the pack in the reply, with one line telling Andrew to paste section E into Nano Banana. Offer a Design build when the conditions below apply.

## Content blocks

| Block | Max words |
|---|---|
| Title | 8 |
| Section header | 5 |
| Body text (per block) | 15 |
| Data label | 3 |
| Callout or quote | 20 |

- Write fragments, not sentences: "Check every figure against its source", not "You should make sure that you check each of the figures against the source document".
- Use numerals and symbols (3, 40%, $2M) and round hard (3.7M, not 3,682,451).
- Framework names and signature phrases go in verbatim and are exempt from the limits. Take framework names from `gps-ai-brand-qa` (`references/content-checklist.md` Section B) and `ai-transformation-consulting/references/gps-ai-frameworks.md`; signature phrases from `gps-ai-brand-qa`.
- Lists of pillars, steps or principles that present a framework have 3, 5 or 7 items. Factual counts are exempt.
- British English, hyphens rather than dashes, straight quotes. Contact lines and Andrew's name and title come from `gps-ai-contact-and-cta-standards`.
- When a calling skill sets its own sections or word limits, its limits win.

Example of section C for a job aid (Process with failure modes):

```
TITLE (H1): "Using AI for Board Papers Safely"
STEP 1 (H2): "Strip names first"
  Body: "Remove client and staff names before pasting"
  Mistake: "Pasting the full draft into a public tool"
STEP 2 (H2): "Ask for structure, not facts"
  Body: "Request headings and a summary of your own notes"
  Mistake: "Asking AI for figures it cannot know"
STEP 3 (H2): "Check every figure"
  Body: "Match each number to its source document"
  Mistake: "Trusting a number because it looks right"
FOOTER (label): "[source line]" | logo area
```

**Statistics.** Use only numbers that are in the source or that Andrew supplies, and keep their source. Any other number becomes a bracketed placeholder, for example `[statistic - source needed]`. Never add context the source does not state (a target, benchmark, comparison or cause): write `[context needed]` instead. Numbers going into published work pass through `gps-ai-content-verifier`, which hands dated claims to `citation-currency-checker`.

## Hierarchy and layout

- Three text levels plus labels: title, section headers, body. Title about twice the body size, headers about one and a half times; bold headers, regular body.
- Readable when the image is shown at phone width (about 375 pixels across) and as a small thumbnail.
- Whitespace 40 to 50 per cent. If content fills more than 60 per cent, cut content or enlarge the canvas.
- Simple grids: if the layout cannot be described as a 3 x 3 grid, simplify it.
- The most important element is the largest and has the highest contrast.
- One icon style and weight throughout. Never rely on colour alone to carry meaning; pair it with an icon, shape or label.

## The GPS-AI default look

Read `gps-ai-html-design-system` Sections 2 and 4 at the time of use and write the current values into the prompt. This skill holds token names only, so a colour change there flows through.

| Role | Token | Use |
|---|---|---|
| Primary | `--navy` | Title band, headers, dark panels |
| Secondary | `--teal` | Highlights, icons, call to action |
| Accent | `--amber` | Numbers and labels on navy only; never on white, light or teal backgrounds (teal panels take white) |
| Text | `--body` | Body text on white or `--light` |
| Panels | `--light`, `--navy-lt` | Section backgrounds |
| Dividers | `--rule` | Lines between sections |
| Risk | danger red, from `gps-ai-brand-qa` visual check values | Warnings and risks only |

- **Type:** Barlow (`--font-primary`). An image model may not honour a font name, so describe it ("Barlow, a clean modern sans-serif") and check the result.
- **Contrast:** use only the safe combinations in the design system's Section 4 (AA as the minimum).
- **Finish:** flat, clean, generous whitespace, line icons of one weight, no 3D, no stock-photo people unless Andrew asks.
- **Logo:** image models cannot reproduce it faithfully. Leave a clear logo area in the layout and add the real file afterwards: `gps-ai-webinar-production-line/assets/gpsai-logo-tight.png` on light backgrounds, `gpsai-logo-reverse-tight.png` on dark. A Design build can place the file directly.
- **Client brand** only when Andrew supplies it: a style block, a brand guide, or an example he says is the client's own.

## The prompt pack

Every single infographic is delivered as these six parts and nothing more:

- **A. Summary:** title, one-line hook, audience and goal, where it will be used and the canvas size.
- **B. Template:** the template, why it fits, and one alternative.
- **C. Content blocks:** copy-ready, in reading order, each labelled with its level.
- **D. Layout:** canvas in pixels, sections with rough proportions, hierarchy, whitespace, icon style, logo area.
- **E. Nano Banana prompt:** one plain-language prompt built as the guide sets out, with every piece of visible text in quotation marks and the colour values written in.
- **F. To confirm:** placeholders, unverified numbers and anything Andrew should check in the generated image.

## When to offer a Design build

Offer Claude's Design artifact type, as one question, when:
- exact wording matters: framework names and acronyms (image models can garble a name such as C.L.A.R.I.T.Y.), signature phrases, more than about 60 words of text, or numbers that must read exactly;
- Andrew wants to edit the infographic himself;
- a chart needs accurate proportions;
- a calling skill sends a text-dense one-page spec.

To build: start with the Artifact tool's quickstart (intent "design"), apply the GPS-AI tokens and Barlow from `gps-ai-html-design-system`, place the real logo file, then render it and look at it as the check before `gps-ai-brand-qa`. Check the Design type's export options at the time rather than promising a file format.

## Series: three or more in one style

1. **Plan first.** Show Andrew the count, the order and a title and one-line point for each item. Build nothing until he approves the list.
2. **Lock one style block** (the GPS-AI look unless it is client work), stated once at the top. Only content changes from item to item, so the set reads as one.
3. **Keep the frame steady:** same canvas size, consistent numbering ("1 of 5"), and the same template family where the content allows.
4. **Build item 1 in full and get his sign-off,** then the rest. For a long series, deliver in groups and say how far through you are.
5. **Deliver** the series plan plus one pack per item, each pointing to the shared style block. For five or more items, offer one Claude Docs document holding them all. No zip unless he asks.

Captions and posting times go to `linkedin-content-optimizer`; a whole campaign plan belongs to `marketing-content-engine`. Carousel series belong to `branded-carousel-generator`.

## Long source: over about 1,000 words, or a transcript

1. Split the source at its natural headings or topic shifts, one topic per infographic. A source that makes one point stays one infographic, however long it is.
2. For each topic, pull the key points, the statistics exactly as written with their source, and quotes exactly as spoken with the speaker's name (20 words or fewer; mark any trimming with an ellipsis).
3. Flag what will not work as an infographic: legal or standards wording that must stay exact, dense technical specifications, and narrative that depends on its story. Suggest leaving these in the document or giving them a one-line pointer.
4. Show Andrew a plain topic list: title, the one-line point, the suggested template, and any flags. Keep structured working notes to yourself.
5. After he approves, run the single or series workflow.

Quotes for LinkedIn posts go to `linkedin-content-optimizer`; meeting write-ups to `meeting-intelligence`.

## Matching an example style

When Andrew uploads an example and asks to match its look:
1. Check the image is clear enough. If it is small or blurred, say which parts will be guesses.
2. Read it with the checklist in `references/nano-banana-prompt-guide.md` (Reading an example image).
3. Write a style block (format below) with a confidence of High, Medium or Low and the list of guessed elements.
4. Describe type by character ("condensed bold sans-serif, similar to Barlow Condensed") rather than claiming a font name the image does not show.
5. For GPS-AI work based on another organisation's example, borrow the layout and structure and apply the GPS-AI look. Never copy another organisation's logo, name or distinctive brand marks. For client work from the client's own material, use their colours too.

## Client styles: the style block

There is no saved store between chats. Write the style out as a short block Andrew can keep (for example on a Notion page with his brand material) and paste back next time. Offer it once: "Would you like a style block to keep for next time?"

```
STYLE BLOCK - [client or style name] - [date]
Source: [example image / brand guide / Andrew]
Colours: primary [name and value] for [use]; secondary [...]; accent [...] (on which backgrounds); text [...]; background [...]
Type: headings [character or font, weight]; body [...]
Layout: [grid, section style, corners, dividers, whitespace]
Icons: [style, weight, colour]
Finish: [flat, shadows, texture]
Rules: [for example: accent only on dark backgrounds]
Confidence: [High / Medium / Low; guessed elements]
```

When Andrew pastes a block back, use it in place of the GPS-AI look. If it is incomplete, fill the gaps from the GPS-AI look and say which. GPS-AI itself never needs a stored block, because its look is read from the design system each time. To check whether a finished piece is on-brand: GPS-AI work goes to `gps-ai-brand-qa`; client work is compared with its block using the QC checklist.

## Numbers and simple charts inside an infographic

Anything that needs a real chart goes to `dataviz` (see Use this, not). Inside an infographic:
1. Look at the data yourself first: dates, duplicates, gaps, outliers and units. Tell Andrew what you found, one line each, before choosing what to show.
2. Show one headline number and at most three supporting numbers.
3. Pick a simple shape: a big number; bars (seven or fewer) to compare; a line for change over time; a single part-of-whole bar or donut for a share; a before-and-after pair.
4. Round the numbers. Australian dollars by default ($), A$ for overseas readers; dates as "Mar 2026" or "Q1 2026".
5. State only what the data shows. Causes, forecasts and recommendations appear only when Andrew gives them, marked `[Andrew to confirm]`.
6. Put the exact values in the prompt as labels. Image models do not draw proportions accurately, so when proportions must be exact, offer a Design build or hand the chart to `dataviz`.

## Receives from

| Caller | What it sends | Handling |
|---|---|---|
| `case-study-producer` | One-page spec with set sections and word limits, or a quote-card brief from a client testimonial | One-pager: keep its sections and limits; it is text-dense, so recommend a Design build. Quote card: one approved quote, used word for word, with the client's permission |
| `marketing-content-engine` | Article summary visual (LinkedIn and email); quote images from talks or testimonials | Visual one-pager template; one quote image per quote, logo added afterwards; testimonials only with the client's permission |
| `gtm-strategy-mastery`, `hormozi-growth-system` | Positioning maps, funnel maps, visual scorecards | Matching template; plotted positions or a radar chart of real scores need a Design build or `dataviz` |
| `gps-ai-framework-kit-builder` | A framework kit's content file and the edition (for example FFWA, customer edition) | Element names, the grid and the arrow wording come from the content file, word for word. FFWA's four elements are a named exception to the odd-numbers rule. Framework names must read exactly, so recommend a Design build |
| `branded-carousel-generator`, `thought-leadership-writer`, `technical-research-translator`, `personal-course-developer`, `gps-ai-toolkit-builder`, `gps-ai-strategy-roadmap-generator` and others | A topic, findings, a framework or a job aid | Single workflow |

## Changing a pack

- **Simpler:** cut blocks by a third to a half, add whitespace, enlarge the type and icons.
- **More detail:** add callouts or panels, still within the word limits.
- **Different style:** rewrite the look and section E only; keep content and layout.
- **Different template:** reflow the content into the new shape and keep the core message.
- **Different channel:** change the canvas size and adjust the density to suit.

## References

- `references/template-library.md`: read at workflow step 2, only the section for the goal. Contains 31 templates, including stat card and quote image.
- `references/nano-banana-prompt-guide.md`: read when writing section E, a series style block, or a style match.
- `references/qc-checklist.md`: read at workflow step 6, after each series item, and when Andrew brings back a generated image.

## Skill record
- Version: 2.3 (21 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a series of more than seven items or a very long source
- Reviewed with: skill-optimiser v1.1 (Batch 13); one independent review across Sweep 4 for 2.2 (website skills set, Stage 4 loose ends, part J)
- Full history: Notion > Skills Register > infographic-ideation
- Recent changes (last 3):
  - 2.3 (21 Nov 2026): gps-ai-framework-kit-builder added to Receives from: it sends a framework kit's content file; wording taken word for word; Design build recommended (P26-050)
  - 2.2 (13 Nov 2026): Sweep 4 (colour guides): amber is for numbers and labels on navy only, never on teal (2.4:1 fails), in the colour table, the QC checklist and the image prompt guide (teal panels take white)
  - 2.1 (11 Oct 2026): case-study-producer quote-card brief added to Receives from (Batch 14 tidy-up)