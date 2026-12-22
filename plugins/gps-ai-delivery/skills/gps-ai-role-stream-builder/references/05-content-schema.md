# The stream.json content schema

Contents: Top level - `stream_package` - `programme` - Each entry in
`modules` - Tool doc blocks - `executive_briefing` - A minimal worked
skeleton.

The build scripts in `scripts/` are deliberately dumb - they assemble and
brand whatever content you put in this JSON file, with no judgement about
whether a knowledge check is testing application versus recall or whether
a regulatory citation is still current. All of that judgement happens
while you draft the content (Step 3) and review it (Step 4), before any of
it goes into this file. Do not try to have a script generate prose from a
short description; write the actual sentences yourself, then structure
them into this shape.

Write one `stream.json` per role stream. Everything below is required,
including `executive_briefing` - it is a standard part of every role
stream this skill builds, not an optional extra (see SKILL.md Step 3 and
Step 5). Omit it only if Andrew has explicitly said he wants module-level
artefacts alone this time.

## Top level

```json
{
  "programme": { ... },
  "stream_package": { ... },
  "modules": [ { ... }, { ... }, { ... } ],
  "executive_briefing": { ... }   // built by default - see note above
}
```

## `stream_package`

Cover-page and back-matter content for the Stream Production Package -
the one document that ties all three modules together with a stream-level
summary and the four-pass review log. Everything here is written once you
have all three modules finished, since the review log and MECE summary
need the whole stream in view.

```json
{
  "stream_title": "CAIO / CDO Stream Production Package",
  "stream_subtitle": "Data and AI Value Ownership | Three Modules | All Eight Artefacts",
  "build_tag": "W4 Role Streams | Four-pass reviewed | July 2026",
  "module_summary_rows": [
    ["CAIO-1", "Data Governance and Quality: Building the Data Asset AI Can Be Trusted On", "AI Data Governance and Stewardship Charter"],
    ["CAIO-2", "...", "..."],
    ["CAIO-3", "...", "..."]
  ],
  "intro_paragraph": "This production package delivers all 24 artefacts (8 per module x 3 modules) for ...",
  "summary_rows": [
    ["Modules", "CAIO-1 | CAIO-2 | CAIO-3"],
    ["Artefacts", "Eight per module: Script, Arc, Slides, Notes, Tool, Checks, Outro, Tracker row"],
    ["Stream theme", "..."],
    ["Signature tools", "..."],
    ["Relationship to sibling stream(s)", "MECE by design. ... Neither stream repeats the other's register."],
    ["Board maps to", "Board V7, V11 (CAIO-1); V15, V5 (CAIO-2); V19, V16 (CAIO-3)"]
  ],
  "review_log": [
    ["Pass 1", "Source fidelity", "Verified all regulatory anchors ... against the master library ..."],
    ["Pass 2", "Governance precision", "Confirmed the role's implementation function is held distinct from the board's oversight role throughout ..."],
    ["Pass 3", "British English and house style", "Applied \"organisation,\" \"realise/realisation,\" ... Confirmed pause markers (. . .) applied consistently ..."],
    ["Pass 4", "Fresh-eyes MECE check", "Confirmed each module covers distinct territory with no overlap ... Confirmed no overlap with the existing [sibling] stream ..."]
  ],
  "version_log_row": ["CAIO-PKG", "CAIO/CDO Stream Full Production Package - All 24 Artefacts", "v1.0", "July 2026", "GPS-AI"]
}
```

Write `review_log` as real, specific prose describing what you actually
checked and found in Step 4 - not a template restating the four pass
names. `references/02-artefact-set-spec.md`'s four-pass section explains
what each pass is looking for; this is where that work gets written down
for the record.

## `programme`

```json
{
  "programme_name": "Executive AI Implementation Programme",
  "filename_prefix": "GPSAI_ExecAI",
  "role_code": "CAIO",
  "role_folder_name": "CAIO-CDO",
  "stream_name": "CAIO / CDO Role Stream",
  "stream_theme_short": "Data and AI Value Ownership"
}
```

`filename_prefix` and `role_folder_name` come straight out of
`references/04-file-naming-and-folder-structure.md` - resolve them during
Step 1 discovery, don't invent them here.

## Each entry in `modules` (exactly 3, in ALIGN/PROVE/SCALE order)

