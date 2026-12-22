# GPS-AI Diagnostic Tools — Reference 09

Diagnostic tools are a lead magnet TYPE selected at Q1 (see SKILL.md Section 2).
This file is the single source of truth for building them. Read in full before
building any diagnostic tool — Word doc, app, or both.

**Internal ToC:**
- Section A — What a Diagnostic Tool Is (and isn't)
- Section B — One Instrument, Two Formats (parity rule)
- Section C — Question Design Standards
- Section D — The Standard GPS-AI Band System
- Section E — Delivery Formats (D1)
- Section F — Gating Tiers for the App (D2)
- Section G — Word Doc Diagnostic Tool Specification
- Section H — Diagnostic App Build Brief (handoff to netlify-diagnostic-app-builder)
- Section I — Mailchimp: Tags and Merge Fields for Diagnostic-Type Lead Magnets
- Section J — QA and Anti-Patterns

---

## SECTION A — WHAT A DIAGNOSTIC TOOL IS (AND ISN'T)

A **Diagnostic Tool** is a scored self-assessment lead magnet. It differs from
the existing **Audit Template** format (Ref 02 Section A) in depth and delivery:

| | Audit Template | Diagnostic Tool |
|---|---|---|
| Length | 1 page | Word doc: 1–3 pages. App: as many screens as needed |
| Dimensions | 1 (5-dimension single table) | 1 or more, always odd (1, 3, 5, 7) |
| Formats available | PDF/print only | Word doc and/or deployed Netlify app |
| Interpretation | Generic score bands | Standard GPS-AI 3-band system (Section D) |
| Personalised analysis/action plan | No | App only — never in the Word doc (Section G) |
| Gating | Not applicable | Word doc: never gated. App: 3 tiers (Section F) |

**Boundary with `gps-ai-diagnostic-analyser`:** that skill interprets completed
CLIENT ENGAGEMENT diagnostics (Mindshop AI Readiness, AI Governance Readiness, AI Strategy Leadership) into
consultant-grade advisory documents for an existing or prospective client
relationship. It is never used for prospect-facing lead magnets. A diagnostic
tool built under this reference is a marketing asset, not a client deliverable —
do not route its output through `gps-ai-diagnostic-analyser`.

**Boundary with `netlify-diagnostic-app-builder`:** that skill owns all interactive
app engineering — scoring logic in code, the Netlify Function, Mailchimp API
calls, the validator, deployment. This reference produces the CONCEPT (topic,
questions, scoring formula, bands, gating tier) as a **Diagnostic App Build
Brief** (Section H) and hands it off. Do not attempt to write index.html or
subscribe.js from this skill — load `netlify-diagnostic-app-builder` instead.

---

## SECTION B — ONE INSTRUMENT, TWO FORMATS (PARITY RULE)

**Non-negotiable rule:** a single diagnostic topic has exactly ONE instrument —
one question set, one scoring formula, one set of band definitions. The Word
doc and the app are two delivery formats of that same instrument, never two
different instruments on the same topic.

Why this matters: if the Word doc and the app could give a different band for
the same answers, GPS-AI's diagnostic credibility is directly undermined. Build
the instrument once (in the Content Brief, Section G below), then produce
whichever format(s) D1 selected from that single source.

If Andrew wants a genuinely different diagnostic on a related topic, that is a
new instrument (new content brief, new brand QA, new differentiation check
against Ref 07 Section I) — not a variant of an existing one.

---

## SECTION C — QUESTION DESIGN STANDARDS

Diagnostic questions follow the same discipline as standalone diagnostic apps.
Full detail lives in `netlify-diagnostic-app-builder` Step 2 — load it before
drafting questions. Summary (apply to Word doc AND app, since they share one
instrument):

**Rule 1 — Positive framing.** Every question is a statement, not a question.
Score 5 always = best practice.

**Rule 2 — Binary framing prohibited.** Never "have you / do you / has / does /
are there / at least one / any." Always a gradated statement the reader rates
1–5 on agreement or frequency.

**Rule 3 — Midpoint validity self-test.** Before finalising any question, check
all five: can a senior leader honestly answer "Sometimes" (3)? Does "Mostly" (4)
mean meaningfully more than "Sometimes" (3)? Does "Rarely" (2) differ from "Not
at all" (1)? Is the subject within the leader's own knowledge? Would a 5/5
organisation recognise itself in "Fully" (5)? Any "no" = rewrite the question.

**Question count and dimensions:** 5 questions per dimension (matches
`netlify-diagnostic-app-builder`'s 5-Qs-per-concept convention). Number of
dimensions is always odd — 1, 3, or 5 (GPS-AI never uses even-numbered
frameworks; see CLAUDE.md Section 6). A single-dimension diagnostic has 5
questions total; a 3-dimension diagnostic has 15 (5 per dimension); 5 dimensions
is the practical ceiling before the tool becomes a survey rather than a lead
magnet.

**Concept-specific, never generic.** Every question must be specific to the
exact topic being assessed. A question that could appear unchanged in a
diagnostic on a different topic is a failure — rewrite it.

---

## SECTION D — THE STANDARD GPS-AI BAND SYSTEM

Every diagnostic tool interprets its score using this same 3-band system,
mapped directly onto GPS-AI's own engagement pathway. Three bands (not four) —
this keeps the system odd-numbered per brand standard, and means a reader's
band doubles as a natural pointer to which GPS-AI engagement stage fits them
next.

| Band | Average score (1.0–5.0 scale) | What it signals | Natural next step |
|------|-------------------------------|------------------|-------------------|
| **Aligning** | 1.0 – 2.3 | Foundational gaps. The basics of this practice are inconsistent or absent. | ALIGN-stage engagement (scoping, governance foundation) |
| **Proving** | 2.4 – 3.6 | Practices exist but the evidence they work is still thin or informal. | PROVE-stage engagement (pilot, evidence-building) |
| **Scaling** | 3.7 – 5.0 | Mature and consistent. Ready to extend further or embed more deeply. | SCALE-stage engagement (extension, embedding) |

**Scoring formula (always use this — do not invent a different one per
diagnostic):**
`average score = sum of all question scores ÷ number of questions answered`

Using an average (not a raw sum) keeps the 1.0–5.0 band thresholds identical
regardless of how many dimensions or questions the instrument has — a 5-question
single-dimension tool and a 15-question 3-dimension tool use the exact same
band table.

**Band copy discipline:** the band NAMES (Aligning / Proving / Scaling) never
change. The one-sentence band DESCRIPTION should be written specific to the
topic at hand (e.g. for a knowledge-transfer diagnostic: "Aligning — knowledge
transfer between senior and junior staff is ad hoc or entirely undocumented").
State which band name applies, then write the topic-specific description under
it — never invent a fourth band or rename the three.

**Exception process:** if a topic genuinely cannot map to Aligning/Proving/
Scaling (rare), flag it to Andrew explicitly before building and get an
explicit decision — do not silently substitute different band language.

---

## SECTION E — DELIVERY FORMATS (D1)

Asked immediately after "Diagnostic tool" is selected at Q1.

**D1: "Word document, deployed Netlify app, or both?"**

| Answer | What gets built |
|--------|-----------------|
| Word doc only | Content brief + instrument (Section B) → Word doc (Section G). No app, no D2 gating question, no handoff brief. |
| App only | Content brief + instrument → Diagnostic App Build Brief (Section H) → handoff to `netlify-diagnostic-app-builder`. Ask D2 (gating tier). |
| Both | Content brief + instrument built once → Word doc (Section G) AND Diagnostic App Build Brief (Section H). Ask D2. Both formats always score identically (Section B). |

---

## SECTION F — GATING TIERS FOR THE APP (D2)

Asked only if D1 = App or Both. Applies to the app only — the Word doc is
never gated (Section G).

**D2: "Gating tier for the app — open, partial, or full?"**

**Tier 1 — OPEN (no email capture at all).**
Questions answered → score, band, full written analysis, and action plan all
computed and shown immediately, entirely client-side. No form, no Mailchimp
call. Use when the tool's job is pure top-of-funnel awareness/reach (e.g.
distributed widely on LinkedIn) and lead capture isn't the primary goal for
this specific asset.

**Tier 2 — PARTIAL (score free, detail gated).**
Questions answered → score and band shown immediately, no email required for
that part. Below the score, a form gates the full written analysis and action
plan: "Get your full analysis and 3-step action plan." On submit, use the
standard subscribe pattern built by `netlify-diagnostic-app-builder` and reveal the gated
section immediately in-browser on client-side validation success (same reveal
timing discipline as Mode F-A) — do not make the reader wait for an email to
see content that's already been computed. Also configure a Mailchimp Journey
on the applied tag so they additionally receive the same analysis by email for
their records (Mode F-B pattern, run in parallel, not instead of the on-page
reveal). This is the default recommendation for most diagnostic tools — it
gets the conversion benefit of a free teaser plus the lead-capture value of a
gated deliverable.

**Tier 3 — FULL (nothing shown until email captured).**
Questions answered → nothing computed or shown. Form must be submitted first.
Two sub-options, confirm which with Andrew:
- **3a — instant reveal on submit:** standard Mode F-A. Full result (score,
  band, analysis, action plan) shown immediately in-browser after client-side
  validation passes.
- **3b — email delivery only:** standard Mode F-B. Nothing shown on the page
  beyond a success message; full result arrives by Mailchimp Journey email
  within 5–15 minutes. Use only when the asset is deliberately premium-feeling
  (e.g. positioned as "your personalised report," not an instant tool).

Record the confirmed tier and sub-option in the Diagnostic App Build Brief
(Section H) — `netlify-diagnostic-app-builder` needs this to build the correct
reveal logic.

---

## SECTION G — WORD DOC DIAGNOSTIC TOOL SPECIFICATION

Built with the `docx` skill + `gps-ai-document-style-system` for GPS-AI brand
tokens (colours and fonts come from that skill, not from here), following the visual
patterns already established in `gps-ai-boardai-tool-creator`'s Scorecard type.

**What it is:** a static, self-contained, manually-completed tool. The reader
scores themselves, adds their own scores, and places themselves in a band
using the printed band key. **There is no automatically generated narrative,
interpretation, or action plan in the Word doc** — that level of personalised
output requires computation and is app-only (Section F). This is a deliberate
scope boundary, not a limitation to work around.

**Structure (single page unless the dimension count genuinely requires two —
flag to Andrew before building a second page):**

1. **Header** — GPS-AI branded header (navy, amber tool name), matching the
   `gps-ai-boardai-tool-creator` header pattern.
2. **About this tool** — two sentences max 50 words: what it is, what
   completing it reveals.
3. **How to use it** — three bullets (WHEN / WHO / WHAT NEXT pattern, matching
   `gps-ai-boardai-tool-creator` Section 4, Step 3).
4. **The instrument** — one four-column table per dimension: "Statement" |
   "1" | "3" | "5" (label only the anchor columns 1, 3, 5 — reader can place
   themselves at 2 or 4 between anchors). Navy header row, white/light
   alternating body rows, all cells bordered — standard GPS-AI table styling.
5. **Score yourself** — a short instruction: "Add your scores and divide by
   [N] to get your average." A small worked example is optional but
   recommended for tools aimed at first-time GPS-AI contacts.
6. **The band key** — the three Standard GPS-AI Bands (Section D) with their
   topic-specific one-sentence descriptions, printed as a simple three-row
   table. This is where the reader self-interprets — no computation is done
   for them.
7. **CTA** — per `gps-ai-contact-and-cta-standards`. Because there's no
   personalised output to react to, the CTA should invite the reader to go
   deeper: "Want the fuller picture, with a written analysis and action plan?
   Take the interactive version at [app URL]" (if an app version exists) or
   the standard Calendly CTA (if Word-doc-only).
8. **Footer** — Andrew Cooke credential block, standard GPS-AI footer.

**Filename convention:** `GPS-AI_Diagnostic_[TopicSlug]_v1.0.docx`

**Validation before presenting:** confirm no em-dashes, British English
throughout, GPS-AI colours from `gps-ai-document-style-system` only, footer email correct, no bare mailto links -
same checks as `gps-ai-boardai-tool-creator` Section 7, adapted for this
tool's structure.

---

## SECTION H — DIAGNOSTIC APP BUILD BRIEF (HANDOFF TO NETLIFY-DIAGNOSTIC-APP-BUILDER)

When D1 includes "App," produce this brief as a deliverable, then explicitly
tell Andrew: *"Content brief and instrument are ready. Load
`netlify-diagnostic-app-builder` and hand it this brief to build the
interactive app (Mode A for a single-concept build, Mode B if this is a
multi-concept/master diagnostic)."* Do not attempt to write the app files from
this skill.

**Brief format:**

```
DIAGNOSTIC APP BUILD BRIEF
===========================
Concept name:            [from content brief]
Dimensions:               [1, 3, or 5 — list each dimension name]
Questions:                 [full list, 5 per dimension, positively framed —
                            verified against Section C Rules 1-3]
Scoring formula:           average score = sum / number of questions answered
Band system:                Standard GPS-AI 3-band (Aligning / Proving / Scaling)
                            — topic-specific descriptions: [insert]
Gating tier:                [Tier 1 Open / Tier 2 Partial / Tier 3a Instant /
                            Tier 3b Email delivery — from D2]
Netlify site name:          gps-ai-[topic-slug]-diagnostic
App short code:              [2-4 letters, reserved in mailchimp-journey-builder
                            Ref 06 §2A app code register — namespaces this
                            app's merge fields and band/tier tags so they
                            never collide with another app sharing the
                            audience; see Section I below]
Mailchimp tag:               lead-magnet-diagnostic + source-[topic-slug]
                            (see Ref 07 Section A, and Section I below for
                            namespaced score/tier merge field + tag handling)
CTA after result:            [destination — discovery call / another diagnostic
                            / nurture only]
Series:                      [GPS-AI Deskilling Series / standalone GPS-AI]
Word doc companion exists?   [Yes/No — if yes, note it must stay in sync;
                            Section B parity rule applies]
```

---

## SECTION I — MAILCHIMP: TAGS AND MERGE FIELDS FOR DIAGNOSTIC-TYPE LEAD MAGNETS

Ref 07 Section B states lead magnet funnels do not use SCORE or TIER merge
fields — that rule still holds for the four original formats (PDF guide,
checklist, audit template, report/brief). **Diagnostic-type lead magnets are
the one exception:** because the underlying instrument is genuinely a scored
diagnostic, its Mailchimp automation follows the diagnostic app pattern, not
the plain lead magnet pattern.

**Corrected 18 August 2026 — SCORE/TIER must be namespaced per diagnostic,
never generic.** The table below previously specified bare `SCORE`/`TIER`
merge fields and gave no per-app tag namespace. This was a confirmed real
bug on the Knowledge Vault Audit build: GPS-AI's diagnostic series shares
one Mailchimp audience across (eventually) six apps, so a contact who takes
a second diagnostic silently overwrote the first diagnostic's stored
score/tier in the shared fields, and their band/tier tags became
ambiguous — impossible to tell which diagnostic produced which tag. Both
gaps are now closed below.

| Field/Tag | Plain lead magnets (PDF/checklist/audit/report) | Diagnostic-type lead magnets |
|---|---|---|
| Type tag | `lead-magnet-[type]` | `lead-magnet-diagnostic` |
| Source tag | `source-[slug]` | `source-[slug]` (unchanged) |
| Score merge field | Never used | Used — namespaced per app: `{APPCODE}SCORE` (e.g. `KVASCORE`), never bare `SCORE` |
| Tier merge field | Never used | Used — namespaced per app: `{APPCODE}TIER` (e.g. `KVATIER`), never bare `TIER` |
| Band/tier tag | Never used | Namespaced per app: `[appcode]-aligning`, `[appcode]-proving`, `[appcode]-scaling`, never a bare band name (older apps keep the prefix recorded in the `mailchimp-journey-builder` app code register) |
| `diagnostic-taken` tag | Not applied | Applied on completion, same as standalone diagnostic apps |
| `ai-business-newsletter` tag | Always applied | Always applied |

**Before creating any merge fields or tags, check/reserve this app's short
code** in `mailchimp-journey-builder` Reference 06 Section 2A's app code
register (2–4 letters, uppercase for merge fields, lowercase for tags) —
never reuse another app's code, and never fall back to generic
`SCORE`/`TIER`/bare band names even for a "quick" or "test" build, since
test data lands in the same shared production audience.

**Band/tier tag exclusivity is mandatory.** Every submission first clears
the source tag and every band/tier tag for this diagnostic, then applies the
source tag and only the current band. Otherwise a contact who retests with a
different result accumulates every tier they've ever scored (confirmed real
bug), and a retest never restarts the Journey. The tested pattern is
`netlify-diagnostic-app-builder` `references/mailchimp-api.md` (the same as
`mailchimp-journey-builder` Reference 06 Pattern 1).

**Also confirm before first deploy:** `LNAME` and `FNAME` are not marked
Required on the shared audience unless this specific build genuinely
collects a last name. A Required `LNAME` blocks every merge-field update to
an *existing* contact with a 400 error — a confirmed real cause of
production failures that's easy to miss because new-contact creation isn't
blocked the same way, so the app can look like it's mostly working.

Follow `netlify-diagnostic-app-builder` `references/mailchimp-api.md` for the
namespaced-score/tier-bearing PATCH calls, and log Mailchimp's actual
`title`/`detail`/`errors` response body on any PATCH or tags failure, not
just the HTTP status code — do not build a custom variant of either.

---

## SECTION J — QA AND ANTI-PATTERNS

**Before presenting any diagnostic tool, confirm:**

- [ ] Dimension count is odd (1, 3, or 5) — never even
- [ ] Every question passes Rules 1–3 (Section C)
- [ ] Word doc and app (if both built) share the exact same questions, scoring
      formula, and band descriptions — spot-check at least 2 questions verbatim
- [ ] Band names are exactly "Aligning / Proving / Scaling" — no invented
      fourth band, no renamed bands, unless an explicit exception was agreed
      with Andrew (Section D)
- [ ] Word doc contains no auto-generated interpretation, narrative, or action
      plan — band key only, reader self-interprets
- [ ] If app built: gating tier matches what D2 confirmed, and the reveal
      timing (instant vs Journey-delivered) matches the tier definition in
      Section F
- [ ] Netlify site name uses the `diagnostic` type suffix (Ref 07 Section G)
- [ ] Mailchimp tags/fields follow Section I, not the plain lead magnet pattern
- [ ] App short code reserved in `mailchimp-journey-builder` Ref 06 §2A
      register, and score/tier merge fields + band/tier tags all carry it
      (never bare `SCORE`/`TIER`/band name)
- [ ] Band/tier tag exclusivity implemented — source and every band
      cleared, then source and the current band applied
- [ ] `LNAME`/`FNAME` confirmed not Required on the shared audience (or
      this build genuinely collects a last name)
- [ ] subscribe.js logs Mailchimp's actual `title`/`detail`/`errors` on any
      PATCH/tags failure, not just the HTTP status code
- [ ] Differentiation check run against Ref 07 Section I inventory before
      building a new diagnostic on a similar topic

**Anti-patterns (never do these):**

- Writing app-building code (index.html, subscribe.js, netlify.toml) directly
  from this skill instead of handing off to `netlify-diagnostic-app-builder`
- Letting the Word doc and app diverge in questions or scoring
- Adding a personalised narrative or action plan to the Word doc
- Using an even number of dimensions (2 or 4)
- Inventing band names other than Aligning / Proving / Scaling without an
  explicit, recorded exception
- Applying SCORE/TIER merge fields to a non-diagnostic lead magnet, or
  omitting them from a diagnostic-type one
- Building Tier 3b (email-delivery-only) as the default without confirming
  with Andrew — Tier 2 (Partial) is the recommended default
- Using bare `SCORE`/`TIER` merge fields or a bare band/tier tag name
  instead of this app's namespaced versions — confirmed real production
  bug (see Section I)
- Adding a band/tier tag on submission without also explicitly
  deactivating every other tag in that same set — confirmed real
  production bug, leaves contacts carrying contradictory tags
- Skipping the `LNAME`/`FNAME` Required-field check before first deploy —
  confirmed real production failure that specifically only shows up on
  updates to existing contacts, not new-contact creation, making it easy
  to miss in a quick test
