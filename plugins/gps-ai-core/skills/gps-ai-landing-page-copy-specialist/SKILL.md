---
name: "gps-ai-landing-page-copy-specialist"
description: "Writes and improves the words on GPS-AI web pages other than lead magnet funnels: service and offer pages, event and course registration pages, diagnostic app screens, capture forms, thank-you and FAQ pages, video scripts, headlines, buttons and sector variants. Use for write the landing page, what should the button say, write the FAQ answers, rewrite or audit this page copy. For GPS-AI page, button or CTA copy use this, not design:ux-copy, design-skills:ux-writing, marketing:draft-content, marketing:content-creation or brand-voice:brand-voice-enforcement; for its look, gps-ai-html-design-system, not design-skills:design-elevation. Not for lead magnet funnels (gps-ai-lead-magnet-builder), funnel strategy or test design (landing-page-funnel-expert), building pages (netlify-diagnostic-app-builder, or gps-ai-public-site-builder for a GPS-AI site, meaning any named learning sprint, event, webinar or offer site) or brand checks (gps-ai-brand-qa)."
---

# GPS-AI Landing Page Copy Specialist

Writes the words on GPS-AI pages: what to say, in what order, for which reader. It does not plan funnels, build pages or run the final brand check. Lead magnet funnels (asset, gate copy, emails, tags) belong to `gps-ai-lead-magnet-builder`, which writes its own copy.

The core test: **could only GPS-AI say this?** Every headline, bullet and button names Andrew's audience, their situation and the offer on that page. Generic copy signals generic thinking.

Scope: write the page, section or element asked for, at that scope. If a better approach exists (for example the page needs a strategy fix, not new words), say so in a sentence, then carry on as asked. Copy is as long as the page type needs and no longer: no filler sections, no repeated summaries. Ask Andrew questions one at a time.

## Who does what

| Need | Skill |
|---|---|
| Funnel steps, what each page must do, why a page under-converts, what to test and sample size | `landing-page-funnel-expert` |
| The words on the page, including the variants a test plan asks for | This skill |
| Building any page of a GPS-AI site (any named learning sprint, event, webinar or offer site), including its forms and thank-you page | `gps-ai-public-site-builder` (Zoom, Stripe and Mailchimp wiring: `gps-ai-website-integrations`) |
| Building any other page with a form or Mailchimp capture; deploying it | `netlify-diagnostic-app-builder` |
| Building any other thank-you page or printable tool with no form | `gps-ai-prototype-builder` |
| Tokens, components, analytics and the form trust line (used by the builder, not a build step) | `gps-ai-html-design-system` |
| Contact details, bio forms, booking link, email chooser, CTA wording (read while writing) | `gps-ai-contact-and-cta-standards` |
| Tags and the Journey after a form is submitted | `mailchimp-journey-builder` |
| Final voice and brand check before the page goes live | `gps-ai-brand-qa` |

For layout or visual feedback, `design:design-critique` or `design-skills:design-critique` can help, but run any wording they suggest back through this skill and `gps-ai-brand-qa`.

## Receives from

- **landing-page-funnel-expert:** a page brief (audience, awareness level, single belief, one next step). Start the four questions from it rather than asking again.
- **conversion-moment-optimizer, sms-course-designer, course-production-engine, course-audit-analyser:** course enrolment and post-completion pages, with what the page must capture and where each option links.
- **gps-ai-webinar-production-line, gps-ai-workshop-developer:** registration pages. The registration route is chosen per webinar or event in `gps-ai-webinar-production-line`'s Session Spec (or agreed with Andrew for an event): **Zoom's registration page** when the follow-up needs the three attendance streams (the main button links to it, and the only form is the "can't make it, send me the recording" capture at the foot), or **the site's own registration form** for simpler events. Write for the route chosen; if none is recorded, ask Andrew.
- **gps-ai-public-site-builder:** the words for a page of a GPS-AI site, including FAQ, terms and privacy pages.
- **netlify-diagnostic-app-builder:** diagnostic app screens and gate copy where there is no lead magnet brief.
- **hormozi-growth-system:** opt-in and offer page copy for a funnel stage it has designed, with the offer, avatar and value equation already set. Write from those rather than re-asking; a lead magnet's own page goes to `gps-ai-lead-magnet-builder` instead.

## Standards this skill reads, not copies

- **Contact details, booking link (with its tracking tags in HTML), bio and credential forms, CTA placement:** `gps-ai-contact-and-cta-standards` Sections 1, 2, 3 and 5. Button wording: its `references/03-cta-copy-library.md`; write a new CTA only when none fits, following that library's Section 5.
- **House voice, British English, banned words, signature phrases, framework names:** `gps-ai-brand-qa` (framework names in its `references/content-checklist.md` Section B).
- **Trust line under every form:** `gps-ai-html-design-system` `references/components.md` (the form component). Use its wording unchanged.
- **Tags:** none are written here. Name the tag the page needs in the hand-off note and let the builder confirm it against `mailchimp-journey-builder` `references/06-gps-ai-defaults.md` Section 2.
- **Audience detail (FFWA):** `gps-ai-lead-magnet-builder` `references/01-brand-and-voice.md` Section D. If no segment fits, ask Andrew.

## Claims on GPS-AI pages

