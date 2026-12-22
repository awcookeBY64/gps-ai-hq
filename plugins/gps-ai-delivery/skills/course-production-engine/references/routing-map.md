# Reference: Routing map

The engine is thin: it owns the methodology, the Dossier, the gates and the intake, and routes the
specialist work into the existing skill federation and a small number of new modules. This is the
master lookup.

---

## A. By production element

| Element | Routed to |
|---|---|
| Learning architecture and pedagogy (stage 1) | personal-course-developer |
| Teleprompter script, production and speaker notes, captions | descript-video-producer |
| Narrated slide module video (slides plus a voiceover) | slide-narration-video-builder |
| A report, survey or dataset turned into a short narrated module video | gps-ai-report-video-pipeline |
| Think / Feel / Do arc, module outro prompt | the engine (alongside the script) |
| Slide outline and deck | presentation-architect, then the deck tool |
| Companion tool or downloadable resource, or a set of them | gps-ai-toolkit-builder (brand-pack driven) |
| Edits to an existing role stream in a locked-blueprint video programme, or a new one once Andrew confirms | gps-ai-role-stream-builder |
| Real, named case study (judgment, enforcement action, incident) | real-case-study-builder |
| Branded Word and PDF documents, QA ("the document layer" in the blueprints) | document-formatting-branding for VET courseware; gps-ai-document-style-system for other GPS-AI Word documents; the Docs type when no file format is needed; gps-ai-brand-qa checks GPS-AI and HLA outputs |
| Scenario knowledge checks and other assessments | survey-mastery |
| Pre-course diagnostic, pathway selector, capture pages | the diagnostic builder and email-platform skills |
| Tracker row and action log updates | scripts/dossier_update.py and the master tracker |
| CPD or accreditation submission (stage 6) | the CPD and accreditation packager (cpd-accreditation.md) |

## B. By modality (blueprint-level routing)

| Modality | Primary specialist routing |
|---|---|
| Self-paced video | descript-video-producer (recorded video), slide-narration-video-builder (slides plus voiceover), gps-ai-report-video-pipeline (report to video), presentation-architect, survey-mastery, document and resource layer |
| VET-aligned | hla-course-builder for the Human-Led Leadership courses (HLA facts, level profiles, build order); training-package-analyzer, rto-compliance-checker, volume-of-learning-calculator, assessment-mapping-specialist, learning-resource-developer, legislative-compliance-checker, document-formatting-branding; ai-transformation-consulting (education-provider reference) for GPS-AI positioning to VET |
| Hybrid | the video routing plus gps-ai-workshop-developer for live sessions (gps-ai-webinar-production-line for webinars) |
| SMS micro-course | sms-course-designer, sms-re-engagement-designer, learner-emotional-arc-designer, conversion-moment-optimizer, au-sector-content-specialist, sms-analytics-interpreter |
| Workshop or webinar as part of a course | gps-ai-workshop-developer (workshops, keynotes) or gps-ai-webinar-production-line (webinars), presentation-architect |

## C. New modules built inside the orchestrator

Built as modules first; promoted to standalone skills only if they later earn independent triggers.

| Module | Role |
|---|---|
| Document and QA layer | The five-pass review, run by the engine; documents are built by the skills named in section A ("Branded Word and PDF documents") |
| CPD and accreditation packager | Assembles professional-body submissions (cpd-accreditation.md) |
| Diagnostic builder | The brand-neutral driver for diagnostics and capture pages |

A planned "resource builder" module for companion tools was never built. Since October 2026 companion tools and multi-format sets go to gps-ai-toolkit-builder.

## D. Handoff at stages 7 and 8 (not owned by the engine)

| Need | Routed to |
|---|---|
| Launch content and campaign | marketing-content-engine |
| Email nurture and sequences | email-sequence-builder |
| Thought leadership and articles | thought-leadership-writer |
| Social distribution | linkedin-content-optimizer |
| Offer, leads and funnel | hormozi-growth-system, landing-page-funnel-expert, gps-ai-lead-magnet-builder |
| Platform packaging tracker (Thinkific) | thinkific-launch-packaging-checklist |
| One combined launch checklist (content, platform, marketing) | gps-ai-master-checklist |

The engine assembles the Dossier manifest at the end of stage 6 and hands it to these skills. It does
not run launch itself.

## E. Note on the GPS-AI brand-bound skills

gps-ai-document-style-system, gps-ai-html-design-system, gps-ai-brand-qa and
gps-ai-contact-and-cta-standards encode the GPS-AI brand. The engine treats them as the GPS-AI brand
pack instance, not as the source of truth. When the operator is not GPS-AI, the engine applies that
operator's brand pack through the generic document and QA layer instead.
