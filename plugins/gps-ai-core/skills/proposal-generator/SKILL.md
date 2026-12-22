---
name: "proposal-generator"
description: "Builds a GPS-AI client proposal from scratch in four phases - discovery questions, an internal fee and option-design brief that Andrew approves, a branded signable Word proposal with three ascending options, and a five-touch follow-up sequence. Also handles GPS-AI tender and RFP responses and, on its own, the follow-up sequence for a proposal already sent. Use when Andrew wants to write, draft, scope or price a proposal, quote, retainer, engagement, tender or RFP response, asks what to charge, or says a client wants a proposal. For GPS-AI proposals use this rather than generic proposal plugins. Not for stress-testing a finished proposal (use proposal-critic), a client's internal pilot proposal or use case canvas (use ai-transformation-consulting), AI strategy roadmaps (use gps-ai-strategy-roadmap-generator) or a board ROI case on its own (use roi-business-case-builder)."
---

# GPS-AI Proposal Generator

Turns what Andrew knows about a client into a proposal a CFO or board could approve without him in the room. Every proposal offers three genuine, ascending options (A, then B adds to A, then C adds to B), anchors value before price and ends with a signable commitment block.

## What comes out

1. **Internal brief** (in the chat, for Andrew only): fees, expenses, option design, strategic notes.
2. **Client proposal**: a branded `.docx`. Keep it Word even though Claude's Docs type exists, because the proposal is signed, sent and filed as a document.
3. **Follow-up sequence**: five ready-to-send touchpoints.

## Inputs worth checking first

Pull from these before asking Andrew anything, and confirm what you take from them with him, because a later meeting may have changed the picture:

| If the conversation has | Use it for |
|---|---|
| A `gps-ai-diagnostic-analyser` Mode A2 Consultant Brief | Pattern summary and stage, engagement pathway, priority actions (Option A = critical, B adds high priority, C adds the rest), likely scope size in words (no fees), objections, risk flags |
| A `meeting-intelligence` Post-Meeting Action Pack | Discovery answers, the client's own words for mirror language, the opportunity score |
| A `roi-business-case-builder` case | The Investment Case section |
| A `hormozi-growth-system` Offer Design Sheet | Option content and value framing |
| An `ai-use-case-prioritizer` package | Option content: Option A = the top one or two Priority Pilots, B adds the next wave, C adds the rest |
| An `iso-42001-implementation` Mode 2 roadmap | Option content: its three phases map naturally to A, B and C |
| A `gps-ai-strategy-roadmap-generator` roadmap | The 90-day horizon as the base scope for Option A, with later horizons building up to C |

## Which job is this?

- **A new proposal:** run Phases 1 to 4.
- **A tender or RFP response:** read `references/tender-response.md` first, then run the phases it adjusts.
- **Follow-up only, for a proposal already sent:** go straight to Phase 4. Ask Andrew (one question at a time) for what he sent, the options and the recommended one, when it went, the client's own words, and how warm the relationship is.

## Phase 1 - Discovery

Follow `references/phase1-discovery.md`: up to seven questions, asked **one at a time**, each shaped by the last answer, stopping as soon as there is enough to write a strong proposal. Note the client's exact words; they become mirror language. Finish by summarising what you have in a few lines, then move to Phase 2.

## Phase 2 - Internal brief

Follow `references/phase2-internal-brief.md` and label the whole brief **INTERNAL - NOT FOR CLIENT**.

- **2A Fees.** Estimate hours per option and apply Andrew's $600 an hour floor. The floor is a minimum, never the target, and never appears in anything the client sees. Price above it where the value to the client justifies it, and say why.
- **2B Expenses.** List recoverable costs; recommend embedding or itemising each, with the words Andrew can use to raise it.
- **2C Option design.** Pick the target option and up to two of the four decoy mechanisms. Check the dollar gaps: if A to B is small next to B to C, readers drift to A on price; if B to C is small, they jump to C when B was the target. Adjust until the gaps support the design. Confirm all five ethical guardrails.
- **2D Strategic notes.** Risks, words to echo or avoid, how and when to present.

The reference file numbers the options 1, 2 and 3; they are Options A, B and C.

## Stop - Andrew approves the commercials

Before writing any client-facing text, set out in a short table: each option's name, scope in one line, **fixed fee** (and the range, if the proposal body will show one), the target option, the decoy mechanism and the expenses approach. Ask Andrew to approve or change it, and wait. These numbers go in front of a client with his signature beside them, so a wrong fee is expensive to undo. In an unattended run, stop here and leave the brief for him.

