# html-checklist.md - HTML Tool Audit Checklist (sections A to H)
Owning skill: gps-ai-brand-qa. Loaded by Mode 1 (HTML audit), including the check after any HTML build.

## Contents
1. HOW TO USE THIS FILE
2. SECTION A - CONSTANTS
3. SECTION B - TOKENS
4. SECTION C - ANDREW
5. SECTION D - CTA
6. SECTION E - ACCESSIBILITY
7. SECTION F - TYPOGRAPHY
8. SECTION G - RESPONSIVE
9. SECTION H - TOUCH
10. MODE 1 REPORT LINES

---

## HOW TO USE THIS FILE

Run `references/shared-checks.md` first (shared checks V, K, N, P). Then run
sections A to H below, in order. Then produce the Mode 1 report.

**Dating a page for the 12 and 13 Nov 2026 cut-offs** (E1, E9, H4): use the page's
visible date or version line, otherwise its first publish date (deploy or
commit history); if there is none, ask Andrew.

Also load for Mode 1:
`gps-ai-contact-and-cta-standards/references/04-andrew-block-css.md` and
`gps-ai-contact-and-cta-standards/references/02-email-chooser-code.md` (the
current email chooser; D3, E4, G16 and H3 compare against it).

### Severity legend

| Mark | Meaning | Action |
|---|---|---|
| AUTO-FAIL | Hard standard breached. Blocks delivery. | Fix before delivery. No exceptions. |
| WARN | Best practice miss. Deliverable can go out. | Fix before the next version. |

### Severity sourcing rule

A check is AUTO-FAIL if it appears in either of these two authoritative lists:
1. gps-ai-brand-qa SKILL.md "Auto-fails" (all types, plus the HTML line).
2. gps-ai-html-design-system SKILL.md Section 7.13 "mandatory per-page checklist" -
   which states these items MUST be present in every GPS-AI HTML page and that
   "Pages without it will fail brand QA".

Everything else - including items drawn only from the design system Section 9
pre-build checklist - is WARN.

### Remediation priority order (from SKILL.md)

1. token / variable errors
2. amber-on-white
3. font violations
4. mobile breakpoints
5. touch targets
6. contact errors
7. CTA order
8. accessibility

### Commands

Every grep below assumes a single file. Substitute the real filename for `FILE`.
For a multi-file build (index.html plus separate .css / .js), run each grep with
`-r` across the build directory instead.

---

# SECTION A - CONSTANTS

Brand, contact and analytics constants. Compare against the "Visual check values" block in gps-ai-brand-qa SKILL.md and
the contact values in gps-ai-contact-and-cta-standards Section 1.

### A1 - Email address exact match  [AUTO-FAIL]
Every email address in the file must be exactly `andrew.cooke@business-gps.com.au`.

```
grep -nEo '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' FILE | sort -u
```
Failure looks like: any other address in the output - `andrew@gps-ai.com.au`,
`andrew@business-gps.com.au`, `info@`, `hello@`, or a placeholder such as
`you@example.com` left in from a template.

### A2 - Calendly URL exact match  [AUTO-FAIL]
Every Calendly reference must be exactly
`https://calendly.com/growth-and-profit/gps-ai-discovery-session`.

```
grep -n 'calendly' FILE
```
Failure looks like: a shortened link, a different event slug, a
`calendly.com/andrewcooke/...` variant, or `http://` rather than `https://`.

### A3 - Session duration is 30 minutes  [AUTO-FAIL]
The Discovery Session is 30 minutes. Any duration reference in CTA copy,
friction-reducer lines, or email subject lines must say 30 minutes.

```
grep -nEi '[0-9]{2}[ -]?(minute|min)' FILE
```
Failure looks like: "45-minute", "45 minutes", "an hour", "60-minute". The
45-minute value was an error corrected on 2026-07-28 and is still present in
older templates.

### A4 - Website URL and link attributes  [WARN]
Website is `https://gps-ai.com.au`. Every external anchor to it carries
`target="_blank" rel="noopener noreferrer"`.

```
grep -n 'gps-ai.com.au' FILE
```
Failure looks like: `www.gps-ai.com.au`, `gpsai.com.au`, a missing `rel`
attribute, or `rel="noopener"` without `noreferrer`.

### A5 - Mobile number, if published  [WARN]
If a phone number appears at all, it must be exactly `+61 (0)401 842 673`,
presented as a `tel:` link.

```
grep -nE '(\+61|04[0-9]{2})' FILE
```
Failure looks like: any other number, a reformatted variant such as
`0401842673` shown as display text, or a bare unlinked string.

SOURCE CONFLICT: gps-ai-brand-qa SKILL.md marks the mobile as "published - use
as tel: link". gps-ai-contact-and-cta-standards SKILL.md Section 1 states
"PHONE [not published in client-facing tools - omit unless Andrew specifies]".
Treat presence of a phone number as a WARN and confirm with Andrew per tool.

### A6 - Name and titles verbatim  [WARN]
`Andrew Cooke`. Long title `Founder & Managing Director, GPS-AI`. Short title
`Founder & MD, GPS-AI`. Location `Bunbury / Perth, Western Australia`.

```
grep -nE 'Andrew|Founder|Managing Director|Bunbury|Perth' FILE
```
Failure looks like: "Andy Cooke", "Director, GPS-AI", "Founder and MD" spelled
out where the ampersand form is standard, or a location written as
"Bunbury, WA" or "Perth, Australia".

### A7 - Brand name hyphenated and expanded on first mention  [AUTO-FAIL]
The brand is `GPS-AI`, expanded once on first mention as
`GPS-AI (Growth & Profit Solutions AI)`.

```
grep -nEo 'GPS[ _-]?AI' FILE | sort -u
```
Failure looks like: `GPS AI`, `GPSAI`, `gps-ai` in prose (the lowercase form is
correct only inside the domain `gps-ai.com.au` and in file or class names), or
no expansion anywhere in the document.

### A8 - Taglines verbatim if used  [WARN]
Short: "AI that works for people." Position: "AI is 20% technology, 80%
psychology." Supporting phrase: "Clear, safe, and usable." The longer "make AI
clear, safe, and usable" wordings are retired.

Failure looks like: reordered percentages ("80% technology"), a paraphrase, or
US spelling inside a tagline ("organizations").

### A9 - GA4 analytics block present  [AUTO-FAIL for a deployed page / WARN for a local-only artefact]
Measurement ID `G-M5GSBDZSF5`, hardcoded as a literal string, placed after the
font preconnects and before any `<style>` tag.

