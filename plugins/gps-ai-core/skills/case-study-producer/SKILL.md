---
name: case-study-producer
description: "Turns one real, completed GPS-AI client engagement into a case study the client has agreed to: a Docs case study and approval tracker, with a one-page visual brief or LinkedIn brief on request. Consent comes before drafting; works only from Andrew's records and client-approved figures and quotes, never inventing or blending clients, quotes or numbers. Triggers: case study from this engagement, client success story, write up this win, turn this testimonial into a case study. For GPS-AI client case studies use this, not marketing:draft-content, marketing:content-creation or sales:create-an-asset. Not for public cases about named organisations (real-case-study-builder), the LinkedIn posts themselves (linkedin-content-optimizer) or infographics (infographic-ideation)."
---

# Case Study Producer

Turns a single, real GPS-AI client engagement into a case study the client has agreed to, for the website, sales conversations and nurture content. The client's trust is the asset at risk, so consent comes first and every fact comes from records.

**Scope.** Deliver what Andrew asked for, at the scope he asked for. The default output is one case study as a Docs document with its approval tracker; offer the one-page visual brief and the LinkedIn brief rather than producing them every time. If a better approach exists, say so briefly, then carry on as asked. Stop and report when done.

**Length.** Web version about 800 to 1,200 words. Cover the substance without filler sections or repeated summaries.

## The rules that do not bend

1. **Never invent** a client, person, quote, number, timeline or benchmark. Missing proof stays as a bracketed placeholder, such as `[real anonymised client story]`, `[figure from client records, with date]` or `[client's own words, approved]`, and is listed for Andrew at the end.
2. **No composite case studies.** No blended clients, fictional representatives or invented quotes. There are two routes only:
   - a single real GPS-AI engagement, anonymised as the client agrees, with consent before drafting: this skill;
   - a publicly reported case about a named organisation, every fact traced to a primary source: `real-case-study-builder`.
3. **Consent before drafting.** No draft is written until the client has agreed to a case study and to the level of identification (Phase 1). The client then approves the wording before anything is published (Phase 5).
4. **Every metric carries its source and date; every quote is verbatim** or marked as edited and sent back to the speaker for approval.

If there is no real engagement behind the request (for example "a case study about AI in tourism for the Broome talk"), say so. Offer `real-case-study-builder` for a publicly reported example, or leave `[real anonymised client story]` in the host document.

## Receives from

| Source | What arrives | How to use it |
|---|---|---|
| `meeting-intelligence` Mode 8 Engagement Close-out | Outcomes table marked evidenced or not yet evidenced, up to three client quotes with where they came from, and whether the client has agreed | Preferred source. Use evidenced outcomes only; "not yet evidenced" items stay out or become placeholders. Do not re-ask for what the close-out already holds. |
| `marketing-content-engine` testimonial capture (three questions: situation before, what changed, what you would say about GPS-AI) | A short testimonial, often with no number | Produce a short proof block or a quote-card brief for `infographic-ideation`. No number is needed; never add one. Only with the client's permission. |
| `marketing-content-engine` talk "case study hook" (repurposing asset 9) | Notes on an engagement Andrew mentioned in a talk | Capture notes only, filed for later. No draft until the client agrees. |
| `ai-transformation-consulting` education provider intake (`references/sector-education-providers.md` section 8) | A completed intake: profile, governance baseline, intervention, outcomes with source and date | Use as the source pack. Its "Composite" option is no longer offered: ask which of the three levels the client has agreed to. |
| Andrew directly; other skills after delivery (`gps-ai-strategy-roadmap-generator`, `gtm-strategy-mastery`, `gps-ai-workshop-developer`, `hard-things-leadership`, `hormozi-growth-system` proof flywheel) | Wins log, Notion client page, transcript, metrics | Same gate: consent first, records only. |

## Workflow

### Phase 1: Consent and records gate

Ask only what is missing, one question at a time:

1. **Which real engagement, and where are the records?** Close-out notes, wins log, testimonial, transcript, client-supplied figures.
2. **What has the client agreed to?** Named (Full attribution), Blinded company, Industry only, or nothing yet.
3. **Where will it be used?** Website, sales conversation, LinkedIn, proposal, talk.

