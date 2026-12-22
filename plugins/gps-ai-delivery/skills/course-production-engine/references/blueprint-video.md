# Blueprint: Self-paced video programme (locked reference standard)

This is the first locked blueprint, reverse-engineered from the proven GPS-AI Board AI and Executive
AI programmes and their EA1 locked pilot. It is also the worked example of the blueprint
specification format that every other blueprint follows. When producing a self-paced video course,
follow this file.

**Revision note (25 August 2026):** the slide sandwich, the delivery arc, and the review methodology
were reworked from even-numbered to odd-numbered structures, following the Commercial Clarity CC1-M1
pilot review. This is now the engine-wide default for every course built on this blueprint, not a
course-specific override. Superseded values are struck through in the change log at the foot of this
file for traceability.

Contents:
- A. Blueprint specification format (applies to all blueprints)
- B. Video blueprint at a glance
- C. Programme structure conventions
- D. The per-module artefact set (eight artefacts, locked)
- E. Production specifications
- F. House standards (locked)
- G. Validation checklist
- H. Gates
- I. Routing map
- J. Definition of done

---

## A. Blueprint specification format (applies to all blueprints)

Every blueprint, present and future, is defined by the same fields so the engine treats them
uniformly. To add a new blueprint, create a reference file with these fields and one routing entry;
the orchestrator does not change.

1. Name and description: the course type and when to use it.
2. Definition of done: what finished looks like, for the course and for a module.
3. Artefact set: the fixed list of artefacts per module and per course.
4. Standards: the quality and house standards specific to this type.
5. Validation checklist: the programmatic and review checks for each artefact.
6. Gates: soft quality gates and any hard STOP gates, with pass conditions.
7. Routing map: which skill or module produces each artefact.
8. Structure and pathways: clustering, sequencing, learner pathway patterns.

The brand pack supplies all colours, fonts, contact details and house-style specifics. The blueprint
references roles (for example a dark section slide, an accent activity slide), never fixed brand
colours, so the same blueprint serves any operator.

---

## B. Video blueprint at a glance

- Modality: self-paced video modules delivered through an LMS, each a short talking-head video with
  a branded slide deck, a downloadable companion resource, and scenario knowledge checks.
- Best fit: professional and executive education, certificated or CPD-bearing programmes, board and
  leadership audiences.
- Proven precedent: the GPS-AI Board AI Governance Development Programme (26 modules) and the
  Executive AI Implementation Programme, with EA1 as the locked pilot whose standards are confirmed
  for every subsequent module.
- What it produces per module: eight artefacts (section D). What it produces per course: the Module 0
  orientation suite, the progressive action log, and the course-level completion set (section C).

---

## C. Programme structure conventions

### C.1 Clusters and modules

- Group modules into clusters or pillars of roughly five modules each. Module count is flexible; the
  clustering is the organising spine.
- Each module carries one primary learning objective and is self-sufficient.
- Module duration target: about five to six minutes of video per teaching module.

### C.2 Module 0 orientation suite

Every learner passes through Module 0 before content. It contains:
- A welcome and orientation video.
- A pathway selector that routes the learner to their correct starting point by role and urgency.
- A pre-course diagnostic that establishes a baseline (built as an interactive diagnostic, routed to
  the diagnostic builder, brand-pack driven).
- The progressive action log download (C.4).

### C.3 Learner pathways

Offer pathways at different time commitments over the same content (for example a short essentials
path, a foundations path, and a full certification path), selected at Module 0.

### C.4 The progressive action log (the course spine artefact)

A single living document the learner completes across the whole programme. Each module outro names
the exact row to complete. Structure, traced to source:
- A programme start date field.
- One table per cluster with columns: Module, Governance or Implementation Action, Priority, Status,
  Target Date.
- Priority options as tick boxes appropriate to the audience (for example, for a board: take to next
  board meeting, refer to committee, commission from management).
- Status options as tick boxes: not started, in progress, completed.
- A cluster synthesis question at the end of each cluster.
- A priority actions summary at the end (top three actions).
- A what-comes-next block with the operator's CTA and contact details (from the brand pack).

For an executive or implementation variant this is the Implementation Log; the column logic is the
same, framed for ownership and evidence rather than oversight.

### C.5 Course-level completion set

- Completion certificate.
- Programme completion assessment.
- Action plan or equivalent consolidation document.
- CPD evidence portfolio (where the course is CPD-bearing; see stage 6 and cpd-accreditation.md).

### C.6 Programme-wide tools (optional)

Cross-module tools such as a register, a board or leadership dashboard, standing-item templates, and
an induction brief for newcomers. Produce only those the operator needs.

---

## D. The per-module artefact set (eight artefacts, locked)

Produced for every teaching module, batched by cluster. Sequence and structure are locked from the
EA1 pilot.

### Artefact 1: Teleprompter script

