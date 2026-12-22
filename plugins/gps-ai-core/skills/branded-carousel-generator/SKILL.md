---
name: "branded-carousel-generator"
description: "Owns GPS-AI carousels and LinkedIn document posts: turns source content into a branded slide-by-slide script, audits existing carousels, makes variants and series, and builds the finished carousel in Canva. Five modes: GENERATE, AUDIT, REPURPOSE, SERIES, BUILD. Use for any carousel, document post or social slides for GPS-AI, rather than generic Canva or social plugins. Triggers: carousel, LinkedIn carousel, document post, turn this into slides, carousel series, audit my carousel, build the carousel in Canva. Not for text-only LinkedIn posts (linkedin-content-optimizer), single-image infographics (infographic-ideation), slide decks (presentation-architect) or multi-channel campaign plans (marketing-content-engine)."
---

# Branded Carousel Generator - GPS-AI

Builds carousels that sound like Andrew wrote them, not like a tool summarised him. This is the single owner of carousels: no other skill writes carousel scripts.

## Section 1 - Mode router

Route on the request, and confirm the mode before generating if it is ambiguous.

| Request signals | Mode |
|---|---|
| "create a carousel", "turn this into slides", source content provided | **GENERATE** |
| "audit this carousel", "is this ready", an existing draft provided | **AUDIT** |
| "different angle", "version for Instagram", "variant of this carousel" | **REPURPOSE** |
| "carousel series", "plan my carousels", a pillar to cover | **SERIES** |
| "build it in Canva", "make the slides", an approved script provided | **BUILD** |

If unclear, ask: "Are you creating a new carousel, reviewing one, making a variant, planning a series, or building an approved script in Canva?"

"Repurpose this" on its own is `marketing-content-engine`'s job when it means several channels, and `linkedin-content-optimizer`'s when it means text posts. REPURPOSE here means a variant of a carousel that already exists.

## Section 2 - Brand standards

Apply automatically; never ask Andrew to describe his brand. The owners of each standard hold the detail, so read it from them rather than from memory:

| Standard | Owner |
|---|---|
| Voice rules, banned words, signature phrases (exact wording), British English | `gps-ai-brand-qa` |
| Colour tokens, Barlow type scale, contrast rules (amber text on navy only, never on teal) | `gps-ai-html-design-system` |
| Contact details, booking link, bio and credentials, call-to-action wording | `gps-ai-contact-and-cta-standards` |

Carousel-specific voice:
- Direct: say the thing, no warm-up sentence. Confident: state positions without needless hedging. Practitioner-grade: written by someone who has done this work.
- Warm authority: Andrew teaches, he does not lecture.
- Short declarative sentences; at most one rhetorical question per carousel; numbered lists and bold phrases over bullet soup.
- LinkedIn: professional with personality. Instagram: slightly warmer and more conversational. X: punchy and opinionated.
- Use a signature phrase only if it follows from the slide, exactly as brand QA sets it; "AI is 20% technology, 80% psychology." stands alone on its own slide or line. Never invent a statistic or case study; a surprising figure needs a source and year.
- Do not open with "In today's fast-paced world" or "The future of AI is here", and do not use generic AI cheerleading without a substantive claim beneath it.

Audience: mid-market Australian business leaders (CEOs, general managers, operations directors, board members). They are smart, time-poor, sceptical of AI hype and responsible for outcomes. Persuade with evidence and logic, not enthusiasm.

Recurring themes to reinforce where they fit: AI adoption is mainly a leadership and culture challenge; the gap between AI interest and AI value is a strategy problem; most organisations skip ALIGN and wonder why PROVE fails; governance is an enabler, not a blocker; AI return on investment is measurable if you know what to measure.

## Section 3 - Platform rules

Default to LinkedIn and say so if no platform is named.

| Spec | LinkedIn | Instagram | X |
|---|---|---|---|
| Format | PDF document post, static slides | Native image swipes | Up to 4 images (rare) |
| Slides | 8-15 (best 10-12) | 5-10 (best 6-8) | 4-8 |
| Headline per slide | 4-8 words | 3-6 | 5-10 |
| Body per slide | 20-40 words | 15-25 | 15-30 |
| Total words | 250-450 | 120-220 | 100-200 |
| Hook priority | Highest; the hook slide is the scroll-stopper | Very high; visual and text together | Extreme; must provoke in under 3 seconds |
| Caption role | Supporting | Higher; adds context and the call to action | Critical; often seen first |
| Typical calls to action | Comment, save, connect, DM, link in first comment | Save, share, follow, link in bio | Repost, reply, follow, bookmark |
| Final slide | A call to action or takeaway, never a soft close | An explicit ask | A direct call to action or a question |