```json
{
  "module_code": "CAIO-1",
  "module_title": "Data Governance and Quality: Building the Data Asset AI Can Be Trusted On",
  "stage": "ALIGN",
  "clarity": "R - Reinforce Governance",
  "board_maps": "Board V7 (Why AI Risk Is Categorically Different); V11 (The AI Governance Standard - ISO/IEC 42001)",

  "script_header": {
    "target": "approx. 140 wpm | 5-6 minutes | approx. 800 words",
    "presenter": "Andrew Cooke | Audience: C-suite executives, CAIO, CDO | Stage: ALIGN"
  },
  "script_slides": [
    ["SLIDE 1", "My name is Andrew Cooke. . . I am a company director, . . . ..."],
    ["SLIDE 2", "..."],
    ["SLIDE 3", "..."],
    ["SLIDE 4", "..."],
    ["SLIDE 5", "..."],
    ["SLIDE 6", "..."],
    ["SLIDE 7", "..."],
    ["SLIDE 8", "..."]
  ],

  "arc_rows": [
    ["Hook (Slide 1)", "think text", "feel text", "do text"],
    ["Situation (Slides 2-3)", "...", "...", "..."],
    ["Beat 1 - The Framework (Slide 4)", "...", "...", "..."],
    ["Beat 2 - The Standard (Slide 5)", "...", "...", "..."],
    ["Beat 3 - The Charter (Slide 6)", "...", "...", "..."],
    ["Close (Slides 7-8)", "...", "...", "..."]
  ],

  "slide_outline": [
    ["1", "DARK", "Data Governance and Quality", ["Subtitle: ...", "CAIO-1 | GPS-AI ..."]],
    ["2", "WHITE", "Ownership, Not Architecture", ["...", "...", "...", "..."]],
    ["3", "WHITE", "Why the Board Cares", ["...", "...", "...", "..."]],
    ["4", "WHITE", "The Data Domain Stewardship Model", ["...", "...", "...", "..."]],
    ["5", "AMBER", "The Data Quality Standard", ["...", "...", "...", "ACTIVITY: ..."]],
    ["6", "WHITE", "The AI Data Governance and Stewardship Charter", ["...", "...", "...", "..."]],
    ["7", "WHITE", "By the End of This Module", ["...", "...", "..."]],
    ["8", "DARK", "Your CAIO-1 Implementation Log Action", ["...", "...", "...", "..."]]
  ],

  "production_notes": "Standard CAIO/CDO stream filming setup. Talking head, navy GPS-AI backdrop. ...",

  "tool_spec": {
    "tool_name": "AI Data Governance and Stewardship Charter",
    "tool_type": "Charter / Ownership Standard",
    "purpose": "This tool is a structured charter naming the organisation's data domains, ...",
    "when": "When establishing or refreshing the organisation's data governance model, and quarterly ...",
    "who": "CAIO or CDO, with a named steward nominated from each business domain; ...",
    "what_next": "Present the completed charter to the AI Council as the ownership layer beneath ...",
    "board_prompt": "Use this charter to open a conversation about data ownership at your next board meeting. ...",
    "output_filename": "GPSAI_ExecAI_CAIO1_DataGovernanceStewardshipCharter_v1_0.docx",
    "blocks": [ /* see "Tool doc blocks" below - this is what actually renders the doc body */ ]
  },

  "knowledge_checks": [
    {
      "title": "Check 1 of 3 - Ownership Versus Architecture",
      "scenario": "A CDO tells the board that ...",
      "options": [
        ["A", "There is no gap - ...", false],
        ["B", "The gap is that a technical inventory ...", true],
        ["C", "The gap is minor - ...", false],
        ["D", "The gap should be closed by ...", false]
      ],
      "rationale": "A system-level inventory of data sources answers a different question ..."
    }
    // exactly 3 of these per module
  ],

  "outro": {
    "action": "Name the accountable steward for your three highest-use data domains and rate each domain's current quality against the four-part standard.",
    "owner_note": "Named domain steward per data domain - not \"the data team\"",
    "priority": "Do now - pre-condition for CAIO-2",
    "log_row": "CAIO/CDO Stream | CAIO-1 | Implementation Action column"
  },

  "lesson_extra": {
    "glossary": [
      ["Data domain", "A grouped category of organisational data ..."],
      ["Data steward", "The named individual - not a team - accountable for ..."]
    ],
    "module_intro": "This stream is built around a single truth: ...",
    "takeaway": "Stewardship without a quality bar is just an org chart. ...",
    "next_step": "Continue to the knowledge check, then to Model Risk, Bias and Explainability."
  },

  "tracker_row": {
    "module": "CAIO-1",
    "title": "Data Governance and Quality: Building the Data Asset AI Can Be Trusted On"
  }
}
```

