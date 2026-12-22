# `programme.json`: the fields

Read when editing `programme.json`, adding a field, or explaining what a field does. The conventions (dates with offsets, nothing worked-out typed, the copy scan) are in `gps-ai-website-starter`'s `references/facts-file-rules.md`. The names words can use are `vars()` in `src/programme.mjs`; worked-out facts are in the same file.

| Section | Holds |
|---|---|
| `id`, `name`, `short`, `cohort`, `hubUrl`, `version`, `versionNote`, `brandLine` | Identity of the hub. `id` is permanent once anyone is invited; `hubUrl` must match the Netlify project name (QR codes); `version` feeds `/version.txt` |
| `timezone` | Primary zone and city, secondary zone, other states for the time note |
| `labels` | What a unit is called (`unit` "Week", `units`, `kit`) |
| `features` | The feature switches (`community-and-certificate.md`) |
| `scoring` | Points values |
| `practice` | `opensFrom`: when the practice copy opens community features |
| `analytics` | GA4 and Clarity IDs (Clarity masks the whole page) |
| `emails` | Invitation and recovery subjects (placeholders filled at build) |
| `facilitator` | Andrew's name, title, bio, photo, contact (from `gps-ai-contact-and-cta-standards`) |
| `zoom`, `live`, `sessions` | Live sessions, recording window, Zoom wording and link |
| `links` | Extra link cards (for example a diagnostic); empty draws nothing |
| `library`, `groundRules`, `startHere` | Library intro, ground rules, Start Here page (with `minutes`) |
| `certificate`, `leaderboard`, `community`, `after` | Community and close-out (`community-and-certificate.md`). `certificate.confirmBy` is worked out in v2.0: never type it. Words in `after` never use `{{certificate.confirmBy}}` (that page stays up after the date) |
| `files` | Every handout (`module-pages.md`, section 9) |
| `weeks` | The units: `n`, `phase`, `start`, `title`, `outcome`, `milestone`, `sections`, `items` (each with `id`, `date`, `kind`, `minutes`, `title`, `page`). Write each `milestone` as a full sentence: after the programme it is shown word for word after "To confirm it:" |

## Units and dates

- Unit 1 is open from the start so people can prepare; later units open at 12:00 am on their `start` day in the primary time zone, and the server withholds unopened units from everyone but admins.
- Each unit is assumed to run until the next one starts; the last is treated as 7 days (still so in template v2.0). For a rolling membership, keep the next unit listed.
- The certificate needs weekly units (break weeks are fine); see SKILL.md, known limits.

## Adding a field

1. Is it really a fact (it changes between hubs or cohorts)? Fixed wording stays in the code.
2. Add it, and to `vars()` or the worked-out facts in `src/programme.mjs` if words need it.
3. A field every hub would want is logged in the template's `HARVEST.md`.
