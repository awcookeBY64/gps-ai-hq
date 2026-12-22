---
name: "notebooklm"
description: "Controls NotebookLM (also called Gemini notebooks) through Claude in Chrome: reading a notebook, asking it questions, pulling summaries and key takeaways, adding sources (URLs, text, files, Google Docs, YouTube), building a researched source pack, generating Studio outputs (audio overviews, slide decks, infographics, study guides, briefing docs, mind maps, timelines, FAQs) and creating notebooks. Triggers on any request that names NotebookLM or Gemini notebooks: \"open NotebookLM\", \"check my [name] notebook\", \"ask my notebook about X\", \"what does my notebook say about X\", \"add [source] to NotebookLM\", \"research X and add it to my notebook\", \"generate a slide deck from my notebook\", \"make an audio overview\", \"use NotebookLM Studio\". Not for building a deck outside NotebookLM (use presentation-architect), or open web research with no notebook involved (use deep-research)."
---

# NotebookLM

Controls NotebookLM at https://notebooklm.google.com through Claude in Chrome (Andrew's own Chrome, with his Google sign-in). "Gemini notebooks" means the same thing. Five actions: read or ask, add sources, build a research pack, generate Studio outputs, create a notebook.

## Step 0: start here every time

1. Read the `chrome-browser` skill's SKILL.md before the first browser step; it covers loading the browser tools, tabs and site permissions.
2. Get a tab with `tabs_context_mcp`, then take a screenshot to see the current state.
3. If not on NotebookLM, navigate there and screenshot again.
4. If a Google sign-in screen appears, stop and ask Andrew to sign in. Never handle the sign-in yourself.

## Find and open a notebook

The homepage shows notebooks as cards. Screenshot, then `find("<notebook name> card")` and click it. If Andrew didn't say which notebook and there are several, list what you see and ask which one.

## Action: read or ask

Use the notebook's own chat; it answers from the notebook's sources and cites them.

1. Open the notebook and click the chat box (bottom centre).
2. Type the question as Andrew would phrase it, then press Enter.
3. Wait a few seconds and screenshot the answer; scroll if it is long.
4. Report the answer cleanly in your own formatting, keeping NotebookLM's source references. Don't paste raw chat output.

The chat is the best extraction tool: ask the notebook rather than scraping the sources panel.

## Action: add sources

1. Open the notebook and click **Add source** (top of the left-hand Sources panel).
2. Choose the type:
   - **Website or YouTube link:** paste the URL.
   - **Copied text:** paste the text.
   - **File:** use `file_upload` with the file's path and the file input element. Do not click the file picker button; it opens a system dialog you can't use.
   - **Google Doc:** choose Google Docs and pick the file.
3. Confirm, wait for the processing spinner to finish, and screenshot to check the source appears.

Only add files or links Andrew gave or approved. Client material goes in only if Andrew says so.

## Action: research pack

For "research X and add it to my notebook", or whenever Claude is writing the sources itself:

1. **Scope.** Ask, one question at a time, what the notebook is for and what period or region matters, unless already clear.
2. **Research** with `deep-research` (or `technical-research-translator` when the input is a paper; research directly if deep-research can't run). When the material is already in hand (this conversation, Andrew's notes), skip steps 2 and 3.
3. **Check the key claims** (statistics, dates, rules) with `gps-ai-content-verifier`; drop anything that can't be sourced.
4. **Write one source document per subtopic**, not one large block: a clear title, a short summary, the findings, and a source list with URLs and an "as at" date on every source.
5. **Show Andrew the list of source documents** (titles and one line each) and get his yes before adding them.
6. **Add each** as copied text (or as a Google Doc if Andrew prefers), then confirm each one finished processing.
7. **Save the pack** to Andrew's workspace under `gps-ai-filing-system` rules.

Feeding NotebookLM curated, dated, separate sources gives far better answers and Studio outputs than one long paste.

## Action: Studio outputs

Studio is the right-hand panel. Outputs include Audio Overview, slide deck, infographic, mind map, study guide, briefing doc, timeline and FAQ; the menu changes as Google adds features, so screenshot and look (newer items may sit under a "more" or "+" option).

1. Open the notebook and find the Studio panel.
2. Open the output's customise option (the small pencil or arrow beside the button), not the main button.
3. Write a specific prompt; never leave it blank. Use the GPS-AI defaults below and add whatever Andrew asked for.
4. Generate. Once it has started, tell Andrew it is in progress and that NotebookLM will show it when ready. Don't wait for long outputs.

**GPS-AI prompt defaults:**
- **Audio Overview:** "A calm, well-informed conversation for Australian business leaders. Lead with the practical implications, use concrete examples, keep claims tied to the sources, and avoid hype and jargon. British English."
- **Slide deck or infographic:** "Three, five or seven key points with a clear hierarchy, from the problem to the implications to the next step. Plain language, no hype."
- **Study guide or briefing doc:** "Focus on practical application for leaders; define key terms clearly; include realistic scenarios."

The Audio Overview hosts are AI voices, not Andrew. Anything going to a client or the public is checked with `gps-ai-brand-qa` first, and its claims with `gps-ai-content-verifier`.

## Action: create a notebook

1. On the homepage, click **New notebook** (or "+").
2. Click the title at the top and type the name Andrew gave.
3. Add sources (above). NotebookLM generates a summary once they finish processing.

## Saving outputs

Text Andrew wants to keep (answers, takeaways, a research pack) is saved to his workspace following `gps-ai-filing-system` naming. Downloaded files (audio, slides) land in Chrome's download folder; tell Andrew where to find them and offer to move them into the right project folder.

## Working tips

- Screenshot before and after every step: NotebookLM's layout varies by account and feature rollout.
- Use `find` before clicking; its references are steadier than pixel positions.
- Source processing and Studio generation run in the background: confirm with a screenshot, never assume.
- One action at a time.

## Reporting back

Say which notebook was used, what was done and what came out. Present extracted information cleanly. For Studio outputs, say what was started and where it will appear.

## Skill record
- Version: 2.0 (10 October 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1 (Batch 12)
- Full history: Notion > Skills Register > notebooklm
- Recent changes (last 3):
  - 2.0 (10 Oct 2026): "When in doubt" removed and not-for lines added; "Gemini notebooks" trigger (same tool); research pack action (scope, research, claim check, dated sources, approval, filing); GPS-AI voice prompt defaults replace the excited-hosts prompt; reads the chrome-browser skill first; saving follows the filing system
  - 1.0 (2026): created