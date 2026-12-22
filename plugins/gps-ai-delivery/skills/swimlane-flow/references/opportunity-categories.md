# Opportunity Categories & Scoring

The three annotation colors in `SKILL.md` (red/orange/green) are a simplified surface over six underlying categories. Use these six when actually deciding what to flag and what to write in the roadmap — the three colors are how it's *displayed* on the diagram, not how it's *diagnosed*. A node's color comes from which category (or categories) it belongs to; never assign a color first and reverse-engineer a reason.

## The six categories

**1. Bottleneck** — work piles up here, or the process stalls if this specific step doesn't happen right away. Signals: the owner uses words like "backlog," "I get to it when I can," "clients are waiting on," or the step has no defined SLA/turnaround at all. Maps to 🔴 red.

**2. Automate** — repetitive, rules-based, low-judgment work currently done by a person, where the rules are consistent enough that a tool could apply them. Signals: "it's basically the same every time," a clear if/then structure, existing templates that just get manually copied and filled in. Maps to 🟠 orange.

**3. Digital Asset** — the step is currently ad hoc (written fresh, figured out from scratch, held only in someone's head) but doesn't need automation to fix — it needs to be turned into a reusable asset a person still uses (a template, a script, a checklist, a recorded video walkthrough). This is easy to conflate with Automate; the distinction matters because the fix is completely different (build a document, not build a workflow). Signals: "I kind of write it fresh each time," "it's not written down anywhere," "only I know how to do this part." Often co-occurs with Bottleneck. Maps to 🟠 orange on the diagram (as a lighter-effort sibling of Automate) but should be named explicitly as "Digital Asset" in the roadmap text, not folded silently into "automate this."

**4. Delegate** — the step doesn't require the owner's specific expertise or relationship capital, but it's also not mechanical enough to fully automate — it needs a person, just not necessarily the owner. Signals: procedural but requires judgment calls a trained team member could make (scheduling with some negotiation, first-pass client communication, data entry that requires reading context). Doesn't map to a single diagram color on its own — usually shown as a proposed node shifted from the Owner lane to the Team lane (dashed border, "Proposed:" prefix per `references/drawio-standards.md` Section 8), sometimes combined with a 🔴 red tag if it's currently also a bottleneck.

**5. Protect** — work that only the owner (or a specific skilled person) can do well, and that materially drives revenue, retention, or trust. This is the category that stops the roadmap from recommending automation of everything indiscriminately — some steps should be explicitly called out as *not* to touch. Signals: the step is where real expertise, persuasion, or relationship-building happens; the owner lights up describing it rather than describing it as a chore. Maps to 🟢 green.

**6. Eliminate** — the step exists but produces no real value anymore — a report nobody reads, a manual check a system already handles elsewhere, a legacy step from an earlier version of the process that nobody's questioned. Signals: when asked "who uses this / what happens if it doesn't happen," the honest answer is "nothing, really." Doesn't get a diagram color of its own (it's about to not exist) — mark it with a distinct note or a small ✕ icon and address it in the roadmap as a removal, not an improvement.

## How categories combine

A node very often earns more than one category — that's normal and worth stating explicitly rather than picking just one:

- **Bottleneck + Automate**: the most common and most satisfying combination to find — a slow step that's also mechanical is close to a free win.
- **Bottleneck + Digital Asset**: slow because it's reinvented every time, not because it's inherently hard — fix is building the asset once, not automating a workflow.
- **Bottleneck + Protect**: the hardest combination — slow, but only the owner can actually do it well. The fix here is almost never "speed this up" directly; it's usually about clearing everything *around* the step (admin, prep, follow-up) so more of the owner's time goes to the protected work itself, or about capacity/pricing questions that are outside this skill's scope but worth naming.
- **Automate + Protect are mutually exclusive on the same node** — if a step is genuinely both, that's a sign the step as defined is actually two steps bundled together (a judgment part and a mechanical part); split it before annotating, at Level 2 if needed (`workflows/expand-process.md`).

## Scoring for the roadmap

Every flagged node gets scored on three factors, each rated Low / Medium / High from what the interview surfaced — don't ask the owner to rate anything numerically themselves, infer the rating from what they described and state it plainly if you want to confirm it:

| Factor | Question |
|---|---|
| **Impact** | If this were fixed, how much time, money, or stress would that actually save? |
| **Frequency** | How often does this step run — daily, weekly, occasionally? |
| **Feasibility** | How hard is this to actually fix given the tools and team already in play? |

**Priority = Impact × Frequency, moderated by Feasibility.** A High/High opportunity with Low feasibility (needs a tool the business doesn't have, or a hire that isn't happening soon) still gets flagged, but lands in "Later," not "Now" — the roadmap should reward things that are both valuable *and actually doable this month*, not just valuable in the abstract.

Sort every flagged opportunity into:

- **Now** — High or Medium impact, High feasibility. Doable with what the business already has, starting this week.
- **Next** — High impact but Medium feasibility (needs a small tool purchase, a template built, a short delegation conversation) — doable within a month or so.
- **Later** — genuinely High impact but Low feasibility right now (needs a hire, a bigger tool migration, a structural change) — worth naming so it's not forgotten, but honest that it's not this month's work.

Cap the roadmap at 3-7 items total across all three buckets. A 15-item roadmap is not more useful than a 5-item one — it's just more overwhelming, and it undercuts the "here's what to actually do" promise this skill makes. If annotation surfaces more genuine opportunities than that, include the highest-priority ones and say plainly that more exist and can be pulled out in a follow-up pass.

## Writing the roadmap entry

Each roadmap item should read as a concrete, ownable action, not a diagnosis restated as advice. Compare:

- Weak: "The proposal process could be more efficient."
- Strong: "The proposal is written from scratch each time (Bottleneck + Digital Asset) — build one templated version with variable fields for price/scope, and this step drops from ~45 minutes to ~10. **Now.**"

Name the category(ies) in parentheses so the reasoning is traceable back to the diagram's color-coding, state the concrete fix, and end with the Now/Next/Later tag.