## Phase 3 - Client proposal

Follow `references/phase3-proposal.md` for the content of each section. The proposal has **eleven sections** in this order:

1. Cover page (outcome-based title; reference number GPS-[YEAR]-[###])
2. Executive summary (always present; 350 words or fewer)
3. The situation (three sentences)
4. Our approach (opens with the "How to read the three options" box)
5. Option A
6. Option B (only what it adds to A)
7. Option C (only what it adds to B)
8. Options at a glance (outcome language in every row)
9. Why GPS-AI (before the price: credibility comes first)
10. The investment case
11. Next steps and commitment block

**Rules that apply throughout**
- Name the client's problem before GPS-AI is mentioned (sections 2 and 3).
- Option names describe the client's outcome, never a tier ("CONVERT", not "Basic").
- Every fee carries "excl. GST". The body may show ranges; the commitment block shows the **fixed fee** for each option as Andrew approved it, because a signature turns the page into an agreement and an agreement needs a fixed price.
- The "What you will achieve" list in the executive summary has 3, 5 or 7 items (the house odd-number rule replaces the reference file's "5-6").
- Active voice, a collaborative "we", and the GPS-AI house rules owned by `gps-ai-brand-qa` (British English, banned words, odd-numbered frameworks, hyphens not dashes, straight quotes).
- Andrew's bio and contact details come from `gps-ai-contact-and-cta-standards` (the Long form suits Why GPS-AI). Never retype them.
- The commitment block's agreement sentence, commercial terms and payment terms are Andrew's standard wording in the reference file. Keep them word for word unless he changes them.

**Building the file.** Use `gps-ai-document-style-system` for page setup, components and verification. Andrew's closing lines use `comp.signatureBlock()`; the commitment block follows it as the final page. Leave out `comp.closingCTA()`: in a proposal, signing is the call to action.

## Phase 4 - Follow-up sequence

Follow `references/phase4-followup.md`: Day 1, 3, 7, 14 and 21, each with a channel, a purpose and a ready-to-send draft. Every touchpoint gives the client something useful; none is "just checking in". Compress the cadence if the client has a hard deadline. This is the one follow-up cadence for proposals; `meeting-intelligence` points here rather than keeping its own. Save email drafts as Gmail drafts for Andrew to review and send; never send. To track the five touches as dated tasks and catch a quiet reply, hand the send date to `gps-ai-engagement-tracker` (Mode 1).

## Before it goes to the client

1. Run `references/quality-checklist.md` and revise anything that fails.
2. Run the verification block in `gps-ai-document-style-system`, render the file and look at every page, including that the commitment block sits whole on the final page.
3. If the proposal cites a statistic, a case, a regulation or a client result, run `gps-ai-content-verifier` in OWN-CLAIMS mode and fix or remove anything it cannot support.
4. Run `proposal-critic` to read it as the client will; show Andrew its findings and make the changes he accepts.
5. Run `gps-ai-brand-qa` Mode 2 last, on the final file, and fix every auto-fail.

The proposal is ready when brand QA reads READY and Andrew has the file.

## Where the reference files stand

The reference files were aligned with this file in version 2.1 (options lettered A to C, eleven sections, 3, 5 or 7 outcomes, fixed fees in the commitment block, Phase 1 stopping for approval). If a reference file ever disagrees with this file, this file wins.

## Skill record
- Version: 2.3 (12 October 2026)
- Optimised for: Sonnet 5.5, Opus 5.5
- Reviewed with: skill-optimiser v1.0
- Full history: Notion > Skills Register > proposal-generator
- Recent changes (last 3):
  - 2.3 (12 Oct 2026): Phase 4 hands the send date to gps-ai-engagement-tracker to log the five touches as tasks (Batch 20 companion edit)
  - 2.2 (11 Oct 2026): tender Step 4 runs proposal-critic's tender lens before brand QA; analyser A2 input row and phase 2 brief updated (no client profile or fees) (Batch 14 companion edits)
  - 2.1 (9 Oct 2026): tender and RFP responses added (new reference); Phase 4 can run alone for a proposal already sent and is the single follow-up cadence; inputs for the prioritiser ranking, ISO roadmap and strategy roadmap; content verifier step; guard against generic proposal plugins; not-for line for a client's internal pilot proposal; the five reference files aligned with this file