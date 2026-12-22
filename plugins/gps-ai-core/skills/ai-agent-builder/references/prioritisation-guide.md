# Prioritisation Guide

Scoring reference for Phase 3. Apply to every viable agent task before ranking.

---

## Scoring Axes

### Quick Win Score (1-5)
How fast will this agent deliver visible, tangible value after deployment?

| Score | Meaning |
|-------|---------|
| 5 | Value is immediate - users benefit from the first interaction. Results are visible within days. |
| 4 | Value is clear within 1-2 weeks of regular use. |
| 3 | Value builds over a month of use. Some setup or behaviour change needed first. |
| 2 | Value realised after significant adoption effort or process change. |
| 1 | Value only apparent over several months; dependent on external factors. |

### Ease of Implementation Score (1-5)
How straightforward is it to write the instructions and deploy the agent?

| Score | Meaning |
|-------|---------|
| 5 | Simple, clear instructions. No integrations needed. Non-expert can deploy in an hour. |
| 4 | Mostly straightforward. Minor complexity (e.g. one knowledge file, a few edge cases). |
| 3 | Moderate complexity - requires a knowledge file, careful scope definition, or platform config. |
| 2 | High complexity - multiple integrations, conditional logic, or significant edge case work. |
| 1 | Very complex - requires custom actions, API integrations, or advanced platform configuration. |

**Priority Score = Quick Win + Ease (max 10)**

---

## Scoring Calibration Examples

| Agent Task | Quick Win | Ease | Total | Recommendation |
|------------|-----------|------|-------|----------------|
| FAQ bot for top 10 customer questions | 5 | 5 | 10 | Build first |
| Meeting notes summariser | 5 | 4 | 9 | Build first |
| Lead qualification assistant | 4 | 4 | 8 | Strong candidate |
| Onboarding guide for new staff | 4 | 3 | 7 | Good candidate |
| Proposal first-draft generator | 3 | 3 | 6 | Second wave |
| CRM data entry assistant (with integration) | 4 | 2 | 6 | Second wave |
| Real-time inventory lookup agent | 3 | 1 | 4 | Second wave / defer |

---

## Second-wave build flag

If a task scores 4 or below on Priority Score but has clear strategic or
business value, add the following note to the output:

> **⚑ Second-wave build**: [Task name] scores [X/10] on Quick Win + Ease but has
> [describe value]. Recommended for a second build sprint once foundational
> agents are deployed and delivering value.

Never discard these tasks - surface them so the client can make an informed
decision on sequencing.

---

## Dependency Check

Before finalising the ranked list, ask:
- Does any high-priority task depend on a lower-priority task being completed first?
- Does any task require data, access, or platform setup that isn't yet in place?

If a dependency exists, note it clearly:
> **⚠ Dependency**: [Task A] requires [Task B] to be completed / [system access] to be configured first.
