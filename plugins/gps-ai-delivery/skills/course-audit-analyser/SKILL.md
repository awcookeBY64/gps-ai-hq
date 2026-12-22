---
name: "course-audit-analyser"
description: "Audits a GPS-AI or client course project at any stage: inventory of what exists, status against the expected artefact set, gaps, quality review and a sequenced plan, reading and updating the Production Dossier from course-production-engine. Five modes: AUDIT, STATUS, GAP, QUALITY, ROADMAP. Triggers: audit this course, what have we produced, what is missing, gap analysis, course status, where are we up to, is the content ready, production review, what to build next. For GPS-AI courses use this, not a generic status report. Not for platform packaging (thinkific-launch-packaging-checklist), one combined launch tracker across content, platform and marketing (gps-ai-master-checklist), Standards checks or validation packs (rto-compliance-checker) or building the missing items (course-production-engine)."
---

# Course Audit Analyser

Systematic audit engine for GPS-AI course projects. Maps existing materials against the expected
artefact set for the course type, identifies gaps and quality issues, and produces actionable reports
with production routing. The review-side complement to `course-production-engine`.

This SKILL.md is the operating spine. Detail lives in `references/`. Read reference files at the
point the workflow tells you, not before.

---

## 0. First action: orient, find Dossier, select mode

Before doing anything else:

1. **Check for a Production Dossier.** If one exists, read it. It is the single source of truth for
   production state. Reconcile everything against it. If no Dossier exists, note this - you will
   create a stub during AUDIT mode.
2. **Select mode** based on the request (section 1). Default to AUDIT for a fresh engagement.
3. **Identify course format** (section 3) - this drives the artefact set.

Read `references/artefact-catalogue.md` after identifying course format. Read
`references/quality-rubric.md` only when running QUALITY mode or the quality-assessment sub-step
of AUDIT mode.

---

## 1. Operating modes

| Mode | When to Use | Core Output |
|------|------------|-------------|
| **AUDIT** | Full review of an existing course project - what's done, what's missing, quality | Structured audit report + updated Dossier |
| **STATUS** | Quick read of where things stand against the Dossier | Status dashboard (one page) |
| **GAP** | Gap identification and remediation routing only - no quality review | Gap analysis table + skill routing |
| **QUALITY** | In-depth quality review of specific artefacts against the rubric | Quality scorecard per artefact |
| **ROADMAP** | Sequenced production plan after audit or from Dossier | Tiered next-steps plan |

If mode is not stated, infer from context. When in doubt, run AUDIT.

---

## 2. Operating rules - always apply

1. Audit only what exists. Never invent or assume quality from descriptions. Flag as "described,
   not reviewed."
2. Be specific. Name each item, gap, action, and priority. Vague observations ("more content needed")
   are not acceptable.
3. Prioritise ruthlessly. Launch-blocking items first. Nice-to-have last.
4. Flag conflicts explicitly. Objective-assessment misalignment, outcome-content gaps, Bloom's level
   drift - name them, do not soften.
5. Confirm before overwriting any Dossier entry that was previously recorded as validated.
6. When VET compliance is in scope, name the gap and route it to `rto-compliance-checker`, which holds the 2025 Standards clause references (TAC WA Registration Standards 2025 for TAC-registered RTOs, national Standards for ASQA). Never record a "compliant" verdict.
7. Topic and audience matter. Calibrate all quality observations to the specific topic complexity and
   audience expertise level, not to a generic standard.
8. Do not merge steps. Intake before inventory; inventory before gap analysis; gap before report.

---

## 3. Course format drives the artefact set

The expected artefact set differs by format. After identifying format in intake, read the matching
section of `references/artefact-catalogue.md`. The catalogue defines - for each format:

- **Required artefacts** - course cannot launch without these
- **Recommended artefacts** - best practice; should be present
- **Optional artefacts** - valuable if resources allow

Formats covered in the catalogue:
- Self-paced video (online course platform - the GPS-AI locked standard)
- VET-aligned (Certificate, Diploma, or unit cluster)
- SMS micro-course
- Workshop or webinar
- Hybrid (blended online and face-to-face)

For the self-paced video format, cross-reference with `course-production-engine` ->
`references/blueprint-video.md` for the locked eight-artefact per-module standard.

---

## 4. AUDIT mode - step by step

### 4.1 Intake

Ask, or extract from context and confirm:

| Item | What to Capture |
|------|----------------|
| Course title | Working title, final title |
| Target audience | Role, level, sector, geography, special considerations |
| Primary outcome | What learners will DO - not just know |
| Format | Self-paced video / VET / SMS / Workshop / Hybrid |
| Platform | Where it is delivered |
| Accreditation | Professional body, VET, CPD requirements |
| Commercial context | Free / paid / client-commissioned / bundled |
| Production stage | Scoping / Architecture / Content / Assessment / Packaging / Launch-ready |

### 4.2 Inventory

