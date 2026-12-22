# 01 - Modes, tiers and the intake summary

Classification decides how much process the project gets. Too little, and a product with logins
and payments is built from a paragraph. Too much, and a one-page calculator drowns in paperwork.

## 1. Mode

| Mode | Signals in what Andrew says | Phases |
|---|---|---|
| **New build** | "build", "new", "I want a tool that…", no existing app named | 1, 3, 4, 5, 6, 7 |
| **Change** | Names an existing app plus "add", "change", "fix", "improve", "update" | 1-7; Phase 2 mandatory |
| **Retrofit** | "PRD for the existing…", "document what X does", an app with no PRD that is about to be changed | 1-7; Phase 2 is the bulk of the work; Phase 3 asks only about intent and known issues |

A Change request on an app with no PRD: offer to retrofit first ("think of it as getting the
house's floor plans drawn before renovating"). If Andrew declines, the Current State Summary
becomes Appendix A of the change PRD.

## 2. Tier

| | **Tier 1: Simple tool** | **Tier 2: Small app with stored data** | **Tier 3: Full product** |
|---|---|---|---|
| **Test** | Nothing saved, no personal data, no logins | Saves or sends data (often email capture), no user accounts | User accounts, a database, payments, or several user types |
| **Examples** | One-page calculator, interactive HTML worksheet | Lead magnets, diagnostics with email capture, Netlify + Mailchimp funnels, the Overhang Diagnostic | AI Workforce Planner, client portals, paid course or booking platforms |
| **Discovery questions** | ~5-7 | ~9-15 | ~15-25 |
| **Visuals** | Wireframe of the main screen | Wireframe of each screen + flow diagram | Wireframes, then clickable branded mockups |
| **Security and cyber** | Light checklist | Standard assessment | Full assessment and risk register |
| **AI governance (if AI used)** | Light | Full if client-facing, else light | Full |
| **Typical build stages** | 3-5 | 5-9 | 9-15 |

**Override rules:**
1. Any payment → at least Tier 2 security, and a Tier 3 security assessment if card or account
   details pass through the app.
2. Any personal data beyond name and email (health, financial, employment, children) → Tier 3
   security and privacy regardless of size.
3. Client-owned apps → the client-ownership and handover sections switch on, and the full AI
   governance version applies if AI is used.

When a Tier 1 tool gains email capture, it becomes Tier 2. Say so in one line and log the
re-tier in the decision log.

## 3. Audience and owner

- **Audience:** GPS-AI internal / public and prospects / paying clients or their staff (several
  may apply). Public and client audiences raise privacy, accessibility and brand obligations.
- **Owner:** GPS-AI owns and runs it, or the client owns and runs it. Client ownership switches on
  PRD section 13 and the handover pack (`10-handover-map.md`), and changes the stack question:
  ask about the client's systems first (`09-stack-and-costs.md`).
- **AI use:** does any feature send data to an AI model or show AI-generated output? If yes, PRD
  section 10 and `08-ai-governance.md` apply.

## 4. Intake Summary template (Gate 1)

Keep it to one screen. Andrew confirms or corrects it.

```
**Intake summary - <working name>**
- **What it is:** <one sentence in Andrew's own words where possible>
- **Mode:** New build / Change / Retrofit - <why, one clause>
- **Size:** Tier <n> (<name>) - <why, one clause; e.g. "it saves email addresses, so it's Tier 2">
- **Who uses it:** <audiences>
- **Who owns and runs it:** GPS-AI / <client>
- **AI inside it:** Yes / No - <what for>
- **Already clear from what you've said:** <3-7 bullets>
- **What I still need to ask:** about <n> questions, starting with <topic>
- **Next:** <Phase 2 current-state check / first question>

Is this right? Correct anything that's off.
```
