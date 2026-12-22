# Stored data, the practice copy and removing participant data

Read when a request touches progress, points, posts or other stored data, the practice copy's data, or removing participants' data after a programme.

## Where data lives

- **Netlify Blobs**, Sydney region, strong consistency. Every store is named `<id>-<name>` (cut to 64 characters), so each hub `id` has its own data. Keep `id` short (under 30 characters).
- **What is stored**: each participant's progress (ticks, milestones, pilot runs), group, posts and replies, "This helped me", certificate numbers and names, recordings added by the facilitator.
- **Netlify Identity** holds the accounts (names, emails, roles).
- Nothing personal is in the repository or `programme.json`.

## The practice copy

- Any copy other than live uses stores named `<id>-practice-...`, so ticks and posts there never touch live data.
- It opens the board, discussion and pilot log from `practice.opensFrom`, so features can be tried early.
- It **shares sign-ins** with the live hub (Identity is one per project), and invitation and password links always land on the live address: create users only with `+test` addresses, through the live hub, and delete them the same day (`gps-ai-website-testing` clean-up).
- `?today=YYYY-MM-DD&at=HH:MM` shows the hub as on that date: admins on the live hub (page only); on the practice copy, admins and `+test` accounts, and the server follows the date too. `?today=off` returns to today. The Admin page has a "Preview another date" box.

## Reporting

Report counts and percentages (how many started, ticked, earned a certificate), never names, emails or posts, in chats, files and project docs. Exclude `+test`, `+practice` and `+livetest` accounts from every count.

## Removing participant data (when the programme says it is due)

`gps-ai-learning-sprint-site` decides when (the date agreed with Andrew and stated in the privacy page); this skill does the work, with Andrew's explicit yes at each step.
1. **Agree the scope with Andrew**: accounts only, or accounts and stored progress and posts; whether graduates keep access (the founding sprint decided graduates keep their own account and work).
2. **Export first if Andrew wants a record**: Admin page, Participants, **Download as a spreadsheet (CSV)**, saved by Andrew to his own folder; never into a Claude chat or project doc.
3. **Accounts**: Andrew, in **Identity**, opens each user and deletes them (Claude reads out the next one; never test or admin accounts unless agreed). Their stored records are then unreachable.
4. **Stored data**: Netlify, the hub project, **Blobs**: Andrew removes the entries in the stores named `<id>-...` (practice stores `<id>-practice-...` first). If Netlify's screen does not offer removal at the time, say so plainly: with the accounts deleted the records can no longer be reached by anyone through the hub, and Andrew decides whether to ask Netlify support to remove the stores.
5. Record what was removed and when (counts only) on the project page.
