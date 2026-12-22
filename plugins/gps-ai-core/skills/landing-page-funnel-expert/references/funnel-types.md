# Funnel types

## Contents
- How to select a funnel
- About the numbers in this file
- 1. Lead magnet funnel
- 2. VSL (video sales letter) funnel
- 3. Quiz or assessment funnel
- 4. Webinar funnel
- 5. Application or booking funnel
- 6. Low-ticket funnel
- 7. Book funnel
- 8. E-commerce product funnel
- 9. Nurture and reactivation sequences
- Funnel selection quick reference

---

## How to select a funnel

The funnel type sets the page sequence, how much each page must explain, and what to measure. Choosing the wrong type for the business goal is a common and costly strategic error.

Selection questions:
- What is the price point and how complex is the sale?
- How warm is the traffic, and how much trust does the offer need?
- What is the business model: one-off, subscription, service or e-commerce?
- What must the buyer believe before acting?

For GPS-AI's own funnels, the owners are fixed: lead magnet funnels belong to `gps-ai-lead-magnet-builder`, webinars to `gps-ai-webinar-production-line`, diagnostic apps and capture forms to `netlify-diagnostic-app-builder`. This file helps decide the type and the page jobs; those skills build them.

## About the numbers in this file

The conversion figures in earlier versions of this file had no source and have been replaced with placeholders. Before quoting any benchmark, compare the page with its own history first. If an external benchmark is needed, name the source and date it, or leave `[benchmark - check source]`.

---

## 1. Lead magnet funnel

**Purpose:** grow an email list by exchanging a useful free resource for contact details.
**Structure:** traffic, opt-in page, thank-you page, email nurture sequence.
**Best for:** building an audience before selling; warming cold traffic; complex or high-value offers that need several touchpoints.
**Benchmark:** opt-in rate `[benchmark - check source]`; compare cold and warm traffic separately.

What makes it work:
- The resource solves a specific, urgent problem rather than a generic one.
- The opt-in page states the specific outcome the resource delivers.
- The thank-you page delivers immediately and sets up the next step.
- The email sequence keeps building trust before the paid offer.

Common mistakes: generic resources that could belong to any business; too many form fields; no follow-up after the download.

---

## 2. VSL (video sales letter) funnel

**Purpose:** sell a product or programme with a long video that does the selling.
**Structure:** traffic, video page (video plus CTA), order or application page, thank-you or upsell.
**Best for:** mid to high-value offers; cold traffic that needs significant education; audiences who trust video more than text.
**Benchmark:** `[benchmark - check source]`.

What makes it work:
- The opening minute earns the rest of the watch.
- A story structure: pain, agitation, solution, proof, offer, CTA.
- Text below the video supports it with proof, FAQ and a repeated CTA.
- Keep standard video controls and captions so every visitor can use the page.

Common mistakes: opening with a company introduction instead of the viewer's pain; a good video with an unclear offer; a CTA only at the end, losing viewers who are ready earlier.

---

## 3. Quiz or assessment funnel

**Purpose:** segment and qualify prospects through a short, personalised assessment.
**Structure:** traffic, entry page, a short set of questions, personalised results, opt-in or offer.
**Best for:** varied audiences that need segmenting; services where the right answer depends on the situation. GPS-AI's diagnostic apps are this type.
**Benchmark:** completion and opt-in after results `[benchmark - check source]`; read completion by question in the page's own data.

What makes it work:
- The first question creates immediate relevance.
- Questions feel diagnostic, not like a survey: the person believes the answers shape the result.
- Results feel personalised; generic results destroy trust.
- Follow-up is tailored to the result band.

Common mistakes: too many questions (watch where completions drop); results that don't differ by answer path; no follow-up tailored to the segment.

---

## 4. Webinar funnel

**Purpose:** teach and build authority with a group, then make an offer.
**Structure:** traffic, registration page, confirmation and reminders, live session or recording, offer or replay.
**Best for:** professional services, consulting and training programmes; audiences that need trust and education before buying.
**Benchmark:** registration, attendance and conversion `[benchmark - check source]`.

