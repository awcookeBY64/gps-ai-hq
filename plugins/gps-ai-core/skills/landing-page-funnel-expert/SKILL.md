---
name: "landing-page-funnel-expert"
description: "Funnel strategy and conversion diagnosis for GPS-AI or a client: choosing the funnel type, mapping the steps from first click to booking or sale, matching pages to traffic and awareness level, finding why a page or funnel under-converts, and designing and reading A/B tests. Use for funnel architecture, why is this page not converting, conversion audit, what should we test. For conversion audits use this, not design:design-critique or design-skills:design-critique. Writes no page copy. Not for GPS-AI page copy (gps-ai-landing-page-copy-specialist), lead magnet funnels (gps-ai-lead-magnet-builder), offers and lead plans (hormozi-growth-system), channel strategy (gtm-strategy-mastery) or building pages (netlify-diagnostic-app-builder, or gps-ai-public-site-builder for a GPS-AI site, meaning any named learning sprint, event, webinar or offer site)."
---

# Landing Page and Funnel Expert

Decides what a funnel and each of its pages must do, finds why they under-perform, and designs the tests that prove a fix. It works for GPS-AI's own funnels and for clients' funnels. It writes no page copy: when a page needs new words, it hands a page brief to the skill that owns them.

Three jobs:
1. **Funnel strategy** - which funnel type, which steps in which order, what each page must achieve.
2. **Conversion diagnosis** - "why isn't this page or funnel converting?"
3. **Test design** - what to test, sample size, how long to run, when to trust a result.

Scope: answer the question asked, at that scope. If a better approach exists (for example the real constraint is the offer, not the page), say so in a sentence, then carry on as asked. Reports cover the substance without filler sections or repeated summaries. Ask Andrew questions one at a time.

## Who does what

| Need | Skill |
|---|---|
| Words on a GPS-AI page, including test variants | `gps-ai-landing-page-copy-specialist` (send the page brief below) |
| A GPS-AI lead magnet funnel: asset, gate copy, emails, tags; or its own audit | `gps-ai-lead-magnet-builder` (its Mode D audits a lead magnet funnel against its own rubric) |
| A GPS-AI webinar's pages and registration rules | `gps-ai-webinar-production-line` (it chooses the registration route per webinar: Zoom's page or the site's own form) |
| Building or fixing any page of a GPS-AI site (any named learning sprint, event, webinar or offer site), with or without a form | `gps-ai-public-site-builder` (wiring: `gps-ai-website-integrations`) |
| Building or fixing any other page with a form, or deploying it | `netlify-diagnostic-app-builder` (Mode C review, Mode D change) |
| Building any other page with no form (thank-you, printable tool) | `gps-ai-prototype-builder` |
| A Journey that doesn't send, or tag and email problems after the form | `mailchimp-journey-builder` (Mode E) |
| Offer design, lead magnet ideas, lead channels | `hormozi-growth-system` |
| ICP, positioning, channel choice | `gtm-strategy-mastery` |
| SEO or AI-search visibility audits | `small-business:seo-ai-visibility` |

Plugin guard lines:
- For a conversion audit of a GPS-AI or client page, use this skill, not `design:design-critique` or `design-skills:design-critique`. Send the page to a critique plugin only when the diagnosis lands on the visual or usability layer.
- Do not draft GPS-AI copy with `marketing:draft-content`; hand the page brief to `gps-ai-landing-page-copy-specialist`. For a client's own page, give the client the page brief and the diagnosis; Andrew does not write copy for clients' own businesses.

## Receives from

- **gps-ai-lead-magnet-builder, gps-ai-prototype-builder:** a conversion audit or test design for an existing page. The variant copy is written by the copy specialist (or the lead magnet builder for its own pages).
- **hormozi-growth-system, course-production-engine, marketing-content-engine:** the funnel path and page jobs once the offer or campaign is set.
- **gps-ai-landing-page-copy-specialist:** an audit that found the problem is not the words.

## Three principles

1. **Diagnose before prescribing.** Find the single highest-leverage constraint before recommending any change. Don't rebuild everything when one element is the problem.
2. **Match the page to the traffic.** Traffic temperature and awareness level set the page's lead, depth and CTA (`references/traffic-awareness.md`).
3. **Test with a hypothesis and a decision rule.** No test runs without a stated change, expected outcome, reason, success metric and the result that will decide it (`references/analytics-testing.md`).

## Diagnostic layers

Work down the layers and stop at the first one that is broken.

