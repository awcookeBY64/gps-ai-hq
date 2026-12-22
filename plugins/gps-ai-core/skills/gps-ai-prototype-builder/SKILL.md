---
name: "gps-ai-prototype-builder"
description: "Builds standalone GPS-AI pages that collect no contact details and sit outside a GPS-AI site: thank-you and confirmation pages (countdown, video, next-step calls to action) and interactive worksheets or print-to-PDF tools such as webinar notes capture or the AI Opportunity Map; also fixes existing pages of these kinds. Use when Andrew asks for a standalone thank-you page, confirmation page, worksheet, notes tool, opportunity map or printable interactive tool. Not for pages of a GPS-AI site (any named learning sprint, event, webinar or offer site), thank-you pages included (gps-ai-public-site-builder); any other page that captures an email, registers someone or talks to Mailchimp, including gates and diagnostics (netlify-diagnostic-app-builder); planning a webinar system or its reminders (gps-ai-webinar-production-line); lead magnet funnels (gps-ai-lead-magnet-builder); or apps with sign-in or stored data (gps-ai-app-prd-builder)."
---

# GPS-AI Prototype Builder

Builds small standalone pages that collect nobody's details: thank-you and confirmation pages, and interactive worksheets that people fill in on screen and print or save as PDF. Anything that captures an email or touches Mailchimp is built by `netlify-diagnostic-app-builder`, the one skill with a tested capture template for pages outside a GPS-AI site. Keeping capture code in one place is what stops silent failures (contacts never tagged, Journeys never firing).

A page of a GPS-AI site (any named learning sprint, event, webinar or offer site), including its thank-you and confirmation pages, is built by `gps-ai-public-site-builder` from the site's facts file, not here; a page inside its member hub is built by `gps-ai-member-hub-builder`.

Deliver what was asked, at the intended scope. If a better approach exists, say so in a line, then carry on as asked. Stop and report when done.

## Modes

Say which mode you are in before acting.

| Mode | Andrew asks for... | Output |
|---|---|---|
| T | A standalone thank-you or confirmation page (including the post-registration page a webinar plan specifies, when the webinar has no GPS-AI site) | `thank-you.html` (or named page) |
| I | A worksheet, notes tool, opportunity map or other print-to-PDF tool | Standalone `index.html` with print styles; no Netlify function |
| R | A fix to an existing page or tool of these kinds | Findings, then fixed files once Andrew approves |

If the request involves a form that sends someone's details anywhere, or a page of a GPS-AI site, stop and route it (`references/01-intake-playbook.md` has the routing check; where it differs from this file, this file wins).

## Step 1 - Read, then ask

Read every uploaded file in full before asking anything; for a slide deck with speaker notes, read both together. Then ask only what the files don't answer, one question at a time (`references/01-intake-playbook.md`).

Before building, confirm scope in a short block: mode, page names, audience, primary call to action, countdown date and time zone (AWST unless told otherwise), whether it prints, where it will be hosted, and the `gps-ai-gauntlet` checks with their time estimate. Wait for approval. Small corrections ("change the date") don't need a new block.

## Step 2 - Build

- **Brand and page shell** from `gps-ai-html-design-system`: the `:root` tokens, Barlow, the analytics head block, the responsive block and its components. Don't restate brand values from memory.
- **Contact details, bios, the email chooser and call-to-action wording** from `gps-ai-contact-and-cta-standards`, with no phone number unless Andrew asks. Common destinations: the AI Opportunity Finder (`gps-ai.com.au/opportunity-finder`) and the discovery session link from the contact skill.
- **Taglines and philosophy lines** are quoted exactly as `gps-ai-brand-qa` lists them, or left out.
- **Print and countdown patterns** from `references/02-print-and-page-patterns.md`.

**Thank-you page sections** (Mode T), in order:
1. Confirmation heading, with the event date, time and time zone in bold if there is an event.
2. A countdown that ends gracefully.
3. "While you wait": three preparation suggestions.
4. A 16:9 video embed or placeholder.
5. The primary call to action.
6. Google and Outlook calendar links, where relevant.
7. A secondary call to action.

**Interactive tools** (Mode I):
- Each printed page is its own container.
- Inputs stay white in print.
- Interactive controls are hidden in print.
- Any saved state uses localStorage in the standalone page only.

## Step 3 - Check and deliver

1. Run the checklist in `references/03-qa-and-failure-modes.md` and fix every fail.
2. Open the page at desktop and 375px widths and look at it, including a print preview for tools.
3. Run `gps-ai-brand-qa` Mode 1.
4. Run `gps-ai-gauntlet` (a light run for a small fix in Mode R once Andrew approves the fix), unless Andrew says "no gauntlet" or this page is already inside a Gauntlet run. Mode R's first findings report stays as it is.
5. Send the files with `SendUserFile`, with one line on what each is. If Andrew wants a page on Netlify, give him one step at a time to drag the folder onto the Deploys page (`founder-guided-golive`).

## Hand-offs

| Need | Skill |
|---|---|
| Any page of a GPS-AI site, including its registration and thank-you pages | `gps-ai-public-site-builder` |
| Any other page with a capture form, gate, diagnostic or Mailchimp call | `netlify-diagnostic-app-builder` |
| The webinar system: registration, reminders, attendance, follow-up | `gps-ai-webinar-production-line` |
| A lead magnet funnel | `gps-ai-lead-magnet-builder` |
| Journeys and email sequences | `mailchimp-journey-builder` |
| Conversion copy or a page audit without a build | `gps-ai-landing-page-copy-specialist` or `landing-page-funnel-expert` |
| Tokens, components, analytics | `gps-ai-html-design-system` |
| Contact details and call-to-action wording | `gps-ai-contact-and-cta-standards` |
| Brand check before delivery | `gps-ai-brand-qa` |
| Independent review before delivery | `gps-ai-gauntlet` |
| An app with sign-in, payments or stored data | `gps-ai-app-prd-builder` |
| Reading a PPTX or PDF | `pptx`, `pdf-reading` |

## Skill record
- Version: 2.2 (5 November 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > gps-ai-prototype-builder
- Recent changes (last 3):
  - 2.2 (5 Nov 2026): not for pages of a GPS-AI site (gps-ai-public-site-builder), including their thank-you pages; "webinar registration" dropped from the capture pointer; this file wins over the intake playbook's routing
  - 2.1 (18 Oct 2026): gps-ai-gauntlet runs before delivery; its checks join the scope block
  - 2.0 (8 Oct 2026): narrowed to standalone thank-you pages and printable tools with no capture form; webinar, landing page, lead magnet, diagnostic and full-funnel modes retired (webinars to gps-ai-webinar-production-line, capture code to netlify-diagnostic-app-builder); Mailchimp, Netlify and webinar references removed; wrong fonts (DM Sans), deck colours, tagline and 80/20 wording, hard-coded audience ID, phone number and expired webinar dates removed; brand and contact values point to their owning skills. 325 to about 90 lines