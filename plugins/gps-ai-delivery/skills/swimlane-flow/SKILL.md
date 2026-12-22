---
name: "swimlane-flow"
description: "Maps how a business actually runs (lead generation, sales, fulfilment, onboarding, admin) into a swimlane diagram as an editable .drawio file, with lanes for who does the work (Owner, AI, Team) and what it produces (Output). Runs an inference-first interview: Claude proposes the process from the business type and the owner confirms or corrects it. Flags bottlenecks (red), automation candidates (orange) and high-value work (green), then gives a Now, Next, Later roadmap. Use when Andrew or a client wants to map, diagram or visualise operations, for example \"map my business\", \"diagram my sales process\", \"process map\", \"workflow diagram\", \"flowchart\" or \"who does what\", even without the words swimlane or drawio. For GPS-AI work use this skill for flowcharts, not operations:process-doc. Not for a written SOP (sop-generator) or diagnosing and redesigning a process by method (business-process-improvement finds the bottleneck; this skill draws it)."
---

# Swimlane Flow

## What this skill is for

Most business owners have never seen their own operations drawn out. They know it in fragments: this lead source, that follow-up habit, the thing their assistant handles, the thing only they can do. Nobody has laid it end to end on one page. This skill closes that gap with a working session that turns a fuzzy mental model into a clear, actor-by-actor swimlane diagram, with the friction points and opportunities already marked.

The deliverable is a `.drawio` file (editable in diagrams.net and importable into most whiteboard tools) plus a short prioritised roadmap of what to fix first. The diagram is a by-product of the real value: the conversation that surfaces what is actually happening, including the parts the owner has been quietly working around for months.

## Core principles

These four ideas govern every decision in this skill. When a situation is not covered by the workflow files, fall back to them.

**1. Inference first, confirmation second.** Never open with a blank-page question like "walk me through your sales process". Use what is already known (the business type, what the owner has said, common patterns for that archetype) to propose a concrete guess, then let them confirm or correct it. "Confirm or fix this" is a much smaller ask than "describe this from nothing". See `workflows/progressive-interview.md` for the step-by-step flow and `references/business-archetypes.md` for the default maps that make the guessing possible.

**2. The diagram is a diagnostic, not just a picture.** Every map gets an annotation pass before it is finalised: bottlenecks, automation candidates and high-value activities are colour-coded on the nodes (see the annotation system below). A swimlane diagram with no colour on it has not done its job.

**3. Structure the graph before drawing it.** Messy diagrams (crossing arrows, misaligned lanes, overlapping boxes) come from generating XML step by step as the conversation unfolds. Once a process is confirmed, build the complete node-and-connection map first, then lay it out in one pass with the five-step placement algorithm in `references/drawio-standards.md`. Planning the graph and drawing it are separate jobs.

**4. Depth is optional and user-directed.** The first pass is a Level 1 overview: enough boxes to see the shape, not so many that it is unreadable. Drill into Level 2 (which systems and tools) or Level 3 (exact click-by-click execution) only when the user asks, or when a step is a high-priority bottleneck worth understanding fully before fixing. See `workflows/expand-process.md`.

## Session flow

1. **Interview** the owner with the inference-first pattern (`workflows/progressive-interview.md`), 12 steps from opening to annotation review.
2. **Generate** the diagram XML with the placement algorithm and standards in `references/drawio-standards.md`, using structural patterns from `references/swimlane-templates.md` where they fit.
3. **Annotate** every node against `references/opportunity-categories.md`, colour-coding as you go.
4. **Deliver** the `.drawio` file, a short summary of what it shows, and a prioritised roadmap (Now, Next, Later) built from the annotation scores.
5. **Offer to go deeper**: expand a step (`workflows/expand-process.md`), map the next process (lead generation, sales, fulfilment, admin), revise from feedback, or pass roadmap items on (see Hand-offs).

If the session is interrupted, save state in the format of `examples/example-progress-state.yaml` and resume from there next time rather than restarting the interview.

## Actor lanes

Every diagram uses a fixed lane order, top to bottom:

| Lane | Represents |
|---|---|
| **Owner** | Work only the owner or founder can or does do now |
| **AI** | Work already handled, or clearly handleable, by an AI tool or assistant |
| **Team** | Work done by employees, contractors or VAs |
| **Output** | The artefact or result produced at that point (a booked call, a signed contract, an invoice, a shipped product); a deliverable, not an actor |

