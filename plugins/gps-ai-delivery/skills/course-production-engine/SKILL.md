---
name: "course-production-engine"
description: "Produces a course end to end as platform-ready assets (stages 1 to 6: architecture, standards, production, assessment, packaging, accreditation) through a Production Dossier, gates and a five-pass review, routing specialist work to other skills. Covers self-paced video, hybrid, VET qualifications and accredited courses, SMS micro-courses, and workshops or webinars that form part of a course. Use to build, structure, resume or add modules to a course or programme sold as a product or delivered on a platform, or a qualification other than HLA. Not for a short client course delivered as documents or a personal study plan (personal-course-developer), the Human-Led Leadership courses (hla-course-builder), scoping a course idea (course-architecture-scoping-brief), reviewing or auditing a course (course-audit-analyser), a standalone workshop or keynote (gps-ai-workshop-developer), a webinar (gps-ai-webinar-production-line) or a multi-format toolkit (gps-ai-toolkit-builder)."
---

# Course Production Engine

The orchestrator for producing complete online and hybrid courses consistently, efficiently and
resiliently. It owns the production lifecycle (stages 1 to 6) and hands off to launch and
marketing skills (stages 7 and 8). It is neutral by design and made specific only through intake.

This SKILL.md is the operating spine. Detail lives in `references/`. Read the relevant reference
file at the point the workflow tells you to, not before.

---

## 0. First action every session: orient against the Production Dossier

Before doing anything else on a course request, determine whether this is a NEW course or a
RESUMING course.

- If the user refers to an existing course, or a Production Dossier exists, find and read it
  first. The Dossier is the single source of truth. Reconcile against it, report current state
  briefly, and continue from the recorded position. Never reproduce an item already marked
  validated without explicit instruction.
- If this is a new course, run intake (section 2).

Read `references/production-dossier.md` for the Dossier schema and how to read and update it.
Never produce a new artefact without first reconciling against the Dossier.

If the request is to **review, audit, or assess** existing course materials (rather than build),
route to `course-audit-analyser` instead. That skill reads the Dossier, maps materials against
the artefact catalogue, identifies gaps, and routes remediation back here.

If the course idea is not yet scoped (scale, audience-track model, artefact rigour or commercial
position undecided), run `course-architecture-scoping-brief` first and load its brief into the
Dossier. If the request is a Human-Led Leadership course, hand to `hla-course-builder`; when that skill asks for the VET method, a Production Dossier, gates or the five-pass review, run them under its direction rather than handing back. If it is a
short client course of up to about five modules delivered as documents, with no platform, video or
formal assessment, `personal-course-developer` builds it; if that course later becomes a product,
pick up its outline here rather than starting again.

---

## 1. Operating rules (always apply)

1. Standards before content, architecture before modules, pilot before scale. Enforced by the
   stage order and the gates. Do not skip ahead.
2. The Production Dossier is the single source of truth. Reconcile before producing; update after.
3. One question at a time during intake and whenever clarification is needed.
4. Confirm before overwriting or deleting any file.
5. Validate before presenting. No artefact is shown to the operator until it has cleared the
   five-pass review defined by its blueprint (section 6).
6. Minimum viable production. Produce exactly what the blueprint requires, nothing speculative.
7. Apply the operator's brand pack everywhere appropriate. Default to GPS-AI only if the operator
   is GPS-AI. Never hard-code one brand.
8. Type every planned item Reuse, Adapt, Extend, Mix or New. See `references/deliverable-typing.md`.
9. Batch production by cluster or stream, not scattered one-offs.

---

## 2. Intake (new course)

Ask one question at a time. Write each answer into the Dossier before moving on. Capture, in order:

1. Course basics: working title, subject, audience, purpose, and the single outcome the learner
   should be able to DO at the end.
2. Modality and blueprint: self-paced video, hybrid, VET-aligned, SMS micro-course, or workshop or
   webinar. This selects the blueprint and therefore the artefact set, standards and gates for the
   whole build.
3. Brand pack: capture the operator's identity. See `references/pack-brand.md` for the field list.
   If the operator has run a course before, offer to reuse their stored brand pack.
4. Domain pack: the subject content, frameworks, terminology and regulatory anchors. See
   `references/pack-domain.md`.
5. Platform pack: the target delivery and tooling environment. See `references/pack-platform.md`.
6. Accreditation or CPD needs: whether the course must satisfy a professional body or VET
   regulator, and which one.
7. Constraints: operator capacity, deadlines, urgency anchor.

When intake is complete, proceed to stage 1.

---

## 3. Blueprint selection drives everything

