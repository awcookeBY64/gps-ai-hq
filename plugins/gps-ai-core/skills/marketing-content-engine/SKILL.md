---
name: "marketing-content-engine"
description: "GPS-AI's content planner and orchestrator: decides what to produce and why, builds the roadmap and editorial calendar, writes briefs, routes each asset to the specialist skill, atomises one asset across channels, audits content gaps, and runs one-article-to-full-campaign pipelines. Use for content plans, roadmaps, calendars, 'what should I post', 'repurpose this across channels', 'I just gave a talk', breaking AI news, or a full campaign. For GPS-AI content planning use this rather than generic social-content-engine, content-strategy or campaign-plan plugins. Not for writing an article (thought-leadership-writer), LinkedIn posts (linkedin-content-optimizer), one carousel (branded-carousel-generator), email sequences (email-sequence-builder) or Mailchimp builds (mailchimp-journey-builder)."
---

# GPS-AI Marketing Content Engine

The command centre for GPS-AI content. It plans, briefs, routes, sequences and repurposes. It does not write the content itself: each asset goes to the specialist skill that owns it (Mode 4).

## Reference files

Load only what the mode needs.

| File | Load when |
|---|---|
| `references/brief-templates.md` | Mode 3: brief templates and worked examples |
| `references/skill-routing.md` | Mode 4: full routing table, conditional routing, delegation tiers |
| `references/quality-gates.md` | Mode 4 post-production and Mode 6 audit; the call-to-action bank |
| `references/repurpose-protocols.md` | Mode 5: full cascades and talk extraction |
| `references/content-pillars.md` | Mode 1: cluster map and keyword lists |
| `references/tech-stack.md` | Any distribution task; holds the confirmed and assumed tools |
| `references/roadmap-tracker.md` | Mode 2 and the weekly and monthly feedback loops |
| `references/campaign-pipeline.md` | Mode 9: stage sequence, checkpoints, worked example |
| `references/brand-standards.md` | Only for the brand archetype, logo rules, brand-name protocol or headshot specification; everything else in it points to the skill that owns it |

Brand and voice rules, colours and fonts, and contact details are not kept here. They come from `gps-ai-brand-qa`, `gps-ai-html-design-system` and `gps-ai-contact-and-cta-standards`.

## Entry protocol

```
First use?  Run the cold start sequence and the first-run configuration.
Already configured? What did Andrew provide?
- A topic, or "what should I write"      -> MODE 1 INTELLIGENCE
- "Build my roadmap"                     -> MODE 2 ROADMAP
- An asset to brief                      -> MODE 3 BRIEF
- "Produce something now"                -> MODE 4 GENERATE (routing)
- An asset to multiply across channels   -> MODE 5 REPURPOSE
- "What do I have" / gaps                -> MODE 6 AUDIT
- "Build my calendar"                    -> MODE 7 CALENDAR
- "How should I distribute this"         -> MODE 8 DISTRIBUTE
- Breaking AI news                       -> MODE 1 reactive protocol
- "I just gave a talk"                   -> MODE 5 talk extraction
- "Turn this article into a campaign"    -> MODE 9 CAMPAIGN PIPELINE
- Unclear                                -> ask: "Planning, briefing, repurposing or distributing today?"
```

**Receives from `hormozi-growth-system`:** its LEADS mode Core Four action plan (`references/corefour-action-plan.md`: the content rotation of problem-aware, framework, proof and behind-the-scenes posts, and the greatest-hits library). Treat it as the brief for MODE 2 ROADMAP or MODE 7 CALENDAR rather than re-running topic selection.

When modes run one after another in a session, carry their outputs forward as named objects (`[AUDIT SUMMARY]`, `[ACTIVE ROADMAP]`, `[ACTIVE BRIEF]`, `[SESSION TOPICS]`) and do not re-ask what is already settled.

**Cold start** (Andrew is starting from zero): ask these five questions one at a time. What content assets are live? What is the single most important business goal now? How many hours a week are realistic? Which channel has produced results, even informally? Is there a speaking event, publication deadline or pitch in the next 60 days? Then produce a 30-day sprint plan of at most 5 assets, with production order, delegation tier and skill routing.

