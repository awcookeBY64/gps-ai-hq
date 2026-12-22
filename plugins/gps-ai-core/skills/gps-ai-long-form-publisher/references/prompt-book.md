# Prompt books (Mode 1)

## 1. The prompt layout

Every prompt in every edition uses this layout, so a prompt can move between editions unchanged.

```
[ID] [Title: the task in plain words, e.g. "Draft the monthly board finance summary"]

Purpose: what this gets done and when to use it (one or two sentences).

The prompt:
  [The prompt itself, ready to copy. Square brackets mark what the reader fills in,
   e.g. [paste last month's management accounts].]

What to give it: the inputs the reader needs to have ready.

Example answer: a short extract of a good answer, from the test run, using an invented business.

Risks and the human check: what can go wrong (wrong figures, made-up facts, tone) and what the
reader must check before using the answer.
```

Privacy line, added to any prompt that touches personal, client or confidential information:
"Do not paste personal information or confidential client details into a public AI tool. Use your organisation's approved tool, or remove identifying details first."

IDs: `PB-[SERIES]-[NNN]`, for example `PB-CFO-012` or `PB-HEALTH-004`. An ID never changes; a revised prompt keeps its ID and gets a new version in the register.

## 2. Writing rules

- Start each prompt with the role or context, then the task, then the format wanted.
- Ask the AI to say what it is unsure of and to list any assumptions.
- Plain English; no jargon the reader would not use.
- Australian context where it matters (Australian standards, terms such as GST and BAS, British spelling).
- One task per prompt. Chains of prompts are numbered and say which comes first.
- Odd-numbered groupings when a section presents a GPS-AI framework (see `gps-ai-brand-qa`); otherwise as many prompts as the task needs.

## 3. Testing rules

- Run each prompt in a fresh context that has not seen this skill or the prompt's purpose (a clean chat, or one helper for a large batch), on its example input, using an invented business.
- Pass: the answer does what the purpose says, in the format asked, without inventing facts the inputs did not contain.
- Fail: fix the prompt and re-run once; if it still fails, drop it and note why in the register.
- Record the tool and date tested. If Andrew or a tester runs it in another tool, record that too.
- The example answer printed in the book is taken from the passing run, trimmed for length, never written from scratch.

## 4. Series register (columns)

Keep it as a table: a spreadsheet artifact if the account offers that type, otherwise an xlsx in the series project folder.

| Column | Notes |
|---|---|
| ID | `PB-CFO-012` |
| Title | Task in plain words |
| Series | Role, industry or task |
| Section | Section in the book |
| Version | 1.0, 1.1 ... |
| Tested in / date | e.g. Claude (fresh session), 22 Nov 2026 |
| Result | Pass, fixed, dropped (with reason) |
| Editions | Which editions include it (lead magnet, paid, handout name, client name) |
| Privacy line | Yes or no |
| Notes | Anything a later session needs |

## 5. Editions by use

| Use | Size and content | Look and file | Who does what next |
|---|---|---|---|
| Free lead magnet | A short selection (about 10 to 20 prompts) that solves one problem well | GPS-AI branded PDF via `gps-ai-document-style-system` | `gps-ai-lead-magnet-builder` plans the funnel, landing page copy, nurture and tags; headline names the outcome, not the format |
| Paid product | The full edition: all sections, how to use the book, worked examples | Branded Word and PDF | Price and selling platform come from Andrew; a sales page on a GPS-AI site goes to `gps-ai-public-site-builder`, its words to `gps-ai-landing-page-copy-specialist` |
| Workshop or course handout | The prompts the session uses, matched to its activities | Date-free handout per `gps-ai-document-style-system` | Handed to the skill that asked (`gps-ai-workshop-developer`, `gps-ai-webinar-production-line`, `course-production-engine`) for inclusion |
| Client deliverable | Tailored to the client's roles, tools, policies and sector | GPS-AI look unless Andrew says the client's brand | Confirm the client's approved AI tools and policy first; examples stay invented, never the client's real data |

Every edition carries the copyright line from `gps-ai-contact-and-cta-standards` and a short note: "AI output can be wrong. Check every answer before you use it."