Request all materials. Log each item into the inventory as described or uploaded. Group by category:

**A - Strategy and architecture**
Course brief, outcome map, curriculum map, learner journey, audience profile, market context.

**B - Content assets**
Scripts or transcripts, slide decks, video recordings, workbooks, resource packs, job aids, case
studies, worked examples, glossary, infographics. Track per-module completeness.

**C - Assessment and evaluation**
Knowledge checks (per module), summative assessment, rubric, model answers, pre-course diagnostic,
post-course survey, competency map.

**D - Platform and production**
Platform configuration, packaging plan, video captions, graphics, template set, file naming
convention, enrolment plan, progressive action log, completion certificate, course-level assessment.

**E - Marketing and enrolment**
Sales or enrolment page, course descriptions, email sequence, lead magnet, social content, proof assets.

**F - Governance and compliance** (if applicable)
TAS, AMM, VoL calculation, legislation references, CPD submission, validation records.

### 4.3 Status mapping

For every inventoried item, assign a status:

| Code | Status |
|------|--------|
| DONE | Complete - reviewed, deployment-ready |
| WIP | In progress - started, not finished |
| PLAN | Planned - intended, not started |
| MISS | Missing - required, not present and not planned |
| GAP | Not yet considered, needs decision |
| REV | Needs revision - exists, requires rework |
| DESC | Described, not reviewed - reported to exist, quality unknown |

Use these exact codes - they are machine-readable by `scripts/validate_audit.py`.

### 4.4 Gap analysis

Classify each gap (section 5). Produce gap table.

### 4.5 Quality assessment

For reviewed materials, apply the four-point check (section 6). Read `references/quality-rubric.md`
for detailed criteria per artefact type.

### 4.6 Report

Produce report in the standard format (section 7).

### 4.7 Update or create Dossier

Record: audit date, completion %, production stage, all item statuses, critical gaps, next actions.
If no Dossier exists, create a stub using `course-production-engine/assets/dossier-template.md`.
Run `scripts/validate_audit.py <dossier-file>` to programmatically verify the Dossier is complete.

---

## 5. Gap classification

| Type | Definition | Example |
|------|-----------|---------|
| **Launch-blocking** | Must exist before the course goes live - cannot be deferred | Missing summative assessment, no enrolment page |
| **Quality** | Exists but will harm learners or fail a quality review | Script at wrong audience level; recall-only knowledge checks |
| **Strategic** | Would meaningfully lift learner outcomes, completion, or commercial performance | No post-course impact survey; no learner pathway selector |
| **Process** | Workflow or production system issue that creates problems at scale | No file naming convention; no version control; no master tracker |

For every gap, record:
- **What** - specific item name, not a vague category
- **Why it matters** - learner impact / launch risk / compliance risk / commercial risk
- **Recommended action** - specific task
- **Priority** - Critical / High / Medium / Low

---

## 6. Quality assessment - four-point check

Apply to any material that has been uploaded or described in sufficient detail:

1. **Audience fit** - Pitched at the right level? A learner at the stated level could follow this,
   with only the stated prerequisites?
2. **Outcome alignment** - Every element serves a stated learning outcome? Traceable? Nothing
   interesting-but-not-instrumental in the core path?
3. **Learning design** - Bloom's progression across modules? 70/20/10 balance? Retrieval practice
   built in? No level repeated across consecutive modules?
4. **Production standard** - Writing, slides, audio, graphics appropriate for the audience and
   commercial context?

For detailed, artefact-specific criteria and a scoring rubric, read `references/quality-rubric.md`.

---

## 7. Audit report format

```
COURSE AUDIT REPORT
Course: [Name]
Format: [Type]
Platform: [Name]
Date: [Today]
Production stage: [Stage]
Overall completion: [X%]

1. EXECUTIVE SUMMARY
[3-5 sentences: current state, top 3 actions, on-track or at-risk assessment]

2. INVENTORY STATUS TABLE
Category | Item | Status | Notes
[One row per item, using status codes from section 4.3]

3. LAUNCH-BLOCKING GAPS - must resolve before launch
[Numbered: Item | Impact | Action | Priority]

4. QUALITY OBSERVATIONS
[Item-by-item, specific. Praise and concerns. Recommended fix for each quality gap.]

5. STRATEGIC RECOMMENDATIONS
[What to add, improve, or reconsider - with rationale]

6. RECOMMENDED PRODUCTION SEQUENCE
Tier 1 - Do first (launch-blocking)
Tier 2 - Do next (quality-critical)
Tier 3 - When capacity allows (strategic)
[With estimated effort where possible]

7. SKILL AND TOOL ROUTING
[Which GPS-AI skill handles each outstanding item - see section 8]
```

---

## 8. Skill routing after audit

