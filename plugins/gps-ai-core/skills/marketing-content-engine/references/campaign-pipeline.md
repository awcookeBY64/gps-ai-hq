# Campaign Pipeline - Mode 9 Full Reference

*Added 13 August 2026, following the Review Ceiling Model campaign build.
Restructured 14 August 2026: added the initial announcement email stage
(previously missing entirely) and corrected the build sequence - the nurture
sequence was originally sequenced before the landing page it depends on.*

This file documents the nine-stage pipeline for turning one flagship article into
a full multi-channel campaign, the checkpoint at each stage boundary, the
specific defect each checkpoint exists to catch, and - for each stage - which
components are standard on every campaign versus which vary or are decided
per campaign. All of this is drawn from a real build, not hypothesised in
advance.

**Use this file when:** Andrew says "turn this article into a campaign," "one
article, every channel," or similar. Also load it retrospectively when auditing
a campaign that was built ad hoc, to check nothing was missed.

**Companion document for Andrew:** `GPS-AI-Campaign-Pipeline-Workflow.docx`
mirrors this file in client-facing form - update both together.

## Contents
- THE NINE STAGES
- PARALLELISATION NOTE
- STANDING GAPS SURFACED BY THIS PIPELINE
- WORKED EXAMPLE - The Review Ceiling Model Campaign (13-14 August 2026)

---

## THE NINE STAGES

### Stage 1 - Article
**Skill:** `thought-leadership-writer`
**Produces:** Source article (markdown + Word), article-linked LinkedIn posts (Hook/Framework/Story)

**Standard components (every campaign):** central argument in the first 100
words, pillar assignment, archetype selection, two signature phrases (planted
early, reinforced late), narrative loop close, author bio in the form
`thought-leadership-writer` Step 6 sets (the Summary form on GPS-AI's own
blog), SEO metadata, Discovery Session CTA, verified evidence anchors (live search before
citing anything under GPS-AI's name).

**Varies by campaign:** which pillar and archetype (rotated deliberately for
anti-convergence against recent output), the FFWA entry point, the specific
evidence base, word count band (concise/standard/deep-dive), and whether the
article introduces a new named GPS-AI framework (as the Review Ceiling Model
was) versus applying an existing one.

**CHECKPOINT 1 - Before anything downstream is built:**
Andrew reviews and approves the article's content, pillar, and archetype.

*Why this checkpoint exists:* every other asset in the campaign derives its
content, terminology, and framework naming from this article. A change caught
here costs one edit. A change caught three or four stages downstream means
re-touching every asset already built on the old version.

---

### Stage 2 - Companion Tool
**Skill:** `gps-ai-lead-magnet-builder`
**Produces:** Word + PDF diagnostic/checklist tool

**Standard components:** GPS-AI branding and logo, contact/CTA block, one of
the defined lead-magnet formats, real (never placeholder) content throughout.

**Varies by campaign:** which format fits the article's framework - Checklist
(1-page, non-negotiable), Diagnostic Tool (scored, odd-numbered dimensions),
or Audit Template; number of questions/dimensions; whether an interactive HTML
version is needed alongside Word/PDF; whether it's fully or partially gated.

**CHECKPOINT 2:**
- Format constraint met (1-page, non-negotiable, if the type is Checklist)
- No placeholder text
- Brand colours correct

*Why this checkpoint exists:* the format specs in `gps-ai-lead-magnet-builder`
Reference 02 (Section A) are strict for a reason - a Checklist that runs to two
pages, or an Audit Template with vague questions, underperforms specifically
because it breaks the format's own value proposition. This is a fast, cheap
check relative to the cost of a low-performing lead magnet.

---

### Stage 3 - Landing Page / Download Mechanism
**Skill:** `gps-ai-lead-magnet-builder` for the page copy and Gate Build Brief;
`netlify-diagnostic-app-builder` builds a coded/Netlify page; or copy written
directly against the target platform's actual UI (e.g. Mailchimp's native
landing page builder blocks)

**Standard components:** headline, subhead, value bullets, form (name/email,
minimal fields), CTA button, trust line, success/confirmation message, Spam
Act 2003 compliance elements.

**Varies by campaign:** WHICH PLATFORM - coded/Netlify page or a platform's
native builder - must be confirmed before writing a word, since the copy
structure differs completely between the two; the specific trigger tag(s)
applied on submit; whether gating is full or partial (score-free-then-gated,
for scored diagnostics).

**CHECKPOINT 3 - confirm the platform BEFORE writing anything:**
- Coded page or native builder?
- If native builder, copy is organised by that builder's actual content blocks,
  not generic template markers
- Tag/automation wiring instructions included, since landing page copy alone
  doesn't make the automation fire

