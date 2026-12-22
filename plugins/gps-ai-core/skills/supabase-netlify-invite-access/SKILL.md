---
name: "supabase-netlify-invite-access"
description: "Adds invitation-only access to a Netlify Functions + Supabase app: a guest list, automatic acceptance on first sign-in, a shared-secret admin page, the tests, and the invite-specific go-live checks. Use when Andrew wants an app to be invite-only, a pilot or beta list, \"only people I invite can get in\", or to control who can sign in. Not for planning the wider build (gps-ai-app-prd-builder), other AWP endpoints (awp-app-endpoints), the AWP's general go-live checks (awp-netlify-supabase-deploy), walking Andrew through his hands-on steps (founder-guided-golive) or a GPS-AI member hub's Netlify Identity sign-in, meaning the hub of any named learning sprint, event, webinar or offer site (gps-ai-member-hub-builder)."
---

# Invitation-only access for a Netlify + Supabase app

Use this when an app built on Netlify Functions and Supabase Auth (magic-link sign-in) needs to control who gets in - typically a pilot or paid beta where anyone can sign in, but only invited people should be able to use the product. It was first built for the AI Workforce Planner on 25 September 2026 (`access-admin.mts`, `lib/membership.mts`, `admin-access.html`, migration `0010_invitations.sql`; check the current repo, as names may have moved) and is the pattern to reuse for any GPS-AI app with the same stack.

