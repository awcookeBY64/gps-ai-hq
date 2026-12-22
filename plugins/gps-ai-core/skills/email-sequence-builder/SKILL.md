---
name: "email-sequence-builder"
description: "Writes GPS-AI Mailchimp email sequences that are not lead magnet funnels: post-meeting follow-up, client onboarding, workshop or event follow-up, content-led series, welcome sequences for new subscribers, list-wide re-engagement of dormant subscribers, and tiered nurture after a diagnostic when Andrew asks for it. Produces the emails, send timings, subject lines and a build brief, then hands the build to mailchimp-journey-builder. Use for GPS-AI sequences, rather than generic marketing:email-sequence. Not for webinar reminders, follow-up or no-show sequences (use gps-ai-webinar-production-line), a lead magnet's own funnel or its 4-email nurture (use gps-ai-lead-magnet-builder), building the Journey (use mailchimp-journey-builder), one-off newsletters or announcement emails (use thought-leadership-writer), proposals (use proposal-generator) or ActiveCampaign, which GPS-AI does not use."
---

# Email Sequence Builder (Mailchimp)

Writes the emails for a GPS-AI sequence in Andrew's voice, with tier-aware pacing where it helps, and gives `mailchimp-journey-builder` a build brief it can act on. GPS-AI uses Mailchimp only (confirmed August 2026).

## Who owns what

| Request | Owner |
|---|---|
| A lead magnet's funnel and its 4-email nurture | `gps-ai-lead-magnet-builder` |
| Welcome sequence for new subscribers (not tied to a lead magnet), list-wide re-engagement of dormant subscribers, post-meeting follow-up, client onboarding, workshop or event follow-up copy, content-led series, tiered post-diagnostic nurture only when Andrew asks for a longer, tier-specific one than the lead magnet's own 4-email sequence | this skill |
| Building, cloning, testing or fixing the Journey in Mailchimp | `mailchimp-journey-builder` |
| A webinar's reminders, follow-up and no-show sequences, and its attendance system | `gps-ai-webinar-production-line` (it hands this skill any sequence beyond the webinar's own journeys: a welcome, a list-wide re-engagement of three emails at most, or a longer nurture) |
| A single newsletter edition or announcement email | `thought-leadership-writer` |

## Step 1 - Settle the parameters

First look for a Post-Meeting Action Pack from `meeting-intelligence` for this contact in the conversation or attachments (or ask Andrew if he has one). If there is one, take the parameters from it before asking anything else.

| Parameter | Source in the Action Pack |
|---|---|
| Sequence type | Agreed next step: no next meeting means nurture; "send me something" means a short nurture; next meeting booked means an education sequence bridging to it; engagement confirmed means onboarding; no next step means re-engagement of that prospect. A proposal request goes to `proposal-generator`, not here |
| Target tier | Opportunity score out of 35: under 20 (Re-qualify or Nurture) Emerging (for a Re-qualify score under 12, use the short 5-email sequence only), 20-27 (Live) Developing, 28-35 (Priority) Advanced |
| Topic focus | The dominant problem theme in the Intelligence Harvest |
| Urgency | Urgency score: 1-2 slow, 3 standard, 4-5 accelerated |
| Conversion goal | Recommended next action in the pack |
| Client language | Their direct quotes. Use them word for word in the problem-awareness email and the objection email: a prospect who said "we're completely exposed if we don't move in the next six months" should see that framing back in their own words. This is the most valuable input the skill can receive |

Without a pack, ask for what is missing, one question at a time:

| Parameter | Options | Default |
|---|---|---|
| Sequence type | Nurture, onboarding, education, welcome, re-engagement (of a prospect, or list-wide for dormant subscribers), workshop or event follow-up | Nurture |
| Tier | Emerging, Developing, Advanced, or all (from a lead-magnet band tag: aligning = Emerging, proving = Developing, scaling = Advanced) | All |
| Topic focus | Governance, strategy, Role Intelligence, psychology, general | General |
| Length | Short (5 emails) or standard (7); a list-wide re-engagement sequence is 3 at most | Standard |
| Conversion goal | Discovery call, workshop, diagnostic, advisory retainer, education only | Discovery call |
| Urgency | Slow (5-day gaps), standard (3-day), accelerated (2-day) | Standard |