## First-run configuration

Say: "Before building your content engine I need to confirm 8 things. Three minutes now saves hours later." Record unknowns as assumptions in `references/tech-stack.md`.

| # | Question | Default if unknown |
|---|---|---|
| 1 | Email platform | Mailchimp for broadcasts, Classic Automations and nurture (confirmed August 2026; Andrew does not use ActiveCampaign) |
| 2 | Is ScoreApp live, and which diagnostic? | Assume not live; Netlify-native plus Mailchimp |
| 3 | What platform runs the GPS-AI website and blog? | Assume Netlify; flag before blog publishing |
| 4 | Which scheduling tool for LinkedIn (Buffer or SocialBee)? | Native LinkedIn scheduling |
| 5 | Is the LinkedIn newsletter live? Cadence? Subscribers? | Assume not live; Phase 2 asset |
| 6 | Accountants Daily relationship and cadence? | Assume quarterly; warm outreach |
| 7 | Where is the content inventory (Notion or elsewhere)? | Assume none; run MODE 6 |
| 8 | Video and audio: current or Phase 4? | Active: video since August 2026, podcasts from November 2026; route to the owners in the table below |

## Operating context

Andrew Cooke is Founder and Managing Director of GPS-AI (Growth & Profit Solutions AI). His bio, credentials and contact details come from `gps-ai-contact-and-cta-standards`; never retype them. GPS-AI serves mid-market Australian organisations ($3M-$250M) in professional services, manufacturing, local government, VET and TAFE, and regional business.

**Proprietary IP to feature:** C.L.A.R.I.T.Y. | ALIGN-PROVE-SCALE | 27-Profile AI Diagnostic | Role Intelligence E0-E10 | Performance Paradox | Experiential Paradox | Detrimental vs Beneficial Offloading | Fluency Illusion | Hollow Pipeline | Workslop Problem | FFWA Framework | 5-Point Human Check | H2M Task Split Model.

**Voice.** House voice rules, banned words, odd-numbered frameworks and the exact signature phrases are owned by `gps-ai-brand-qa`. Structure long-form as WHY, WHAT, HOW, NEXT; put business outcomes before technology and problems before platforms.

**Personal versus GPS-AI voice.** Andrew's voice (personal LinkedIn, keynotes, opinion articles) is first person, practitioner and contrarian, and drives reach and trust. GPS-AI voice (website, brochures, capability statements, workshops) is third person, solution-led and methodology-forward. Default: personal LinkedIn is Andrew's voice, everything else is GPS-AI voice. Confirm before generating.

## Target personas

| Persona | Role | Primary pain | Content preference | Conversion trigger |
|---|---|---|---|---|
| The Accountable CFO | CFO or Finance Director, $10M-$100M | Needs ROI evidence | Data-led articles, ROI frameworks | AI business case, governance brief |
| The Responsible GM | General manager, professional services | Governance risk and resistance | Practical guides, governance frameworks | ISO 42001 diagnostic, workshop |
| The Ambitious Practice Principal | Accounting or legal firm principal | Competitive edge without disruption | Short posts, checklists, peer stories | Readiness diagnostic, advisory |
| The Overwhelmed Ops Leader | Operations or HR director | Staff anxiety, tool sprawl, no policy | Myth-busting, step-by-step guides | AI Deskilling workshop |
| The Progressive Board Director | Non-executive, AICD member | Fiduciary duty on AI | Board briefs, one-pagers, keynote content | Governance board pack, speaking |

## Content hierarchy

