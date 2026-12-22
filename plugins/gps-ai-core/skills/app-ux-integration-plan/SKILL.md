---
name: "app-ux-integration-plan"
description: "Plans how a big new feature, product tier, user type or navigation change fits into an existing GPS-AI app's screens: a plain-English UX plan grounded in the real code, a clickable wireframe, and one-at-a-time decisions with Andrew. Use when he asks \"how should X fit into the app?\", \"where would this go?\", \"plan the screens for\" or \"what would the app look like with\", and the answer spans several screens. For GPS-AI apps use this, not design-skills:journey-mapping, design-skills:interaction-design or design:design-handoff. Not for a whole new app or a PRD (gps-ai-app-prd-builder), a one-screen fix (awp-build-brief for the AWP) or building the change."
---

# Planning a feature's UI/UX before building it

Use this when the answer spans several screens: new product levels or tiers, a new area of the app, a new kind of user, or a navigation change. It sits between the PRD and any build brief. Its output is a plan document, a clickable wireframe and a short list of decisions, not code. It was first used on 25 September 2026 for the AI Workforce Planner's Individual / Team / Department / Organisation ladder (`UX_Integration_Plan_2026-09-25_FourLevelLadder.md`).

Deliver the plan at the scope asked. If the code reading shows a better approach, say so briefly in the plan, then carry on as asked.

## Step 1 - gather, then ask one scoping question

1. **Read the approved scope first:** the PRD, Build_Plan and Decision_Log if the app has them (for the AWP, in the repo's `docs/`), the planning prompt, recent decision records, status docs and any concept notes. Treat decisions already made as fixed; don't reopen them.
2. **Read the live code** (for the AWP, restore the repo with `awp-repo-restore`) and write down what the app *actually* does today. List the screens, how you move between them, what is saved versus throwaway, what the database already allows, and which components are shared. This is where the important findings come from. On 25 September it showed the app had no home screen, no saved-roles list and no working Back button, and that a database rule would block a planned feature.
3. **Ask Andrew one short question with the question tool** before writing: how far ahead to plan (recommended: pilot scope in detail, with a lighter roadmap).

## Step 2 - write the plan (plain English, one analogy that carries it)

Write it as a Claude Docs document unless Andrew names a file format. Structure, in this order:

1. **The short version** - three sentences a busy owner can stop after.
2. **Why this needs a plan** - one analogy that makes the design obvious (e.g. "same map, different altitude" for levels you zoom between).
3. **What the app looks like today** - the code findings, good news included (what can be reused).
4. **Design principles** - odd-numbered, each one a rule that settles future arguments ("totals you can open", "locked, not hidden", "frame the decision, never make it").
5. **The new shape of the app** - navigation, a table of who sees what for each plan or role, and the one new control that does most of the work.
6. **Screen by screen** - for each screen: its job in one line, what's on it, and **the edge cases designed rather than discovered**: empty states, a single item, duplicates, locked content, errors, phone width.
7. **Shared components** - build once, use at every level.
8. **Print, help and later phases** - how the design fits without redesign.
9. **Build order** mapped onto the approved plan, adding any prerequisite builds the code reading revealed, and flagging any code restructuring as a decision rather than doing it quietly.
10. **Decisions needed** - usually five to seven. Each gets the question in plain words, why it matters, and a recommended answer. Include every gap the screens exposed that the approved plan didn't cover.
11. **How we'll know it works, risks, and what deliberately doesn't change** - a short usability check (a handful of tasks to watch real users attempt unaided), the risks worth naming now, and the list of things this plan leaves alone.

House style: British English, odd-numbered lists where a list is a framework, no hype words, plain language for a non-technical reader. Cover the substance without filler sections or repeated summaries.

## Step 3 - build the clickable wireframe

Build it in the Design type where it is available, so Andrew can open, adjust and share it; otherwise as a single self-contained HTML artifact. Either way:

- **Real-feeling example data** in the owner's own sector, internally consistent (totals add up at every level), and labelled as examples with placeholder verdicts.
- **A switcher for the thing that changes the experience** (e.g. which plan the viewer is on), so the owner sees each customer's view.
- **A few working interactions that make the key idea tangible** (e.g. recording a decision on one screen updates the totals on another), rather than every button working.
- **"Design note" callouts** tied to plan sections, with a way to hide them.
- The app's own design tokens and fonts (`gps-ai-html-design-system` for GPS-AI apps), working in light and dark themes and at phone width. Look at it once before showing Andrew.

## Step 4 - save, then take the decisions one at a time

Link the wireframe in the plan's appendix, export the plan as Markdown and save that file where the project keeps its docs (for the AWP, the repo's `docs/` as `awp-build-brief` describes; otherwise `gps-ai-filing-system`). When Andrew asks to go through the decisions, **ask each one separately with the question tool**. Each question carries a short plain-English explanation and an analogy where it helps, with the recommended option first and labelled "(Recommended)" and every option's consequence spelled out.

After the last answer:
1. Add a decision table at the top of the decisions section (keeping the original wording below it) and update the plan's status line.
2. **If the app has a PRD, hand the decisions back to it:** record each one in the Decision_Log and update the PRD's requirements and build plan through `gps-ai-app-prd-builder`, before any build brief is written.
3. Offer the first build brief (for the AWP, `awp-build-brief`).

## Skill record
- Version: 2.0 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for plans spanning a whole app
- Reviewed with: skill-optimiser v1.1 (Batch 16)
- Full history: Notion > Skills Register > app-ux-integration-plan
- Recent changes (last 3):
  - 2.0 (11 Oct 2026): triggers, guard and not-for lines; reads the PRD first and returns decisions to its Decision_Log before any build brief; plan in the Docs type and wireframe in the Design type; save location named
  - 1.0 (25 Sep 2026): created from the AWP four-level ladder plan