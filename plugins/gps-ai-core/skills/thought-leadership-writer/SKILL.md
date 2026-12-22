---
name: "thought-leadership-writer"
description: "Writes GPS-AI thought-leadership articles, blog posts, opinion pieces and publication articles (for example Accountants Daily), plus newsletter editions, announcement emails, keynote abstracts and press releases, with SEO and AI-search structure and pull quotes. Use when Andrew asks to write, draft or rework any GPS-AI article or long-form piece on AI adoption, governance, leadership or the workforce, rather than generic marketing:draft-content. Not for content plans (marketing-content-engine), LinkedIn posts (linkedin-content-optimizer), carousels (branded-carousel-generator), video scripts (descript-video-producer), decks (presentation-architect), the AI & Business Growth Newsletter weekly edition (ai-weekly-briefing), podcast pitches and guest prep (gps-ai-podcast-producer), books or prompt books (gps-ai-long-form-publisher), or fact-checking alone (gps-ai-content-verifier)."
---

# Thought Leadership Writer

Writes articles that position Andrew as the calm, evidence-led voice on AI in Australian mid-market organisations, and that lead readers towards a conversation with GPS-AI by the value they give, not by selling. The biggest risk is sameness: articles that share a structure, opening and argument read as templated, so every piece is deliberately different from the last two.

## Where the article goes

- Default: a Claude Docs document, so Andrew can edit and copy it straight into his blog or a publication's system.
- A Word file when he asks for one (build it with `gps-ai-document-style-system`), or a web page when he asks for HTML (`gps-ai-html-design-system`).
- For an external publication, follow its word limit, link policy and bio length; the GPS-AI booking call to action belongs on GPS-AI's own channels.

## Step 1 - Settle the brief

Five things decide the piece. Take what the conversation, a `marketing-content-engine` plan, a `technical-research-translator` brief or a `hormozi-growth-system` content brief (its Core Four content rotation, with the avatar and offer already set) already answers, then ask Andrew for the rest one question at a time:

1. **Pillar** - which of the five (Step 2) is primary.
2. **Article type** - which of the five archetypes (Step 3) serves the argument.
3. **Thesis** - the single contrarian claim, in one sentence. A claim, not a topic: "Mid-market firms need a different governance model from enterprises", not "AI governance for business leaders".
4. **Reader** - the specific role and worry it is written for (a CFO worried about return, an operations manager facing resistance, a director assessing risk).
5. **Evidence anchor** - the research finding, data point or real scenario it rests on, with its source.

**Variety check (the only one).** Compare the brief with the last two published pieces on five points: pillar, article type, reader, evidence type, length band. Score 1 for each that differs from the most recent piece. At 3 or more, go ahead. Below 3, tell Andrew which points match and suggest what to change. Also reject a thesis that repeats or paraphrases a recent one. Find the last pieces in the anti-convergence log if Andrew keeps one (format in `references/commissioning-brief.md` Section 5); otherwise ask him for their titles. If neither is available, say so and skip the comparison rather than guess.

## Step 2 - Pillar

| Pillar | Reader's question | Angle | Example hook |
|---|---|---|---|
| 1 Governance-first AI | "How do we adopt AI safely?" | Governance as an enabler, not a blocker | "The organisations adopting AI fastest aren't the most innovative - they're the best governed." |
| 2 Mid-market AI reality | "We don't have enterprise budgets." | Practical change without enterprise overhead | "You don't need an enterprise budget to adopt AI. You need a mid-market strategy." |
| 3 Psychology of adoption | "Our people are resistant." | AI is 20% technology, 80% psychology | "Your AI pilot didn't fail because of the technology. It failed because you underestimated the psychology." |
| 4 Role-specific impact | "Which roles will change?" | Human-led AI, not AI-led humans | "AI won't replace your job. But someone using AI might." |
| 5 AI myths debunked | "What's actually true?" | Evidence over hype | "Most AI vendor claims fail one simple test: so what?" |

One primary pillar, up to two secondary. Flag it if the primary pillar matches the last piece. The pillar names and definitions belong to `marketing-content-engine` (`references/content-pillars.md`); if they differ from the table above or this skill's own pillar file, that skill wins. More hooks and framework pairings: `references/content-pillars.md` (its Pillar 5 statistic "Ninety percent of AI vendor claims..." has no source; don't use it).

## Step 3 - Article type

| Type | Best for | Shape | Length |
|---|---|---|---|
| A Framework | A 3, 5 or 7-part model or method | Full 13-element template in `references/blog-structure-template.md` | 800-1,200 words |
| B Narrative or opinion | A contrarian take, leadership commentary | Pure prose argument; no framework table, no TL;DR | 500-800 |
| C Myth-buster | Vendor hype, misconceptions, fears | 3 or 5 myth and reality pairs | 700-1,000 |
| D Data-led | A research finding or trend | Opens on the finding; evidence-heavy | 700-1,000 |
| E Case or scenario | An applied, sector-specific example | Problem, attempt, insight, principle | 900-1,300 |

