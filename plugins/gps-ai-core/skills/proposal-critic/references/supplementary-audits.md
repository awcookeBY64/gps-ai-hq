# Supplementary Audits

Read at Step 5, after the six dimensions and before the synthesis, so audit findings can be ranked with the rest. For a tender response, skip Audits 1 and 4 (see the tender lens in SKILL.md).

## Contents
- Audit 1: pricing psychology
- Audit 2: tone and credential calibration
- Audit 3: visual hierarchy
- Audit 4: follow-up enablement

## Audit 1: pricing psychology

**Purpose:** check that the gaps between options support the target option and decoy mechanism Andrew chose in proposal-generator's internal brief, and do not push the reader to the wrong option.

**Before you start:** you need the target option, the decoy mechanism and the approved fixed fees (see Inputs in SKILL.md). If you do not have them, ask Andrew once; if they are still unavailable, say which conclusions are provisional.

**Gap analysis:** calculate the A to B gap and the B to C gap from the approved fees.

| Pattern | Risk |
|---|---|
| A to B large next to B to C | Reader defaults to A on price; B feels expensive |
| A to B very small | Reader skips A; no decoy effect |
| B to C very small | Reader upgrades to C when B was the target |
| All gaps roughly equal | Only a compromise pull; weaker than intended if another mechanism was chosen |

**Report, do not reprice.** State the risk and why, and leave the decision with Andrew. Never suggest new fee figures or gap sizes: fees are set and approved in `proposal-generator`, and any change goes back through its approval step. Non-price fixes (more scope or value differentiation in B, a clearer recommendation) may be suggested freely.

**Thresholds and presentation:**
- Could a fee sit just above the reader's own approval limit? Flag it as a question for Andrew.
- Does every fee carry "excl. GST"?
- Does the commitment block show a fixed fee per option? Ranges belong only in the body, where Andrew approved them; flag a very wide range as signalling uncertainty.

## Audit 2: tone and credential calibration

**Purpose:** check that language, credentials and register suit this reader in their context.

1. **Do the credentials signal "right for this" or "too big for this"?** IBM, Oracle, EY and London Business School signal credibility in corporate and technology settings. In a regional Western Australian industrial setting, a heavy corporate set can read as "expensive city consultant". Does each credential help this reader trust GPS-AI?
2. **Does the register match the reader's world?** Look for consultant language ("value proposition", "strategic imperatives", "operationalise") and any banned words owned by `gps-ai-brand-qa`. Test: could a furnace operator or a purchasing manager read it without reaching for a dictionary?
3. **Does "AI is 20% technology, 80% psychology" land?** For some readers it reassures; for others it feels abstract. Check it is explained where it appears, not dropped in as a tagline.

For each element that fails: name it, and give a replacement that keeps credibility and improves resonance.

## Audit 3: visual hierarchy

**Purpose:** check that the design supports the confidence the proposal is projecting. Most complete when the `.docx` can be viewed; from text alone, flag the likely problems.

1. **Density:** does any page look full of prose with little white space? Each section needs at least one structural element (callout, table or option banner).
2. **Headings:** can the reader follow the structure from headings alone? Informative ("The situation"), not generic ("Section 1").
3. **Callouts:** does each surface the one point the reader must not miss, or is it decoration?
4. **Option banners:** can a skimmer see the three options, their names and fees at a glance?
5. **Final page:** does the commitment block sit whole and naturally on the last page?

## Audit 4: follow-up enablement

**Purpose:** check that the proposal sets up proposal-generator's Phase 4 follow-up sequence rather than standing alone.

1. **Does it leave useful questions open?** The best follow-ups answer a specific question the proposal raised, for example "We mentioned an outcomes report at week 14 - would you like to see the template?"
2. **Does it reference something that can be sent later?** Methodology notes, a relevant real case summary, research or a tool. Without one, follow-ups default to "checking in", the weakest touchpoint.
3. **Is the client's own deadline or event named?** A named visit, board meeting or quarter-end anchors the Day 7 and Day 14 touchpoints.

For each check that fails, say where in the proposal a hook could go and give the wording.
