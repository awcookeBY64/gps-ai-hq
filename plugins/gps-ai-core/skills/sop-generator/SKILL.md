---
name: "sop-generator"
description: "Writes GPS-AI standard operating procedures a VA can follow: one-page, print-ready, with an owner for every step, tools, time estimates, quality gates and screenshot (Scribe) flags. Use when Andrew asks to create an SOP, document a process, write up how to do something, add to the runbook, capture a workflow for VA handoff, or formalise a repeatable task ('how do I hand this off', 'document this for my VA'). For GPS-AI or VA-handoff SOPs use this skill, not operations:process-doc, operations:runbook or the built-in docs. Not for filing rules or the tool list (gps-ai-filing-system), project plans, or policies."
---

# SOP Generator

Turns a raw process description, rough notes or a workflow Andrew has just described into a GPS-AI standard operating procedure. Every SOP is one page, ready for a VA, and built the same way so the VA always knows where to look.

## When this skill triggers

- "Create an SOP for [process]"
- "Document this process / workflow"
- "Write up how to do X"
- "I want to hand this off to my VA"
- "Add this to the runbook"
- Any request to formalise a repeatable GPS-AI task

---

## Step 1: Intake and clarification

Accept input in any form: rough notes, bullet points, voice-to-text, or a structured description.

Check for these five fields before writing:

| Field | If missing |
|-------|-----------|
| Process name | Ask or infer from context |
| Trigger condition | Ask - a vague trigger makes the whole SOP useless |
| Tool names | Use the tool list in `gps-ai-filing-system`; if a tool is not on it, write `[TOOL: TBC]` |
| Category | Default to **Operations** |
| VA ownership level | Ask if handoff is the main goal |

Ask only if two or more critical fields are missing, and ask one question at a time, trigger first. Wait for the answer before asking the next. Where a sensible default exists, state it and carry on.

Example first question:
> "What sets this process off? For example, a client signing, a Monday morning, or an invoice being paid."

---

## Step 2: Write the SOP

Use the template below. The VA and Andrew rely on every SOP having the same sections in the same order, so do not drop or rename sections.

**Where it goes.** Make the SOP as a document (the Docs type) so Andrew can edit it; if he names a file format (Word, PDF, Markdown), make that instead. Only if neither is possible, put it in the reply in a Markdown block.

### GPS-AI SOP template

```markdown
# [Process Name] SOP

**Version:** 1.0 | **Date:** [DD MMM YYYY] | **Owner:** Andrew Cooke | **Category:** [Client Delivery / Content Production / Operations / Sales & Pipeline]

---

## Purpose

[1 to 2 sentences: the business outcome this process protects or produces]

## Trigger

[Specific condition that starts this process. Be concrete, not vague.]

## Prerequisites

- [ ] [Required access, tool login, or information]
- [ ] [Any upstream process that must be completed first]

---

## Steps

### Step 1: [Action verb + object]
👤 Andrew / 🤖 VA

[Clear instruction. One action per step. Assume the reader has no GPS-AI context.]

- **Tool:** [Exact tool name]
- **Time:** [X min]
- [📹 SCRIBE THIS STEP] *(if screen recording adds clarity)*

### Step 2: [Action verb + object]
👤 Andrew / 🤖 VA

[Instruction]

- **Tool:** [Exact tool name]
- **Time:** [X min]

*(Add steps as needed. Aim for 5 to 9 steps on a one-page SOP.)*

---

## Tools Required

| Tool | Purpose in This Process |
|------|------------------------|
| [Tool 1] | [Specific use] |
| [Tool 2] | [Specific use] |

## Outputs

- **[Output name]** - saved to [destination/path]
- **[Output name]** - sent to [recipient/system]

---

## Quality Gates

- [ ] [Binary check, pass or fail, no subjectivity] ✅ PASS/FAIL
- [ ] [Completeness check]
- [ ] [Accuracy or formatting check]

*Minimum 3 gates. At least one must be binary pass/fail.*

---

## Total Time Estimate

**[X to Y minutes]** *(split: Andrew [X min] / VA [Y min])*

---

## VA Handoff Notes

**VA can complete independently:**
- [Step N] - [brief description]
- [Step N] - [brief description]

**Requires Andrew:**
- [Step N] - [reason: judgment / client relationship / financial]

**Where to record screen (Scribe/Loom):**
- [Step N]: [what to capture]

⚠️ CONFIDENTIALITY: [Include if the process touches client data]
*This SOP involves client data. VA must not share outputs outside the GPS-AI workspace.*

---

## Version Log

| Date | Ver | Change |
|------|-----|--------|
| [DD MMM YYYY] | 1.0 | Initial version |
```

---

## Step 3: Save it and hand over

Save the SOP under the rules in `gps-ai-filing-system`; do not invent a file name.