```
grep -n 'G-M5GSBDZSF5' FILE
grep -n 'googletagmanager' FILE
```
Failure looks like: the block absent, a different Measurement ID, the ID
supplied as `CONTACT.ga4` (the CONTACT object does not exist yet when the
script runs), or the block placed after the CSS.

### A10 - Microsoft Clarity block present  [AUTO-FAIL for a deployed page / WARN for a local-only artefact]
Project ID `wzp681748c`, placed immediately after the GA4 block.

```
grep -n 'wzp681748c' FILE
grep -n 'clarity.ms' FILE
```
Failure looks like: block absent or a different Project ID. Note that omission
is a silent failure - the page looks and works correctly but captures no data.

### A11 - netlify.toml CSP covers analytics  [WARN]
If the build ships a `netlify.toml`, `script-src` must include
googletagmanager.com, google-analytics.com and clarity.ms; `connect-src` must
include google-analytics.com, analytics.google.com, region1.google-analytics.com,
clarity.ms and c.bing.com; `img-src` must include google-analytics.com and
clarity.ms.

```
grep -nE 'script-src|connect-src|img-src' netlify.toml
```
Failure looks like: any of those domains missing (both tools are then silently
blocked), or `api.mailchimp.com` present in `connect-src` - Mailchimp calls are
server-side via a Netlify Function and must never appear in client-side CSP.

### A12 - CONTACT object defined once at the top of the script block  [WARN]
A single `const CONTACT = { ... }` holding email, mobile, calendly, website,
name, title, ga4, clarity. Every contact reference in the file pulls from it.

```
grep -n 'const CONTACT' FILE
```
Failure looks like: no CONTACT object; two CONTACT declarations; or the same
email string hardcoded in five places instead of referencing `CONTACT.email`.

---

# SECTION B - TOKENS

CSS custom properties. Token errors are the highest remediation priority.

### B1 - `:root` token block present  [AUTO-FAIL]
The design system Section 2 `:root` block is copied verbatim into the page.

```
grep -n ':root' FILE
```
Failure looks like: no `:root` block at all; or a `:root` block that defines
only two or three colours rather than the full token set.

### B2 - No deprecated variable names  [AUTO-FAIL]
Flag on sight: `--primary`, `--accent`, `--text`, `--bg`, `--border`.
Replacements: `--primary` -> `--navy`, `--accent` -> `--teal`,
`--text` -> `--body`, `--bg` -> `--light`, `--border` -> `--rule`.

