# 02 - Current state: finding out what the app does today

A builder renovating a house walks the rooms and reads the old plans before quoting; otherwise
they might knock out a wall that holds up the roof. This phase is that walk-through. It is
mandatory for Change and Retrofit, and **no change is planned until Andrew confirms the summary.**

## 1. Evidence, in order of preference

1. **The code and files.** Project folders (`03_Projects/06_Products-Apps/<project>/03_Build/`),
   AWP `04_build` bundles (restore with `awp-repo-restore` for the AI Workforce Planner), GitHub if
   the project uses it, Netlify function files, Supabase SQL or schema exports. Code shows what the
   app *actually* does; documents show what someone *planned*. When they disagree, the code wins
   and the difference is a finding.
2. **The live app in a browser,** used as a customer would: every screen, every button, an empty
   state, a wrong input, phone width. Note what you could not reach (logins, admin areas).
3. **Andrew's description and any files he supplies,** to fill what the first two can't show:
   who uses it, what they complain about, what it is for.

If a source can't be reached (the computer isn't linked, the site needs a login), say which one in
a line, continue with the others, and mark the affected parts of the summary "not yet verified".

## 2. Harvest existing materials

Look for, and cite by file name rather than rewriting:
- Build briefs, decision records, status and hand-off docs, concept notes, UX plans
  (e.g. AWP's `Build_Brief_*`, `Decision_Record_*`, `Phase<N>_Status_*`,
  `UX_Integration_Plan_*`).
- Skill files that encode the app's rules (e.g. the `awp-*` skills, `netlify-diagnostic-app-builder`
  for a diagnostic's Mailchimp conventions).
- `00_BRIEF.md` in the project folder.

Decisions already confirmed in these materials are carried into the new decision log as
"Inherited - confirmed <date> in <file>". Don't reopen them; if the new request conflicts with
one, surface the conflict as a decision for Andrew.

## 3. Current State Summary template (Gate 2)

```
**Current State Summary - <app name>** (as at <date>)
Sources checked: code <yes/no/partial> · live app <yes/no> · Andrew's input <yes/no> · materials: <list>

1. **What it does, in one paragraph.**
2. **Who uses it** and what each kind of user can do.
3. **Screens and flow:** a short numbered list of screens and how you move between them.
4. **What it stores:** the data kept, where (e.g. Supabase in Sydney, Mailchimp in the US), and
   for how long, as far as can be seen.
5. **What it connects to:** Mailchimp, Stripe, AI models, Calendly, etc.
6. **Known issues and surprises:** gaps between plan and reality, bugs seen, risky patterns
   (e.g. a secret key visible in page code).
7. **Not yet verified:** anything you could not check, and why.

Does this match your understanding? Anything missing or wrong?
```

Keep it plain: describe "the sign-up form saves the email to Mailchimp and tags it ovh-complete",
not the function names. Put technical detail (file names, tables) in a short "for the builder"
sub-list underneath, so both readers are served.

## 4. Retrofit specifics

A retrofit PRD describes the app **as it is**, not as it should be. Requirements are written from
observed behaviour, each with a "how we'll know it works" check that passes today. Gaps,
weaknesses and wished-for features go in two places only: the risk register (security issues) and
an "Improvement backlog" list in the PRD's open questions section, each item a candidate for a
future Change PRD. This keeps the record honest and stops a retrofit turning into a stealth
rebuild.

The retrofit's build plan adds **no new features**. Its stages are verification (checking the PRD
against the code, the live app and the source documents) and closing any "Must fix before launch"
security risks the assessment found. Each stage that changes code still goes through the app's
own gate (for the AI Workforce Planner, `awp-build-brief`).

**Where Andrew's description and the evidence disagree** (for example, he says a report level is
live but the decision records say it ships later), don't pick one quietly: list each conflict in
the Current State Summary under "Known issues and surprises" and ask him which is right at Gate 2.
