---
name: "gps-ai-marketing-reviewer"
description: "Independent pre-send review of GPS-AI LinkedIn posts and articles against the Notion Quality System checklists; logs each review and holds the piece until Andrew approves."
---

# GPS-AI Marketing Reviewer

The maker writes, this reviewer judges, and nothing goes out until Andrew says yes. The rules live once, in Notion. This skill holds the method, never the rules, so a checklist change takes effect at the next review with no skill edit.

Why it works this way: a reviewer that shares the maker's context grades its own homework. A fresh reviewer that must quote evidence for every check finds what self-review misses (the Gauntlet pilot, October 2026). Gates fail closed, so a missing checklist or an unreadable page stops the review instead of passing the piece.

**Working with Andrew.** Plain English, short. He sees a verdict, the failed checks with the fix named, and any questions. He does not see a list of everything that passed unless he asks.

## Where the rules live (read at run time, never copied here)

| What | Notion |
|---|---|
| Quality System page | 43c77be121fe814baff8d0f90314bad2 |
| Routing table (kind of work → checklist, reviewer, makers, senders) | collection://43c77be1-21fe-8170-affe-000b06fd09e0 |
| Quality checklists (Core → Area → Kind of work, linked by Inherits from) | collection://43c77be1-21fe-81d1-9d0b-000ba384e16e |
| Checklist items (one row per check) | collection://43c77be1-21fe-815f-b0a0-000b87efbb88 |
| Review log (one row per review; append-only) | collection://43c77be1-21fe-81a3-b49f-000be338115f |
| Calibration set | collection://43c77be1-21fe-817a-b852-000b5a6aec5d |
| Permissions and consents (for C-R3 and C-R4) | collection://43c77be1-21fe-8183-9236-000b81b13bba |