```
grep -nE '\-\-(primary|accent|text|bg|border)\b' FILE
```
Failure looks like: any hit at all, in the `:root` block or in a component rule.
One exception: on a page with the older email chooser (see "Which email chooser
is on the page" at the start of Section D), hits inside that chooser's own CSS
(rules starting `#email-overlay` or `.email-`, and an `.inline-email-btn` rule
that still uses old names) are not a fail. `.inline-email-btn` itself is a
current class (Reference 02): only an older copy of its rule can carry old names. Report them only through the single older-chooser warning. The current
chooser (contact standards Reference 02, version 2.3) uses current names, so old
names in its CSS, or anywhere outside an older chooser's CSS, are a fail.

Andrew block CSS (shared-checks, conflict 3):
`gps-ai-contact-and-cta-standards/references/04-andrew-block-css.md` defines no
tokens of its own and uses the design system's. A page built from an older copy
may carry `--border: #D5E2EE` or `--bg: #F8FAFC`: translate to `--rule` and
`--light` with their current hex.

### B3 - Colour tokens defined with the correct hex  [AUTO-FAIL]
`--navy: #1F3864` · `--teal: #007C8A` · `--amber: #F5A623` ·
`--danger: #C0392B` · `--danger-bg: #FDECEA` · `--light: #F4F6F9` ·
`--body: #2D3748` · `--muted: #64748B` · `--rule: #DDE3EC` ·
`--navy-lt: #EAF0F8` · `--white: #FFFFFF`

```
grep -nEi '#(1F3864|007C8A|F5A623|C0392B|FDECEA|F4F6F9|2D3748|64748B|DDE3EC|EAF0F8)' FILE
```
Failure looks like: a token defined with a near-miss hex (`#1F3963`,
`#007B8A`), or a `var(--token)` reference to a token that was never defined -
the browser silently falls back to the inherited or initial value.

Note: `--danger` and `--danger-bg` appear in the gps-ai-brand-qa "Visual check values" but are NOT in the gps-ai-html-design-system Section 2 `:root` block.
If a page uses danger colours, they must be added to `:root` as named tokens
with these exact hex values, not hardcoded in components.

### B4 - No hardcoded hex in component CSS  [WARN]
All component rules use `var(--token)`.

```
grep -nE '#[0-9A-Fa-f]{6}' FILE
```
Failure looks like: hex codes appearing outside the `:root` block and outside
the `@media print` block (print styles legitimately use `#000`, `#fff`, `#666`,
`#999`, `#333`, `#f9f9f9`, `#f0f0f0`). Also legitimate: the `rgba()` overlay
values in the design system component patterns.

### B5 - Amber never on white  [AUTO-FAIL]
Amber (`--amber` / `#F5A623`) as a text or icon colour on a white background
fails at every size: NEVER USE (figure in `gps-ai-html-design-system` Section 4).

```
grep -nE 'color: *(var\(--amber\)|#F5A623)' FILE
```
For each hit, read up to the enclosing rule and identify the background it
renders on. Failure looks like: `.stat-number { color: var(--amber); }` inside
a card whose background is white or unset.

### B6 - Amber never on `--light`  [AUTO-FAIL]
Amber on `--light` (`#F4F6F9`) fails at every size: NEVER USE (design system Section 4).
Failure looks like: an amber number or label inside `.receive-card`,
`.final-cta` or any element with `background: var(--light)`.

### B7 - Amber never on `--navy-lt`  [AUTO-FAIL]
Amber on `--navy-lt` (`#EAF0F8`) fails at every size: NEVER USE (design system Section 4).
Failure looks like: `.inside-num { color: var(--amber); }` inside a callout
with `background: var(--navy-lt)`. The safe substitution on `--navy-lt` is
`--navy` (teal fails there for text under 24px); on white or `--light`, `--teal`
or `--navy`.

### B8 - Amber permitted backgrounds only  [AUTO-FAIL]
Amber text and amber icons are permitted on `--navy` only (design system
Section 4). Amber on `--teal` fails at every size, even large or bold, and
amber text on a role or sector colour, or a gradient from navy into one, is
banned too (the gradient rule: labels there are solid white). Failure looks
like: amber text on any pale, cream, white or `--light` surface, on `--teal`,
or a label in a briefing page's hero, call-to-action box, regulatory banner or
transformation block. On a page made before 13 Nov 2026 the last case is one
warning, fixed at the page's next edit.

### B9 - No white icon or white text on `--danger-bg`  [AUTO-FAIL]
White on `--danger-bg` (`#FDECEA`) is invisible: NEVER USE (design system Section 4).
Failure looks like: a warning triangle inherited from a dark-slide icon set and
reused on a pale red card. Use `#B91C1C` on `--danger-bg`.

### B10 - Spacing values come from the token set  [WARN]
Only `--space-1` (4px) through `--space-20` (80px). No arbitrary values.

```
grep -nE '(padding|margin|gap): *[^v;]*[0-9]+px' FILE
```
Failure looks like: `padding: 7px`, `margin: 11px`, `gap: 15px` - any value not
in the 4/8/12/16/20/24/32/40/48/64/80 set.

### B11 - Radius and shadow from tokens  [WARN]
`--radius-sm` 2px · `--radius-md` 4px · `--radius-lg` 8px · `--radius-pill` 20px.
`--shadow-sm` · `--shadow-md` · `--shadow-lg`.
Failure looks like: `border-radius: 12px` or a bespoke `box-shadow` string in a
component rule.

### B12 - No inline `style` attributes carrying token values  [WARN]
The only permitted inline style is `display: none` for JS-toggled visibility.

```
grep -nE 'style="[^"]*(color|font-size|margin|padding|background)' FILE
```
Failure looks like: `<div style="color:#1F3864;font-size:28px;margin:16px">`.
Exception: on older pages, the Andrew Block A email button copied from
Reference 04 before version 2.3 carries an inline style; convert it to the
`.w-andrew-email` class at the next edit. Reference 04 version 2.3 has no
inline style.

---

# SECTION C - ANDREW

Andrew Cooke credential blocks. Source: gps-ai-contact-and-cta-standards
Section 4 and Section 5, plus reference 04-andrew-block-css.md.

### C1 - Three-touchpoint rule, welcome stage  [AUTO-FAIL]
In any tool with an onboarding stage, an assessment stage and a results stage,
Block A (hero card, dark background, `.w-andrew`) must appear on the
welcome / hero screen.

```
grep -n 'w-andrew' FILE
```
Failure looks like: a welcome screen with no Andrew block, or the small
Block C footer used where Block A belongs.

### C2 - Three-touchpoint rule, during  [AUTO-FAIL]
Block C (persistent footer, `.assess-contact`) must be visible on every
question / assessment screen.

```
grep -n 'assess-contact' FILE
```
Failure looks like: the block rendered once on screen one only, or attached to
a container that is hidden while questions are displayed.

### C3 - Three-touchpoint rule, results  [AUTO-FAIL]
Block B (prominent card, light background, `.r-andrew`) must appear on the
results screen.

```
grep -n 'r-andrew' FILE
```
Failure looks like: no Block B on results; or Block C alone on results, which
is explicitly banned - it is too small to carry the trust weight required for a
conversion ask.

### C4 - Andrew appears BEFORE the CTA  [AUTO-FAIL]
Required results-screen sequence: Description -> Risk -> Actions ->
Andrew block -> CTA.

```
grep -n 'r-andrew\|cta-btns\|cta-box\|calendly' FILE
```
Compare line numbers: the first `r-andrew` line must be lower than the first
CTA line within the same results container. Failure looks like: the CTA block
rendered first with a small contact footnote after it. This check covers
tool results screens; a GPS-AI blog article checked as a web page follows
`shared-checks.md` P1's exception instead.

### C5 - Andrew's email opens the email chooser  [AUTO-FAIL]
Every Andrew block renders the email as a `<button>` that opens the chooser:
`type="button" data-action="email"` with a `data-subject` (current), or
`onclick="openEmail(CONTACT.email, '...')"` (older pages). Never an anchor. See
also D1 to D3.

```
grep -n 'w-andrew\|r-andrew\|assess-contact\|data-action="email"\|openEmail(' FILE
```
Failure looks like: `<a href="mailto:andrew.cooke@business-gps.com.au">` inside
`.w-andrew`, `.r-andrew` or `.assess-contact`; or an email button with neither
`data-action="email"` nor an `openEmail(` call, so a click does nothing.

### C6 - Credential text strength  [AUTO-FAIL at .62 or below; see E9]
`.w-andrew-cred` uses `rgba(255,255,255,.87)` on navy, as contact standards
Reference 04 gives it. The general rule for see-through white text, its search
and its severity are in E9; this check only confirms the credential line keeps
.87.
Failure looks like: the credential line set below .87. Report it once, under
E9, with E9's severity; between .82 and .86 it passes E9 but is still one
warning here, deliberately, because Reference 04 fixes the line at .87.

### C7 - Credential wording is canonical  [WARN]
Each block carries one form from `gps-ai-contact-and-cta-standards` Section 2,
whole and word for word: Block A the Short form, Block B the Medium form, the
Extended "About Andrew" card the Extended form. Read the forms there: this
checklist keeps no copy, so it cannot go out of date.
Failure looks like: an ad-hoc rewrite, an inflated year count, a credential not
in the form, lines spliced from two forms, or older wording (for example Block B
without GAICD, or "ISO/IEC 42001 Lead Implementer" where the form says
"ISO/IEC 42001 AI Management Systems Lead Implementer").

### C8 - Correct block for the context, and no fifth block  [WARN]
Welcome hero dark background -> Block A. Assessment screens -> Block C.
Results -> Block B. Gated reports and long results pages -> the Extended
"About Andrew" card. These are the standard blocks (Reference 04). Never invent another.
Failure looks like: a bespoke Andrew card with its own class prefix.

### C9 - Avatar colours correct per block  [WARN]
Block A avatar: `background: var(--amber); color: var(--navy);` (amber on navy
context, 5.7:1). Block B avatar: `background: var(--navy); color: var(--amber);`.
Extended "About Andrew" card: amber avatar on navy, and its title line amber,
never teal (teal on navy is 2.35:1, E1).
Failure looks like: an amber-on-white avatar, a white initials circle on a
light card, or teal text on the navy card.

---

# SECTION D - CTA

### Which email chooser is on the page

Work this out first: C5, D1 to D3, D5, D8, E3, E4, G5, G16 and H1 to H5 say
what each kind needs. Judge by the script, not the CSS: the design system's
master responsive block (G20) names both choosers' classes (the current
`.em-opt`, `.em-modal` and `.em-toast` in its touch and print rules, and the older
`#email-overlay` in its print rule as a safety net), so no chooser class name in
the CSS alone shows which chooser the page has.

