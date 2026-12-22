# Artefact Catalogue

Expected artefact sets per course format. For each format, artefacts are classified as:
- **R** = Required — course cannot launch without this
- **Rec** = Recommended — best practice; should be present
- **O** = Optional — valuable if resources allow

Cross-reference `course-production-engine/references/blueprint-video.md` for the locked
eight-artefact per-module standard that governs the GPS-AI self-paced video format.

---

## 1. Self-paced Video Course (Online Platform)

The GPS-AI locked standard. Source: `blueprint-video.md`. Proven on the Board AI Governance
Development Programme (26 modules) and Executive AI Implementation Programme.

### Per-module artefacts (required for EVERY teaching module)

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Teleprompter script | R | Standardised header; pause markers as (. . .); slide cues as "--- SLIDE X ---"; British English; ~140 wpm target |
| Think / Feel / Do delivery arc | R | Hook → Situation → Beats 1–3 → Close, mapped to script and slides |
| Slide outline | R | 8-slide sandwich pattern locked: section, content ×3, activity, content ×2, section. One accent activity slide per module |
| Production and speaker notes | R | Filming setup, slide integration, editing guidance, series consistency |
| Companion tool or resource | R | Branded, standalone, seven-section structure — usable independently of the video |
| Scenario knowledge checks | R | Three scenario-based checks per module (not recall); pass threshold 2/3; rationales included |
| Module outro prompt | R | Spoken close naming exact action log row to complete; platform lesson note |
| Production tracker row | R | 12-column row in master tracker; status vocabulary: Draft / Review / Complete |

### Course-level artefacts

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Module 0 orientation suite | R | Welcome video, pathway selector, pre-course diagnostic, action log download |
| Progressive action log | R | Living document completed across the full programme; one table per cluster; cluster synthesis questions; priority actions summary; operator CTA at close |
| Learner pathway selector | R | Routes learner to correct starting point by role and urgency at Module 0 |
| Pre-course diagnostic | R | Baseline competency or readiness assessment; routed to diagnostic builder |
| Course-level completion assessment | R | Summative check; minimum one assessment at programme level |
| Completion certificate | R | Branded; course name, date, learner name |
| LMS configuration plan | R | Module sequencing, release logic, access groups, completion triggers |
| File naming and version control | R | Consistent naming convention; version tracking in master tracker |
| Action plan or consolidation document | Rec | Priority actions summary for learner to keep after completion |
| CPD evidence portfolio | Rec | Required if CPD-bearing; see `cpd-accreditation.md` |
| Course-level sales or enrolment page | R | Copy, pricing, outcome statements, social proof |
| Welcome email sequence | Rec | Enrolment confirmation + orientation sequence |
| Programme-wide tools (register, dashboard, etc.) | O | Produce only those the operator needs |
| Post-course survey or impact measure | Rec | Captures learner outcome data; feeds case studies and marketing proof |
| Lead magnet or taster content | Rec | Free content that precedes paid enrolment |

---

## 2. VET-aligned Course (Certificate, Diploma, Unit Cluster)

Hard regulatory gates apply. All required artefacts must exist before content production begins.
Source: `blueprint-vet.md`; governed by the 2025 Standards for RTOs (TAC WA Registration Standards 2025 for TAC-registered RTOs, national Standards for ASQA), the course document or training package, and AQF. Clause references come from `rto-compliance-checker`. Outputs are "ready for RTO validation", never "compliant".

### Compliance artefacts (must exist BEFORE content production — hard gates)

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Training and Assessment Strategy (TAS) | R | Covers delivery modes, resources, trainer qualifications, assessment conditions |
| Assessment Mapping Matrix (AMM) | R | Every PC, PE, KE mapped to at least one assessment task; sufficiency check required |
| Volume of Learning (VoL) calculation | R | Justification ready for RTO sign-off (`volume-of-learning-calculator`); for an accredited course, hours from the course document |
| Legislation and regulatory references | R | All applicable legislation identified and addressed in materials |
| Packaging rules check | R | Unit selection checked against the packaging rules |
| Training package or course document analysis | R | Units from training.gov.au or the accredited course document; current version confirmed |

### Content artefacts (per unit or cluster)

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Learner workbook or guide | R | Covers all performance criteria, performance evidence, and knowledge evidence |
| Session plan or delivery schedule | R | Maps content to VoL hours; facilitation notes |
| Trainer or assessor guide | R | Delivery guidance; reasonable adjustment notes; assessment instructions |
| Assessment tool — observation checklist | R | Where observation is an assessment condition |
| Assessment tool — written task | R | Where written evidence is required |
| Assessment tool — project or portfolio | R | Where extended evidence is needed |
| Assessment rubric per task | R | Satisfactory / Not Yet Satisfactory; evidence requirements |
| Model answers or assessor notes | R | Guides consistent marking |
| Foundation skills mapping | Rec | Literacy, numeracy, digital literacy mapped to relevant PCs |
| Industry currency evidence | Rec | Evidence that content reflects current workplace practice |
| Third-party report (if applicable) | O | For workplace assessment contexts |
| Resource list | Rec | Equipment, tools, materials, facilities required |

