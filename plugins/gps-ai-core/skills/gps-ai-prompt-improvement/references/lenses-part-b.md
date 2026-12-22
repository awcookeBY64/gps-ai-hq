# Lenses 6-8: Ecosystem, Memory & Brand Analysis

These three lenses assess how the prompt fits into the GPS-AI ecosystem and whether
it is properly connected to skills, memory, and brand standards.

Load additional references as instructed within each lens below.

---

## Lens 6 - Skill Ecosystem Integration

Read `references/skill-integrations.md` for the GPS-AI skills map before applying
this lens.

### Step 1: Classify integration type

**Sequential** - the output of this prompt feeds as input to another skill
**Complementary** - this prompt handles an adjacent problem in the same domain
**Hierarchical** - this prompt orchestrates or delegates to other skills
**Standalone** - no material integration with other skills needed

### Step 2: For Moderate and Complex prompts, produce an integration map

Format each entry as:
Skill Name · Type · Data Flow (what passes between them) · Trigger Condition

### Step 3: Assess

- Which existing GPS-AI skills does this prompt touch, relate to, or depend on?
  Name them. Use `references/skill-integrations.md` as a reference.

- If the TARGET PROMPT is a Claude skill, or is about to become one, hand it to
  **skill-optimiser** Review. Its five lenses and realistic-request walk-through cover
  triggering and real-world use, which Lenses 1-5 here do not.

- Should the improved prompt explicitly reference, chain to, or trigger any skills?

- Does this prompt duplicate functionality better handled by an existing skill?
  If yes, recommend consolidation or redirection.

- Would this prompt benefit from a new skill that does not currently exist?
  If YES, provide a brief skill spec:
  - **Name:** [kebab-case identifier]
  - **Purpose:** [one sentence]
  - **Trigger phrases:** [3-5 examples]
  - **Integration type:** [relative to this prompt]
  - **Priority:** High / Medium / Low

---

## Lens 7 - Memory & Context Leverage

### Decision heuristic - apply memory embedding if EITHER condition holds

☐ This prompt operates in a GPS-AI methodology domain:
  AI governance · AI transformation · diagnostics · content production

☐ The improved prompt will produce client-facing or publicly published outputs

If neither condition holds, proceed without memory embedding and note this.

### Assess

- Should the improved prompt instruct activation of:
  - `conversation_search` - searches past conversations by topic keywords
  - `recent_chats` - retrieves conversations by time window
  - **Fallback:** If memory search returns no relevant results, use Andrew's saved
    memory (profile and preferences), the Notion MEMORY.MD page in the Co-Work Hub, and
    the standards signposted in `references/brand-standards.md`

- Are there established GPS-AI decisions, frameworks, or preferences from past work
  that should be embedded in the improved prompt? (Apply heuristic above.)
  Examples: Brand Voice Guide decisions · methodology naming conventions ·
  established client frameworks · approved anti-patterns

- Does this prompt benefit from Andrew's saved memory or MEMORY.MD context?
  (Andrew's professional background · client contexts · methodology preferences ·
  brand voice decisions · positioning statements)

---

## Lens 8 - Brand, Voice & Content Production

**Activation:** Lenses 1-7 always run. Lens 8 has three activation states.

**Before applying:** Take the current GPS-AI content pillars from
`marketing-content-engine` (`references/content-pillars.md`) rather than any cached list.

### Determine content status - three states

**State A - No content production at any level**
Confirm no GPS-AI anti-patterns appear in the output.
State: *"No content production - Lens 8 passes."*

**State B - System-level or meta-prompt whose outputs may be content**
Apply Lens 8 to the INTENDED OUTPUTS of the improved prompt, not the system itself.
State this distinction explicitly in the analysis.

**State C - Direct content production**
Read `references/brand-standards.md` (a signpost) and apply the house voice rules from
`gps-ai-brand-qa` in full.

Connect to the appropriate content skill chain:
- Long-form articles / thought leadership → **thought-leadership-writer**
- LinkedIn posts / social distribution → **linkedin-content-optimizer**
- Single-image visuals and infographics → **infographic-ideation**
- Carousels and LinkedIn document posts → **branded-carousel-generator**
- Full content planning and sequencing → **marketing-content-engine**
- Research sourcing for repurposing → activate **Content Research Protocol**
  (see `references/content-research-protocol.md`)