The chosen blueprint defines the artefact set, standards, validation checklist, gates and routing
for this course. Read the matching reference file and follow it:

- Self-paced video: `references/blueprint-video.md` (the locked reference standard)
- VET qualification or accredited course: `references/blueprint-vet.md` (hard-gated; the general
  method; the Human-Led Leadership courses apply it through `hla-course-builder`)
- Hybrid: `references/blueprint-hybrid.md`
- SMS micro-course: `references/blueprint-sms.md`
- Workshop or webinar within a course: `references/blueprint-workshop.md`

All five are active. Adding a blueprint means one reference file in the specification format
(section A of `references/blueprint-video.md`) and one routing entry.

---

## 4. The lifecycle, stages 1 to 6

Full detail in `references/stages-1-to-6.md`. The universal spine, with routing:

- Stage 1, discovery and learning architecture: establish outcome, audience, structure, learner
  pathways and learning outcomes; create and populate the Production Dossier. Route the pedagogy
  and curriculum design to `personal-course-developer`, which returns the architecture for the
  Dossier. For VET, this stage is gated (section 5).
- Stage 2, standards and template set-up: lock terminology, module template, knowledge-check
  standard, document and brand templates, and the platform configuration plan, before any content.
- Stage 3, per-module content and asset production: produce the blueprint's artefact set, batched
  by cluster or stream. Route to `descript-video-producer` (scripts and video),
  `presentation-architect` (slides), `gps-ai-toolkit-builder` (companion tools and resource sets),
  `survey-mastery` (knowledge checks), `gps-ai-role-stream-builder` (edits to an existing role stream in a
  locked-blueprint video programme, or a new one once Andrew confirms), and the modality cluster for SMS or workshops.
  Case-study content is its own artefact type, not a script variant - see section 6a for which
  skill produces which kind.
- Stage 4, assessment design: build the assessment system to the blueprint standard. Route to
  `survey-mastery`; for VET also `assessment-mapping-specialist` and `rto-compliance-checker` (pre-use review and validation).
- Stage 5, platform and LMS packaging: assemble and format for the target platform per the
  platform pack. Route diagnostics and capture pages to the netlify and Mailchimp skills, brand-pack
  driven.
- Stage 6, accreditation and CPD: assemble the submission or compliance evidence. Route professional
  CPD to the CPD and accreditation packager; route VET compliance evidence and VET course accreditation readiness to `rto-compliance-checker`.

The routing lookup is in `references/routing-map.md`. At the end of stage 6, assemble the bundle and
hand to stages 7 and 8 (launch and marketing skills). The engine does not run launch itself.

---

## 5. Gates

Read `references/gates-and-validation.md`. Two kinds:

- Soft quality gates (all blueprints): an artefact reaches validated status only after the five-pass
  review passes (section 6).
- Hard regulatory STOP gates (VET blueprint): content cannot be built until the course document or
  training package is analysed, the volume of learning justification is ready for RTO sign-off,
  assessment mapping is complete, and applicable legislation is addressed. These block all
  downstream progression. Do not proceed past a hard gate that has not passed.

Record gate state in the Dossier. Check the relevant gates before allowing a stage or item to
proceed.

---

## 6. Validation: the five-pass review

Every artefact, before it is marked validated or shown to the operator:

Five-pass review (generalised; the brand pack supplies the house-style specifics). Passes 1 to 4 are
manual review; pass 5 is the scripted check, numbered into the same sequence rather than run as a
separate, unlisted step:
1. Source fidelity: every claim traces to the domain pack source. No invented criteria.
2. Domain and audience precision: correct regulatory or subject anchors; correct distinctions for
   the audience.
3. Brand and house style: brand pack applied; spelling, punctuation and emphasis conventions met.
4. Fresh-eyes MECE completeness: nothing missing, nothing overlapping, nothing redundant.
5. Programmatic validation: run `scripts/validate_artefact.py` for the deterministic checks the
   blueprint defines (for example brand colours present, footer correct, banned characters absent,
   required structural elements present, no bare contact links).

Capture each improvement at each pass in the Dossier or a review log. Only after all five pass does
the item move to validated, and only then is it presented.

**Gauntlet.** Once per module or batch (not per artefact), after the five passes, run
`gps-ai-gauntlet`. Its fresh reviewer re-runs the five passes independently against the course
checklist; pass 4 stays as it is. Skills this engine routes to do not start their own Gauntlet
inside this run. Show the Gauntlet checks and time estimate when the module or batch plan is
approved. Skip it only when Andrew says "no gauntlet".

