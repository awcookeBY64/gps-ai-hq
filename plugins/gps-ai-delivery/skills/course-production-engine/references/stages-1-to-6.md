# Reference: Lifecycle stages 1 to 6

The engine owns stages 1 to 6 and hands off to launch and marketing (stages 7 and 8). Each stage
below gives its purpose, inputs, steps, outputs, routing and the gate that applies. The blueprint
defines the specific artefact set; this is the universal spine.

---

## Stage 1: Discovery and learning architecture

Purpose: establish the outcome, audience, structure, learner pathways and learning outcomes, and
create the Production Dossier.
Inputs: intake answers, domain pack.
Steps:
1. Confirm the single outcome the learner should be able to DO at the end.
2. Design the cluster and module structure; route the pedagogy and curriculum design to
   personal-course-developer (Bloom's progression, minimum viable learning, assessment placement).
   It skips its own self-rating intake, takes audience and outcome from the Dossier and returns the
   architecture for the Dossier's architecture block. If scale, track model or artefact rigour are
   still undecided, run course-architecture-scoping-brief first and load its brief into the Dossier.
3. Define learner pathways at different time commitments.
4. Write learning outcomes per module and cluster.
5. Create the Dossier from the chosen blueprint's artefact set: one item per artefact per module,
   plus course-level items. Seed gates from the blueprint.
For VET: this stage is gated. Training package and qualification analysis and the start of the
compliance gates precede architecture sign-off (see gates-and-validation.md).
Outputs: approved architecture; populated Production Dossier.
Routes to: personal-course-developer; for VET also training-package-analyzer and rto-compliance-checker.
Gate: architecture approved before stage 2; for VET, the hard analysis gates begin here.
Dossier: course header, architecture, item register seeded, gates listed.

---

## Stage 2: Standards and template set-up

Purpose: lock the standards every later artefact must meet, before any content is built.
Inputs: chosen blueprint, brand pack, domain pack, platform pack.
Steps:
1. Lock the terminology register from the domain pack.
2. Confirm the module template from the blueprint.
3. Lock the knowledge-check standard (knowledge-check-standard.md).
4. Set up brand and document templates through the document layer, driven by the brand pack.
5. Produce the platform configuration plan from the platform pack; flag any element the platform
   cannot support now, not later.
6. For VET, confirm the compliance baseline with the RTO cluster.
Outputs: the locked standards set and the platform configuration plan.
Routes to: the document layer, survey-mastery, the RTO compliance cluster (VET).
Gate: the stage 2 standards gate. No module content is produced until standards are locked.
Dossier: gate `stage2-standards` set to passed; standards recorded.

---

## Stage 3: Per-module content and asset production

Purpose: produce each module's artefact set, batched by cluster or stream.
Inputs: locked standards, the item register.
Steps:
1. For each cluster, produce each module's artefacts in the blueprint sequence.
2. For each artefact: draft, run the five-pass review (four manual passes plus pass 5, programmatic),
   set status to validated only when all five validation flags are true.
3. Update the Dossier after each item.
4. Honour the pilot gate: one module fully produced and validated end to end before the cluster is
   scaled.
Outputs: the validated artefact set per module.
Routes to: descript-video-producer, presentation-architect, the document and resource layer,
survey-mastery, and the modality cluster for SMS or workshops.
Gate: per-artefact validation; the pilot gate.
Dossier: item statuses progress through drafted, in_review, validated.

---

## Stage 4: Assessment design

Purpose: build the assessment system to the blueprint standard.
Inputs: learning outcomes, the knowledge-check standard.
Steps:
1. Per-module knowledge checks. For the video blueprint these are artefact 6 and are produced in
   stage 3; stage 4 then covers course-level assessment.
2. The course-level completion assessment and any capstone.
3. For VET, the mapped assessment instruments, the assessment mapping matrix, and validation.
Outputs: the assessment set.
Routes to: survey-mastery; for VET also assessment-mapping-specialist and rto-compliance-checker (pre-use review and validation).
Gate: for VET, assessment mapping complete is a hard gate.
Dossier: assessment items validated; the VET mapping gate updated.

---

## Stage 5: Platform and LMS packaging

Purpose: assemble and format the course for the target platform.
Inputs: platform pack, validated artefacts.
Steps:
1. Export every artefact to the formats the platform needs.
2. Configure sequencing, prerequisites and completion logic (for example Module 0 before clusters).
3. Wire the certificate and CPD tracking to the platform trigger.
4. Set up diagnostics and capture pages with the tagging convention, brand-pack driven.
5. Mark packaged items in the Dossier.
Outputs: the platform-ready package.
Routes to: the platform packaging module; the diagnostic and email-platform skills.
Gate: all required artefacts validated before packaging.
Dossier: items move to packaged.

---

## Stage 6: Accreditation and CPD

Purpose: assemble the accreditation or CPD submission where the course requires it.
Inputs: course architecture, hours, assessment methodology, learning outcomes.
Steps:
1. For professional CPD: assemble the submission (learning outcomes, hours, delivery format,
   assessment methodology) via cpd-accreditation.md.
2. For VET: assemble the compliance evidence set (TAS, mapping, validation records) via the RTO
   cluster.
3. Flag submission lead times early; some bodies require three to six months.
Outputs: the CPD or accreditation pack, or the VET compliance evidence set.
Routes to: the CPD and accreditation packager; for VET, rto-compliance-checker (accreditation readiness mode and compliance evidence).
Gate: completeness of the submission pack.
Dossier: accreditation items validated.

---

## End of stage 6: handoff

Assemble the Dossier manifest of the finished bundle and hand it to the launch and marketing skills
(stages 7 and 8). The engine does not run launch itself.
