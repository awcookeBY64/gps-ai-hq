# GPS-AI Lead Magnet — Deployment and Funnel Operations — Reference 07

OPERATIONAL GUIDANCE ONLY. No email content in this file.
Email templates are in Reference 06.

**Internal ToC:**
- Section A — Tag Naming Convention
- Section B — Merge Field Register
- Section C — Gate Build Brief and Journey Hand-off
- Section D — Post-Email-4 Journey and Discovery Call Framework
- Section E — Diagnostic App Integration Points
- Section F — CTA Mapping by Lead Magnet Type
- Section G — Netlify Site Naming Convention
- Section H — Measurement Benchmarks
- Section I — Existing GPS-AI Lead Magnet Inventory
- Section J — PDF Hosting Options

---

## SECTION A — TAG NAMING CONVENTION

Tag names follow the scheme owned by `mailchimp-journey-builder` (Reference 06 Section 2: lowercase, hyphens, category prefix). They are listed in the Gate Build Brief (applied by the
function `netlify-diagnostic-app-builder` builds) and the Journey hand-off.

| Category | Format | Examples |
|----------|--------|---------|
| Source | `source-[lead-magnet-slug]` | `source-ai-skills-audit`, `source-board-brief`, `source-governance-checklist` |
| Type | `lead-magnet-[type]` | `lead-magnet-pdf`, `lead-magnet-checklist`, `lead-magnet-audit`, `lead-magnet-report`, `lead-magnet-diagnostic` |
| Status (at sign-up) | `prospect` | Always applied at sign-up — never remove |
| Status (progression) | `diagnostic-taken` | Applied when contact completes a diagnostic app |
| Status (progression) | `converted-discovery-booked` | Applied when contact books a call |
| Status (progression) | `discovery-call-complete` | Applied after the call is held |
| Status (post-funnel) | `gps-ai-general-nurture` | Applied after Email 4 if no other action taken |
| Hold (email order) | `welcome-hold` | Applied at sign-up when the lead magnet has its own series; the series' end swaps it for `welcome-ready` (`mailchimp-journey-builder` rule 11, Andrew 18 Dec 2026) |
| Newsletter | `ai-business-newsletter` | Never removed (GPS-AI-wide rule, `mailchimp-journey-builder` Rule 3). Added by the welcome after the series; at sign-up only when there is no series of its own |
| Series | `deskilling-general` | Applied for all AI Deskilling Series lead magnets only |

**Rule:** Every contact in a lead magnet Journey has: `source-[slug]` + `lead-magnet-[type]` + `prospect` + `welcome-hold` at sign-up, and `ai-business-newsletter` once the series and the welcome are done (email order: series, welcome, newsletter).

---

## SECTION B — MERGE FIELD REGISTER

| Field | Type | Notes |
|-------|------|-------|
| FNAME | Text | Default Mailchimp field — no setup needed |
| COMPANY | Text | Default Mailchimp field — no setup needed. Holds the organisation field (never ORGNAME) |

**Lead magnet funnels do NOT use SCORE or TIER — with one exception.** Those
fields are for diagnostic apps only. Never add them to a PDF guide, checklist,
audit template, or report/brief automation.

**Exception — Diagnostic Tool type:** a diagnostic-type lead magnet (Q1 =
"Diagnostic tool," built per Reference 09) IS a scored diagnostic, so its
automation DOES use score and tier fields (namespaced `{APPCODE}SCORE` and
`{APPCODE}TIER`, Reference 09 Section I), following the same pattern as a
standalone diagnostic app built by `netlify-diagnostic-app-builder`. TIER
holds the Standard GPS-AI band name (Aligning / Proving / Scaling). See
Reference 09 Section I for the full field/tag table.

---

## SECTION C — GATE BUILD BRIEF AND JOURNEY HAND-OFF

This skill plans the funnel and writes its copy. It never writes page or
function code, and it never builds the Mailchimp automation itself. Two
hand-offs carry the work on:

### C1. Gate Build Brief → `netlify-diagnostic-app-builder` (Mode F)

