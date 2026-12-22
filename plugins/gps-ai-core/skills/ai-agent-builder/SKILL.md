---
name: ai-agent-builder
description: "Turns a brief, SOP or rough description into a prioritised, handover-ready AI assistant package: which tasks suit an agent, which to build first, and full instructions for a custom GPT, Copilot agent, Google Gem or Claude Project. Use when Andrew says build an agent, write agent instructions, design a GPT, create a Gem, set up a Claude Project for a client, turn this into a bot, what agent should I build, or scope this for an agent. Also reviews agent instructions built for clients. For GPS-AI agent work use this, not small-business:build-agent. Not for turning Andrew's own repeat tasks into Claude skills (skill-creator), critiquing Andrew's own prompts or Project instructions (gps-ai-prompt-improvement), deciding whether a process should change or be automated at all (business-process-improvement), apps with screens or stored data (gps-ai-app-prd-builder), AI strategy (ai-transformation-consulting) or use-case prioritisation for a board (ai-use-case-prioritizer)."
---

# AI Agent Builder

Turns any brief, from a rough paragraph to a detailed SOP, into a prioritised, handover-ready AI agent package. Andrew uses it occasionally, for client engagements and the odd GPS-AI assistant, so the files below carry the detail and this page carries the order of work.

Deliver what was asked at the scope asked. If a better approach exists (for example the task suits an app or an off-the-shelf tool more than an agent), say so briefly, then carry on as asked.

## Modes

| Mode | Use when | Phases |
|---|---|---|
| **Full** (default) | Raw input, wanting a complete agent package | 1 to 5 |
| **Scope** | "What agents should we build?" | 1 to 3 |
| **Build** | One agent task already scoped | 1 and 4 |
| **Review** | An existing agent instruction set (a client's, or one built with this skill) to critique and improve; Andrew's own prompts and Project instructions go to `gps-ai-prompt-improvement` | 4's structure and checks applied to the existing text |

Infer the mode from the request and state it in one line before starting.

## Phase 1 - Intake

Read the input and write down:
- **Intent:** what the agent is meant to achieve.
- **Users:** who will talk to it.
- **Platform:** custom GPT, Copilot agent, Gem, Claude Project or not yet decided. Ask if it can't be inferred; it changes the format and the character budget.
- **Constraints:** data sensitivity, compliance, brand voice, integrations.
- **Gaps:** ask at most two questions, one at a time, and only about gaps that change the build. Infer the rest and log each assumption, so the brief shows what was guessed.

If the agent will handle personal or sensitive client data, add a short governance note to the brief: what data it sees, where that data goes, and the human check on its output. For a client's wider AI governance, point to `iso-42001-implementation`.

## Phase 2 - Task decomposition (Full and Scope)

Skip if the input is already a single, clearly scoped task. Otherwise break the brief into separate, non-overlapping agent tasks, each with a one-line description, its input and output, and an AI suitability rating of High, Medium or Low using `references/viability-criteria.md`. List Low-suitability tasks with the reason they are excluded; never drop one silently.

## Phase 3 - Prioritisation (Full and Scope)

Score each viable task 1 to 5 on **Quick win** and **Ease**, using the calibration table in `references/prioritisation-guide.md`. Priority = Quick win + Ease (out of 10). Rank them and recommend the top one to three to build first. Flag a task that scores 4 or less but clearly matters as a **second-wave build**, and note any dependency between tasks.

## Phase 4 - Instruction sets (Full and Build)

Write one complete instruction set per selected task, in the platform's format (`references/platform-formats.md`), with the seven components explained in `references/instruction-writing-guide.md`:

1. Role and persona
2. Purpose, including what it does not do
3. Scope: explicit in and out lists
4. Instructions: numbered and unambiguous
5. Constraints: data handling, confidentiality, tone, escalation; the **last item is always the Block 3 footer instruction**, copied exactly from `references/disclaimer-blocks.md` (standard footer by default, short footer only when the platform's character limit is tight)
6. Edge cases: at least three, each "if this happens, respond like this"
7. One worked example interaction

The test: someone who never saw the original brief can paste it in and the agent behaves as intended.

## Phase 5 - The package (Full)

Produce two documents from the templates in `assets/`, as Claude Docs documents unless Andrew names a file format (for a branded Word file, use `gps-ai-document-style-system`):

- **Internal brief** (`assets/internal-brief-template.md`): Andrew's working document with the intake, assumptions, decomposition, scores, recommendation and every instruction set.
- **Client-facing agent spec** (`assets/agent-spec-template.md`): plain-language purpose and scope, the instructions formatted for the platform, setup steps, knowledge files needed, test prompts and two or three example interactions.

Both carry Block 1 (materials disclaimer) in the footer and Block 2 (IP and licence notice) as a section, copied exactly from `references/disclaimer-blocks.md`. **Block 2 has not yet been reviewed by a solicitor:** before it goes into a paid client deliverable, tell Andrew and get his go-ahead. Run `gps-ai-brand-qa` before anything goes to a client.

## Done when

- The platform is confirmed or stated as an assumption, and every assumption is logged.
- Every instruction set has explicit exclusions, at least three edge cases, imperative instructions, and the Block 3 footer as its last constraint.
- Every shared document carries Block 1, every client deliverable carries Block 2, and Andrew has confirmed Block 2 for any paid deliverable.
- The client could set the agent up from the spec without coming back with questions.

Close with what was produced, the recommended first build, and the one next step.

## Skill record
- Version: 2.1 (13 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for Full mode on a large SOP
- Reviewed with: skill-optimiser v1.1 (Batch 16)
- Full history: Notion > Skills Register > ai-agent-builder
- Recent changes (last 3):
  - 2.1 (13 Nov 2026): disclaimer blocks 1.3: Blocks 2 and 4 name Advantage Business Consulting Pty Ltd as trustee for the Chalfont Trust, trading as Blue Sky GPS, ABN 31 959 920 160 (Andrew, 13 Nov 2026; replaces the April 2026 entity and ABN); Block 2's copyright line is the contact skill's default "© Andrew Cooke [year]" (no typed year); short agent footer "© Andrew Cooke" (agent footers name only, no year); review flag asks the solicitor whether the line names Andrew Cooke or the trust (Sweep 2)
  - 2.0 (11 Oct 2026): the five reference files and two templates, missing since April, restored from Andrew's computer; one standard footer with a short fallback, written only in disclaimer-blocks.md; Block 2 solicitor-review flag; Claude Project added as a platform; "second-wave build" replaces "Phase 2 Build"; outputs default to Docs; governance note for agents handling personal data; triggers and not-for lines (guard against small-business:build-agent; out-of-date course-design not-for line dropped)
  - 1.0 (7 Apr 2026): created (Full, Scope, Build and Review modes; seven-component instruction structure; GPS-AI disclaimer blocks)
