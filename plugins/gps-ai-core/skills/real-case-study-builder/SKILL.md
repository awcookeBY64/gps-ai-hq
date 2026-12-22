---
name: "real-case-study-builder"
description: "Builds verified case studies from publicly reported events about named organisations (court judgments, regulator actions, publicised incidents, published success stories) for GPS-AI courses, keynotes, workshops, articles and proposals. Finds a suitable case if none is given, then checks every claim against the primary record before drafting and logs each correction. Triggers: real case study, find a real example, add a real case, verify this real case, is this case accurate, turn this judgment into course content. For named public cases use this, not marketing:draft-content. Not for GPS-AI's own client stories (case-study-producer), fact-checking a whole draft (gps-ai-content-verifier), a currency-only re-check (citation-currency-checker) or invented scenarios."
---

# Real Case Study Builder

Turns a publicly reported event or example about a named organisation (a court judgment, a regulator enforcement action, a publicised incident, or a published success story) into material for a course, keynote, workshop, article or proposal that will not embarrass GPS-AI or the people named. This is verification first, not creative writing: the parties are real, so an error carries legal and reputational risk.

**Scope.** Deliver what Andrew asked for, at the scope he asked for: a fact check of one case is not a course integration. If a better approach exists, say so briefly, then carry on as asked. Stop and report when done.

**Length.** Each case: the verified facts, then the corrected content at the length the host format needs (a keynote example is a paragraph; a course case is a full section). No filler sections or repeated summaries.

**Not this skill.** GPS-AI's own client work goes to `case-study-producer` (consent-based, from Andrew's records). A fact check of a whole draft with no case to build goes to `gps-ai-content-verifier`. A currency-only re-check of an existing document goes to `citation-currency-checker`. Invented or illustrative scenarios are not real cases and are never built here.

## Trigger phrases

"add a real case study on [X]", "find me real examples of [X] for the workshop", "here's a draft case study, review and correct it", "turn this court case into course content", "is this case study accurate", "verify this against the actual judgment", "real case for module [X]", "a real success story for my keynote".

## Fair reporting

- Use the decision-maker's own findings and wording where possible.
- Describe untested claims as allegations, and say who made them.
- Check whether the matter was appealed, overturned or settled (the currency check covers this).
- Never present media attribution as a court or regulator finding.
- If a named individual, rather than an organisation, is central to the case, flag it to Andrew before anything is published.

## Workflow

### Phase 1: Intake and discovery

Establish, from the request or the uploaded draft, asking one question at a time for anything missing:

1. **Which case?** The full case name and citation for a legal matter; the organisation and year for an incident or success story.
2. **Where will it be used?** A course module (which course and module, and does the module exist yet?), or a keynote, workshop, article or proposal.
3. **What has Andrew supplied?** A draft script or summary is a first draft to correct, never verified fact.

**If Andrew has no case yet**, search for candidates and offer up to three, each with a link to its primary record (the judgment, the regulator's release, the organisation's own published report) and one line on why it fits. He picks one before verification starts. Never offer a case on media reports alone, and do not offer one that rests on a poorly evidenced statistic. Where it suits the purpose, offer a balance of cautionary and positive examples.

### Phase 2: Verification (before writing any new content)

Run `gps-ai-content-verifier` in **THIRD-PARTY** mode, handling **SUGGEST** or **FIX** (every change flagged, never silent), against every material claim: names, dates, dollar figures, the judge or decision-maker, the finding, the outcome or penalty, published results, and any attribution to a named third party. The verifier hands dated claims (dates, penalties, appeal status, published figures) to `citation-currency-checker` itself, so one call covers both truth and currency.