Produce this brief whenever the funnel has a Netlify landing page or
download gate (Modes A, C and E for every type except diagnostic tools,
which use the Diagnostic App Build Brief in Reference 09 Section H).

```
GATE BUILD BRIEF
================
Lead magnet:        [name]
Netlify site name:  gps-ai-[topic-slug]-[type]   (Section G)
Delivery:           F-A instant download | F-B email via Journey
Asset URL:          [direct link — verified per Section J]

PAGE COPY (Frameworks in Reference 02)
Browser title:      [lead magnet name]
Meta description:   [one sentence]
Eyebrow label:      [series or topic label]
Headline:           [Framework 1 — pattern used: ...]
Sub-heading:        [who it is for and why now, one or two sentences]
Value bullets:      [3, action verbs — Framework 2]
Button text:        [Framework 3 — never "Submit"]
Success heading:    [confirmation message]
Social share title: [Framework 6]
Social share desc:  [Framework 6]

PAGE RULES
- No navigation anywhere on the page
- Three form fields: first name, email, organisation (optional, COMPANY)
- Trust line under the form: the one line owned by gps-ai-html-design-system (use it unchanged; do not rewrite or shorten it here)
- Brand, analytics and contact values from gps-ai-html-design-system and
  gps-ai-contact-and-cta-standards (no phone number)

TAGS (Section A)
source-[slug], lead-magnet-[type], prospect, welcome-hold
(ai-business-newsletter instead only if the gate has no series of its own)
[+ deskilling-general for AI Deskilling Series]
```

Tell Andrew plainly: "Load `netlify-diagnostic-app-builder` and hand it
this brief to build, check and deploy the page (Mode F)."

### C2. Journey hand-off → `mailchimp-journey-builder` (Mode A or B)

Pass over: the 4-email copy (Reference 06), the trigger tag
(`source-[slug]`), the tag set above, the merge fields used, the delays
below and, for Segment D, the segmentation note. That skill builds the
Journey, confirms prerequisites and runs its four-point test.

- Trigger: tag added → `source-[slug]`
- Email 1 immediately; Email 2 three days later; Email 3 four days after
  Email 2 (Day 7); Email 4 seven days after Email 3 (Day 14)
- From name, from email and reply-to: from `gps-ai-contact-and-cta-standards`
  Section 1
- Stays Draft until the live test passes; Active only with the green badge

**Segment D (all three audiences):** Emails 1 and 4 are universal. Emails 2
and 3 must be split so each audience receives only its variant (A, B or C),
using the audience tag or a field captured at sign-up. Never send all three
variants to the same contact.

---

## SECTION D — POST-EMAIL-4 JOURNEY AND DISCOVERY CALL FRAMEWORK

Self-contained. No reference to Ref 06 needed.

### After Email 4: Three Groups

**Group 1 — Booked a call:**
Apply tag: `converted-discovery-booked`. Stop the lead magnet automation.
Follow the discovery call framework below.
After the call: apply `discovery-call-complete`; send follow-up email (template at end of this section).

**Group 2 — No response after Email 4:**
Apply tag: `gps-ai-general-nurture`. Move to GPS-AI general nurture list.
They receive: AI Deskilling article series + GPS-AI broadcast content.
Do not re-send lead magnet sequence emails.

**Group 3 — Took a diagnostic app:**
Apply tag: `diagnostic-taken`. The diagnostic app's automation runs independently.
Do not duplicate emails already sent by the lead magnet sequence.

---

### DISCOVERY CALL FRAMEWORK

**Pre-call (5 min):**
Review: which lead magnet they downloaded, which diagnostic they took (if any), their score tier (if known from the diagnostic). The goal is to arrive knowing something specific about their situation.

**Opening (5 min):**
"What prompted you to [download this / take the diagnostic]? What's the business situation that made it feel relevant right now?"
Do not pitch. Listen. The real problem nearly always differs from the stated problem.

**Exploration (15 min):**
Three questions from the ALIGN framework — one at a time, following each answer:

1. "What does your AI adoption look like right now — what's working?"
2. "What's the thing that concerns you most that you haven't solved?"
3. "If we worked together and it went well, what would be different in 12 months that would make it feel worthwhile?"