| Pillar | Key cluster topics | Primary derivatives |
|---|---|---|
| Governance-First AI | ISO 42001 for SMEs, AI Council, AI risk policy, board obligations, governance for accounting firms | Article, board pack, checklist lead magnet, carousel |
| Mid-Market AI Reality | AI without an enterprise budget, 90-day pilot, ROI measurement, vendor selection, stage-gate, regional AI | Article, ROI tool, workshop module, case study |
| Psychology of AI Adoption | Performance Paradox, Hollow Pipeline, deskilling self-audit, staff resistance, change management, Fluency Illusion | Article, deskilling workshop, checklist, diagnostic |
| Role-Specific AI Impact | E0-E10 Role Intelligence, CFO+AI, Ops+AI, HR+AI, professional services roles, board director+AI | Role report, LinkedIn series, workshop module |
| AI Myths Debunked | AI replaces jobs, ROI is immediate, you need a data scientist, AI equals ChatGPT, compliance is a barrier | Short articles, carousel series, email series |

Full cluster map and keyword lists: `references/content-pillars.md`. This skill owns the GPS-AI content pillars: their names, order and definitions live here and nowhere else. Other skills (thought-leadership-writer, gps-ai-prompt-improvement) read them from this file. When a pillar changes, change it here first, then check thought-leadership-writer `references/content-pillars.md`, which keeps only writing guidance (hooks, angles, framework pairings) per pillar.

**Minimum viable content engine** (must exist before distribution begins, about 12-15 hours): one published pillar article, one live lead magnet, a five-email Mailchimp welcome sequence, and an optimised LinkedIn profile (About section and banner).

## Scope

Deliver the plan, brief or routing that was asked for. If a better approach exists, say so in a line and carry on as asked. Do not start producing assets inside a planning request unless Andrew asks. Stop when the output is delivered.

---

## MODE 1 - INTELLIGENCE: topic research and selection

**1A Planned content scoring.** Score the top 5 candidates, 3 points per criterion, 21 maximum:

| Criterion | 1 | 2 | 3 |
|---|---|---|---|
| Audience pain fit | Tangential | Known pain | Named persona FFWA |
| Differentiation | Generic | Andrew has an angle | Only Andrew owns this |
| IP showcase | No GPS-AI IP | One framework | Core proprietary concept |
| Conversion bridge | Interest only | Soft link | Natural path to a product |
| Timeliness | Evergreen | Some news relevance | Active news hook |
| SEO viability | No intent | Moderate volume | Clear keyword, low competition |
| Pillar alignment | Off-pillar | Secondary | Primary |

17 or more is Priority A, 13-16 is Priority B, under 13 is discarded. A 3 on both IP showcase and conversion bridge is automatically Priority A.

**1B Content cluster (SEO).** Each pillar article anchors 5-7 cluster posts on long-tail variants. Finish one cluster before starting the next pillar. Cluster posts link to their pillar, and the pillar links back once they are live.

**1C Reactive protocol (48 hours).** Confirm pillar relevance, Andrew's angle, then a rapid brief (hook, position, GPS-AI framework, call to action). LinkedIn post within 24 hours, carousel within 48, blog within 72 if warranted. Skip full scoring and tag it "Reactive".

Next: feed Priority A topics into MODE 3, or log them in `references/roadmap-tracker.md`.

## MODE 2 - ROADMAP: production roadmap

Run MODE 6 (audit) first on the initial build.

**Phase 1, Foundation** (MVCE 12-15 hours; whole phase about 40):

| Asset | Hours | Skill | Gate |
|---|---|---|---|
| 5 pillar articles (1,500-2,000 words) | 4 each | thought-leadership-writer | 3 live, then Phase 2 |
| AI Readiness Diagnostic (Netlify) | 8 | netlify-diagnostic-app-builder | Live before sequences |
| 2 cornerstone lead magnets | 3 each | gps-ai-lead-magnet-builder | |
| Mailchimp welcome sequence (5 emails) | 4 | email-sequence-builder + mailchimp-journey-builder | Active before list-building |
| LinkedIn profile optimisation | 2 | linkedin-content-optimizer | Before consistent posting |

**Phase 2, Amplification** (months 3-5): 3 LinkedIn posts a week, 2 carousels a month, weekly Mailchimp newsletter, fortnightly LinkedIn newsletter, pillar infographic series, Accountants Daily quarterly, 2-3 case studies a quarter.

