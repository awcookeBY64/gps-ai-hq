# 02 - Course and workshop checklist (SMS courses, workshops, course modules including HLA)

Read at Step 1 for course and workshop runs.

For `course-production-engine` work, also re-run its five-pass review once for the module or batch; its pass 4 (completeness) stays as it is.

| ID | Check | Passing means | How to test | Inspector (report-only) |
|---|---|---|---|---|
| C1 | Outcomes delivered | Each learning objective is taught, practised and checked, and its Bloom level matches its verb | Map each objective to where it is taught, practised and checked | `course-audit-analyser` (QUALITY mode) |
| C2 | Source fidelity | Unit facts come from the course document or training package; no invented criteria | Trace each unit fact to its source | `training-package-analyzer`; for HLA Cert II and IV, the Curriculum Guide PDFs in Andrew's folder (paths in `hla-course-builder` profiles) |
| C3 | VET readiness (VET only) | Every performance criterion and evidence item mapped; the Standards check passes; the verdict reads "ready for RTO validation", never "compliant" | Run the mapping and Standards checks | `assessment-mapping-specialist`, `rto-compliance-checker` |
| C4 | Learner experience | SMS: the day holds up for all four archetypes (Anxious Resister, Curious Novice, Sceptical Professional, Overwhelmed Manager), and the course profile's danger-zone rules are met. Workshops: modality changes every 15 to 20 minutes, the activity mix is near 30/30/30/10, and a participant's-seat review finds no unanswered "so what?" | SMS: archetype stress-test with each learner's likely reply written out. Workshops: walk the run sheet minute by minute; review as two or three paying participants | `learner-emotional-arc-designer`; for workshops, the persona-reviewer method and known-fault list from `gps-ai-workshop-review-rebuild` (those parts only; the whole skill needs a finished deck and its own intake) |
| C5 | Format rules | SMS: counts measured by `sms-course-designer/scripts/count_segments.py`; GSM-7 only; Blocks 1-2 in the 380-459 band unless an approved exception; every MCQ passes the dual-correct test; every reply a message asks for has a handler; STOP wording exact. Workshops: timings add up. Cert II: the Five HLL Principles exact | Run the script; read against `sms-course-designer/references/message-standards.md` and the Production Bible; add up the agenda | `sms-course-designer`, `gps-ai-workshop-developer`, `hla-course-builder` |
| C6 | Protected content | Protected content, the Production Bible and existing HLA documents unchanged unless Andrew approved in writing. Proposed changes to them are proposals only | Compare against the approved source | The builder's own rules |
| C7 | Complete set | Every artefact the blueprint or day structure requires is present; placeholders listed | Check against the required set | `course-audit-analyser` (GAP mode) |

Course material cannot be clicked, so evidence is a measurement (a count, a timing total), a trace (each fact to its source, each objective to its activity), or a simulated learner (an archetype or participant reading it, with their likely reply written out). Name which one supports each passed check.
