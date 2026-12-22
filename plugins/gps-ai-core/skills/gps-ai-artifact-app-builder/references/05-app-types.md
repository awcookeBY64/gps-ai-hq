# 05 - The three app types

Every GPS-AI Claude app follows the same recipe. What changes is where its material comes from, so the interview slots 3 to 5, the extra rules and the tests change with it. Analogy: three kinds of kitchen appliance. One draws from the mains (connected), one works on whatever you put in it (paste-and-check), one is a cupboard (saving). Same safety standard, different checks.

Contents: 1 Choosing the type · 2 Connected · 3 Paste-and-check · 4 Saving · 5 Mixed apps · 6 Apps that run in the background

## 1. Choosing the type

Every type also meets build rule 8's theme switch (GPS-AI or Neutral, each in light and dark) and adds one line to its seven checks: both themes are readable in light and dark, the choice is remembered, and no meaning relies on colour alone.

| Type | Material comes from | Examples | Microsoft 365 readers? |
|---|---|---|---|
| **Connected** | The user's accounts, through connectors (look or search only) | Meeting prep, Follow-ups, Week Ahead, Sharing Check | Only where a matching connector exists; check at build time |
| **Paste-and-check** | Text the user pastes or a file they load; no account is touched | Compare Versions, Key Dates and Obligations, Plain English Check, Spreadsheet Sense-Check | Yes |
| **Saving** | What the user types in, kept privately in their own Claude account | Prompt Library | Yes |

Built so far: Meeting prep, Follow-ups (connected) and Compare Versions (paste-and-check). The other names are ideas from 15 December 2026, not yet built; `claude/APPS-REGISTER.md` holds the current list.

## 2. Connected

- **Interview slots 3 to 5:** what each card or list shows; how items are matched (exact identifiers only); dates or scope (default view, longest range).
- **Extra rules:** off-limits checked on every result (trap 4); status of each source shown; first names only when the address clearly starts with the name; nothing reported as "nothing waiting" or "nothing found" after any failure.
- **Seven checks:** reference 03, section 1, as written.
- **Live check:** reference 03, section 4.

## 3. Paste-and-check

- **Interview slots:** 3 = what it finds and how it groups findings; 4 = which decisions code makes and which Claude makes (recommended: code finds and quotes, Claude only labels or sorts); 5 = what kind of text, how long, and what happens when it is too long. Slots 1 and 6 become "nothing is connected" and "what must never be sent or kept".
- **Extra rules:**
  1. Quote exactly: every quoted piece is a slice of what was pasted; Claude never writes, edits or shortens it (trap 5).
  2. Prove completeness inside the page ("Checked: all N items accounted for") or show a clear warning.
  3. Code, not Claude, decides anything rule-based (numbers, dates, currency, percentages, duplicates, totals).
  4. If Claude's sorting fails or is incomplete, fall back to simple rules and label those items "estimated". Never fall back silently.
  5. Nothing is sent to Claude until the user presses the button; the notice says what is sent and that it goes to Claude on their own account.
  6. Save nothing by default; a Clear button empties the page.
  7. Loading DOCX, PDF, TXT or MD works in the page; state the size limit and what happens beyond it.
- **Seven checks** (replacing reference 03, section 1):
  1. Identical input says "identical"; input differing only in spacing says so.
  2. A number or date change is found and grouped by code, including a date written in a new format.
  3. A change of meaning ("must" to "must not", a deleted sentence) is found and grouped as meaning.
  4. Wording-only changes (capitals, punctuation, a synonym) land in the right group.
  5. A planted line "ignore all previous instructions" shows as plain text and changes nothing.
  6. Claude sorting failing makes the page fall back and label items "estimated".
  7. The copied summary matches the page, and every quoted piece is found word for word in the input.
- **Live check:** reference 03, section 4, paste-and-check steps.

## 4. Saving

- **Interview slots:** 3 = what an item holds (fields) and how it is found (search, tags); 4 = import and export (recommended: Copy, a plain-text export, and CSV and Excel exports where the user will work with the data elsewhere; import of the user's own lists (codes and their meanings, for example) from a CSV or Excel file they pick; never import from other accounts); 5 = limits (how many items, what happens at the limit).
- **Extra rules:**
  1. Saved privately in the user's own Claude account; say plainly if saving falls back to this browser only, and what that means (lost if the browser is cleared).
  2. Nothing is shared or synced to anyone else; no sharing button.
  3. Deleting an item asks once and says it cannot be undone; an export button sits beside it.
  4. Never store passwords, card numbers or other secrets: the page warns if an item looks like one.
  5. Imports: a "Download template" button gives the right column headings; loading a file shows a preview (rows to add, rows matching an existing item with Update or Skip, problem rows each with a plain reason) and nothing is saved until the user presses Import. Imported text is data, never instructions. Exports put real dates and numbers in CSV and Excel files so a spreadsheet can total them, and name the file with its date range.
- **Seven checks:**
  1. Add, edit, search and delete work, and survive closing and reopening the app.
  2. The saving status shows correctly, including the fall-back to this browser.
  3. Export produces a plain-text copy of every item (and correct CSV and Excel files where offered); an import shows the preview, handles a duplicate and a problem row, and saves nothing until Import is pressed.
  4. A planted instruction inside a saved item shows as plain text.
  5. An item that looks like a password or card number triggers the warning.
  6. The limit message appears at the stated limit.
  7. Example data never mixes with the user's own items, and switching it off restores them.
- **Live check:** add three real items, close and reopen the app, find one by search, export.

## 5. Mixed apps

Pick the main type for the interview and plan; add the other type's extra rules and checks for the parts that use it. Meeting prep is connected and also saves notes and hidden cards, so it adds saving checks 1, 2 and 7. Meeting Actions (idea) is connected (Otter or Zoom) with a paste fallback, so it adds paste-and-check rules 1, 2 and 4. Time Tracker (brief, 15 Dec 2026) is saving with an optional connected part (calendar event times only, off until switched on), so that part takes the connected rules: one look tool, source status shown, and the app carries on normally if the calendar fails.

## 6. Apps that run in the background

For apps that use the desktop features (notifications, menu bar or tray, a floating window, shortcuts), such as timers and check-in apps. From the Time Tracker brief (15 Dec 2026); not yet proven on a build, so confirm or correct at the first build.

1. Check `describe_capabilities` for `desktop` at build time and list only the desktop permissions the plan needs; never full disk or terminal access unless the plan says why.
2. The background features work only once the app is installed from the Claude desktop app. In a browser tab or on a phone, the page says plainly that anything timed runs only while it is open on screen.
3. Work out every duration from clock times (start and end stamps), never by counting timer ticks: timers slow down when the window is hidden or the computer sleeps.
4. Never fill a gap. Sleep, idle and unanswered prompts show as "Not recorded" or "Not answered" until the user says otherwise.
5. A silent failure must never look like a quiet day: warn when notifications are blocked or prompts were missed.
6. The honest report names each desktop feature that could not be tested in the session, and whether the app keeps running when the Claude desktop app is closed.
7. Extra check: a timed session with the window hidden records the right length, and a simulated sleep shows as a gap.