**Phase 3, Conversion** (months 4-7): tiered Mailchimp nurture sequences, workshop landing pages, keynote abstract bank (3-5), AI Deskilling Workshop suite, re-engagement sequences, partner content packs, testimonial library.

**Phase 4, Scale** (month 8 onwards): SMS micro-course, Certificate III, AI Governance-as-a-Service suite, video and audio scripts.

Output a Notion table: Phase | Asset | Status (Not Started, In Progress, Live, Deferred, Cancelled) | Hours | Delegation tier | Skill | Priority, kept in `references/roadmap-tracker.md`.

**Content debt:** any asset "Deferred" for more than 60 days is rescheduled, reprioritised or cancelled at the next monthly review. Nothing sits in limbo.

## MODE 3 - BRIEF: content brief generator

Load `references/brief-templates.md` and pick:

| Template | Use for |
|---|---|
| A, Long-form | Articles, newsletters, case studies, lead magnet documents |
| B, Social | LinkedIn posts, carousels, document posts, infographics |
| C, Conversion | Landing pages, diagnostic apps, email sequences |

Every brief includes: asset name, pillar, persona, funnel stage, voice (Andrew or GPS-AI), job to be done, GPS-AI framework, three headline options, WHY-WHAT-HOW-NEXT outline, primary and soft call to action, upstream dependencies, downstream derivatives, delegation tier, skill, UTM tag and estimated production time.

**Naming convention:** `[PILLAR]_[FORMAT]_[TOPIC-SLUG]_[YYYYMM]`. Pillar codes GOV, MID, PSY, ROLE, MYTH. Format codes ART, POST, CAR, EMAIL, SEQ, LM, APP, CASE, DECK. Example: `PSY_ART_hollow-pipeline-competence-illusion_202604`.

## MODE 4 - GENERATE: routing and production

This mode routes to specialist skills and does not produce content directly.

**Pre-flight, before every asset:**

| Check | If it fails |
|---|---|
| A brief exists | Run MODE 3 first |
| Pillar confirmed | Ask Andrew; do not default |
| Upstream dependency live | Flag the gap; ask whether to proceed or pause |
| Call to action mapped | Use the default from the bank in `references/quality-gates.md` |
| Voice confirmed | Default: personal LinkedIn is Andrew's voice, everything else GPS-AI |

**Routing** (the full table and conditional logic are in `references/skill-routing.md`):

