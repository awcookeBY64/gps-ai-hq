# GPS-AI Audit Template Word Doc Build Pattern — Reference 10

**Added v1.2, 16 August 2026.** Applies when Q1 = "Audit template"
(Section A format: self-assessment with a score, distinct from the
"Diagnostic Tool" type in Reference 09 — an Audit Template is one flat
5-dimension table, one page, no gating tier, no app, no auto-generated
interpretation; a Diagnostic Tool is deeper, can have 1/3/5 dimensions of
5 questions each, and can ship as an interactive app). Use this reference
to build the audit instrument itself as a GPS-AI branded Word document —
the actual asset the landing page's download button points to, not the
landing page or emails that promote it.

**Build this before the landing page and email copy** (SKILL.md Step 4, audit
template bullet, before any landing or email copy). The funnel's promises — headline, value bullets, "N areas,
N minutes" framing, email subject lines — must be written to match a real,
finished instrument. Writing the funnel first and reverse-engineering the
instrument afterwards risks the two disagreeing on what the audit actually
measures.

---

## DEPENDENCIES

Load `docx` + `gps-ai-document-style-system` before building. Use
`brand.js` tokens, `components.js` functions, and `document.js`'s
`createDocument()` / `saveDocument()` — the same pattern Reference 09
Section G uses for the Diagnostic Tool Word doc. There is no dedicated
"instrument table" or "band key" component in `components.js`; build both
with the generic `table()` component using the column conventions below.

---

## DOCUMENT STRUCTURE (fixed order)

1. **Cover** — via `createDocument({title, documentLabel, description,
   date, version, headerLeft, headerRight, children})`. `documentLabel`:
   "Self-Assessment Tool". `description`: one sentence, the outcome the
   score reveals (apply Framework 1's outcome test, not a format
   description).
2. **About this audit** — `h2` + one paragraph, 50 words maximum. What it
   is, that it is self-scored, and the instruction to score honestly
   before showing anyone else.
3. **How to use it** — `h2` + exactly 3 bullets: how to score, answer for
   today not intent, and how to total and find the band.
4. **The five areas** — `h2` + one instrument table (see INSTRUMENT TABLE
   below). Precede it with a one-line note: "Score 2 or 4 if you sit
   between the anchors shown."
5. **Score yourself** — `h2` + one plain instruction line: "Add your five
   scores and divide by 5 to get your average." Never compute or print an
   actual number — this is a static, self-scored document, not the
   interactive app.
6. **What your score means** — `h2` + one band key table (see BAND KEY
   TABLE below).
7. **Three things to do this week** — `h2` + exactly 3 bullets, Framework
   2 style (action verb + specific outcome + qualifier). These apply
   regardless of score — not per-band actions.
8. **Go deeper callout** (`tealCallout`, optional) — if a deeper
   diagnostic tool or app exists for this topic (check Reference 07
   Section E), point to it here. Teal, not amber: this is a positive
   next step, not a warning.
9. **CTA** — `...closingCTA({heading, bodyText})`. Discovery Session
   framing: talking through what the score means for their business, not
   a generic "book a call."
10. **Footer** — automatic via `document.js`. Do not build manually.

No `sectionHeader('01', ...)` numbering — this is a customer-facing lead
magnet, not an internal operations document. Plain `h2` headings only.

---

## INSTRUMENT TABLE

One table, one row per dimension (always 5 — Audit Template is fixed at
5 dimensions; it does not follow the 1/3/5 odd-dimension rule that governs
Diagnostic Tool, which varies dimension count). Four columns:

| Capability area | 1 | 3 | 5 |
|---|---|---|---|

Column widths sum to `b.page.content` (9026 DXA). With a longer first
column: `[2600, 2142, 2142, 2142]`.

- **Capability area** cell: the dimension name plus its question in one
  sentence, e.g. "Error-catching: when AI gets something wrong, does
  anyone catch it before it reaches a client?"
- **1 / 3 / 5** cells: short anchor statements, graded, never binary.
  Column 1 = the concerning end, column 5 = the strong end, column 3 =
  the honest middle (not "sometimes yes sometimes no" — a real
  intermediate state). Apply the same question-framing discipline as
  Reference 09 Section C: concept-specific, never generic, never yes/no.

**Worked example** (The AI Skills Audit, built 16 August 2026, Segment B):
five dimensions — Error-catching, Judgement transfer, Task ownership,
Knowledge circulation, Recovery readiness — each testing a distinct way
AI use can quietly erode capability rather than build it. Use this as the
calibration reference for tone and specificity, not as content to reuse
for a different topic.

---

## BAND KEY TABLE

Three columns, three rows, same band vocabulary as Diagnostic Tool
(Reference 09 Section D) — GPS-AI uses one band system everywhere a score
is produced:

| Band | Average score | What it means |
|---|---|---|
| Aligning | 1.0 to 2.3 | [topic-specific, honest, not flattering] |
| Proving | 2.4 to 3.6 | [topic-specific] |
| Scaling | 3.7 to 5.0 | [topic-specific] |

Column widths: `[1400, 1600, 6026]`. Scoring formula is always the
**average** (sum ÷ 5), never the sum — matches Diagnostic Tool's formula
exactly, so a reader who has seen one GPS-AI scored asset already
understands the next one.

**Write "1.0 to 2.3", never "1.0 – 2.3".** An en dash here is a real,
easy-to-miss brand QA failure (Section V6) — it reads as innocuous
because it is inside a table cell, not body prose, but the dash sweep in
the verification block below still catches it in the extracted text.

Band descriptions must be genuinely differentiated and honest per band —
Aligning should name a real problem, not a softened version of Scaling's
praise. See Reference 02 Section A "Performs poorly when" for Audit
Template: "Score bands are generic (good/okay/needs work)" is an explicit
anti-pattern.

---

## VERIFICATION

Run the full `gps-ai-document-style-system` verification block (that
skill's SKILL.md, "VERIFICATION" section) before delivering: `<w:pgNum/>`
must be 0, `fldSimple` occurrence count (via `grep -o | wc -l`, not
`grep -c` — see that skill's "second trap" note) must be 4 or more, the
Python dash/spelling/buzzword/contact sweep must pass, and every rendered
page must be visually inspected. Table cell text (especially the band key
range column) is a common place for a stray en dash to hide from a quick
skim but not from the automated sweep — trust the sweep over the skim.

---

## WHAT THIS REFERENCE DOES NOT COVER

PDF Guide, Checklist, and Report/Brief (the other three Section A formats
besides Audit Template and Diagnostic Tool) have no equivalent verbatim
build pattern yet. Until one exists, build those from the content brief
directly using `gps-ai-document-style-system` components and Reference 02
Section A's structure description for the relevant format, and flag to
Andrew that the pattern is ad hoc for that format so he can decide whether
it is common enough to formalise the same way.
