# Scoring Rubric: Confidence and Implementation Horizon

Apply these rubrics consistently across all output modes. Scoring is mandatory — never
present findings without a confidence score and implementation horizon.

---

## CONFIDENCE SCORING (Evidence Quality)

Confidence scores assess the strength of evidence behind a research claim, finding,
or strategic implication. Apply to every major claim.

### ★★★★★ — Established / High Confidence

**Research characteristics**:
- Peer-reviewed publication in credible journal or published by major research institution
- Large, well-designed study (significant n, controlled variables, reproducible methodology)
- Multiple independent studies reaching consistent conclusions
- No significant methodological criticism from the scientific community
- Findings have been replicated by independent researchers

**Language to use**: "The evidence is clear...", "Research consistently shows...",
"Well-established finding...", "Strong empirical support..."

**Examples in AI context**: Documented capability benchmarks of specific models;
well-replicated findings about human-AI interaction patterns; established governance
framework effectiveness from longitudinal studies

---

### ★★★★☆ — Strong / Good Confidence

**Research characteristics**:
- Published by credible institution (major tech company research lab, top university, government body)
- Reasonable study design with minor methodological limitations
- Limited independent replication, but internally consistent
- Peer review or equivalent rigorous review process
- Findings align with practitioner experience and adjacent research

**Language to use**: "Research strongly suggests...", "Credible evidence indicates...",
"Well-supported finding...", "Strong evidence for..."

**Examples in AI context**: Single-institution studies from DeepMind, OpenAI, MIT, Stanford
with sound methodology; industry benchmarks from credible technology organisations;
practitioner surveys with large, representative samples

---

### ★★★☆☆ — Moderate / Reasonable Confidence

**Research characteristics**:
- Published by a credible source but limited study scope
- Plausible methodology with notable limitations (small n, single context, limited timeframe)
- Not yet replicated independently
- Logically sound argument supported by partial evidence
- Consistent with theoretical frameworks even if empirical support is limited

**Language to use**: "Research indicates...", "There is reasonable evidence for...",
"The finding is plausible and evidence-supported...", "Evidence suggests, with moderate confidence..."

**Examples in AI context**: Preliminary research on emerging AI behaviours; limited-scope
pilots with preliminary findings; expert opinion backed by case evidence rather than systematic study

---

### ★★☆☆☆ — Limited / Low Confidence

**Research characteristics**:
- Early-stage research with significant methodological limitations
- Theoretical argument with limited empirical support
- Single case study or anecdotal evidence
- Working hypothesis not yet tested rigorously
- Findings conflict with other credible research

**Language to use**: "The research proposes...", "Preliminary indications suggest...",
"This remains an open question, but early evidence points toward...",
"Treat this finding with caution..."

**Examples in AI context**: Theoretical models of future AI capabilities; early-stage
research on new AI behaviours; predictions about AI impact on specific sectors

---

### ★☆☆☆☆ — Speculative / Very Low Confidence

**Research characteristics**:
- Primarily theoretical or speculative
- Significant methodological concerns or conflicts of interest
- Vendor-funded research on vendor capabilities
- Extrapolation far beyond the evidence base
- Contradicted by other credible research

**Language to use**: "Speculatively...", "This is a working hypothesis with limited support...",
"The research suggests — though the evidence base is weak...",
"Vendor-influenced research: treat with scepticism..."

**Examples in AI context**: Long-range AI capability predictions; vendor capability claims
without independent testing; speculative governance frameworks without empirical grounding

---

## IMPLEMENTATION HORIZON

Horizon scores assess when findings can be practically acted upon. Apply to every
strategic implication, recommendation, and opportunity.

### 🟢 Now — Implementable Immediately

**Criteria**:
- Required tools, technology, and knowledge exist and are commercially available
- Implementation does not require new regulatory approval or standards compliance
- Skills required to implement are available in the current market
- Cost is accessible to mid-market organisations ($3–250M revenue)
- Can be done with current vendor/partner ecosystem
- Risk is understood and manageable with existing governance approaches

**What belongs here**: Governance framework additions, policy updates, board question sets,
human oversight redesign, risk register updates, audit processes, training programs

