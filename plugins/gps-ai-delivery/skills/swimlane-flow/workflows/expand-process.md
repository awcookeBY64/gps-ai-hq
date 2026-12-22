# Expand Process: The Drill-Down Levels

Every process starts at Level 1. Most sessions never need to go further — a good Level 1 diagram is often enough to see the shape of the problem and act on it. Only drill down when the user asks for it directly ("can you expand the fulfillment step," "what's actually happening inside step 3"), or when a step has been flagged red (bottleneck) and the owner wants to actually fix it rather than just see that it exists — fixing usually requires Level 2 or 3 detail that Level 1 deliberately leaves out.

Don't drill down speculatively. A Level 3 diagram of every step in a process would be unreadable and most of it would be wasted detail on steps nobody's trying to change.

## Level 1: Process Flow

**Question it answers: who does what, in what order, producing what.**

This is the default output of the main interview — one swimlane diagram, roughly 5-12 nodes, one node per meaningful step. A step at this level is something you'd describe in a sentence to a new hire: "run the discovery call," "send the proposal," "onboard the client." No sub-steps, no field names, no specific button clicks. If a proposed node is really three smaller actions happening in immediate succession with no decision point or handoff between them, collapse it into one node at this level — that detail belongs at Level 2 if it belongs anywhere.

## Level 2: System Detail

**Question it answers: which specific tools and systems touch this one step, and what moves between them.**

Triggered by expanding a single Level 1 node. Produces a focused sub-diagram (or an inset/child diagram referencing the parent step) showing the systems involved in just that step and the data or artifact handed between them. Example: Level 1 step "send the proposal" expands to Level 2 as: owner opens proposal template in [tool] → fills in client-specific pricing → sends via email → CRM logs the send and starts a follow-up timer.

Interview pattern for this level: propose the system chain as a guess, same inference-first approach as the main interview. "For the proposal step, I'm guessing: you open a Google Doc template, customize it, and email it manually — is a CRM or e-signature tool involved anywhere in there, or is it still all manual?"

This is also the right level to confirm or refine automation-opportunity tags from `references/opportunity-categories.md` — you can't accurately judge whether something is automatable until you know which systems are actually in play and whether they have APIs, Zapier support, or native automation features.

## Level 3: Execution Detail

**Question it answers: exactly how the step gets done, click by click or field by field, by whoever does it.**

Triggered when the owner (or Andrew, using this skill for a client) wants to actually build the automation, write the SOP, or hand the step to someone else — Level 3 detail is what a delegate or an automation tool needs to actually execute the step correctly, not just understand that it exists. This is the least commonly needed level; don't produce it unless someone is about to act on the specific step.

Example continuing from above: "Open the [tool] template → duplicate it, don't edit the master → replace [Client Name], [Package], [Price] fields from the CRM record → attach the signed scope doc if one exists → send from the sales inbox, not personal email → move the CRM stage to 'Proposal Sent' → the follow-up sequence auto-starts from there."

Level 3 detail is often better delivered as a numbered SOP list alongside the diagram rather than crammed into diagram node labels — a swimlane node with paragraph-length text is a sign this content belongs in an attached note or a separate SOP document, not in the box itself. If the user wants Level 3 as part of the visual diagram, use draw.io's node "tooltip" or a linked note rather than expanding the box itself; see the node-sizing guidance in `references/drawio-standards.md`.

## Moving between levels

- Going deeper (L1 → L2 → L3) always starts with the same inference-first proposal pattern as the main interview — guess the detail from context, don't ask an open question.
- Coming back up, don't discard the deeper detail — note it (in the roadmap, or in a linked comment on the L1 node) so the extra work isn't lost if the user wants it again later.
- If a Level 2 or 3 expansion reveals the step is actually more complex than the Level 1 diagram implied (e.g. "the proposal step" turns out to hide three different proposal types depending on deal size), say so and offer to either split it into multiple Level 1 nodes or keep it as one node with the branching captured at Level 2 — let the owner decide, since it's a readability tradeoff, not a correctness one.
