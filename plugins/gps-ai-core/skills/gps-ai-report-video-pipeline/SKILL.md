---
name: "gps-ai-report-video-pipeline"
description: "Turns a report, survey, dataset, article or other body of information into a short (150-300 second) narrated video with slides, an AI voice made in Descript and closed captions, for GPS-AI clients, internal or board audiences, or public thought leadership. Use for: turn a report into a video, video summary of a report, survey or dataset, article to video, diagnostic or advisory video, AI Readiness video, video from a docx, narrated report summary, LinkedIn video summarising a survey, white-label video for a non-GPS-AI audience. Asks audience and purpose first and never assumes GPS-AI branding. Orchestrates gps-ai-document-style-system, gps-ai-contact-and-cta-standards (GPS-AI-branded runs only), descript-video-producer and slide-narration-video-builder rather than duplicating them. Not for recorded talking-head or screen-recording video (use descript-video-producer), slides plus an existing voiceover (use slide-narration-video-builder), or when no video is wanted (use presentation-architect)."
---

# GPS-AI Report-to-Video Pipeline

Turns any report, survey, dataset, or body of information into a short,
narrated video. Originally validated end to end (July 2026) against a real
AI Readiness Advisory report, with real Descript AI voice narration, real GPS-AI branded slides, and embedded closed
captions; widened (July 2026) to any source and any audience via
`audience_brief` (see MODE 1.5).

