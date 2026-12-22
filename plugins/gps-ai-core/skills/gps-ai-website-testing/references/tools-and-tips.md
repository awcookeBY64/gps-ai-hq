# Tool tips for rehearsals and checks

Read before driving Netlify, Mailchimp, Stripe or Claude in Chrome during a test. Learned in the Stage 4 rehearsal (5 to 8 Nov 2026). Netlify and Mailchimp move their menus: where a step names a screen, check the current docs first (Andrew's standing rule) and ask Andrew for a screenshot if the screen differs; never guess a path.

## Contents
1. Netlify
2. Mailchimp
3. Stripe
4. Claude in Chrome

## 1. Netlify

1. **Reading a fresh copy of a page.** WebFetch keeps its own copy of an address for about 15 minutes and ignores a `?check=` query, so it can show the old version. Read `/version.txt` (and any page) at the deploy's own address, `https://<deploy id>--<site>.netlify.app`. Finding the deploy id: for live, `get-project` gives the current deploy; for a practice copy, read it from the Deploys page (Claude in Chrome: `find` "Go to deploy details"; or Andrew reads it out), or from the request logs (observability `get-topk` with `urls_with_query`, about 95 seconds after the push) when an address there carries it. Then confirm it with `get-deploy-for-site` (it also shows `functions_region`). Never guess an id. `gps-ai-website-publish-and-verify` uses the same method (Workflow 3, check 1).
2. **WebFetch to netlify.app** may need an approval that can go unanswered. If it does, ask Andrew to open `/version.txt?check=1` in his own browser (a browser does respect the query). The workspace shell cannot reach `*.netlify.app` at all: do not try curl.
3. **Practice-copy function logs.** The function log opens on the live site: choose branch **preview** and a time range such as **Last hour**. For calls and times, observability `get-request-logs` filtered on `Method = POST`. The Netlify tool returns no log lines, so whether a tag was written is checked in Mailchimp itself.
4. **Netlify Forms.** `get-forms-for-project` gives counts and field names only. To read every field of an entry (including `followup`), open the form in the Netlify dashboard and choose **Expand all**.
5. **Breaking one setting on the practice copy only.** Edit the variable in Netlify's own screen (the Netlify tool cannot target one branch safely and can overwrite the live value): "Different value for each deploy context", then "Add a branch value", branch `preview`. For a secret variable: type the branch name in lowercase, and remove a branch value in its own save (a remove and an add in one save fails with "Error deleting EnvVar").
6. **A changed setting needs a rebuild** before it works: an empty commit to `preview` (`git commit --allow-empty`), or Deploys, the newest preview deploy, Options, **Retry with latest branch commit**. Confirm the new deploy as in tip 1.

## 2. Mailchimp

1. **The connector cannot read Journeys or contacts.** Use Claude in Chrome with Andrew for both. Search for a contact by typing the test address in the top search box and pressing Return. Profile addresses come through as `contact_id=REDACTED`, so go back in history or search again rather than copying the address.
2. **Never read a whole contacts page.** `get_page_text` on the contacts list returns real people's names and addresses: use `find` with the test address instead.
3. **Making a Non-subscribed or Unsubscribed test contact.** The single "Add contact" form needs the permission tick, so use Import, Paste your contacts, status Non-Subscribed or Unsubscribed (no groups, no tags).
4. **An imported "Unsubscribed" is not a real unsubscribe.** Mailchimp lets the site re-subscribe it. For a real self-unsubscribe: register the test address, wait for the first Mailchimp email (a GPS-AI welcome email arrives within a few minutes), Andrew clicks Unsubscribe in it, then archive the contact.
5. **Test contacts receive GPS-AI's general welcome emails** (an immediate one and the 2-hour "Welcome new contacts" email), as well as any site Journey. Archive them the same day.
6. **Journey counts lag** 2 to 3 minutes; wait before deciding a Journey did not start.

## 3. Stripe

1. Only ever enter the test card on a page showing the Sandbox or Test mode label.
2. Untick "Save my information with Link" in every test, so no Link record is made.
3. Checkout may show Apple Pay and Link as well as the card form: both are card payments (Andrew's decision, 6 Nov 2026).
4. Test-mode customers can stay; live-mode test customers are deleted by Andrew the same day (SKILL.md, Workflow 3).

## 4. Claude in Chrome

1. **Switch off LastPass** during a rehearsal: its injected frame blocks the extension on pages with name and email boxes.
2. **Background tabs freeze** (screenshots time out, clicks do nothing, a 0 x 0 viewport). Keep the working tab in front; if it still freezes, open a fresh tab with `tabs_create_mcp`.
3. **Tab ids and even the tab group can change** after a freeze or a restart: call `tabs_context_mcp` again. If two browsers are connected, use the one holding Claude's tab group.
4. **Typing into an empty box:** triple-click, then type (`ctrl+a` typed a stray "a").
5. `find` and `get_page_text` are more reliable than screenshots when a tab is struggling, but never use `get_page_text` on a page that lists real people (Mailchimp contacts, Netlify Forms entries with Expand all, Stripe customers): use `find` with the test address.
