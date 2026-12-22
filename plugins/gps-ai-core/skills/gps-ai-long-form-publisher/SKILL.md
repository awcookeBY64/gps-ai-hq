---
name: gps-ai-long-form-publisher
description: "Plans, writes and produces GPS-AI prompt books and business books. PROMPT BOOK: prompts for a role, industry or task in one fixed layout, each test-run, kept consistent across a series, and produced as a lead magnet, paid product, workshop or course handout, or client deliverable. BUSINESS BOOK: picks up an outline or draft chapters (such as AI and Leadership), keeps a book bible, drafts and checks chapter by chapter in Andrew's voice, and prepares a self-published edition (manuscript, front and back matter, cover brief, ISBN, legal deposit). Use for prompt book, prompts for CFOs, write chapter 3, my AI and Leadership book, book outline, self-publish my book. For GPS-AI books use this, not doc-coauthoring. Not for articles (thought-leadership-writer), single prompts or Claude Project instructions (gps-ai-prompt-improvement), the lead magnet funnel (gps-ai-lead-magnet-builder), multi-format toolkits (gps-ai-toolkit-builder) or courses (course-production-engine)."
---

# GPS-AI Long-Form Publisher

Scope: deliver what was asked, at the scope asked; if a better approach exists, say so in a line and carry on; stop and report when done.

A book is written over dozens of sessions, so its biggest risk is drift: chapter 9 contradicts chapter 2, a term changes its meaning, a statistic goes stale, a prompt in one edition differs from the same prompt in another. This skill works like a publisher's editor with a project bible: every session starts by reading the record of what has been decided, and ends by updating it.

## Where the facts come from

Copy these from their owners; never retype them from memory or from this skill.

| Need | Owner |
|---|---|
| Andrew's voice (chapters, introductions, back-cover copy) | `andrew-voice` (article register for chapters; length set by the chapter brief) |
| House voice, banned words, signature phrases, confirmed framework names, odd-numbers rule | `gps-ai-brand-qa` |
| Bio forms, copyright line, contact details, call to action | `gps-ai-contact-and-cta-standards` |
| Branded Word and PDF look (prompt books, handouts) | `gps-ai-document-style-system` |
| Claims, statistics, dates and sources | `gps-ai-content-verifier` (dated claims go on to `citation-currency-checker`) |
| Prompt quality review | `gps-ai-prompt-improvement` |
| Project folders, file names and versions | `gps-ai-filing-system` |

## Pick a mode

| Andrew says | Mode |
|---|---|
| "prompt book for [role / industry]", "prompts for CFOs", "add prompts to the [role] book", "a client edition of the prompt book" | 1 PROMPT BOOK |
| "my AI and Leadership book", "write chapter N", "outline the book", "edit the manuscript", "get the book ready to self-publish" | 2 BUSINESS BOOK |

If it is not clear, ask one short question.

## Mode 1 - PROMPT BOOK

The prompt layout, register columns, testing rules and edition table are in `references/prompt-book.md`; read it first.

1. **Scope** (questions one at a time): the role, industry or task; the use (lead magnet, paid product, handout, client deliverable); the reader's AI experience; which AI tools the reader uses; target number of prompts. Check the series register for prompts that already exist.
2. **Plan** the sections by the reader's real tasks (for example, a CFO's month-end, board reporting, forecasting), not by AI features. Show the plan; write once Andrew agrees.
3. **Write each prompt** in the fixed layout: purpose, the prompt, what to give it, an example answer, risks and the human check.
4. **Test each prompt** in a fresh context (a clean chat, or one helper for a large batch) on its example input, checking the answer does what the purpose promises. Fix or drop prompts that fail. Record in the register what was tested, in which tool and when. If the book names another tool (Copilot, ChatGPT, Gemini), say the prompts were tested in Claude unless Andrew tests them there.
5. **Quality review:** run `gps-ai-prompt-improvement` on the first five prompts and on any prompt that failed its test, then carry the lessons through the rest.
6. **Check:** claims in introductions and examples through `gps-ai-content-verifier`; the whole book through `gps-ai-brand-qa`.
7. **Produce for its use** (see the edition table in the reference): branded Word and PDF through `gps-ai-document-style-system`; a lead magnet edition goes to `gps-ai-lead-magnet-builder` for its funnel; a handout edition is handed to the workshop or course skill that asked for it.
8. **Update the series register** and file the edition per `gps-ai-filing-system`.

