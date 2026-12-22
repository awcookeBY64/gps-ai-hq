# Quality Gates

Full Tier A/B/C checklists and CTA bank for Mode 4 post-production and Mode 6 audit.

## Contents
- TIER A - Long-Form Assets
- TIER B - Social Assets
- TIER C - Conversion Assets
- TIER D - Video/Narration Assets
- CTA BANK
- VOICE ANTI-PATTERNS - Quick Reference

---

## TIER A - Long-Form Assets
*Apply to: pillar articles, blog posts, newsletters, case studies, lead magnets (doc format)*

- [ ] Opens with a provocative hook - question, contrarian statement, or surprising data
- [ ] Explicitly names and rebuts at least one common AI misconception
- [ ] Features at least one GPS-AI proprietary framework or concept
- [ ] British English throughout (spell-check: organisation, recognise, practise, behaviour,
      programme, licence (noun), labor → labour, etc.)
- [ ] Odd-numbered frameworks only - 3, 5, or 7 items in every list (never 2, 4, 6, 8)
- [ ] WHY→WHAT→HOW→NEXT structure followed
- [ ] Correct brand voice applied (Andrew = first-person; GPS-AI = third-person)
- [ ] No vendor-speak ("leverage cutting-edge solutions", "best-in-class capabilities")
- [ ] No technology-first framing ("implement machine learning algorithms")
- [ ] No overpromising ("AI will transform your entire operation")
- [ ] No fear-based messaging used without a mitigation or solution following it
- [ ] No even-numbered framework lists
- [ ] No generic consulting platitudes ("drive innovation and transformation")
- [ ] Primary CTA is specific and leads to a GPS-AI product or asset
- [ ] Soft CTA is present as a lower-commitment alternative
- [ ] Downstream derivatives identified and added to production queue
- [ ] Asset named per naming convention: [PILLAR]_[FORMAT]_[TOPIC-SLUG]_[YYYYMM]
- [ ] UTM tags applied to all outbound links
- [ ] Logged in references/roadmap-tracker.md

---

## TIER B - Social Assets
*Apply to: LinkedIn text posts, carousels, document posts, infographics*

- [ ] Hook lands in the first 1-2 lines, before the LinkedIn "see more" cut-off
- [ ] Standalone value - reader gains something even if they never click through
- [ ] GPS-AI perspective is evident (not generic AI commentary any consultant could post)
- [ ] Andrew voice if personal post: first-person, opinionated, conversational
- [ ] CTA is appropriate for platform - comment prompt, follow, download (not "book a call")
- [ ] British English throughout
- [ ] Maximum 5 hashtags; all directly relevant to the post's pillar
- [ ] No vendor-speak or generic platitudes
- [ ] Named per naming convention
- [ ] UTM tag applied if any link is included

**For carousels specifically**:
- [ ] Slide 1 = hook (same as post hook)
- [ ] Each slide delivers one complete idea (not a fragment)
- [ ] Final slide = CTA (link to lead magnet, diagnostic, or workshop)
- [ ] Consistent GPS-AI brand colours (the palette in `gps-ai-html-design-system` only - no other accent colours) and Barlow font throughout (corrected 13 August 2026 - this previously said "Arial", which is not the GPS-AI HTML/digital font per gps-ai-html-design-system)
- [ ] If built via Canva's AI generation (any candidate-selection workflow), re-check every slide's colours after generation, not just the brief given beforehand - AI generation has introduced off-brand accent colours and generic placeholder contact text (e.g. template default email/website) even when the brief explicitly specified brand colours and real contact details
- [ ] No brand kit in Canva? Note it as a standing gap - colour drift is more likely without one, and every future carousel repeats the same manual-brief workaround until one is set up

---

## TIER C - Conversion Assets
*Apply to: landing pages, diagnostic apps, email sequences and broadcasts (Mailchimp only - Andrew does not use ActiveCampaign)*

- [ ] Single, clear CTA per page or per email (never two competing actions)
- [ ] Value proposition stated in headline - what the reader GETS, not what GPS-AI does
- [ ] Social proof element present (stat, case study reference, credential, testimonial)
- [ ] Mobile-optimised format confirmed
- [ ] Australian Spam Act 2003 compliant (email assets):
      - Sender identified
      - Unsubscribe mechanism present and functional (Mailchimp merge tags *|LIST:ADDRESS|* and *|UNSUB|* present if the default footer is replaced with custom HTML)
      - No misleading subject lines