If the client has not yet agreed, do not draft. Capture the facts as internal notes while they are fresh, and offer the permission request as a Gmail draft (never sent), using the "may we quote you?" wording from Mode 8 Part B. The request template is in `references/approval-workflow.md`.

Minimum to proceed: the client's agreement, one challenge described from the records, and one outcome in the client's records or the client's own words.

### Phase 2: Extract and structure

| Element | Source | Purpose |
|---|---|---|
| Primary result | Client records | Headline: the strongest result the records support |
| Supporting results (3 or 5) | Client records | Depth in the Results section |
| Client quotes (2 or 3) | Transcript, testimonial, close-out | Credibility and the client's voice, verbatim |
| Challenge | Wins log, transcript | Stakes and relatability |
| GPS-AI approach | Wins log, close-out | Solution section |
| Timeline | Project records | Context for the results |

Choose the headline result that is best supported by evidence and most relevant to the readers: a time saving usually lands with operational readers, a financial result with finance readers. Metric choices, presentation and the verification questions are in `references/metrics-library.md`.

Any benchmark, market or third-party claim placed around the client's result (for example "faster than the sector average") goes through `gps-ai-content-verifier` (OWN-CLAIMS mode), which passes dated claims to `citation-currency-checker`. If it cannot be sourced, leave it out.

### Phase 3: Write the case study

Challenge, Solution, Results:

| Section | Share | Words | Focus |
|---|---|---|---|
| Headline | - | 8 to 12 | Result-led: "[result] in [timeframe]" |
| Snapshot box | - | 30 to 50 | Sector, size, challenge, timeline, key result |
| Challenge | 20% | 150 to 200 | Business problem, prior attempts, what was at risk |
| Solution | 30% | 200 to 300 | The GPS-AI approach and how the client's team carried it out |
| Results | 50% | 300 to 400 | Primary results, secondary benefits, client quote, wider impact |

Results carry half the words because that is the section prospects read closely.

Apply the identification level the client agreed to, consistently, using `references/anonymisation-examples.md`.

### Phase 4: Apply the GPS-AI voice

Read `references/voice-guidelines.md`. In short: outcomes before technology, third person, the client as the actor and GPS-AI as partner, specific and bounded claims.

- Framework names, the method (ALIGN, PROVE, SCALE) and signature phrases come from `gps-ai-brand-qa` (`references/content-checklist.md` Sections A and B). Use at most two signature phrases, and only where they follow from the argument; the "AI is 20% technology, 80% psychology." line stands alone, never inside a sentence.
- The call to action and any contact details come from `gps-ai-contact-and-cta-standards` (Reference 03, the service line that fits the engagement, or General / First contact). One call to action per format.

### Phase 5: Client approval of the wording

Build the approval tracker from `references/approval-workflow.md`: internal review, section-by-section client review, quote approvals, sensitive content flags and final sign-off. The covering message to the client is a Gmail draft, never sent. Nothing is published until the client has approved in writing (an email is enough).

### Phase 6: Optional outputs, on request

| Output | Route |
|---|---|
| One-page visual | A one-page visual brief (below) for `infographic-ideation`, built as a Design artifact because the approved wording and figures must be exact |
| LinkedIn | A short brief for `linkedin-content-optimizer`, which owns the hook, length, hashtags and timing |
| Branded printable file | Only when Andrew asks: `gps-ai-document-style-system` (branded Word, then PDF) |
| Quote card from a testimonial | A quote-card brief for `infographic-ideation`, with the client's permission |

### Phase 7: Brand QA

Run `gps-ai-brand-qa` as the last step before anything is shared: Mode 5 for the Docs document and written content, Mode 2 for a branded Word file.

## Output templates

### Case study (Docs document)