Example inputs and answers use invented, clearly fictional businesses and people, never client data. Every prompt that touches personal or client information carries the privacy line from the reference file.

## Mode 2 - BUSINESS BOOK

The book bible template is in `references/book-bible.md`; the self-publishing checklist is in `references/self-publishing.md`. Read the bible at the start of every session.

**Stage 1 - Find what exists (first session only).** The outline and draft chapters are on Andrew's computer. Ask for access to his GPS-AI workspace folder, search it for the book's files, and show an inventory: file, date, word count, which chapter. Ask which versions are current. Never edit his originals: work on copies saved as new versions per `gps-ai-filing-system`. If the computer cannot be reached, ask him to attach the files.

**Stage 2 - Build the book bible** from the outline and chapters, and agree it with Andrew one decision at a time: working title, thesis in one sentence, reader, the promise to the reader, chapter map, style sheet, claims log, glossary, permissions log and open decisions. The bible is a file in the book's project folder and is the record every later session reads.

**Stage 3 - Draft chapter by chapter.**
1. Write a one-page chapter brief (purpose, key message, sections, stories, frameworks, target length) and get Andrew's yes.
2. Draft in Andrew's voice. Stories come from Andrew; where one is needed and none is supplied, leave a marked placeholder such as `[STORY: a CFO who ...]` rather than inventing one.
3. Quote other people briefly and with attribution. Anything longer than a short quote, and any epigraph from song lyrics or poetry, goes in the permissions log for Andrew to clear.
4. Run `gps-ai-content-verifier` on the chapter and record each claim in the claims log.
5. Check the chapter against the bible: terms used as defined, no story repeated from another chapter, no contradiction with earlier chapters. Report anything found.
6. Update the bible: chapter status, a five-line chapter summary, new terms and claims.

**Stage 4 - Whole-book edit.** A structural read for repetition, gaps and flow; a re-check of the claims log with `citation-currency-checker` (claims age while a book is written); Andrew's read. Recommend a professional copy-editor and proofreader before publication; this skill does not replace them.

**Stage 5 - Self-publishing production.** Work through `references/self-publishing.md`: manuscript, front and back matter, cover brief, book description and keywords, ISBN, platform files and legal deposit. Platform specifications and legal rules change, so read them from the official pages at the time; never from memory.

Chapters can also become articles (`thought-leadership-writer`) and episodes (`gps-ai-podcast-producer` Mode 4); the launch campaign belongs to `marketing-content-engine`.

## Rules

- Ask before overwriting or deleting any file; a new draft is a new version.
- Never invent a story, client, quote, statistic or source. Mark the gap.
- British English; frameworks Andrew presents as his own follow the odd-numbers rule in `gps-ai-brand-qa`.
- Drafting happens in the Docs type unless Andrew asks for a file; finished editions are files (Word, PDF, the platforms' formats).
- Written outputs cover the substance without filler sections or repeated summaries.

## Hand-offs

| Need | Skill |
|---|---|
| Lead magnet funnel, landing page copy, nurture emails, tags | `gps-ai-lead-magnet-builder` |
| Sales page on a GPS-AI site | `gps-ai-public-site-builder` |
| Branded Word and PDF | `gps-ai-document-style-system` |
| Book cover or artwork as a visual design | Claude's Design type, or `infographic-ideation` for a Nano Banana brief |
| Research papers behind a chapter | `technical-research-translator` |
| Articles from chapters | `thought-leadership-writer` |
| Audio episodes from chapters | `gps-ai-podcast-producer` |
| Launch campaign and calendar | `marketing-content-engine` |
| Prompt quality review | `gps-ai-prompt-improvement` |
| Fact-check and currency | `gps-ai-content-verifier`, `citation-currency-checker` |
| Brand and voice check | `gps-ai-brand-qa` |

## Skill record
- Version: 1.0 (22 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for business book stages 2 to 4
- Reviewed with: skill-optimiser v1.5 and one independent review
- Full history: Notion > Skills Register > gps-ai-long-form-publisher
- Recent changes (last 3):
  - 1.0 (22 Nov 2026): created; prompt books (four uses, fixed layout, every prompt test-run, series register) and business books (book bible, chapter-by-chapter drafting and checks, self-publishing production)
