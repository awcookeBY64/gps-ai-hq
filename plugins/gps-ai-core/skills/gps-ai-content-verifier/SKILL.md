---
name: "gps-ai-content-verifier"
description: "Fact-checks GPS-AI content claim by claim against uploaded sources, GPS-AI's references and the web, and rates each claim (verified, mostly true, partially true, unverifiable, proprietary, false). Works on AI drafts, Andrew's own claims or third-party material; reports, suggests fixes or returns a clean version, and sends dated claims to citation-currency-checker. Use for \"fact check this\", \"verify the stats\", \"is this true\", \"check my claims before I publish\", \"verify my keynote\". For GPS-AI fact-checking use this, not marketing:brand-review or data:validate-data. Not for a currency-only re-check (citation-currency-checker), which laws apply (legislative-compliance-checker) or brand and voice (gps-ai-brand-qa)."
---

# GPS-AI Content Verifier

The front door for fact-checking GPS-AI content: is this claim true, and can we prove it? It works claim by claim on AI-generated drafts, Andrew's own claims and third-party material, rates each claim and, if asked, suggests fixes or returns a clean version. Dated claims also get the use-by-date check from `citation-currency-checker`, so one request covers both.

Scope: check the content asked about, at the scope asked. If a better approach exists, say so in a line and carry on. Stop and report when done. Ask Andrew any question one at a time.

Length: one entry per claim and a short scorecard. No filler sections and no repeated summaries.

Read `references/verification-rubric.md` at Step 2. It holds the claim types, source quality tiers, Australian sources and the GPS-AI consistency checks.

## Step 0 - Set up the run

Three settings. Infer each from the request and say what you assumed; ask only about what is genuinely unclear, one question at a time.

**Mode - what is being checked?**

| Mode | Use for |
|---|---|
| **AI-GENERATED** | Content produced by Claude or another AI that will be published or sent (the default) |
| **OWN-CLAIMS** | Andrew's own assertions in a keynote, deck, briefing, proposal or workshop |
| **THIRD-PARTY** | An article, research paper, client document or competitor claim |

**Handling - what happens when a problem is found?**

| Option | What it does |
|---|---|
| **REPORT** | Flag, classify and explain each problem; no rewrites |
| **SUGGEST** | Flag each problem and propose corrected wording (the default) |
| **FIX** | Return a fully corrected version, with a list of what changed |

**Format - how are the findings delivered?**

