---
name: "linkedin-content-optimizer"
description: "Writes and optimises LinkedIn posts for Andrew and GPS-AI from an article, talk, brief, idea or existing post, with hooks, formatting, call to action, hashtags and posting times; also LinkedIn story posts and profile copy. Use for every GPS-AI LinkedIn post, new or repurposed, rather than generic social plugins. Triggers: write a LinkedIn post, LinkedIn posts from this article, repurpose for LinkedIn, multiple angles, first comment, LinkedIn hook, LinkedIn profile. Not for carousels or document posts (use branded-carousel-generator), single-image infographics (infographic-ideation), articles (thought-leadership-writer) or content plans and multi-channel campaigns (marketing-content-engine)."
---

# LinkedIn Content Optimizer

Turns GPS-AI source material into LinkedIn posts that earn attention in the first two lines and give the reader something specific. It writes text posts, story posts and profile copy. Carousels belong to `branded-carousel-generator`; this skill only optimises their caption and first comment.

## Step 1 - Intake

Take what the conversation or a `marketing-content-engine` Template B brief already gives (persona, voice, call to action, UTM tag, naming code, pillar). Ask Andrew, one question at a time, only for what is missing.

- **Source**: an article, talk notes, a brief, an idea, or an existing post to refresh. Under 200 words of substance: ask for more context or work from a topic brief.
- **Voice**: Andrew's personal profile is first person, opinionated, practitioner authority. The GPS-AI company page is third person and solution-led. Confirm if unclear.
- **Extract** from the source: the core insight, supporting evidence, quotable lines, the tension it resolves and what the reader should do next.

## Step 2 - Choose angles and write variants

Write three variants by default (one hook post, one framework post, one story post), or the angles Andrew names. Up to five are available:

| Angle | Lead with | Best for | Brief's label |
|---|---|---|---|
| Insight | A surprising, sourced fact | Authority | Hook |
| Contrarian | A myth and the better path | Engagement | Hook |
| Question | A provocative question | Discussion | Hook |
| How-To | An actionable framework | Value | Framework |
| Story | A scenario or example | Connection | Story |

A client story needs the client's permission and anonymity by default. Do not use all five angles on every source; pick those the content supports.

## Step 3 - Format for LinkedIn

- Line 1 is the hook and finishes before about 210 characters, so it survives "see more". Line 2 is blank. Patterns are in `references/hooks-library.md`.
- Short paragraphs of one or two sentences; white space for mobile; one or two emojis at most, if any.
- Length: 120 to 220 words for every post (Andrew, 20 Dec 2026). Count words. Where a reference file gives other lengths, this line wins.
- No external link in the post body; put it in the first comment. Every first comment for Andrew's profile ends with the newsletter subscribe line from `gps-ai-contact-and-cta-standards` Section 6, with the `linkedin` tracking label (Andrew, 23 Nov 2026).
- Calls to action match the relationship: soft ("Curious what you think."), direct ("Drop your biggest challenge in the comments."), or a poll. Never "Comment 'YES'", "Agree?" with nothing behind it, or tag-fishing: LinkedIn treats these as engagement bait, and the LinkedIn post checklist rejects them (LI-R3). The booking call to action and contact wording come from `gps-ai-contact-and-cta-standards`.

## Step 4 - Voice and facts

- Voice calibration for each post type is in `references/voice-alignment.md`: confident, plain, outcomes before technology, challenge ideas not people, no vendor-speak, no fear without a way forward.
- Signature phrases: at most one per post, word for word, never shortened or reworded (brand QA treats an altered phrase as a fail). Choose from: "AI that works for people." / "Strategy over shopping lists." / "Problems first, platforms second." / "Build literacy before capability." / "Human-led AI, not AI-led humans." / "Cut through hype, remove overwhelm." / "AI is 20% technology, 80% psychology." The last one stands alone on its own line, never inside a sentence.
- British English. The banned words and house rules are in `gps-ai-brand-qa`.
- Every statistic needs a source and year. If Andrew has not supplied one, write the hook with a bracketed placeholder such as "[sourced statistic]" and say it needs `gps-ai-content-verifier`; never invent or reuse a figure from memory.

## Step 5 - Hashtags and timing

Six hashtags on every post (Andrew, 20 Dec 2026): always #GPSAI #business #ai, then three relevant to the post. Pick the three from: #AITransformation #AIGovernance #BusinessAI #Leadership #FutureOfWork #AIStrategy #ManufacturingAI #ProfessionalServices #LocalGovernment, or another tag that names the post's topic. Place them at the end of the post.

The audience is mostly on the east coast, so timing is given in Sydney/Melbourne time with the Perth time alongside. Perth is 2 hours behind Sydney, and 3 hours behind during daylight saving (early October to early April).