| Kind | How to recognise it | How to judge it |
|---|---|---|
| Current: `gps-ai-contact-and-cta-standards` Reference 02, version 2.3 (11 Nov 2026) | The script contains `window.openEmail` and `em-modal`; email buttons carry `data-action="email"`; there is no chooser markup in the HTML, because the script builds it when opened | Check in full. The published Reference 02 CSS itself is exempt from B4 (hex fallbacks and tile colours), B10, B11 (its radius, shadow and padding), H7 (`.em-close` height) and E1 (its tiles measure 5.8:1, 8.6:1 and 5.8:1 with white). Changes to that CSS are checked as normal |
| Older: Reference 02 before version 2.3 | The script contains `function openEmail` (buttons with `onclick="openEmail(...)"`, `#email-overlay` markup with `.email-opt` options) | Passes if D2 and D3 pass. Report one warning only: "Older email chooser: move to the 2.3 version at the next edit." That one warning covers every finding inside the older chooser's own CSS, markup and script: its old and undefined colour names (B2, B3: it also uses `--surface` and `--teal-lt`), hex values and inline tile styles (B4, B12), its Gmail tile (`#EA4335`, 3.92:1 with white text, under AA; E1), its 13px text (F4), its option and Cancel sizes (H1, H3 to H5) and its missing focus handling (E4). Do not list them separately (Andrew, 11 Nov 2026) |
| A GPS-AI site template's own: public template `src/site.js`, member hub `src/app.js` | The site's README names the template (`gps-ai-template-public-site` or `gps-ai-template-member-hub`) and its version | Never fails the site. Anything wrong with it goes under "Template ideas" in the report, for the template's `HARVEST.md` through `gps-ai-website-starter` (Andrew, 11 Nov 2026). If the site's copy has been hand-edited so it no longer matches the template at that version, that one drift is a site fault: restore the template's copy, and put any wanted change under Template ideas. A Reference 02 copy added to a template site is also a site fault (Reference 02, Section 7). If the template cannot be read to compare, list the comparison under "Not checked" |

Both the current and the older chooser script on one stand-alone page (both
`window.openEmail` and `function openEmail`) is a warning under D2: both still
work, but the page carries two choosers.

### D1 - No bare `mailto:` anywhere  [AUTO-FAIL]
Banned in all GPS-AI HTML tools. mailto: opens Outlook by default on Windows;
most of the Australian SME audience uses Gmail or webmail, so a bare mailto
breaks conversion for the majority of readers.

```
grep -n 'mailto:' FILE
```
Permitted exception, in one place only: the "Default mail app" option inside
the chooser's own script (current: built inside `open()` as `'mailto:' + to`;
older: inside `openDefault()`; a template site: inside the template's chooser
file). Every other hit, in the HTML or in any script, is a failure.

### D2 - The chooser is implemented, once  [AUTO-FAIL]
It offers Gmail, Yahoo Mail, Outlook.com, the default mail app and Copy email
address. The current version also offers Copy subject line when there is a
subject.

```
grep -nE 'window\.openEmail|function openEmail' FILE
grep -nE 'mail\.google\.com|mail\.yahoo\.com|outlook\.live\.com|clipboard' FILE
```
Current: `window.openEmail` and a document click listener for
`[data-action^="email"]` are present; or, on a single-page app, the page's own
`data-action` handler calls the chooser for `email`, `email-copy` and
`email-close` (Reference 02, Section 5).
Older: `function openEmail` is present. It passes; report the older-chooser
warning.
Failure looks like: email buttons or calls with no chooser code behind them, so
the click does nothing; a reduced chooser offering only Gmail and the default
app. Two choosers on one page (`function openEmail` and `window.openEmail`)
is a warning, not this auto-fail: keep the current one only, since it also
accepts the older `openEmail(CONTACT.email, '...')` calls.

### D3 - Every email button reaches an address, and the chooser closes  [AUTO-FAIL]
Current: the chooser builds its own markup when it opens, so there is no
chooser HTML to look for. Check instead:
1. Each `data-action="email"` button gets an address. Either the page has
   Reference 01's `CONTACT` block with `email`, where the chooser script can see
   it (a plain `const CONTACT = { ... }` in an ordinary `<script>` works; one
   inside `<script type="module">` or inside a function does not), or the button
   carries `data-to`. Without either, the chooser opens with no address in it.
2. The ways out are intact: `data-action="email-close"` on the backdrop, the
   close button and Cancel, and the Escape handler.
3. The script is the Reference 02 copy, unchanged (addresses, subjects and
   messages sit on the buttons, not in the script). The one allowed change is
   the single-page-app wiring in Reference 02 Section 5.

```
grep -n 'data-action="email"\|const CONTACT\|data-to=\|email-close\|Escape' FILE
```
Older: `#email-overlay` containing `.email-modal`, `#em-addr`, the `.email-opt`
options (`#em-gmail`, `#em-yahoo`, `#em-outlook`, default app, copy), a
`.email-cancel` button, plus `closeEmail()`, a click-on-overlay close and an
Escape keydown listener.

```
grep -n 'email-overlay\|em-addr\|email-opt\|email-cancel\|closeEmail' FILE
```
Failure looks like: a current chooser opening with an empty address (no
`CONTACT` it can see and no `data-to`); an older `openEmail()` writing into
element ids that do not exist in the markup; or no way to close the chooser.

### D4 - Calendly is the primary CTA, email is secondary  [AUTO-FAIL]
The primary button always links to Calendly. Email is always the second option,
never the only option, never first.

```
grep -n 'calendly\|data-action="email"\|openEmail(' FILE
```
Within any CTA group, the Calendly anchor must appear at a lower line number
than the email button. Failure looks like: an "Email Andrew" primary button with
Calendly demoted to a text link, a CTA pair in reverse order, or a booking CTA
that is a mailto asking the reader to request a time.

### D5 - CTA pair markup correct  [WARN]
Standard pattern: an `<a>` to Calendly with
`target="_blank" rel="noopener noreferrer"`, followed by the email button
(`<button type="button" data-action="email" data-subject="...">`, or
`<button onclick="openEmail(CONTACT.email, 'Subject')">` on older pages), both
inside `.cta-btns`. Button classes come from `gps-ai-html-design-system`
(`btn-primary`, `btn-secondary`, `btn-outline`, and `btn-outline-teal`, used
only on white or `--light` backgrounds and always together with `.btn`, as in
`btn btn-outline-teal`; on `--navy-lt` use `btn-outline`, and on navy or teal
sections use `btn-secondary`).
Failure looks like: a missing `rel`; the Calendly link opening in the same tab;
or, on an older page or a single-page app with its own handler, an email button
inside a form with no `type="button"`, so a click submits the form (the current
chooser stops that itself).

