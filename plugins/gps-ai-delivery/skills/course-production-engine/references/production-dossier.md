# Reference: The Production Dossier

The Production Dossier is the single source of truth for one course. It is the plan, the tracker and
the state file in one. The engine creates it at the end of stage 1, reads it at the start of every
session, and updates it automatically as work progresses. Never produce a new artefact without first
reconciling against the Dossier, and never reproduce an item marked validated without explicit
instruction.

Contents:
- A. Format and why
- B. The state schema (authoritative)
- C. Status and typing vocabularies
- D. Read protocol (start of every session)
- E. Update protocol (after every item)
- F. Human-readable rendering
- G. Relationship to the blueprint tracker row

---

## A. Format and why

The Dossier is one Markdown file per course. It contains:
1. An authoritative state block, a single fenced YAML block, which is the machine source of truth.
   `scripts/dossier_update.py` reads and writes only this block.
2. Human-readable sections (header summary and tables) rendered from the state block. These are
   regenerated on every update so they never drift from the truth.

One file keeps the Dossier portable between sessions and operators. YAML for the state keeps it
reliably parseable; rendered tables keep it readable for the operator.

File naming: `<operator>_<courseslug>_ProductionDossier.md`, parameterised by the brand pack.

---

## B. The state schema (authoritative)

The fenced YAML state block carries the following structure. Fields left blank are captured during
intake and stages 1 to 2.

```yaml
course:
  title:                # working title
  subject:              # what the course teaches
  audience:             # who it is for
  outcome:              # the single thing the learner can DO at the end
  modality:             # video | vet | hybrid | sms | workshop
  blueprint:            # references/blueprint-<modality>.md
  brand_pack:           # operator brand pack id or path
  domain_pack:          # domain pack id or path
  platform_pack:        # platform pack id or path
  accreditation_target: # none | CPD body name | VET regulator and qualification
  operator:             # who is producing the course
  created:              # date
  key_dates:
    deadline:           # launch or accreditation deadline, if any
    urgency_anchor:     # the commercial or regulatory anchor, if any

architecture:
  clusters:
    - name:             # cluster or pillar name
      modules:
        - id:           # module id, for example C1M1
          title:
          objective:    # single learning objective
  pathways:
    - name:             # for example essentials, foundations, full
      time_commitment:
  learning_outcomes:    # course-level outcomes
    - ""

gates:
  - id:                 # for example stage2-standards, vet-volume-of-learning
    description:
    type:               # soft | hard
    state:              # pending | passed | failed

items:
  - id:                 # unique artefact id
    name:
    stage:              # 1 to 6
    cluster:
    module:
    artefact_type:      # from the blueprint artefact set
    typing:             # Reuse | Adapt | Extend | Mix | New
    source_ref:         # the twin or source, if reused or adapted
    routed_to:          # skill or module responsible
    status:             # not_started | drafted | in_review | validated | packaged
    validation:
      pass1_source_fidelity: false
      pass2_precision: false
      pass3_house_style: false
      pass4_mece: false
      programmatic: false
    output_path:        # where the produced file lives
    version:
    notes:

decisions:
  - date:
    decision:
    rationale:
```

---

## C. Status and typing vocabularies

Item status, in order:
- not_started: planned, not begun.
- drafted: produced but not reviewed.
- in_review: in the five-pass review or awaiting checks.
- validated: passed all five passes of the review. Only now may it be shown.
- packaged: assembled into the platform-ready bundle (stage 5).

Deliverable typing (see deliverable-typing.md):
- Reuse, Adapt, Extend, Mix, New.

Gate state:
- pending, passed, failed. A hard gate with any state other than passed blocks all downstream work.

Validation flags: all five (the four manual review passes plus pass 5, programmatic) must be true
before status may become validated.

---

## D. Read protocol (start of every session)

1. Locate the Dossier for the course in question. If none exists and the user is starting a new
   course, run intake and create one.
2. Parse the YAML state block.
3. Report current state briefly to the operator: modality and blueprint, which gates are passed,
   counts of items by status, and the next eligible task.
4. Determine the next action by the sequencing rule: do not start stage N content while a stage N
   gate is pending or failed; for the VET blueprint, do not start any content while a hard gate is
   not passed.
5. Never reproduce an item whose status is validated or packaged without explicit instruction.

---

## E. Update protocol (after every item)

1. When an item is produced, set status to drafted and record its output_path and version.
2. Run the five-pass review (four manual passes plus pass 5, programmatic). Set the five validation
   flags as each passes. Capture the improvement made at each pass in the item notes or a review log.
3. When all five flags are true, set status to validated.
4. When an item is assembled into the platform bundle, set status to packaged.
5. Update gate state when a gate's conditions are met.
6. Append any material decision and its rationale to decisions.
7. Re-render the human-readable sections (section F).
8. Write the file. Confirm before overwriting if the operator has edited it by hand since the last
   read.

`scripts/dossier_update.py` performs steps that are deterministic (reading, flag-setting, status
transitions, re-rendering). Judgement steps (the review itself) are done by the engine.

---

## F. Human-readable rendering

Rendered from the state block on every update:
- Header summary: title, modality, operator, accreditation target, key dates, and an at-a-glance
  count of items by status and gates by state.
- Item register table: id, stage, cluster, module, artefact type, typing, routed to, status,
  validation summary (for example 5/5), output path.
- Gate log table: id, description, type, state.
- Decision log: date, decision, rationale.

These are a view of the YAML, not a second source of truth. If they ever disagree with the YAML, the
YAML wins and the view is regenerated.

---

## G. Relationship to the blueprint tracker row

Each blueprint declares an artefact set. The Dossier item register holds one item per artefact per
module, plus course-level items. A blueprint's own tracker row (for the video blueprint, the
twelve-column production tracker row, artefact 8) is a per-module projection of the item register:
the engine derives it from the items for that module. The Dossier is the general truth; the tracker
row is the blueprint-specific presentation of it.