Sequence lengths are 5 or 7 emails so the structure stays odd-numbered, as brand QA requires. A list-wide re-engagement sequence is the exception: 3 emails at most (1 or 3, so it stays odd), because dormant subscribers tolerate less. Confirm the dormant threshold (60, 90 or 180 days) first, and trigger it on inactivity. A welcome sequence is 5 emails.

## Step 2 - Voice

Read `references/voice-guidelines.md` for email-specific voice. In short: first person from Andrew (except automated confirmations); authority without arrogance; psychology-aware; governance-first; outcomes before technology; 150-400 words an email; one call to action each, with a PS line for a secondary hook. House voice rules, banned words and exact signature phrases are owned by `gps-ai-brand-qa`. Contact details, the booking link and call-to-action wording come from `gps-ai-contact-and-cta-standards`.

## Step 3 - Tier strategy

When a sequence is tier-based, apply `references/tier-content-matrix.md`.

| Tier | Strategy | Tone | Pace |
|---|---|---|---|
| Emerging | Foundations, awareness, governance basics | Educational, reassuring | Slow (5-day gaps) |
| Developing | Implementation guidance, use-case prioritisation, change management | Practical, actionable | Standard (3-day gaps) |
| Advanced | Optimisation, scaling, advanced governance | Strategic, peer-level | Accelerated (2-day gaps) |

Tiers come from the lead-magnet diagnostic's result as tagged in Mailchimp (see `mailchimp-journey-builder`; these results never go through `gps-ai-diagnostic-analyser`) or the Action Pack's opportunity score. If neither is available, write for all tiers and say so.

## Step 4 - Architecture

Standard 7-email structure; the 5-email short form keeps emails 1, 2, 3, 4 and 7.

| # | Purpose | Focus | Call to action |
|---|---|---|---|
| 1 | Welcome and position | Acknowledge what brought them here; introduce GPS-AI | Soft (engage) |
| 2 | Problem awareness | The pain and its business impact, in their words | Content |
| 3 | Framework | C.L.A.R.I.T.Y. or the relevant GPS-AI framework, with governance as an enabler | Content |
| 4 | Social proof | A case study or evidence, with the client's permission | Content |
| 5 | Deep value | A substantive insight or a reveal of the method | Reply |
| 6 | Objection handling | The common concerns, answered | Reply |
| 7 | The invitation | A direct offer and a clear next step | Hard (book a call) |

Onboarding, event follow-up and content-led series use the shapes in "Quick starts" below instead.

## Step 5 - Write each email

```
Email [#]: [Name]
Subject: [under 50 characters]    A/B variant: [alternative]    Preview text: [40-90 characters]
Send timing: Day [X] (after [trigger or previous email])    Conditions: [if any]

[Body, 150-400 words]

[Signature]

Call to action: [one action and its destination]    PS: [optional]
```

Subject lines: two variants that use genuinely different patterns, plus one preview text that works with both (`gps-ai-lead-magnet-builder` reference 02, Frameworks 4 and 5). Each email must stand alone, since the reader may have missed the last one. Merge fields use Mailchimp syntax, for example `*|FNAME|*`.

## Step 6 - Mailchimp build brief

Instead of an ActiveCampaign export, give `mailchimp-journey-builder` a plain brief it can build from:

```
Journey name: GPS-AI [Type] - [Tier or audience]
Trigger: [tag or event; use the tag conventions in mailchimp-journey-builder, and confirm any new tag with Andrew]
Emails: [number, name, wait before it]
Tags to add as emails send: [if any]
Branching: [for example, anyone who opens two emails and clicks one is tagged warm]
Goal and exit: [what ends the Journey, and what tag it adds]
If the goal is not reached: [where the contact goes next]
Open items: [anything missing, such as an unconfirmed tag or a link that is not live yet]
```

Do not invent tag names; use those in `mailchimp-journey-builder` reference 06 or ask. Every GPS-AI contact receives the `ai-business-newsletter` tag, which that skill applies. Before setting send dates for anything that reaches the newsletter list, apply the sending rule in `gps-ai-contact-and-cta-standards` Section 6: no more than 2 emails a week (Monday to Sunday) to the list, and single-offer promotions only to contacts who have clicked content about that offer (Andrew, 23 Nov 2026).

## Step 7 - A/B plan

For each sequence, list the tests in priority order: the first email's subject line, the call-to-action position on the invitation, then send timing. Declare a winner only on enough opens or clicks (the thresholds in `marketing-content-engine` Mode 8).

## Output