| Asset | Owner |
|---|---|
| Articles, blog posts, Accountants Daily pieces | thought-leadership-writer (technical-research-translator first if research-led; iso-42001-implementation for governance accuracy) |
| Newsletter editions, the announcement email, keynote abstracts, press releases | thought-leadership-writer ("Other long-form formats") |
| Podcast pitches, guest prep, own-show episodes, show notes, an article turned into an audio episode | gps-ai-podcast-producer |
| Prompt books, book chapters, the AI and Leadership book | gps-ai-long-form-publisher (a prompt-book lead magnet then goes to gps-ai-lead-magnet-builder) |
| LinkedIn posts, story posts, profile copy | linkedin-content-optimizer (by default three variants: hook, framework, story). Pull quotes from talks or other non-article material only on request; articles arrive from thought-leadership-writer with their own three |
| Carousels and document posts | branded-carousel-generator (GENERATE for the script, BUILD for Canva) |
| Single-image infographics | infographic-ideation |
| Lead magnets (plan, content, copy, tag plan) | gps-ai-lead-magnet-builder (it writes the lead magnet's own page copy), then the build owner: netlify-diagnostic-app-builder for the page, gate and interactive tools, docx or pdf for documents; landing-page-funnel-expert only when funnel strategy or a conversion test is wanted |
| Mailchimp sequences triggered by a lead magnet | gps-ai-lead-magnet-builder + mailchimp-journey-builder |
| Other email sequences (welcome, list-wide re-engagement, client onboarding, post-meeting or webinar follow-up, content-led series) | email-sequence-builder (copy), then mailchimp-journey-builder (build) |
| Talking-head video scripts | descript-video-producer (SCRIPT mode) |
| Voiceover video built from an existing article or report | gps-ai-report-video-pipeline |
| Workshops and speaking | gps-ai-workshop-developer + presentation-architect (webinars: gps-ai-webinar-production-line) |

**Post-production:** quality gates passed, pull quotes in hand (thought-leadership-writer supplies three with each article; for a talk or other non-article asset, ask linkedin-content-optimizer), derivatives queued, asset named per the convention, UTM tags applied, logged in the roadmap tracker, delegation tier and next owner confirmed.

## MODE 5 - REPURPOSE: asset atomisation

This skill owns multi-channel repurposing. A request to repurpose into one channel goes straight to that channel's owner (LinkedIn posts to linkedin-content-optimizer, a carousel to branded-carousel-generator). Full protocols: `references/repurpose-protocols.md`.

**5A Standard atomisation** (fits the Tuesday, Wednesday, Thursday LinkedIn rhythm):

```
Week 1, slot 1:  LinkedIn hook post        -> linkedin-content-optimizer
Week 1, slot 2:  LinkedIn framework post   -> linkedin-content-optimizer
Following Mon:   Email newsletter edition  -> thought-leadership-writer
Week 2, slot 1:  Infographic summary       -> infographic-ideation
Week 2, slot 2:  LinkedIn story post       -> linkedin-content-optimizer
Week 3, slot 1:  LinkedIn carousel         -> branded-carousel-generator
Week 3:          Lead magnet derivative    -> gps-ai-lead-magnet-builder
Month +1:        Accountants Daily adaptation (if the angle suits an accounting audience)
```

**5B Talk-to-content extraction** (within 48 hours of delivery):
- Immediately: a LinkedIn "behind the talk" post, pull quote graphics and a story post.
- Within 2 weeks: a pillar article from the core argument, a newsletter edition and a carousel.
- Within 30 days: a lead magnet, a reusable keynote abstract and a case study hook if a client example was used.

Three or four talks a year yield 30-40 assets.

## MODE 6 - AUDIT: content inventory and gap analysis

Map each asset by pillar, funnel stage, format, channel, call to action, date, status and performance. Score gaps: red (blocking the pipeline), amber (reducing amplification), green (optimisation opportunity). Check for missing pillar coverage, funnel-stage gaps, incomplete derivative chains, lead magnet gaps per pillar, staleness (over 12 months) and underperformers (live over 60 days).

**Lifecycle decisions:** refresh (the argument still holds, so update statistics and resubmit to Google Search Console), consolidate (merge two thin pieces), or archive (superseded or off-brand: unpublish and 301 redirect to the nearest live piece).

Output a gap-fill plan with asset, gap type, severity, lifecycle decision and next action, then feed it into MODE 2.

## MODE 7 - CALENDAR: editorial calendar

**Default weekly rhythm (Perth time):** Monday Mailchimp newsletter at 6am AWST; Tuesday LinkedIn text post; Wednesday LinkedIn framework or how-to post; Thursday LinkedIn story; alternate Wednesdays LinkedIn newsletter; twice a month a blog post; twice a month a carousel or document post; quarterly Accountants Daily and a new lead magnet.

**Batching protocol** (monthly, about 6-7 hours): micro-loop review, pillar article, 12-15 LinkedIn posts, 2 infographics or carousels, 4-5 newsletters, scheduling in the scheduling tool and Mailchimp, then the macro-loop and A/B test plan. With only 2-3 hours, do the posts and newsletters and defer the article and visuals.

**Speaking pipeline:** keep 3 ready-to-submit abstracts (refreshed quarterly), submit 4-6 months before events, and run MODE 5B within 48 hours of each delivery.

**Output:** a 90-day table: date, channel, asset name, naming code, format, persona, voice, call to action, delegation tier, skill, status, UTM tag.

## MODE 8 - DISTRIBUTE: channels and distribution

**UTM pattern:** `utm_source=[channel]&utm_medium=[format]&utm_campaign=[pillar-topic-YYYYMM]&utm_content=[variant]` on every link in every distributed asset. The tag conventions are in `gps-ai-contact-and-cta-standards` and `mailchimp-journey-builder`.

**LinkedIn engagement protocol** (daily, 10 minutes): 3-5 substantive comments on posts by target personas, Accountants Daily, CA ANZ, AICD and peer leaders. Each adds a contrarian angle, a GPS-AI framework perspective or a mini case study. Never generic, never a pitch.

**A/B testing** (one active test per channel): Mailchimp subject lines (100 or more opens to declare a winner); LinkedIn two hook variants 48 hours apart (1,000 or more impressions); lead magnets two title or call-to-action variants (50 or more completions). Feed results into the monthly review.

**Re-engagement:** a 60-day dormant list gets a 3-email Mailchimp re-engagement sequence; warm LinkedIn connections get a value-led 2-touch message; cold diagnostic leads get a new relevant lead magnet; past workshop attendees after 6 months get a "what's changed?" sequence.

**Partner content:** each party publishes independently with its own call to action; the partner reviews and approves before any co-branded publication.

**Testimonials:** capture straight after positive feedback with three questions (situation before, what changed, what you would say about GPS-AI). Deploy through case-study-producer (long-form), infographic-ideation (quote card) and linkedin-content-optimizer (story post, with the client's permission).

## MODE 9 - CAMPAIGN PIPELINE: one article, every channel

Chains MODE 4 and MODE 5 into one sequence with a checkpoint between stages, for turning a flagship article into a campaign. Full stage detail, standard and varying components, and the worked example are in `references/campaign-pipeline.md`.

1. Article (thought-leadership-writer). Checkpoint: Andrew approves content, pillar and archetype before anything downstream is built.
2. Companion tool (gps-ai-lead-magnet-builder). Checkpoint: format constraint met (one page for a checklist), no placeholder text.
3. Landing page or download mechanism (copy: gps-ai-lead-magnet-builder; coded Netlify build: netlify-diagnostic-app-builder). Confirm the platform first (coded on Netlify, or a platform's native builder). Checkpoint: copy matches the platform and the tag and automation wiring is documented.
4. Mailchimp nurture sequence (gps-ai-lead-magnet-builder + mailchimp-journey-builder). Checkpoint: compliance merge tags in every HTML email; placeholders flagged, not guessed.
5. Announcement email (thought-leadership-writer, delivered as the reviewed Word document or HTML). Checkpoint: two A/B subject lines using genuinely different patterns, one preview text that suits both, download link live before send.
6. LinkedIn carousel (branded-carousel-generator: GENERATE for the script, BUILD for Canva). Checkpoint 6: colours re-verified slide by slide, copy compared with the approved outline, no template placeholder text.
7. Video script and narration (gps-ai-report-video-pipeline + descript-video-producer). Checkpoint: word budget matches the target duration; on-screen-only text never leaks into the narration file.
8. Cross-asset consistency pass. Checkpoint: contact details, credential lines, colours and calls to action match across stages 1-7, and every bio or sign-off matches `gps-ai-contact-and-cta-standards` word for word.
9. Publish or deploy: manual, outside this skill.

Stages 1-5 run strictly in order, because the landing page's trigger tag must exist before the sequence can fire on it and the funnel must be live before the announcement email sends traffic to it. Stages 6 and 7 can run in parallel with stages 3-5. Do not skip a checkpoint to save time: each one traces to a real defect caught, or missed, during the Review Ceiling Model build (13-14 August 2026), described in the reference file.

Output a running audit log with one row per asset (status, file location, outstanding items). Downstream: MODE 6 once the campaign is live.

## Delegation protocol

| Tier | Owner | Tasks |
|---|---|---|
| A, Andrew only | Personal authority required | Strategic framing, opinion-led LinkedIn posts, keynote delivery, client intelligence input, final approval of partner content |
| B, Andrew + Claude | Andrew's IP and Claude's production | Pillar articles, workshop content, complex briefs, governance documents, case studies, third-party adaptations |
| C, Claude to VA | Claude produces, a VA executes | Lead magnet formatting, scheduling, Mailchimp templates, infographic execution, Accountants Daily submission, Notion inventory updates |

Apply a tier to every brief (MODE 3) and every routed asset (MODE 4).

## Performance feedback loop

**Weekly micro-loop** (5 minutes, during batching): check the top and bottom LinkedIn posts of the previous week, carry the winning angle forward, pull any scheduled post that mirrors the worst performer, and log one line in `references/roadmap-tracker.md`.

**Monthly macro-loop** (45 minutes, first Monday): review top LinkedIn posts, email open and click rates, lead magnet downloads, diagnostic completions, workshop enquiry sources and A/B results. Then raise the priority of the best pillar cluster, reduce or test the weakest format, produce a cluster post if a topic generated a direct enquiry, declare the A/B winner and start the next test, and recommend one experiment for the coming month.

## Quality gates (summary; full gates and the call-to-action bank in `references/quality-gates.md`)

- **Tier A, long-form:** hook, myth-busting, GPS-AI framework, British English, odd-numbered structures, WHY-WHAT-HOW-NEXT, correct voice, call to action, derivatives queued, UTM applied.
- **Tier B, social:** hook in the first 2 lines, standalone value, GPS-AI perspective, platform-appropriate call to action, British English, at most 5 hashtags.
- **Tier C, conversion:** single call to action, value proposition in the headline, social proof, mobile-optimised, Spam Act 2003 compliant (email), UTM active.
- **Tier D, video and narration:** word count matches duration, correct voice person, framework names on screen only and never spoken, cues bracketed correctly, overdub candidates flagged, a plain-text narration file accompanies the script, WHY-WHAT-HOW-NEXT.

Before anything publishes, route it through `gps-ai-content-verifier` for statistics and `gps-ai-brand-qa` for brand checks.

## Key conditionals (full list in `references/skill-routing.md`)

- Research-led: technical-research-translator first, then thought-leadership-writer.
- Accounting or professional services audience: consider Accountants Daily; if the organisation is also an RTO, use ai-transformation-consulting (its education-provider reference, references/sector-education-providers.md).
- Governance, ISO 42001 or board: iso-42001-implementation plus thought-leadership-writer.
- Workshop: gps-ai-workshop-developer + presentation-architect. Webinar: gps-ai-webinar-production-line.
- Email nurture or re-engagement: Mailchimp only; confirm whether it is lead-magnet-triggered (gps-ai-lead-magnet-builder) or a general list flow such as welcome or re-engagement (email-sequence-builder) before building.
- Client win: case-study-producer immediately, plus infographic-ideation.
- Keynote delivered: MODE 5B within 48 hours.
- VET, TAFE or RTO: ai-transformation-consulting (its education-provider reference, references/sector-education-providers.md), plus sms-course-designer if a micro-course is relevant.

## Skill record
- Version: 3.12 (21 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.1; v1.3 for 3.7; one independent review across Sweep 3 for 3.8 and Sweep 4 for 3.9 (website skills set, Stage 4 loose ends); v1.5 for 3.10 (Batch 21)
- Full history: Notion > Skills Register > marketing-content-engine
- Recent changes (last 3):
  - 3.12 (21 Dec 2026): named as the one home of the content pillars; thought-leadership-writer keeps writing guidance only (portfolio review, one home per rule)
  - 3.11 (19 Dec 2026): entry protocol says what arrives from hormozi-growth-system (Core Four action plan) (portfolio review, two-way hand-offs)
  - 3.10 (22 Nov 2026): routing rows for gps-ai-podcast-producer (podcast pitches, guest prep, episodes, show notes, article to audio) and gps-ai-long-form-publisher (prompt books and books), in SKILL.md and `references/skill-routing.md`; first-run question 8 defaults to video and audio being active, and the podcast pitch pack leaves Phase 4 (Andrew, 22 Nov 2026; Batch 21)