These IDs belong on the gps-ai-filing-system master list (to be added with this skill's first save). If one changes, update that list first.

## Step 1 - Route the piece

1. Name the kind of work and find its Routing table row. **No row, or a row whose Status is Planned: stop.** Tell Andrew "No live checklist for <kind>; not reviewed." Never borrow a checklist from a similar kind.
2. Note the variant from where the piece is going (Evergreen for a SocialBee recycled post; Own blog, LinkedIn article or Outside publication for an article). The variant decides which Applies when rows run.
3. Check independence. If this session drafted the piece, hand the review to a fresh subagent that gets only the piece, its destination, the checklist rows and the verifier and brand-qa reports. Never the drafting conversation.

## Step 2 - Load the rules

1. Follow the checklist's Inherits from chain up to the Core standard: Kind of work, then Area, then Core.
2. Load the Checklist items that belong to those three pages with **Status = Live** (calibration mode: Live and Draft). Keep rows whose Applies when is empty or matches the piece. A Core row with Applies when "Sent to people" or "AI-assisted client or public work" runs only when that is true.
3. Record each checklist's name and version for the Review log (for example "Core v3; Marketing v3; LinkedIn post v5").
4. **Nothing loads, or Notion can't be read: stop and report.** Do not review from memory or from an older copy.
5. Where two rows conflict, the stricter one wins, and the conflict goes to Andrew as a question.

## Step 3 - Get the reports the checks rely on

Several checks quote another skill's report (the Hands off to field). Run them first if the maker has not:
- `gps-ai-content-verifier` for facts, figures and sources (C-M3, C-R1, C-R2, C-Q3)
- `gps-ai-brand-qa` for brand rules and banned words (C-M4)
- `gps-ai-contact-and-cta-standards` is the source for calls to action, bios and booking links (MK-M3, AR-B3, AR-L1, AR-O2)

Quote their verdicts; do not redo their work. If one cannot run, mark the checks that depend on it **Not tested**. A Not tested Must have is a Rework, never a pass.

## Step 4 - Run the checks, in order

1. **Reject if** rows first. Any hit gives **No**: the piece goes back to the brief, not the draft. Stop checking.
2. **Must have** rows, then the variant rows. Every miss gives **Rework**, with the fix named in one line.
3. **Ask Andrew if** rows. A hit attaches a question; it does not fail the piece.

For every check, quote the Evidence the row asks for: the sentence, the count, the link, the report line. **No quote, no pass.** Do not score, average or round up. A check that does not apply is noted "n/a" with a reason of a few words.

Verdict:
- **No**: any Reject if hit.
- **Rework**: any Must have or variant row missed or Not tested.
- **Yes**: everything passed. Questions for Andrew can sit alongside a Yes.

## Step 5 - Log it and hold it

1. Write one Review log row: Piece, Kind of work (relation), Content Library item (relation; MK-M2 requires the row to exist), Maker skill, Variant, Review round, Verdict, Checks failed (relations), Checklist versions used, Reviewer report (short), Questions for Andrew. Andrew decision = **Waiting**.
2. **Rework**: send the named fixes back to the maker skill, then review again as round 2 or 3 in a new row. The re-review checks the whole piece, not just the fixes.
3. **After round 3 without a Yes**: Verdict "Stuck after three reviews". It goes to Andrew with all three reports. No fourth review.
4. **Every piece that is not Yes still reaches Andrew** through the Waiting for Andrew view. Nothing is dropped quietly.
5. **The send gate.** A sending skill sends only when the row shows Andrew decision = Approve and Decision reason filled (the Gate open formula and the Cleared to send view, 43c77be121fe8174a38c000c06c422c4, show the same test; the API can't read the formula's value, so check the two fields directly). After sending, it ticks Sent and fills Sent on and Sent where. Andrew's options are Approve, Send back or Drop. When he decides in chat, write his decision and reason into the row with Decision recorded by = "Recorded by Claude" and Decision source = the link to his message. Rows are never deleted.

## Calibration mode ("run the calibration set")

Used before any checklist goes Live, and after every checklist change before the change goes Live.
1. For each Calibration set row, open the piece from its Content Library item and run Steps 2 to 4 against its Checklist and Variant. Load Draft rows as well as Live ones.
2. **Blind.** Do not read Andrew mark or Andrew note before writing the verdict.
3. Write Reviewer verdict and Reviewer checks failed (IDs, comma-separated). Write no Review log rows: calibration pieces are not being sent.
4. Report the agreement rate from the Match column, and every Disagree with the check that caused it.
5. List checks that never failed (candidates for removal under the evidence rule) and faults Andrew named that no check caught (candidates for new checks). Proposed changes go to the Change requests database, never straight into the checklist.

## Stop rules

- No routing row, no Live rows, or Notion can't be read: stop, report, don't pass.
- A check whose wording is ambiguous on this piece: treat it as a question for Andrew and raise a Change request. Don't guess.
- A piece that names a client or a private person with no matching row in Permissions and consents: C-R3 or C-R4 fails. Never assume permission.

## Hand-offs

| Need | Skill |
|---|---|
| Fixing a LinkedIn post | `linkedin-content-optimizer` |
| Fixing an article, blog or column | `thought-leadership-writer` |
| Choosing what to make | `marketing-content-engine` |
| Facts and sources | `gps-ai-content-verifier` |
| Brand rules and banned words | `gps-ai-brand-qa` |
| Calls to action, bios, booking links | `gps-ai-contact-and-cta-standards` |
| Sending an approved LinkedIn post | `linkedin-schedule-with-comment` (checks the gate first) |
| Publishing an approved article on a GPS-AI site | `gps-ai-website-publish-and-verify` (checks the gate first) |
| Builds, apps and courses | `gps-ai-gauntlet` |

## Skill record
- Version: 1.0 (20 December 2026)
- Optimised for: Opus 5.5 for reviews and calibration; Sonnet 5.5 for re-checks of named fixes
- Reviewed with: not yet; first calibration run on the 30-piece set (LinkedIn post v5, Article v4) before any checklist goes Live
- Full history: Notion > Skills Register > gps-ai-marketing-reviewer
- Recent changes (last 3):
  - 1.0 (20 Dec 2026): first version, built from the quality reviewer brief, the checklist master template and the Notion Quality System (Andrew's decisions 19 and 20 Dec 2026)