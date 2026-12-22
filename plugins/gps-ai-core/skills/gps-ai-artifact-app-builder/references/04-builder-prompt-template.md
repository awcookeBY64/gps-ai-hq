# 04 - The builder prompt (Mode B)

A builder prompt turns an idea into a paste-ready brief that a fresh Claude chat can follow from interview to honest report. Every app so far started this way; from 17 December 2026 the brief lives in the app's own file, `claude/<app-slug>-app.md` (Brief and Decisions). Analogy: the builder prompt is the architect's brief; the master recipe is the building code it must meet.

Contents: 1 When to write one · 2 Steps · 3 The decision sheet · 4 The template · 5 Checks before handing it over

## 1. When to write one

- Andrew has an idea and wants it ready to build later, or in another chat.
- The app is new enough that the nine-question interview would take a long time without a starting point.
- Skip it for a small change to an existing app (Mode C) or when Andrew says "just build it".

## 2. Steps

1. **Read** `claude/APPS-REGISTER.md` (is there a near twin to start from?), the master recipe (sections 2 to 5) and the type's section in `05-app-types.md`.
2. **Settle the WHY in one or two sentences** with Andrew: the problem, who has it, what "useful" looks like. Problems first: if the problem is vague, ask before writing.
3. **Pre-answer what you can.** From the request, the register and the connected accounts, fill everything that is not a real choice, and log low-stakes choices as "Claude default".
4. **Write the decision sheet** (section 3): five questions at most, asked of Andrew one at a time, so reviews later find faults rather than make choices.
5. **Set the extras.** Andrew chooses three at most for this version; every other idea goes to the "Next version" list, not into the build.
6. **Write the prompt** in the template below. Adapt the nine build rules and the seven tests to the app; do not drop a rule, and mark adapted ones in your notes.
7. **Critique it once, from two seats**: Andrew's (is anything here a decision he has not made?) and the building chat's (could it follow this without guessing?). Fix, then show Andrew the brief, the decision sheet and the extras for one approval.
8. **Save** to the Claude Apps project as `claude/<app-slug>-app.md` from the template in reference 03, section 5: the prompt under Brief (with "draft N" and the date), the answers, extras and "Next version" under Decisions, and "Status and next" at the top. Never overwrite an approved brief; a later change goes under Decisions.
9. **Register** the app in `claude/APPS-REGISTER.md` as one line with status "Brief (draft N)".

## 3. The decision sheet

Start from the questions for the app's type, then add any other real choice, to five at most. Each gives the recommended option first, what each option means in plain words, and the cost of changing it later (cheap: a setting; dear: how records are stored or what may be read).

| Type | Ask first |
|---|---|
| Connected | What is off limits (labels, folders, clients); what the app shows when a source is only part-read |
| Paste-and-check | What goes to Claude and what stays in the page; what the app may guess, and how a guess is labelled |
| Saving | How records are stored (and what an import or export holds); what happens with the app open in several windows |

A mixed app asks the questions for its main type, plus any from the other type that its extra parts raise.

## 4. The template

Words in `{braces}` are filled for the app. Keep the headings and their order.

```
Build me a personal "{APP_NAME}" app as a Claude artifact that I can install as an app. Do not build anything yet. First, interview me.

WHY: {one or two sentences: the problem, and what I need to be able to trust or do}.

WHAT THE APP DOES
- {each screen, list or button, in plain words}
- {what it shows when there is nothing to show, and when something fails}
- {the Copy output, if any: what it contains}
- An "Example data" switch that runs every screen on an invented company, clearly marked.

SKILLS: Use my GPS-AI skills where they apply: gps-ai-artifact-app-builder for the build recipe ({TYPE} type), gps-ai-html-design-system for the GPS-AI theme (every app has a GPS-AI and Neutral theme switch), gps-ai-gauntlet before you hand the app over, and gps-ai-brand-qa on any wording that carries GPS-AI branding.

PART 1 - DECISIONS AND SCOPE
Decisions already made (do not reopen them):
- {each decision sheet answer, one line each}
Extras in this version (no others): {three at most}
Not in this version: {the "Next version" list}
Ask me only what these leave open, one question at a time, with your recommended option first and what each option means in plain words. When you have my answers, summarise the plan in seven bullet points, list exactly which capabilities and connector tools the page will declare (check what is allowed at the time, never from memory), and wait for me to say "go".

PART 2 - BUILD RULES
{the nine build rules from the master recipe, first person, adapted to this app, plus the type's extra rules from 05-app-types.md}

PART 3 - TEST AND CRITIQUE
- Test first with the Example data switch and show screenshots on desktop, on a phone at 375 px wide, and in light and dark mode in both themes. Check seven things: {the type's seven checks, written for this app}.
- Run one critique of the built page on layout, colours, priorities and interactivity, from my seat, after looking at fresh screenshots. Apply the fixes and say what changed and why. Put bigger ideas on a "Next version" list; do not build them.
- Finish with an honest report: what you tested with invented data, what you have not tested with my real {accounts or documents}, that the install button works only from the Claude desktop app, and where any AI sorting can be wrong. Never say anything "works" unless you tested it in this session.
- Explain everything in plain words, as if I am not technical.
```

## 5. Checks before handing it over

1. Every rule in master recipe section 4 appears, adapted or as written.
2. The decision sheet has five questions at most, each a real choice with a recommended option and the cost of changing it later, and the extras number three at most.
3. Nothing in the prompt claims a connector tool, plan or limit from memory.
4. The Example data switch and the seven tests are written for this app, not copied from another.
5. The prompt and the register line agree on the app name, slug and type.
