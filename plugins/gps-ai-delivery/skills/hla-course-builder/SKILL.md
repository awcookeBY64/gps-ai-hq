---
name: "hla-course-builder"
description: "Plans and runs Andrew's Human-Led Leadership for the AI Era courses at any level: 52939WA Certificate II (Andrew's draft content), 52933WA Certificate III (accredited, content with the partner RTO, LMS launch 2027) and 52938WA Certificate IV (no content yet). Holds the HLA facts per level, decides what to build and in what order, tracks state and routes each task to the right VET skill. Use for HLA, Human-Led Leadership, HLL, Cert II, III or IV in Human-Led Leadership, unit codes HLA201 to HLA412 or HLAHCL, HLAERL and HLADCE codes, the Five HLL Principles, HLA build plan, micro-credentials or the RTO hand-over. Not for other qualifications or Thinking Alongside AI (course-production-engine), Standards checks, TAS or validation packs (rto-compliance-checker), mapping matrices (assessment-mapping-specialist), teaching content (learning-resource-developer), unit facts (training-package-analyzer) or building the branded files (document-formatting-branding)."
---

# Human-Led Leadership for the AI Era: course builder

This skill is the HLA site manager. It knows the three HLA courses, decides what to build next and in what order, and hands each job to the specialist skill that does it. The general method for building any VET qualification lives in `course-production-engine` (`references/blueprint-vet.md`); this skill applies that method to HLA.

## Start every session

1. **Which level?** Cert II, Cert III or Cert IV. If Andrew has not said, ask. Then read that level's profile (table below). Never carry one level's facts, unit codes, tool set or artefact set into another.
2. **Where is the work up to?** Live build state lives in that level's Production Dossier (`course-production-engine`, `references/production-dossier.md`), kept with the course files. If there is no Dossier, read the profile's status section and offer to start one.
3. **Say the state and propose the next tasks** in one short message ("Cert III: hand-over set with the RTO. Proposed next: ..."). Wait for Andrew's go-ahead before producing files.

## The three courses (October 2026)

| Course | Course outline | Content status | Profile |
|---|---|---|---|
| 52939WA Certificate II | Accredited | Andrew's own draft (units 201 to 209, built 2025 to June 2026). Not reviewed by an RTO or the regulator; likely submitted in 2027 | `references/profile-cert-ii.md` |
| 52933WA Certificate III | Accredited | Content handed to the partner RTO, which has been reviewing it and is loading it onto its LMS for a 2027 launch. The RTO may have adapted it; Andrew does not know how | `references/profile-cert-iii.md` |
| 52938WA Certificate IV | Accredited | No learning content. Early draft templates only | `references/profile-cert-iv.md` |

Partner RTO (October 2026): Futures Education & Training, registered with TAC (WA), planning ASQA registration later. If the partner or regulator may have changed, ask "which RTO and which regulator?".

Andrew may move between levels in one session; re-run step 1 each time the level changes.

## Rules for every level

- **Unit facts come from the course document**, never from memory. Cert III: the Curriculum Guide copy in `training-package-analyzer` (`references/courses/52933WA-curriculum-guide.md`). Cert II and Cert IV: the Curriculum Guide PDFs in Andrew's folder (paths in the profiles) until copies are added to `training-package-analyzer`.
- **Unit codes for Cert II and Cert IV are unconfirmed.** Two code sets exist (plain, such as HLA201, and stream codes, such as HLAHCL201). Before building anything that carries a code (file names, covers, matrices), ask Andrew to confirm against training.gov.au. Its pages come back empty to a web fetch, so ask him to check or download the page.
- **Andrew's folder is the hand-over master, not the live version.** For Cert III the RTO's LMS copy may differ. Confirm with the RTO before relying on Andrew's copy for anything RTO-facing (validation packs, change requests, mapping updates).
- **Leave existing documents as they are.** The HLA brand pack and copyright line (`document-formatting-branding`) apply to new documents only. Do not restyle, re-brand or change the copyright of an existing Cert II or Cert III file, even when it is open for other edits, unless Andrew asks.
- **The Five HLL Principles** (Cert II documents and HLA marketing material): Empathy, Ethics, Collaboration, Personal Values, Social Awareness. "Inclusion" and "Reflection" are not principles. Check every new Cert II document for the exact set by reading it before calling it done. Cert III and Cert IV course documents do not name these principles as a set, so do not add them there unless Andrew asks.
- **The assessment tool set is set per level** in the profile. Cert III varies by unit; read that unit's assessment kit.
- **No "compliant" verdicts.** Outputs are "ready for RTO validation" or "for RTO sign-off"; the RTO's credentialled validators decide.
- Confirm before overwriting or deleting any file. British English; hyphens, not em or en dashes.

## Who does what

| Task | Skill |
|---|---|
| The general VET build method, Production Dossier, gates and five-pass review | `course-production-engine` (VET blueprint) |
| Unit facts, packaging rules, unit currency | `training-package-analyzer` |
| Hours, pacing, volume of learning justification | `volume-of-learning-calculator` |
| Session plans, learner workbook and facilitator guide content, activities | `learning-resource-developer` |
| Assessment mapping matrix (one agreed layout: `references/amm_layout.md`) | `assessment-mapping-specialist` |
| Standards checks, TAS drafting and checks, pre-use review, validation packs, audit preparation | `rto-compliance-checker` |
| Which legislation a unit needs, and whether it is current | `legislative-compliance-checker` |
| Building or fixing the branded Word files (HLA brand pack) | `document-formatting-branding` |
| Slide decks | `presentation-architect` |
| Content quality, gaps or launch-readiness review | `course-audit-analyser` |
| Marketing and launch content | `marketing-content-engine` |

This skill keeps the HLA-specific decisions: which artefacts each level needs, the build order, the level profiles and the Five HLL Principles.

## Finishing a session

List what was produced and where it was saved, update the Production Dossier, and name the next step. A unit is done only when every artefact in that level's set has passed the five-pass review and the `gps-ai-gauntlet` run for that unit or batch (both through `course-production-engine`) and Andrew has approved it.

## Reference files

| File | Read it when |
|---|---|
| `references/profile-cert-ii.md` | Working on the Certificate II |
| `references/profile-cert-iii.md` | Working on the Certificate III |
| `references/profile-cert-iv.md` | Working on the Certificate IV |
| `references/cert-ii-document-specs.md` | Building a new Cert II document of one of the 12 types |

## Skill record
- Version: 2.3 (13 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for whole-level planning
- Reviewed with: skill-optimiser v1.1 (Batch 11)
- Full history: Notion > Skills Register > hla-course-builder
- Recent changes (last 3):
  - 2.3 (13 Nov 2026): Cert II document specs name the owner of the copyright line (gps-ai-contact-and-cta-standards Section 1) and the HLA pack's licensing wording; wording unchanged; existing files still keep theirs (Sweep 2)
  - 2.2 (18 Oct 2026): a unit is done only after the gps-ai-gauntlet run through course-production-engine
  - 2.1 (10 Oct 2026): Cert II profile records where the June 2026 draft set lives (P26-010 project folder)