### D6 - CTA copy is context-specific  [WARN]
Heading names the specific situation. Body states what GPS-AI offers for that
situation. Button is an action verb plus a specific next step.
Failure looks like: "Learn More", "Click Here", "Get Started", "Ready to build
an AI strategy?" used on a page with a known reader context that is not
reflected in the copy.

### D7 - CTA and email buttons have a descriptive name  [WARN]
The visible text names the action or the person ("Email Andrew", "Book a
30-minute conversation", or Andrew's address as in the Reference 04 blocks).
An `aria-label` is needed only for an icon-only button. Where a button has both
visible text and an `aria-label`, the label includes the visible words.

```
grep -n 'aria-label' FILE
```
Failure looks like: an icon-only email button with no `aria-label`; a name of
"Click" or "Here"; or an `aria-label` that contradicts the visible text.

### D8 - Contact values pulled from CONTACT, not hardcoded  [WARN]
Failure looks like: Andrew's address typed into buttons or calls
(`data-to="andrew.cooke@business-gps.com.au"`, or
`openEmail('andrew.cooke@business-gps.com.au', ...)` in six places) instead of
coming from `CONTACT.email`. The current chooser reads `CONTACT.email` itself,
so its buttons carry no address. This is the root cause of the "wrong email in
seven places" failure mode.

---

# SECTION E - ACCESSIBILITY

### E1 - Contrast pairs come from the design system's table  [AUTO-FAIL if a NEVER USE pair is present]
The only GPS-AI contrast table is `gps-ai-html-design-system` SKILL.md
Section 4 (safe pairs, never-use pairs, and the amber, see-through white and
teal rules). Read it there and check every text and background pair on the
page against it: this checklist keeps no copy, so it cannot go out of date.
Do not recalculate a listed pair.
Failure looks like: any NEVER USE pair present in the file (auto-fail); or a
pair not in the table (a warning: report it, and either use a listed pair or
have the pair worked out and added to the design system's table first).

Two never-use pairs added on 12 Nov 2026 fail only for small text: `--teal`
or `--muted` text under 24px (under 19px if bold) on `--navy-lt`. On a page made
before 12 Nov 2026 each is one warning, fixed at the page's next edit (brand QA
itself recommended teal on `--navy-lt` until then); on a page made from 12 Nov
it is this auto-fail. Every other never-use pair, including muted on navy and
navy on teal, is an auto-fail on any page.

See-through white text is judged by E9, not here (its severity bands differ
from the table's never-use line). Faded hover, tap or focus states (`opacity`):
see H4. They warn on pages made before 13 Nov 2026 and fail here from then.

### E2 - Focus styles defined  [WARN]
Current: the navy ring with a white band from `gps-ai-html-design-system`
`references/components.md` 8.11 (`outline: 3px solid var(--navy); outline-offset: 3px;`
with `box-shadow: 0 0 0 3px var(--white)`), on links, buttons, form fields and
focusable `[tabindex]` elements. It shows on every GPS-AI background; the older
amber ring fails on white and teal.

```
grep -n 'focus-visible' FILE
```
Failure looks like: no focus rule; or `outline: none` applied anywhere without a
visible replacement - keyboard users lose all position feedback. An older amber
focus ring is one warning: upgrade it at the page's next edit. A ring that covers
links and buttons but not form fields or focusable `[tabindex]` elements is
also one warning.

### E3 - Email chooser has correct dialog semantics  [WARN]
Current: the chooser box carries `role="dialog"`, `aria-modal="true"` and
`aria-labelledby="em-h"` in the reference code; check none was removed.
Older: `#email-overlay` carries `role="dialog"`, `aria-modal="true"` and a name,
either `aria-label` (as the older code has it) or `aria-labelledby` pointing at
the heading id.

```
grep -n 'role="dialog"\|aria-modal\|aria-labelledby' FILE
```
Failure looks like: a chooser div with no role or name.

### E4 - Keyboard: Escape closes; focus goes in, stays in and comes back  [WARN]
Current: all of these are in the reference code: focus moves to the first
option on opening, Tab stays inside the chooser, Escape and Cancel close it,
and focus returns to the button that opened it. Report any that were removed.
Older: a document-level keydown listener closes the chooser on Escape. The older
code has no focus handling: that is covered by the single older-chooser
warning, not reported separately.
Failure looks like: no Escape handler - keyboard users are left behind the overlay.

### E5 - Decorative inline SVG is hidden from assistive tech  [WARN]
Decorative icons carry `aria-hidden="true"` (as the Block B email icon does).

```
grep -n '<svg' FILE
```
Failure looks like: a decorative SVG announced by a screen reader, or a
meaningful icon with no accessible name.

### E6 - Decorative pseudo-elements never sit above text  [AUTO-FAIL if text is obscured]
A `::before` or `::after` with `position: absolute` behind text must have an
explicit `z-index: 0` AND a parent with `isolation: isolate` - or, preferred,
be replaced with the left-border pull quote pattern (design system 8.12).

```
grep -nE '::(before|after)' FILE
```
Failure looks like: a large decorative quotation mark drawn with
`position: absolute` and no `z-index`. This is a production-confirmed failure -
it renders above the white text in Safari and some Chrome versions and is
visually silent in development.

### E7 - Body text never below 14px at any viewport  [AUTO-FAIL]
See F4 and G9. Recorded here because it is a WCAG-intent failure as well as a
type failure.

### E8 - Image and media alternatives  [WARN]
NOT DEFINED IN SOURCE - confirm with Andrew. The GPS-AI sources do not state an
alt-text standard. Apply general WCAG practice (informative images carry `alt`,
decorative images carry `alt=""`) and raise it for a ruling.

### E9 - See-through white text  [AUTO-FAIL or WARN, see below]
The rule is in `gps-ai-html-design-system` Section 4: white text on navy at
`.82` or more; on teal, on a role or sector colour, and on a gradient from
navy into one of them, solid white only (the gradient rule).

```
grep -niE "rgba?\( *255[ ,]+255[ ,]+255 *[,/]|hsla?\([^)]*100% *[,/]|#fff(fff)?[0-9a-f]{1,2}\b|opacity: *0?\.[0-9]" FILE
```
The search is deliberately wide: it finds see-through white in any colour
syntax (`rgba`, `rgb(... / 70%)`, `hsla`, eight-digit hex), colour tokens that
hold one, and `opacity` on elements. For each hit, read the enclosing rule (and
any token it feeds) to see whether it colours text and what background sits
behind it. Only text counts: see-through background tints, borders, dividers,
decoration and images are not text.

| Background | Strength | Result |
|---|---|---|
| `--navy` (or a navy card with a light tint) | `.82` or more | Pass |
| `--navy` | below `.82` and above `.62` | WARN: passes WCAG AA but sits below the house margin; raise to `.82` at the page's next edit |
| `--navy` | `.62` or below | AUTO-FAIL (near `.53` it drops below 4.5:1 on plain navy; `.62` keeps a safe margin) |
| `--teal` | anything below solid white | AUTO-FAIL (full white has no room to spare on teal) |
| a role or sector colour, or a gradient from navy into one (a briefing page's hero, call-to-action box, transformation block or regulatory banner) | anything below solid white | AUTO-FAIL (the gradient rule; the accent itself must carry white at 4.5:1, design system Section 4's role and sector table). On a page made before 13 Nov 2026, a line that still reaches 4.5:1 against the accent is one warning, fixed at the page's next edit; below 4.5:1 it fails whatever the date |

An `opacity` below 1 on an element holding white text counts as that strength.
An `opacity` on a `:hover`, `:active` or `:focus` state is judged by H4's dated rule, not here; report it once.
Report each line once, here, even when it is also C6's credential line.

Failure looks like: a footer meta line at `.45` on navy, or a label at `.7` on
the teal call-to-action band.

---

# SECTION F - TYPOGRAPHY

### F1 - Barlow is the only font  [AUTO-FAIL]
Brand font: Barlow. DM Sans is DEPRECATED and must not appear in any GPS-AI
HTML deliverable. Inter, Roboto, Arial, Helvetica and system font stacks are
equally prohibited as the primary face.

```
grep -niE "DM Sans|Inter|Roboto|Arial|Helvetica|system-ui|-apple-system|sans-serif" FILE
grep -nEo 'font-family:[^;]*' FILE | sort -u
```
Failure looks like: `font-family: 'DM Sans', sans-serif` anywhere; or Barlow
declared in `:root` but a component overriding it with something else.
`'Barlow', sans-serif` is correct - the generic fallback is expected.

### F2 - Barlow loaded correctly in `<head>`  [AUTO-FAIL if absent]
Both preconnects plus the Google Fonts stylesheet link, placed before any CSS
link or `<style>` tag. Weights 300, 400, 500, 600, 700, 800, 900 all loaded.

```
grep -n 'fonts.googleapis.com\|fonts.gstatic.com\|family=Barlow' FILE
```
Failure looks like: no font link (Barlow silently falls back to a system font);
missing preconnects [WARN]; or a weight subset such as `wght@400;700` while the
CSS uses `--fw-heavy: 800` and `--fw-black: 900` [WARN] - those weights render
as synthesised bold.

### F3 - Mono font restricted to code  [WARN]
`JetBrains Mono` via `--font-mono`, code blocks only.
Failure looks like: mono applied to body copy, labels or numerals.

### F4 - Body text at least 14px on desktop  [AUTO-FAIL]
`--fs-body: 14px` is the absolute minimum for narrative text.

```
grep -nEo 'font-size: *[0-9.]+px' FILE | sort -u
```
Failure looks like: any narrative class at 13px or below outside the two
permitted decorative tokens. `--fs-body-sm: 13px` is a desktop-only size and
must bump to 14px on mobile (see G10).

### F5 - Decorative sizes are genuinely decorative  [WARN]
`--fs-label: 10px` and `--fs-micro: 8.5px` are permitted only for pills, tags
and section labels, and must always be UPPERCASE with letter-spacing. The
About card's pillar pills (`.about-pill`) use `--fs-label` (10px) from design
system 2.5; 8.5px there is a warning.
Failure looks like: a sentence set at `--fs-micro`, or a 10px label rendered in
sentence case with no letter-spacing.

### F6 - Type scale values are the published ones  [WARN]
Display 36 · H1 28 · H2 22 · H3 18 · H4 15 · body-lg 15 · body 14 · body-sm 13 ·
caption 12 · label 10 · micro 8.5.
Failure looks like: an invented size such as 17px or 26px hardcoded in a
component rather than reached through a token or an explicit responsive
override.

### F7 - Weights and line heights from tokens  [WARN]
Weights: 400 / 500 / 600 / 700 / 800 / 900 via `--fw-*`.
Line heights: `--lh-tight` 1.15 · `--lh-heading` 1.25 · `--lh-body` 1.75 ·
`--lh-relaxed` 1.85.
Failure looks like: `font-weight: 650`, or `line-height: 1.4` hardcoded.

### F8 - Heading hierarchy matches the scale  [WARN]
Hero H1 36px/900 UPPERCASE with 1px letter-spacing · Page H1 28px/900 ·
Section H2 22px/800 · H3 18px/900 · Card H4 15px/800.
Failure looks like: an H2 set larger than the H1, or a section heading built
from a styled `<div>` with no heading element, which also breaks document
outline for screen readers.

---

# SECTION G - RESPONSIVE

The design system NAMES its breakpoints explicitly. They are fixed GPS-AI
standards and must never be modified:

```
@media (max-width: 768px)                     /* Tablet - iPads, large phones landscape */
@media (max-width: 480px)                     /* Mobile - phones portrait */
@media (hover: none) and (pointer: coarse)    /* Touch devices */
@media print                                  /* Print - always include */
```

### G1 - Viewport meta tag present  [AUTO-FAIL]
`<meta name="viewport" content="width=device-width, initial-scale=1.0">`

```
grep -n 'name="viewport"' FILE
```
Failure looks like: tag absent - every media query below is then inert on a
phone and the page renders zoomed out.

### G2 - Tablet breakpoint block present  [AUTO-FAIL]
```
grep -n 'max-width: *768px' FILE
```
Must cover at minimum: section padding, grid collapse, header and nav.
Failure looks like: no 768px block, or a 768px block containing only one rule.

### G3 - Mobile breakpoint block present  [AUTO-FAIL]
```
grep -n 'max-width: *480px' FILE
```
Must contain `body { font-size: 15px; }` and force all grids to a single column.
Failure looks like: no 480px block.

### G4 - Touch device block present  [AUTO-FAIL]
```
grep -n 'hover: *none' FILE
```
Must neutralise hover-only states and add `:active` tap feedback.
Failure looks like: block absent - hover styles stick after a tap on iOS.

### G5 - Print block present  [AUTO-FAIL]
```
grep -n '@media print' FILE
```
Must hide interactive chrome (`.site-header`, `.cta-btns`, the email chooser
(current: `.em-modal` and `.em-toast`, already in the reference CSS; older:
`#email-overlay`), tab controls), force hidden tab and accordion content to `display: block`,
reset to print-safe colours, and print URLs after links via
`a[href]::after { content: " (" attr(href) ")"; }`.
Failure looks like: no print block, or a print block that leaves accordion
bodies collapsed so the printed page loses most of its content.

Andrew's dark cards: a page using contact standards Reference 04's `.w-andrew`
or `.about-full` should carry the print rules from `gps-ai-html-design-system`
`references/responsive.md` (7.12 and the master block) that print them black on
white. Missing is a warning, not this auto-fail: printers drop dark backgrounds,
so the card's white text prints blank. Upgrade at the page's next edit.
The same warning applies to the design system's dark sections (`.insight-band`,
`.cta-section`, `.aps-section`, `.about-inner`, `.pull-quote`) and to Block B's `.r-andrew-avatar` ("AC" amber on navy prints at 2.0:1
on white): from design system 2.5 the master and minimum blocks print them black
on white.

