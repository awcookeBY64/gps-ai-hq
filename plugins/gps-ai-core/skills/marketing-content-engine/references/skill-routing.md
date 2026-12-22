# Skill Routing - Mode 4 Full Reference

Full routing table for all asset types. Load this file when invoking Mode 4.
Also contains delegation tiers and conditional integration logic.

## Contents
- Full Asset Routing Table
- Conditional Integration Logic
- Delegation Tier Reference

---

## Full Asset Routing Table

| Asset Type | Primary Skill | Supporting Skills | Delegation Tier | Notes |
|---|---|---|---|---|
| Pillar article (1,500-2,000w) | thought-leadership-writer | infographic-ideation, linkedin-content-optimizer | B | thought-leadership-writer supplies three pull quotes with the article; LinkedIn posts in the same run |
| Blog post / cluster post (800-1,200w) | thought-leadership-writer | linkedin-content-optimizer | B | Link back to pillar post |
| Accountants Daily article | thought-leadership-writer | technical-research-translator (if research-led) | B | Adapt from existing pillar; new hook for accounting audience |
| LinkedIn text post (single) | linkedin-content-optimizer | thought-leadership-writer (if new angle) | A or B | Andrew voice default; produce 3 variants per run |
| LinkedIn carousel (8-12 slides) | branded-carousel-generator (GENERATE for the script, BUILD for the Canva build) | linkedin-content-optimizer (caption and first comment only), infographic-ideation (only if a single-image infographic is wanted instead) | B or C | branded-carousel-generator is the single carousel owner. Outline review before generation is mandatory in Canva; verify slide colours against brand tokens after generation, because AI generation has introduced off-brand accent colours even when briefed against them (see references/campaign-pipeline.md, Stage 6). |
| LinkedIn document post (PDF) | branded-carousel-generator | linkedin-content-optimizer (caption and first comment only) | B or C | Same build as a carousel, exported as PDF; Andrew schedules or posts it with his own scheduling tool |
| LinkedIn newsletter (1,000-2,500w) | thought-leadership-writer | linkedin-content-optimizer | B | Distinct angle from weekly posts |
| Pull quotes from non-article assets (talks, transcripts, existing posts) | linkedin-content-optimizer | branded-carousel-generator (turns approved quotes into slides) | C | On request only. Articles arrive from thought-leadership-writer with their own three, so do not extract a second set |
| Infographic / cheat sheet (single or series) | infographic-ideation | - | C | Nano Banana prompt pack in the GPS-AI look, or a Design artifact when exact wording matters; series handled inside infographic-ideation |
| AI Readiness Diagnostic (Netlify app) | netlify-diagnostic-app-builder | gps-ai-landing-page-copy-specialist (screen and page copy; gps-ai-lead-magnet-builder if it is a lead magnet) | B | Deploy to Netlify; connect Mailchimp capture |
| Checklist / PDF lead magnet | gps-ai-lead-magnet-builder | docx, pdf, infographic-ideation (if visual-heavy) | C | Corrected 13 August 2026 - gps-ai-lead-magnet-builder owns the Checklist/Audit Template/Diagnostic Tool format specs (1-page constraint for checklists, odd-numbered dimensions for diagnostics) and was previously missing from this table entirely |
| Audit tool (scored) | netlify-diagnostic-app-builder OR xlsx | dataviz (built-in, for any results charts) | B | Choice depends on interactivity required |
| Mailchimp newsletter edition | thought-leadership-writer | docx + gps-ai-document-style-system (formatting) | B or C | Mailchimp HTML template; 400-700 words; 1 primary CTA. Corrected 13 August 2026 - was routed to the then ActiveCampaign-specific email-sequence-builder (Andrew does not use ActiveCampaign). |
| Mailchimp lead-magnet nurture sequence (Classic Automation, tag-triggered) | gps-ai-lead-magnet-builder | mailchimp-journey-builder (tags, UTM, merge-tag syntax, compliance), docx + gps-ai-document-style-system (integration guide) | B | Added 13 August 2026 - distinct from the two rows below. This is what actually fires when a lead magnet's tag is applied; produces the setup guide + copy-paste HTML per email. Confirmed working end-to-end (setup steps, tags, HTML) in the Review Ceiling Model campaign build. |
| Mailchimp initial announcement email (one-time broadcast, A/B subject tested) | thought-leadership-writer | docx + gps-ai-document-style-system (4-pass reviewed Word doc), HTML built directly | B | Added 14 August 2026 - core stage on every campaign (Mode 9 Stage 5), was missing from this table entirely until flagged. Mandatory A/B subject line test using two genuinely different patterns (see gps-ai-lead-magnet-builder Reference 02 Framework 4) plus one shared preview text (Framework 5). Send only after the landing page and nurture sequence rows above are live and tested. |
| Mailchimp welcome sequence (5 emails, general new-subscriber onboarding, not tied to a specific lead magnet) | email-sequence-builder (copy) + mailchimp-journey-builder (build) | thought-leadership-writer | B | Corrected 13 August 2026 (was routed to the then ActiveCampaign-specific email-sequence-builder); re-routed to email-sequence-builder on 8 October 2026 after its Mailchimp rewrite. Confirmed 14 August 2026: this is a real, needed flow - Andrew confirmed subscribers do join the list outside of lead magnets (direct sign-up, event contacts, referrals, manual adds), and they currently receive no onboarding. Trigger: "Subscriber added to audience" (general, not tag-based). Not yet built - a genuine gap, not a stale template row. |
| Mailchimp re-engagement sequence (dormant subscribers) | email-sequence-builder (copy) | mailchimp-journey-builder | B or C | Added 13 August 2026, replacing the ActiveCampaign row that was here (Andrew does not use ActiveCampaign). 3-email maximum; confirm dormant threshold (60/90/180 days). Tag-triggered on inactivity, same Classic Automation pattern as the lead-magnet nurture row above. |
| Other Mailchimp sequences (client onboarding, post-meeting or webinar follow-up, content-led series, tiered post-diagnostic nurture on request) | email-sequence-builder (copy) | mailchimp-journey-builder (build), meeting-intelligence (Post-Meeting Action Pack as input) | B | Added 8 October 2026 - email-sequence-builder was rewritten for Mailchimp. Not for a lead magnet's own funnel (gps-ai-lead-magnet-builder). |
| Case study | case-study-producer | infographic-ideation, thought-leadership-writer | B | Requires win/engagement data from Andrew; anonymise by default |
| Workshop content (in-person) | gps-ai-workshop-developer | presentation-architect | B | Specify format (full-day / half-day / 2-hr) |
| Webinar content | gps-ai-webinar-production-line | presentation-architect | B | Specify platform (Teams / Zoom) and duration |
| AI Deskilling Workshop full suite | gps-ai-workshop-developer | presentation-architect | B | Includes facilitator guide, participant workbook, slides |
| Keynote abstract / conference submission | thought-leadership-writer | presentation-architect | A | Includes: 250-word abstract + Andrew bio + 3 session outcomes |
| Presentation / slide deck | pptx | presentation-architect | B | Load pptx SKILL.md first; GPS-AI brand template |
| SMS micro-course | sms-course-designer | learner-emotional-arc-designer, au-sector-content-specialist | B | Confirm sector and day count |
| Human-Led Leadership Cert II, III or IV content (VET) | hla-course-builder | learning-resource-developer, rto-compliance-checker | B | Other VET courses: course-production-engine (VET blueprint) |
| Landing page | gps-ai-landing-page-copy-specialist (page copy; a lead magnet's own page is gps-ai-lead-magnet-builder) | netlify-diagnostic-app-builder (coded/Netlify build), landing-page-funnel-expert (funnel strategy or conversion tests only) | B | Confirm CTA and lead capture mechanism before starting. Corrected 13 August 2026 - confirm EARLY whether the page will be coded (Netlify) or built in Mailchimp's own builder, since the copy structure differs (template markers vs. Mailchimp's actual content blocks) and writing the wrong one produces a stale, unused draft. |
| Governance brief / board pack | iso-42001-implementation | thought-leadership-writer | B | Specify audience (board / executive / staff) |
| ROI business case | roi-business-case-builder | thought-leadership-writer | B | Requires client or sector data from Andrew |
| Research-driven article | technical-research-translator FIRST | thought-leadership-writer | B | Always run translator before writer; receive Mode C brief |
| Video / audio script (talking-head) | descript-video-producer (SCRIPT mode) | - | A or B | Format: hook + 3 points + CTA; target under 5 min |
| Video / audio script (voiceover over slides, from an existing article/report/tool) | gps-ai-report-video-pipeline | descript-video-producer (script formatting conventions, Descript setup), slide-narration-video-builder (ffmpeg assembly) | B | Added 13 August 2026 - was previously missing; the talking-head row above does not cover slides+voiceover. Always ask audience/purpose/tone/branding first (report-video-pipeline MODE 1.5) - never assume public/GPS-AI-branded by default. |
| Partner / referral content pack | thought-leadership-writer (lead); case-study-producer for consented client case studies only | proposal-generator | B | Tailor to specific partner (RSM, CA ANZ firm, etc.) |
| Podcast pitch, guest prep, own-show episode, show notes, article to audio episode | gps-ai-podcast-producer | descript-video-producer (recording, editing, AI voice), linkedin-content-optimizer and thought-leadership-writer (repurposing) | B | Guest mode includes the pitch: hook, 3 topic angles, Andrew bio, social proof |
| Prompt book, book chapter, business book | gps-ai-long-form-publisher | gps-ai-lead-magnet-builder (prompt-book lead magnet funnel), gps-ai-document-style-system (branded Word and PDF) | B | Confirm the prompt book's use first: lead magnet, paid product, handout or client deliverable |
| Media pitch / press release | thought-leadership-writer | - | B | Include: news hook, Andrew's unique angle, availability |
| Testimonial capture + deployment | case-study-producer | infographic-ideation, thought-leadership-writer | A then C | Andrew captures; Claude formats and deploys |
| SOP / process document | sop-generator | - | B or C | For VA handoff documentation |
| Stakeholder empathy map | stakeholder-empathy-mapping | - | B | Use before any major content campaign targeting new segment |

---

## Conditional Integration Logic

### IF research paper / whitepaper / report provided
→ **FIRST**: technical-research-translator (Mode C: Thought Leadership Extraction)
→ **THEN**: thought-leadership-writer receives the structured brief from Mode C
→ **NEVER** write from research directly without the translator step

### IF content targets accounting / CA ANZ / financial services audience
→ Consider Accountants Daily as primary distribution channel
→ If the organisation is also an RTO or training provider, use ai-transformation-consulting (its education-provider reference, references/sector-education-providers.md)
→ Frame ROI and governance angles; The Accountable CFO and Responsible GM personas apply

### IF content relates to ISO 42001 / AI governance / board obligations
→ iso-42001-implementation for framework accuracy, Annex A control references
→ thought-leadership-writer for narrative and pillar structure
→ Specify audience tier: board (non-exec) / executive (C-suite) / operational (managers)

### IF content is for a workshop, webinar, or facilitated session
→ gps-ai-workshop-developer as primary skill (webinars: gps-ai-webinar-production-line)
→ pptx for slide output (load pptx SKILL.md before starting)
→ course-production-engine if it is a multi-session course or programme
→ presentation-architect if narrative flow and slide structure is the primary need

### IF email nurture or re-engagement campaign
→ Mailchimp only - Andrew does not use ActiveCampaign (confirmed 13 August 2026)
→ **Confirm FIRST**: is this triggered by a specific lead magnet's tag (→ gps-ai-lead-magnet-builder
  + mailchimp-journey-builder, Classic Automation), or a general list-wide flow (welcome/re-engagement)?
→ Sequences that are not lead-magnet-triggered (welcome, re-engagement, onboarding, post-meeting or webinar follow-up, content-led series) → email-sequence-builder for the copy, then mailchimp-journey-builder for the build
→ Check meeting-intelligence for any Post-Meeting Action Pack that pre-populates parameters

### IF client win, engagement outcome, or positive feedback received
→ case-study-producer immediately - do not wait, detail fades fast
→ infographic-ideation for one-page visual case study (social distribution)
→ linkedin-content-optimizer for the LinkedIn story post (with the client's permission)

### IF keynote or talk has just been delivered
→ MODE 5B (Talk Extraction Protocol) within 48 hours - do not wait
→ Inputs: talk title, venue, audience type, key themes, any slides or notes
→ This single step generates 8-10 derivative assets

### IF VET / TAFE / RTO is the primary audience or context
→ ai-transformation-consulting (its education-provider reference, references/sector-education-providers.md) to connect GPS-AI methodology to compliance language
→ sms-course-designer if micro-course delivery is relevant
→ rto-compliance-checker if any content will be used in formal RTO delivery

### IF content is for a partner (RSM, accounting firm, RDA, AICD chapter)
→ case-study-producer + thought-leadership-writer for content
→ Confirm voice split: Andrew angle on Andrew's channels; partner voice on theirs
→ Both parties publish independently for reach multiplication
→ Require partner review and approval before any co-branded publication goes live

### IF producing a series (3+ related assets)
→ infographic-ideation (series mode) for visual series
→ Brief all assets in the series before producing any - ensures consistent framing
→ Publish in planned sequence; do not release out of order

---

## Delegation Tier Reference

| Tier | Who does it | When to apply |
|---|---|---|
| **A - Andrew only** | Andrew personally; cannot be delegated | Opinion-led LinkedIn posts (Andrew voice), keynote delivery, client intelligence input, partner approval decisions |
| **B - Andrew + Claude** | Claude produces from Andrew's IP; Andrew reviews | Pillar articles, workshop content, complex briefs, governance docs, case studies, all third-party adaptations |
| **C - Claude → VA** | Claude produces complete output; VA executes or uploads | Lead magnet formatting, scheduling-tool posting, Mailchimp template build, infographic execution, Notion inventory updates, Accountants Daily submission formatting |

Apply delegation tier to every brief at Mode 3 stage.
When routing in Mode 4, confirm the tier and identify the next action owner before post-production.