Field-by-field notes worth flagging:

- `script_slides` must have exactly 8 entries, in `SLIDE 1`...`SLIDE 8`
  order, matching `slide_outline`'s 8 entries one-for-one (same subject
  per slide number). `build_stream_package.py` and `build_lesson.py`
  assume this 1:1 mapping; a mismatch won't error, it'll just produce a
  document that reads wrong.
- `arc_rows` groups slides into beats (Hook / Situation / Beat 1-3 /
  Close) - it does not need one row per slide, six rows covering eight
  slides is the established pattern (see the worked CAIO-1 example above,
  where Situation covers slides 2-3 and Close covers 7-8).
- `slide_outline` colours: only `"DARK"`, `"WHITE"`, `"AMBER"` are valid,
  and the sandwich pattern (`DARK, WHITE, WHITE, WHITE, AMBER, WHITE,
  WHITE, DARK`) is the locked pattern from `references/02-artefact-set-spec.md`
  - don't vary it per module without checking with Andrew first.
- `outro.action` must be the same instruction (near-verbatim) as what
  Slide 8 of `script_slides` says aloud - these two fields are written
  once conceptually and then split across the JSON, they should never
  drift apart.
- `lesson_extra.module_intro` is a condensed narrative version of Slides
  1-3 for the Lesson doc, not a copy-paste of the script (the script has
  pause markers and spoken cadence; the lesson doc is read prose).
- `tracker_row` holds the two keys `build_stream_package.py` reads:
  `module` (the module code) and `title` (the full module title, which the
  script shortens to 40 characters in the tracker table). Both normally
  repeat `module_code` and `module_title`; if the key is missing the script
  falls back to those two fields.
- Regulatory claims anywhere in the JSON (script slides, knowledge checks,
  `regulatory_anchors`) name the specific instrument and are date-checked
  with `citation-currency-checker` before use. Example: the Privacy Act
  automated decision-making reforms add privacy-policy transparency duties
  for automated decisions from 10 December 2026; a right to request
  meaningful information about a decision was only agreed in principle for
  a later tranche (as at October 2026; check with
  `citation-currency-checker` before use). Do not describe them as a
  "right to an explanation".

## Tool doc blocks

Each tool doc's actual content body is a list of typed blocks under
`tool_spec.blocks`, rendered in order by `build_tool.py`. This exists
because every module's tool has a genuinely different internal shape (a
charter's domain table looks nothing like a scorecard's value-tracking
table) - rather than hardcoding a bespoke script per tool as the CAIO
pilot build did, describe the shape declaratively:

```json
"blocks": [
  {"type": "heading", "text": "Purpose"},
  {"type": "body", "text": "..."},
  {"type": "heading", "text": "Data Domain Register"},
  {"type": "table", "headers": ["Domain", "Steward", "Classification", "Linked AI Systems"],
   "rows": [["Customer", "", "", ""], ["Financial", "", "", ""]]},
  {"type": "heading", "text": "Quality Standard Rating"},
  {"type": "table", "headers": ["Domain", "Accuracy", "Completeness", "Timeliness", "Lineage", "Overall"],
   "rows": [["Customer", "", "", "", "", ""]]},
  {"type": "callout", "title": "Board prompt", "lines": ["Use this charter to open a conversation ..."]},
  {"type": "body", "text": "Review cadence: quarterly, owned by the CAIO/CDO."}
]
```

Supported block types: `heading` (renders as `h2`), `subheading` (`h3`),
`body` (a paragraph), `bullets` (a list of strings, one `bullet()` each),
`table` (headers + rows, rendered with `data_table`), `field_table` (list
of `[label, value]` pairs, rendered with `field_table`), and `callout`
(title + lines, rendered with `callout_box`). Leave data-entry table cells
empty (`""`) - the tool is a template the executive fills in, not a
worked example with invented numbers.