### Programme-level artefacts

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Validation records | R | Prepared for the RTO's validators (`rto-compliance-checker`) |
| Pre-enrolment LLN assessment | R | Language, literacy and numeracy screen |
| Student handbook | R | Complaints, appeals, fees, USI, welfare |
| Assessor validation log | Rec | Evidence of assessor qualification and mapping review |
| LMS configuration | Rec | If digitally delivered; the partner RTO's LMS |
| RPL kit | Rec | If Recognition of Prior Learning pathway offered |

---

## 3. SMS Micro-course

Short, messaging-platform-delivered course. Typically 5–10 days. Source: `sms-course-designer`.

### Course-level artefacts

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Course architecture and day blueprint | R | Day-by-day structure; topic, learning objective, message flow per day |
| Day 0 welcome and intake flow | R | Opt-in trigger; participant intake; expectation setting |
| Day 1–N message scripts | R | Each day: opening message, teaching content, MCQ or activity, reply handler |
| Non-response nudge messages | R | Sent when learner goes quiet; day-specific content re-hook |
| Pause/Resume flow | R | Learner-initiated pause and schedule logic |
| COMPLETE message and upgrade path | R | Day 7 (or final day) conversion moment; three upgrade options |
| 30-day drop re-engagement sequence | Rec | Compassionate recovery for dropped learners |
| Sector variants (Day 3) | Rec | Industry-specific worked examples for key sector audiences |
| Employer/team rollout variant | O | COMPLETE message variant for managers with teams |
| Post-completion landing page | Rec | Next step for learners who complete |
| MCQ and reply handler matrix | R | All question options and automated response logic |
| Emotional arc map per learner archetype | Rec | Tone calibration across the 7-day arc |

---

## 4. Workshop or Webinar

Synchronous or semi-synchronous facilitated session. Duration typically 1–8 hours.

### Facilitation artefacts

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Session brief or design document | R | Audience, outcome, structure, timing, materials list |
| Facilitator guide | R | Full run sheet; timing per activity; facilitation notes; contingency plan |
| Slide deck | R | Branded; matches facilitator guide structure |
| Participant workbook or activity sheets | R | Exercises, reflection prompts, key takeaways for participants to keep |
| Pre-session survey or readiness check | Rec | Sets baseline; surfaces participant context ahead of session |
| Post-session survey | Rec | Net Promoter Score, learning impact, follow-up intentions |
| Registration page | R | If ticketed or gated |
| Confirmation and reminder email sequence | R | Registration confirmation + 2–3 reminders |
| Recording plan | Rec | If the session will be recorded — permissions, platform, edit plan |
| Replay or on-demand packaging | O | If recording will be offered after the live event |
| Resource pack or leave-behind | Rec | Curated references, tools, or frameworks for participants to keep |
| Certificate of participation | O | If CPD credits or proof of attendance is needed |
| Follow-up email sequence | Rec | Post-session nurture; drives next action |

---

## 5. Hybrid Course (Blended Online and Face-to-face)

Combines asynchronous online modules with synchronous in-person or live sessions.

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Blended design map | R | Which content is online, which is face-to-face, sequencing and dependencies |
| Online module artefacts | R | Per the self-paced video standard above (or reduced set if not video) |
| Face-to-face session artefacts | R | Per the workshop standard above |
| Learner pathway document | R | Clear guidance on how online and in-person components connect |
| Platform configuration | R | LMS or platform hosts the online components and tracks progression |
| Attendance tracking and records | R | For any in-person sessions |
| Pre-work and post-work assignments | Rec | Bridge tasks between online and face-to-face components |
| Cohort communication plan | Rec | How and when participants hear from the operator between sessions |
| Combined assessment strategy | R | How online checks and face-to-face observations combine into a result |

---

## Cross-format items (apply to all formats)

| Artefact | Classification | Notes |
|----------|---------------|-------|
| Brand and document template set | R | Slides, documents, emails — all on-brand |
| File naming convention | R | Consistent, version-tracked from day one |
| Master production tracker | R | Tracks every artefact: status, owner, due date |
| Target audience profile | R | Specific, not generic. Role, level, sector, what keeps them up at night |
| Course or programme outcome statement | R | What learners will DO — not just know — by the end |
| Module or unit learning objectives | R | Bloom's verb + measurable result; one primary objective per module |
| Enrolment or access mechanism | R | How learners get in; must work before launch |
| Post-course impact measurement | Rec | Captures evidence of learning transfer and business impact |