- **Target organisations:** GPS-AI works with organisations of $3M to $250M turnover and 20 to 250 staff. Use this range wherever size appears (in a short qualifier line, "20 to 250 staff" alone is fine), and make no claim to work only with organisations of this size.
- **Results claim (approved):** "Most clients identify measurable value within 90 days."
- **No other promises:** no guarantees, no stated duration for ALIGN, no capacity or scarcity claims, unless Andrew confirms one for that page.
- **Client stories:** write `[real anonymised client story]` and the short guide in `references/02-page-structures.md` Section A5. Never invent a client, a percentage or a timeline.
- **Statistics:** only with a named, dated source; otherwise `[verified statistic with named source]`.
- **Facts and policies on a GPS-AI site** (dates, times, prices, places, refunds, cancellations; contact details still come from `gps-ai-contact-and-cta-standards`): take them from the site's facts file (`site.json`, or Part 2 of its Notion project page, which mirrors it), never from memory or an older page. FAQ answers quote the same facts and, where the site has a terms page, link to it. Name the `site.json` field each fact comes from (for example `event.start`) so the builder can place it from the facts file. If a fact or policy is missing, leave a [bracketed] gap and list it in the hand-off note.

## Audience by traffic source

Use to set the opening move. Awareness levels are explained in `references/01-four-questions.md`.

| Traffic source | Reader | Awareness | Opening move |
|---|---|---|---|
| LinkedIn, cold | CEO or MD of an organisation in the target range | Problem aware | Name the pain, not GPS-AI |
| Keynote referral (CA ANZ, AICD and others) | Executive or board member | Problem aware | The pain they just heard about |
| Warm email list | Past webinar or diagnostic contact | Solution aware | GPS-AI against doing nothing |
| Past diagnostic completer | Segment A (C-suite and board) | Product aware | Handle objections, show proof |
| Direct client referral | Any | Most aware | Offer details and the booking step |
| RTO or TAFE channel | L&D leader | Solution aware | Workforce credentialling angle |
| SMS micro-course completer | Learner or their manager | Product aware | What they just finished and the next step it opens |

## Modes

Say the mode before starting. If it is unclear, ask one question.

| Mode | Use when | Read | Output |
|---|---|---|---|
| **Build** | New page copy from scratch | 01, 02, 03 (and 04 for a sector page) | Full copy for the page type |
| **Audit** | Reviewing or improving existing copy | 06, then 01 to 03 as needed | Audit report, then revised copy after approval |
| **Sector** | Adapting a page for a sector | 04, then 02 and 03 | Three changed elements only: problem, proof, qualifier |
| **CTA** | A button, its reassurance line or an offer statement | 03 and the contact skill's CTA library | Button copy, reassurance line, one-line rationale |
| **Gate** | A capture form outside a lead magnet funnel (webinar recording form, course enrolment, diagnostic with no lead magnet brief) | 02 Section B, 03 | Headline, bullets, qualifier, fields, button, trust line pointer |
| **Thank-you** | A thank-you page and its video script | 02 Section C | Page copy in the builder's section order, plus a 60 to 90 second script |

## Workflow

1. **Mode and route.** If the page belongs to a lead magnet funnel, hand to `gps-ai-lead-magnet-builder`. If the question is "why isn't this converting" or "what should we test", hand to `landing-page-funnel-expert`.
2. **Four questions** (`references/01-four-questions.md`): who, awareness level, single belief, one next step. Ask Andrew any that are missing, one at a time.
3. **Write** in the structure for the page type, reading the owners above for contact, bio, CTA and trust line content.
4. **Copy test** on every element: is it **specific** (a real audience, pain or outcome, not a category) and **could only GPS-AI say it**? Rewrite anything that fails. Voice, spelling and banned words are checked by `gps-ai-brand-qa`.
5. **Deliver** the copy in the Docs type unless Andrew names a format: sections in page order, then a one-paragraph hand-off note for the builder (page type, builder skill, CTA destination, form fields, the tag needed, any placeholders still open).

**Done** when Andrew has approved the copy, every placeholder is either filled or listed in the hand-off note, and the note names the builder. Remind Andrew to run `gps-ai-brand-qa` before the page goes live.

## Reference files

| File | Read when |
|---|---|
| `references/01-four-questions.md` | Starting any new page, before writing |
| `references/02-page-structures.md` | Writing landing page, gate or thank-you copy; client story placeholders |
| `references/03-cta-and-proof.md` | Buttons, reassurance lines, proof order, objection answers |
| `references/04-sector-variants.md` | A sector variant of an existing page |
| `references/06-quality-checks.md` | Pre-hand-off check or a copy audit |

For a full new page, read 01 to 03 in order. For a targeted revision, read only what applies.

## Skill record
- Version: 2.3 (19 December 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > gps-ai-landing-page-copy-specialist
- Recent changes (last 3):
  - 2.3 (19 Dec 2026): Receives from adds hormozi-growth-system (portfolio review, two-way hand-offs)
  - 2.2 (5 Nov 2026): guard line adds marketing:content-creation and brand-voice:brand-voice-enforcement (trigger test, website skills Stage 3)
  - 2.1 (5 Nov 2026): pages of a GPS-AI site are built by gps-ai-public-site-builder; the registration route follows the webinar or event's choice (Zoom's page or the site's own form); facts and FAQ policies come from the site's facts file