| Option | Use for |
|---|---|
| **Chat** | Quick checks, and every call from another skill (the default) |
| **Docs document** | A report Andrew wants to keep or share (Claude's Docs type) |
| **Branded Word** | Only when Andrew asks for Word, or the report goes to a client as a formal document |

## Step 1 - Take in the content and the sources

Content can be pasted text, an uploaded file (.docx, .pdf, .pptx, .txt), a URL (fetch it) or a file already in the conversation.

Check sources in this order:

1. **Uploaded documents.** In AI-GENERATED mode these are the ground truth: the check is whether the AI's draft matches its source.
2. **GPS-AI's own references**, for GPS-AI frameworks, products and positions. To read another skill's file, search `**/<owner-skill>/references/*.md` (or `**/<owner-skill>/SKILL.md`) and read it; if it cannot be found, ask Andrew to attach it.
   - Framework names, correct forms and element counts: gps-ai-brand-qa `references/content-checklist.md` Section B.
   - Framework detail and exact wording (for example the master 5-Point Human Check, section 1E): ai-transformation-consulting `references/gps-ai-frameworks.md`.
   - Concepts GPS-AI features in its content (for example Hollow Pipeline, Performance Paradox, Workslop Problem): the "Proprietary IP to feature" line in marketing-content-engine `SKILL.md`.
   - Diagnostic instruments: gps-ai-diagnostic-analyser references. Governance standards: iso-42001-implementation references. Financial models and benchmarks: roi-business-case-builder references. Published positions: thought-leadership-writer references.
3. **Web search**, for every external claim: statistics, research findings, regulation, market data, standards and benchmarks.

House voice is not a fact source; it belongs to gps-ai-brand-qa.

If web search is unavailable, say so at the top of the findings, rate each external claim UNVERIFIABLE with the note "not checked: no web access", and never rate a claim VERIFIED from memory.

## Step 2 - Extract the claims

A claim is any statement that could be true or false. Leave out opinions clearly framed as opinions. For each claim record the claim (exact quote or close paraphrase), its type and the source tier you will use.

Claim types (detail in the rubric, section 1): statistical, causal, definitional, predictive, attributional, regulatory or legislative, and proprietary (GPS-AI IP).

Mark every **dated claim** for Step 3c: a statistic with a year or described as "latest" or "current", an annual figure, a law, standard or regulator's guidance, a deadline or commencement date, a named version of a standard.

## Step 3 - Verify

### 3a. GPS-AI frameworks and products

A claim about a framework or product named in the owners listed in Step 1 is rated **PROPRIETARY**: Andrew is the authority, so do not look for external proof. Do check it against the owners: exact name and element count (gps-ai-brand-qa Section B, checks B1 to B3), exact wording (the frameworks file), and the consistency checks in rubric section 5.

Confirmed by Andrew on 11 October 2026 as his own and in use, and not yet in the owners (move to the frameworks owner at its next review):
- 4R Intervention Model
- Pipeline Audit
- AI Strategy Canvas
- The Workforce Cliff

If a name looks like GPS-AI IP but appears in none of these places, do not rate it PROPRIETARY. Ask Andrew whether it is his, and note that an unapproved framework name fails gps-ai-brand-qa check B1.

### 3b. External claims

For each claim: search for supporting evidence, search for contradicting evidence, judge the source quality (rubric section 2), then rate it (Step 4).

- Regulatory and legislative claims are checked against the primary source (the Act, the standard, the regulator's own guidance), never a secondary summary. Australian primary sources are in rubric section 3.
- Whether a law applies to a unit, lesson or document: legislative-compliance-checker. RTO Standards clauses: rto-compliance-checker `references/standards-2025.md` (the Standards for RTOs 2025).

#### Discredited sources

Do not rate a claim VERIFIED on these, and flag them wherever they appear, including when a client quotes them:
- The MIT NANDA "95% of generative AI pilots fail" figure (*The GenAI Divide: State of AI in Business 2025*), and any restatement of the 95% figure, cited or not: debunked, because the research and evidence do not stand up. Detail and safer alternatives: gps-ai-webinar-production-line `references/05-excluded-sources.md`.
- The retracted Toner-Rodgers paper on AI and materials-science productivity: withdrawn, so never cite it as evidence.

Add to this list only when Andrew confirms a source is discredited.

### 3c. Dated claims

Hand the dated claims to `citation-currency-checker`. It checks each against its live source today, applies GPS-AI's one age rule and returns a log with the source, date checked and status. Do not apply a separate age limit here. Fold its status into the rating:

| Currency status | Effect on the rating |
|---|---|
| current | The rating stands; add the date checked to the evidence |
| current, noted "past the age limit" | No better than MOSTLY TRUE; suggest a newer source, or dating the figure in the text |
| superseded - needs updating | No better than PARTIALLY TRUE; the suggested fix gives the newer figure, version or date |
| attribution needs correction | PARTIALLY TRUE, or FALSE / MISLEADING if the wrong attribution changes the meaning |
| verify live | No better than MOSTLY TRUE, noting "currency not confirmed" |

## Step 4 - Rate each claim

| Rating | Label | Meaning |
|---|---|---|
| ✅ | **VERIFIED** | Strong support from quality sources, and current |
| 🟡 | **MOSTLY TRUE** | Right in direction, with a caveat or nuance that matters |
| 🟠 | **PARTIALLY TRUE** | Some truth, but also a significant inaccuracy or an out-of-date figure |
| ⬜ | **UNVERIFIABLE** | No credible source found; cannot be confirmed or denied |
| 🔵 | **PROPRIETARY** | GPS-AI IP; Andrew is the authority; checked for name, wording and consistency only |
| ❌ | **FALSE / MISLEADING** | Contradicted by credible evidence, or framed in a materially misleading way |

Calibrate: thin evidence or a low-tier source does not earn VERIFIED. Never invent a source; if none is found, the claim is UNVERIFIABLE. In FIX handling, a claim that cannot be supported is removed or replaced with a bracketed placeholder such as "[sourced statistic]", never with an invented figure.

## Step 5 - Deliver the findings

### Chat

```
GPS-AI CONTENT VERIFIER - [MODE] - [date]
Content: [title or description]

[#] CLAIM: "[exact claim]"
    TYPE: [claim type]
    RATING: [symbol] [LABEL]
    EVIDENCE: [what was found, or not found]
    SOURCE: [source name, tier, date checked for dated claims]
    SUGGESTED FIX: [corrected wording - SUGGEST and FIX only]

SCORECARD
  Verified [n] | Mostly true [n] | Partially true [n]
  Unverifiable [n] | Proprietary [n] | False or misleading [n]
  Total claims [n]

OVERALL: [one sentence, for example "Factually clean, with two caveats to address before publication."]

PRIORITY ACTIONS
  1. [most important fix]
  2. [next]
  3. [next, if any]

CLEAN VERSION (FIX only)
[full corrected content, then a short list of what changed]
```

### Docs document or branded Word

Same content in this order: summary (scorecard table and overall assessment), claim-by-claim findings (one table row per claim), priority actions with recommended wording, and the clean version (FIX only). Use the rating labels in tables rather than the symbols.

- **Docs document:** Claude's Docs type, titled "Content Verification Report - [content title] - [date]".
- **Branded Word:** build with `gps-ai-document-style-system` and the `docx` skill. Contact details and the call to action in the footer come from `gps-ai-contact-and-cta-standards`; never retype them. Run `gps-ai-brand-qa` before it goes to a client.

## Step 6 - When another skill calls this one

Many skills send their statistics and claims here; thought-leadership-writer and proposal-generator run it as a set step. A caller that names no settings gets **AI-GENERATED, SUGGEST, Chat**. A mode, handling or format the caller asks for wins: for example proposal-generator asks for OWN-CLAIMS, and technical-research-translator and real-case-study-builder ask for THIRD-PARTY. Start with "Running gps-ai-content-verifier on this output before delivering final content." and return the findings to the caller.

roi-business-case-builder sends its benchmark figures here before any board document (dated ones go on to citation-currency-checker).

## After the check

Offer, where they fit:
- `gps-ai-brand-qa` for brand, house voice, banned words and framework naming (its content checklist, Section B).
- `gps-ai-prompt-improvement` when a poorly structured prompt caused the errors.

## Not this skill

- A currency-only re-check of dates, deadlines or report editions: `citation-currency-checker`.
- Which laws apply, or whether an Act is current when Andrew asks directly: `legislative-compliance-checker`.
- Brand, voice and British English: `gps-ai-brand-qa`.
- RTO Standards compliance of training documents: `rto-compliance-checker`.

## Skill record
- Version: 2.2 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for long third-party documents with many claims
- Reviewed with: skill-optimiser v1.1 (Batch 13)
- Full history: Notion > Skills Register > gps-ai-content-verifier
- Recent changes (last 3):
  - 2.2 (11 Oct 2026): discredited-sources list added (moved from the retired ai-role-analyst-maintainer, Batch 15)
  - 2.1 (11 Oct 2026): roi-business-case-builder now named as a caller for its benchmark figures (Batch 14 companion edit)
  - 2.0 (11 Oct 2026): front door for fact-checking; dated claims handed to citation-currency-checker, which owns the one age rule (">3 years" and the rubric's date table removed); Standards for RTOs 2025 and DEWR replace 2015 and DESE; GPS-AI IP read from its owners, plus four names Andrew confirmed on 11 October 2026; output defaults Chat, Docs document, branded Word only when asked or for a client; one question at a time; no-web fallback; contact details and voice pointed to their owners; description shortened with not-for and guard lines; "auto-triggers" claim corrected