**GPS-AI service alignment**: ALIGN-stage consulting; governance audits; board briefings;
C.L.A.R.I.T.Y. workshops

---

### 🟡 Emerging — 12 to 24 Months

**Criteria**:
- Technology exists but is not yet mature, reliable, or cost-accessible for mid-market
- Regulatory or standards frameworks are in development (not yet established)
- Required skills are scarce but growing
- Pilot-stage implementations are underway but enterprise/commercial deployment is early
- Market is forming — vendors exist but ecosystem is fragmented

**What belongs here**: New AI governance tooling, emerging compliance requirements,
advanced multi-agent deployment approaches, new monitoring and verification technologies

**GPS-AI service alignment**: PROVE-stage consulting; pilot design; horizon scanning for boards

---

### 🔴 Research Horizon — 2 to 5 Years

**Criteria**:
- Technology is theoretical or laboratory-stage only
- Commercial deployment requires significant breakthroughs not yet achieved
- Regulatory and governance frameworks don't yet exist (not in development — not yet conceived)
- Required infrastructure does not exist at commercial scale
- Cost is orders of magnitude beyond current viability

**What belongs here**: Advanced AI safety techniques, speculative capability extensions,
theoretical governance models for AI systems far beyond current deployment

**GPS-AI service alignment**: Horizon monitoring; strategic futures briefings; board scenario planning

---

## COMBINED SCORING APPLICATION

When scoring any finding for output, always pair Confidence + Horizon:

| Pairing | Meaning | GPS-AI Response |
|---------|---------|-----------------|
| ★★★★★ + 🟢 | Well-established and actionable now | ACT — highest priority |
| ★★★★★ + 🟡 | Well-established but not yet actionable | PREPARE — build capability now |
| ★★★★★ + 🔴 | Well-established but long horizon | MONITOR — track development |
| ★★★☆☆ + 🟢 | Moderate confidence, actionable now | PILOT — test before scaling |
| ★★★☆☆ + 🟡 | Moderate confidence, emerging | WATCH — revisit in 6–12 months |
| ★★☆☆☆ + 🟢 | Low confidence, actionable | CAUTION — validate before committing |
| ★★☆☆☆ + 🔴 | Low confidence, long horizon | IGNORE — revisit if credibility builds |

---

## SOURCE QUALITY ASSESSMENT

In addition to claim-level confidence, assess the overall source quality:

### Authority Indicators (positive)
- Lead institution: Major university (MIT, Stanford, Oxford, ANU, etc.)
- Lead institution: Independent research lab (DeepMind, OpenAI Research, AI Safety Institute)
- Lead institution: Government body or intergovernmental organisation (NIST, OECD, EU AI Office)
- Publishing venue: Peer-reviewed journal or conference (NeurIPS, ICML, Nature, Science)
- Authors: Established researchers with track record in this domain
- Funding: Independent of commercial interests being studied

### Authority Concerns (negative)
- Vendor self-study: Company studying its own products
- Advocacy organisation: Publishing to advance a predetermined position
- Pay-to-publish journal: Low editorial standards
- No peer review: Conference proceedings without review, blog posts
- Anonymous or uncredentialed authors
- Funding from parties with direct commercial interest in the findings

### Conflict of Interest Disclosure
Always note if there is a potential conflict of interest and what it means for confidence:

"Note: This research was funded by [party]. This does not invalidate the findings, but
independent replication would strengthen confidence. Treat vendor-specific capability claims
with additional scepticism."

---

## SCORING IN PRACTICE

When generating any output, score as you go. Do not score retrospectively.

Format for inline scoring:
`[Finding statement] **[★★★★☆ | 🟢 Now]**`

Format for table display:
| Finding | Confidence | Horizon |
|---------|-----------|---------|
| [Finding] | ★★★★★ | 🟢 Now |
| [Finding] | ★★★☆☆ | 🟡 12–24 months |

Never aggregate scores or average them. Present each finding independently.

If a finding is difficult to score, say so explicitly: "This finding does not lend itself
to clean confidence scoring because [reason]. Treat as [guidance on how to use the finding]."
