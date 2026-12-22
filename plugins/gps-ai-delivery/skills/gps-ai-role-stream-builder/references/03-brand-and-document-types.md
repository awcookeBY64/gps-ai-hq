# Brand tokens and the three document templates

Contents: Design tokens - Template A (Stream Production Package, Tool docs)
- Template B (Lesson docs) - Template C (Executive Briefing) - Contact and
copyright values - The OOXML page-number bug.

Role stream documents use three genuinely different visual structures,
each reverse-engineered from a real shipped file. These templates are the
shipped role stream look, kept deliberately: `gps-ai-brand-qa` lists role
stream documents as a named exception and checks them against this file,
while still checking voice, British English, banned words, signature
phrases and dashes in full. `gps-ai-document-style-system` is the house
standard for other GPS-AI Word documents; do not restyle a role stream to
it. `scripts/gpsai_brand.py` implements all three templates; this file
explains which template each output uses and why, so you can tell at a
glance whether a document matches the shipped look.

## Design tokens (shared across all three templates)

```
NAVY      #1F3864   primary brand colour - headers, header/footer bands, H1/H2
TEAL      #007C8A   secondary accent - programme line, H2 in some templates, links
AMBER     #F5A623   highlight accent - title-cell text, dividers, the AMBER slide
BODY      #2D3748   default body text (stream package / tool docs)
LESSON_TEXT #222222 body text specifically in Lesson docs (slightly darker/plainer)
SECONDARY #64748B   de-emphasised text
SLATE     #44546A   running header/footer text in the Executive Briefing template
DANGER    #C0392B   danger red: the INTERNAL PRODUCTION DOCUMENT label
PROBLEM   #B91C1C   status: red/high/fail
WARNING   #92400E   status: amber/medium/conditional
SUCCESS   #047857   status: green/low/pass
CALLOUT_FILL #EAF0F8  callout box background (briefing template)
LIGHT_FILL #EEF2F6    callout box background (stream package / tool template)
```

The three status colours are the GPS-AI status set, owned by
`gps-ai-html-design-system` Section 4 (Andrew, 13 Nov 2026); the rest of this
look stays the role stream's own.

Font is Calibri throughout, no exceptions. Body text is typically 10.5pt;
table cell text 9-9.5pt; H1 15-17pt; H2 11-13pt.

## Template A - internal navy header-band (Stream Production Package, Tool docs)

Used by: the Stream Production Package and every Tool doc.

A 3-cell table in the page header, all three cells shaded navy
(`#1F3864`), zero visible borders (borders are drawn but set to width 0/white
so python-docx's default table border doesn't leak through):

```
[ GPS-AI                    ]  [        TITLE (amber)        ]  [ CODE  v1.0 ]
[ programme line (teal, 9pt)]  [       (white bg, centred)   ]  [ (white, right) ]
```

Cell 1 (left, ~5.6cm): "GPS-AI" in white bold 14pt, then a second paragraph
with the programme line in teal 9pt. Cell 2 (centre, ~8.0cm): the document
title in amber bold 15pt, centred. Cell 3 (right, ~3.4cm): the doc code and
version (e.g. "CAIO-1 v1.0") in white 9pt, right-aligned.

The footer is a single navy cell spanning the page width, three centred
white 8.5pt lines: presenter/org credential line, contact line, copyright
line.

Body content uses `h1` (navy, 16pt), `h2` (teal, 12.5pt; the Lesson docs
pass navy explicitly), `h3` (navy, 11pt), `body` (2D3748,
10.5pt), `bullet`, `rule` (a thin horizontal divider between sections -
used heavily to break up long documents into scannable blocks), `field_table`
(navy label cells, zebra-striped value cells - used for the metadata block
at the top of each artefact section), `data_table` (navy header row,
zebra body - used for the knowledge-check option lists, tracker tables,
review logs), and `callout_box` (light-fill, navy border, optional bold
title - used for the Implementation Log prompt and any pull-quote style
emphasis).