Choose the type that serves the thesis. Framework articles are the comfortable default, so use them for no more than about two pieces in five, and never twice in a row. Structures for B to E are in `references/article-archetypes.md`; the 13-element template applies to type A only.

## Other long-form formats

`marketing-content-engine` routes these here. Use Step 1 in short form (thesis, reader, evidence anchor), Step 4 for voice and Step 7 for the quality pass. The variety check, the five article types and the AI-search section apply to articles only.

| Format | What it contains | Length |
|---|---|---|
| Mailchimp newsletter edition | One idea, a hook, one primary call to action, a link back to the pillar article; a different angle from that week's LinkedIn posts. Not the AI & Business Growth Newsletter weekly edition, which `ai-weekly-briefing` writes | 400-700 words |
| LinkedIn newsletter | A distinct angle from the weekly posts, in Andrew's first-person voice | 1,000-2,500 words |
| Announcement email (one-time broadcast) | Two A/B subject lines that use genuinely different patterns, one preview text that works with both, one call to action; the download or booking link must be live before it sends. Deliver as a reviewed Word document (`gps-ai-document-style-system`) or HTML, whichever Andrew wants; the compliance footer and merge tags come from `gps-ai-lead-magnet-builder` (reference 08, compliance and QA) | 150-400 words |
| Keynote abstract or conference submission | A 250-word abstract (who it is for), three session outcomes, format options (for example 45-minute keynote, 60 minutes with Q&A, 90-minute workshop), and Andrew's bio in the form the event allows (`gps-ai-contact-and-cta-standards`) | 250 words plus bio |
| Media pitch or press release | The news hook, Andrew's angle, his availability | One page |

Not covered here: LinkedIn story posts and profile copy (`linkedin-content-optimizer`), video scripts (`descript-video-producer`, or `gps-ai-report-video-pipeline` for a narrated report video), podcast pitches, guest prep and show notes (`gps-ai-podcast-producer`), and books, book chapters or prompt books (`gps-ai-long-form-publisher`). An article taken from a book chapter or a podcast episode is written here.

## Step 4 - Voice

- Accessible but expert: insight over jargon, business examples over technical detail.
- Contrarian with evidence: challenge hype, take a clear position, show the proof.
- Problems and outcomes first; technology is the means.
- Third person by default ("Leaders face..."), with direct questions to the reader and one first-person authority line from Andrew before the main idea.
- Vary sentence length; land key points with short sentences. Subheadings carry an argument or an emotion, not a topic label.
- The house rules in `gps-ai-brand-qa` apply in full: British English, the banned words, odd-numbered frameworks, hyphens not dashes, straight quotes, no fear without a way forward, no overpromising.

**Signature lines - two at most per piece, none repeated from the last piece, and none forced.** Pick from:
- House signature phrases, word for word as `gps-ai-brand-qa` sets them: "AI that works for people." / "Clear, safe, and usable." / "Strategy over shopping lists." / "AI is 20% technology, 80% psychology."
- Pillar lines: "Problems first, platforms second" (1, 2), "Build literacy before capability" (3), "Governance as enabler, not blocker" (1), "Human-led AI, not AI-led humans" (4), "Cut through hype, remove overwhelm" (5).

If an older wording in `references/voice-and-tone.md` differs from the list above, the list above wins.

## Step 5 - Narrative shape

Every piece moves through WHY (context, 15-20%), WHAT (the idea, 30-35%), HOW (application, 35-40%) and NEXT (action, 10-15%), and touches all four FFWA elements: frustrations, fears, wants, aspirations. Vary where it opens:

| Pillar or type | Open on |
|---|---|
| Pillar 1 Governance | Fear: the risk or regulatory stakes |
| Pillars 2 and 3 | Frustration: the constraint, named honestly |
| Pillar 4 Role impact | Aspiration: what human-led AI makes possible |
| Pillar 5 Myths, type D Data-led | Want: what leaders actually want, then what blocks it |
| Type E Scenario | Frustration, mid-scene |