Not every business needs all four. A solo operator with no team and no AI tooling still gets an Owner lane and an Output lane; AI and Team lanes are added only when there is real work for them, or when the owner is considering delegating or automating a step (then the lane shows a proposed, clearly marked node). Never pad a lane with a token box to keep the layout symmetrical. See `references/drawio-standards.md` for how lane sets are decided.

## Annotation system

Three overlay colours are applied during the annotation review (interview step 11). They are diagnostic signals: a node gets a colour only if it genuinely earns it.

| Colour | Meaning | When to apply |
|---|---|---|
| 🔴 **Red: bottleneck** | Work piles up here, or the process stalls if this step does not happen promptly | The owner describes delay, backlog, "I get to it when I can", or a single point of failure |
| 🟠 **Orange: automate** | Repetitive, rules-based, low-judgement work done by a person | The step is the same every time and needs no specific judgement from the owner |
| 🟢 **Green: high-value** | Work only the owner (or a specific skilled person) can do, which materially drives revenue or relationship strength | Real expertise, trust-building or decision-making happens here: protect it, do not automate it |

A node can carry more than one tag (a bottleneck that is also automatable is common and worth calling out). The scoring logic and the six underlying categories (Bottleneck, Automate, Digital Asset, Delegate, Protect, Eliminate) are in `references/opportunity-categories.md`; read it before finalising annotations on anything beyond the simplest diagram. Hex values, legend construction and how annotation styles combine with node styles are in `references/drawio-standards.md`.

## Business archetypes

Fast inference depends on recognising the kind of business early. `references/business-archetypes.md` covers six default shapes (Coach, Course Creator, Agency, SaaS, Service Provider, Creator), each with a typical lead-generation, sales and fulfilment map, common tools and characteristic bottlenecks. Read the matching section as soon as the business type is identified (interview step 2).

If a business does not fit any archetype well, say so and build the map from what the owner says rather than forcing a fit.

## Hand-offs

The roadmap often points to work another skill does better. Offer the hand-off; do not start it unasked.

| Roadmap item | Goes to |
|---|---|
| Automation candidates to rank and choose between | `ai-use-case-prioritizer` |
| A step to write up as a repeatable procedure | `sop-generator` |
| A process needing a method-led diagnosis or redesign (Lean, Six Sigma, constraints, re-engineering) | `business-process-improvement` |
| A step suited to an AI agent or assistant | `ai-agent-builder` |

## File map

| File | Read it when |
|---|---|
| `workflows/progressive-interview.md` | Running any interview session; every session needs it |
| `workflows/expand-process.md` | The user wants to go deeper on a step (levels 2 and 3) |
| `references/drawio-standards.md` | Generating or editing any diagram XML: placement, colour hex values, arrow routing, lanes |
| `references/swimlane-templates.md` | Mapping one of the five common processes (Content Creation, Sales, Onboarding, Fulfilment, Admin/Ops) |
| `references/business-archetypes.md` | Identifying the business type and inferring a starting map |
| `references/opportunity-categories.md` | Annotating nodes and building the roadmap |
| `examples/example-progress-state.yaml` | Saving or resuming a session |
| `examples/sample-sales-diagram.drawio` | Checking whether an XML choice is correct: a complete, validated diagram applying every rule in `references/drawio-standards.md` |

## Output expectations

Every session that reaches diagram generation produces:

- A `.drawio` file with a descriptive name (for example `[business-name]-sales-process.drawio`) that opens in diagrams.net without repair prompts, sent to Andrew as a file
- A 3 to 5 sentence plain-language summary of what the diagram shows, written for the owner
- A roadmap of 3, 5 or 7 opportunities sorted Now, Next and Later, each a concrete action rather than an observation (not "the sales process could be improved" but "the discovery-call follow-up email is identical every time: template it and automate the send")

Do not generate the diagram until the owner has confirmed the process. A well-drawn diagram of the wrong process is worse than none: it erodes trust in the whole exercise.

## Skill record
- Version: 1.1 (9 October 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1 (Batch 8)
- Full history: Notion > Skills Register > swimlane-flow
- Recent changes (last 3):
  - 1.1 (9 Oct 2026): bottleneck-finding left to business-process-improvement; "flowchart" trigger with a guard line against operations:process-doc; not-for lines for SOPs and method-led redesign; new Hand-offs table (ai-use-case-prioritizer, sop-generator, business-process-improvement, ai-agent-builder); roadmap set to 3, 5 or 7 items; British English and hyphens in the skill text
  - 1.0 (2026): created