| Content type | Best days | Sydney/Melbourne | Perth (standard time / daylight saving) |
|---|---|---|---|
| Thought leadership | Tue-Thu | 7:30-8:30 AM | 5:30-6:30 AM / 4:30-5:30 AM |
| Framework posts | Tue, Thu | 8:00-9:00 AM | 6:00-7:00 AM / 5:00-6:00 AM |
| Engagement or poll | Mon, Fri | 12:00-1:00 PM | 10:00-11:00 AM / 9:00-10:00 AM |
| Story posts | Wed | 6:00-7:00 PM | 4:00-5:00 PM / 3:00-4:00 PM |

`references/high-performers.md` has a day-by-day variant; where the two differ, this table wins.

Hand over copy-paste ready for whichever scheduling tool Andrew uses. Posting needs his approval and a connected tool; this skill does not publish.

## Reference files

| File | Load when |
|---|---|
| `references/hooks-library.md` | Writing the hook (patterns by category) |
| `references/voice-alignment.md` | Calibrating tone for a post type, or checking a draft reads off-voice |
| `references/high-performers.md` | Choosing lengths, calls to action, topics or timing from past performance |
| `assets/examples/full-transformation-example.md` | Andrew wants to see a full article-to-posts run; statistics in it are placeholders |

## Output format

```
POST 1: [VARIANT NAME]
Angle: [insight / story / contrarian / question / how-to]   Words: [count]
Goal: [awareness / engagement / authority / conversion]

[READY-TO-COPY POST]

Hashtags: #GPSAI #business #ai #Tag1 #Tag2 #Tag3
Post: [Day] [time Sydney/Melbourne] ([time Perth])
First comment: [engagement prompt or link], then the newsletter subscribe line (contact standards Section 6)
```

After the last variant, add pull quotes only if asked, and only from material that did not come with its own: an article from `thought-leadership-writer` already arrives with three, so do not extract a second set. For a talk, transcript or existing post, pick the strongest lines and hand approved ones to `branded-carousel-generator` if a graphic is wanted. A request for "all 5 angles", "just contrarian and how-to" or "3 posts, varied lengths" is followed as stated. Offer `gps-ai-brand-qa` Mode 5 for a batch that is going to publish.

## Profile copy

For the headline, About section or Featured items: ask for the current text, write for the persona and pillar being targeted, and take the bio, credentials and booking line from `gps-ai-contact-and-cta-standards` instead of retyping them. The Featured section keeps the newsletter signup page, and the About section ends with the subscribe line, both with the `linkedin-profile` label (contact standards Section 6). Deliver as text in the reply. The banner image is a design job, not this skill's.

## Word document copy

If Andrew asks for the posts as a GPS-AI branded Word document (internal review, client sign-off or archive, not for posting), load `docx` and `gps-ai-document-style-system` and build it with that skill's components: one `h2` per post ("Post 1 of N"), the post as a single paragraph that keeps its line breaks, a divider between posts. Run that skill's verification block before delivering.

## Hand-offs

**Receives from:** `thought-leadership-writer` (articles with pull quotes), `marketing-content-engine` (Template B briefs and repurposing plans), `branded-carousel-generator` (a finished carousel, for its caption and first comment only), `case-study-producer` (a short case study brief with the client's permission status), `hormozi-growth-system` (social proof posts and the Core Four post rotation: problem-aware, framework, proof and behind-the-scenes), or direct paste.

**Sends to:** `branded-carousel-generator` when the best format is a carousel or document post; `gps-ai-content-verifier` for any statistic; `gps-ai-brand-qa` before publishing; `gps-ai-document-style-system` for the Word copy.

## Before handing back

- The hook stops the scroll and finishes before "see more".
- Short paragraphs, mobile-first, 120 to 220 words.
- Voice matches the profile (first person for Andrew, third person for the company page); no engagement bait.
- Any signature phrase is exact, and no more than one per post.
- No unsourced statistic.
- The call to action matches the post's goal and the relationship stage.
- Six hashtags: #GPSAI #business #ai plus three relevant to the post.

## Skill record
- Version: 2.5 (20 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0
- Full history: Notion > Skills Register > linkedin-content-optimizer
- Recent changes (last 3):
  - 2.5 (20 Dec 2026): length 120 to 220 words; six hashtags (#GPSAI #business #ai plus three relevant); "Comment YES" call to action removed as engagement bait (LinkedIn post checklist, Andrew 20 Dec 2026)
  - 2.4 (19 Dec 2026): Receives from adds hormozi-growth-system (portfolio review, two-way hand-offs)
  - 2.3 (23 Nov 2026): newsletter subscribe line ends every first comment on Andrew's profile, and the profile's Featured section and About section carry it, all from gps-ai-contact-and-cta-standards Section 6 (Andrew, 23 Nov 2026)