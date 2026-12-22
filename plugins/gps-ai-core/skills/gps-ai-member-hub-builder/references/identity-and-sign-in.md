# Sign-in: Netlify Identity, invitations, the admin role and email templates

Read when switching on sign-in for a new hub, inviting people, making someone an admin, changing the invitation emails, or when someone cannot sign in or keeps being signed out.

## How it works

- Hubs use **Netlify Identity, invite only**: nobody can sign up; Andrew invites each person by email. It was chosen over Supabase because Supabase's built-in email sends only a few messages an hour.
- The invitation and password emails use the hub's own templates (`/email-templates/invitation.html`, `/email-templates/recovery.html`), built from `programme.json`; their links use `{{ .SiteURL }}/#invite_token={{ .Token }}`.
- Fixes already in the template: `acceptInvite()` sets no sign-in cookie, so the hub signs in straight after; tokens last an hour and cookies were session-only, so the hub refreshes before loading, retries once on a refused request, and keeps the cookies 30 days.
- **Invitation and password links always land on the live address**, so test accounts are always made through the live hub; the practice copy shares the same sign-in.
- **Real emails use the live copy's templates.** When a change to the emails is still on the practice copy only, view the new design at `https://preview--<hub>.netlify.app/email-templates/invitation.html` (and `recovery.html`); real invitations show it only once it is live.
- **Identity's Audit log** (Netlify, the hub project, Identity, Audit log tab; check the docs first, as for any path) shows who signed in, who asked for a reset and when. Use it to tell a used-up link from a request Netlify refused.

## Switching on sign-in and inviting people (Andrew's clicks)

Follow the template's current README, steps 4 and 5 (enable Identity, invite only, the two email template paths, inviting, the admin role). It names the docs.netlify.com pages it was checked against; check them first (SKILL.md, "Before any change"). Points to keep in mind:
1. Andrew should see both email templates listed with their paths once they are set.
2. For each email subject, paste the filled-in wording that `npm run deploy` printed (Claude gives it to him); never the raw `emails` text from `programme.json`, which still holds `{{name}}`-style placeholders.
3. Addresses go one per line. Claude never handles the participant list; Andrew pastes it from his own records. Before a cohort's invitations, after enrolment closes, run `gps-ai-website-testing` Workflow 4's once-per-cohort email check (Claude reads one address at a time with `find` and reports counts only; it never copies, lists or keeps the addresses). Invite everyone who enrolled even so: the invitation comes from Netlify, not Mailchimp, so it reaches people who are unsubscribed or archived there. The check finds who will miss the Journey emails around it, and Andrew sends them the joining details himself. Anyone marked cleaned (their address bounced) may not get the invitation either: Andrew checks the address with them first.
4. Andrew's own account gets the `admin` role, which can be added before he accepts. Only admins see the Admin page and can preview dates on the live hub.
5. Test first with one `+test` address in a private window: the invitation arrives, the link sets a password, the hub opens signed in with no Admin link (`gps-ai-website-testing`, hub script).

## Removing one person

When someone leaves (for example after a refund): with Andrew's yes, he opens the user in **Identity** and deletes them. Their stored records stay but can no longer be reached. Counts in reports exclude them from then on.

## When someone cannot sign in

Work down the list; stop at the first that fits.
1. **Invitation not received**: check spam; in **Identity**, the user shows "Invited"; resend from the user's menu.
2. **Invitation or reset link expired, used, or never arrived**: in **Identity**, open the user and choose **Send password recovery email** (the wording may differ slightly; ask Andrew for a screenshot if it is not there). A reset link works once, in the browser the person uses for the hub. Netlify may quietly refuse repeat email requests for a while, so if nothing arrives the hub tells people to wait 15 minutes before asking again; the Audit log shows whether a request was recorded.
3. **Keeps being signed out**: ask them to update the browser and allow cookies for the hub address; private windows forget sign-ins when closed; a sign-in belongs to one address, so someone who opens both the `.netlify.app` address and a custom address must sign in on each. The 30-day cookie fix is in the template (not in the founding hub, which was built before it). Some browsers, Safari in particular, may shorten cookies a page saves for itself, so Apple users may need to sign in more often: if this is the pattern, log it in the template's HARVEST. If three or more people report it, claim the hub and check the practice copy's browser console and the Netlify function logs (Netlify, the project, **Logs**, **Functions**) for refused requests; report counts, not names.
4. **Signed in but sees nothing or old content**: open the hub in a fresh private window (Ctrl + Shift + R may still show the old page for up to an hour after a publish).
5. **Admin page missing for Andrew**: the `admin` role is not on his user.
6. **Sees "access has ended" or "no access" on the very first sign-in, while admins look fine**: the hub is deciding access from dates the sign-in does not carry. Fix as in SKILL.md rule 9 (fetch the dates with `admin.getUser(id)`, keep access closed if that fails). Template v2.0 decides access from the calendar only, so this matters for any hub that gives each person their own access period (ADM attendee hub, 9 Nov 2026).

Never ask a participant for their password, and never sign in as them. Give Andrew a short, nameless note he can paste to the participant.