*Why this checkpoint exists:* in the Review Ceiling Model campaign, landing page
copy was written once for a coded/Netlify template before Andrew specified he'd
be building in Mailchimp's own builder instead. The result was two versions of
the same copy in the project - one immediately stale. Confirming the platform
first avoids producing throwaway work. This stage must complete before Stage 4,
since the nurture sequence's trigger tag is applied here.

---

### Stage 4 - Mailchimp Nurture Sequence
**Skills:** `gps-ai-lead-magnet-builder` (automation setup steps, adapted to the
confirmed email count), `mailchimp-journey-builder` (tag naming, UTM standard,
merge-tag syntax, the `ai-business-newsletter` requirement)

**Standard components:** compliance merge tags (`*|LIST:ADDRESS|*`, `*|UNSUB|*`)
in every email's footer, merge-tag greeting with fallback, canonical contact
details (no phone number), Classic Automation (not ActiveCampaign - Andrew
does not use it), the `ai-business-newsletter` tag applied alongside any
campaign-specific tag.

**Varies by campaign:** number of emails (3 was used here; 4-email is the
documented default in `gps-ai-lead-magnet-builder` Reference 06); delay/timing
between emails; the specific trigger tag and its name; whether any email needs
a tracked/UTM link beyond the final offer.

**CHECKPOINT 4:**
- Compliance merge tags present in every HTML email's footer, not just the first
- Placeholders (download links, etc.) flagged explicitly in the accompanying
  guide, never guessed or invented
- Phone number excluded per the canonical contact standard
  (`gps-ai-contact-and-cta-standards` Section 1 phone rule)

