---
name: "gps-ai-contact-and-cta-standards"
description: "GPS-AI contact details, bio and credential forms, booking links with UTM tracking and the tool slug register, the email chooser, the Andrew block, CTA copy and the newsletter subscribe standard."
---

# GPS-AI Contact and CTA Standards

The one place these values live. Copy them exactly; never retype them from memory or from another skill, because copies drift. When a value changes, change it here and nowhere else.

## Section 1 - Contact details

| Item | Value |
|---|---|
| Email | `andrew.cooke@business-gps.com.au` |
| Booking link (Calendly) | `https://calendly.com/growth-and-profit/gps-ai-discovery-session` |
| Booking link for individuals (Calendly) | `https://calendly.com/growth-and-profit/ai-personal-strategy-call` (AI Personal Strategy Call; see the rule below) |
| Booking link for GPS-AI Apps (Calendly) | `https://calendly.com/growth-and-profit/getting-the-most-from-ai` (Getting the Most from AI; see the third event rule below) |
| Booking link for the Last Mile campaign (Calendly) | `https://calendly.com/growth-and-profit/scorecard-review` (Scorecard Review; see the fourth event rule below) |
| Booking link for AI agent content (Calendly) | `https://calendly.com/growth-and-profit/ai-agent-readiness-check` (AI Agent Readiness Check; see the fifth event rule below) |
| Website | `gps-ai.com.au` (link target `https://gps-ai.com.au`) |
| Phone | `+61 (0)401 842 673` |
| Email From name (Mailchimp and any email sent to a list) | `Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)` |
| Name | Andrew Cooke (no middle name or initial) |
| Title, long | Founder & Managing Director, GPS-AI |
| Title, short | Founder & MD, GPS-AI |
| Brand | GPS-AI, written out as GPS-AI (Growth & Profit Solutions AI) on first mention |
| Location | Bunbury / Perth, Western Australia |
| Discovery session length | 20 minutes ("20-minute" as an adjective), matching the live Calendly event (Andrew, 22 Dec 2026). Reference 03 still says "30-minute" in two places: use 20-minute until it is corrected at the next review |
| AI Personal Strategy Call length | 15 minutes ("15-minute" as an adjective) |
| Getting the Most from AI length | 15 minutes ("15-minute" as an adjective), on Zoom |
| Scorecard Review length | 15 minutes ("15-minute" as an adjective), on Zoom |
| AI Agent Readiness Check length | 15 minutes ("15-minute" as an adjective), on Zoom |
| Copyright default (new and reissued documents) | `© Andrew Cooke [year]` |

**From name rule** (Andrew, 23 Nov 2026). Every email GPS-AI sends from Mailchimp, including the newsletter, campaigns and every Journey email, uses the From name in the table, with the email address in the table. It is also the audience default in GPS Mailing List v1. It replaces "Andrew Cooke, GPS-AI", "Andrew Cooke" and "Growth & Profit Solutions AI". Where an older reference file says otherwise, this rule wins.

**Phone rule.** Include the phone number only in the Summary "About Andrew Cooke" form (Section 2), or when Andrew asks for it in a specific deliverable. Leave it out everywhere else (this is brand QA check K5), so the booking link stays the main way in.

**Two booking events** (Andrew, 8 Dec 2026). The 20-minute GPS-AI Discovery Session stays the default for anything aimed at an organisation, its leaders or a buyer. The 15-minute **AI Personal Strategy Call** is for individuals talking about their own use of AI: first used for Personal Soundings (AI Soundings P26-035: the personal report, its sample, its emails), and for any later GPS-AI piece written to one person about their own work rather than their organisation.
- **Wording:** "15-minute AI Personal Strategy Call"; button "Book Your AI Personal Strategy Call". Never "Discovery Session" for this event.
- **One event per piece.** A page, report or email sequence uses one booking event throughout, so the reader never chooses between two calls.
- **Brand checks.** `gps-ai-brand-qa` checks K2 (exact Calendly link), K3 (session length) and F2 (event wording) pass either event when its link, length and wording match each other and the audience above; the Discovery Session values still apply everywhere else.
- **Tracking slug** registered 8 Dec 2026: `ai-soundings-personal` (Personal Soundings report, sample and emails; sources `report`, `sample`, `email`). Fold it and the event into Reference 01 (Tool Slug Register and the constants block) at the next skill-optimiser review. `gps-ai-document-style-system` `brand.js` holds only the Discovery Session link; Word documents for individuals pass the personal link in their own build until that is folded in too.

