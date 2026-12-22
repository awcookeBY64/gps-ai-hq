# GPS-AI Skill Integrations Map

Load during Lens 6 for the TARGET PROMPT's ecosystem analysis. Check names against the live skill list before recommending one.

---

## Integration Type Reference

| Type | Meaning |
|------|---------|
| Sequential | Output of this prompt/skill feeds as input to the next |
| Complementary | Adjacent problems handled by different skills in the same domain |
| Hierarchical | This prompt orchestrates or delegates to other skills |
| Standalone | No material integration with other skills needed |

---

## Primary Integration Skills

| Skill | Integration Type | When to Chain | Data / Output Flow |
|-------|-----------------|---------------|--------------------|
| **skill-optimiser** | Sequential | The TARGET PROMPT is a Claude skill, or is being turned into one | Hand the skill (or the newly created skill) to skill-optimiser Review: five lenses plus a realistic-request walk-through, Register and vault records |
| **skill-creator** | Sequential | Lens 6 finds the improved prompt should become a reusable skill | Improved prompt → skill-creator to write the new skill, then skill-optimiser Review and a skills-changelog entry |
| **gps-ai-brand-qa** | Sequential | The improved prompt produces client-facing or published content | Outputs checked against the house voice rules before delivery |
| **thought-leadership-writer** | Sequential | When improved prompt produces long-form content | Improved prompt activates thought-leadership-writer for GPS-AI voice application |
| **linkedin-content-optimizer** | Sequential | When improved prompt produces LinkedIn posts | Improved prompt → linkedin-content-optimizer for platform optimisation |
| **branded-carousel-generator** | Sequential | When improved prompt produces carousels or LinkedIn document posts | Improved prompt → branded-carousel-generator |
| **infographic-ideation** | Sequential | When improved prompt produces single-image visual or infographic content | Improved prompt → infographic-ideation for visual companion assets |
| **marketing-content-engine** | Hierarchical | When improved prompt is part of a content campaign | Improved prompt → marketing-content-engine for sequencing and distribution planning |
| **technical-research-translator** | Complementary | When Content Research Protocol identifies academic or research sources | Research sources → technical-research-translator for practitioner-grade translation |
| **gps-ai-contact-and-cta-standards** | Sequential | When improved prompt includes CTAs, booking links, or contact references | Improved prompt takes its contact and CTA wording from this skill |
| **ai-transformation-consulting** | Complementary | When target prompt operates in AI strategy, governance, or transformation domain | Cross-reference for GPS-AI ALIGN→PROVE→SCALE methodology alignment |
| **iso-42001-implementation** | Complementary | When target prompt involves AI governance, policy, or compliance content | Cross-reference for ISO/IEC 42001 framework accuracy |
| **proposal-generator** | Sequential | When improved prompt leads to a client engagement or commercial conversation | Improved prompt → proposal-generator for scoping and pricing |
| **netlify-diagnostic-app-builder** | Sequential | When improved prompt is intended to power a diagnostic or assessment tool | Improved prompt → netlify-diagnostic-app-builder for interactive tool creation |

---

## Integration Decision Logic

### Always check during Lens 6:

1. Does the TARGET PROMPT duplicate any skill above?
   If yes, flag in analysis and recommend consolidation or explicit chaining.

2. Should the improved prompt include an explicit "see [skill-name]" instruction?
   If the skill chain is material to the prompt's purpose, embed the reference directly.

3. For Complex prompts: produce the full integration map.
   Format: Skill Name · Integration Type · Data Flow · Trigger Condition

---

## New Skill Threshold

Recommend creating a new skill when the TARGET PROMPT meets ALL of these criteria:

| Criterion | Check |
|-----------|-------|
| Reusable across multiple conversations | ☐ |
| Complex enough to benefit from SKILL.md + references/ structure | ☐ |
| Has clear, identifiable trigger conditions | ☐ |
| Not already covered by an existing skill with minor extension | ☐ |
| Produces outputs valuable enough to justify maintenance overhead | ☐ |

If threshold is met, provide the brief skill spec in the Lens 6 recommendation:
- **Name:** kebab-case identifier
- **Purpose:** one sentence
- **Trigger phrases:** 3-5 natural-language examples
- **Integration type:** relative to this prompt
- **Priority:** High / Medium / Low
- **Recommended next step:** skill-creator to write it, then skill-optimiser Review; skills-changelog logs it

---

## Overlap Notes

**gps-ai-prompt-improvement ↔ skill-optimiser:**
- This skill: prompts that are not skills (standalone prompts, system prompts, Claude Project instructions), with GPS-AI ecosystem and brand checks.
- skill-optimiser: anything that is a Claude skill, including its description and triggering.

For a prompt being turned into a skill:
1. gps-ai-prompt-improvement (structural quality + ecosystem fit)
2. skill-creator (writes the new skill)
3. skill-optimiser Review (skill architecture, triggering, records)