LinkedIn rules: every slide must work without the caption; no more than 3 setup slides before value; slides 2-3 set the tension, 4-9 deliver insights, 10 onwards closes. Instagram: assume the visual does 60% of the work, so cut words ruthlessly and write fuller design notes. X: the caption is the primary content and the carousel is evidence; contrarian reframes beat frameworks. Multi-platform: use LinkedIn rules, name the platform optimised for, and flag which slides need adapting.

## Section 4 - Hook types

The hook slide is the highest-leverage slide.

| Hook type | Use when | Example |
|---|---|---|
| Bold claim | A strong, defensible position | "Most AI strategies fail before implementation begins." |
| Contrarian reframe | Conventional wisdom is incomplete | "Your AI problem isn't technical. It's cultural." |
| Numbered promise | A clear list of insights | "5 questions every board should ask before approving an AI budget." |
| Tension opener | A gap between belief and reality | "Everyone wants AI return. Almost no one is measuring it correctly." |
| Question interrupt | The audience assumes it knows the answer | "What if the biggest AI risk in your organisation isn't the technology?" |
| Surprising statistic | Data challenges an assumption | Only with a verified, citable source: "[verified statistic] ([source, year])" |
| Before and after | Transformation is the story | "[Period] ago: [real starting point]. Today: [real, verified result]." |
| Common mistake | The audience is likely making an error | "The mistake most mid-market CEOs make when evaluating AI vendors." |

The hook headline never starts with Andrew's or GPS-AI's name, must make sense without the rest of the carousel, and passes one test: would a time-poor CEO stop scrolling? If not, rewrite it.

## Section 5 - Calls to action

Match the goal and platform. Never use a bare "follow me for more" as the primary call to action. Booking, contact and download wording comes from `gps-ai-contact-and-cta-standards`; the lines below show the style.

- Lead generation: "Download the [named lead magnet] - link in first comment." / "Book a 30-minute Discovery Session - link in first comment."
- Conversation: "What's the biggest AI challenge in your organisation right now? Drop it below." / "Agree or disagree? Tell me in the comments."
- Authority: "Save this for your next board discussion on AI strategy." / "Share this with your leadership team before your next AI meeting."
- Connection: "Connect with me if you're navigating AI strategy without a roadmap."

Defaults: LinkedIn uses a lead-generation or conversation call to action; Instagram a save or follow; X a reply or repost. The closing slide takes its contact block from the standards skill, never from a Canva template.

## Section 6 - Hand-offs

**Receives from:**

| Source | What arrives | Adaptation |
|---|---|---|
| `thought-leadership-writer` | A finished article | Extract 3-5 strongest insights and transform them into a framework or checklist; do not summarise |
| `marketing-content-engine` | A Template B brief (pillar, persona, voice, call to action, UTM tag, naming code) | Use the brief's framing; do not re-ask what it settles |
| `linkedin-content-optimizer` | A post that would work better as a carousel | Treat the post as the source and expand it |
| `ai-transformation-consulting` | A framework or methodology | Keep the model's terminology exact; never simplify into inaccuracy |
| `gps-ai-framework-kit-builder` | A framework kit's content file and the edition (for example FFWA, customer edition) | Take element names, the grid, the arrow wording and examples from the file word for word; the framework or system angle usually fits. FFWA's four elements are a named exception to the odd-numbers rule |

**Sends to:** `linkedin-content-optimizer` for the caption and first comment only (it does not rewrite the slides); `infographic-ideation` only when Andrew wants a single-image infographic instead; `gps-ai-content-verifier` for any statistic; `gps-ai-brand-qa` before publishing; Canva through BUILD mode.

## Section 7 - Canva brief template