- **GPS-AI's own SOP:** the `07_Operations` project it belongs to (workbench folder `03_Assets`). If no project exists, say so and suggest one for Andrew to confirm.
- **SOP for a client, product, event or course:** that project's workbench folder (slot 03 in the stream table in `gps-ai-filing-system`, for example `03_Assets` for a client and `03_Build` for an app).
- **Name:** `YYYY-MM-DD_ID_Description_status-vNN.ext`, for example `2026-10-09_P26-0NN_Weekly-Review-SOP_draft-v01.docx`. Status is `draft`, `review` or `final`. A new version is a new file; ask before overwriting.
- **Notion holds a link, not a copy:** add the link under Operations > SOPs > [Category] with the tags #SOP and #[Category].
- **If the SOP was made as an online document rather than a file:** there is no file name to give; record its link in the project's `00_BRIEF.md` Notes and in Notion, and tell Andrew which project it belongs to.

If Andrew's computer is not linked to this chat, say which folder to save the file into and give the file name.

After delivering the SOP, add this checklist:

```
📋 NEXT STEPS - Save and activate this SOP

- [ ] Saved in: [folder path] as [file name]
- [ ] Link added in Notion: Operations > SOPs > [Category], tags #SOP + #[Category]
- [ ] VA walkthrough booked (15 min, live, not async)
- [ ] Scribe screenshots recorded for the flagged steps
- [ ] Linked to the Run Book if it is a recurring operational process
```

---

## Formatting rules

**Step ownership prefixes - use exactly:**
- `👤 Andrew` - needs Andrew's judgment, relationships or authority
- `🤖 VA` - a trained VA can complete it independently
- `👤→🤖` - Andrew starts it, the VA finishes it

**Scribe flag - use when:**
- The step involves a tool the VA has not used
- The step has more than 3 sub-actions
- The step depends on what is on screen (drag and drop, menus)

**Tool names.** Use the names on the "Tools GPS-AI uses" list in `gps-ai-filing-system`, spelled exactly. Never write a tool that list marks as not used (ActiveCampaign, Zapier, ScoreApp, Google Looker Studio, Buffer); if the process seems to need one, tell Andrew and ask what is really used. A tool not on the list: `[TOOL: TBC]`.

---

## Length and quality guards

| Rule | Threshold | Action |
|------|-----------|--------|
| Steps word count | More than 400 words | Split into sub-SOPs |
| Total time | More than 2 hours | Flag and suggest splitting |
| Quality gates | Fewer than 3 | Add gates before delivering |
| Binary pass/fail gates | None | Add at least one |
| GPS-AI jargon in VA steps | Any | Define it inline or remove it |

---

## Tone and voice

- Outcome first: lead with what gets done, then how
- No vendor-speak, no AI hype, no GPS-AI jargon in VA-facing steps
- Imperative verbs for steps: "Open", "Copy", "Paste", "Review", "Send"
- If a step says "think about" or "consider", rewrite it as a concrete action
- For an SOP a client will read, run `gps-ai-brand-qa` for the voice check

---

## Works with

| Direction | Connection |
|-----------|-----------|
| Save location, file names, tool list | `gps-ai-filing-system` |
| Voice check for client-facing SOPs | `gps-ai-brand-qa` |
| Sends to | Notion SOP Library (as a link) and the Run Book |
| Called by | Skills that need a process written down for a VA, such as `netlify-diagnostic-app-builder`, `hormozi-growth-system`, `iso-42001-implementation` and `descript-video-producer` |

---

## Category quick reference

| Category | Use when |
|----------|----------|
| **Client Delivery** | Proposals, briefings, onboarding, reporting |
| **Content Production** | Blog posts, LinkedIn, email campaigns, infographics |
| **Operations** | Weekly review, tool maintenance, admin, finance |
| **Sales & Pipeline** | Discovery calls, follow-up, CRM updates |

---

## Example outputs (the quality bar)

**Good trigger:** "New retainer client signed and invoice paid"
**Bad trigger:** "When needed" *(too vague, always sharpen)*

**Good quality gate:** "[ ] Client name appears correctly in all 3 instances ✅ PASS/FAIL"
**Bad quality gate:** "[ ] Content looks good" *(subjective, rewrite as something checkable)*

**Good VA step:** "🤖 VA - Log into Notion (notion.so), open 'Client Pipeline' database, change Status field to 'Active Retainer'"
**Bad VA step:** "🤖 VA - Update the pipeline" *(too vague, always give the tool and the exact action)*

## Skill record
- Version: 1.1 (9 October 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.1
- Full history: Notion > Skills Register > sop-generator
- Recent changes (last 3):
  - 1.1 (9 Oct 2026): ActiveCampaign, Zapier, ScoreApp, Buffer and Looker Studio removed (tool names now come from gps-ai-filing-system); questions asked one at a time; SOPs saved under the filing-system rules with only a link in Notion; made as a document unless a format is named; dead orchestrator path and hand-off removed; voice check moved to gps-ai-brand-qa; not-for line and plugin guard added; unexplained capitals and dashes removed
  - 1.0: SOP generator created