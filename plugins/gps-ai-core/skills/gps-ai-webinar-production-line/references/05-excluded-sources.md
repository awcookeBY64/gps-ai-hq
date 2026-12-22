# Excluded sources

Read before quoting any statistic in any GPS-AI deliverable.

Sources listed here must not appear in slide decks, Word documents, HTML tools,
email sequences, LinkedIn copy, carousels, video scripts, workbooks, proposals
or client deliverables. The exclusion applies across every GPS-AI project, not
only the one in which it was raised.

The machine-readable version is `scripts/excluded_sources.py`. Both QA scripts
import it, so any deliverable containing an excluded source fails the gate.

---

## 1. MIT NANDA, "The GenAI Divide: State of AI in Business 2025"

| Field | Detail |
|---|---|
| Source | MIT NANDA initiative, *The GenAI Divide: State of AI in Business 2025*, 18 August 2025 |
| Claim | Approximately 95% of enterprise generative AI pilots fail to produce meaningful results |
| Excluded on | 11 August 2026 |
| Reason | Debunked. The research and evidence base do not stand up to scrutiny |
| Scope | All GPS-AI material, all projects, permanently until formally reinstated |

**Also excluded by association:** any restatement of the 95% figure, whether or
not MIT NANDA is cited. The number travels widely without attribution, so the
figure is the thing to catch, not just the citation.

**Breach indicators:** NANDA · GenAI Divide · "95% of AI" · "95% of enterprise
AI" · "95 per cent of AI pilots" · "ninety-five per cent" in an AI failure-rate
context.

---

## 2. The standing rule for statistics

From 11 August 2026, applies to all GPS-AI content.

1. **A citation is not evidence.** Check that the underlying research stands up,
   not merely that a source can be named. The excluded figure had a citation, a
   named institution, a publication date and a stated methodology, and it still
   did not hold.
2. **Prefer a documented case to a statistic.** A named, dated, verifiable
   incident carries more weight with a leadership audience than a percentage,
   and it cannot be retracted out from under the argument later.
3. **Statistics that travel well on LinkedIn deserve more scrutiny, not less.**
   Wide circulation signals quotability, not quality.
4. **Re-verify before every reuse.** A statistic that was sound when first used
   may not be by the next session.
5. **Route through `gps-ai-content-verifier`,** and check this file first.

---

## 3. Opening a session without a statistic

The When AI Goes Wrong session originally opened on a failure-rate figure. It
now opens on the reframe, with none:

> Every leader has seen the headline numbers. Very few have seen what the
> failures have in common. The useful question is not how often AI fails.

The narration acknowledges that widely circulated failure-rate numbers do not
survive a source check, declines to quote one, and moves on. **It does not name
the study.** Naming it invites a debate about that study, which is not the
session.

This is the recommended default for any GPS-AI session whose subject is AI risk
or failure. Three reasons.

**It removes a dependency.** A session built on a statistic is only as durable
as the statistic. This one lost its anchor eleven months after being written.

**It is thematically correct.** A session arguing that unverified AI output
causes harm cannot open by repeating an unverified number.

**It is a credibility move.** Declining to quote a number everyone else quotes,
briefly and without righteousness, does more for authority in thirty seconds
than the number would have. Deliver it almost in passing. A lecture on research
standards is the wrong tone.

Authority then comes from documented cases: named, dated, sourced, and
preferably Australian.

---

## 4. Adding and removing entries

**Adding** is a deliberate act. Record the source, the specific claim, the date,
the reason and the scope. Add the match patterns to
`scripts/excluded_sources.py` so the QA gate enforces it, and run the scan
across existing assets to catch anything already published.

**Removing** requires evidence that the original objection has been resolved,
with the date and reason recorded. Do not remove an entry simply because a
replacement statistic is inconvenient to find.

**The allowance.** The scanner permits a match that sits inside an explicit
exclusion statement, so documents discussing the exclusion itself do not fail.
The allowed-context phrases are listed in the script.
