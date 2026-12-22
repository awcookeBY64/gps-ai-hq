# The artefact set, per module

Contents: 1 Teleprompter script - 2 Think/Feel/Do arc - 3 Slide outline -
4 Production notes - 5 Companion tool spec - 6 Scenario knowledge checks -
7 Module outro prompt - 8 Production tracker row - Role-level Executive
Briefing - The four-pass review.

Every module in a role stream produces the same eight things. This set is
not this skill's invention - it is `course-production-engine`'s locked
self-paced video blueprint, applied here specifically to a role stream. Do
not add a ninth artefact or drop one because a module feels lighter than its
siblings; consistency across modules (and across role streams) is what lets
Andrew - and anyone he shows the programme to - trust that every module was
built to the same standard without checking each one by hand.

Each of the eight is described below with what it is, why it exists, and
the concrete shape it takes in the CAIO/CDO pilot build, so you have a real
worked example to pattern-match rather than an abstract spec. The pilot's
own framework counts (a four-part standard, four dimensions) are shipped
CAIO content, not a pattern: new frameworks follow `gps-ai-brand-qa`'s
odd-numbers rule.

## 1. Teleprompter script (Descript)

Target: approximately 140 words per minute, 5-6 minutes spoken, roughly 800
words. One `SCRIPT_HEADER` (module code, stream name, target length,
presenter/audience/stage line) followed by 8 slides, each cued
`--- SLIDE N ---` matching the slide outline's 8 slides one-for-one.

**Pacing and pause markers - read this closely.** Andrew has said more than
once that a flat, fast read of a script sounds like a script, not a person.
The fix isn't a note to "add pauses" - it's a literal density of ". . ."
markers written directly into the text, at roughly the density shown below
(taken from CAIO-1, Slide 1, unedited):

> "My name is Andrew Cooke. . . I am a company director, an ISO/IEC 42001
> Lead Implementer, and the Founder and Managing Director of GPS-AI. . .
> Welcome to the Chief AI Officer and Chief Data Officer stream of the
> Executive AI Implementation Programme. . . This stream is built around a
> single truth: . . . every AI system is only as good as the data
> underneath it - . . . and if the CAIO or CDO cannot name who owns that
> data, . . . and cannot prove its quality, . . . the organisation is
> governing the model while ignoring the fuel. . ."

Notice the pattern: a ". . ." after nearly every independent clause, and
sometimes mid-sentence after a lead-in phrase ("a single truth: . . .") or
after a listed item ("whose data is this, . . . is it good enough to make a
decision on, . . ."). This is denser than most people's instinct for
"natural pauses" - if your draft reads fluently as continuous prose with a
pause only at full stops, it is not dense enough. Write pauses at the
grain of a spoken breath, not a written sentence. Before calling a script
done, check it against the excerpt above: count the markers per sentence
and look for any run of more than about a dozen words with no marker; add
one wherever a speaker would need a breath.

Every module's script follows the same 8-slide shape:
- **Slide 1** - open (full credential line on the stream's first module
  only; abbreviated after that), name the stream, state the module's
  organising truth.
- **Slide 2** - the accountability/ownership question this module answers,
  and how it differs from a sibling role's territory (this is where the
  MECE distinction from Step 1 becomes spoken content, not just a planning
  note).
- **Slide 3** - why the board cares: the regulatory/professional anchors,
  named by their specific instrument (for example APRA CPG 235, ISO/IEC
  42001, section 180 of the Corporations Act, a numbered ASIC regulatory
  guide rather than "ASIC guidance"), each date-checked with
  `citation-currency-checker` before use. For the Privacy Act automated
  decision-making reforms, describe what the law actually requires: as at
  October 2026, the 2024 amendments add privacy-policy transparency duties
  for automated decisions from 10 December 2026, and a right to request
  meaningful information about a decision was only agreed in principle for
  a later tranche. Do not claim a "right to an explanation".