Purpose: the spoken delivery text for the voice clone or presenter tool.
Locked standard: standardised header block; one paragraph per beat; pause markers written as (. . .)
at natural breath and governance-weight moments; slide advance cues written as "--- SLIDE X ---"
(production cues only, deleted before the voice clone is run); no stage directions; British English;
hyphens not em-dashes. Calibrated to about 140 words per minute.
Routes to: descript-video-producer.

### Artefact 2: Think / Feel / Do delivery arc

Purpose: a per-beat delivery guide for the presenter.
Locked standard: the arc runs Hook, Situation, Beat 1, Beat 2, Activity, Beat 3, Close (seven beats),
mapped beat by beat to the script and to the slide sequence. The activity beat is isolated as its own
entry rather than folded into the surrounding content beats, so the presenter treats the pause as a
distinct emotional turn, not a continuation.
*(Superseded: six beats - Hook, Situation, Beat 1, Beat 2, Beat 3, Close - reworked 25 August 2026.)*
Routes to: produced alongside the script (internal to the engine).

### Artefact 3: Slide outline

Purpose: paste-ready entries for the deck tool (for example Gamma).
Locked standard: one entry per slide, each with a slide role, title, content bullets and visual
direction. Slide roles signal function, mapped to brand-pack colours: a dark section or transition
slide, plain content slides, and a single accent activity slide. The locked nine-slide sandwich
pattern is: section, content, content, content, activity, content, content, content, section -
three content slides on each side of the activity, for a symmetrical build up to and recovery from
the pause. The accent activity slide is the psychological trigger of the module and must not be
omitted.
*(Superseded: eight-slide sandwich - section, content, content, content, activity, content, content,
section, asymmetric at three content slides before the activity and two after - reworked 25 August
2026.)*
Routes to: presentation-architect, then the deck tool.

### Artefact 4: Production and speaker notes

Purpose: filming, editing and series-consistency guidance.
Locked standard: four sections - filming setup (format, presenter, lighting and framing, delivery
pace); slide integration (advance cues, the activity slide, any bridge cues); editing (filler-word
removal protecting the pause markers, captions with proper-noun correction, lower thirds on the name
and closing slides); series consistency (credential sign-off, CTA placement, cluster batching).
Batched by cluster.
Routes to: descript-video-producer.

### Artefact 5: Companion tool or resource

Purpose: a standalone, branded, usable resource the learner can use independently of the video.
Locked standard: a seven-section branded document template, ready for professional use on its own,
following the operator brand pack.
Routes to: gps-ai-toolkit-builder (plans the tool or set and routes each format); Board AI Video Series tools stay with gps-ai-boardai-tool-creator.

### Artefact 6: Scenario knowledge checks

Purpose: application-based checks, not recall.
Locked standard: three scenario-based checks per module; pass threshold two of three; unlimited
retakes; platform quiz-engine format; scenario-based only, no definition recall; each check covers a
different aspect of the module; each has plausible options, one marked correct, and a rationale.
Routes to: survey-mastery; standard defined in knowledge-check-standard.md.

### Artefact 7: Module outro prompt

Purpose: a closing prompt that drives the learner to complete the matching action log row.
Locked standard: spoken at the end of the final slide and displayed as platform lesson text. Fields:
outro script (spoken); log row reference (cluster and module and the exact column); action to record;
owner column convention (a named person, not a group); methodology or stage anchor; priority
category; status on completion; platform lesson note. References the action log column names exactly.
Where the course serves more than one learner pathway (for example Advisor and Operator), the outro
carries an explicit, brief differentiation for each pathway in both the spoken close and the platform
lesson note, rather than deferring the distinction to the companion tool alone.
Routes to: produced alongside the script; feeds the action log (C.4).

### Artefact 8: Production tracker row

Purpose: the module's status row in the master tracker, which is the per-module reflection of the
Production Dossier.
Locked standard: columns - Module, Title, Cluster, Script, Arc, Slides, Notes, Tool, Checks, Outro,
QA, Status. Status vocabulary moves Draft, Review, Complete. Knowledge checks recorded as a count
(for example 3 of 3). The first module's row is the locked template for all subsequent rows: column
structure, status vocabulary and artefact sequence do not change. Rendered as a field/value table
while a module stands alone (for example a pilot shown for sign-off); rendered as the full wide
table once multiple modules' rows accumulate.
Routes to: the Production Dossier and the master XLSX tracker (scripts/dossier_update.py).

---

## E. Production specifications

- Presenter: a consistent voice clone or presenter, talking head to camera, eye-level, clean
  professional framing, no props, against a consistent branded or plain dark backdrop.
- Decks: the operator's document font on slides; screen-in-screen or cut-to-slide.
- Pace: about 140 words per minute; target roughly five to six minutes per module (about 700 to 840
  words); hold the pause markers. Check the actual script word count against this range before an
  artefact is marked drafted - a script that falls outside the range is a programmatic-check failure,
  not a stylistic note.
- Lower thirds: a name and credential card on the first slide and the closing slide; no others.
- Credential sign-off: an abbreviated standard sign-off per module; a full sign-off reserved for
  series-close modules.
