---
name: "citation-currency-checker"
description: "Checks that every statistic, date, regulatory claim or named standard in content is still current against a live, dated primary source, flags anything stale, superseded or misattributed, and records the date checked. Use for \"check currency on this\", \"are these stats still current\", \"has this deadline changed\", \"currency check before we publish\", or when another skill asks whether a fact, Act or deadline is still current. For GPS-AI content use this, not data:validate-data. Not for first-pass fact-checking (gps-ai-content-verifier), which laws apply or an Act's currency asked directly (legislative-compliance-checker, which calls this skill) or brand and voice (gps-ai-brand-qa)."
---

# Citation Currency Checker

The use-by-date check for GPS-AI content. A claim can be well sourced and still out of date: an annual report has a newer edition, a deadline has moved, a standard has a new version. This skill checks each dated claim against the live state of its source today and holds GPS-AI's one age rule. `gps-ai-content-verifier` checks whether a claim is true at all and hands its dated claims here.

Scope: check the claims asked about, at the scope asked. If a better approach exists, say so in a line and carry on. This is a check, not a rewrite. Stop and return the log when done. Ask Andrew any question one at a time.

## How to run it

1. **Pick out the dated claims**: statistics, percentages and cost figures, regulatory dates and deadlines, named Acts, standards and frameworks, and attributions to a named report or organisation.
2. **Check each against its live source today**, not as it stood when the draft was written. Look especially for proposed delays to a law that have since been enacted or dropped, an annual report replaced by a newer edition, and a standard or framework with a newer version. For an Act or regulation, confirm its current name, status, recent amendments and commencement dates.
3. **Check attribution and jurisdiction**: the named source says it, and a global figure is not presented as Australian (or the other way round).
4. **Apply the age rule** below.
5. **Log one row per claim** (format below). Never silently correct a superseded claim: flag it for the author's decision, in line with GPS-AI's rule that content discrepancies are never resolved silently. If web search is unavailable, mark every row "verify live" and say why at the top of the log.

## Where to check

- Acts and regulations: legislation.gov.au (Commonwealth) or legislation.wa.gov.au (WA, the GPS-AI default), or the other state's register.
- Regulators: the regulator's own site (for example ASQA, the WA Training Accreditation Council, OAIC, ATO, ASIC, APRA, Fair Work Commission). RTO Standards clauses: rto-compliance-checker `references/standards-2025.md`.
- Statistics: ABS, or the publisher's latest edition of the report or survey.
- Standards: the issuing body (ISO, Standards Australia, NIST). Claude's own knowledge is not a source for a "current" position.

## How old is too old (GPS-AI's one age rule)

Other GPS-AI skills, gps-ai-content-verifier included, point here rather than set their own limits. Age runs from when the data were published, not from when the draft cited them.

| Domain | Flag if older than |
|---|---|
| AI adoption rates and AI use surveys | 18 months |
| AI model capabilities | 12 months |
| AI regulation, policy and regulator guidance | 12 months |
| VET enrolment and workforce data | 24 months |
| General business statistics | 36 months |
| Acts, regulations and standards | No fixed age: check amendments, replacements and commencement dates every time |

A claim inside its limit is still flagged if a newer edition or version exists. A claim past its limit is flagged even if no newer figure exists: log it current with the note "past the age limit: find a newer source or date it in the text".

## Log format

| Claim | Source checked (name and link) | Date checked | Status | Note |
|---|---|---|---|---|

Status is one of: **current**; **superseded - needs updating** (give the newer figure, version or date in the note); **attribution needs correction**; **verify live** (could not be confirmed today; the same as "could not verify"). Date checked is the day of the check, written like 11 October 2026.

Where the log goes:
- Called by another skill: return the log to that skill, which records it its own way (a review log, a variant's system note, a coverage matrix).
- A document that carries its own review log (course and role-stream documents): embed it there, so a reader can see the currency check was run rather than assumed.
- Asked directly: give it in chat, or as a Docs document if Andrew wants to keep it.

## Skills that call this one

legislative-compliance-checker (is each Act current), au-sector-content-specialist (regulatory and factual claims in sector variants), learning-resource-developer and personal-course-developer (statistics and dated claims in course content), rto-compliance-checker (citations), gps-ai-toolkit-builder (anything dated in a kit's master), real-case-study-builder (its currency check, at verification and again when a staged case is built into its module) and gps-ai-content-verifier (dated claims found during a fact check). In course-production-engine this check sits alongside passes 1 and 2; pass 5 there is the scripted validation, so "run the fifth pass" on its own means that script, not this skill.

## Not this skill

Whether a claim is true or well supported at all: gps-ai-content-verifier. Which laws apply, or whether an Act is current when Andrew asks directly: legislative-compliance-checker, which calls this skill. Brand, voice and British English: gps-ai-brand-qa. Whether an argument holds up is not checked here.

## Skill record
- Version: 2.1 (11 October 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1 (Batch 13)
- Full history: Notion > Skills Register > citation-currency-checker
- Recent changes (last 3):
  - 2.1 (11 Oct 2026): real-case-study-builder caller line reworded to its "currency check" (Batch 14 companion edit)
  - 2.0 (11 Oct 2026): GPS-AI's one age rule moved in from gps-ai-content-verifier; date-checked column and "verify live" status; where-to-check list; output home outside courses; no-web fallback; all seven callers named; "run the fifth pass" trigger removed (clashed with course-production-engine); verifier no longer described as a brand checker; trigger phrases, scope line and not-for lines both ways
  - 1.1 (10 Oct 2026): caller pointers added (Batch 11 companion edit)