```markdown
# [Result-led headline: "[result] in [timeframe]"]

Meta description: [155 to 160 characters, for the web page]

## Snapshot
| Element | Detail |
|---|---|
| Sector | [client sector and region, at the agreed level] |
| Size | [size band, at the agreed level] |
| Challenge | [one line] |
| Timeline | [from project records] |
| Key result | [result, from client records] |

## The challenge
[150 to 200 words]

## The solution
[200 to 300 words]

> "[client's own words, approved]"
> [attribution at the agreed level]

## The results
[300 to 400 words]

- [result 1, from client records, with date]
- [result 2, from client records, with date]
- [result 3, from client records, with date]

> "[client's own words, approved]"
> [attribution at the agreed level]

## Next step
[call to action from gps-ai-contact-and-cta-standards]

## Sources and gaps (internal, removed before publishing)
- Each result: [record it came from, date]
- Each quote: [where it was said, verbatim or edited, approval status]
- Missing proof listed for Andrew: [placeholders still open]
```

### One-page visual brief (for infographic-ideation)

```yaml
title: "[case study title]"
handoff_to: infographic-ideation
build: Design artifact (exact wording)
sections:
  header:
    headline: "[result-led headline, at most 12 words]"
    subhead: "[sector and challenge type, at the agreed level]"
  snapshot: [sector, size, timeline, key result]
  challenge: {word_limit: 50, content: "[condensed challenge]"}
  solution: {word_limit: 75, content: "[condensed solution]", method_stage: "[ALIGN, PROVE or SCALE]"}
  results:
    word_limit: 100
    callouts: ["[result 1]", "[result 2]", "[result 3]"]
    quote: "[approved quote, at most 20 words]"
    attribution: "[at the agreed level]"
  cta: "[from gps-ai-contact-and-cta-standards]"
```

### LinkedIn brief (for linkedin-content-optimizer)

```
Case study LinkedIn brief
Headline result: [result, from client records]
Approved quote: [verbatim, with attribution at the agreed level]
The lesson for similar organisations: [one or two sentences]
Permission status: [what the client agreed to, and any embargo date]
Link: [where the full case study is published]
```

## Before handing back

- The client agreed before drafting, at the level used throughout.
- Every result has a source and date; every quote is verbatim or marked edited and sent for approval.
- No invented or blended client, person, quote, number or benchmark; open placeholders are listed for Andrew.
- Challenge, Solution, Results is roughly 20, 30, 50.
- Framework names, signature phrases and the call to action come from their owning skills.
- British English; the approval tracker is ready; `gps-ai-brand-qa` has run.

## Sends to and references

- `infographic-ideation`: one-page visual brief or quote-card brief (Design build).
- `linkedin-content-optimizer`: LinkedIn brief.
- `gps-ai-document-style-system`: branded Word or PDF, on request only.
- `gps-ai-content-verifier`: benchmark, market or third-party claims around the result.
- `gps-ai-contact-and-cta-standards`: call to action and contact details.
- `gps-ai-brand-qa`: last step.
- `real-case-study-builder`: when the case is a publicly reported one about a named organisation, not GPS-AI's own work.
- `thought-leadership-writer`: pull-quote and SEO patterns for the web version.

## Reference files

| File | What it holds | When to read it |
|---|---|---|
| `references/voice-guidelines.md` | Voice, patterns to avoid, tone by section, quote rules | Every case study |
| `references/approval-workflow.md` | Permission request, approval tracker, approval steps | Phase 1 and Phase 5 |
| `references/metrics-library.md` | Results by engagement type, presentation, verification | Phase 2 |
| `references/anonymisation-examples.md` | The three identification levels, with placeholder examples | Phase 3, and whenever the level is unclear |
| `assets/examples/case-study-skeleton.md` | A worked structure with placeholders only | When the shape of a finished case study helps |

There is no worked example with real content yet. When Andrew has his first real case study and the client agrees to its use as an example, it can replace the skeleton.

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > case-study-producer
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): rewrite; consent gate before drafting; composite case studies removed (two routes only: one real consented engagement here, public named cases in real-case-study-builder); fictional worked example and invented anonymisation examples replaced by placeholder skeletons; Docs output by default; one-page visual via infographic-ideation (Design build), LinkedIn as a brief to linkedin-content-optimizer, branded file only on request; receives from meeting-intelligence Mode 8, marketing-content-engine testimonial capture and ai-transformation-consulting's education intake; frameworks, phrases and call to action from their owning skills; British English and hyphens
  - 1.0 (before October 2026): original case study producer; no earlier Skill record