**Core principle carried over from every GPS-AI skill:** "AI is 20%
technology, 80% psychology." For client and internal/board runs, the
video should feel like Andrew speaking directly to the audience about
their specific results - not a generic report-to-slides conversion. For
public/thought-leadership runs, the same philosophy applies in GPS-AI's
third-person voice (see MODE 1.5's `voice_person`).

**Success metric:** Andrew (or a client-facing automation) can go from
any source material to a delivered MP4 using only this skill and its
dependencies, for any audience, with a single manual handoff step for
voice audio (see MODE 4 - VOICE).

---

## Dependencies - load before producing output

| Skill | What it provides |
|---|---|
| `gps-ai-document-style-system` | Brand colours, slide types and R/A/G colour semantics - GPS-AI-branded runs |
| `gps-ai-contact-and-cta-standards` | Canonical contact block, Calendly URL, CTA copy - GPS-AI-branded runs |
| `descript-video-producer` | Script pacing (word counts) and AI voice conventions in Descript |
| `slide-narration-video-builder` | The ffmpeg assembly engine (Mode B, per-slide clips), the house timing and the logo rule - this skill hands off to it rather than re-implementing it |

Brand values come from `gps-ai-document-style-system`, the single source of
truth. The chart script carries a copy of the colour values for matplotlib;
keep it in step with the style system if that ever changes.

---

## Duration standard

**Target: 150-300 seconds (2:30-5:00) for a full nine-slide run -
thinner sources that legitimately need fewer slides may run under this
floor; don't pad narration to hit it (see MODE 1.5).** This replaced an
earlier informal 2-4 minute target - the wider floor exists specifically
to leave room for genuine analytical insight (patterns, not just scores)
rather than a rushed highlights reel. Word budget at ~130 words/minute:
roughly 325-650 words of narration for a full nine-slide run, excluding
on-screen-only text (see Model Glossary, below).

Do not treat the extra time as room to slow down or pad narration -
treat it as room for more *substance* (see MODE 2).

---

## MODE 1 - INGEST

**Multi-source, multi-file input is supported.** The pipeline takes:

1. **Primary source(s)** (required) - one or more of:
   - A GPS-AI-generated report: a branded `.docx`, a Docs document, or
     the Sheets model behind it (for example from
     `gps-ai-diagnostic-analyser` or `roi-business-case-builder`).
     Prefer a structured source (the Sheets model or a JSON file) when
     one exists.
   - An external report or PDF (industry report, government/ABS data
     release, third-party research).
   - A survey export (Google Forms, Microsoft Forms, SurveyMonkey, or a
     raw CSV of responses).
   - A raw dataset (CSV/XLSX) with no accompanying narrative - see
     MODE 2 for how findings get derived from this case.
   - Free-form information - notes, transcripts, briefing documents.
   Fall back to parsing native text (`pandoc -t markdown file.docx`, PDF
   text extraction) when no structured source exists.
   If more than one primary source is supplied, do not ask about
   priority here; MODE 1.5 asks it with the other intake questions.
2. **Supporting files** (optional) - additional data, charts, or images
   to pull into the slides. These feed the VISUALS stage specifically,
   not the narrative - the primary source(s) remain the single source of
   the script's content and findings.

Visual sourcing priority order (MODE 3): report's own embedded charts/
graphics → supplied supporting files → auto-generated fallback.

---

## MODE 1.5 - AUDIENCE & BRIEF

Before drafting anything, check `conversation_search`/`recent_chats` for
established audience or tone precedent on this client or topic; fall
back to GPS-AI methodology defaults and this skill's embedded standards
if nothing relevant turns up.

Then ask whatever isn't already covered by context, **one question at a
time**, in this order:

- **Source priority** (only if MODE 1 returned more than one primary
  source) - which one takes priority if they conflict. If unanswered
  when the run needs to proceed: the most recently supplied primary
  source wins; a supporting file never overrides a primary source
  regardless of recency. If two primary sources arrived simultaneously
  with no stated priority, ask once more - if still unanswered, prefer
  whichever source most directly bears on the purpose named below.
- **Audience** - who exactly, and what decision or action they should
  take after watching. Four audience types are supported: client,
  internal, board, public/thought-leadership.
- **Purpose** - inform, persuade, board governance, diagnostic reveal,
  thought leadership, or other.
- **Tone** - GPS-AI calm-authority default, or does this audience need
  something else.
- **Confidentiality** - for public/thought-leadership runs specifically,
  confirm nothing client-identifying carries over unless the client has
  approved reuse.
- **Slide/length target** - ceiling of 9 slides; thinner source material
  may legitimately need fewer. Running under the 150-300s duration floor
  on a thin source is correct, not a defect to pad against.
- **Branding** - GPS-AI default (apply `gps-ai-document-style-system`
  tokens and, for GPS-AI-branded runs, the
  `gps-ai-contact-and-cta-standards` block) or white-label (overrides the
  source material's own branding; the final slide closes plainly -
  "thanks for watching" / where to learn more - unless Andrew specifies
  a substitute; MODE 5 must skip the GPS-AI logo overlay entirely for
  these runs - see MODE 5).

Store all of this as `audience_brief`, including a resolved
`voice_person` field:

- **Second person, direct address** ("Andrew, this is your...") for
  **client, internal, and board** runs - all bounded, known-audience
  contexts, consistent with how GPS-AI already treats internal and board
  documents (directly addressed, not distributed anonymously).
- **Third person**, GPS-AI thought-leadership voice ("Leaders face...")
  for **public/thought-leadership** runs only, per GPS-AI brand
  standards. Never address a public audience as if they were a named
  client.

Every later mode reads from `audience_brief` rather than re-asking or
re-deriving. Note: MODE 1.5's audience/purpose/tone questions are a
video/narration-scoped subset of what `presentation-architect`'s
"Establish Foundation" step covers - if the run also needs a standalone
deck (not just this video), hand off to presentation-architect for the
fuller framework selection rather than duplicating it here.

---

## MODE 2 - SCRIPT

**Quality bar:** Insight, not transcription. Never restate source
material verbatim - synthesise.

If the primary source is a raw dataset with no accompanying narrative,
first derive candidate findings (patterns, notable stats, comparisons)
before selecting among them.

**Insight-selection** - for each candidate finding, weigh: materiality
(does it change what the audience believes or does), decision-relevance
(does it bear on the decision named in `audience_brief`), contrast (does
it defy or sharpen an expectation), evidential strength (well-supported
by the source, not a stretch), and actionability. Keep 3-5 headline
insights - more than five and the audience retains none. *Example: a
score dropping from 6 to 4 is material; a score of 4 that surprises the
audience because they expected 7 is contrast - both can matter, but for
different reasons.*

Every script must still include, where the source supports it:

1. **Personalisation** - `client_name` from the source's own metadata,
   used in the title slide and spoken in the opening line, for client
   runs only.
2. **The audience's own qualitative words**, if the source has them
   (survey open text, "Your Concerns and Opportunities" sections) - the
   most resonant material, and it earns its slot regardless of audience
   type.
3. **Real analytical synthesis** - patterns, tensions, insight - distinct
   from restating findings.
4. **Top priorities, framed as WHAT not HOW** - never prescriptive
   methodology.
5. **A concrete forward marker** - a named timeframe/target, when the
   source specifies one.

**Script format:** British English, direct, no hedging. Paragraphs ≤3
sentences. `[SPEAKER DIRECTIONS]` in square brackets. `{SLIDE/B-ROLL
CUES}` in curly brackets. Mark the whole script ⚡ (AI voice).
Voice person per `audience_brief.voice_person` (MODE 1.5) - never
default to second person for a public run.

**Structure** - WHY → WHAT → HOW → NEXT, flexed to content and the
confirmed slide target (ceiling 9 - never padded to fill it):

| # | Beat | Content |
|---|---|---|
| 1 | Title/context | Why this matters now; `client_name` for client runs, omitted for public/thought-leadership |
| 2 | Purpose/scope | Brief - only if it aids credibility for this audience |
| 3-6 | Key findings | One insight per slide, its strongest supporting evidence (3-4 slides) |
| 7 | Implications | Synthesis - patterns, tensions, risk/opportunity, not a restatement of findings |
| 8 | Recommendations | Top priorities, WHAT not HOW |
| 9 | Next step / CTA | Per the branding rule in MODE 1.5; include the forward marker if the source specifies one |

State the derived slide structure back to Andrew in one sentence before
drafting full narration for every slide.

**Output schema per slide:** `slide_number`, `slide_type` (DARK/WHITE/
AMBER, GPS-AI-branded runs only), `headline`, `on_screen_text`,
`visual_cue`, `narration_script`, `word_count`, `caption_notes`.

---

## MODE 3 - VISUALS

Read `references/chart-standards.md` before building any chart.

Key rules (all validated against a real overlap bug found July 2026):
- **R/A/G colour coding**: GPS-AI's existing brand tokens already are a
  Red/Amber/Green-equivalent system - Danger Red = Low/Not Ready, Amber =
  Medium/Emerging-Developing, Teal = High/Ready-Leading. Do not invent a
  separate green; map onto these existing tokens.
- **No overlapping labels.** Reserve headroom above/below the plot area
  for reference-line labels and legends - never place them on the axis
  itself. Verify with `textlength` before finalising, not by eye alone.
- **CTA button/text width**: always verify `textlength(text) < box_width`
  before rendering - the full Calendly URL is wider than it looks at a
  glance and has overflowed a button in testing before.

Slide type palette (from `gps-ai-document-style-system`): DARK for
title/section-dividers/CTA, WHITE for content/insight, AMBER for
action/priority content only (never for calm analytical content).

---

## MODE 3.5 - MODEL GLOSSARY (on-screen only, never narrated)

When a report references one of GPS-AI's proprietary frameworks, a brief
descriptor can appear as small, unobtrusive on-screen caption text -
context without clutter. This is NEVER spoken in narration.

Read `references/model-glossary.md` for the full list and rules,
including a naming-collision disambiguation rule (PROVE the
ALIGN-PROVE-SCALE stage vs. P.R.O.V.E. the separate model). **Only
ALIGN-PROVE-SCALE and the 5-Point Human Check have verified descriptors
(October 2026)** - every other entry is a placeholder pending Andrew's
confirmation of exact wording. Never invent descriptor copy for an unverified framework; ask
Andrew for the exact text first, the same way you would decline to
invent an attribution.

---

## MODE 4 - VOICE (Descript AI voice)

Real, working process - validated July 2026, not theoretical:

0. Follow `descript-video-producer`'s Descript guard rails: before
   generating, tell Andrew how many clips will be voiced (this spends AI
   credits) and that publishing creates share links, and get one yes for
   both.

1. Create/target a Descript project via `prompt_project_agent`
   (`project_name` for new, `project_id` for existing).
2. Instruct the agent explicitly: name each clip, give the exact script
   text per clip, name the AI speaker (Andrew's voice clone, e.g. "Andrew
   Cooke 2026"),
   audio-only, natural pacing at commas/full stops.
3. **Credit efficiency**: when only some beats changed from a prior
   generation, tell the agent explicitly which clips are unchanged
   ("do not touch Clips 1, 2...") and only request the new/changed ones.
   This roughly halved cost in testing.
4. `wait_for_job` on the returned `job_id`. Check `result.status` -
   `"error": "Insufficient AI credits"` is a real, observed failure mode.
   Surface the `upgrade_url` to Andrew directly if this happens; do not
   retry blindly.
5. `publish_project` each composition (`media_type: "Audio"`) to get a
   `share_url` and `download_url`.
6. **Known limitation (confirmed July 2026)**: Claude cannot download the
   `download_url` or `share_url` files itself; the fetch tool rejects
   Descript's links. Retest only if the tools change.
7. **Handoff**: present all `share_url`s to Andrew and ask him to
   download and upload the files back into the conversation. This is
   the one manual step in an otherwise automated pipeline. There is no
   automatic relay, and GPS-AI does not use Zapier; don't propose building
   one unless Andrew asks.

---

## MODE 5 - ASSEMBLE

Hand off to `slide-narration-video-builder` Mode B (per-slide clips) -
do not re-implement the ffmpeg pipeline here.

**House timing** (owned by `slide-narration-video-builder`): lead-in 2.5 s,
gap 2.0 s, switch 1.0 s into the gap, unless Andrew set other values for
this video. Use `compute_timeline.py` and `segments_from_durations()` from
that skill, and pass the mode, timing and branding with the hand-off so it
doesn't re-ask.

**Branding handoff:** pass `audience_brief.branding` through explicitly.
For GPS-AI-branded runs, follow `slide-narration-video-builder`'s logo
rule (standard or reverse logo chosen from the slide corners, the white
badge only as a last resort). For white-label
runs, instruct `slide-narration-video-builder` to skip the logo overlay
entirely, or substitute a different logo if Andrew supplies one - do not
composite the GPS-AI logo without checking `audience_brief.branding`
first.

---

## MODE 6 - CAPTIONS

Two deliverables, always both:
1. A proper **closed-caption track embedded in the MP4** (`mov_text`
   codec, muxed as a soft subtitle stream with `language=eng`,
   `title="English (CC)"`) - toggleable, not burned in.
2. A sidecar `.srt` file.

When no Descript transcript is available (the normal case for Mode B
per-clip AI voice audio), distribute caption cues proportionally by word
count across each clip's known duration - this is more reliable than
whole-video estimation since each clip's duration is exact.

---

## MODE 7 - QA & DELIVER

1. Spot-check frames a few tenths of a second either side of every
   slide transition before presenting (per `slide-narration-video-builder`
   standard practice).
2. Route through `gps-ai-brand-qa` before final client delivery -
   GPS-AI-branded runs only.
3. Naming: `[Client-or-Topic]_[ReportType]_DRAFT_v[N]_[change].mp4` -
   never silently overwrite a prior draft. When the final is saved to
   Andrew's workspace, rename it to `gps-ai-filing-system` naming.

---

## Anti-patterns - what this skill must NOT do

- Do not restate source content verbatim in the script - synthesise.
- Do not cut the audience's own qualitative words to save time.
- Do not invent Model Glossary descriptor text for an unverified
  framework - ask first.
- Do not use Amber for calm/analytical content - reserve it for
  action/priority slides only.
- Do not place reference-line labels or legends where they can collide
  with axis labels - verify headroom, don't eyeball it.
- Do not skip the `textlength` check on CTA button text - the full
  Calendly URL has overflowed a button before.
- Do not regenerate unchanged AI voice clips when iterating - tell the
  agent explicitly which clips to leave alone.
- Do not assume the Descript download/share URL is fetchable - it isn't,
  from Claude's side, confirmed.
- Do not silently overwrite a previous draft file.
- Do not hardcode brand hex - always reference `gps-ai-document-style-system`.
- Do not assume a fixed 8-beat structure applies to every source - the
  beat/slide count flexes to content and the confirmed slide target,
  never pads to fill nine.
- Do not skip the MODE 1.5 audience/brief questions because the source
  "looks like" a familiar GPS-AI report - audience and purpose are
  confirmed every run, not inferred from source type.
- Do not apply GPS-AI brand tokens or the contact block when
  `audience_brief.branding` is white-label.
- Do not composite the GPS-AI logo overlay on a white-label run without
  checking `audience_brief.branding` first (MODE 5).
- Do not default a public/thought-leadership run to second-person client
  address - check `audience_brief.voice_person` (MODE 1.5).

---

## Skill architecture

```
gps-ai-report-video-pipeline/
├── SKILL.md                          ← this file (routing hub)
├── references/
│   ├── chart-standards.md            R/A/G logic, overlap-prevention, legend rules
│   └── model-glossary.md             On-screen framework descriptors + disambiguation
├── scripts/
│   └── build_rag_chart.py            Generalised R/A/G bar chart generator (any dimension table)
└── assets/                           (logo etc. - reuse slide-narration-video-builder's GPS_AI_Logo.png)
```

*Backlog, not yet actioned: extract the MODE 1.5 audience/branding/voice
logic into its own `references/audience-and-branding.md` once it grows
further, matching this skill's existing chart-standards/model-glossary
pattern - flagged as useful but not urgent in an earlier review.*

---

## Upstream and downstream integrations

| Skill | Relationship |
|---|---|
| `gps-ai-diagnostic-analyser`, `roi-business-case-builder` | Upstream - source of a primary report (a Word file or Docs document, plus the ROI Sheets model where there is one) |
| `marketing-content-engine` | Upstream - routes "voiceover over slides, from an existing article, report or tool" here |
| `survey-mastery` | Upstream - source when the primary material is a survey Andrew designed |
| `gps-ai-document-style-system` | Brand tokens and R/A/G colour semantics - GPS-AI-branded runs |
| `gps-ai-contact-and-cta-standards` | CTA and contact block - GPS-AI-branded runs |
| `descript-video-producer` | Script pacing standards; Descript AI voice conventions |
| `slide-narration-video-builder` | The ffmpeg assembly engine this skill hands off to |
| `presentation-architect` | Complementary - framework selection when a standalone/live deck is also needed, not just this video |
| `gps-ai-brand-qa` | Pre-delivery check before client send - GPS-AI-branded runs |
| `linkedin-content-optimizer`, `marketing-content-engine` | Downstream - repurposing the finished video, now more central given public/thought-leadership audience support |

---

## Skill record
- Version: 2.2 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for multi-source or raw-dataset runs
- Reviewed with: skill-optimiser v1.1 (Batch 12)
- Full history: Notion > Skills Register > gps-ai-report-video-pipeline
- Recent changes (last 3):
  - 2.2 (11 Oct 2026): 27-Profile glossary entry points to ai-transformation-consulting, not the analyser (Batch 14 tidy-up)
  - 2.1 (11 Oct 2026): primary report sources reworded (Word, Docs or the ROI Sheets model; no content JSON from the analyser or ROI builder) (Batch 14 companion edit)
  - 2.0 (10 Oct 2026): "article to video" trigger and not-for lines; intake one question at a time; house timing and logo rule taken from slide-narration-video-builder; Zapier and ScoreApp removed (not used); 5-Point Human Check glossary entry confirmed; Descript AI voice naming; brand values referenced, not restated