- **Slide 4** - the first framework beat (a model, a set of named parts).
- **Slide 5** - the second framework beat (often a standard or test to
  apply against the first beat) - this is commonly the slide flagged in
  production notes as a candidate for a grid/checklist visual.
- **Slide 6** - the companion tool: what it is, how it differs from any
  sibling tool that sounds similar, and its review cadence.
- **Slide 7** - "by the end of this module you will be able to" - three
  concrete capabilities.
- **Slide 8** - the Implementation Log action (specific, named-owner,
  dated) and the handoff line to the next module in the stream.

## 2. Think/Feel/Do delivery arc

A table, one row per beat (Hook, Situation, Beat 1, Beat 2, Beat 3, Close -
matching the script's slide groupings), three columns: what the viewer
*thinks* at that point, what they *feel* (one word plus a short clause -
"Equipped", "Confident", "Ready", "Accountable"), and what they *do*
immediately after (a concrete, small, checkable action - "Draft the domain
list," "Rate the highest-use data domain against the four-part standard").
This is a directing tool, not filler: if a beat's "do" column is vague, the
script for that beat is probably vague too, and it's worth revising the
script rather than papering over it in the arc.

## 3. Slide outline (for Gamma)

Exactly 8 slides, numbered 1-8, matching the script's `--- SLIDE N ---`
cues one-for-one. Each slide gets a colour tag (`DARK`, `WHITE`, or
`AMBER`) and 2-5 bullet points of on-slide text (not a transcript of the
spoken words - the slide text is a skeleton the speech fills in).

The locked colour pattern is a sandwich, not a free choice per slide:

```
1  DARK    section  (title/cover)
2  WHITE   content
3  WHITE   content
4  WHITE   content
5  AMBER   activity (the standard/test slide - marked "ACTIVITY:" in a bullet)
6  WHITE   content
7  WHITE   content
8  DARK    section  (close/action)
```

Slide 5 is deliberately the amber "activity" slide in every module built so
far - it's where the framework becomes something the viewer does right now
("rate your highest-use domain against all four now"), not just something
they learn. Keep this pattern; it gives the programme a consistent rhythm a
viewer starts to recognise across modules.

## 4. Production and speaker notes

A short paragraph, not a form: filming setup (standard is talking head,
navy GPS-AI backdrop, slide transitions at each `--- SLIDE X ---` cue),
which slide(s) are strong candidates for a structured visual insert in the
Gamma editor post-generation, whether this is the stream's first module
(full credential sign-off needed) or a later one (abbreviated), and any
call-to-action specific to this module's close.

## 5. Companion tool spec

A structured brief the tool-building step (Step 5's `build_tool.py`) turns
into a branded document. Capture, per tool: `tool_name`, `tool_type` (e.g.
"Charter / Ownership Standard", "Register", "Scorecard"), `purpose` (2-4
sentences - what it is, and explicitly how it differs from any
similarly-named sibling tool), `when` (the trigger/cadence for using it),
`who` (the accountable role, plus any contributing roles), `what_next`
(what happens with the completed tool - who it's presented to, what
escalates), `board_prompt` (a single question a director can ask
management using this tool), and `output_filename` (the exact filename per
`references/04-file-naming-and-folder-structure.md`).

The tool document itself is longer than this spec - it has its own
sections (typically a purpose statement, a structured register/table
matching the module's framework, a rating or scoring scale, a review
cadence, and a board-prompt callout). `references/03-brand-and-document-types.md`
covers the visual template; the content of each section is a judgement
call specific to that module's framework, which is why `build_tool.py`
consumes a generic block-list rather than hardcoding table shapes - see
`references/05-content-schema.md`.

## 6. Scenario knowledge checks (3 per module)

Exactly three per module, each with the shape: a title ("Check 1 of 3 -
[short label]"), a scenario (2-5 sentences describing a specific,
plausible executive situation - never an abstract definition question),
four lettered options (A-D) where **exactly one** is correct, and a
rationale (2-4 sentences explaining why the correct answer is right and,
where useful, why the nearest wrong answer is tempting but insufficient).

These are **application-based, not recall-based** - the test is never "what
does the four-part standard stand for," it's "here is a data domain with
these specific characteristics, which dimension is failing and what should
the CAIO/CDO actually do." If you can answer a draft knowledge check
without having watched the module - just from general business judgement -
it's testing the wrong thing; rewrite it to require the module's specific
framework.

Pass threshold: 2 of 3 correct. Retakes are unlimited - the check is a
comprehension gate, not a scored assessment, so the questions can (and
should) be specific enough to actually require having understood the
module, without worrying about penalising a genuine misread on one
question.

## 7. Module outro prompt

The single Implementation Log action from the script's final slide,
captured separately as structured data: `action` (the exact instruction,
matching the spoken line), `owner_note` (what "named owner" means
concretely for this action - reject "the data team" as an owner, insist on
a person), `priority` (e.g. "Do now - pre-condition for CAIO-2" - state
what this action blocks or unblocks), and `log_row` (the stream/module/column
reference for where this lands in the Implementation Log).

## 8. Production tracker row

Minimal: `module` (code) and `title` (full module title). This feeds the
Stream Production Package's summary table - keep it terse, it's a lookup
row, not a description.

## Role-level Executive Briefing (role-scoped, not module-scoped - built by default)

Not one of the eight per-module artefacts, but a standard part of every
complete role stream this skill builds - built alongside the three modules
by default, the same way the CRO stream's briefing was added once this
became the standing pattern (the CAIO/CDO briefing came first, as a
separate request, and the process used to build it is what got captured
here). It's a standalone document spanning all three modules of the role -
see `references/03-brand-and-document-types.md` for its distinct visual
template and structure, and treat the ED3 module-level briefing
(`GPSAI_ExecAI_ED3_ExecutiveBriefing_v1_0.docx`) as the base pattern, scaled
up from one module's content to a role's three. Skip it only if Andrew
explicitly asks for module-level artefacts alone.

## The four-pass review

Run this against your own drafted content before building anything (Step
4). Each pass has a distinct job - don't collapse them into one
read-through, because each is looking for a different failure mode that
the others will miss:

1. **Source fidelity.** Does every regulatory or professional anchor named
   in the script, briefing, or tool actually say what you've claimed it
   says? Is anything asserted as current that you haven't verified with
   `citation-currency-checker` (a live source, not memory) is still in
   force? This pass catches confident but wrong claims - the most damaging failure mode for a governance-branded
   programme, because it undermines the whole "evidence over assurance"
   position the content argues for.

2. **Governance and domain precision.** Is the accountability distinction
   between this role and its siblings actually held throughout - not just
   stated once in Slide 2, but consistent through the tool spec, the
   knowledge checks, and the briefing? Are the scenario knowledge checks
   genuinely testing this module's specific framework rather than generic
   business judgement? This pass catches drift - content that starts
   precise and gets vaguer as it goes.

3. **House style.** British English, banned words, signature phrases used
   exactly, and hyphens rather than em or en dashes, all as set by
   `gps-ai-brand-qa` (the owner of those lists). No bold-for-emphasis
   inside body prose (bold is reserved for headings, table headers, and
   specific labelled callouts - not for emphasising a phrase mid-sentence).
   `qa_checks.py` mechanises part of this pass in Step 6 - do it here
   first by eye so you fix things once, not twice.

4. **Fresh-eyes MECE.** Read the whole module - script, arc, tool, briefing
   section - as if you are seeing this role stream for the first time,
   with no memory of Step 1's discovery work. Does anything still read as
   overlapping a sibling role's territory? Does any sentence sound like it
   could have been lifted from another stream with only the role name
   changed? This pass is deliberately done last and deliberately asks you
   to forget your own reasoning from Step 1 - the point is to catch
   whether the *distinction* actually reads on the page, not just whether
   you can explain it if asked.

Record what each pass found and fixed as you go - this becomes the
Four-Pass Review Log section inside the Stream Production Package document
(see the COO and CTO/CDO packages for the exact log format to match).
