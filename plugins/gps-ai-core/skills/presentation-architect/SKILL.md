---
name: "presentation-architect"
description: "Plans and builds presentations - the key message, narrative structure, slide-by-slide content, speaker notes and visuals - for board briefings, strategy decks, keynotes, conference talks, sales pitches, prospect and leave-behind decks, training sessions and online workshops, then produces the deck as a Claude Slides deck, a PowerPoint file or a Gamma presentation. Owns every Gamma build and the slide density rule. Use when Andrew asks to create, restructure or improve a presentation or slides; for any GPS-AI deck use this skill (GPS-AI voice comes from gps-ai-brand-qa), not brand-voice or the sales plugins. Not for planning a webinar or writing its slide script (use gps-ai-webinar-production-line, which hands the approved script here to build), a workshop package (use gps-ai-workshop-developer), reviewing an existing workshop (use gps-ai-workshop-review-rebuild), or editing a .pptx file's mechanics only (use pptx)."
---

# Presentation Architect

Builds presentations that make one idea land with one audience in the time available. The thinking comes first (message, story, slide plan), Andrew approves it, then the slides are written and built.

## Step 1 - Foundation

Take what the conversation or an upstream skill already provides (a strategy from `ai-transformation-consulting`, a business case from `roi-business-case-builder`, council findings from `decision-council`, a diagnostic from `gps-ai-diagnostic-analyser`), then ask Andrew one question at a time for what is missing:

- **Purpose**: inform, persuade, decide, train or inspire.
- **Audience**: who they are, what they already know, what they worry about, whether they decide.
- **Time**: total minutes, and whether there is Q&A.
- **Setting**: in person, online live, or recorded.
- **Format**: see Step 5. Ask only if it isn't clear.
- **Must-haves**: mandatory content, a client's template or brand, materials to draw on.

## Step 2 - Story

Choose the structure that suits the purpose (detail in `references/frameworks.md`):

| Structure | Best for |
|---|---|
| Pyramid principle (answer first) | Executives, boards, analytical audiences |
| Situation, complication, resolution | Problem-solving and recommendations |
| Duarte sparkline (what is versus what could be) | Persuading people to change |
| Why, what, how, next | Explaining and training |
| GPS-AI messaging | AI strategy, adoption and governance (`references/gps-ai-messaging.md`) |

Then define the **one message** the audience must remember, the sections that build to it, and where the audience will engage. Allow 1 to 2 minutes per content slide.

## Stop - Andrew approves the plan

Show the key message, the structure chosen and why, and a slide list (number, active title, one-line purpose, rough minutes). Ask Andrew to approve or change it, and wait before writing slide content. Rewriting a plan takes minutes; rewriting forty finished slides takes an hour.

## Step 3 - Slides

Every slide gets the core fields; add the optional ones only where they help.

```
SLIDE [n]: [Active title that states the point, not a label]
Purpose: [what this slide does in the story]
Content: [3 or 5 points at most; 3 when screen-sharing online]
Visual: [chart type and what it plots, diagram, image or layout]
Speaker notes: [what Andrew says, 2 to 4 sentences, ending with the segue]
Optional: evidence and source | objection answered | benefit | metaphor |
          engagement question | facilitator notes and timing | Online: [instruction]
```

For facilitated GPS-AI sessions, write speaker notes in the GPS-AI format: LEAD, TIME, PURPOSE, SAY (with `[click]` markers), SHOW AND CLICK, LAND IT, ASK THE ROOM, WHILE THEY WORK, IF ASKED, BRIDGE, SOURCE.

**Slide density rule: 3 or 5 points at most per slide, and 3 when the deck is screen-shared online.** This is the one rule for every GPS-AI deck. `gps-ai-workshop-developer`, `gps-ai-workshop-review-rebuild` and `gps-ai-brand-qa` point here instead of keeping their own.

Proven slide shapes (executive summary, recommendation, comparison, data insight) are in `references/consulting-patterns.md` and `assets/slide-layouts/common-patterns.md`. Chart choice, layout and typography are in `references/visual-design.md`.

**GPS-AI content** follows the house rules in `gps-ai-brand-qa` (British English, banned words, odd-numbered frameworks, hyphens, straight quotes). Contact details, the booking link and Andrew's bio come from `gps-ai-contact-and-cta-standards`; the Presentation bio form suits a title or introduction slide, and the closing slide carries the booking call to action.

