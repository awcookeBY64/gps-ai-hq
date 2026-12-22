---
name: business-process-improvement
description: "Diagnoses and fixes business processes for GPS-AI or a client: finds the bottleneck, picks the right method (Lean, Six Sigma, Theory of Constraints or re-engineering), decides whether to eliminate, redesign or automate, and makes the case for the change. Includes full Lean practice (waste and flow, value stream mapping, kaizen, 5S, A3, standard work, pull and kanban, daily management, Hoshin Kanri, Lean for office and service work) and capability assessments. Use when Andrew says this process is slow, too many steps, where's the bottleneck, streamline this, fix our process or should we automate this, or names Lean, Six Sigma, continuous improvement, gemba, a value stream or kaizen. For GPS-AI or client process work use this skill, not operations:process-optimization. Not for drawing the process as a diagram (use swimlane-flow), writing an SOP (sop-generator), ranking AI use cases (ai-use-case-prioritizer) or an AI investment ROI case (roi-business-case-builder)."
---

# Business Process Improvement

Diagnoses why a process underperforms, chooses the method that fits the problem, and designs a change that sticks. Lean is covered in full here (it was a separate skill until October 2026); Six Sigma, Theory of Constraints (TOC) and Business Process Re-engineering (BPR) sit alongside it.

**Scope**: deliver what was asked, at the scope asked. If a better approach exists, say so in a line, then carry on as asked. Stop when the deliverable is done.

## Core principle

As with AI, process change is 20% design and 80% psychology. Success depends more on behavioural design, change leadership and stakeholder engagement than on technical elegance. Design for how people actually behave, not how they should.

## The seven diagnostic questions

Before advising, assess all seven. Ask Andrew for missing context one question at a time.

| # | Dimension | Key question |
|---|---|---|
| 1 | **Architecture** | Where does this process sit in the organisation? What depends on it upstream and downstream? |
| 2 | **Analysis** | What does the data show (lead time, cycle time, work in progress, queue time, rework)? Is it reliable? What do event logs show that interviews do not? |
| 3 | **Method** | Is this a flow problem (Lean), a variation problem (Six Sigma), a constraint (TOC) or a fundamental design flaw (BPR)? |
| 4 | **Technology** | Should this be eliminated, redesigned or automated? What system and data constraints exist? |
| 5 | **People** | Which behaviours must change? How can the right behaviour become the easy one? Is the culture ready? |
| 6 | **Strategy** | Does this improvement matter strategically? Can a business case be made? |
| 7 | **Execution** | Is there capacity to implement? Pilot first? How will the gains be documented, tracked and sustained? |

## Match the method to the problem

| Problem type | Method | Signal |
|---|---|---|
| Flow and waste | **Lean** | Handoff delays, waiting, unnecessary steps, rework loops, unclear demand signals |
| Defects and variation | **Six Sigma (DMAIC)** | High error rates, inconsistent quality, process capability issues |
| Throughput constraint | **TOC** | One bottleneck limits the whole system's output |
| Fundamental misalignment | **BPR** | Process designed for conditions that no longer exist; incremental fixes will not do |
| Uncertain requirements | **Agile** | Requirements emerge through delivery |
| Several of these | **Synthesis** | Combine methods, led by the dominant problem type |

**Eliminate, redesign, automate, in that order**
1. Eliminate: should this process exist at all?
2. Redesign: is the process fundamentally broken?
3. Automate: only if it is stable, rules-based and high-volume. Automating a bad process just speeds up the mess.

## How to work

### 1. Diagnose a process
1. Gather context on the process, the symptoms and the organisation.
2. Work through the seven diagnostic questions and name the dominant problem type.
3. For depth, read the relevant pillar of `references/mastery-framework.md` (Pillar 1 Architecture, 2 Analysis, 3 Methodology, 4 Technology, 5 Human Dynamics, 6 Strategy, 7 Execution).

### 2. Lean work (Lean named, or a flow and waste problem)
Lean expertise is seeing work as a system, not knowing the tools. Define value first (customer value, compliance, safety, quality) and adapt to the setting: manufacturing, service and safety-critical work need different approaches.

1. Diagnose with the 8 wastes (DOWNTIME): Defects, Overproduction, Waiting, Non-utilised talent, Transportation, Inventory, Motion, Extra-processing.
2. Check whether the work is visible. For office, service, healthcare or government work, where work in progress hides in inboxes and approvals, read `references/lean-knowledge-work.md`: make work visible, separate value demand from failure demand, limit work in progress, cut context-losing handoffs.
3. Choose tools only after diagnosis, using `references/lean-framework.md` (Domain 1 Lean thinking and gemba, Domain 2 value stream analysis, Domain 3 A3 and root cause, Domain 4 improvement design and tools such as standard work, visual management, pull, kaizen and 5S, Domain 5 measurement and daily management, Domain 6 people and change, Domain 7 Hoshin Kanri and portfolio).
4. Before implementing, check `references/lean-anti-patterns.md`: local optimisation, tool tourism, automating waste, top-down imposition.