GPS-AI webinars: `gps-ai-webinar-production-line` owns the design. Zoom owns registration; the page persuades and links to Zoom, and its only Mailchimp form is the "send me the recording" capture.

What makes it work:
- The registration page sells the session as worth attending, not as a pitch.
- A reminder sequence: confirmation, the day before, an hour before, starting now.
- Genuine teaching before any offer.
- A replay for people who couldn't attend.

Common mistakes: a registration page that undersells the content; no reminders; pitching before trust is built; no replay.

---

## 5. Application or booking funnel

**Purpose:** generate qualified consultations, discovery calls or applications.
**Structure:** page, short application or booking step, thank-you with next steps, confirmation, call.
**Best for:** consulting, coaching, advisory and professional services that need a conversation before purchase. GPS-AI's Discovery Session booking is this type.
**Benchmark:** page to submission and submission to call `[benchmark - check source]`.

What makes it work:
- A few targeted questions improve call quality.
- The page makes the prospect want to be accepted, not feel they're asking a favour.
- The thank-you page says what happens next, when, and what to prepare.
- A confirmation with the calendar link and a reminder before the call.

Common mistakes: a long application; a page that sounds desperate rather than selective; no follow-up on incomplete applications; no warm-up before the call.

---

## 6. Low-ticket funnel

**Purpose:** turn cold traffic into buyers at low financial risk, then offer the next step up.
**Structure:** traffic, sales page, checkout (with an optional add-on), thank-you or upsell page, email sequence to the main offer.
**Best for:** templates, toolkits, short courses and workshop seats at a low price.
**Benchmark:** `[benchmark - check source]`.

What makes it work: high perceived value at a low price; an add-on at checkout; a logical next step straight after purchase; fast onboarding so early wins lead to the next purchase.

Common mistakes: a low-quality product that damages trust; no upsell path; treating low-ticket buyers as low priority when they are the most qualified prospects.

---

## 7. Book funnel

**Purpose:** use a book as a credibility and list-building asset, often offered at or near cost.
**Structure:** traffic, book offer page, checkout, upsell page, email sequence.
**Best for:** experts and consultants with a book; long sales cycles where the book builds credibility.
**Benchmark:** `[benchmark - check source]`.

What makes it work: the book is genuinely useful, not a disguised pitch; removing the price objection reduces friction; the upsell comes straight after purchase.

---

## 8. E-commerce product funnel

**Purpose:** turn product page visitors into buyers and raise average order value.
**Structure:** traffic, product page, cart, checkout, post-purchase offer, retention emails.
**Best for:** physical products, digital downloads, subscriptions and software.
**Benchmark:** product page conversion and cart recovery `[benchmark - check source]`.

What makes it work: clear product imagery; social proof near the buy button; only genuine scarcity; an abandoned-cart sequence; post-purchase emails focused on onboarding.

---

## 9. Nurture and reactivation sequences

Not a funnel type, but an extension of every funnel above. For GPS-AI, sequences are written by the skill that owns the funnel and built by `mailchimp-journey-builder`.

**Nurture:** several value emails, then a soft offer, a direct offer and a follow-up.
**Reactivation:** a re-engagement email, a reason to return, an offer, a last chance.

What makes it work: each nurture email is useful on its own; reactivation acknowledges the gap; different sequences for different sources and segments.

---

## Funnel selection quick reference

Price bands are indicative rules of thumb (unsourced) and depend on the market; use them to start the conversation, not to decide it.

| Offer | Traffic temperature | Usual funnel |
|---|---|---|
| Free resource | Cold | Lead magnet |
| Low price | Cold | Low-ticket |
| Mid price | Cold to warm | VSL or webinar |
| Higher price | Warm | Webinar or application |
| High-value service | Warm to hot | Application or booking |
| Varies by situation | Cold, varied audience | Quiz or assessment, then segment and offer |
| Book or authority asset | Cold | Book funnel |