- Captions: auto-generated then corrected for proper nouns and specialist terminology.
- Filler-word removal: automated, with the pause markers protected from auto-removal.
- CTA: module videos direct the learner to the action log only; commercial CTAs live on the platform
  lesson pages and at course level, not inside teaching videos.

---

## F. House standards (locked)

- British English throughout; hyphens, never em-dashes or en-dashes; no bold for emphasis in body
  text. (These are defaults; the brand pack confirms or overrides house style.)
- Pause markers written as (. . .).
- Slide advance cues written as "--- SLIDE X ---" and deleted before the voice clone is run.
- No stage directions in scripts.
- The nine-slide sandwich pattern and the single accent activity slide.
  *(Superseded: eight-slide sandwich - reworked 25 August 2026.)*
- Knowledge checks are scenario-based and require application, never recall.
- The board-versus-management or oversight-versus-implementation distinction is preserved wherever
  the domain involves it: oversight roles oversee; implementation roles operationalise and evidence.

---

## G. Validation checklist

Five-pass review (every artefact, improvements captured at each pass). Passes 1 to 4 are manual
review; pass 5 is the scripted check (scripts/validate_artefact.py), numbered into the same sequence
so an artefact's validation state is always exactly one five-flag record, not four review flags plus
an unlisted script:

1. Source fidelity: every claim traces to the domain pack source; no invented criteria.
2. Domain and audience precision: correct anchors; correct oversight-versus-implementation
   distinctions (or, for a multi-pathway course, correct pathway differentiation at every point the
   blueprint calls for it, not only in the artefacts where it is easiest to add); correct module
   sequencing and cross-references.
3. House style: brand pack applied; British English; hyphens; no bold for emphasis.
4. Fresh-eyes MECE: the eight artefacts are mutually exclusive and collectively complete the module
   with no overlap or gap; the arc maps to every slide beat; the checks cover different aspects.
5. Programmatic validation: brand colours present and correct per the brand pack, no off-brand
   colours; footer and contact block correct, no bare contact links; no em-dashes or en-dashes
   anywhere; required structural elements present (for the companion tool: the seven sections; for
   the tracker row: all twelve columns; for knowledge checks: three checks with rationales); pause
   markers and slide cues present and correctly formatted in scripts; script word count within the
   five-to-six-minute range (section E).

*(Superseded: "four-pass review" plus a separately listed, unnumbered set of programmatic checks -
reworked 25 August 2026. No review criteria were removed; the scripted checks were folded into the
numbered sequence as pass 5.)*

An artefact reaches validated status only when all five passes pass.

---

## H. Gates

Soft quality gates only. This blueprint has no hard regulatory STOP gates.
- Stage 2 gate: standards locked (terminology, module template, knowledge-check standard, brand and
  document templates) before any module content is produced.
- Per-artefact gate: validated status (section G) before an artefact is shown or marked complete.
- Pilot gate: one full module produced and validated end to end before the cluster is scaled
  (pilot before scale).

---

## I. Routing map

| Artefact or element | Routed to |
|---|---|
| Teleprompter script, production and speaker notes | descript-video-producer |
| Think / Feel / Do arc, outro prompt | engine, alongside the script |
| Slide outline and deck | presentation-architect, then the deck tool |
| Companion tool or resource | gps-ai-toolkit-builder (brand-pack driven) |
| Scenario knowledge checks | survey-mastery |
| Pre-course diagnostic, pathway selector | the diagnostic builder and email-platform skills, brand-pack driven |
| Tracker row, action log updates | scripts/dossier_update.py and the master tracker |
| Learning architecture (stage 1) | personal-course-developer |
| Certificate, completion assessment, CPD portfolio | the document layer and cpd-accreditation.md |

---

## J. Definition of done

Module done: all eight artefacts produced, each validated (all five passes), the tracker row at
Complete.
Course done: every module done; Module 0 suite built; the progressive action log built; the
course-level completion set built; the course packaged for the target platform; the CPD or
accreditation pack assembled where required. At that point the engine hands the Dossier manifest to
the launch and marketing skills.

---

## Change log

- **25 August 2026** - Reworked from even-numbered to odd-numbered structural counts, following the
  Commercial Clarity CC1-M1 pilot review, as the new engine-wide default:
  - Think / Feel / Do arc: six beats -> seven beats (added a standalone Activity beat).
  - Slide sandwich: eight slides -> nine slides (three content slides on each side of the activity,
    correcting the prior three-before/two-after asymmetry).
  - Review methodology: four-pass review plus a separate unnumbered programmatic checklist -> a
    single five-pass review, with the scripted checks numbered as pass 5.
  - Module outro prompt (Artefact 7): added a requirement that multi-pathway courses differentiate
    the spoken close and platform lesson note by pathway, not only the companion tool.
  - Production tracker row (Artefact 8): clarified field/value rendering for a standalone module
    versus wide-table rendering once rows accumulate.
