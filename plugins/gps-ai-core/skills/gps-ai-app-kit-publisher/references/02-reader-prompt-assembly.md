# 02 - Assembling the reader prompt

The reader prompt is generated, not written. The master recipe lives in `gps-ai-artifact-app-builder` (`references/01-master-recipe.md`, section 6). Copying from it is what stops the article's prompt and Andrew's own builds from drifting apart. Analogy: one master recipe, printed on a card for each reader.

Contents: 1 Steps · 2 Versions · 3 What surrounds the prompt · 4 Checks

## 1. Steps

1. **Read the master recipe** sections 2, 4, 5 and 6 at the time of the build, not from an earlier kit.
2. **Fill the slots** in 6a (quick start) and 6b (full interview) for this app: app name, sources, card or screen noun, contents, identifier, output noun. Reword the nine interview questions for this app, keeping nine, in the same order.
3. **Copy the rules verbatim**: the nine build rules (first person), the test and critique block, the "do not build anything yet" opening and the "wait for go" ending. Do not shorten, reorder or add a rule here. If a rule is missing, propose it to Andrew as a change to the master recipe through `gps-ai-artifact-app-builder`.
4. **Add app-specific rules** only in the slot for them, and mark each as app-specific in your notes.
5. **Number the prompt** (section 2) and put the version and last-checked date next to it on the page.
6. **Save the exact text** of both prompts as `claude/<app>-reader-prompts-v<N>.md` in the Claude Apps project, and put the version in the app's register line and its app file's Kit section. A new version is a new file; keep the old one for history.

For a paste-and-check app, use the wording swaps at the end of master recipe section 6, and take the seven tests from the builder's `references/05-app-types.md`.

## 2. Versions

- **Major** (2.0) when a question, a rule or the order of steps changes.
- **Minor** (1.1) for wording only.
- The page shows "Prompt version 1.1 | last checked 14 December 2026" beside the prompt. Keep a one-line change note in the app file's Kit section.
- The page's prompt version is the kit's own; it is not the master recipe's version. A kit made from master recipe 2.0 starts at its own 1.0. Record both in the app file's Kit section ("prompt 1.0, from recipe 2.0").

## 3. What surrounds the prompt on the page

1. Three questions to answer before pasting (what may it read, what must it never do, what if it is wrong).
2. Which prompt to start with: the quick start (three questions) or the full interview (nine). Recommend the quick start.
3. A Copy button that falls back to selecting the text if copying is blocked, with a visible message.
4. "What happens next": answer one question at a time, check the plan, say "go", test on invented data, then connect real accounts; install from the Claude desktop app.
5. "Your first live test and how to stop it", with the three steps from the builder's report.

## 4. Checks before publishing

1. Paste each prompt into a fresh Claude chat with connectors on. It must ask its questions first, one at a time, and build nothing until "go".
2. The page's prompt text and the master recipe's rules match word for word, apart from slots.
3. The Copy button works; the fallback selects the text.
4. The seven build-and-test claims in the article are the ones the prompt actually causes.