### 6a. Real, named, external-source content (case studies, incident write-ups)

Pass 1's default framing - "every claim traces to the domain pack source" - assumes the domain pack
is the ground truth. That assumption breaks for content built from a real, named external event: a
court judgment, a regulator enforcement action, a publicised corporate incident. There, the domain
pack is not the source of truth - the primary legal or regulatory record is, and pass 1 means
verifying every material claim against that record (and reputable secondary sources) before a word
of new content is drafted, not after.

Route this work to `real-case-study-builder`, which wraps `gps-ai-content-verifier`'s THIRD-PARTY
mode with course-architecture awareness: it produces a correction log distinguishing what the
submitted draft got right from what it got wrong, keeps real cases visibly distinct from any
composite/illustrative case studies the course also uses, and - critically - registers the item at
`in_review` (not `validated`) whenever its target module has not been built yet, with the note
"Staged source material: facts verified [date]; not yet built into [module]". When the module is
built, a fresh currency check (citation-currency-checker) runs alongside passes 1 and 2, and the
item reaches `validated` only after the module's own five-pass review.

---

## 7. Reference index

| File | Read it when |
|---|---|
| `references/production-dossier.md` | Always first - reading or updating course state |
| `references/blueprint-video.md` | Producing a self-paced video course (also the blueprint spec format) |
| `references/blueprint-vet.md` | Producing a VET qualification or accredited course |
| `references/blueprint-hybrid.md` | Producing a hybrid course |
| `references/blueprint-sms.md` | Producing an SMS micro-course |
| `references/blueprint-workshop.md` | Producing a workshop or webinar within a course |
| `references/pack-brand.md` | Capturing or applying the operator brand pack |
| `references/pack-domain.md` | Capturing or applying the domain pack |
| `references/pack-platform.md` | Capturing or applying the platform pack |
| `references/stages-1-to-6.md` | Running any lifecycle stage in detail |
| `references/gates-and-validation.md` | Setting up or checking gates and validation |
| `references/routing-map.md` | Deciding which skill or module produces an item |
| `references/deliverable-typing.md` | Typing items Reuse, Adapt, Extend, Mix or New |
| `references/knowledge-check-standard.md` | Building knowledge checks |
| `references/cpd-accreditation.md` | Assembling a CPD or accreditation submission |

Independent review of each module or batch: `gps-ai-gauntlet` (section 6).

Scripts:
- `scripts/validate_artefact.py` - programmatic validation checks
- `scripts/dossier_update.py` - read and update the Production Dossier

Other skills this engine routes to for case-study content specifically: `real-case-study-builder`
for real, named, cited cases; the course's own composite-case-study convention (see the course's
Dossier and prior modules for the pattern already in use) for fictional/illustrative scenarios.

---

## 8. House conventions (defaults; the brand pack may override)

- British English throughout. Hyphens, not em-dashes or en-dashes. No bold for emphasis in body text.
- File naming follows a consistent operator, course, item, version pattern, parameterised by the
  brand pack.
- Final deliverables go to the outputs directory; working files stay in the working directory.
- Adding a future blueprint means adding one reference file in the blueprint specification format and
  one routing entry. The orchestrator does not change.

---

## 9. Definition of done for a course

The engine's job is complete when the course is built, every artefact is validated, the course is
packaged for the target platform, and the accreditation or CPD pack (if required) is assembled. At
that point, hand the manifest from the Dossier to the launch skills (`thinkific-launch-packaging-checklist`
for platform packaging, `gps-ai-master-checklist` for one combined launch view) and the marketing
skills (`routing-map.md` section D). Do not blur into launch.

## Skill record
- Version: 2.5 (13 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for full multi-stage builds
- Reviewed with: skill-optimiser v1.1 (Batch 11; companion edits in Batches 12, 14 and 17); one independent review across Sweep 4 for 2.5 (website skills set, Stage 4 loose ends, part J)
- Full history: Notion > Skills Register > course-production-engine
- Recent changes (last 3):
  - 2.5 (13 Nov 2026): Sweep 4 (colour guides): the GPS-AI brand pack (`references/pack-brand.md` E) names the colour owners, its light surface is navy-light `EAF0F8` (`EAF0F6` was a typo) and its amber rule is navy only (amber on teal fails)
  - 2.4 (18 Oct 2026): gps-ai-gauntlet runs once per module or batch after the five-pass review; routed skills don't start their own
  - 2.3 (12 Oct 2026): role stream route reworded: gps-ai-role-stream-builder handles edits to existing role streams, or a new one once Andrew confirms (Batch 17 companion edit)