## Template B - plain document (Lesson and Knowledge Check docs)

Used by: every `..._Lesson_and_KnowledgeCheck_v1_0.docx`.

No header, no footer, no navy band at all. This is deliberate - the Lesson
doc is meant to read as plain instructional content a learner scrolls
through, not a branded cover artefact. Body text uses `LESSON_TEXT`
(`#222222`), slightly darker/flatter than the `BODY` token used elsewhere,
which is part of why this template reads differently even though it shares
the same H1/H2 styling (navy, bold).

Structure is a fixed sequence of `h2`-headed sections, each closed with a
`rule()` divider: module introduction, "In this module" (outcomes as
bullets), "Your resources" (a short paragraph naming the companion tool and
what it does), "Executive AI Implementation Log prompt" (a `callout_box`
with the outro action, priority, status, and target-date fields as blank
prompts for the learner to fill in), "Glossary" (bulleted term/definition
pairs), "Leadership Takeaway" (a single closing paragraph), "Knowledge
check call to action" (states the 2-of-3 threshold and unlimited retakes),
and "Next step" (points to the next module, or notes the stream is
complete on the final module).

After a `page_break()`, the Knowledge Check section follows on a new page:
an H1, a short settings line, then each of the three scenario checks
rendered as a `callout_box` (titled "Check N of 3 - [label]") containing
the scenario, the four lettered options, the correct answer, and the
rationale. This is explicitly marked "(draft for review)" in the H1,
because the actual LMS-hosted knowledge check will be built from this
content by whatever platform hosts the course - this document is the
content source, not the final interactive artefact.

## Template C - cover page + running header/footer (Executive Briefing)

Used by: the role-level Executive Briefing only (`..._ExecutiveBriefing_v1_0.docx`).

This is the most structurally different of the three, and the fiddliest to
get right, because Word's first-page-different header/footer behaviour has
to be set up correctly or the cover page ends up either duplicating the
running header or the running header never appears at all.

The mechanism: `section.different_first_page_header_footer = True`, then
explicitly clear `section.first_page_header` and `section.first_page_footer`
paragraphs (leave them genuinely blank - the cover page has no header or
footer at all), then set `section.header` and `section.footer` (which
apply from page 2 onward) to the running header/footer content. Do this in
that order - clear the first-page header/footer *after* setting
`different_first_page_header_footer = True`, and set the running
header/footer via `header.is_linked_to_previous = False` before writing
into it, exactly as `gpsai_brand.py`'s `add_branded_header`/`add_branded_footer`
do for Template A. Getting the order or the `is_linked_to_previous` flags
wrong is the most common way this template silently reverts to Word's
default "same header everywhere" behaviour.

**Page 1 (cover)**, all centred, no header/footer:
```
TITLE_LABEL       (teal, bold, 11pt, caps)   e.g. "EXECUTIVE BRIEFING | COMPANION TO..."
TITLE_MAIN        (navy, bold, 24pt)          e.g. "Own the Layer Beneath the Model"
TITLE_SUB         (slate, 13pt)               subtitle
[an amber top-border divider paragraph, 12pt weight]
SIGNATURE_LINE    (navy, italic, 11pt)        "AI is 20% technology, 80% psychology."
CLUSTER_LINE      (slate, 10.5pt)             stream/module/stage summary line
FOOTER_BRAND_LINE (slate, 10.5pt)             "GPS-AI | gps-ai.com.au"
```
followed by a page break.

**Page 2 onward (running header/footer)**:
- Header: single line, slate 9pt, left-aligned by default -
  `"GPS-AI | Executive AI Implementation Programme"` (or the relevant
  programme name).
- Footer: two centred slate 8pt lines - contact line, then a copyright/programme
  line.

The signature line is `gps-ai-brand-qa`'s philosophy line and must match
its wording exactly.

