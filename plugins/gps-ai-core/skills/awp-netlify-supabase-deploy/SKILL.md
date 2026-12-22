---
name: "awp-netlify-supabase-deploy"
description: "Builds the AI Workforce Planner's Netlify deploy zip and is the single home for AWP go-live checks (membership, migration and deploy order, env vars, SQL files, live test) and known production problems (Auth URLs, email limit and SMTP, Session Pooler, secret env vars, admin token). Use when Andrew says \"deploy the planner\", \"put the planner live\", \"make the deploy zip\", \"the planner's sign-in link goes to localhost\", \"match failed in production\" or \"the planner's sign-in email didn't arrive\". Walk him through with founder-guided-golive. Not for invitation access on other apps (supabase-netlify-invite-access), Mailchimp capture apps (netlify-diagnostic-app-builder), writing endpoints (awp-app-endpoints), loading reference data (awp-supabase-upload-pack), or GPS-AI sites (learning sprint, event, webinar or offer sites) and their member hubs (publishing: gps-ai-website-publish-and-verify; hub sign-in: gps-ai-member-hub-builder)."
---

# AWP production deploy (Netlify + Supabase)

The AI Workforce Planner deploys by dragging a zip onto Netlify's Deploys page: no CI, no `netlify deploy` CLI, no build command. Claude builds the zip; Andrew does the click. This skill is the single home for AWP go-live checks and for production problems already hit once each, so check it before guessing at a new failure. How to talk Andrew through any go-live (one step per message, exact button words, what he should see, reading his screenshots) belongs to founder-guided-golive; use the two together.

## Building the deploy zip

From the root of the restored repo, zip the source only:

```
zip -qr <name>.zip public netlify/functions netlify/lib netlify.toml package.json package-lock.json
```

This is the pattern that has shipped and run every time since 24 September 2026: Netlify installs `pg` from `package.json` itself, so no `node_modules` is needed. Zipping only `functions` and `lib` keeps `netlify/tests/` out.

Before handing it over, bundle every function with esbuild as Netlify will (`--bundle --platform=node --format=esm --external:pg`; awp-app-endpoints has the full command and the pg/esbuild reason) and confirm each produces output with no errors. It takes seconds and has caught real bugs before shipping.

Name each zip with a date and a short label (for example `ai-workforce-planner-deploy_2026-09-06_headerfix.zip`), and when more than one goes out in a session, say which supersedes which. Deliver it to `04_build` by awp-repo-restore's delivery rule: SendUserFile alone never reaches `04_build`.

Fallback if a deploy ever fails on a missing `pg`: add a production-only `node_modules`. Write a minimal `package.json` holding only the real runtime dependencies (currently just `pg`, matching `external_node_modules = ["pg"]` in `netlify.toml`), run `npm install --omit=dev` in a scratch folder, and zip that folder's contents (not the folder) with the source above. Do not copy the repo's own `node_modules` (it carries devDependencies such as esbuild) or run a plain `npm install` (it pulls in `@netlify/functions`, which the functions import only as `import type { Config }`, erased at build, so it is not needed at runtime).

## Go-live checks

Run these before Andrew starts, then walk him through with founder-guided-golive.

