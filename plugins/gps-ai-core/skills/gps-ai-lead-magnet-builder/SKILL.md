---
name: "gps-ai-lead-magnet-builder"
description: "Plans GPS-AI lead magnet funnels and writes their content and copy: the lead magnet (PDF guide, checklist, audit template, report or brief, or scored diagnostic), its landing page copy, the 4-email nurture sequence and the tag plan. Use for a new lead magnet or opt-in funnel, auditing or cloning one, or a PDF that needs a landing page. For GPS-AI lead magnets use this, not marketing:email-sequence, marketing:campaign-plan or marketing:draft-content. Not for GPS-AI page copy outside lead magnet funnels (gps-ai-landing-page-copy-specialist), funnel strategy or tests (landing-page-funnel-expert), page code or deploys (netlify-diagnostic-app-builder, or gps-ai-public-site-builder for a landing page on a GPS-AI site, meaning any named learning sprint, event, webinar or offer site), the Journey (mailchimp-journey-builder), diagnostic results (gps-ai-diagnostic-analyser), multi-format kits (gps-ai-toolkit-builder) or prompt-book content (gps-ai-long-form-publisher)."
---

# GPS-AI Lead Magnet Builder

Plans a lead magnet funnel from concept to approved content, then hands each build to its owner. This skill owns the concept, the instrument, the Word documents, the landing copy, the emails and the tag plan. `netlify-diagnostic-app-builder` builds and deploys every page, gate and app from this skill's briefs (a landing page that is a page of a GPS-AI site: `gps-ai-public-site-builder`); `mailchimp-journey-builder` builds the Journey. Keeping code in one place matters because earlier copies of the page template here were off-brand and untracked, and failed silently in production.

Deliver what was asked, at the intended scope. If a better approach exists, say so in a line, then carry on as asked. Stop and report when done.

## Working rules