*Why this checkpoint exists:* a compliance merge tag missing from custom HTML
(replacing Mailchimp's own default footer) is a genuine Spam Act 2003 gap, not
a cosmetic one - and it's invisible until someone checks for it specifically,
since the email still looks complete without it. This stage depends on Stage 3
being finished - the trigger tag has to exist before an automation can fire on it.

---

### Stage 5 - Initial Announcement Email
*Added 14 August 2026 - previously missing from this pipeline entirely.*
**Skills:** `thought-leadership-writer` (voice/content approach), `docx` +
`gps-ai-document-style-system` (Word formatting)

**Produces:** One-time broadcast email (Mailchimp Campaign, not an Automation)
to the full list, announcing the campaign's lead magnet, plus a copy-paste
HTML file.

**Standard components (core stage, every campaign):**
- Two A/B subject line variants, using genuinely different patterns from
  `gps-ai-lead-magnet-builder` Reference 02 Framework 4 (e.g. Pattern A -
  specific question, vs Pattern B - honest observation) - never two rewordings
  of the same idea, since that tells you nothing when the test concludes
- One preview text (40-90 characters) that works with either subject variant,
  per Framework 5
- First-person Andrew voice (distinct from the third-person voice used in
  public video content - this is a personal broadcast, not thought-leadership
  content)
- Single CTA, no competing asks
- Compliance merge tags in the HTML footer, same as Stage 4
- Four-pass review documented in the Word doc (fact-check, time-poor reader
  lens, brand/voice QA, governance/CTA/contact standards)

**Varies by campaign:** the specific two subject patterns chosen from the
three available (question / observation / minimal - pick two, never repeat a
pattern already used elsewhere in the same campaign's email sequence); the
hook used (often the same verified stat that opened the article, for
continuity); word count (this campaign ran to 361 words - tighter than the
400-700 range `skill-routing.md` documents for a general Mailchimp newsletter
edition, appropriate for a single-CTA announcement rather than a content-rich
newsletter).

**CHECKPOINT 5:**
- A/B subject variants are genuinely different mechanisms, not reworded duplicates
- Preview text tested against both subjects for the "read aloud, don't
  duplicate" rule
- Download link is live and correct before send (not left as a placeholder)
- Audience physical address confirmed in Mailchimp settings

*Why this checkpoint exists:* this entire stage was missing from the pipeline
until Andrew caught the gap himself, after the email had already been built
ad hoc in the same session. The specific defect it prevents: an announcement
email built without an A/B test, or with two subject lines that are really the
same idea reworded - which produces a result nobody can act on. This stage
should run only after Stages 3 and 4 are live and tested, since sending the
list to a funnel with an untested automation behind it wastes the send.

---

### Stage 6 - LinkedIn Carousel
**Skill:** `branded-carousel-generator`: GENERATE for the script and Canva brief,
then its BUILD mode for the Canva build (it follows the Canva tool descriptions,
for example outline review before generation, and runs Checkpoint 6 below)

**Standard components:** GPS-AI colours only (Navy/Teal/Amber/White - no other
accent colours), Barlow font, consistent layout/icon size across every content
slide, real contact details on the closing slide (never template placeholder
text), a single CTA slide at the end.

**Varies by campaign:** slide count (8-12 typical); content-specific icon
choices; whether a presenter credit is included; whether a date is included -
this campaign was deliberately built evergreen (no date), which won't suit
every campaign (a time-bound promotion, e.g. a specific webinar date, would
want one).

**CHECKPOINT 6 - the highest-risk stage in the whole pipeline:**
- Colours re-verified slide-by-slide after generation, against brand tokens only
- Body copy diffed against the originally approved outline
- Final slide's contact block checked for template placeholder text
- Presenter/date fields checked against the brief

*Why this checkpoint exists - three real incidents from one campaign:*
1. The first Canva candidate selected introduced a red accent colour (#c21e3a)
   not in the GPS-AI palette, despite no such colour being requested. Caught
   only because every slide was visually reviewed after the build, not because
   the generation brief was wrong.
2. Even after an explicit "GPS-AI colours only, no red, no cream" brief on the
   next generation round, two slides still carried a light lavender-grey tint
   on a decorative shape. The `recolor_element` operation could not fix this
   image-fill shape type - it had to be deleted, not recoloured.
3. The closing slide's contact block defaulted to Canva's own template
   placeholder ("reallygreatsite.com", "123-456-7890", "@reallygreatsite")
   because the original outline brief did not specify real contact details for
   that slide. Fixed only once the checkpoint caught it - twice, across two
   different design candidates in two different generation rounds.

**Standing gap:** no GPS-AI brand kit exists in Canva as of this writing. Every
generation relies on a detailed text brief rather than a locked brand kit, which
is the root cause behind incident 1 and 2 above. Setting one up (Canva Pro/Teams
required) would likely reduce, not eliminate, this checkpoint's failure rate -
still check colours after generation even once a brand kit exists.

---

### Stage 7 - Video Script + Descript Narration
**Skills:** `gps-ai-report-video-pipeline` (script structure, audience/purpose
intake, slide-type palette), `descript-video-producer` (script formatting
conventions, Descript project setup), `slide-narration-video-builder` (the
actual ffmpeg assembly, once slides + audio exist)

**Standard components:** WHY→WHAT→HOW→NEXT structure, word budget matching the
target duration (~130 words/minute), speaker directions in [SQUARE BRACKETS],
b-roll cues in {CURLY BRACKETS}, Overdub candidates flagged with ⚡, a separate
plain-text narration file for direct Descript paste.

**Varies by campaign:** talking-head vs. voiceover-over-slides (a real choice,
not a default - ask); audience type, which changes voice person entirely
(third-person for public, second-person for a named client/board); target
duration; whether the video nods to GPS-AI's broader toolkit or stays narrowly
scoped to this campaign's own tool.

**CHECKPOINT 7:**
- Narration word count matches the target duration
- Voice person correct for the audience
- Framework and model names appear as on-screen text only - never spoken in
  narration
- A separate plain-text narration-only file accompanies the full script
  document, so it can be pasted into Descript without retyping

*Why this checkpoint exists:* `gps-ai-report-video-pipeline`'s MODE 1.5
explicitly warns against assuming a public/GPS-AI-branded, third-person run by
default - voice person is audience-dependent, and getting it wrong means a
public thought-leadership video that sounds like it's addressing a named client,
or vice versa.

---

### Stage 8 - Cross-Asset Consistency Pass
**No dedicated skill - this is what MODE 6 (AUDIT) becomes when scoped to a
single in-progress campaign rather than the full content library.**

**Standard components:** a check across every asset produced in Stages 1-7 for
contact-detail consistency, credential-line consistency, brand-colour
consistency, and CTA/UTM consistency.

**Varies by campaign:** nothing - this checklist runs the same way every time.
What it catches varies; the check itself doesn't.

**CHECKPOINT 8:**
- Contact details (email, website) consistent across every asset
- Credential line consistent across every asset, and each bio or sign-off
  matching `gps-ai-contact-and-cta-standards` word for word
- Brand colours consistent across every asset
- CTAs and UTM parameters consistent with the campaign's actual destination

*Why this checkpoint exists:* individual stages can each pass their own
checkpoint and still produce a campaign with inconsistencies between assets,
because no single stage's checkpoint looks across the whole set. This stage
is the one that does.

---

### Stage 9 - Publish/Deploy
Manual. Outside skill scope: Mailchimp automation activation (Draft → Active),
announcement email scheduled/sent, Canva export, LinkedIn scheduling, Netlify
deployment if applicable.

**Varies by campaign:** which platforms are actually involved - not every
campaign needs Netlify, for instance.

---

## PARALLELISATION NOTE

Stages 1-5 have real dependencies and should run in the order above - each
one needs the previous one finished. Stages 6 and 7 (carousel, video) do not
depend on Stage 5 or on each other - they depend only on Stage 1 (article)
and, for the carousel's CTA slide, Stage 2 (tool) or Stage 3 (landing page).
They can be built in parallel with Stages 3-5 if capacity allows, rather than
strictly after Stage 5. The numbering above is the recommended default
sequence, not a hard constraint on stages 6-7's timing.

---

## STANDING GAPS SURFACED BY THIS PIPELINE

These are not stage-specific defects - they're gaps in the skill library itself,
found while building the Review Ceiling Model campaign. Listed here so Mode 9
doesn't silently re-encounter them on the next campaign without a decision
having been made.

1. **Canva build workflow - resolved 8 October 2026.** `branded-carousel-generator`
   now has a BUILD mode that owns the Canva build and Checkpoint 6. It follows the
   Canva tool descriptions for tool-specific rules (such as outline review before
   generation), so those rules are not repeated in a GPS-AI skill.
2. **No skill owns email HTML production specifically.** The four Mailchimp
   emails in this campaign (three nurture + one announcement) were built
   directly from GPS-AI voice/brand knowledge, not from a documented HTML
   email template or skill.
3. **Phone number inconsistency - resolved 12 November 2026.** The
   `mailchimp-journey-builder` email footer no longer carries a phone number
   (checked 12 Nov 2026). The phone appears only in the contact skill's
   Summary "About Andrew Cooke" form, or when Andrew asks for it, as that
   skill's phone rule says.
4. **Credential line inconsistency - resolved 12 November 2026** (partly
   fixed 13 August 2026). The rule now (Andrew, 12 Nov 2026): no skill keeps
   its own credential line. Code reads the forms from
   `gps-ai-contact-and-cta-standards` at build time (`gps-ai-document-style-system`
   `scripts/bio.js`; `mailchimp-journey-builder` `scripts/fill_signoff.py` for
   email sign-offs), and text-only skills point to it. The Word, email and
   article skills follow it; several older skills still carry credential
   lines and are fixed as each is next opened (listed in the Skills Changelog
   on Notion, 12 Nov 2026). A new skill that needs Andrew's bio points, never copies.
5. **Mailchimp/ActiveCampaign split - resolved 13 August 2026.** Andrew confirmed
   he uses Mailchimp only and does not use ActiveCampaign. Every ActiveCampaign
   reference across this SKILL.md and `skill-routing.md` has been corrected to
   route through Mailchimp instead (`gps-ai-lead-magnet-builder` +
   `mailchimp-journey-builder`, Classic Automations). `email-sequence-builder` was
   rewritten for Mailchimp on 8 October 2026: it writes sequences that are not
   lead-magnet-triggered (client onboarding, post-meeting and webinar follow-up,
   a content-led series) and hands the build to `mailchimp-journey-builder`.
6. **No tool exists to configure Mailchimp form tags or automation triggers
   from this integration.** Confirmed directly against the connected
   Mailchimp integration's own capability list - tag/trigger configuration on
   forms and landing pages is explicitly out of scope and must be done in the
   Mailchimp app itself, every time, for every campaign.
7. **No GPS-AI brand kit exists in Canva.** See Stage 6 above (`branded-carousel-generator` BUILD mode flags this each time).

---

## WORKED EXAMPLE - The Review Ceiling Model Campaign (13-14 August 2026)

Built out of the order now recommended above (the announcement email and the
landing-page/nurture-sequence reordering were both corrections made *after*
the fact, once the gaps were caught) - listed here in the corrected sequence
for clarity, not the actual build order.

| Stage | Asset | Status | Checkpoint outcome |
|---|---|---|---|
| 1 | Article + LinkedIn posts | Final | Passed |
| 2 | Review Ceiling Self-Check (Word + PDF) | Final | Passed |
| 3 | Landing page copy | Final (v2) | Failed once - v1 written for the wrong platform, superseded |
| 4 | Mailchimp nurture sequence + integration guide | Final | Passed once compliance tags and placeholder flags were added |
| 5 | Initial announcement email (A/B subjects) | Final | Built only after Andrew flagged its absence from the pipeline entirely |
| 6 | LinkedIn carousel (Canva) | Final, three generation rounds | Failed twice (colour drift, placeholder contact text), caught and fixed both times |
| 7 | Video script + Descript narration | Final | Passed |
| 8 | Cross-asset consistency pass | Phase1-Campaign-Audit.md | Found the credential-line and phone-number inconsistencies listed above |
| 9 | Publish/deploy | Not started | Andrew's action from here |

Full asset inventory with file names: see `Phase1-Campaign-Audit.md` from this
campaign's own build (not part of this skill - a one-off audit document,
referenced here as the source for this worked example).
