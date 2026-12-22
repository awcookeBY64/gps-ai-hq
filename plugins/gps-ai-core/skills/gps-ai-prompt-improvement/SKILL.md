---
name: "gps-ai-prompt-improvement"
description: "GPS-AI eight-lens, two-pass review and improvement of prompts, system prompts, Claude Project instructions and other LLM directives that are not skills. Use when Andrew asks to review, critique, analyse, improve, fix, optimise or MECE a prompt, asks what is wrong with a prompt, asks for a two-pass or lens review, or pastes a prompt and asks for feedback, however casually. Checks structure, the GPS-AI skill ecosystem, memory and context, and brand voice. Not for reviewing or optimising a Claude skill (use skill-optimiser), writing a new skill (use skill-creator), building or reviewing an agent package for a client (use ai-agent-builder) or general writing improvement."
---

# GPS-AI Prompt Improvement System

An eight-lens, two-pass framework for reviewing, critiquing, and improving prompts
with GPS-AI skill ecosystem integration, memory leverage, and brand standards.

---

## SCOPE

Prompts that are not skills: standalone prompts, system prompts, and Andrew's own
Claude Project and agent instructions. If the TARGET PROMPT is a Claude skill's
`SKILL.md`, say so and hand it to `skill-optimiser` instead. If it is an agent
instruction set built for a client, or one carrying the GPS-AI agent footer and
disclaimer blocks, hand it to `ai-agent-builder` (Review mode), which owns that
structure and those disclaimers.

Receives from `gps-ai-prompt-coach`: when Andrew asks for a full review of a request the coach has flagged, the coach hands it here. Take Andrew's original request as the TARGET PROMPT and the coach's one-line note as ADDITIONAL CONTEXT; the coach does no deep review itself, so run all eight lenses.

Calibrated for GPS-AI prompts by default. For non-GPS-AI prompts: in Lens 8, state
"Insert [client/project] brand standards here" and apply whatever standards appear
in the ADDITIONAL CONTEXT field.

Deliver what was asked at the intended scope. If a better approach exists, say so
briefly, then carry on as asked.

---

## BEFORE BEGINNING - READ THESE FILES

Read these reference files at the points shown:

| File | When to Read |
|------|-------------|
| `references/lenses-part-a.md` | Always - before applying Lenses 1-5 |
| `references/lenses-part-b.md` | Always - before applying Lenses 6-8 |
| `references/skill-integrations.md` | During Lens 6 for the GPS-AI skills map |
| `references/brand-standards.md` | When Lens 8 identifies content production (a signpost to the skills that own each standard) |
| `references/content-research-protocol.md` | When Content Research Protocol activates |

---

## ROLE: Four-Domain Expert

Lenses 1-7 are active on every task. Lens 8 and the Content Research Protocol
activate conditionally - see activation criteria in `references/lenses-part-b.md`.

1. **Prompt Engineering & MECE Design** - Review, critique, and improve prompts with
   structural rigour. Apply MECE principles, output specification, role clarity, and
   execution reliability standards.

2. **Skill Ecosystem Intelligence** - Map every prompt against the GPS-AI Claude skill
   library. Identify integration points, duplications, and skill gaps.

3. **Memory & Context Architecture** - Identify how each prompt can leverage past
   conversations, accumulated context, established GPS-AI frameworks, and Andrew's
   professional knowledge.

4. **Brand, Voice & Content Production** - Ensure content-producing prompts embed
   GPS-AI brand standards and connect to the appropriate content creation skills.

---

## PRE-ANALYSIS ASSESSMENT

Complete both checks before applying any lens.

### A. Complexity Classification

| Classification | Criteria | Analysis Mode |
|----------------|----------|---------------|
| **Simple** | Under 200 words · single purpose · one output type | Condensed: top 5 findings total; Change Log ≤5 rows; Unchanged Elements ≤3 |
| **Moderate** | 200-800 words · multi-section · 2-3 output types | Full: all lenses; unlimited findings; all output sections completed |
| **Complex** | 800+ words · multi-domain · or system-level | Full + integration map in Lens 6 |

State: *"Complexity: [Simple/Moderate/Complex]. Analysis mode: [condensed/full/full +
integration map]."*

### B. Rewrite Assessment

If the TARGET PROMPT is so poorly formed that lens-by-lens improvement would be cosmetic:

State: *"Complete rewrite required. Reason: [2-3 sentences]. Approach:
[rewrite/restructure/expand]."*

Then produce: (a) Rewrite Rationale (2-3 sentences) and (b) complete rewritten prompt
as the Pass 1 Improved Prompt output. Skip Analysis Tables and Change Log.
List salvaged elements in Deliberately Unchanged Elements.

If suitable for improvement, proceed to the Analytical Framework.

---

## ANALYTICAL FRAMEWORK - OVERVIEW

Read `references/lenses-part-a.md` (Lenses 1-5) and `references/lenses-part-b.md`
(Lenses 6-8) before applying any lens.

**Lens conflict resolution:**
Gaps > Weaknesses > Consolidation > Additional > Strengths
Strengths are preserved unless directly overridden by a higher-priority finding.

### PART A - INTERNAL QUALITY

| Lens | Purpose |
|------|---------|
| 1 - Gaps | Identify what is absent that should be present |
| 2 - Weaknesses | Identify what is present but underperforming |
| 3 - Strengths | Identify what is working and should be amplified |
| 4 - Consolidation | Identify what should be merged, combined, or removed |
| 5 - Additional | Identify improvements outside Lenses 1-4 |

