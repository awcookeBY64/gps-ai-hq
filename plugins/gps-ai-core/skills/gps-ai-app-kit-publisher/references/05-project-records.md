# 05 - The project records

Why the facts live in the Claude Apps project and not in the skills: skills are slow to change (each change is a reviewed, saved package) while apps arrive every few weeks. So the skills hold the method and the project holds the facts. Analogy: the skill is the procedures manual; the project is the asset register. A new asset never needs a new manual.

Contents: 1 The records · 2 Formats · 3 Who updates what · 4 Rules

## 1. The records

| Doc (Claude Apps project) | Purpose |
|---|---|
| `claude/APPS-REGISTER.md` | One line per app. The first place every app or kit chat looks |
| `claude/APPS-HUB-SITE.md` | The live Apps site: file list, `netlify.toml`, deploy log, standing decisions |
| `claude/APPS-SHARED-CLAIMS.md` | Claims every guide page relies on, each with source and date |
| `claude/<app>-app.md` | The app file (app builder, reference 03 section 5): Status and next, Brief, Decisions, Build and test, and Kit (claims with the shared claims used, posts, tracking name, card wording, prompt change notes) |
| `claude/<app>-reader-prompts-v<N>.md` | The exact published prompts, one file per version |
| App Work & Marketing Log (Notion, under P26-066) | The posting calendar: each LinkedIn post and newsletter line with its planned Date and State; claimed before a date is set (`gps-ai-parallel-work-and-handovers`) |
| `claude/HANDOVER-*.md` | Only for hub site, register or posting-calendar work, or paused work; one per area, replaced not added to (`gps-ai-parallel-work-and-handovers`) |

Older build prompts, build records, claims records and post drafts stay until the separate move to app files, which happens only with Andrew's yes; until then, read them where an app has no app file yet.

Notion P26-065 "Apps hub (apps.gps-ai.com.au)" mirrors the status for Andrew (callout, work log, claims) and receives the quarterly reports.

## 2. Formats

**Register line** (one per app, in order of build; the details live in the app file):

```
- <App name> (<type>): <Idea | Brief (draft N) | Building | Live check | Real runs N of 3 | Kit | Live | Retired> | v<version> | claude/<app-slug>-app.md · page <live address or none> · switch <on | off | go-live date> · prompt v<N> | Next: <step, who>
```

**Shared claim row:** `| S<n> | Claim, as worded on the pages | Source (URL) | Last checked | Status | Pages using it |`.

**Kit section of the app file** (this skill owns its fields; the app builder's template holds the heading):

```
## Kit
- Claims: <claim; source; last checked; by whom>, one line each. Shared claims used: S<n>, ...
- Reader prompt: claude/<app-slug>-reader-prompts-v<N>.md, v<N> from recipe <version>; change notes, one line each.
- Card: <heading; text; labels; picture path>. Tracking name: build-your-app-<app-name> (registered <date>).
- Posts: <LinkedIn post, first comment, newsletter line, in full>; approved <date> or not yet; post date <date>.
- Bundle approved <date>. Live since <date>; switch <on | off | date>; last checked <date> (<how>).
```

**Hub site doc**: sections "Live files", "netlify.toml", "Deploy log" (newest first, the last five entries only) and "Standing decisions".

## 3. Who updates what

| Event | Register | Hub site | Shared claims | Kit files |
|---|---|---|---|---|
| Brief written (builder Mode B) | Add line | | | App file: Brief, Decisions |
| App built or changed (builder N or C) | Update line | | | App file: Build and test |
| Kit made (Mode K) | Status, prompt, next step | | Re-use, add new shared claims | App file: Kit; prompt file |
| Deploy (Mode H) | Page, switch | File list, deploy log | | App file: Kit (date live, last checked) |
| Switch flipped or go-live date set (Mode H) | Switch | Deploy log | | |
| Kit updated (Mode U) | Prompt v<N> | If deployed | Changed claims | App file: Kit; new prompt file if changed |
| Quarterly check (Mode Q) | "Last quarterly check" line only | | Report only | Report only |

## 4. Rules

1. Edit one line or section at a time with `project_write` edits, never a whole-file rewrite, and claim the register before editing it (`gps-ai-parallel-work-and-handovers`).
2. Read the doc in the same chat before editing it.
3. Dates in full ("15 December 2026"), Perth time.
4. Facts only: a decision is recorded as Andrew's only when he made it; Claude's suggestions are marked "suggested".
5. Never record real client names, email contents or personal data in these docs; they describe the apps, not the people who use them.