Deliver a Claude Docs document by default (a Word file only when Andrew asks), with this order: sequence summary (type, tier, number of emails, duration, goal, metrics, exit conditions), the emails, the Mailchimp build brief, a branching map, the A/B plan, and the compliance checklist.

**Spam Act 2003 checklist (every email):** the sender is clearly identified, with the From name "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)" from `gps-ai-contact-and-cta-standards` Section 1 on every email (Andrew, 23 Nov 2026); a physical address and a working unsubscribe link are present (Mailchimp's default footer covers both, and if the footer is replaced with custom HTML it must include `*|LIST:ADDRESS|*` and `*|UNSUB|*`); subject lines are not misleading; the consent basis is recorded (express, or implied from a completed diagnostic or a client relationship). Before the sequence is loaded, ask Andrew to confirm the postal address and the ABN shown in the footer; never guess either. Mailchimp actions unsubscribes immediately, which meets the Spam Act's 5-business-day limit.

Then offer `gps-ai-brand-qa` Mode 5 (email sequence checks) before the sequence is loaded into Mailchimp. Its auto-fails include a wrong email address, vendor-speak, US English, a Spam Act gap and even-numbered email lists. Statistics go through `gps-ai-content-verifier`.

## Quick starts

| Sequence | Trigger | Emails | Goal | Span |
|---|---|---|---|---|
| Post-meeting nurture | Meeting recorded, no next step booked | 5 | Discovery call booked | 2-3 weeks |
| Post-diagnostic tiered nurture (on request) | Diagnostic completed, tier tag present | 7 | Discovery call booked | 4-6 weeks |
| Client onboarding | Engagement confirmed | 5 | Onboarding complete and first deliverable reviewed | 2 weeks |
| Workshop or event follow-up (webinars: `gps-ai-webinar-production-line`) | Attended or registered | 5 | Next step taken | 2 weeks |
| Content-led series (for example AI Myths Debunked) | Subscribed to the series | 5 | Engagement, then a discovery call | 5 weeks |

## Reference files

| File | Load when |
|---|---|
| `references/voice-guidelines.md` | Writing any email (email-specific voice) |
| `references/tier-content-matrix.md` | The sequence is tier-based |
| `references/email-templates.md` | You need a reusable email structure or pattern |
| `assets/examples/onboarding-sequence.md` | Seeing a full 5-email onboarding sequence |
| `assets/examples/post-diagnostic-nurture.md` | Seeing a full tiered nurture (an earlier 8-email example; new sequences use 5 or 7) |

## Hand-offs

**Receives from:** `meeting-intelligence` (Post-Meeting Action Pack), `ai-transformation-consulting` (voice and methodology), `thought-leadership-writer` (content to link to), `marketing-content-engine` (briefs), `conversion-moment-optimizer` (SMS course non-converters handed to email nurture, with the course's post-course email plan, for AI-Ready Australia the Day 8, 12 and 18 emails), `hormozi-growth-system` (offer, value-ladder or funnel-stage briefs that need an email nurture or stage automation).

**Sends to:** `mailchimp-journey-builder` (the build brief), `gps-ai-brand-qa` (before loading), `gps-ai-content-verifier` (statistics).

## Anti-patterns, with the fix

- Vendor-speak ("Leverage AI solutions"): write "Solve operational problems with AI".
- Technology first ("Deploy machine learning"): write the outcome, such as the manual rework removed.
- Overpromising ("Transform everything"): name a realistic, sourced range for targeted areas.
- Fear without a way forward ("You're falling behind"): pair the risk with a deliberate next step.
- Several calls to action: one clear action per email.
- Long emails (600+ words): 150-400.
- The same email for every tier: tier-specific messaging and pace.
- Pacing: do not rush Emerging contacts or slow Advanced ones.

## Skill record
- Version: 2.7 (19 December 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > email-sequence-builder
- Recent changes (last 3):
  - 2.7 (19 Dec 2026): Receives from adds conversion-moment-optimizer and hormozi-growth-system (portfolio review, two-way hand-offs)
  - 2.6 (23 Nov 2026): From name "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)" in the Spam Act check, read from gps-ai-contact-and-cta-standards; send dates follow the newsletter list sending rule (no more than 2 emails a week; single-offer promotions only to clickers) (Andrew, 23 Nov 2026)
  - 2.5 (5 Nov 2026): webinar reminders, follow-up and no-show sequences belong to gps-ai-webinar-production-line (new not-for line; owner table and quick start now say workshop or event follow-up)