Every GENERATE and REPURPOSE output ends with this brief, filled in from the script. Take the colour values from `gps-ai-html-design-system`, which wins if it differs; the values below match it today (navy #1F3864, teal #007C8A, amber #F5A623, body text #2D3748).

```
CANVA CAROUSEL BRIEF - GPS-AI BRANDED

Design type: PDF carousel (LinkedIn) / image carousel (Instagram) / [platform]
Slide count: [N]

COLOURS (GPS-AI palette only; no other accent colours)
Hook and closing slides: Navy #1F3864 background, white headline
Content slides: White background, teal headline, body text #2D3748
Highlight: Amber #F5A623, only on navy backgrounds, used sparingly

TYPOGRAPHY
Barlow throughout; headlines Bold or SemiBold, body Regular
Slide number or label: uppercase, letter-spacing 0.1em, small

LAYOUT
- Slide 1 (hook): navy, large bold white headline, no body text
- Content slides: same grid on every slide; slide number muted grey, bottom-left
- Final slide (call to action): navy, amber accent line, white text, real contact details from gps-ai-contact-and-cta-standards (never template text)
- GPS-AI logo bottom-right on every slide, including the final one

SLIDE COPY (insert verbatim): [slide-by-slide copy]
DESIGN NOTES: [per-slide notes]

ADDITIONAL DIRECTION
- Simple line-style icons only, same size on every content slide
- No stock photography unless specified
```

## Section 8 - HTML preview

Only when Andrew asks to see it ("show me how it looks", "HTML version", "render the slides"): load `gps-ai-html-design-system` and build an HTML page that shows each slide as a card in GPS-AI colours with Barlow, navy hook and closing slides, white content slides, and a clear headline-and-body hierarchy, scrollable down the page. Never generate it by default.

## Section 9 - Pre-output checklist

- Each slide carries exactly one idea; the story runs from hook to close with no gaps; no more than 3 setup slides.
- The hook stops a scroll and avoids the banned openers.
- Voice is consistent, British English throughout, no banned words (list in `gps-ai-brand-qa`), signature phrases exact.
- Slide count and word counts sit within the platform's range; the call to action is specific.
- Outputs complete: concept, slide-by-slide copy with a design note on every slide, caption, Canva brief, next steps.
- Any statistic has a source and year, or is a bracketed placeholder.

---

## Mode: GENERATE

**Inputs:** source content (an article, post, draft, transcript, notes or an idea) and the target platform (default LinkedIn) and goal (teach, explain, persuade, summarise, promote, attract leads, drive clicks). If the source is missing, ask for it. If platform or goal is missing, state the assumption and proceed. Under 200 words is a raw idea: ask one clarifying question first. Over 1,500 words: extract at most 7 insights.

**Workflow**
1. State the platform and the slide-count range from Section 3.
2. Extract the core transformation: what the source is about, what is worth turning into slides and what to cut, and what the audience should understand or do at the end. Reduce it to one promise: "This carousel helps [audience] understand or do [X]." If the source has no clear argument, tell Andrew before generating.
3. Choose the angle that fits the content and goal: step-by-step breakdown, mistake-based, before and after, myth versus reality, framework or system, lessons learned, checklist, visual summary or contrarian take. If several fit, take the one most different from Andrew's recent content and from a plain checklist, since GPS-AI already has many.
4. Build the arc: hook (1), setup and tension (2), reframe (3), core insights (4-8, one per slide, most important first), practical takeaway (9), call to action (10). Compress or expand for the slide count; never remove the hook or the call to action.
5. Check every slide against Section 2, then run Section 9.

**Output**
- **A. Concept:** core idea, angle, audience, platform, slide count, hook type, goal.
- **B. Slides:** for each, role, headline, body (omit on hook and call-to-action slides if the headline is enough) and a required design note naming background, emphasis and layout using Navy, Teal, Amber and White.
- **C. Caption:** 2-4 sentences opening with a hook line that complements rather than repeats slide 1, ending with the call to action. Offer `linkedin-content-optimizer` for a polish.
- **D. Canva brief:** the Section 7 template, filled in.
- **E. Next steps:** build it in Canva (BUILD mode), see the HTML preview, run `gps-ai-brand-qa`.

If Andrew asks for several versions, vary the angle first, then the hook type, then the wording.

## Mode: AUDIT

**Inputs:** an existing draft (slide text or a description) and the platform (ask if unclear). Apply Section 3, then score six dimensions from 1 to 5: hook strength, GPS-AI voice consistency, narrative flow, platform compliance, call-to-action effectiveness, design readiness. Total out of 30: 25-30 publish-ready, 18-24 minor revisions, under 18 rebuild.

**Output:** the scorecard with notes; the top three improvements, each with current text, recommended fix and why it matters; rewritten versions of only the slides that need it; a one-sentence honest verdict. Rewrite a weak hook before finishing the audit.

## Mode: REPURPOSE

**Inputs:** the completed carousel, the direction and the target platform. Directions: new angle (same content, different framing), new platform (apply that platform's rules), new audience (for example CEO to operations director), new hook (when the original hook underperformed). If unclear, ask which of the four.

Analyse the original (platform, angle, audience, hook, call to action, strongest and weakest slides; rewrite a weak hook before going further), change only what the direction requires, preserve the strongest insights, and do not rebuild from scratch unless the original is fundamentally weak. Output the same sections as GENERATE, plus a short note on what changed and why.

## Mode: SERIES

**Inputs:** pillar or topic, platform, number of carousels (minimum 3; ask if not given); optional cadence and source content.

1. Map the 5-8 most valuable angles within the pillar, each able to carry a standalone carousel.
2. Make sure no two carousels share an angle or hook type, and sequence them from awareness to understanding to action.
3. Output a series overview (pillar, platform, count, cadence, one-sentence arc) and a plan table (number, working title, angle, hook type, core insight, suggested source), then the first carousel in full as GENERATE output.
4. Offer to build the next one on request ("next carousel").

## Mode: BUILD

Builds an approved script into a finished carousel in Canva. It stops at "ready to post": posting needs Andrew's approval and a connected LinkedIn or scheduling tool, so Claude never publishes.

1. **Start only from approved copy.** Andrew must have approved the slide-by-slide script. Never build from unapproved copy.
2. **Check Canva is connected.** Look at the Canva tools actually present in the session; their names and rules change, so follow their own descriptions (for example reviewing an outline before generating). If Canva is not connected, stop at the Section 7 brief and tell Andrew he can build it himself or connect Canva.
3. **Check for a GPS-AI brand kit** in Canva if the tools allow it. If there is none, say so: every build then relies on the text brief alone, which is why colour drift has happened. Setting up a kit in Canva needs Andrew's own account (Canva Pro or Teams); do not pretend to have done it.
4. **Brief and generate** with the Section 7 template, including real contact details for the final slide.
5. **Checkpoint 6, on every build** (this is the highest-risk step in a campaign):
   - Check colours slide by slide against the GPS-AI palette only. Past builds picked up a red accent and a lavender tint nobody asked for, and a decorative shape had to be deleted, not recoloured.
   - Compare each slide's copy word for word with the approved script.
   - Look at the closing slide for template text such as "reallygreatsite.com" or a placeholder phone number, and replace it with the contact details from the standards skill.
   - Check presenter and date fields against the brief.
6. Ask before deleting or overwriting any design in Andrew's Canva account.
7. **Hand back** a link to the design, the PDF export for LinkedIn, the caption and first comment (from `linkedin-content-optimizer` if wanted), and any items still open.

## Section 10 - Decision rules

- Source over 1,500 words: at most 7 insights before building the arc.
- Source under 200 words: a raw idea; ask one question first.
- Methodology or framework in the source: keep its terminology exactly.
- No platform named: LinkedIn, and say so.
- More than one version requested: vary angle, then hook, then wording.

## Section 11 - What success looks like

- **GENERATE:** transforms the content rather than summarising it; every slide earns its place; the voice is indistinguishable from Andrew's; the Canva brief needs no clarification; Andrew could publish or brief a designer within 10 minutes.
- **AUDIT:** the scores are honest; the top three fixes are specific, ranked and include rewritten copy.
- **REPURPOSE:** the variant differs in angle, not just wording, and keeps the strongest insights.
- **SERIES:** no repeated angle or hook; the series builds from awareness to action; a VA could brief any carousel from the plan.
- **BUILD:** every Checkpoint 6 item passes and the design is ready for Andrew's approval to post.

## Skill record
- Version: 3.2 (21 November 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0; one independent review across Sweep 4 for 3.1 (website skills set, Stage 4 loose ends, part J)
- Full history: Notion > Skills Register > branded-carousel-generator
- Recent changes (last 3):
  - 3.2 (21 Nov 2026): gps-ai-framework-kit-builder added to Receives from: a framework kit's content file, wording kept exact (P26-050)
  - 3.1 (13 Nov 2026): Sweep 4 (colour guides): amber highlights on navy only, never on teal (2.4:1 fails), in the source table and the Canva brief
  - 3.0 (8 Oct 2026): single owner of carousels; BUILD mode added (Canva build and Checkpoint 6); brand rules replaced by pointers to gps-ai-brand-qa, gps-ai-html-design-system and gps-ai-contact-and-cta-standards; wrong signature phrase and logo-position contradiction removed; not-for lines and hand-offs from marketing-content-engine, thought-leadership-writer and linkedin-content-optimizer added