# Reference: Domain pack

The domain pack is the subject content of a course: what it teaches, the source it must trace to, the
frameworks and terminology it uses, and the regulatory anchors that apply. It keeps the engine
topic-neutral. It is captured per course (subjects differ course to course), though an operator may
reuse a domain pack across related courses.

Contents:
- A. When captured and reuse
- B. Schema
- C. Intake questions
- D. Application rules

---

## A. When captured and reuse

Captured during intake (engine step 2.4), after the brand pack. The source material it names becomes
the fidelity baseline for the first pass of the five-pass review: every claim in every artefact must
trace to it. For a series of related courses (for example a board programme and its executive twin),
the same domain pack, or a shared core plus a course-specific extension, may be reused.

Store as `<operator>_<subjectslug>_domainpack.md` and reference it from the Dossier
`course.domain_pack` field.

---

## B. Schema

```yaml
domain:
  subject_scope: ""        # what the course covers
  boundaries: ""           # what it deliberately does not cover
  source_material:         # the fidelity baseline; content must trace to these
    - ""
  frameworks:              # models and methodologies to use
    - ""
  terminology:             # preferred terms and definitions
    - term: ""
      definition: ""
  regulatory_anchors:      # legislation, standards, regulators relevant to the subject
    - ""
  audience_sensitivities: ""  # register, cultural-safety or sensitivity requirements
```

---

## C. Intake questions

Ask one at a time.

1. What does this course cover, and what does it deliberately not cover?
2. What source material must the content trace to? (documents, standards, your own IP)
3. What frameworks, models or methodologies should the course use?
4. Are there preferred terms or definitions the course must use consistently?
5. What legislation, standards or regulators apply to this subject?
6. Are there audience sensitivities, register requirements or cultural-safety considerations?

---

## D. Application rules

- Source material: the fidelity baseline. Pass one of the five-pass review fails any artefact making
  a claim that does not trace to it. No invented criteria.
- Frameworks and terminology: applied consistently across every artefact; the terminology register
  feeds the course terminology lock at stage 2.
- Regulatory anchors: cited correctly and kept current; for VET and CPD courses these connect to the
  compliance gates and the accreditation pack.
- Audience sensitivities: applied in tone and framing; checked at pass two of the review.
- The domain pack carries no brand and no platform detail; those live in their own packs.