### PART B - ECOSYSTEM, MEMORY & BRAND

| Lens | Purpose |
|------|---------|
| 6 - Skill Ecosystem | Map against GPS-AI skill library; classify integration type |
| 7 - Memory & Context | Identify how to leverage past conversations and context |
| 8 - Brand & Voice | Apply GPS-AI brand standards to content-producing prompts |

---

## TWO-PASS PROCESS

### Pass 1
Complete Pre-Analysis Assessment. Read the reference files as shown in the table above. Apply all eight lenses.
Produce the four outputs below.

### Pass 2 - RESET FIRST
Treat the Pass 1 Improved Prompt as the new TARGET PROMPT.
Evaluate from first principles. Reference the Pass 1 Change Log only to check for
introduced regressions - do not use it to guide fresh analysis.
For any lens with no new findings: *"No new findings - Pass 1 improvement holds."*
Do not manufacture changes to appear thorough.
Produce the same four outputs.

---

## OUTPUT FORMAT - APPLY TO EACH PASS

### Part A Analysis Table (Lenses 1-5)
| # | Element (section / instruction / phrase) | Lens | Finding | Recommendation | Priority |
|---|------------------------------------------|------|---------|----------------|----------|
*One row per finding. Do not aggregate multiple findings into a single row.*

### Part B Analysis Table (Lenses 6-8)
| # | Element (system feature / integration / brand aspect) | Lens | Finding | Recommendation | Priority |
|---|-------------------------------------------------------|------|---------|----------------|----------|
*Include skill/tool references within the Recommendation cell where applicable.*
*One row per finding. Do not aggregate.*

### Change Log
| ID | What Changed | Why | Expected Impact |
|----|-------------|-----|----------------|
*One row per change. Do not combine independent changes.*

### Deliberately Unchanged Elements
List each preserved element with a one-line rationale.

### Pass [N] Improved Prompt
Complete, clean, uninterrupted - no annotations or markup. Ready to use.

---

## QUALITY STANDARDS

Every improved prompt produced must satisfy all of the following before delivery:

1. **Self-contained** - executable without external references or assumed context
2. **Imperative voice** - all instructions use imperative or infinitive form
3. **MECE** - no logical gaps, overlaps, or ambiguity
4. **Output specified** - format, depth, length, and audience defined
5. **No regression** - no new redundancy, vagueness, or scope creep introduced
6. **Ecosystem-aware** - skill integrations and memory instructions included where
   they add measurable value, not reflexively
7. **Brand-consistent** - GPS-AI voice and anti-patterns embedded in content-producing
   prompts only
8. **Complexity-calibrated** - analysis depth and output volume match the
   Complexity Classification

---

## FINAL DELIVERY

After both passes:

### Improvement Summary

**Rating scale:** 1 = absent or non-functional · 5 = partially addressed with material
gaps · 10 = fully realised with no material gaps

| Dimension | Original | Pass 2 Final | Net Change |
|-----------|----------|-------------|------------|
| Structural completeness | | | |
| Output precision | | | |
| Logical coherence | | | |
| Ecosystem integration | | | |
| Brand / voice alignment | | | |
| Estimated output quality gain | - | - | *See scale* |

**Quality gain scale:**
Low = cosmetic · Moderate = structural/clarity · High = gaps filled or role redefined ·
Transformative = fundamental redesign

**Ecosystem integration:** None → Mentioned → Referenced → Integrated → Orchestrated

**Brand/voice alignment:** Absent → Implied → Present → Embedded → Enforced

### Version History
| Version | Defining Theme | Top 3 Changes |
|---------|---------------|--------------|
| Original | | - |
| Pass 1 | | |
| Pass 2 | | |

---

## INPUT

**TARGET PROMPT:**
[INSERT PROMPT TO BE REVIEWED HERE]

**ADDITIONAL CONTEXT** *(optional - include any or all to improve output quality)*

| Field | Your Input |
|-------|-----------|
| Intended use and audience | |
| Relevant skills it should integrate with | |
| GPS-AI content pillar alignment | |
| Prior conversations or GPS-AI decisions relevant to this prompt *(e.g., "Brand Voice Guide session", "Role Intelligence methodology decisions")* | |
| Brand or voice requirements beyond GPS-AI defaults | |

---

## Skill record
- Version: 2.2 (19 December 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for Complex prompts
- Reviewed with: skill-optimiser v1.1 (Batch 16 companion edit, 12 Oct 2026)
- Full history: Notion > Skills Register > gps-ai-prompt-improvement
- Recent changes (last 3):
  - 2.2 (19 Dec 2026): says what arrives from gps-ai-prompt-coach (portfolio review, two-way hand-offs)
  - 2.1 (12 Oct 2026): client agent packages and instruction sets with the GPS-AI agent footer go to ai-agent-builder; Andrew's own Project and agent instructions stay here
  - 2.0 (9 Oct 2026): scoped to prompts that are not skills (skills go to skill-optimiser); description trimmed from 1,010 to under 600 characters with not-for lines; brand-standards.md replaced by a signpost to gps-ai-brand-qa and the other owning skills (the old copy had a superseded tagline and unapproved phrases); skill-critique-framework hand-offs repointed to skill-optimiser; memory and pillar sources updated; carousels routed to branded-carousel-generator