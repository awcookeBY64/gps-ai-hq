# Reference 09 - Working in Mailchimp's screens

Read before any session in the Mailchimp screens, whether Andrew is clicking or Claude is working in Chrome. Gathered from the AI Rollout Sprint (handovers of 25 Oct and 9 Nov 2026) and the Stage 4 rehearsal (November 2026). Mailchimp moves its screens: if a step no longer matches, ask Andrew for a screenshot and work from what he sees.

## Finding and reading

1. **The connector cannot read Journeys or contacts.** Check a Journey's state in Chrome: **Automations**, **Automation flows**, search by name, read the badge (Active, Paused, Draft) and the date beside it.
2. **Counts lag 2 to 3 minutes** (Journey started counts, tag counts). Wait before deciding a test failed.
3. **Never read a page that lists real people as text** (the contacts list, a tag's contacts): it pulls the names and addresses of real people into the chat. Search for the one test address instead (Chrome `find`), or ask Andrew to read it out. A contact's profile address may show as `contact_id=REDACTED`; go back in history or search the list.

## Copying and editing

1. **Copy an email** from the **Campaigns** list: search its name, then the **Replicate** icon in its row. After a replicate, set the audience (**To**) and press that section's own **Save**; clicking away does not save it.
2. **A paused Journey's start step** (its trigger) opens only after hiding the left panel: **Minimize side panel**.
3. **The new email editor** uses text blocks that only accept pasted text once the selection has registered: select, pause, then paste. Delete old text with a real Delete key press.
4. **Classic email editor**: body text is in each Text block's Code tab. Pick dates with the calendar icon rather than typing, and times from the list after "Send at a specific time".
5. **After every Schedule**, close the "Resend to non-openers" pop-up with the X; never schedule a resend. Mailchimp will not send a test of a scheduled campaign: pause and edit the campaign (not a Journey), send the test, then schedule again.

## Chrome itself

A background tab can freeze (screenshots time out, clicks do nothing). Open a fresh tab rather than retrying, and ask for the tab list again, as tab ids can change. The same tips in full are in `gps-ai-website-testing` `references/tools-and-tips.md`.