**Close (10 min):**
If genuine fit — propose one specific GPS-AI next step (a scope, an assessment, a workshop — not "let's continue the conversation").
If no fit — refer to a resource, leave well. Every referral is a future referral source.

---

### WHAT CONVERTS — Three indicators a proposal is warranted

All three must be present before proposing. If one is missing, address it before proposing or schedule a follow-up.

**1. URGENCY**
They name a specific timeline or consequence. Examples:
- "Board meeting in six weeks"
- "We're getting a new CEO and I want to have this sorted before she starts"
- "ASQA audit in Q3"
Not: "We'd like to address this at some point this year."

**2. SPECIFIC PAIN**
They describe a concrete problem, not a general concern. Examples:
- "Our best analyst is leaving and nobody knows what she knows"
- "We had a client complaint that traced back to an AI-generated report nobody reviewed"
Not: "We have knowledge management issues."

**3. AUTHORITY**
They can make or significantly influence the decision to engage.
If they're not the decision-maker, ask: "Who else would be part of this decision?"
Get the right people in the room before proposing — not after.

---

### POST-CALL FOLLOW-UP EMAIL

Send within 24 hours of the call. Apply `discovery-call-complete` tag first.
Target: under 80 words. The call is the relationship. This is the record and the next step.

```
Hi [Name],

Thanks for the time today. What struck me most was [2–3 words in their
language about what they shared — their exact phrase, not your summary].

[ONE SENTENCE: the specific next step agreed — e.g. "I'll send you a
proposal for the board governance assessment by Thursday."]

In the meantime: [one relevant resource — article or diagnostic URL
directly related to what they raised].

Andrew
```

No selling. No upsell. No "great to connect." Get to the point.

---

## SECTION E — DIAGNOSTIC APP INTEGRATION POINTS

This table is for the pre-existing case: a non-diagnostic lead magnet (PDF/
checklist/audit/report) whose email sequence points onward to an already-built
standalone diagnostic app as its CTA. It is unrelated to building a new
diagnostic-type lead magnet from scratch — for that, see Reference 09
(Section H covers the handoff to `netlify-diagnostic-app-builder` for a new
app; once deployed, add its URL to this table so future lead magnets can
reference it as a CTA destination too).

CTA destinations for lead magnet email sequences. Use the exact URLs.

| App | URL |
|-----|-----|
| Productivity Trap Checker | ai-productivity-trap.netlify.app |
| Skills Decay Detector | ai-skills-atrophy.netlify.app |
| Knowledge Vault Audit | ai-knowledge-risk.netlify.app |
| Workslop Risk Meter | ai-workslop-checker.netlify.app |
| Exposure Map | ai-exposure-map.netlify.app |
| AI Readiness Audit | ai-readiness-audit.netlify.app |
| Master AI Deskilling Diagnostic | ai-deskilling-master.netlify.app |
| General hub | gps-ai.com.au/diagnostics |

---

## SECTION F — CTA MAPPING BY LEAD MAGNET TYPE

Maps lead magnet topic to the most natural next-step diagnostic and then to discovery call. Use this to answer Q5 when Andrew is unsure of the right CTA destination.

| Lead Magnet | Best Diagnostic App | Then |
|-------------|-------------------|------|
| AI Skills Audit Template | Skills Decay Detector | Discovery call |
| Board AI Readiness Brief | Master AI Deskilling Diagnostic | Discovery call |
| AI Governance Checklist | Master AI Deskilling Diagnostic | Discovery call |
| AI Productivity Check | Productivity Trap Checker | Discovery call |
| AI Training Gap Guide | AI Readiness Audit | Discovery call |
| Knowledge Risk Assessment | Knowledge Vault Audit | Discovery call |
| AI Exposure and Risk Map | Exposure Map | Discovery call |

**[Add new lead magnets here as they are built — update this table each time]**

---

## SECTION G — NETLIFY SITE NAMING CONVENTION

**Formula (also in SKILL.md Section 2 — maintain both in sync):**
`gps-ai-[topic-slug]-[type]`