A GPS-AI member hub (a learning sprint's participant hub or an offer's members' area, built from the GPS-AI template) is different: it uses Netlify Identity invitations, not Supabase, so its sign-in belongs to `gps-ai-member-hub-builder`.

**Analogy for explaining it to a non-technical owner:** the sign-in link is the front door, `members` is the staff list, and `invitations` is the guest list at reception. The first time a guest walks in, reception checks the list and adds them to the staff list.

## Before building

1. **Decide invitation vs open sign-up with the owner.** Invitation keeps a paid product closed until billing exists. Open sign-up only makes sense once payments and plan limits are in place.
2. **Plan it first, and get an explicit yes before touching code:** through the project's PRD build stage (`gps-ai-app-prd-builder`) where there is a PRD, or its build brief (for the AWP, `awp-build-brief`).
3. **Check the existing tenancy model:** is there an `organisations` > `workspaces` > `members(user_id, organisation_id, workspace_id, role)` shape? This pattern assumes it. If members can belong to several workspaces, decide how the app picks one (the AWP pilot uses "one workspace per person" and refuses a second invitation).

## The design (what to build)

1. **`invitations` table:** email (stored lower-case, with a check constraint), organisation, workspace, role (restricted to the roles an invite may grant), invited, accepted and revoked timestamps, and `accepted_user_id`. Add a partial unique index for one open invitation per email per workspace. Turn Row Level Security on with **no policies**, so only the server connection can read it. The migration should be additive, run in one transaction, and be safe to re-run.
2. **Accept on first request, in the shared membership lookup** that every workspace-scoped endpoint already calls. Do it there rather than in a separate "accept" endpoint, so it works whichever screen the person hits first. The rules:
   - only when the person has **no** membership yet;
   - only against a **confirmed** email (Supabase's `/auth/v1/user` returns `email_confirmed_at`; carry it through as `emailConfirmed`);
   - match on `lower(btrim(email))`;
   - `select ... for update` the open invitations, insert `members` rows with `on conflict do nothing`, and mark them accepted, all in one transaction.
3. **Gate every data endpoint on membership, reads included, and show a friendly uninvited state.** Search and report endpoints that only checked "signed in" become a back door once access is invitation-only. The uninvited answer is a 403 with a stable error code (e.g. `not_provisioned`) and a human message naming who to contact. In the front end, show one card ("You're not on the pilot list yet", with the contact email as plain text, never a mailto link), the search hidden, and no error styling. Separately, any list that fails to load should show the reason and a **Try again** button, never an endless "Loading...".
4. **Admin endpoint gated by a shared-secret header** (constant-time compare against an env var), reusing an existing admin secret if the app has one. Actions:
   - list everything;
   - add a customer (organisation plus one workspace);
   - invite;
   - withdraw;
   - change a member's access level;
   - remove a member;
   - rename a customer (organisation and workspace together) or delete one.

   Guards:
   - The **last owner** of a workspace can't be removed or demoted.
   - An email that already has access can't be re-invited, and the message says where they are.
   - **Delete customer** only works when nobody has access and nothing is saved. It takes open invitations with it. The founder's own organisation is never deletable. A foreign-key error (history such as feedback) returns a plain "rename it instead" message, not a 500.
5. **Admin page:** a single internal HTML page with a token entry box (kept in `localStorage` on that device, with a "Forget token" button), plus:
   - an "Invite someone" form at the top, which after success shows the next step: "email them the app's address; they sign in with this email";
   - a customer list, with each customer showing "People with access" and "Waiting to sign in for the first time";
   - "Add a customer" at the bottom, which pre-selects the new customer in the invite form.

   Every remove, withdraw or delete asks for confirmation inline on the page (never `confirm()`). Label the workspace-name field clearly as optional, and don't put an email-shaped placeholder anywhere near it: the first real use put an email address in the workspace-name box.

## Tests to write (against a local scratch Postgres)

- The admin endpoint rejects a missing or wrong token.
- Adding a customer works; a blank name is refused.
- An uninvited sign-in is refused by every gated endpoint.
- Invitations: tidy lower-case storage; a duplicate open invite is refused; a bad email or role is refused.
- Claiming:
  - an unconfirmed email can't claim;
  - a different email can't claim;
  - the first sign-in (with different capitals) becomes a member at the invited level and marks the invitation accepted;
  - repeat requests create no second membership;
  - a withdrawn invite can't be claimed.
- Last-owner demote and remove are refused; removing works once a second owner exists.
- Rename, and a blank rename refused.
- Delete: refused when in use, refused for the founder's organisation, allowed for an unused customer (with its invite gone), and a second delete returns 404.
- Existing test users now need a membership row in their fixtures. Update those tests deliberately, and add an "uninvited is refused" check.

## Go-live checks specific to invitations

Walk the owner through these with `founder-guided-golive`, which owns the one-step-at-a-time method, secrets handling and the plus-address live test. The invite-specific points:

1. **Provision the founder first.** Make sure their own sign-in has a `members` row (owner of the founder's organisation) *before* deploying anything membership-gated. Otherwise the founder is the first person locked out.
2. **Run the migration, then deploy the zip.** Say whether there's a gap between the two.
3. **Create the admin secret** on the owner's computer (founder-guided-golive's Secrets section), add it as a secret environment variable in Netlify, then redeploy.
4. **Live test:** invite a plus-address from the admin page, sign in with it in a private window, and confirm on the admin page that the address moved from "Waiting" to "People with access".
5. **Then invite the first real customer.** Remind the owner the app doesn't send invitation emails: they email the app's address themselves.

## Deliberately left for later

Customer owners inviting their own colleagues, seat limits, automated invitation emails, multiple workspaces per person, and open sign-up. These all belong with billing and plan levels. The table design above supports them without changes.

## Skill record
- Version: 2.1 (5 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 when adapting the pattern to a different tenancy model
- Reviewed with: skill-optimiser v1.2 (website skills set, Stage 3)
- Full history: Notion > Skills Register > supabase-netlify-invite-access
- Recent changes (last 3):
  - 2.1 (5 Nov 2026): not for a GPS-AI member hub's Netlify Identity sign-in (gps-ai-member-hub-builder)
  - 2.0 (11 Oct 2026): triggers and not-for lines; planning through a PRD build stage or build brief; go-live trimmed to the invite-specific checks, with the method, secrets and plus-address test left to founder-guided-golive
  - 1.1 (11 Oct 2026): AWP not-for line (Batch 15 companion edit)