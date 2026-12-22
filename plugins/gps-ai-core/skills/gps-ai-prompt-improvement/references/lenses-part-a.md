# Lenses 1-5: Internal Quality Analysis

These five lenses assess whether the prompt itself is well-constructed.
Assess the **full prompt** under every lens - not only the most obvious problem areas.

---

## Lens 1 - Gaps
*Identify what is absent that should be present.*

Ask:
- What scenarios, edge cases, or audience definitions are missing?
- Is the output format, depth, or length undefined or ambiguous?
- What implicit assumptions must be made explicit for reliable execution?
- Are there absent constraints, guardrails, or scope limits?
- Are quality or success criteria defined? If not, should they be?
- Under what conditions would this prompt fail silently - without error but without
  useful output?

---

## Lens 2 - Weaknesses
*Identify what is present but underperforming.*

Ask:
- Which instructions are vague or ambiguous enough to produce materially different
  outputs across equivalent inputs?
- Where does the prompt rely on general LLM capability rather than prompt-specific
  guidance? (General capability = anything that doesn't need to be stated; prompt-
  specific = anything that shapes the output in a specific, intended way.)
- Which instructions produce inconsistent outputs?
- Is the tone or framing misaligned with the intended audience?
- Are there structural problems: incorrect ordering, missing hierarchy, orphaned
  sections, or headings without content?
- Is the prompt over-prescribed (removing necessary LLM flexibility) or
  under-specified (leaving too much to interpretation)?

---

## Lens 3 - Strengths
*Identify what is working and should be amplified or used as a model.*

Ask:
- Which instructions are precise, reliable, and produce consistent high-quality outputs?
- Are there well-constructed sections that could serve as structural templates for
  weaker sections?
- What framing guides the LLM clearly without over-prescribing?
- Are there implicit strengths not yet fully exploited - things working well
  that could be made more prominent or applied more broadly?
- What demonstrates best practice that should be referenced or replicated elsewhere
  in the prompt?

---

## Lens 4 - Consolidation
*Identify what should be merged, combined, or removed.*

Ask:
- Where do instructions appear in multiple places without differentiation?
- Are there near-duplicate sections creating confusion about which takes precedence?
- What adds words without adding precision - clutter that could be cut?
- Which sections could be merged without loss of meaning or coverage?
- Where does length impede clarity, scanning speed, or reliable execution?
- Is anything present that is never actually used by the LLM in practice?

---

## Lens 5 - Additional Improvements
*Include any improvement noticed in output quality not addressed by Lenses 1-4.*

Ask:
- Would formatting changes (headers, tables, numbered lists, bold labels) improve
  clarity or scan-ability?
- Are there meta-instructions that would improve how the LLM approaches the task -
  e.g., "assess the full prompt, not only obvious problem areas"?
- Is the output calibration (length, depth, tone) well-matched to the likely use?
- Would domain-specific framing increase precision and reduce interpretation errors?
- Are there pre-steps that would prevent recurring failure modes?
- What would a skilled prompt engineer add that is not explicitly requested but would
  be immediately visible in output quality?