**Andrew's introduction slide is the default.** In every deck Andrew presents himself (workshop, keynote, webinar, briefing, talk), slide 2 is the standard "Your facilitator today" slide, straight after the title slide. Leave it out only when Andrew says so, or when a host or MC introduces him and the deck has no room for it. Put it in the slide plan as slide 2 with 1 minute. Never write a new bio slide; reuse the master:
- **Master file:** `Documents\GPS-AI-Workspace\02_Context\Brand\GPS-AI-Intro-Slide-Andrew-Cooke_v01.pptx` (Notion: Voice & Brand > Standard Slides - Andrew Intro Slide; Google Drive copy linked there). Use the highest version number in that folder.
- **PowerPoint built here:** add the slide inside the deck build using the code in `02_Context\Brand\Intro-Slide-Source\Intro-Slide-Build-Script_v01.js`, keeping its fixed colours, fonts, links and speaker notes.
- **Andrew's own or a host's PowerPoint (for example a Mindshop deck):** tell him to paste the master after the title slide and choose Keep Source Formatting. If that deck is not 16:9, rebuild the slide at the deck's size.
- **Slides or Gamma deck:** rebuild it to the Standard intro slide spec in `gps-ai-document-style-system`.
If a client's own template is in use, keep the same content and order but follow that template's look.

## Step 4 - Online live sessions

When the deck will be screen-shared in a live Zoom, Teams or Meet session:
- No more than 3 content items per slide; body text 20pt or larger.
- Every timed activity slide shows an **Online:** line on the slide itself, naming the mechanism and action ("Online: type your three assumptions in the chat"), and a visual timer (an amber circle with the minutes, at the right edge; clock icon via `references/pptx-icon-integration.md`).
- The agenda slide carries a "By the end of this session..." outcomes line and one quiet participation line ("Mute when not speaking · Use chat for questions · Camera on if comfortable").
- Resource URLs at 18pt or larger (20pt where they are body text), per the `gps-ai-brand-qa` minimum.
- Before delivery: breakout rooms set up in the platform, and a chat monitor if more than 15 people attend.

Polls, chat and breakout design: `references/webinar-tactics.md`.

## Step 5 - Build the deck

| Andrew wants | Build with |
|---|---|
| Nothing specific (the default) | Claude's **Slides** type: GPS-AI's design system if one is listed, otherwise the GPS-AI slide types and colours from `gps-ai-document-style-system`. Andrew can edit it and download it as PowerPoint or PDF. |
| A PowerPoint file, or a deck that needs click-by-click builds or offline presenting | The `pptx` skill with `gps-ai-document-style-system` (slide types, colour signals, icons) and the build standards in `gps-ai-brand-qa` Mode 3B |
| Gamma | The Gamma connector, following the Gamma rules below |
| A framework kit's click-by-click slides (FFWA, a lens, or one of Andrew's frameworks) | `gps-ai-framework-kit-builder`: its engine builds them from the kit's content file, following the pattern below |
| A web presentation | The reveal.js starter in `assets/templates/web-presentation/` (GPS-AI colours and Barlow, copied from `gps-ai-html-design-system` Sections 2 and 3; colour pairs from its Section 4) |
| A client's own template or brand | That template; ask for it if it isn't attached |

**Click-by-click framework slides** (a PowerPoint built in code; proven on FFWA, P26-050). Build the framework one part per click: the elements first, then the arrows and connectors that link them, so the logic arrives in the order Andrew explains it. Name every shape for its click group (`b1_`, `b2_` and so on): shapes whose names contain `_c_` wipe in (arrows and connectors), everything else fades. If the notes master has no notes placeholder, copy one from a slide that has it, or the speaker notes are lost. Body text 20pt; 18pt only for labels (axis labels, arrow captions, small tags). Run `gps-ai-brand-qa` Mode 3C after every build.

A webinar or workshop skill that has written a paste-ready slide script (`gps-ai-webinar-production-line`, `gps-ai-workshop-developer`) hands the approved script to this step. Take the script as the content and do not rewrite it. If it breaks the slide density rule, send it back to the skill that wrote it, naming the slides.

## Gamma rules

This skill owns every Gamma build. The package skills write the script; this skill builds the deck.