- [ ] UTM tracking active and confirmed for all links
- [ ] GPS-AI brand applied (palette and Barlow font from `gps-ai-html-design-system` only) - corrected 14 August 2026, this previously said "Arial" a second time (also wrong in the carousel checklist above, fixed 13 August)
- [ ] No more than 3 distracting links per email (keep focus on the primary CTA)
- [ ] For sequences and broadcasts: confirmed in Mailchimp (not ActiveCampaign - corrected 14 August 2026)
- [ ] For one-time broadcast/announcement emails specifically (added 14 August 2026): two A/B subject line variants using genuinely different patterns (never two rewordings of the same idea - see gps-ai-lead-magnet-builder Reference 02 Framework 4), one shared preview text tested against both (Framework 5), sent only after any linked funnel (landing page + automation) is live and tested
- [ ] For diagnostic apps: tested on mobile before publishing to Netlify
- [ ] Asset named per naming convention
- [ ] Logged in references/roadmap-tracker.md

---

## TIER D - Video/Narration Assets
*Apply to: video scripts, Descript narration scripts, voiceover-over-slides packages. Added 13 August 2026.*

- [ ] Narration word count matches target duration (~130 words/minute)
- [ ] Voice person correct for audience (third-person GPS-AI voice for public/thought-leadership; second-person direct address for client/internal/board - see gps-ai-report-video-pipeline MODE 1.5)
- [ ] Framework/model names appear as on-screen text only, never spoken in narration (see gps-ai-report-video-pipeline MODE 3.5)
- [ ] Speaker directions in [SQUARE BRACKETS], b-roll/visual cues in {CURLY BRACKETS} - per descript-video-producer conventions
- [ ] AI speech/Overdub candidates flagged with ⚡
- [ ] A separate plain-text narration-only file accompanies the full script document, so it can be pasted into Descript without retyping or formatting drift
- [ ] Structure follows WHY → WHAT → HOW → NEXT, closing on a CTA slide
- [ ] British English throughout
- [ ] GPS-AI brand slide-type palette applied if slides are GPS-AI-branded (DARK for title/CTA, WHITE for content, AMBER for action/priority content only)

---

## CTA BANK

Default CTAs by funnel stage. Apply when a brief's CTA is not yet specified.

### Awareness Stage CTAs (Tier B and Tier A top-of-funnel)
- "Download the AI Deskilling Self-Audit - free checklist"
- "Take the 5-minute AI Readiness Diagnostic"
- "Read the full article at [link]"
- "Follow Andrew Cooke for more on human-led AI"
- "Share this with a colleague navigating AI adoption"
- "What's your experience? Drop a comment below."

### Consideration Stage CTAs (Tier A long-form, nurture emails)
- "Book a 30-minute Discovery Session" (wording and link from gps-ai-contact-and-cta-standards)
- "Download the AI Governance Starter Pack"
- "See how GPS-AI's ALIGN→PROVE→SCALE works for organisations like yours"
- "Register for the next AI-Ready Workforce Workshop"
- "Request the Role Intelligence Report for your sector"

### Decision Stage CTAs (landing pages, conversion emails)
- "Secure your place - [Workshop name] [date]"
- "Start your ISO 42001 Gap Assessment"
- "Let's build your AI Strategy Roadmap - book here"
- "Enquire about GPS-AI Advisory Retainer"
- "Download the GPS-AI Capability Statement"

### Retention / Re-engagement CTAs
- "See what's new at GPS-AI - [link to latest article or product]"
- "You completed the AI Readiness Diagnostic [X months] ago. Here's what's changed."
- "Join our next workshop - exclusively for GPS-AI alumni"
- "Refer a colleague - book a joint strategy session"

### Accountants Daily / Third-Party Article CTAs
*(Soft only - publications rarely allow direct product links)*
- "Andrew Cooke is the founder of GPS-AI, a boutique AI transformation consultancy
  based in Western Australia. Connect on LinkedIn."
- "GPS-AI helps mid-market Australian organisations build AI strategies that work.
  Visit gps-ai.com.au"

---

## VOICE ANTI-PATTERNS - Quick Reference

Never use these regardless of context or client request:

| Anti-pattern | Why | Replace with |
|---|---|---|
| "Leverage cutting-edge AI solutions" | Vendor-speak | "Use AI tools that solve real problems" |
| "Best-in-class capabilities" | Vendor-speak | "Approaches that work in practice" |
| "Implement machine learning algorithms" | Tech-first | "Apply AI to [specific business problem]" |
| "AI will revolutionise your operation" | Overpromising | "AI can meaningfully improve [specific outcome]" |
| "You're falling behind competitors" | Fear-based without mitigation | "The organisations pulling ahead are doing three things differently" |
| "Drive innovation and transformation" | Generic platitude | "Build capability your organisation can sustain" |
| "End-to-end AI solutions" | Vendor-speak | "A clear path from problem to outcome" |
| Even-numbered lists (2, 4, 6, 8 items) | Off-brand | Restructure to 3, 5, or 7 |
| "In today's rapidly evolving landscape" | Filler opening | Start with the specific insight or hook |
| "It goes without saying" | Undercuts your point | Say it, or remove it |
