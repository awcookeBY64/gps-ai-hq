---
name: "awp-app-endpoints"
description: "Builds or changes an AI Workforce Planner (AWP) Netlify Function that reads or writes Supabase Postgres directly: choosing the right guard (signed-in member, admin token or public), shared helpers, safe SQL and input checks, the pg and esbuild bundling gotcha, and proving an endpoint works without a live deploy. Use when Andrew says \"new endpoint\", \"add an API for\", \"the planner needs to save X\", or an approved AWP build brief changes a function. Not for planning the build (awp-build-brief), report layout or print fixes (awp-report-build), deploying and go-live checks (awp-netlify-supabase-deploy), or invite-only access and who can sign in (supabase-netlify-invite-access)."
---

# AWP application endpoints (Netlify Functions + Supabase)

The AWP back end is Netlify Functions (`netlify/functions/*.mts`, bundled by esbuild, Node runtime) talking to Supabase Postgres directly through `pg`, not the Supabase JS client or PostgREST. As of October 2026 there are about 18 functions: roles, teams, team and organisation roll-ups, capacity decisions, Quick Scan, the role matcher, the scoring runner, admin access, terms, config and others. List `netlify/functions/` for the current set and copy the nearest existing one rather than starting from a blank file.

This skill starts once `awp-build-brief` has an approved plan and `awp-repo-restore` has the repo open (the restored repo).

## Shared helpers - reuse, do not reinvent

Check `netlify/lib/` for the current helpers before writing anything. The ones the AWP skills name are:
- `db()` (in `db.mts`): a lazily created, module-scoped `pg.Pool` (max 3 connections) reading `SUPABASE_DB_URL` from `Netlify.env`. One pool per warm function instance; never a new `Pool` per request. Its `ssl: { rejectUnauthorized: false }` is intentional: Supabase's pooler certificate chain is not always in Node's default trust store, and the connection is still encrypted.
- `json(body, status)`, `unauthorised()` and `checkAdmin(req)` (in `anthropic.mts`, generic despite the file name): `checkAdmin` is a constant-time compare of the `x-admin-token` header against `SCORING_ADMIN_TOKEN`.
- `resolveWorkspace()`: finds the signed-in person's workspace through their `members` row.

## Pick the guard for each endpoint

Real sign-in (Supabase Auth magic link), workspace membership and invitations have shipped, so the admin token is no longer a placeholder for every route. Choose one guard per endpoint, following the nearest existing function of the same kind:

| Kind | Who calls it | Guard |
|---|---|---|
| Member | Signed-in pilot users working with their workspace's data (roles, teams, roll-ups, decisions, Quick Scan) | Supabase Auth session plus membership through `resolveWorkspace()`; a signed-in person with no `members` row gets 403 `not_provisioned` |
| Admin | Admin pages and the scoring runner | `checkAdmin(req)` (`x-admin-token`, `SCORING_ADMIN_TOKEN`) |
| Public | Pages anyone may load, such as terms and config | None, and it returns nothing workspace-specific |

Rules:
- Every endpoint that reads or writes workspace data checks membership. Never trust a workspace id sent from the browser: take the workspace from the membership check, so one customer can never reach another's data by changing a number in a request.
- If you are unsure which guard applies, ask Andrew one plain question (for example "should anyone in the workspace be able to see this, or only you as admin?").
- A new member endpoint means Andrew's own live account needs a `members` row before go-live; that check is owned by `awp-netlify-supabase-deploy`.
- Changing who can get in at all (the invitation list, accepting an invite on first sign-in, the access admin page) follows `supabase-netlify-invite-access`, the pattern the AWP's access was built from.

## Writing the endpoint

1. Read and write with plain parameterised SQL (`pool.query("select ... where code = $1", [code])`), the style of `scoring/load_supabase.py` and `match_title()`. If a query is more than a couple of lines or will be reused, put it in a migration as a SQL function (like `match_title`) so it can be tested with psql or pytest independently of Node.
2. Validate every input before it reaches SQL: trim, check required fields, cap string length, clamp numbers (see `match-title.mts`: `MAX_TITLE_LENGTH`, `DEFAULT_LIMIT` and `MAX_LIMIT`). Bad input returns `json({error: "..."}, 400)` and never falls through to the database.
3. Never pass a raw database error to the caller: catch it and return a generic `json({error: "..."}, 502)`, because a `pg` error can include query text or connection details.
4. Add `export const config: Config = { path: "/api/..." }` so the route is documented in the file itself.

## The pg and esbuild gotcha

`pg` makes dynamic `require()` calls at runtime that esbuild's ESM bundling cannot resolve, so a bundled `pg` fails at runtime with `Dynamic require of "events" is not supported` (or similar), not at build time. It can pass a quick smoke test and still fail once deployed. The fix, already in `netlify.toml`:
```
[functions]
  external_node_modules = ["pg"]
```
so `pg` ships as a real dependency. Any new package with runtime `require()` calls (most database drivers with native bindings) needs the same treatment; bundling cleanly is not proof, so run the function as below.

## Proving an endpoint works without a live deploy

This method caught the `pg` problem above:
1. Bundle exactly as Netlify will: `npx esbuild netlify/functions/<fn>.mts --bundle --platform=node --format=esm --external:@netlify/functions --external:pg --outfile=<a path inside the repo, so node_modules resolves>`.
2. Write a throwaway Node script (also inside the repo) that sets `globalThis.Netlify = { env: { get: (k) => ({...}[k]) } }` with test values for the env vars the function reads; if it uses `db()`, patches `pg.Pool` to force `ssl: false` so it can reach the local scratch Postgres; `import()`s the bundle; and calls the default export with real `Request` objects for the happy path, missing or invalid input, and each refusal the guard should give (no admin token; not signed in; signed in but not a member). For faking a signed-in member, follow the repo's existing smoke tests in `netlify/tests/`. Print status and JSON body for each.
3. The scratch Postgres, its migration order and the smoke-test commands are owned by `awp-repo-restore`'s local verification kit; use that recipe.
4. Delete the throwaway bundle and script when done; they are not part of the repo.

This matches the SQL tests in `supabase/tests/`: a worked example per case against real loaded data, not assumed from reading the code.

## Reporting to Andrew

He cannot evaluate a JSON response or a curl command. Tell him in one sentence what the endpoint lets the planner do that it could not before, and, in plain words, who can use it (members of a workspace, only him as admin, or anyone) and any other decision it embeds. Show raw requests and responses only if he asks.

## Skill record
- Version: 2.1 (11 October 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for endpoints that change access rules or span several functions and migrations
- Reviewed with: skill-optimiser v1.1 (Batch 15; Batch 16 companion edit)
- Full history: Notion > Skills Register > awp-app-endpoints
- Recent changes (last 3):
  - 2.1 (11 Oct 2026): invitation and access changes point to supabase-netlify-invite-access (Batch 16)
  - 2.0 (11 Oct 2026): auth rewritten for shipped sign-in and workspace membership (member, admin or public guard; never trust a browser workspace id); frozen endpoint list replaced by "check netlify/functions/"; local verification points to awp-repo-restore's kit; triggers and not-for lines added
  - 1.0 (Sep 2026): created during the AWP build (role matcher and scoring runner pattern, pg/esbuild gotcha, no-deploy verification)