| Gap or outstanding item | Route to |
|------------------------|---------|
| Module scripts missing or sub-standard | `descript-video-producer` SCRIPT mode |
| Slide decks missing | `presentation-architect` |
| Module knowledge checks missing | `survey-mastery` |
| Summative or capstone assessment | `survey-mastery` + `assessment-mapping-specialist` (VET) |
| Learner workbook or study guide (VET course) | `learning-resource-developer` |
| Workshop workbook (non-VET) | `gps-ai-workshop-developer` |
| Companion tool or resource set | `gps-ai-toolkit-builder` |
| VET gaps: TAS, validation pack (`rto-compliance-checker`); mapping (`assessment-mapping-specialist`); hours (`volume-of-learning-calculator`); legislation (`legislative-compliance-checker`) | as listed |
| Pre-course diagnostic or readiness tool | `netlify-diagnostic-app-builder` (`gps-ai-diagnostic-analyser` only interprets a client's completed engagement diagnostic) |
| Post-course survey or impact measure | `survey-mastery` |
| Landing page or enrolment page | copy: `gps-ai-landing-page-copy-specialist`; build: `netlify-diagnostic-app-builder` |
| Email launch or nurture sequence | `email-sequence-builder` |
| Lead magnet or taster content | `gps-ai-lead-magnet-builder` |
| Social promotion content | `linkedin-content-optimizer` or `marketing-content-engine` |
| Learning architecture (if missing entirely) | `course-production-engine` stage 1 (calls `personal-course-developer`) |
| Platform packaging or LMS setup | `course-production-engine` stage 5; Thinkific tracking in `thinkific-launch-packaging-checklist` |
| Combined launch view (content, platform, marketing) | `gps-ai-master-checklist` |
| CPD accreditation | `course-production-engine` Stage 6 |
| HLA programme specifics | `hla-course-builder` |
| Full production restart or resumption | `course-production-engine` (RESUME with Dossier) |
| SMS course gaps | `sms-course-designer` (architecture, daily scripts, QA); `sms-re-engagement-designer` (nudges, drop recovery); `conversion-moment-optimizer` (COMPLETE, employer variant); `au-sector-content-specialist` (sector variants); `learner-emotional-arc-designer` (drop-off without data); `sms-analytics-interpreter` (pilot data) |
| Workshop gaps | `gps-ai-workshop-developer` (review of an existing workshop: `gps-ai-workshop-review-rebuild`) |
| Webinar gaps | `gps-ai-webinar-production-line` |

---

## 9. STATUS mode

Read the Production Dossier and produce a one-page dashboard:

```
STATUS DASHBOARD - [Course Name]
Updated: [Date]
Stage: [Current stage]
Completion: [X%]

COMPLETED (DONE)
[List with dates]

IN PROGRESS (WIP)
[List with estimated completion]

OUTSTANDING (MISS / GAP)
[List with priority order]

BLOCKERS
[Anything preventing progression to next stage]

NEXT ACTION
[Single most important next step and which skill handles it]
```

---

## 10. ROADMAP mode

After completing AUDIT or reading the Dossier, produce a sequenced production plan:

- Group items by dependency - what must come before what
- Assign effort estimates (hours, half-days, or days)
- Flag the critical path
- Identify what can be batched or run in parallel
- Map each item to the relevant GPS-AI skill (section 8)

Output as a tiered plan: Tier 1 (critical path), Tier 2 (quality-critical), Tier 3 (strategic
improvements).

---

## 11. Reference index

| File | Read when |
|------|----------|
| `references/artefact-catalogue.md` | Identifying the expected artefact set for the course format |
| `references/quality-rubric.md` | Running QUALITY mode or quality-assessment sub-step of AUDIT |

Also cross-reference `course-production-engine/references/blueprint-video.md` for the locked
eight-artefact per-module standard for self-paced video courses.

Run `scripts/validate_audit.py <dossier.md>` to programmatically check a Dossier after updating.

---

## 12. Quick trigger reference

Trigger this skill when Andrew says:
- "Audit this course" / "Review these course materials"
- "What have we built for [course]?" / "What's been produced?"
- "What's still missing?" / "What do we still need?"
- "Course status" / "Where are we up to?"
- "Gap analysis for [course]"
- "Is the [course] content ready?"
- "What's done and what's not?"
- "Production review" / "Completion check"
- "What needs to be built next?"

## Skill record
- Version: 2.1 (11 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 11)
- Full history: Notion > Skills Register > course-audit-analyser
- Recent changes (last 3):
  - 2.1 (11 Oct 2026): readiness tools routed to netlify-diagnostic-app-builder only; the analyser interprets completed diagnostics (Batch 14 companion edit)
  - 2.0 (10 Oct 2026): description trimmed with not-for lines and "content-ready" scope; 2015 Standards replaced by routing to rto-compliance-checker; routing table updated (workshop and webinar owners, landing pages, toolkits, all six SMS skills, launch checklists); VET gates aligned with the course-production-engine VET blueprint
  - 1.0 (Jun 2026): created