### G6 - Breakpoint values unmodified  [AUTO-FAIL]
Only 768px and 480px. Failure looks like: 767px, 640px, 992px, or a
`min-width` mobile-first inversion introduced ad hoc.

### G7 - Container is fluid, never fixed width  [AUTO-FAIL]
`.page { width: 100%; max-width: 900px; margin: 0 auto; }`

```
grep -nE 'width: *[0-9]+px' FILE
```
Failure looks like: `.page { width: 900px; }` - breaks on every viewport
narrower than 900px.

### G8 - `overflow-x: clip` on BOTH html and body  [AUTO-FAIL]
```
grep -n 'overflow-x' FILE
```
Both selectors are required, and the value must be `clip`. `html` and `body` can
each independently create a scroll container, so setting only one is
insufficient, especially on mobile Safari. `hidden` stops the sideways wobble but
breaks a sticky (stay-at-the-top) navigation bar; `clip` stops the wobble without
that side effect (owner: `gps-ai-html-design-system`). A `hidden` line kept as
an older-browser fallback passes when the same selector also gets `clip`, either
in the same rule straight after it or in a later rule for that selector (for
example in an `@supports` block). Do not fail `clip`. Failure looks like: one
of the two present, neither, or `hidden` with no `clip` for that selector
anywhere in the file. The live Legal sector briefing
page (`gps-ai-sector-briefing-builder` master) still ships `hidden` only; it
passes until that page is next edited, and a new sector page copied from it
should switch to `clip` before it is deployed.