Sources in order: the primary record first (the judgment, the regulator's own release or undertaking, the organisation's own report), then reputable secondary sources (law-firm case notes, contemporaneous independent media), then web search for anything still unconfirmed. Where a claim is supported by media but not stated in the primary record (for example an attacker's identity that a judgment does not name), say so plainly in the output.

What each rating means for the case:

| Verifier rating | In the case content |
|---|---|
| VERIFIED | In, as fact, with source and date checked |
| MOSTLY TRUE | In, with the caveat stated |
| PARTIALLY TRUE | In only as corrected |
| UNVERIFIABLE, FALSE / MISLEADING, or currency "verify live" | Out; recorded in the considered-and-not-included section with the reason |

If the case as a whole cannot be verified against any primary or reputable secondary source, it is not used as a real case. Drop it, record it as considered-and-not-included with the reason, and offer to find another (Phase 1 discovery).

### Phase 3: Correction log

One entry per case: what the draft claimed, what verification found, and what changed. Never correct silently: the log is how Andrew sees the correction was made rather than assumed. It is delivered alongside the corrected content.

### Phase 4: Where the case goes

**Not for a course** (keynote, workshop, article, proposal): skip Phase 5. Deliver the verified facts, the corrected text and the correction log (Phase 6), and hand to the owning skill (Hand-offs below).

**For a course:** read the course's Production Dossier and domain pack first; do not invent a structure. Produce an integration map (case, verified?, where it belongs, status) so the course owner sees at a glance what is ready and where.

### Phase 5: Status and staging (courses only)

- **Target module already built:** the corrected case goes into it, subject to the module's own five-pass review.
- **Target module not built yet:** register the case in the Dossier (via `course-production-engine`'s `scripts/dossier_update.py`, or the course's own Dossier tooling) with status `in_review` and the note "Staged source material: facts verified [date]; not yet built into [module]". It becomes `validated` only after the module's own five-pass review when the module is built.
- When the case is built into its module, run a fresh **currency check (citation-currency-checker)**, because real legal and regulatory matters keep moving: appeals, later decisions, amended penalties. It runs alongside the module's passes 1 and 2. The module then goes through its normal five-pass review, including the scripted pass 5.
- A case that could not be verified is recorded as considered-and-not-included, with the reason, so the decision is not lost if the same material resurfaces.

### Phase 6: Output

A Docs document by default; for a course, through the course's document layer (`course-production-engine`'s routing map); a specific file format only when Andrew names one. It contains:

1. Purpose and status.
2. **Facts as verified**, one table per case:

   | Fact | Source (name and link) | Date checked | Verifier rating |
   |---|---|---|---|

3. The corrected content for each case.
4. The integration map (courses only).
5. Considered and not included, with reasons.
6. **Review log:** the verification findings, the correction log and the currency-check log (citation-currency-checker's columns: claim, source, date checked, status, note).

## Hand-offs

| To | When |
|---|---|
| `gps-ai-content-verifier` (THIRD-PARTY) | Phase 2, every time |
| `citation-currency-checker` | Through the verifier at Phase 2, and again when a staged case is built into its module |
| `course-production-engine` | Dossier registration and status; the module's production route from its routing map |
| `gps-ai-workshop-developer` | A verified case for a workshop or keynote |
| `presentation-architect` | A verified case going into a deck |
| `thought-leadership-writer` | A verified case in an article |
| `proposal-generator` | A verified case cited in a proposal |
| `gps-ai-brand-qa` | Last step before any delivery: Mode 5 for Docs and written content, Mode 2 for a Word file |

## Before handing back

- Every material claim traces to a primary or clearly attributed secondary source, not the original draft, with a date checked.
- No media attribution is presented as a court or regulator finding; allegations are labelled as allegations.
- Every correction is logged, not silently applied.
- Real cases are clearly distinct from any illustrative scenarios in the same course or talk.
- The integration map names the real module architecture (courses only).
- Anything unverifiable is out of the content and recorded with its reason.
- A staged case is `in_review`, not `validated`, with the currency check noted for production time.
- House style: British English, hyphens not dashes, no banned words, signature phrases exact and only where they fit.

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for multi-case course integrations
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > real-case-study-builder
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): widened to publicly reported examples in general (including published success stories) and non-course uses (keynotes, workshops, articles, proposals); discovery step; staged cases held at `in_review`, not `validated`; "pass 5" renamed the currency check (citation-currency-checker), run alongside the module's passes 1 and 2; verifier ratings mapped to inclusion; date-checked column; unverifiable cases dropped, no longer routed to composites; Docs output by default; fair-reporting rules; description with not-for and guard lines
  - 1.0 (before October 2026): original real case study skill; no earlier Skill record