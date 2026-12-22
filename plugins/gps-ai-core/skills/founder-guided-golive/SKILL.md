---
name: "founder-guided-golive"
description: "Walks a non-technical founder through putting a web app change live, one plain-English step at a time: database SQL, the Netlify zip or folder upload, environment variables, secrets and a live test, with Claude checking Netlify itself where the connector allows. For the AI Workforce Planner, other Supabase apps and stand-alone diagnostics, capture pages and worksheets. Use when Andrew says \"put the AWP change live\", \"run this SQL in Supabase\", \"add the env variable to the planner\", \"walk me through uploading the diagnostic\" or \"test the app live\". For the AWP, use it with awp-netlify-supabase-deploy, which holds its go-live checks. Not for GPS-AI sites or their member hubs (gps-ai-website-publish-and-verify, gps-ai-website-integrations), building the deploy zip or designing an app's test protocol (netlify-diagnostic-app-builder, awp-netlify-supabase-deploy) or planning a build (gps-ai-app-prd-builder)."
---

# Guiding a non-technical founder through go-live

Use this whenever a change built in a Claude session has to be put live by the owner's own hands: SQL pasted into the Supabase SQL editor, a zip or folder dragged onto Netlify, an environment variable added, or a test done in their browser. It applies to any app on this kind of stack, not just one project, except GPS-AI sites (below). Claude cannot change the owner's database or publish their site from here, so the go-live is a guided conversation, and most of the risk is in how that conversation is run.

## Who hands you what

This skill owns how the go-live conversation is run. The things to put live come from the skill that built them:

| App | Zip, SQL and live test come from |
|---|---|
| Netlify + Mailchimp pages and diagnostics | `netlify-diagnostic-app-builder` (its test protocol) |
| AI Workforce Planner | `awp-netlify-supabase-deploy` (zip recipe, go-live checks, known problems) |
| Any app with a PRD | The PRD's definition of done (`gps-ai-app-prd-builder`) |
| Invitation-only access | `supabase-netlify-invite-access` (its go-live checks) |
| Stand-alone pages (thank-you pages, worksheets) | `gps-ai-prototype-builder` |

**Not GPS-AI sites.** A GPS-AI site (any named learning sprint, event, webinar or offer site, or its member hub, built from the GPS-AI templates) publishes from GitHub, with any drag-and-drop fallback run by that site's own skill, not this one. Its publishing, live check and rollback belong to `gps-ai-website-publish-and-verify`; its keys, environment variables and tools (Stripe, Mailchimp, Zoom) to `gps-ai-website-integrations`. Use those skills instead.

## The rules of the conversation

1. **One step per message.** Each step says exactly where to go, what to click (using the button's own words, in bold), and **what they should see** when it works. End with one clear ask: "Tell me what it says."
2. **Say what happens if it looks different.** Name the likely alternative ("If a warning box pops up, click **Run this query**") so an expected surprise doesn't stop them.
3. **Read their screenshots literally, and answer what they show.** "Success. No rows returned." is a success for an update or a check with nothing to report. A missing entry in a list means it was never created. A field that has gone from a heading usually means the fix worked. Say plainly what the screenshot proves before giving the next step.
4. **Keep the step they're on visible.** If an automated message or an aside interrupts, answer it in one line and repeat the current step's name.
5. **Own mistakes in one sentence**, then fix them. "That's a gap in my build, not something you did" is enough.

## Checking Netlify yourself

When the Netlify connector is available, the owner still does the deploy and any dashboard change; Claude reads Netlify to check the result, which saves screenshots and guesswork:
- **Before a step:** confirm the right site, which version is live, and whether an environment variable already exists (`Netlify:netlify-project-services-reader`, or the equivalent read tool).
- **After a deploy:** confirm it finished and is the published version, and read the deploy's error if it failed (`Netlify:netlify-deploy-services-reader`, or the equivalent read tool).
- Never publish a deploy or change a setting through the connector. If the connector is not available, ask for a screenshot instead.

If no Supabase connector is available, SQL results come from the owner's screenshot.

## Before the first step

1. **Test every SQL change on a scratch database first.** Wrap it in one transaction, make it safe to run twice, and put a read-only check query in a comment at the foot. Seed awkward existing data (duplicates, legacy rows) to prove it copes.
2. **Put anything longer than a few lines in a file** in the project folder (e.g. `supabase_migrations/`). The owner opens it in Notepad, presses **Ctrl+A** then **Ctrl+C**, and pastes it into the editor, instead of copying it out of chat, which invites partial pastes. Short one-liners can go in chat in a code block.
3. **Decide the order and say it:** SQL first or upload first, and whether there's a window in between where something won't work. If there is, tell them to do the two back to back.
4. **Check the owner can use what you're shipping.** For anything behind a login or a membership, confirm their own account has access *before* they deploy. The founder is otherwise the first person locked out.
5. **Hand the deploy file over twice:** saved into their project folder, and attached to the chat if they ask ("reshare the file here").

## Secrets

- **Never print a secret in chat or ask the owner to paste one there.** When the session is linked to their computer, generate it with the device shell straight into their secrets folder (`python3 -c "import secrets;print(secrets.token_urlsafe(32))" > file`), refusing to overwrite an existing file. They open the file, copy it, and paste it where it's needed. If the computer is not linked, ask them to open the Claude desktop app on that computer; if that isn't possible, they create a long random value with their password manager's generator and paste it straight into Netlify and their secrets file. Never generate it in chat.
- **Before telling them to "find" an environment variable, check it exists**, through the connector or with a screenshot of the environment variables list. A variable the code expects may never have been created.
- **Adding a variable in Netlify:** Site configuration > Environment variables > **Add a variable** > **Add a single variable**, key typed exactly, value pasted, "Contains secret values" ticked. Then **redeploy** (drag the same zip again): a new or changed variable only reaches the functions after a deploy.

## The live test

- **Give the owner one test they can do themselves** that proves the change works end to end, rather than declaring it done from code.
- **For sign-in and invitation features, use a plus-address** (`name+test@theirdomain`, which lands in their normal inbox) in a **private browser window** (Ctrl+Shift+N in Chrome or Edge, Ctrl+Shift+P in Firefox). They should **right-click the sign-in link, choose Copy link address, and paste it into the private window**, because clicking it opens their already-signed-in window and spoils the test.
- **Check the result somewhere independent** (an admin page, a query, or the Netlify connector) rather than asking "did it work?". For example: "Refresh the admin page: is the test email under People with access?" If they're unsure whether they did a step properly, give them this check first, then the redo steps, so they don't repeat work that already succeeded.

## Closing out

When the live test passes, record it as deployed and confirmed in the project's status doc: what was run, what was uploaded, and what the live test showed. Name the files that are now current and any loose end the owner still has (e.g. "email your first customer the app's address"). Keep the closing message short: what's live, what's left, and the one next thing.

## Skill record
- Version: 2.1 (5 November 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > founder-guided-golive
- Recent changes (last 3):
  - 2.1 (5 Nov 2026): triggers name the AI Workforce Planner, Supabase apps and stand-alone diagnostics and pages; not for GPS-AI sites (gps-ai-website-publish-and-verify, gps-ai-website-integrations); generic triggers ("put it live", "deploy this", "walk me through the upload", "add the env variable") removed or narrowed so they reach the website skills
  - 2.0 (11 Oct 2026): triggers and not-for lines; "Who hands you what" table of callers; Claude checks Netlify through the connector (read only, owner still deploys); secrets fallbacks when the computer is not linked
  - 1.1 (11 Oct 2026): AWP go-live checks pointed to awp-netlify-supabase-deploy (Batch 15 companion edit)