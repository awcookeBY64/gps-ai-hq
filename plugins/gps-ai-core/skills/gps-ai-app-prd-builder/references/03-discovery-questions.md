# 03 - Discovery: the hybrid method and question bank

## 1. Method

1. **Extract first.** From the brain dump, existing materials and current state, tick off every
   topic below that is already answered. Play back the important ones as assumptions ("You said
   it's for board members, so I've assumed logins are needed").
2. **Ask only about the gaps, one question per message**, in the order below (earlier answers
   change later questions). Use the question tool where available: recommended option first,
   labelled "(Recommended)", each option's consequence in a few words.
3. **Every question carries:** why it matters (one line, analogy if technical), the options, the
   recommendation and why, and what happens if Andrew picks differently.
4. **Stay within the budget** (Tier 1 ~5-7, Tier 2 ~9-15, Tier 3 ~15-25). Low-stakes gaps are
   filled with logged defaults instead of questions. If the budget runs out with high-stakes
   gaps left, say so and ask whether to continue.
5. **Log each answer** in the decision log straight away.

## 2. Question bank (by topic, in asking order)

Tier markers show the lowest tier at which a topic is normally asked.

**A. Purpose and success (all tiers)**
- What problem does this solve, and for whom? What would make you say "that worked" in three
  months? (Push for something observable: sign-ups per month, hours saved, discovery calls booked.)

**A2. Build or buy (Tier 2+ new builds, every client-owned app)**
- Does something the owner already has, or an off-the-shelf product, already do this? Compare two
  or three options (existing system, off-the-shelf product, custom build) and recommend one.

**B. Users and access (T1 light, T2+, T3 full)**
- Who uses it? Do they need to log in? Are there different kinds of user (e.g. client admin vs
  staff)? Who must *not* see what?

**C. Core journey (all tiers)**
- Walk through what a user does from arriving to leaving. What do they get at the end (a score,
  a report, a booking, a download)?

**D. Data (T2+)**
- What information is collected? Is any of it sensitive (health, financial, employment, about
  children)? Where should it live (Australia preferred where practical)? How long is it kept?
  Who can see it?

**E. Integrations (T2+)**
- Email (Mailchimp tags and journeys), bookings (Calendly), meetings (Zoom), payments, the
  client's own systems.

**F. Money (T2+ when relevant)**
- Is anything paid for? One-off or subscription? Which payment providers? Who receives the money
  (GPS-AI or the client)? GST handling?

**G. AI inside the app (any tier when AI is used)**
- What does the AI do? What data is sent to it? Who checks its output before anyone relies on
  it? What should happen when it's wrong or unavailable? Acceptable cost per use?

**H. Ownership (when a client may own it)**
- Will the client own and run it? Their existing systems (Microsoft 365, HubSpot, etc.)? Who
  hosts it, who holds the accounts, who fixes it later, and is there a support arrangement?

**I. Look and feel (all tiers, often defaulted)**
- GPS-AI design system or the client's branding? Any must-have wording or calls to action?
  (Default: `gps-ai-html-design-system` and `gps-ai-contact-and-cta-standards` for GPS-AI apps.)

**J. Scope edges (all tiers)**
- What should this version deliberately *not* do? (Offer three likely candidates and recommend.)

**K. Timing and constraints (T2+)**
- Any deadline (an event, a launch)? A monthly running-cost ceiling?

## 3. Good defaults (log, don't ask, unless Andrew raises them)

- Works well in a phone's browser; no native app.
- WCAG 2.2 AA accessibility baseline.
- GPS-AI branding and standard contact details for GPS-AI apps.
- Netlify hosting for static sites and small functions; Supabase for logins and databases.
- Australian data location where the provider offers it (e.g. Supabase Sydney region).
- Tags and merge fields namespaced with the app code (per `mailchimp-journey-builder`).

## 4. Example of a well-formed question

> **Question 4 of about 12 - Where should the diagnostic results be stored?**
> Why it matters: once someone's answers are saved, privacy law applies to how you look after
> them, a bit like taking on someone's spare key.
> 1. **Mailchimp only (Recommended).** Scores go on the contact record as tags and fields. No
>    extra system to run. You can't easily analyse answers across everyone later.
> 2. **Mailchimp plus a Supabase table.** Full answers kept for analysis. Adds a database to look
>    after and a bigger privacy duty.
> 3. **Nothing stored.** The person sees their result and it's gone. Simplest and safest, but no
>    follow-up email with their result.