- **Paste on-slide text only.** Anything pasted becomes slide content, so narration, design notes and slide-type labels stay out of the pasted text. Keep them in the script.
- **Preserve, then split.** Create new, paste in text, set Content to Preserve (not Generate) so Gamma keeps the wording, and split cards by Heading 1. When the source is a Word document, each slide title must carry the real Heading 1 style, because Gamma reads the style name. One Heading 1 per slide, so the card count equals the slide count.
- **Slide types are applied by hand.** Gamma will not infer them. Pick the theme, then apply the GPS-AI types from `gps-ai-document-style-system`: DARK (navy) for title, dividers and close; WHITE for instruction; AMBER for every timed participant activity. Open DARK, alternate WHITE and AMBER, close DARK.
- **Speaker notes do not travel.** Gamma turns pasted text into slide content, so there are no speaker notes in the paste. If the presenter needs notes in the file, build the PowerPoint version instead, or keep the narration in the script.
- **Card limits and credits.** The limits come from Andrew's Gamma plan. If a build is refused for card count, image model or credits, tell Andrew which limit applied; do not cut slides quietly.
- **Images and logos.** Use the graphics the script specifies, built from its generator prompts. The reverse logo goes on dark slides and the standard logo on light ones; the old white-badge workaround is retired. No stock photos that clone faces or could be mistaken for the facilitators.
- **Afterwards.** Run `gps-ai-brand-qa` Mode 5 on the content and view the deck for the visual checks (contrast, the 20pt minimum, and no amber text on white).

Keep the path `references/pptx-icon-integration.md` unchanged: `gps-ai-document-style-system` and the online rules above point to it.

## Step 6 - Check and hand back

1. Read the deck through once as the audience: does the one message land, does each slide earn its place, does the timing fit?
2. Render the deck and look at every slide.
3. For a PowerPoint file, run `gps-ai-brand-qa` Mode 3C (PowerPoint-safe gate), then Mode 3. For a Slides or Gamma deck, run brand QA Mode 5 on the content and view it for the visual checks.

Hand back the deck with one line on the key message and the total timing. If Andrew wants a video version, offer the route that fits: a report or dataset turned into a narrated video (`gps-ai-report-video-pipeline`), the slides with his own audio recording (`slide-narration-video-builder`), or a recorded talk to edit (`descript-video-producer`).

## Reference files

| File | Load when |
|---|---|
| `references/frameworks.md` | Choosing or applying a story structure |
| `references/gps-ai-messaging.md` | The deck is about AI strategy, adoption or governance |
| `references/consulting-patterns.md` | Executive summaries, recommendations, data stories |
| `references/visual-design.md` | Choosing charts, layouts, colour and type |
| `references/webinar-tactics.md` | Online sessions with polls, chat or breakouts |
| `references/pptx-icon-integration.md` | Adding icons to a PowerPoint build |
| `assets/slide-layouts/common-patterns.md` | Picking a layout for a slide |
| `assets/templates/powerpoint-setup-guide.md` | Setting up a non-GPS-AI PowerPoint template |

The `.pptx` template that earlier versions mentioned was never in the package; use the routes in Step 5. Where a reference file's guidance clashes with the GPS-AI rules here (for example a "3-6 bullets" rule, American spellings or the verb "leverage"), the GPS-AI rules win.

## Skill record
- Version: 2.5 (21 November 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0; one independent review across Sweep 4b for 2.4 (website skills set, Stage 4 loose ends, part K)
- Full history: Notion > Skills Register > presentation-architect
- Recent changes (last 3):
  - 2.5 (21 Nov 2026): click-by-click framework slide pattern (one part per click, `bN_` groups, `_c_` wipes for arrows and connectors, notes placeholder fix, 18pt for labels only) and a Step 5 route to gps-ai-framework-kit-builder (P26-050)
  - 2.4 (13 Nov 2026): Sweep 4b: the reveal.js web starter (`assets/templates/web-presentation/index.html`) now carries the design system's token block and Barlow font loading (verbatim copies) in place of its own navy `#003366`, blue `#0066CC` and orange `#FF8C42`; no amber text on white (the stat is navy, the highlight teal, amber stays a border); agenda of three items; em dash removed; its README says not to edit the tokens or swap themes, and why the responsive and analytics blocks are not added; Step 5 names the source
  - 2.3 (13 Nov 2026): Sweep 4 (colour guides): `references/pptx-icon-integration.md` points to the style system's current heading ("PowerPoint colour system", Icons) and design system Section 4, says its example type sizes are layout only (20pt minimum wins) and marks its colour block and icon rules as copies; Rule 1 no longer puts white icons on amber (2.0:1: navy instead); `references/visual-design.md` says the style system wins for GPS-AI decks