1. **Membership.** For any endpoint gated on membership, confirm Andrew's own live account has a `members` row before he deploys (problem 9 has the reason and the fix). The App frame go-live failed with "Your account isn't yet set up" because his account had none.
2. **Order.** Say whether the migration or the deploy comes first and whether anything breaks in between. If the old code depends on something the migration removes, tell him to do the two back to back.
3. **Environment variables.** Before referring to a variable, ask for a screenshot of Netlify's list to confirm it exists: `SCORING_ADMIN_TOKEN` was referenced by code for weeks but had never been created. Any change needs a redeploy (problem 8). New secrets are generated on his computer, never shown in chat (awp-repo-restore working rules).
4. **SQL files.** Put SQL longer than a few lines in a file in `04_build\supabase_migrations\` with its read-only check query in a comment at the foot, so he opens it in Notepad and copies it rather than copying from chat. Test it first on the scratch database (awp-repo-restore's verification kit), wrap it in one transaction, and make it safe to run twice. Loading the reference-data pack itself (CSV imports, `90_verify.sql`) follows awp-supabase-upload-pack.
5. **What changed.** Name exactly which files changed in `04_build` and `supabase_migrations`, and which zip and bundle are now current.
6. **Live test.** After the deploy, give him one test he can do himself. For sign-in or invitations, use a plus-address (`andrew.cooke+<label>@business-gps.com.au` lands in his normal inbox) in a private browser window, copying the sign-in link into that window; founder-guided-golive has the exact steps.

## Diagnosing a live failure: log the real error

Every endpoint returns a generic error to the browser (for example `{error: "match failed"}`, 502), per awp-app-endpoints. That is right for customers, but from outside "wrong password", "network unreachable" and "table doesn't exist" look identical. So reach for this early on any production-only failure, not as a last resort: add `console.error("<endpoint> failed:", err)` in the catch block (it goes to Netlify's function log, never the browser), rebuild and ship the zip, have Andrew reproduce the failure, then read the log with him (Netlify > the site > Logs > Functions > the function name). It has turned guessing loops into one-shot diagnoses more than once.

## Known problems, in the order they tend to surface

1. **`SUPABASE_URL` must be the bare project URL** (`https://<ref>.supabase.co`), with no path such as `/rest/v1/`. A stray path shows at sign-in as a Supabase gateway error like "Invalid path specified in request URL".
2. **Sign-in link goes to `localhost:3000`:** Supabase Auth still has its local defaults. In Authentication > URL Configuration, set **Site URL** to the deployed URL and add `<url>/*` to **Redirect URLs**. The client's `emailRedirectTo: window.location.origin` is ignored unless the URL is on that list.
3. **Supabase's built-in email sender is capped at 2 emails an hour**, a hard ceiling on the shared free sender (raising the number under Authentication > Rate Limits does nothing), and testing hits it almost at once. The fix: a free Resend account, a verified dedicated subdomain (for example `planner.<domain>`, kept apart from the business's real email), then Supabase custom SMTP (Authentication > Emails > SMTP Settings) with host `smtp.resend.com`, port 465, username literally `resend`, password the Resend API key. If the domain's DNS is on Cloudflare, Resend's "Auto configure" verifies it in minutes; otherwise use "Manual setup" and add the TXT and MX records wherever the domain's DNS is held (not necessarily where its email is hosted).
4. **`SUPABASE_DB_URL` must be the Session Pooler string, not Direct Connection.** Direct Connection is IPv6-only by default and Netlify Functions run on IPv4, so it fails silently as "match failed" or "quick scan failed" (the logging technique above exposes it). Get it from Supabase's **Connect** button > **Direct Connection** tab > Connection Method **Session pooler**: port 5432, host containing `pooler.supabase.com`, username `postgres.<project-ref>`. Errors naming user "postgres" are normal for the pooler and do not mean a wrong username.
5. **A reset database password shows in the connection string once.** Leave the page before copying and it reverts to the literal placeholder `[YOUR-PASSWORD]`, which looks like a value at a glance. Copy straight after the reset.
6. **A Netlify variable marked "Contains secret values" can never be viewed again**, only overwritten. If a secret variable keeps failing after careful re-pastes and a paste artefact (stray space, partial paste, autofill) cannot be ruled out, stop guessing: delete it, recreate it without "secret" so the value can be checked character by character, then edit it to tick "secret" and save. This fixed a failure that two correct-looking secret pastes had not.
7. **Variables can be scoped per deploy context.** A value in the wrong context box is invisible to the live site. AWP deploys everything as Production, so only the Production box (or "same value for all contexts") matters; other empty boxes are harmless.
8. **A changed variable does not reliably take effect until a redeploy.** After any variable change, drag the current zip onto the Deploys page again before retesting.
9. **Every workspace-scoped endpoint needs the signed-in person to be a member.** A fresh sign-in has no `members` row, so any endpoint using `resolveWorkspace()` (roles, role tasks, role search and Quick Scan among them) answers 403 `not_provisioned`. People get in by invitation from `/admin-access.html`. If Andrew's own account loses its membership, `04_build\supabase_migrations\provision_gps-ai_owner_2026-09-25.sql` re-adds him as owner (edit the email first; safe to re-run).
10. **`SCORING_ADMIN_TOKEN` gates the admin pages** (`/admin-access.html` for customers and invitations, `/admin-review.html` for the reviewer queue). It lives in Netlify (marked secret) and in `04_build\secrets\admin_token.txt`. A wrong or missing token shows "That token wasn't accepted"; after changing it in Netlify, redeploy (problem 8) and use "Forget token on this device" before pasting the new one.

## Skill record
- Version: 2.1 (11 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for diagnosing a production failure that the known problems do not explain
- Reviewed with: skill-optimiser v1.2 (website skills Stage 4 wrap-up)
- Full history: Notion > Skills Register > awp-netlify-supabase-deploy
- Recent changes (last 3):
  - 2.1 (11 Nov 2026): triggers name the planner ("put the planner live", the planner's sign-in link and email) and a not-for line sends GPS-AI sites and member hubs, hub sign-in included, to gps-ai-website-publish-and-verify and gps-ai-member-hub-builder (Stage 3 trigger test; sign-in lines at the Stage 4 wrap-up)
  - 2.0 (11 Oct 2026): became the single AWP home for go-live checks (moved in from awp-repo-restore); leads with the zip recipe that works; walk-through method now owned by founder-guided-golive; triggers and not-for lines added
  - 1.0 (Sep 2026): created during the AWP build