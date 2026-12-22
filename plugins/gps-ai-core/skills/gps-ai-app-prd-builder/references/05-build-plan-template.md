# 05 - Build plan template

The build plan sequences the trades: foundations before walls, walls before paint, with an
inspection after each. Each stage is small enough that if something breaks, it is obvious what
caused it, and Andrew can approve it without reading code.

## 1. File header

```
# Build Plan - <App name>
Project: <ID> · Tier: <n> · Version: v0.1 · Status: DRAFT - awaiting Andrew's approval
Last updated: <YYYY-MM-DD> · Based on: PRD v<x>
Current stage: not started
```

## 2. Stage format (five fields)

```
## Stage <n> - <short name>          Status: Not started / In progress / Awaiting Andrew's check / Approved <date>
Builds requirements: R1, R2
1. What gets built: <plain English, 1-3 sentences; "For the builder" notes beneath if needed>
2. What Andrew will see: <the visible result>
3. Andrew's check (about 10 minutes, no code):
   1. <step - where to go, what to click>
   2. <step>
   3. <what he should see; where to confirm it independently>
4. Security items covered: <risk register IDs, e.g. S2, S5>
5. Safe rollback point: <how to get back to the last working version - e.g. "previous deploy
   zip kept as …_stage3.zip; redeploy it on Netlify" or "Netlify Deploys → previous deploy →
   Publish deploy"; for databases, the reversing SQL file>
```

## 3. Sequencing rules

1. **Foundations first:** data structure, access control and secret handling before features.
   Retrofitting security after features is like adding foundations to a finished house.
2. **One stage, one testable outcome.** If a stage's check needs more than about 10 minutes or
   tests two unrelated things, split it.
3. **Never start the next stage** without Andrew's clear approval of the current one.
4. **A failed check is fixed inside the stage** and noted in the decision log (what failed, the
   cause, the fix). New ideas that surface mid-build go to the PRD's open questions, not into the
   current stage.
5. **"Must fix before launch" security items** each sit in a named stage, never in "later".
6. **Every stage has a rollback point** before it starts.
7. **The last stage is the handover:** named skills for go-live and any specialist work, plus the
   client handover pack when client-owned.

## 4. Typical stage shapes

**Tier 1 (3-5 stages):** layout with placeholder content → working logic → branding, accessibility
and phone check → go-live hand-off.

**Tier 2 (5-9 stages):** page structure → core logic → data capture with validation and spam
protection → integration (Mailchimp tags/merge fields, test contact) → results / report output →
privacy notice, consent wording and accessibility → full journey test with plus-addresses →
go-live hand-off.

**Tier 3 (9-15 stages):** database structure and access rules → logins and roles → secret
handling and environment variables → first core screen → each further core screen or journey →
payments (test mode first) → AI feature with oversight and cost cap → admin and support tools →
monitoring and alerts → security review against the risk register → full user-acceptance run
through → go-live hand-off → client handover (if client-owned).

## 5. Hand-off line at the end of the plan

```
## Hand-off
- Building stages 1-<n>: <skill, e.g. netlify-diagnostic-app-builder / gps-ai-prototype-builder /
  awp-report-build + awp-app-endpoints>
- Putting it live: founder-guided-golive (AWP: with awp-netlify-supabase-deploy)
- Mailchimp journey: mailchimp-journey-builder
- Brand check before anything client-facing: gps-ai-brand-qa
- Filing: gps-ai-filing-system
```

## 6. Keeping it current

When a stage completes, update its status, tick the requirement checks in the PRD, add the date,
and bump the plan's version. If the build reveals the plan was wrong (a component didn't exist,
a constraint was missed), say so plainly in the decision log and adjust the remaining stages with
Andrew's agreement, rather than quietly building around it.