where `type` = `pdf` | `checklist` | `audit` | `report` | `brief` | `diagnostic`

**Examples:**
- `gps-ai-skills-audit-pdf`
- `gps-ai-board-brief-pdf`
- `gps-ai-governance-checklist-pdf`
- `gps-ai-productivity-check-pdf`
- `gps-ai-knowledge-transfer-diagnostic`

**URL pattern:** `https://[site-name].netlify.app`
These are editable defaults — Andrew can override at the Confirmation Summary.

**Maintenance note:** If the naming convention changes, update SKILL.md Section 2 AND this section. Both must stay in sync. The SKILL.md version is the live default; this section is the reference documentation.

---

## SECTION H — MEASUREMENT BENCHMARKS

Track in Mailchimp. Use tags to trace which lead magnets convert to client engagements.

| Metric | Target | Below threshold action |
|--------|--------|----------------------|
| Landing page conversion | 20–35% | Below 20%: test new headline (Framework 1). Check there is no navigation on the page. |
| Email 1 open rate | 70–85%+ | Below 60%: check spam/deliverability. Shorten subject line. |
| Emails 2–4 open rate | 35–50% | Below 25%: test subject line patterns (Framework 4). Shorten email body. |
| Discovery call booking rate | 3–8% of list over 14 days | Below 2%: move Email 4 earlier. Make the offer more specific. |

---

## SECTION I — EXISTING GPS-AI LEAD MAGNET INVENTORY

Use this list to evaluate pre-intake gate Step 1 ("is this meaningfully differentiated?").

**Existing lead magnets (as of Apr 2026):**
1. AI Skills Audit Template (audit, 1-page self-assessment, all segments)
2. GPS-AI Deskilling Master Diagnostic (diagnostic app — NOT a lead magnet PDF)

**Concept diagnostic apps (NOT PDFs — separate from lead magnets):**
Productivity Trap Checker, Skills Decay Detector, Knowledge Vault Audit,
Workslop Risk Meter, Exposure Map, AI Readiness Audit

---

### DIFFERENTIATION SUFFICIENCY GUIDE

| Verdict | Condition |
|---------|-----------|
| ✅ Acceptable | Same topic, different format (e.g. audit template vs PDF guide on same topic) |
| ✅ Acceptable | Same format, different audience (e.g. board brief for owners vs board brief for boards) |
| ✅ Acceptable | Different topic with no substantial overlap |
| ❌ Not acceptable | Same topic + same format + same audience — splits the email list without adding value |
| ⚠️ Near-line case | Very similar topic, different angle — run the gate question, let Andrew decide based on pipeline knowledge |

---

## SECTION J — PDF HOSTING OPTIONS

The Asset URL in the Gate Build Brief must be a real, working link.
Verify the URL works before the Journey is activated. Include this step in the deploy checklist.

Three options in order of preference:

---

**Option 1 — Netlify /public folder (recommended)**

1. Create a `/public` directory in your Netlify project folder.
2. Place the PDF there: e.g. `/public/ai-skills-audit.pdf`
3. Netlify serves it at: `https://[site-name].netlify.app/public/ai-skills-audit.pdf`

Advantages: same deployment system, no third-party dependency, fast CDN delivery, no broken links from external service changes.

---

**Option 2 — Google Drive**

1. Upload the PDF to Google Drive.
2. Share → "Anyone with the link can view."
3. Change the share URL from: `.../file/d/[ID]/view`
4. To: `.../file/d/[ID]/export?format=pdf`
5. This creates a direct download link.

⚠️ Note: Google occasionally changes sharing behaviour. Check the link works monthly.

---

**Option 3 — Dropbox**

1. Upload the PDF to Dropbox.
2. Get shareable link (ends in `?dl=0`).
3. Change `?dl=0` to `?dl=1` for direct download.

Reliable but requires a Dropbox account and periodic link verification.

---

**Verification step (required before going live):**
Open the PDF URL in an incognito/private browser window and confirm it downloads the correct file.
This step must be completed before the Journey is activated. Include in deploy checklist.