### G9 - Media constrained  [AUTO-FAIL]
`img, video, iframe, embed, object { max-width: 100%; height: auto; }`
Failure looks like: an image with a fixed pixel width forcing horizontal scroll
on a 375px viewport.

### G10 - Body text scales UP on mobile  [AUTO-FAIL]
`body { font-size: 15px; }` inside the 480px block, and every narrative class
(`.swot-item-text`, `.acc-body`, `.next-step-body`, `.andrew-bio`, `.stat-label`,
`.pull-quote cite`, `.how-step-text`, `.hero-intro`, `.cta-body`) bumped to 14px.
Failure looks like: no mobile font-size override at all; an override that
reduces size; or `--fs-body-sm` (13px) left at 13px on mobile. 14px is the
absolute floor at any viewport size.

### G11 - Headings scale DOWN on mobile  [WARN]
Hero H1 to 24-26px, section H2 to 20px, section label to 9.5px. Hero headline
uses `clamp()` or an explicit mobile reduction.
Failure looks like: a 36px display heading left unchanged at 375px, wrapping to
four lines.

### G12 - Grids collapse explicitly  [AUTO-FAIL]
Tablet: multi-column grids to 2 columns. Mobile: every grid to `1fr`, declared
explicitly rather than relying on `auto-fit` with `minmax()`.
Failure looks like: `repeat(auto-fit, minmax(160px, 1fr))` with no 480px
override - it produces two 180px columns on a 375px phone, too narrow to read.

### G13 - CTA buttons stack on mobile  [AUTO-FAIL]
`.cta-btns { flex-direction: column; align-items: stretch; }` in the 480px block.
Failure looks like: two buttons left side by side on a 375px screen, both
truncating their labels.

### G14 - Footer stacks on mobile  [AUTO-FAIL]
`.footer-inner { flex-direction: column; }`.
Failure looks like: a three-column footer squeezed onto a phone.