1. **One question at a time.** Ask, wait, adapt. If an answer is vague, ask one follow-up rather than guess.
2. **Read before writing.** Read `references/00-toc.md` first, then the files it lists for the mode. Brand, voice and templates live in the references. Banned words: the list in `gps-ai-brand-qa` applies in full and is the one home; Reference 01's Rule 5 list adds lead magnet copy words on top, and where the two differ, brand QA's list wins.
3. **Complete output.** No stubs or "fill this in later". If something needed is missing, ask for it before writing.
4. **State the framework.** Name the Framework 1 pattern before writing a headline, so Andrew can correct the framing before copy is built around it.
5. **Contact details** come from `gps-ai-contact-and-cta-standards`. No phone number unless Andrew asks for it. The email From name is "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)" (that skill's Section 1; Andrew, 23 Nov 2026). References 06, 07 and 08 point to it or name it with its source.

## Modes

| Mode | Andrew asks to... | Output |
|---|---|---|
| A | Build a new funnel from scratch | Content brief, asset (Word doc where it applies), build brief, 4 emails, Journey hand-off, post-funnel path, deploy checklist |
| B | Just write the lead magnet content | Content brief (or Diagnostic Instrument Brief) |
| C | Wrap an existing PDF in a landing page | Gate Build Brief, Journey hand-off, deploy checklist |
| D | Audit or improve an existing funnel | Findings report, rewritten copy, list of code fixes for `netlify-diagnostic-app-builder` |
| E | Clone a funnel to a new topic | The full Mode A set, adapted |

State the mode before intake. If unclear, ask: "Are you starting from scratch, or do you already have some pieces?" Batch requests run one instance at a time ("build me three" is three Mode A runs). Mode C does not apply to diagnostic tools.

## Step 1 - Pre-intake gate

Ask separately, in order:
1. "Is this lead magnet idea meaningfully different from your existing GPS-AI content?" (inventory: Reference 07 Section I)
2. "Does it address a problem your audience is actively thinking about right now?"

If either answer is still unclear after two follow-ups, stop and say exactly what is needed before building.

## Step 2 - Intake (Modes A and B)

- **Q1** Type: PDF guide, checklist, audit template, report or brief, diagnostic tool, or something else.
  - If **diagnostic tool**, read Reference 09 in full, then ask D1 to D4 before Q2:
    - **D1** Word document, deployed app, or both? (Section E)
    - **D2** For an app, the gating tier: open, partial (recommended default) or full; if full, instant reveal or email-only? (Section F)
    - **D3** How many dimensions: 1, 3 or 5? Each adds 5 questions. (Section C)
    - **D4** Confirm the standard bands Aligning / Proving / Scaling, or flag a genuine exception now. (Section D)
- **Q2** The topic, and the problem it helps with, in one or two sentences.
- **Q3** The primary audience:
  - A: C-suite and boards
  - B: mid-market owners ($3M to $250M)
  - C: HR and L&D leaders
  - D: all three (one landing page; Emails 2 and 3 in A/B/C variants)
  - E: someone else
- **Q4** "After this, you will be able to ___."
- **Q5** Where the funnel leads after Email 4. If Andrew is unsure, suggest the best match from Reference 07 Section F.
- **Q6** Part of the AI Deskilling Series, or standalone?

**Mode C intake** first asks for the PDF's content brief or a summary, so the landing copy matches what is inside (if there is none, work from the outcome Andrew describes), then asks topic and audience, audience segment, destination and series (Q2, Q3, Q5, Q6 equivalents). **Mode E intake** asks for the source funnel, the new topic, and whether the audience, destination or series change.

## Step 3 - Confirm before building

Present this summary and wait for explicit approval. Re-present it with the changed field marked after any edit; after three revision cycles, restart intake.

```
HERE'S WHAT I'M BUILDING - CONFIRM BEFORE I START
Mode / Type / Topic / Audience / Outcome ("After this, you will be able to ___")
CTA leads to:   [destination, with URL if known]
Series:         [AI Deskilling Series / standalone]
Netlify site:   gps-ai-[topic-slug]-[type]   <- editable default
Source tag:     source-[topic-slug]          <- editable default
Diagnostic only: delivery format, gating tier, dimensions (names), band system
```

Site names use `gps-ai-[topic-slug]-[type]`, where type is `pdf`, `checklist`, `audit`, `report`, `brief` or `diagnostic` (Reference 07 Section G).

## Step 4 - Content

Write the **content brief**, in this order:
- Title (draft)
- Key insight: one sentence that can't easily be Googled
- 3 to 5 section headings, with 3 to 5 bullets each
- Headline (Framework 1, pattern named)
- 3 to 5 value bullets (Framework 2)
- CTA text (Framework 3)
- Social share title and description (Framework 6)
- Tone note and design note

Then ask: "Anything to change before I write the rest?"

- **Audit template:** replace the section outline with the real instrument (5 dimensions, each with its statement and 1, 3 and 5 anchors). Build the `.docx` per Reference 10, with `docx` and `gps-ai-document-style-system`, *before* any landing or email copy, so the funnel's promises match a finished instrument.
- **Diagnostic tool:** write the Diagnostic Instrument Brief instead (Reference 09 Section B). Every question passes Section C Rules 1 to 3, bands follow Section D, and the scoring is the average of the questions answered. Build the Word doc per Section G if D1 includes it. One instrument serves both formats, so they always score identically.

## Step 5 - Hand the build over

- **On a GPS-AI site (any named learning sprint, event, webinar or offer site):** a landing page that is a page of that site goes to `gps-ai-public-site-builder` with the same brief; the gate itself (capture form and download delivery) and any diagnostic app linked from the site are still built by `netlify-diagnostic-app-builder`, as the site template has no gate route.
- **Landing page or gate** (every type except diagnostic tools): write the Gate Build Brief (Reference 07 Section C1), which carries the page copy, page rules, asset URL and tags. Then say: "Load `netlify-diagnostic-app-builder` and hand it this brief (Mode F)."
- **Diagnostic app** (D1 includes an app): write the Diagnostic App Build Brief (Reference 09 Section H). Then say: "Load `netlify-diagnostic-app-builder` with this brief (Mode A single-concept, Mode B multi-concept)."
- **AI Deskilling Series:** take app codes, tags and prefixes from `netlify-diagnostic-app-builder` `references/07-series-identity-register.md`, so the series tags stay consistent.
- Never write `index.html`, `subscribe.js` or `netlify.toml` here.

## Step 6 - Emails and Journey hand-off

- Write the 4 emails from Reference 06, applying Frameworks 4 and 5, within its word counts, with the mandatory footer in every email.
  - Emails 1 to 3 give value only; Email 4 carries the offer.
  - Don't start an email body with "I" or "We".
  - For Segment D, write the A/B/C variants of Emails 2 and 3 side by side.
  - For diagnostics, match Email 1 to the gating tier (Reference 09 Section F).
- Then write the Journey hand-off (Reference 07 Section C2) for `mailchimp-journey-builder`: the email copy, trigger tag, tag set, merge fields and delays.
- Every contact gets `source-[slug]`, `lead-magnet-[type]`, `prospect` and, in time, `ai-business-newsletter`. Diagnostic tags and fields follow Reference 09 Section I.
- **Email order** (Andrew, 18 Dec 2026): the lead magnet's own series first, then the GPS-AI welcome, then the newsletter. So the form adds `welcome-hold`, not the newsletter tag; the series' last email is followed by swapping `welcome-hold` for `welcome-ready`, and the welcome adds `ai-business-newsletter` at its end. Plan the email count and dates with all three in view, and put this in the Journey hand-off (`mailchimp-journey-builder` rule 11, Reference 06 Section 3A).

## Step 7 - Close out

- **Post-funnel path:** Reference 07 Section D.
- **Deploy checklist:** Reference 08 Section C, with values filled in and the PDF URL checked per Reference 07 Section J. The diagnostic addendum applies where relevant. A Word-doc-only diagnostic has nothing to deploy, so it gets no deploy checklist: Email 1 delivers the document directly.
- **Checks:** run the funnel-side QA rubric in Reference 08 Section B on the briefs and emails, then `gps-ai-brand-qa` on the copy.
- **Framework kit pages** (from `gps-ai-framework-kit-builder`): once the page is live, update the kit's Kit Register row and the cross-kit page "Framework kits: elements and status", as that skill's "Keeping the records current" sets out.
- **Deliver:** every deliverable, clearly labelled, with one line on what each is for and which skill builds next.

**Mode D:**
1. Read the existing assets.
2. Check them against the Reference 08 rubric.
3. Report findings by severity (Critical, High, Medium, Low), each with its fix.
4. Rewrite the copy once Andrew approves.

Code problems go to `netlify-diagnostic-app-builder` Mode C as a list. Journey problems go to `mailchimp-journey-builder` Mode E.

## Copy rules

- Headlines name the outcome, never the format ("Free PDF Guide to X" fails).
- Bullets start with action verbs, not "You will learn" or "This covers".
- Copy is specific to this concept and Andrew's experience. No AI writing tells ("Furthermore", "In conclusion", "Leverage", "Drive", "Empower", "Synergy").
- Button text applies Framework 3, never "Submit" or "Sign up".
- Every subject line has its preview text.
- Diagnostics:
  - always an odd number of dimensions;
  - no auto-generated interpretation in the Word doc;
  - the Word doc and the app never diverge;
  - band names change only with an exception recorded at D4.

## Hand-offs

| Need | Skill |
|---|---|
| Build, check, deploy or fix any page, gate or diagnostic app | `netlify-diagnostic-app-builder` (a landing page that is a page of a GPS-AI site: `gps-ai-public-site-builder`) |
| Build, test or troubleshoot the Mailchimp Journey | `mailchimp-journey-builder` |
| Word documents (diagnostic or audit template) | `docx` with `gps-ai-document-style-system` |
| Conversion audit or A/B variants of an existing landing page | `landing-page-funnel-expert` |
| Article-length treatment of the content | `thought-leadership-writer` |
| Promotional LinkedIn posts | `linkedin-content-optimizer` |
| CLARITY or consulting methodology in the content | `ai-transformation-consulting` |
| Copy check before delivery | `gps-ai-brand-qa` |

Receives from: `gps-ai-toolkit-builder`, a finished kit to gate (treat it as Mode C, one gate for the kit). `gps-ai-framework-kit-builder`, a framework kit page built in lead magnet mode (treat it as Mode C, one set of emails per edition; the page itself is changed in that skill, not here). `hormozi-growth-system` OFFER mode, a lead magnet brief (problem, format, audience, call to action). Run the pre-intake gate first, then treat the brief as draft answers to Q1, Q2, Q3 and Q5 at intake and confirm the rest, then Step 3 as normal.

Also receives from `marketing-content-engine`: the Role Intelligence lead magnet (a Role Intelligence Report template), with role data from the AI Workforce Planner. Role Intelligence Reports are produced in the AI Workforce Planner, so changes to the app or its reports go to the awp- skills, starting with `awp-build-brief`.

Also receives from `gps-ai-long-form-publisher`: a prompt-book lead magnet edition (tested prompts, already brand-checked). Treat it as Mode C (wrap an existing PDF), or Mode A if the funnel is new; the content itself is changed in `gps-ai-long-form-publisher`, not here.

`gps-ai-diagnostic-analyser` is not used for lead magnet results. It interprets client-engagement diagnostics, a different audience and purpose (Reference 09 Section A).

## Skill record
- Version: 2.12 (20 December 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for full Mode A diagnostic builds
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3); v1.5 for 2.7 (Batch 21), 2.9 and 2.10
- Full history: Notion > Skills Register > gps-ai-lead-magnet-builder
- Recent changes (last 3):
  - 2.12 (20 Dec 2026): banned words: gps-ai-brand-qa's list is the one home; Reference 01 Rule 5 only adds lead magnet copy words (portfolio review, one home per rule)
  - 2.11 (18 Dec 2026): email order: the lead magnet's series, then the GPS-AI welcome, then the newsletter; forms add `welcome-hold` instead of the newsletter tag (Step 6 and Reference 07 Section A), matching mailchimp-journey-builder 3.9 rule 11 (Andrew, 18 Dec 2026)
  - 2.10 (27 Nov 2026): From name brought into line in References 06, 07 and 08 (templates and set-up guide point to gps-ai-contact-and-cta-standards Section 1; the QA check passes only the From name "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)", ID now from-name-standard) (Andrew, 27 Nov 2026)