**Third booking event: Getting the Most from AI** (Andrew, 14 Dec 2026). A 15-minute Zoom session for people who want a second pair of eyes on their own idea for an app, their tools or where to start safely. It is the booking event for GPS-AI Apps (apps.gps-ai.com.au, the Apps home page and every app page, starting with Build Your App: Meeting Prep in Claude) and for any later piece that invites readers to build or improve their own AI tools. The event's three invitee questions are: what they want to get from the session (required), which AI tools they use (optional, multiple choice) and a one-line description of their idea (optional).
- **Wording:** "15-minute Getting the Most from AI session"; button "Book Getting the Most from AI". Never "Discovery Session" or "AI Personal Strategy Call" for this event.
- **One event per piece.** A page uses one booking event throughout, so the reader never chooses between calls.
- **Brand checks.** `gps-ai-brand-qa` checks K2 (exact Calendly link), K3 (session length) and F2 (event wording) pass this event when its link, length and wording match each other and the audience above. Fold it into those checks and Reference 01's constants block at the next skill-optimiser review.
- **Tracking slugs** registered 14 Dec 2026 (add to Reference 01's Tool Slug Register at the next review; use `utm_source=landing&utm_medium=web`):

| Page | Slug | Full UTM value |
|---|---|---|
| GPS-AI Apps home page | `apps-hub` | `utm_source=landing&utm_medium=web&utm_campaign=apps-hub` |
| Build Your App: Meeting Prep in Claude | `build-your-app-meeting-prep` | `utm_source=landing&utm_medium=web&utm_campaign=build-your-app-meeting-prep` |
| Build Your App: Follow-ups in Claude (registered 15 Dec 2026) | `build-your-app-follow-ups` | `utm_source=landing&utm_medium=web&utm_campaign=build-your-app-follow-ups` |
| Build Your App: Compare Versions in Claude (registered 15 Dec 2026) | `build-your-app-compare-versions` | `utm_source=landing&utm_medium=web&utm_campaign=build-your-app-compare-versions` |
| Build Your App: Spreadsheet Sense-Check in Claude (registered 17 Dec 2026) | `build-your-app-spreadsheet-sense-check` | `utm_source=landing&utm_medium=web&utm_campaign=build-your-app-spreadsheet-sense-check` |

Each new app page registers its own slug here when it is built, in the form `build-your-app-<app-name>`.

**Fourth booking event: Scorecard Review** (Andrew, 17 Dec 2026). A 15-minute Zoom call for leaders who have taken the Last Mile Scorecard, or who have an AI tool or pilot that hasn't changed the work, to talk through their result and agree one change. It was copied from the AI Personal Strategy Call event, with its own description and a second invitee question (their Scorecard band and weakest area, or the tool or pilot they want to discuss). It is the booking event for every asset in the Last Mile of AI Adoption campaign: the blog and LinkedIn articles, the Last Mile Scorecard (app code `lms`), the Last Mile Toolkit, the Frontline Co-Design Session Kit, the hub page and the Last Mile Sprint page. It is an approved exception to the Discovery Session default for organisation-focused pieces, for this campaign only (Andrew chose a lower-commitment first call, 17 Dec 2026). The Discovery Session stays the next step after it.
- **Wording:** "15-minute Scorecard Review"; button "Book your 15-minute Scorecard Review". Never "Discovery Session", "AI Personal Strategy Call" or "Getting the Most from AI" for this event.
- **One event per piece.** A page, document or email sequence in the campaign uses only this event, so the reader never chooses between calls.
- **Brand checks.** `gps-ai-brand-qa` checks K2 (exact Calendly link), K3 (session length) and F2 (event wording) pass this event when its link, length and wording match each other and the campaign above. Fold it into those checks and Reference 01's constants block at the next skill-optimiser review.
- **Tracking slugs** registered 17 Dec 2026 (add to Reference 01's Tool Slug Register at the next review):

| Page or tool | Slug | Full UTM value |
|---|---|---|
| The Last Mile Scorecard (Netlify site `gps-ai-last-mile-diagnostic`) | `last-mile-scorecard` | `utm_source=tool&utm_medium=web&utm_campaign=last-mile-scorecard` |
| Last Mile hub page (Netlify site `gps-ai-last-mile-hub`) | `last-mile-hub` | `utm_source=landing&utm_medium=web&utm_campaign=last-mile-hub` |
| Last Mile Sprint offer page | `last-mile-sprint` | `utm_source=landing&utm_medium=web&utm_campaign=last-mile-sprint` |

Word and PDF assets in the campaign use the plain link.

**Fifth booking event: AI Agent Readiness Check** (Andrew, 18 Dec 2026). A 15-minute Zoom call for SME leaders and AI users who are unsure what their business needs in place before anyone switches on an AI agent that can act on a computer. It was copied from Getting the Most from AI, with its own description and invitee questions: which question from the article they are least sure how to answer, or what they most want to sort out about AI agents (required); which AI tools they use (optional, multiple choice); and their role and roughly how many people in the business use a computer for work (optional). It is the booking event for the article "AI just took the mouse" (18 Dec 2026) and any later GPS-AI piece about AI agents that act on a computer. It is an approved exception to the Discovery Session default for these pieces (Andrew chose a 15-minute first call, 18 Dec 2026); the Discovery Session stays the next step after it.
- **Wording:** "15-minute AI Agent Readiness Check"; button "Book your 15-minute AI Agent Readiness Check". Never "Discovery Session", "AI Personal Strategy Call", "Getting the Most from AI" or "Scorecard Review" for this event.
- **One event per piece.** A page, article or document about AI agents uses only this event, so the reader never chooses between calls.
- **Brand checks.** `gps-ai-brand-qa` checks K2 (exact Calendly link), K3 (session length) and F2 (event wording) pass this event when its link, length and wording match each other and the audience above. Fold it into those checks and Reference 01's constants block at the next skill-optimiser review.
- **Tracking slug** registered 18 Dec 2026: `ai-agent-readiness-check` (add to Reference 01's Tool Slug Register at the next review). The QR code uses a new source label, `qr` with `utm_medium=print`, for printed or on-screen QR codes:

| Where | Full UTM value |
|---|---|
| GPS-AI blog article | `utm_source=blog&utm_medium=web&utm_campaign=ai-agent-readiness-check` |
| LinkedIn article | `utm_source=linkedin-article&utm_medium=social&utm_campaign=ai-agent-readiness-check` |
| QR code (print and slides) | `utm_source=qr&utm_medium=print&utm_campaign=ai-agent-readiness-check` |

Word and PDF assets use the plain link.

**Copyright default** (Andrew, 13 Nov 2026):
- **Exactly as written.** Use the line in the table, with nothing added to the line itself: no comma after the name, and no "All rights reserved." at the end. Other footer items may sit beside it after a ` | ` or on a line of their own.
- **The year.** The current year, or the document's own date where it has one (the "current as at" date on role and sector briefing pages). Code works the year out; a template never types it.
- **Where it applies.** New documents, and documents built or reissued from 13 November 2026. Shipped documents keep their current footer until next edited; existing HLA files keep theirs even then (`hla-course-builder`); the series named in `gps-ai-brand-qa` (shipped-look exception) keep theirs until the series is complete.
- **Two deliberate differences.** AI agent reply footers carry the name only, "© Andrew Cooke", because a running agent cannot update its year (`ai-agent-builder`, Block 3). HLA courseware keeps "All rights reserved." on its cover line and its RTO licensing wording (`document-formatting-branding`, HLA brand pack).
- **Owner name.** Whether the line should name Andrew Cooke or the trading entity (Advantage Business Consulting Pty Ltd as trustee for the Chalfont Trust, trading as Blue Sky GPS) is open with Andrew's accountant or solicitor (13 Nov 2026); Claude does not advise on it. When it is settled, change the table here; the weekly stale-value check finds the copies.

**Discovery Session links in articles and posts** (registered 22 Dec 2026, Andrew; the marketing reviewer's MK-M3 checks for them). Slug `discovery-session`; add `utm_content=<piece-slug>` to tell pieces apart:

| Where | Full UTM value |
|---|---|
| GPS-AI blog article | `utm_source=blog&utm_medium=web&utm_campaign=discovery-session` |
| LinkedIn article | `utm_source=linkedin-article&utm_medium=social&utm_campaign=discovery-session` |
| LinkedIn post (first comment) | `utm_source=linkedin&utm_medium=social&utm_campaign=discovery-session` |

Outside publications carry no booking call to action, so no tracked link (the bio rule in Section 2 applies).

**Booking links in HTML** carry tracking tags so Andrew can see which tool produced each booking: `?utm_source=tool&utm_medium=web&utm_campaign=<tool-slug>` (use `landing`, `email` or `linkedin` as the source where that fits). Word documents and print use the plain link. Full conventions, the slug register and the JavaScript constants block are in `references/01-contact-constants.md`.

**Slugs registered 25 Nov 2026 (AI & Business Growth Hub, P26-014; live at gps-ai-growth-hub.netlify.app).** Treat these as part of Reference 01's Tool Slug Register; fold them into its table at the next skill-optimiser review:

| Tool or page | Slug | Full UTM value |
|---|---|---|
| Empathy Map Lens (lead magnet tool pages, three editions) | `empathy-map-lens` | `utm_source=tool&utm_medium=web&utm_campaign=empathy-map-lens` (`utm_content` = edition; the PDF's button uses `utm_medium=pdf`) |
| FFWA toolkit (lead magnet tool pages, three editions) | `ffwa-toolkit` | `utm_source=tool&utm_medium=web&utm_campaign=ffwa-toolkit` (`utm_content` = edition; the PDF's button uses `utm_medium=pdf`) |
| Growth Hub Home, "Ask about membership" | `growth-hub-membership` | `utm_source=landing&utm_medium=web&utm_campaign=growth-hub-membership&utm_content=home` |
| Growth Hub Home, bio booking button | `growth-hub-home` | `utm_source=landing&utm_medium=web&utm_campaign=growth-hub-home&utm_content=bio` |
| Growth Hub Free tools, booking step per situation | `growth-hub-tools` | `utm_source=landing&utm_medium=web&utm_campaign=growth-hub-tools&utm_content=<situation>` (ai-change, workplace-change, customers) |

Mailchimp's follow-up emails for the two tools carry Mailchimp's own `utm_source` and `utm_campaign`; setting the registered slugs in each email's tracking settings is optional and a live Journey change (Andrew's yes).

## Section 2 - Bio and credentials

Pick the form that fits the space. If Andrew has not said which, offer the choices in plain words and let him pick. Use one form whole; never splice lines from different forms.

| Form | Best for | Contact line? |
|---|---|---|
| Short | Hero cards, assessment footers, tight spaces, email sign-offs (Journey, newsletter and announcement emails, under name and title; filled by `mailchimp-journey-builder` `scripts/fill_signoff.py`) | No |
| Medium | Results cards, proposal introductions, the Word signature block (Block D) | No |
| Long | Bio slides, formal proposals, Word cover pages | No |
| Extended "About Andrew" | The Extended "About Andrew" card (gated reports, long results pages), profile pages | No |
| Summary "About Andrew Cooke" | GPS-AI blog author block, speaker and event bios when the event allows a full paragraph with contact line, one-page profiles, document back pages, a full email signature only when Andrew asks | Yes |
| Presentation bio | Title or introduction slide | No |

This section holds the master copy of each form. Reference 04's HTML blocks carry exact copies (Block A the Short form, Block B the Medium form, the About card the Extended form), so a change here is copied there in the same edit. Block D (Word and print) carries no copy: its signature block points to the Medium form and its cover paragraph to the Long form, and code reads them from here at build time (`gps-ai-document-style-system`, `scripts/bio.js`). If a block and this section ever differ, this section is right and the block is fixed.

### Short
```
40 years across IBM · Oracle · EY · Australian SMEs · GAICD ·
London Business School MBA · ISO 42001 AI Management Systems Lead Implementer
```

### Medium
```
40 years in business transformation · IBM · Oracle · Ernst & Young ·
MBA, London Business School · GAICD · ISO/IEC 42001 AI Management Systems Lead Implementer
Keynote speaker: CA ANZ · CPA · IPA · AICD · RDA · Innovative Industries of
the Future 2026 (iiF2026) · South Regional TAFE · Mindshop International
```

### Long
```
Andrew Cooke is the Founder and Managing Director of GPS-AI (Growth &
Profit Solutions AI), a boutique AI transformation and governance
consultancy based in Bunbury/Perth, Western Australia. He brings 40 years
of cross-sector experience across IBM, Oracle, Ernst & Young and Australian
SMEs, holds an MBA from London Business School, is a Graduate of the
Australian Institute of Company Directors (GAICD), and is an ISO/IEC 42001
AI Management Systems Lead Implementer. Andrew is a keynote speaker for
CA ANZ, CPA Australia, IPA, AICD, RDA, Innovative Industries of the Future
2026 (iiF2026), South Regional TAFE and Mindshop International, and has
been published in Accountants Daily, Lawyers Weekly and The Brief (the Law
Society of WA).
```

### Extended "About Andrew"
```
After 40 years working inside IBM, Oracle and Ernst & Young, and alongside
Australian SMEs across professional services, manufacturing, local
government and the VET/TAFE sector, Andrew Cooke founded GPS-AI (Growth &
Profit Solutions AI) on a simple observation: most organisations don't fail
at AI because the technology is too hard - they fail because no one dealt
with the psychology, the governance, or the sequencing first.

Andrew holds an MBA from London Business School, is a Graduate of the
Australian Institute of Company Directors (GAICD), and is an ISO/IEC 42001
AI Management Systems Lead Implementer - the standard now underpinning how
mid-market Australian organisations govern AI safely and defensibly. That
combination of boardroom experience and technical AI-governance depth is
what sets GPS-AI apart from platform resellers and generalist consultancies:
problems first, platforms second; literacy before capability, governance
before deployment.

He is a sought-after keynote speaker for CA ANZ, CPA Australia, IPA, AICD,
RDA, Innovative Industries of the Future 2026 (iiF2026), South Regional
TAFE and Mindshop International, and his work and commentary have been
published in Accountants Daily, Lawyers Weekly and The Brief (the Law
Society of WA).
```

### Summary "About Andrew Cooke"
Andrew's own wording. Copy it exactly, without tidying, shortening or reordering. It differs from the other forms on purpose: it uses "ISO/IEC 42001 Lead Implementer", separates the keynote list with pipes, adds Leading the Future AI Summit 2026, shows the website as `www.gps-ai.com.au` and includes the phone number. Brand QA treats these as correct for this form.

Plain text (Word, email signatures, anywhere without links):
```
About Andrew Cooke

Andrew Cooke is Founder and Managing Director of GPS-AI (Growth & Profit
Solutions AI), helping Australian mid-market organisations adopt AI with
confidence and good governance. With over 40 years of business and
transformation experience across IBM, Oracle and Ernst & Young, to Australian
SMEs, he has an MBA from London Business School, a GAICD and ISO/IEC 42001
Lead Implementer credentials, he works with boards and leadership teams from
Bunbury and Perth, Western Australia.

Keynote speaker: CA ANZ | CPA | IPA | RDA | TAFE | Innovative Industries of
the Future 2026 (iiF 2026) | Mindshop International | Leading the Future AI
Summit 2026

andrew.cooke@business-gps.com.au | www.gps-ai.com.au | +61 (0)401 842 673
```

Linked (HTML, Notion, Word with live links): the same text, with the heading in bold, the email linked (in HTML through the email chooser, Reference 02, never a bare `mailto:`), and the website linked to `https://www.gps-ai.com.au` with `target="_blank" rel="noopener noreferrer"`.

### Presentation bio
This form is used on the standard intro slide (`Documents\GPS-AI-Workspace\02_Context\Brand\GPS-AI-Intro-Slide-Andrew-Cooke_v01.pptx`). If this wording, the email or the website changes, rebuild that slide as the next version (v02, v03) and update the links on the Notion page Voice & Brand > Standard Slides - Andrew Intro Slide. The slide shows the email and www.gps-ai.com.au but not the phone number.
```
Andrew Cooke
Founder & Managing Director, GPS-AI

40 years across IBM · Oracle · EY · Australian SMEs
GAICD · MBA, London Business School
ISO/IEC 42001 AI Management Systems Lead Implementer

Keynote speaker: CA ANZ · CPA · IPA · AICD · RDA · iiF2026 ·
South Regional TAFE · Mindshop International
```

## Section 3 - Email links and CTA buttons in HTML

- Every email link in an HTML page or tool opens the email chooser (Gmail, Yahoo Mail, Outlook.com, default mail app, copy the address, copy the subject line), with the subject and, where useful, a short message filled in. A bare `mailto:` sends most visitors to an email program they don't use, which breaks the path to a booking. Code: `references/02-email-chooser-code.md` (stand-alone pages and tools). The chooser uses coloured letter tiles, never company logos (trademarks; Andrew, 8 Nov 2026).
- The two GPS-AI site templates ship their own chooser (public template `src/site.js`; member hub `src/app.js`). On a template site use the template's copy; a change to how the chooser works goes into the templates through `gps-ai-website-starter`, never by hand-editing one site.
- The booking button is the primary call to action (solid teal, larger); email is secondary (outline or ghost style). Never two buttons of equal weight.

## Section 4 - Andrew credential blocks

| Where | Block | Photo? |
|---|---|---|
| HTML welcome screen | A (hero card) | Yes |
| HTML assessment or quiz screens | C (persistent footer, text only) | No |
| HTML results screen, before the CTA | B (results card) | Yes |
| Gated reports and long results pages | Extended "About Andrew" card | Yes |
| Word documents and print | D (signature block with the Medium form after the title, footer line, cover paragraph) | No |
| Presentations (slide 2 of every deck Andrew presents) | Standard intro slide "Your facilitator today": Presentation bio, email and website. Master in `02_Context\Brand\` (see `gps-ai-document-style-system`) | Yes |

CSS, HTML and the photo pattern for every block are in `references/04-andrew-block-css.md`; the blocks use the tokens from `gps-ai-html-design-system` and define no tokens of their own. The photo is `andrew-cooke-square.jpg` (640 x 640), kept in `gps-ai-webinar-production-line/assets/`; embed it as a base64 data URI in anything that ships, so the page stays one self-contained file. The "AC" initials are the fallback if the image fails, never the default.

## Section 5 - Call-to-action placement and wording

- **Trust before the ask.** Andrew's credentials come before the call to action, never after: content, then Andrew block, then CTA. A reader who has just seen who Andrew is will book; one asked first will not. One named exception, for GPS-AI blog articles only (Andrew, 12 Nov 2026): the booking call to action comes before the Summary bio at the end, because the article's first-person authority line has already built trust, and the bio's email and phone must not come before the booking button (`thought-leadership-writer`, elements 12 and 13). No other page type follows it.
- **Booking first, email second**, always.
- **Name the reader's situation, not the service.** The heading names their situation, the body says what GPS-AI will do about it, and the button is a verb plus a specific next step ("Book a Discovery Session", not "Learn More").
- **Multi-stage tools** use three touchpoints: Block A at the start, Block C during, Block B on the results screen before the CTA.

Ready-made wording for diagnostics, service lines (ALIGN, PROVE, SCALE), governance, workshops, landing pages and Word reports and briefings is in `references/03-cta-copy-library.md`. Write a new variant only when none fits, following the principles in its Section 5. Proposals carry no booking ask: signing is the call to action.

## Section 6 - Newsletter subscribe standard and sending rule

The AI & Business Growth Newsletter is GPS-AI's weekly email. That name is used everywhere from 23 Nov 2026; it replaced "The AI & Business Newsletter". Copy these values exactly (Andrew, 23 Nov 2026).

| Item | Value |
|---|---|
| Newsletter name | AI & Business Growth Newsletter |
| Signup page | `https://mailchi.mp/7eede10a0e91/aib-newsletter-signup` |
| Tracked link | The signup page plus `?utm_source=<source>&utm_medium=<medium>&utm_campaign=ai-business-newsletter` |
| Button text (HTML pages and email signatures) | Subscribe to AI & Business Growth Newsletter |
| Standard line (plain text) | AI & Business Growth Newsletter: a short weekly note on what changed in AI and what it means for Australian organisations. Subscribe free: [tracked link] |

Tracking labels:

| Where | utm_source | utm_medium |
|---|---|---|
| Email signature, andrew.cooke@business-gps.com.au | `email-signature` | `email` |
| Email signature, andrew@growthandprofit.coach | `email-signature-gpc` | `email` |
| LinkedIn post, first comment | `linkedin` | `social` |
| LinkedIn profile (Featured, About) | `linkedin-profile` | `social` |
| LinkedIn article | `linkedin-article` | `social` |
| GPS-AI blog article | `blog` | `web` |

Where it goes:
- LinkedIn posts: the last line of the first comment, never the post body (`linkedin-content-optimizer`).
- LinkedIn articles and GPS-AI blog articles: one line after the booking call to action, which stays first (Section 5).
- Email signatures: the button, under the contact lines.
- Never in Accountants Daily or other outside publications, proposals or client documents (Andrew, 23 Nov 2026).

**Sending rule for the newsletter list** (Andrew, 23 Nov 2026). No more than 2 emails a week (Monday to Sunday) go to the segment "AI&B Newsletter readers" in GPS Mailing List v1; the Tuesday newsletter is one of them. Promotions for a single offer (for example ADM) go only to contacts who have clicked content about that offer. Any skill that plans or builds a send to this list checks the week's count first and moves a send that would be the third.

## Skill record
- Version: 2.21 (22 December 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.3 (website skills set, Stage 4 loose ends); v1.5 for 2.13
- Full history: Notion > Skills Register > gps-ai-contact-and-cta-standards
- Recent changes (last 3):
  - 2.21 (22 Dec 2026): Discovery Session length is 20 minutes, matching Calendly; tracked links registered for the Discovery Session in blog articles, LinkedIn articles and LinkedIn posts (slug `discovery-session`); outside publications carry none (Andrew, 22 Dec 2026, from marketing reviewer calibration round 1)
  - 2.20 (18 Dec 2026): Section 1 adds a fifth booking event, the 15-minute AI Agent Readiness Check (`https://calendly.com/growth-and-profit/ai-agent-readiness-check`), for content about AI agents that act on a computer (first used for the article "AI just took the mouse"), as an approved exception to the Discovery Session default, with its wording, length, invitee questions, brand-check treatment, the slug `ai-agent-readiness-check` and a new `qr` source label for QR codes (Andrew, 18 Dec 2026)
  - 2.19 (17 Dec 2026): Section 1 adds a fourth booking event, the 15-minute Scorecard Review (`https://calendly.com/growth-and-profit/scorecard-review`), for the Last Mile of AI Adoption campaign, as an approved campaign-only exception to the Discovery Session default, with its wording, length, brand-check treatment and the slugs `last-mile-scorecard`, `last-mile-hub` and `last-mile-sprint` (Andrew, 17 Dec 2026)
  - 2.18 (17 Dec 2026): Section 1 registers the slug `build-your-app-spreadsheet-sense-check` for the Build Your App: Spreadsheet Sense-Check in Claude page (apps.gps-ai.com.au/spreadsheet-sense-check/, goes live 2 Mar 2027), Getting the Most from AI event (Andrew, 17 Dec 2026)
  - 2.17 (15 Dec 2026): Section 1 registers the slug `build-your-app-compare-versions` for the Build Your App: Compare Versions in Claude page (apps.gps-ai.com.au/compare-versions/), Getting the Most from AI event (Andrew, 15 Dec 2026)
  - 2.16 (15 Dec 2026): Section 1 registers the slug `build-your-app-follow-ups` for the Build Your App: Follow-ups in Claude page (apps.gps-ai.com.au/follow-ups/), Getting the Most from AI event (Andrew, 15 Dec 2026)
  - 2.15 (14 Dec 2026): Section 1 registers a third booking event, the 15-minute Getting the Most from AI session (`https://calendly.com/growth-and-profit/getting-the-most-from-ai`), for GPS-AI Apps, with its wording, length, brand-check treatment and the slugs `apps-hub` and `build-your-app-meeting-prep` (Andrew, 14 Dec 2026)
  - 2.14 (8 Dec 2026): Section 1 adds a second booking event, the 15-minute AI Personal Strategy Call (`https://calendly.com/growth-and-profit/ai-personal-strategy-call`), for individuals talking about their own AI use (first used for Personal Soundings, P26-035, D101), with its wording, the one-event-per-piece rule, how brand QA K2, K3 and F2 treat it, and the `ai-soundings-personal` slug to fold into Reference 01 (Andrew, 8 Dec 2026)
  - 2.13 (27 Nov 2026): From name rule no longer names example files of older wording; gps-ai-lead-magnet-builder 2.10 and mailchimp-journey-builder 3.7 now carry or point to the From name (Andrew, 27 Nov 2026)
  - 2.12 (25 Nov 2026): five slugs registered for the AI & Business Growth Hub (P26-014) at go-live: `empathy-map-lens`, `ffwa-toolkit`, `growth-hub-membership`, `growth-hub-home`, `growth-hub-tools`, held in Section 1 until folded into Reference 01's register (Andrew, 25 Nov 2026)
  - 2.11 (23 Nov 2026): Section 6 renames the newsletter "AI & Business Growth Newsletter" in the name, intro and standard line (Andrew, 23 Nov 2026)
  - 2.10 (23 Nov 2026): Email From name added to Section 1 with a From name rule: "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)" on every Mailchimp email, also the audience default; it overrides older from names in other skills' reference files (Andrew, 23 Nov 2026)
  - 2.9 (23 Nov 2026): new Section 6, the newsletter subscribe standard (name, signup page, tracked link, button text, standard line, tracking labels per channel, where it goes and never in Accountants Daily or other publications) and the sending rule for the newsletter list (no more than 2 emails a week; single-offer promotions only to contacts who clicked that offer) (Andrew, 23 Nov 2026)
  - 2.8 (13 Nov 2026): copyright default rule rewritten as five points: the line exactly as written, nothing added to it (no comma, no "All rights reserved."), other footer items beside it; the year is the current year or the document's own date, worked out in code; applies to new documents and those built or reissued from 13 Nov 2026 (shipped documents, existing HLA files and brand QA's named series keep theirs); two deliberate differences (agent reply footers name only; HLA cover line and RTO wording); owner name (Andrew Cooke or the trust) open with Andrew's adviser (Andrew, 13 Nov 2026; Sweep 2)
  - 2.7 (12 Nov 2026): Section 2 table says where the Short form (email sign-offs, filled by mailchimp-journey-builder's script) and the Summary form (GPS-AI blog author block; event bios with room for it; a full email signature only when Andrew asks) go, matching mailchimp-journey-builder 3.3 and thought-leadership-writer 3.4; Section 5 names one exception to trust before the ask: on GPS-AI blog articles the booking call to action comes before the Summary bio (Andrew, 12 Nov 2026)
  - 2.6 (12 Nov 2026): Block D's signature block carries the Medium form after the title (credentials, then keynote list), by pointer, not copy (Andrew, 12 Nov 2026; matches the document style system's sign-off and brand QA F7); Section 2 says Block D carries no copies; Reference 04's credential-line comment corrected (9.2:1 on plain navy, 7.2:1 on the card; house rule .82 or more) and it names the design system's responsive block as the home of the blocks' print and touch rules; Reference 03's proposal block becomes a report and briefing block, not used in proposals (Andrew, 11 Nov 2026); Reference 01's UTM table row reads Word reports and briefings