### 3. Design the improvement
1. Complete the diagnosis and choose the method.
2. Design with behavioural principles (nudges, mistake-proofing or Poka-Yoke, choice architecture).
3. Plan the pilot, documentation, benefits tracking and sustainment.

### 4. Assess capability
- BPI capability (individual, team or organisation): `assets/skill-assessment-checklist.md`, 40 skills across the seven pillars.
- Lean capability and development pathway (Foundation, Practitioner, Lead, Expert, Master): `assets/lean-capability-assessment.md`, with levels from `assets/lean-competency-rubrics.md`.
- Certification is not competence: judge a level by demonstrated practice over time.
- The six practitioner archetypes, for team composition: `references/mastery-framework.md`, The Integrated Master.

### 5. Choose between methods
When it is unclear whether Lean, Six Sigma, TOC, BPR or Agile fits, or how to combine them, read `references/methodology-selection.md` (integration patterns, sector considerations, common misapplications).

## Principles that hold across methods

- **Go and see.** People are unreliable narrators of their own work; trust observation, process data and event logs over the "happy path" in interviews.
- **Separate signal from noise.** Use statistical process control before reacting to variation; many delays are demand-capacity maths problems.
- **Optimise the system, not the step.** End-to-end lead time is what customers experience; find and manage the constraint.
- **Respect people.** Psychological safety lets problems surface; involve the people who do the work; coach problem-solving rather than solving for them. Measure the process, not the person.
- **Resistance is information.** It often points to a real design flaw.
- **Sustain the gain.** Documentation is a control, benefits are tracked after go-live, pilots de-risk rollout, and a fixed problem is checked for having moved elsewhere.

## Outputs

- Advice and diagnoses go in the reply. A diagnosis report, improvement plan or business case Andrew will keep or share is a Claude Docs document unless he names a file format; a branded Word file is built with `gps-ai-document-style-system`.
- Cover the substance without filler sections or repeated summaries. Client-facing frameworks use 3, 5 or 7 parts.
- Client-facing outputs go through `gps-ai-brand-qa` before they are shared.

## Hand-offs

| Need | Skill |
|---|---|
| Draw the current or future process as a swimlane diagram | `swimlane-flow` |
| Write the new process up as an SOP | `sop-generator` |
| Map stakeholder resistance and plan engagement | `stakeholder-empathy-mapping` |
| Rank automation or AI opportunities the diagnosis surfaces | `ai-use-case-prioritizer` |
| A board-ready ROI case for AI investment | `roi-business-case-builder` |
| Present the recommendations | `presentation-architect` |
| Collect process performance or voice-of-customer data | `survey-mastery` |
| Check the strategic challenge behind the process problem | `good-strategy-diagnosis` |
| Build a kaizen event or improvement workshop as a facilitated package | `gps-ai-workshop-developer` |

Receives from: `swimlane-flow` (processes flagged for method-led redesign), `good-strategy-diagnosis` (the root challenge, chain-link findings) and `ai-transformation-consulting` (process context in AI engagements).

## Reference files

| File | Read when |
|---|---|
| `references/mastery-framework.md` | Deep guidance on any of the seven BPI pillars, archetypes or the development pathway |
| `references/lean-framework.md` | Detailed Lean method across the seven Lean domains |
| `references/lean-knowledge-work.md` | Applying Lean to office, service, healthcare or government work |
| `references/lean-anti-patterns.md` | Before implementing any Lean initiative |
| `references/methodology-selection.md` | Choosing or combining Lean, Six Sigma, TOC, BPR and Agile |
| `assets/skill-assessment-checklist.md` | Assessing BPI capability |
| `assets/lean-capability-assessment.md` | Assessing Lean capability |
| `assets/lean-competency-rubrics.md` | Setting a Lean proficiency level |

## Skill record
- Version: 2.0 (9 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a full multi-pillar diagnosis and improvement design
- Reviewed with: skill-optimiser v1.1 (Batch 8)
- Full history: Notion > Skills Register > business-process-improvement (and lean-mastery, retired)
- Recent changes (last 3):
  - 2.0 (9 Oct 2026): lean-mastery merged in (its references and assets moved here, renamed lean-*); plain trigger phrases with a guard line against operations:process-optimization; not-for lines for swimlane-flow, sop-generator, ai-use-case-prioritizer and roi-business-case-builder; broken /mnt/skills/user paths replaced with relative paths; non-existent "Strategic Summarisation" hand-off removed; hand-off table and outputs section added
  - 1.0 (Jan 2026): created