**Body sections** use this template's own `h1` (navy 13pt bold, with an
8pt teal bottom border - visually distinct from Template A/B's borderless
H1), `h2` (navy 11.5pt bold, no border), `body`, `checkbox()` (a hanging-indent
paragraph starting with a "☐" character, used for every self-assessment
and team-question item - never a Word list style, because the checkbox
character needs to render identically regardless of the list-numbering
settings in whatever Word version opens the file), `callout_box(title,
lines)` (teal-bordered, `CALLOUT_FILL` background, bold navy title line -
used for "The stakes in one sentence" and "The sharp question"), and
`anchors_table(rows)` (a two-column navy-header table specifically for the
Regulatory Anchors section, first column bold on its first line to let a
multi-line anchor name and its module tag stack in one cell).

The fixed section order (matching the ED3 pilot and the CAIO/CDO build) is:
The Gist, Why This Matters to You (with the stakes callout), The Regulatory
Anchors, Your Governance Obligation, Self-Assessment: Are You Ready?, The
Question in Both Directions (board question callout, then team questions),
Cascading This to Your Team, Your Action Plan (This week / This month /
This quarter, each mapped to a specific module in the stream), Your
Evidence Trail, and a closing disclaimer callout followed by the credential
lines. Keep this order - it's the structure Andrew approved for the
CAIO/CDO briefing after an explicit outline-first step, and matching it
means a reader who's seen one role's briefing already knows where to find
things in the next one.

## Contact and copyright values

`gps-ai-contact-and-cta-standards` owns the contact details and title
("Founder & Managing Director, GPS-AI"). The copies in
`scripts/gpsai_brand.py` (`CONTACT_NAME`, `CONTACT_LINE`) and in the briefing's `credential_line_2` and
`running_*` fields must match it; if they differ, that skill wins.
Andrew's written credentials are never copied: the production package's
sign-offs and the briefing's sign-off use the Medium bio, read at build
time by `gpsai_brand.medium_bio()` (Node needed). Spoken introductions in
the video scripts are voice, not a bio form (Andrew, 13 Nov 2026). Templates A and C (Template B has no
footer) use the contact skill's copyright default, "© Andrew Cooke [year]",
exactly as written there, with nothing added to the line itself: no comma
and no "All rights reserved." (Andrew, 13 Nov 2026). Template A named
GPS-AI as the owner, followed by "All rights reserved.", before then, so
documents built or reissued from 13 November 2026 carry the new line and
files already delivered keep theirs. `gpsai_brand.copyright_line()` reads
the line from the contact skill at build time (the build stops if it cannot).
The briefing footer's `running_footer_right` must start with the same line,
followed after a pipe by the programme name only, for example "© Andrew Cooke 2026  |  GPS-AI Executive AI Implementation Programme" (Andrew, 13 Nov 2026: the company name no longer sits beside the copyright line, so it cannot read as a second owner); the build drops the comma from an
older stream.json and stops if the field starts any other way. The year is
the current year in Perth, worked out at build time, never typed. The phone number stays out of
these documents (the contact skill's phone rule).

## The OOXML page-number bug - check for it every time

If any document type in this skill ever needs a page number (none of the
three pilot templates currently render one, but a future variant might),
do **not** use python-docx's `PageNumberElement({})` convenience call - it
places a bare `<w:pgNum/>` element outside any `<w:r>` run, which is
invalid OOXML. LibreOffice tolerates it and renders fine, which is exactly
why this bug is dangerous: it looks correct in every check you're likely
to run in this environment, and only breaks when a real person opens the
file in actual Microsoft Word, where it can corrupt the document.

Use `gpsai_brand.add_page_number_field()` (a `<w:fldSimple>` with `PAGE`
inside a proper `<w:r>`) instead. `scripts/qa_checks.py` counts every
`<w:pgNum` occurrence in the document's XML parts, inside a run or not,
and fails the check if it finds any; none of the current templates should
contain one, so treat any hit as something to inspect. Run it on every
document you build.