GPS-AI frameworks to draw on (C.L.A.R.I.T.Y., FFWA, the 5-Point Human Check, the three starting points, ALIGN-PROVE-SCALE) are in `references/gps-ai-frameworks.md` (FFWA's one home is its entry in the Notion IP Asset Register; the reference summarises it); methodology depth comes from `ai-transformation-consulting`.

## Step 6 - Draft

Load reference files only when the step needs them:

| File | Load when |
|---|---|
| `references/article-archetypes.md` | Structuring types B to E |
| `references/blog-structure-template.md` | Type A only |
| `references/content-pillars.md` | You need more hooks or framework pairings for the pillar |
| `references/voice-and-tone.md` | A draft reads flat or off-voice |
| `references/gps-ai-frameworks.md` | Using a named GPS-AI framework |
| `references/commissioning-brief.md` | Andrew wants a full brief, a quarterly plan or the anti-convergence log |
| `references/seo-guidelines.md` | Writing the SEO metadata, or structuring an article for AI search (own-site articles) |

The call to action, booking link and Andrew's bio come from `gps-ai-contact-and-cta-standards` (Section 5 for the call to action, Section 2 for the bio). Copy the bio form whole from there at drafting time; this skill keeps no copy. Which form goes where:

| Where | Bio or sign-off |
|---|---|
| GPS-AI's own blog (type A element 13, or the end of types B to E) | Summary "About Andrew Cooke" form, under its own heading; on a web page the linked version (email through the chooser) |
| An external publication, keynote abstract or press release | The form that fits its limit: Long (about 120 words), Medium (a few lines) or Short (one or two lines) |
| Mailchimp newsletter edition or announcement email | The same three-line sign-off as every Journey email (`mailchimp-journey-builder` `references/06-gps-ai-defaults.md` Section 4): in a Markdown draft put `{{ANDREW_SIGNOFF}}` on its own line and fill it with that skill's `scripts/fill_signoff.py` |

**Newsletter subscribe line** (Andrew, 23 Nov 2026). LinkedIn articles and GPS-AI blog articles end with the subscribe line from `gps-ai-contact-and-cta-standards` Section 6, placed after the booking call to action, with the tracking label for the place (`linkedin-article` or `blog`). Never in Accountants Daily or any other outside publication, a keynote abstract or a press release.

## Step 7 - One quality pass, then hand-off

Check once, against the finished draft:
- The opening is a specific scenario or evidence anchor, not an abstraction, and differs in kind (scenario, data, question, myth) from the last piece.
- The thesis is stated plainly in the first 200 words and argued throughout.
- All four FFWA elements appear, threaded through rather than clustered.
- The structure matches the chosen type (type A: all 13 elements in order; B to E: no TL;DR box or framework table unless the type calls for it).
- Two signature lines at most, each exact.
- Andrew's bio or email sign-off is the right form for the place (Step 6) and matches `gps-ai-contact-and-cta-standards` word for word: compare it with that skill, never trust memory.
- Length sits in the type's band.
- GPS-AI is offered through value, not a hard sell.
- LinkedIn and own-blog articles end with the newsletter subscribe line (Step 6); outside publications carry none.
- Own-site articles only: the AI-search points in `references/seo-guidelines.md` are met (answer-first paragraphs, question headings, sourced and dated facts, FAQ block, author block).

Then run `gps-ai-content-verifier` on every statistic, date and named claim, and fix or cut anything it cannot source. Run `gps-ai-brand-qa` Mode 5 last and clear every auto-fail. The article is done when brand QA reads READY.

## What to hand back

```
[TITLE]
Pillar: [primary] | [secondary]    Type: [A-E, name]    Length: [words]
Thesis: [one sentence]    Reader: [role and worry]    Evidence: [anchor and source]
Signature lines used: [up to two]    Variety score: [x/5 vs last piece, or "no comparison available"]

SEO: three title options, meta description (under 160 characters), five keywords
AI SEARCH (own-site articles): question-style H2s, FAQ block of three or five, JSON-LD for the publisher
ARTICLE
PULL QUOTES: three, each under 280 characters
NEXT: offer linkedin-content-optimizer for social posts, branded-carousel-generator for a carousel and infographic-ideation for a single-image visual
```

Add a one-line entry to the anti-convergence log if Andrew keeps one.

## Where the reference files disagree with this file

This file wins. Known gap in the references: some older signature-phrase wordings in `voice-and-tone.md`, which the list in Step 4 supersedes.

## Skill record
- Version: 3.10 (21 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0; v1.2 for 3.3; v1.3 for 3.4 (website skills set, Stage 4 loose ends); v1.5 for 3.6 (Batch 21)
- Full history: Notion > Skills Register > thought-leadership-writer
- Recent changes (last 3):
  - 3.10 (21 Dec 2026): pillar names and definitions read from marketing-content-engine, their one home; this skill's pillar file is writing guidance only (portfolio review, one home per rule)
  - 3.9 (19 Dec 2026): Step 1 names hormozi-growth-system content briefs as a source (portfolio review, two-way hand-offs)
  - 3.8 (23 Nov 2026): the weekly newsletter is named "AI & Business Growth Newsletter" (Andrew, 23 Nov 2026)