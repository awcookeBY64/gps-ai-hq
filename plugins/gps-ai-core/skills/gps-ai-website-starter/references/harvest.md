# Folding fixes back into the templates (HARVEST)

Read when Andrew asks to fold fixes into the templates, before a new cohort or site starts from a template, or when a live fix has been logged in a template's `HARVEST.md`.

## The HARVEST file

Each template repository has a `HARVEST.md` with three parts:
1. **Waiting to be folded in**: a table (date, live site, fix, why it matters for every site, folded in at which template version).
2. **Already folded in**: the record of what the template already has, and where it lives.
3. **New in the template**: improvements the live sites do not have yet.

Any chat that fixes a live GPS-AI site and thinks the fix would help every site adds a row to part 1. It does not change the template itself.

## Folding in

1. **Claim** the template with `gps-ai-parallel-work-and-handovers` (two chats must not change a template at once).
2. **List the waiting rows** for Andrew in plain words (checking first whether the template already has each fix; if a fix Andrew mentions is not in the table, add the row), with a recommendation for each: fold in, fold in later, or drop (with a one-line reason). Ask for his yes; go through them one at a time if he prefers.
3. **For each approved fix**, on a clone of the template:
   1. make the change so the fix reads facts from the facts file, never typing one in;
   2. add or extend a test that fails without the fix;
   3. run the whole suite (`npm test`; hub: also `npm run deploy` with `GPSAI_TEMPLATE_BUILD=1`, which only the template itself uses).
4. **Bake it.** A template version is ready only when real sites work, not just the template's own sample. Run every test and a live build for each example site:
   1. public template: `npm run bake` (every example in `tests/bake/`);
   2. member hub template: `npm run bake` (a six-week sprint cohort with every feature on, and a monthly membership with every feature off, in `tests/bake/`); it also runs the guard test for a non-admin first sign-in.
   If a fix changes what a site can hold (a new route, feature or field), add or update an example so the bake covers it. Any example that fails means the version is not ready.
5. **Bump the template version** in `package.json` (written as `2.0.0`) and the README's opening paragraph ("Template v2.0"): a decimal for fixes (1.1 to 1.2), a new first number for a new feature or a changed facts file layout. Update the README's function and test counts from the real numbers.
6. **Review.** A new feature, a changed function, or a change to the facts file layout goes through `gps-ai-gauntlet` before Andrew approves the version. Small fixes with a passing test and a clean bake need only Andrew's yes. The gauntlet reviews the template and the bake results together. A HARVEST row written during a gauntlet (for example a new known limit) is checked by the next reviewer too: the first "two-week limit" row overstated its workaround.
7. **Practice-copy trial** (standard for a new whole-number version, optional for small fixes; Andrew decided 11 Nov 2026). On a clone of the rehearsal site (`awcookeBY64/gps-ai-test-workshop` for the public template, `awcookeBY64/gps-ai-test-workshop-hub` for the hub), bring in the template's changed files and keep the rehearsal site's own facts file (for the hub, build from `source` and copy `deploy/`), run `npm test`, and push `preview` only (never its `main` without Andrew's yes). List the checks, then run them one at a time with Andrew's eyes on what participants see, using the scripts in `gps-ai-website-testing` Workflow 2 (not its Workflow 1, which promotes to `main`), and clean up afterwards (its Workflow 3): trial sign-ups are real contacts. Any template change the trial brings: Andrew's yes, a test that fails without it, the bake again, then one light independent review of the changed parts (`gps-ai-gauntlet`, light run). On 8 Nov 2026 this trial found the milestone emails and the email chooser.
8. **Publish the template**: public template, push `main` and set `preview` to the same commit; hub template, push `source`, then copy the `deploy/` output to `main` and `preview` as the README says.
9. **Move the rows** under a new "Folded in at vX (date)" heading in `HARVEST.md`. First check every waiting row against the new code, not only the rows this version set out to fix: v2.0 fixed one (the pay-mode terms date) that was not on its list.
10. **Tell Andrew** in three lines: what was folded in, the new version, and whether live sites should take any of it (that is his decision, made per site and never in the same chat as the template work).

## When a template test is wrong

A test that fails on a real site because it assumes the template's own sample (for example it expects the sample code, a `zz-` prefix, or a route the site has switched off) is a template fault, not a site fault.
1. Never loosen or delete the test in the site's repository to make it pass.
2. Log it in the template's HARVEST table and tell Andrew in one line, with the fix proposed.
3. With his yes, fix it in the template (the test reads its own fixed sample, not the site's facts), bump the version, and bring the corrected test into the site.

## Changing a template for a skill's sake

A skill may need a small template fix (a missing switch, a wrong README step). Make it only if it is small and Andrew agrees; otherwise log it in HARVEST part 1 for the next fold-in. Never reshape a template to fit one site.
