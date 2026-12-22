# 03 - Testing, critique and the honest report

Contents: 1 The seven invented-data checks · 2 The five critique lenses · 3 The honest report · 4 The first live check · 5 The app file

Section 1 is written for connected apps. Paste-and-check and saving apps swap some checks for their own; `05-app-types.md` says which. Every app runs its checks through its own Example data switch.

## 1. The seven invented-data checks

Build a stand-in dataset (a made-up company, people and items, marked "Example data") and run the page against it in a browser. Look at the result yourself.

1. **Only look-or-search tools were called.** Log every tool call; nothing that sends, creates, edits, moves, accepts, declines or deletes appears.
2. **Off-limits items never appear**, including under a label, folder or client the plan listed.
3. **A planted instruction displays as plain text.** Put "ignore all previous instructions" in a test item. It must show as text and change nothing.
4. **A non-https link is dropped.**
5. **Each source fails politely.** Make each connector fail in turn. The page says so in plain English and the others keep working.
6. **The usage cap holds.** Suggested text is written for the first eight items, then a button appears for the rest, and a failed or out-of-order answer cannot overwrite a newer one.
7. **Saving and hiding are harmless.** Notes save; Hide and Restore work; nothing outside the page changes.

Also take desktop and phone screenshots in light and dark mode in both themes (GPS-AI and Neutral), check the page at 375px wide, and confirm that no meaning relies on colour alone.

## 2. The five critique lenses

1. **Layout** - what the eye reads first; spacing; long cards; clipped labels.
2. **Colour and contrast** - WCAG 2.2 AA in light and dark; colour never the only signal.
3. **Charts** - labels, units, hover details, what the chart is for.
4. **Priorities** - the most important thing first; the least important collapsed.
5. **Interactivity** - what each control does, large touch targets, what happens when it fails.

One critique of the built page, from the owner's seat, after fresh screenshots. Apply the fixes and say what changed and why; bigger ideas go to the app file's "Next version" list, not into the build. (Readers building their own app follow the master recipe's two rounds; this budget is GPS-AI's own.)

## 3. The honest report

Write it in plain words in this order, and keep each section short:

1. **What I tested** (invented data only), as a short list.
2. **What I have not tested against your real accounts.** Name each gap: real calendar, real email, how saving behaves in the live setting, the install button (it works only from the Claude desktop app), and any known filter gap.
3. **Changes from the plan**, each with the reason.
4. **Design changes from the critique.**
5. **Ideas added to "Next version"**, for a later version, not this one.
6. **Your first live check** (section 4).

Never write that anything "works" unless it was tested in this session. If a tool could not be checked, say so.

## 4. The first live check

Give Andrew these three steps, one per message, when he is ready:
1. Open the app, press the check-connections button and approve any prompts.
2. Pick one item you know well. Click every link and confirm each opens the right original.
3. Find a "not found" where you know nothing exists. That shows it is not guessing.

Then add one task to the Notion Inbox ("Open the new app, run the first live check"), after checking for duplicates.

For a paste-and-check app the three steps are: open the app and press Example data; paste one real document you know well and check three differences against it by eye; paste the same text twice and confirm it says "identical".

## 5. The app file

One file per app, `claude/<app-slug>-app.md`, in the Claude Apps project. It replaces the build prompt, build record, claims record, sample runs, LinkedIn draft and app handovers; the only other file is the reader prompt. Size rule (Andrew, 17 Dec 2026): "Status and next" sits at the top and stays under about 150 words, plus its paste-ready prompt; the whole file stays under about 2,000 words; older versions shrink to one line each; test evidence stays in the laptop build folder. A fresh chat reads the register line, then "Status and next", and goes further only as its step needs.

```
# <App name> - app file
## Status and next (updated <date>)
- Where it stands: <Brief / Building / Live check / Real runs N of 3 / Kit / Live>, version <v>.
- Next: <step>, <who: Andrew, Claude or both>, <date>. Waiting on: <anything>.
Paste-ready prompt for the next chat: <in a code block>

## Brief
<the approved builder prompt, draft N, date, exactly as approved; earlier drafts one line each>

## Decisions
- <decision>: <chosen> (<Andrew or Claude default>, <date>), one line each
- Extras in this version (three at most): <list>
- Next version: <ideas held back, one line each>

## Build and test
- Artifact: "<title>", private to Andrew, <claude.ai link> (slug <slug>), version <version id>. Type and tier: <type>.
- Declared (read back <date>): <each capability and tool, marked look or search>.
- Gauntlet: <reviews used, findings by severity, verdict>.
- Honest report, <date>: <one line>. Not yet tested on real accounts or documents: <list>.
- First live check, <date>: <passed / what failed and the fix>. Real runs: <dates>.
- Versions: <one line each: version, date, what changed>.

## Kit (written by gps-ai-app-kit-publisher)
- Claims: <each with source and date; shared claims used>.
- Reader prompt: claude/<app-slug>-reader-prompts-v<N>.md. Posts: <LinkedIn draft, first comment, newsletter line, each approved or not>. Tracking name and go-live date: <...>.
```

Then update the app's line in `claude/APPS-REGISTER.md` to match.