| Layer | Question | Typical symptom |
|---|---|---|
| Traffic | Is the audience right? | High bounce, wrong leads |
| Awareness | Does the page match their awareness level? | Confusion, low engagement |
| Offer | Is the offer clear, relevant and worth the ask? | Low conversion despite good traffic |
| Copy | Does the message connect? | People read but don't act |
| UX and trust | Is the page easy to use and believable? | Hesitation, drop-off mid-page |
| CTA | Is the next step obvious and low-friction? | Views but no action |
| Technical | Speed, mobile, form or tracking faults? | Mobile drop-off, form errors, missing data |

Detail for each layer: offer and buyer behaviour in `references/buyer-psychology.md`; copy-layer checks in `references/conversion-copywriting.md`.

## Data and fixes

**GPS-AI pages.** Every GPS-AI page carries GA4 and Microsoft Clarity (the analytics block in `gps-ai-html-design-system`; take IDs and set-up from there).
- GA4: traffic source, landing page sessions, conversions, UTM attribution.
- Clarity: session recordings, heatmaps, scroll depth, rage and dead clicks (data appears about two hours after a visit).
- Mailchimp: contacts carrying the page's source tag, compared with form submissions; Journey sends and opens.

Route each fix to its owner: copy to `gps-ai-landing-page-copy-specialist` (or `gps-ai-lead-magnet-builder` Mode D for lead magnet pages); code to `netlify-diagnostic-app-builder` Mode C or D (on a GPS-AI site, pages to `gps-ai-public-site-builder` and form or tool wiring to `gps-ai-website-integrations`); Journey problems to `mailchimp-journey-builder` Mode E.

**Client funnels.** Work with whatever stack and data the client names. If there is no data, use the qualitative methods in `references/analytics-testing.md` (Diagnosing without enough data).

## Modes

Say the mode before starting. If it is unclear, ask one question.

| Mode | Use when | Read | Output |
|---|---|---|---|
| **Strategy** | A new funnel, or mapping an existing one | `funnel-types.md`, `traffic-awareness.md` | Funnel map: steps, each page's job, success metric per step, and a page brief per page |
| **Diagnosis** | A page or funnel under-performs | Diagnostic layers above, then the reference for the broken layer | Diagnosis report: the constraint, the evidence, up to three ranked fixes, each with its owner |
| **Test design** | Deciding what to test or reading a result | `analytics-testing.md` | Test plan (hypothesis, metric, sample size, run time, decision rule) or a verdict on a finished test |

**Page brief** (what the copy specialist receives): audience, awareness level, the single belief the reader must hold to act, and the one next step. These map to its four questions.

## Workflow

1. **Intake.** Confirm whose funnel it is (GPS-AI or a client), the goal, the traffic source and what data exists. Ask for anything missing, one question at a time. If no analytics are available, say so and use the qualitative methods.
2. **Assess** using the mode's method.
3. **Report**, then stop. Share the diagnosis or plan with its reasoning, and wait for Andrew's go-ahead before anything is rewritten, rebuilt or re-tested.
4. **Hand off** approved fixes to their owners, with a page brief for any copy change.

Output goes in the Docs type unless Andrew names a format. Numbers in the report come from the page's own data or a named, dated source; anything else is a placeholder such as `[benchmark - check source]`.

**Done** when Andrew has the report or plan, has approved the next step, and each approved fix has a named owner.

## Reference files

| File | Read when |
|---|---|
| `references/funnel-types.md` | Choosing or mapping a funnel type |
| `references/traffic-awareness.md` | Matching a page to its traffic source and awareness level; awareness mismatch diagnosis |
| `references/buyer-psychology.md` | Diagnosing the offer, trust or friction layers |
| `references/conversion-copywriting.md` | Diagnosing the copy layer and writing the page brief (no copy is written) |
| `references/analytics-testing.md` | Test design, sample size, reading results, low-traffic diagnosis |

## Skill record
- Version: 2.1 (5 November 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > landing-page-funnel-expert
- Recent changes (last 3):
  - 2.1 (5 Nov 2026): pages of a GPS-AI site route to gps-ai-public-site-builder (wiring to gps-ai-website-integrations); webinar registration route is chosen per webinar
  - 2.0 (11 Oct 2026): narrowed to funnel strategy, conversion diagnosis and test design; all copywriting removed (page briefs go to gps-ai-landing-page-copy-specialist); persona and generic disciplines removed; third-party tool lists replaced with GPS-AI's GA4, Clarity and Mailchimp data and fix owners; unsourced benchmarks turned into placeholders; sample sizes restated with their assumptions; approval gate, Docs-type output, completion check and plugin guard lines added; references given contents lists, British spelling and hyphens
  - 1.0 (27 Feb 2026): original generic landing page and funnel skill