### G15 - Andrew block stacks on tablet and below  [WARN]
On role and sector briefing pages, whose own Andrew block is `.andrew-block`
(from those builders' master pages): `.andrew-block { flex-direction: column; }`
at 768px, avatar reduced to 56px then 48px (design system master block). On
pages using contact standards Reference 04's blocks, there is no such rule to
find: those blocks wrap in their own CSS, so look at them at 375px instead.
Failure looks like: the avatar and bio held in a row, crushing the bio column.

### G16 - Email chooser is a bottom sheet on mobile  [AUTO-FAIL]
Current: the reference CSS carries its own 480px block:
`.em-modal { align-items: flex-end; padding: 0; }` and `.em-box` with
`max-height: 92vh` and rounded top corners only. Check it was not removed.
Older: in the page's 480px block, `#email-overlay { align-items: flex-end; }`
and `.email-modal { width: 100%; max-width: 100%; border-radius: var(--radius-lg) var(--radius-lg) 0 0; }`.

```
grep -n 'max-width: *480px\|em-modal\|email-overlay' FILE
```
Failure looks like: a centred chooser on mobile - it sits behind the keyboard.

### G17 - Email address wraps on mobile  [AUTO-FAIL]
The Andrew block email buttons (`.w-andrew-email`, `.r-andrew-email`) carry
`overflow-wrap: anywhere` (contact standards Reference 04), so
`andrew.cooke@business-gps.com.au` breaks inside its card instead of pushing the
page wide. On role and sector briefing pages, the briefing block's
`.andrew-email-btn` carries the design system's 7.8 rules (`word-break:
break-all`, full width on phones) instead; check that on those pages.
A page using one kind of block has no rules for the other: that is not a failure.
Failure looks like: the address overflowing its container and forcing
horizontal scroll at 375px.

### G18 - Header tag hidden below 480px if it would overflow  [AUTO-FAIL where the risk exists]
`.header-tag { display: none; }` in the 480px block; shrink to 9px at 768px.
Failure looks like: a long strapline wrapping or overflowing on phones under 380px.

### G19 - Global word-break on mobile  [WARN]
`@media (max-width: 480px) { * { word-break: break-word; } }`.
Failure looks like: long unbroken strings (URLs, IDs) pushing the layout wide.

### G20 - Master responsive block used, not written from scratch  [WARN]
The build should extend design system Section 12 (or Section 12.2 for simple
pages), with class names matched to the actual components.
Failure looks like: hand-rolled responsive CSS that omits the touch and print
blocks. Look for the header comment
`GPS-AI MASTER RESPONSIVE BLOCK`.

### G21 - Viewport testing evidence  [WARN]
Confirm the page has been checked at 375px (iPhone SE) and 768px (tablet).
Failure looks like: no evidence of either check on a page about to be deployed.

---

# SECTION H - TOUCH

House minimum target size: 44 x 44px. This is stricter than WCAG 2.2 AA, whose
minimum is 24 x 24px (2.5.8); 44px is the AAA level (2.5.5). A link or button
inside a sentence is exempt, as WCAG allows: for example the email link in
Block C's footer line.

### H1 - All interactive elements at least 44px  [AUTO-FAIL]
Applies to `.btn`, `button`, `a[role="button"]`, `input[type="submit"]`,
`input[type="button"]`, `.swot-tab`, `.acc-btn`, the email chooser's options,
close and Cancel buttons (current `.em-opt`, `.em-close`, `.em-cancel`; older
`.email-opt`, `.email-cancel`), the Andrew block email buttons (`.w-andrew-email`,
`.r-andrew-email`, `.about-email-btn`), and inline email buttons that stand on
their own line (not those inside a sentence, see above).

```
grep -n 'min-height' FILE
```
Failure looks like: a button sized only by `padding: 6px 12px`, giving roughly
a 30px target; or `height: 36px` set explicitly. Note that a text link styled
as a button still needs the height - `min-height` on an inline element has no
effect, so it must also be `display: inline-flex` or `flex`.

### H2 - Primary CTA larger than the floor  [WARN]
`.btn-primary { min-height: 48px; }`, rising to 52px in the 480px block.
Failure looks like: the primary CTA at exactly 44px.

SOURCE CONFLICT: design system 7.6 and Section 9 state the primary CTA
min-height as 48px without qualification; Section 7.13 words it as "48px
preferred". Held here as WARN. The 44px floor in H1 remains AUTO-FAIL.

### H3 - Email chooser options sized for touch  [WARN]
Options at least 48px high, Cancel at least 44px: current `.em-opt` (48px in
the reference CSS) and `.em-cancel` (44px); older `.email-opt` and
`.email-cancel`. 48px matches the primary button (H2) and the member hub
template (Andrew, 11 Nov 2026). Taller passes.

Failure looks like: an option under 48px, or Cancel under 44px.

### H4 - Touch active states present, hover states neutralised  [AUTO-FAIL]
Inside `@media (hover: none) and (pointer: coarse)`: hover rules reset to their
resting appearance, and `:active` feedback defined
(`.btn-primary:active { box-shadow: inset 0 0 0 3px var(--navy); }`,
`.btn-secondary:active { border-color: var(--white); text-decoration: underline; }`,
`.swot-tab:active { background: var(--light); color: var(--navy); }`,
`.acc-btn:active { background: var(--light); }`, and the chooser options:
`.em-opt:active { background: var(--navy-lt); border-color: var(--teal); color: var(--navy); }`,
or `.email-opt:active` on older pages, and for the email button
`.btn-outline-teal:hover:not(:active) { background: none; color: var(--teal); }`
with `.btn-outline-teal:active { background: var(--teal); color: var(--white); }`).
Failure looks like: hover-only feedback, so a tap produces no visible response,
or a hover style that latches after the tap. The current Reference 02 CSS ships
no touch block for its options; the design system's master and minimum
responsive blocks (G20) supply the `.em-opt` hover reset and `:active` rule.
If the page lacks these two `.em-opt` rules, that alone is a warning, not this
auto-fail.
States keep their contrast (design system 2.5, Section 4): an `opacity` below 1
on a `:hover`, `:active` or `:focus` rule for an element holding text can fade
that text below AA (the amber button at 0.82 is 3.8:1; white at 0.85 on teal is
4.0:1), and the design system bans it. On a page made before 13 Nov 2026 (the
design system 2.4 master block shipped these fades) it is one warning, fixed at
the page's next edit; AUTO-FAIL under E1 from then. Fix with the ring, underline
or solid tint above.

### H5 - Touch block re-asserts the 44px floor  [WARN]
The touch media block should restate `min-height: 44px` for
`.swot-tab, .acc-btn, .btn-primary, .btn-secondary, .btn-outline,
.btn-outline-teal, .andrew-email-btn, .em-cancel`, as the master block's touch
block does (design system Section 12); on older pages, `.email-cancel` too.
`.andrew-email-btn` in that list is the role and sector briefing pages' own
Andrew block button; Reference 04's Andrew block buttons carry their own 44px.
Check only the classes the page uses. The minimum block (Section 12.2) has no
floor list, so on a simple page built from it, H1 alone governs size. It must
not lower the chooser options below 48px: that is an H3 fail.
Failure looks like: the floor set only at 768px, leaving a 900px touch device
below target size.

### H6 - Tap-friendly tab and accordion controls  [WARN]
`.swot-tab` at 768px: `min-height: 44px`, centred via flex, `flex: 1 1 auto`.
At 480px: 2 x 2 grid, `min-height: 44px`. `.acc-btn`: 52px at 768px, 56px at 480px.
Failure looks like: tabs left as inline text links with no height.

### H7 - No fixed pixel heights on interactive elements  [WARN]
Use `min-height`, never `height`, so labels can wrap without clipping.
Failure looks like: `height: 44px` on a button whose label wraps to two lines on
a phone.

---

## MODE 1 REPORT LINES

```
HTML:   [A] Constants  [B] Tokens  [C] Andrew  [D] CTA
        [E] Accessibility  [F] Typography  [G] Responsive  [H] Touch
```

Rank REQUIRED FIXES in this order:
token/variable errors -> amber-on-white -> font violations -> mobile breakpoints
-> touch targets -> contact errors -> CTA order -> accessibility.

Status is READY TO DEPLOY only when zero AUTO-FAIL items remain.