## `executive_briefing` (role-level, built by default)

```json
{
  "title_label": "EXECUTIVE BRIEFING  |  COMPANION TO THE CAIO/CDO ROLE STREAM",
  "title_main": "Own the Layer Beneath the Model",
  "title_sub": "Data Governance, Model Assurance and Portfolio Value: The CAIO/CDO Mandate",
  "signature_line": "AI is 20% technology, 80% psychology.",
  "cluster_line": "CAIO/CDO Role Stream | Modules CAIO-1, CAIO-2, CAIO-3 | Stage arc: ALIGN → PROVE → SCALE",
  "gist": ["paragraph 1", "paragraph 2"],
  "why_this_matters": ["paragraph 1", "paragraph 2"],
  "stakes_title": "The stakes in one sentence",
  "stakes_text": "...",
  "regulatory_anchors": [
    ["Data risk and ownership\n(CAIO-1)", "APRA's Prudential Practice Guide CPG 235 ..."],
    ["Fairness, bias and explainability\n(CAIO-2)", "..."],
    ["Strategy evaluation and value\n(CAIO-3)", "..."]
  ],
  "governance_obligation": ["paragraph 1", "paragraph 2"],
  "self_assessment_intro": "Answer honestly, before you look at the tools. ...",
  "self_assessment": ["question 1", "question 2", "question 3", "question 4", "question 5", "question 6"],
  "board_question": "Who owns our data, can we prove our AI decisions are fair, ...",
  "board_question_explainer": "This is the composite question ...",
  "team_questions": ["question 1", "question 2", "question 3"],
  "cascade_intro": "...",
  "cascade_checks": ["check 1", "check 2", "check 3"],
  "cascade_closing": "...",
  "action_plan": [
    ["This week", "Name the accountable steward for your three highest-use data domains ... (CAIO-1)."],
    ["This month", "... (CAIO-2)."],
    ["This quarter", "... (CAIO-3)."]
  ],
  "evidence_intro": "...",
  "evidence_checks": ["...", "...", "..."],
  "evidence_closing": "...",
  "disclaimer": "This document supports management's own governance practice and is not a substitute for independent legal or regulatory advice. ...",
  "credential_line_2": "andrew.cooke@business-gps.com.au   gps-ai.com.au   Bunbury / Perth, Western Australia",
  "running_header": "GPS-AI  |  Executive AI Implementation Programme",
  "running_footer_left": "andrew.cooke@business-gps.com.au  |  gps-ai.com.au",
  "running_footer_right": "© Andrew Cooke {year}  |  GPS-AI Executive AI Implementation Programme"
}
```

`action_plan` should map each of its three entries to a specific module
code (as shown), so the briefing's action plan and the stream's actual
three modules stay obviously linked. `regulatory_anchors` should have one
row per module for a 3-module stream, same rule.

`signature_line` is `gps-ai-brand-qa`'s philosophy line, copied exactly.
There is no credential line in the JSON: the briefing's sign-off is built
from `gpsai_brand.py` (name and title) and the Medium bio from
`gps-ai-contact-and-cta-standards` Section 2, read at build time through
`gps-ai-document-style-system` `scripts/bio.js` (Andrew, 13 Nov 2026); an
old `credential_line_1` is ignored. `credential_line_2` and
`running_footer_*` copy the contact details from that skill (no phone
number); if they differ, that skill wins. `running_footer_right` must start with the copyright default from that skill,
"© Andrew Cooke {year}", with nothing added to it (the build stops
otherwise). Write `{year}` where the copyright
year goes: `build_executive_briefing.py` replaces it with the current year
in `credential_line_2` and the `running_*` fields, so no year is typed by hand.

The six `self_assessment` questions in the CAIO example are shipped
content. For any new content, follow `gps-ai-brand-qa`'s odd-numbers rule
(3, 5 or 7 items).

## A minimal worked skeleton

`assets/example_stream.json` in this skill folder is a trimmed real
example (the CAIO/CDO stream, content shortened for size) - copy its
structure rather than building `stream.json` from this spec alone. Read it
alongside this file before drafting your own. Copy its structure, not its
framework counts: the four-part standard, four dimensions and six
self-assessment questions are shipped CAIO content, and new content
follows `gps-ai-brand-qa`'s odd-numbers rule.
