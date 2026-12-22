# 01 - Build checklist (diagnostics, gates, thank-you pages, printable tools, website templates, framework kits, articles)

Read at Step 1 when the run is not a Claude app. Claude-app runs use the preset Standard in SKILL.md ("Claude apps") and need nothing here.

Contents: 1 Starting Standards by kind of work · 2 The B checks (B1 to B7) · 3 Not testable from the cloud workspace

## 1. Starting Standards by kind of work

**GPS-AI website templates** (`gps-ai-website-starter`, `references/harvest.md` steps 6 and 7): the Standard used for public template v2.0 and hub template v2.0 (7 and 8 Nov 2026) was U1 to U5, B1 adapted to the template's own tests and bake (`npm test`, then `npm run bake`, on both templates), B2 to B5 and B7; B6 skipped (no questions or scores). Treat that as the starting draft. A `HARVEST.md` row written during the run is part of the work: the next reviewer checks it (a row written during the last review or the close-out goes under "Not tested"). After a practice-copy trial, the trial's changes get one light review.

**GPS-AI framework kits** (`gps-ai-framework-kit-builder`): the starting Standard is U1 to U5; B1 as the kit engine's own checks, re-run by the reviewer (`test_page.py` on every use mode being shipped, `gate.py` on every deck, the video played through); B2 (map modes, pickers, planner fields, PDF and Copy, lens links); B4 and B5; B6 read as framework wording against its approved source (the project brief or the framework's IP Asset Register entry), since there are no scores; B7 for lead magnet pages only. B3 skipped: the pages capture nothing (an email gate is checked in `gps-ai-lead-magnet-builder`'s own run). The five outputs the kit hands to other skills are outside this run unless Andrew adds them to the Task.

**Articles and published artifacts** (a blog post or "Build Your App" piece, an artifact page, anything with a copyable prompt, a booking button or screenshots): the starting Standard is U1 to U5; B2 (links, the copy button, and any copyable prompt run once in a fresh chat); B4 and B5; B6 read as copy checks (no placeholder text, screenshots and captions match). B1, B3 and B7 are skipped unless the page captures contacts or carries tracking code. Run it on request, or when Andrew says the piece is going to be shared. After publishing, check the live URL once more (links, booking button, copy button), because a local file can pass while the published page fails.

Build Your App guide pages now get one reader-seat review in `gps-ai-app-kit-publisher` instead of a Gauntlet run; this Standard stays for other articles and published artifacts.

## 2. The B checks

| ID | Check | Passing means | How to test | Inspector (report-only) |
|---|---|---|---|---|
| B1 | Builder's own checks, re-run | `scripts/validate_app.py` shows no P1 failures and M1 to M9 pass (diagnostics, gates); or the prototype QA checklist passes (pages, tools). The builder's word never counts | Run the validator yourself; read for M1 to M9 | `netlify-diagnostic-app-builder` (`references/05-qa-rubric.md`), `gps-ai-prototype-builder` (`references/03-qa-and-failure-modes.md`) |
| B2 | Every interaction works | Every button, link, toggle, form and keyboard path does what it says. Every result band can be reached; one score per band and every tie case are checked by hand. A first visit, a **return visit (reopening the link)** and a **retake** each behave sensibly and resend what they should. Every outbound link, including booking links, opens the page it claims and matches `gps-ai-contact-and-cta-standards`. A copyable prompt works when pasted into a fresh chat | Serve the page locally and drive it with Playwright (Chromium is pre-installed; never run `playwright install`). Script answer sets for each band and for all-equal answers. Reload, reopen and retake. For a published page, repeat the link check on the live URL after publishing. Run any copyable prompt once in a fresh chat and read what it produces | The reviewer |
| B3 | Capture honesty | No screen claims something happened that the code cannot back. Mailchimp code follows the builder skill's rules, including its tag pattern. Consent wording says what the visitor will receive. Anything needing the live site is listed as "test after deploy" | Read `subscribe.js` against `references/mailchimp-api.md`; run the function against a stand-in Mailchimp, including missing fields; confirm what the visitor sees on success and failure | `netlify-diagnostic-app-builder`; consent wording to `legislative-compliance-checker` |
| B4 | Screen sizes and print | No overflow, overlap or cut-off text at 1280, 768 and 375 px. Printable reports pass a print preview with page numbers from `counter(page)` only | Screenshots at each width; print to PDF and look at every page | The reviewer |
| B5 | Accessibility | Keyboard-only use with visible focus; every control and rating group labelled; contrast meets WCAG 2.2 AA; page language set; live regions only where content changes | Tab through the flow; check each text colour against its background; read the markup | `design-skills:accessibility-audit` |
| B6 | Questions and copy | Questions pass the builder's Step 2 rules (positive statements, no yes-or-no framing, the midpoint test). Result text matches the score that produced it. No text could sit unchanged in another app. No placeholder text | Read every question and result text | `netlify-diagnostic-app-builder` Step 2 |
| B7 | Tracking and security | GA4 and Clarity present with a matching Content Security Policy; no keys or audience IDs in the files; the zip holds an explicit file list and nothing else | Validator output, `netlify.toml`, the zip listing | `netlify-diagnostic-app-builder`, `gps-ai-html-design-system` |

## 3. Not testable from the cloud workspace

Not testable from the cloud workspace: deploys, live Mailchimp tagging, Journey emails, real analytics hits. List them under "not tested" with the matching section of the builder's `references/test-protocol.md`.
