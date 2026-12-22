# Sweep and drafts

All dates are worked out in Perth time (UTC plus 8 hours). A run at 7:00 am Monday in Perth is still Sunday in UTC, so take the date from Perth time, not the server clock.

## The four lists

Work from the raw dates, as 2026-10-12. Exclude any task whose title starts with `Follow-up sweep`.

1. **Stale waits.** Status is Waiting and Waiting since is 7 days or more ago, for any task, with or without a project. Waiting tasks with no Waiting since date also go here, marked "date missing".
2. **Overdue.** Status is not Done and Due Date is before today, only for tasks linked to a Register row in Streams 01 to 03. Tasks about building, skills or admin are not this skill's business. A task named `proposal follow-up Day N` that is overdue appears here too, marked as a proposal touch.
3. **No next step.** Register rows in Stream 02 Prospects, Status Active and Pipeline stage 1 to 3, with no open task linked. A prospect whose only open task is a stale wait is not on this list; it is already on list 1.
4. **Events to close out.** Register rows in Stream 03 Events-Speaking, Status Active, with a Next key date in the last 14 days and no task for that project created after that date. The follow-up wording belongs to `gps-ai-workshop-developer`.

## Last contact and replies (Gmail, if connected)

For each flagged item with a known name or organisation, find the most recent thread with that exact person and record the date. If the newest message is from them and later than Waiting since, mark "reply received", leave it out of the nudges and list it for Andrew to close. Never copy or summarise email content into Notion.

## Choosing and addressing nudges

Take up to five stale waits with no reply, longest wait first. Use an email address only if it is in the Register row's Notes or on the most recent Gmail thread with that exact person; never infer one from a name. If there is none, list the person under "no address" and do not draft. Before drafting, list existing drafts and skip anyone who already has a draft with a similar subject.

## Summary task

One task per run in the Master Task Database:

- Task Name: `Follow-up sweep YYYY-MM-DD: N stale, N overdue, N no next step, N to close out`
- Priority Medium if anything is stale or a proposal touch is overdue, otherwise Low
- Bucket ⏭️ Next, Status Not Started, Category Admin, Source Claude chat, Time Estimate 15, Due Date the run date, no Project
- Notes: the four lists, each line `Name (Organisation) - what - days waiting - last contact date`, then "reply received" items, then the number of drafts waiting and any "no address" names
- If an earlier summary task is still Not Started (match the title prefix, Category Admin), update the newest one with this run's title and notes instead of adding another. Leave older ones alone and mention them.

### What Andrew sees on a Monday (shape only)

A single task near the top of his Next list, for example "Follow-up sweep 2026-10-19: 3 stale, 1 overdue, 2 no next step, 0 to close out", with four short lines of names and days waiting, and "2 drafts waiting in Gmail" at the bottom. He reads it with his coffee, opens the drafts and sends the ones he likes.

## Nudge shape (Mode 4 and the sweep)

A nudge is short, specific and easy to answer.

1. One line that names the conversation and the date it happened.
2. One line on what is outstanding, in the other person's terms.
3. One easy next step with a date or a choice of two, never "just checking in".
4. Sign off with "Andrew" only. Do not paste a signature block or the phone number; Gmail adds his own signature. Add the booking link from `gps-ai-contact-and-cta-standards` only when a meeting is the next step.

Keep it under 120 words. Use only facts Andrew gave or Notion and Gmail show. Subject line: the topic, plain and specific.

## Scheduling the Monday sweep

When Andrew asks to set it up, create a scheduled task for Monday at 7:00 am Perth time (a cron schedule written with the Australia/Perth time zone) using the session's scheduling tool. The prompt must stand alone, because each run starts fresh: "Run the Monday follow-up sweep for Andrew Cooke using the gps-ai-engagement-tracker skill, Mode 2. Nobody is watching: do not ask questions, never send email, never mark tasks Done, and if any action needs an approval, skip it and list it in the summary task. Work out dates in Perth time. Finish with a short summary." After creating it, tell Andrew in one sentence what the run does, and whether the tool says its runs will ask for approval.
