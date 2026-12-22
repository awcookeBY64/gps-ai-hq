# Reference 06 - GPS-AI Defaults

The single source of truth for GPS-AI's Mailchimp constants and
conventions: audience, data centre, environment variable names, tags,
merge fields, the app code register and Journey defaults. Contact details
come from `gps-ai-contact-and-cta-standards` and brand colours from
`gps-ai-html-design-system`; the copies in Section 1 are for reference
only, and the owning skills win if they differ.

---

## Contents
1. SECTION 1 - CONSTANTS
2. SECTION 2 - TAG NAMING CONVENTION
3. SECTION 3 - THE AI & BUSINESS NEWSLETTER TAG (AUTHORITATIVE)
   3A. Email order: the series, then the welcome, then the newsletter
4. SECTION 4 - CONTACT AND CTA STANDARDS
5. SECTION 5 - VOICE AND TONE
6. SECTION 6 - UTM STANDARD
7. SECTION 7 - COMPLIANCE DEFAULTS

---

## SECTION 1 - CONSTANTS

```
MAILCHIMP_LIST_ID        = 26ac9983ae
MAILCHIMP_SERVER         = us6
MAILCHIMP_API_BASE       = https://us6.api.mailchimp.com/3.0
MAILCHIMP_API_KEY_ENV    = MAILCHIMP_API_KEY
MAILCHIMP_LIST_ID_ENV    = MAILCHIMP_LIST_ID
MAILCHIMP_DC_ENV         = MAILCHIMP_DC
MAILCHIMP_AUTH_PATTERN   = Basic base64(anystring:${API_KEY})

NEWSLETTER_TAG           = ai-business-newsletter

ANDREW_EMAIL             = andrew.cooke@business-gps.com.au
ANDREW_NAME              = Andrew Cooke
ANDREW_TITLE             = Founder & Managing Director, GPS-AI
ANDREW_LOCATION          = Bunbury / Perth, Western Australia

CALENDLY_URL             = https://calendly.com/growth-and-profit/gps-ai-discovery-session
WEBSITE                  = https://gps-ai.com.au

BRAND_NAVY               = #1F3864
BRAND_TEAL               = #007C8A
BRAND_AMBER              = #F5A623

DEFAULT_REENTRY_MIN_WAIT = 5 minutes
DEFAULT_WAIT_BETWEEN     = 1 week
DEFAULT_EMAIL_COUNT      = 3
DEFAULT_FIRST_SCHEDULE   = Every day as soon as possible
```

The API key must end in `-us6` to match the datacenter. A key ending in
any other suffix means the audience is not on us6 and the function base
URL must be updated.

**Corrected 18 August 2026 - `MAILCHIMP_API_KEY_ENV` was wrong.** This file
previously listed `MC_API_KEY` as the standard Netlify environment variable
name. That value does not match what any current subscribe.js template
actually reads (`process.env.MAILCHIMP_API_KEY`) - it caused a real,
confirmed production failure on the Knowledge Vault Audit build (the
function logged `Missing Mailchimp env vars` because the Netlify dashboard
had been set up using this file's old guidance). Always set exactly these
three Netlify environment variable names, scoped to **Functions**:
`MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID`, `MAILCHIMP_DC`. If any build ever
needs a genuinely different variable name, that's a deviation from this
default and must be called out explicitly to Andrew, not silently assumed.

---

## SECTION 2 - TAG NAMING CONVENTION

All GPS-AI tags follow:

- **lowercase only** (Mailchimp is case-sensitive; mixed case creates
  parallel tags)
- **hyphens as separators** (never underscores, never spaces)
- **category prefix** identifying the tag's purpose
- **no trailing punctuation**

### Category prefixes

| Prefix | Purpose | Example |
|---|---|---|
| `source-` | Attribution - where contact came from | `source-strategy-health-check` |
| `exp-` | Experiment assignment | `exp-client-correspondence` |
| `[appcode]-` + band | Diagnostic band (standard bands) | `kva-aligning`, `kva-proving`, `kva-scaling` |
| `in-` | Status during a flow | `in-active-followup` |
| `converted-` | Conversion event | `converted-discovery-booked` |
| (no prefix) | Universal flags | `ai-business-newsletter` |

### Pre-creation list for every new Journey

- [ ] Trigger tag (usually `source-[product]`)
- [ ] Band/segmentation tags used by the Journey
- [ ] `ai-business-newsletter` (create once, reuse forever)

### Band/tier tags MUST carry the app's prefix - never bare

New builds use `[appcode]-aligning`, `-proving` and `-scaling`, with the code
reserved in Section 2A. Older apps keep the prefix recorded for them in the
register (for example `shc-band-` or `kva-risk-`). The prefix rule
was missed on a real build (Knowledge Vault Audit, initially shipped tags as
bare `risk-critical` / `risk-highRisk` / etc. with no product prefix) -
confirmed 18 August 2026. When multiple GPS-AI apps share one Mailchimp
audience (the norm - see Section 2A below), a bare `risk-{tier}`-style tag
gives no way to tell which diagnostic produced it, and a contact who takes
two diagnostics ends up with an ambiguous mix of tags from both. Always
derive the tag from the app's own short code, e.g. `kva-risk-critical` for
Knowledge Vault Audit, `wsr-risk-critical` for a future Workslop Risk Meter -
never the bare band/tier name alone.

**Band/tier tag exclusivity is also mandatory.** A contact's band/tier tag
must reflect only their most recent result for that diagnostic - not every
tier they've ever scored. On every submission, explicitly set the tag for
the current result to `active` AND every other possible tier tag for that
same diagnostic to `inactive`, even if the contact doesn't currently have
those other tags (setting a tag inactive that a contact doesn't have is a
harmless no-op). Pattern 1 below does this in two calls: clear the source
and every band, then apply the source and the current band. A single call
that never clears the source tag stops a retest from restarting the
Journey. Confirmed as a real gap
on Knowledge Vault Audit: repeat test submissions with different results
left the contact carrying every tier tag simultaneously
(`risk-highRisk` + `risk-watchlist` + `risk-controlled` all active at once),
because the original code only ever activated the current tag and never
deactivated the others. See Pattern 1 in Section 3 and
`assets/subscribe-js-snippet.js`.

### 2A - Merge fields also need per-diagnostic namespacing, not just tags

If a diagnostic-type build stores its score/tier as Mailchimp merge fields
(`gps-ai-lead-magnet-builder` Reference 09 Section I - diagnostic-type lead
magnets and standalone diagnostic apps both do this), those merge field
names must ALSO be namespaced per diagnostic - never generic `SCORE`/`TIER`.
Confirmed as a real gap 18 August 2026: with generic field names, a contact
who takes a second diagnostic in the series silently overwrites the first
diagnostic's stored score/tier, because both diagnostics were writing to
the exact same two merge fields on the exact same shared audience.

**Convention:** `{APPCODE}SCORE` and `{APPCODE}TIER` (Mailchimp merge tags
are uppercase, ≤10 characters) - e.g. `KVASCORE`/`KVATIER` for Knowledge
Vault Audit. Pick a short (2-4 letter) code per app when it's built, record
it here or in the app's own subscribe.js header comment, and never reuse
another app's code. `COMPANY` (or any other genuinely contact-level, not
diagnostic-result field) does not need namespacing - only fields that hold
a specific diagnostic's *result*.

**App code register (AI Deskilling Series, shared audience `26ac9983ae`)** -
check here before picking a new code, and add to this table when a new
app's code is confirmed, so no two apps in the series ever collide:

| App | Short code | Tag prefix | Merge fields | Status |
|---|---|---|---|---|
| 03 - Institutional Knowledge Risk (Knowledge Vault Audit) | `kva` | `kva-risk-` | `KVASCORE` / `KVATIER` | Live (v11) |
| 01 - Productivity Paradox | *(unassigned)* | - | - | Not yet built to this standard |
| 02 - Skills Debt Diagnostic | *(unassigned)* | - | - | Not yet built to this standard |
| 04 - The Workslop Problem | *(unassigned)* | - | - | Not yet built to this standard |
| 05 - Who Is Most at Risk | *(unassigned)* | - | - | Not yet built to this standard |
| 06 - The Training Gap | *(unassigned)* | - | - | Not yet built to this standard |
| 07 - Master Diagnostic | *(unassigned)* | - | - | Not yet built to this standard |

---

## SECTION 3 - THE AI & BUSINESS NEWSLETTER TAG (AUTHORITATIVE)

Every contact entering any GPS-AI Journey built with this skill must
receive `ai-business-newsletter`. This enables the newsletter nurture
strategy across the broadest qualified audience.

**Standing override, GPS-AI sites** (the templates): the site adds the
newsletter tag only when `registration.newsletter` is `true` in
`site.json`, because newsletter consent there shares the registration
tick box and waits for Andrew's legal check. Rehearsal sites keep it
off. Do not add Pattern 2 to a site's Journey to work around the switch.

### Implementation patterns

**When the tag is added** depends on the email order (Section 3A): a
sign-up with its own follow-up series gets `welcome-hold` at sign-up and
the newsletter tag only at the end of the welcome (Pattern 4). Pattern 1
below (newsletter tag at sign-up) is now only for a form with no series
of its own.

**Pattern 1 - Upstream function (a form with no follow-up series of its own)**

In `subscribe.js`, include the tag in the Step 3 active tag application
but NOT in Step 2 clearing:

```javascript
const SOURCE_TAG = 'source-[product-slug]';
const BAND_TAGS = {                              // standard GPS-AI bands, app-prefixed
  aligning: '[appcode]-aligning',
  proving:  '[appcode]-proving',
  scaling:  '[appcode]-scaling',
};
const NEWSLETTER_TAG = 'ai-business-newsletter';
const ALL_BAND_TAGS = Object.values(BAND_TAGS);

// Step 2: clear band + source (NOT newsletter or diagnostic-taken - they persist)
const clearTags = [
  ...ALL_BAND_TAGS.map(name => ({ name, status: 'inactive' })),
  { name: SOURCE_TAG, status: 'inactive' },
];

// Step 3: apply source + current band + newsletter + diagnostic-taken
const applyTags = [
  { name: SOURCE_TAG,         status: 'active' },
  { name: NEWSLETTER_TAG,     status: 'active' },   // ← GPS-AI requirement
  { name: 'diagnostic-taken', status: 'active' },
  // only a recognised band; an undefined tag name makes Mailchimp reject the
  // whole call, so the source tag never lands and the Journey never starts
  ...(BAND_TAGS[band] ? [{ name: BAND_TAGS[band], status: 'active' }] : []),
];
```

**Critical:** `NEWSLETTER_TAG` is in `applyTags` but NOT in `clearTags`.
Clearing it would make the Journey trigger re-fire every time a contact
reruns a diagnostic - wrong behaviour, because the newsletter tag is a
separate concern from diagnostic-specific flow state.

Illustration: `assets/subscribe-js-snippet.js`. The full tested function, which this pattern must always match, is `netlify-diagnostic-app-builder` `assets/subscribe-diagnostic.js`.

**Pattern 2 - Journey action step (for form/webhook-fed Journeys)**

In the Journey builder, immediately after the trigger:

1. `+` → Action → Update contact → Add tag
2. Tag: `ai-business-newsletter`
3. Save

Flowchart:
```
Trigger: Contact tagged [source-xxx]
  ↓
Action: Add tag [ai-business-newsletter]
  ↓
Email 1 → Wait → Email 2 → Wait → Email 3
```

**Pattern 3 - Manual audit (fallback, not recommended)**

Only for edge cases where Patterns 1 and 2 are infeasible. Document and
audit weekly.

### Pattern selection by source type

| Source | Pattern |
|---|---|
| Netlify function with its own follow-up Journey (GPS-AI diagnostics, gates) | 4 (Section 3A) |
| Netlify function with no follow-up Journey of its own | 1 |
| Mailchimp embedded form | 2 |
| Zapier webhook | 1 (inside Zap) or 2 |
| Manual tag application | 2 |
| CSV import | Apply during import + Pattern 2 as safety |

### Verification (non-negotiable)

Mode D testing must confirm `ai-business-newsletter` is applied to the
test contact alongside the source-specific tag (Patterns 1 and 2), or,
under Pattern 4, that `welcome-hold` is there at sign-up and the
newsletter tag arrives at the end of the welcome. If absent, the Journey
is not ready to activate.

### 3A. Email order: the series, then the welcome, then the newsletter

Andrew, 18 Dec 2026. A contact who signs up through something with its
own follow-up series (a diagnostic, toolkit or other lead magnet
Journey) gets, in this order:

1. **The series**: the sign-up's own Journey, starting at once (SKILL.md rule 8).
2. **The GPS-AI welcome**: "#1 - GPS-AI, Welcome - Immediate" and the
   "Welcome new contacts" Journey (id 8049), or whatever replaces them.
3. **The AI & Business Growth Newsletter**.

**Pattern 4 - hold, release, then newsletter**

| Step | Who does it | What |
|---|---|---|
| Sign-up | The form's function (`subscribe.js` Step 3) | Adds the source tag and `welcome-hold`. Never `ai-business-newsletter`. `welcome-hold` is never in the clear list |
| End of the series | The series Journey's last step | Removes `welcome-hold`, adds `welcome-ready` |
| Welcome | The welcome Journey | Starts on `welcome-ready` (as well as its usual start); each contact enters once only; a contact who already has `ai-business-newsletter` skips the welcome emails; last step adds `ai-business-newsletter` |
| Welcome that starts on joining the audience | Its first steps | A wait of at least 10 minutes (the form adds tags a few seconds after the contact joins), then If/Else: has `welcome-hold` → leave |

Pre-create `welcome-hold` and `welcome-ready` once (Section 2 naming:
universal flags, no prefix). The trigger tag, `welcome-ready` and the
newsletter tag must all differ (circular logic check, Reference 02).

**One-time welcome set-up (not yet done, 18 Dec 2026).** The welcome
Journeys change once, as in the table, with Andrew's yes: it changes the
welcome for every GPS-AI sign-up. Step 1 is finding the "#1" automation
(SKILL.md, Known open problem). Check in the builder that each step
(entry once, If/Else on a tag, a start on a tag) is possible before
changing anything; if one isn't, stop and bring Andrew the options.
Record what was done here and in the change log. First needed for the
Last Mile Journeys A and B (P26-070, by 5 Feb 2027). Until it is done,
sign-ups still get the immediate welcome alongside their series.

**Counting emails.** The welcome emails count towards the sending rule
(no more than 2 a week to newsletter readers,
`gps-ai-contact-and-cta-standards` Section 6) once the contact is a
reader; plan the welcome's waits so the series, welcome and first
newsletter don't bunch up.

**Live forms.** New forms use Pattern 4 from 18 Dec 2026. The Last Mile
Scorecard (`lms`) and the Last Mile hub already leave the newsletter tag
out but need `welcome-hold` added (P26-070 task). Older forms that add
the newsletter tag at sign-up keep it until their next change; then move
them to Pattern 4 if they have a series of their own.

**Test (Mode D).** At sign-up: source tag and `welcome-hold`, no
newsletter tag, no welcome email. At the series' end: `welcome-ready`
added, `welcome-hold` removed, welcome email arrives. At the welcome's
end: `ai-business-newsletter` added. A retake by someone who already
had the welcome must not send it again.

---

## SECTION 4 - CONTACT AND CTA STANDARDS

`gps-ai-contact-and-cta-standards` owns these values (Section 1's copies are for reference only). Never paraphrase:

- `andrew.cooke@business-gps.com.au` - never `andrew@gps-ai.com.au`,
  `andrew@business-gps.com.au`, or `a.cooke@...`
- Calendly URL must be `gps-ai-discovery-session` exactly
- `growthandprofit.com.au` is the old domain - never use

### Primary CTA (always Calendly)

```html
<a href="https://calendly.com/growth-and-profit/gps-ai-discovery-session"
   target="_blank" rel="noopener noreferrer">
  Book a Discovery Session →
</a>
```

### CTA copy rules

- Context-specific, not generic ("Book a Strategy Health Check
  conversation" not "Contact us")
- Action verb + specific outcome
- "Learn More" and "Click Here" are banned

### Email sign-off (every Journey email)

Andrew signs off as andrew-voice says ("Warm regards," then "Andrew" by default), and under it every Journey email carries the same three-line sign-off, before any P.S.:

1. `Andrew Cooke · ` and the short title
2. The **Short** bio form from `gps-ai-contact-and-cta-standards` Section 2, whole, on one line (Andrew, 12 Nov 2026)
3. The email and website, joined with ` · `

This file keeps no copy, because copies drift. In a draft, put `{{ANDREW_SIGNOFF}}` on a line of its own where the sign-off goes, then fill it from the contact skill:

```
python3 scripts/fill_signoff.py DRAFT.md      # fills every marker in the draft
python3 scripts/fill_signoff.py --print        # shows the current sign-off
```

If the script stops (it fills nothing when it cannot read the contact skill), copy the three lines by hand from the contact skill, never from memory or an older email. Credentials appear once per email, in the sign-off; the credential list never repeats in the body (a passing mention of his experience in his own words is fine). Use the Summary "About Andrew Cooke" form (the only form with his phone number) only when Andrew asks for a full signature.

---

## SECTION 5 - VOICE AND TONE

- **Direct** - names things plainly, no softening for comfort
- **Specific** - concrete examples over abstractions
- **Warm but unflinching** - care about the reader; don't avoid hard truths
- **Australian without caricature** - "that's the work", "right across
  Australia"; not slang-heavy
- **Concise** - every sentence earns its place

### Email-specific rules

- Plain text or near-plain HTML - heavy templates reduce authenticity
  and deliverability
- First-person from Andrew ("I", "my") - no corporate "we"
- P.S. always earns its place (often the most-read line)
- No emojis unless the reader initiated them (audience is business
  leaders, not consumer B2C)

---

## SECTION 6 - UTM STANDARD

All GPS-AI Journey UTMs follow:

```
utm_source   = mailchimp
utm_medium   = email
utm_campaign = [journey-specific-slug]
utm_term     = [short-product-identifier]
utm_content  = email-[N]-[purpose-slug]
```

Example - Strategy Health Check follow-up:
```
utm_campaign = strategy-health-check-followup
utm_term     = shc
utm_content  = email-1-reframe | email-2-diagnosis-trap | email-3-direct-ask
```

Rules:
- Lowercase + hyphens only
- `utm_campaign` must be unique per Journey (GA4 attribution depends on it)
- `utm_term` short (2-6 chars), stable across sequence
- `utm_content` differs per email, format `email-[N]-[purpose]`

---

## SECTION 7 - COMPLIANCE DEFAULTS

| Item | Default |
|---|---|
| Opt-in model | Single opt-in (Australian Spam Act 2003 compliant) |
| Unsubscribe honour time | Immediate (Mailchimp default) |
| Physical address in emails | Required - set in Audience settings |
| Sender identification | The From name in `gps-ai-contact-and-cta-standards` Section 1, visible (SKILL.md rule 10) |
| Data retention | Until unsubscribe or 24 months inactive |

**Legal boundary:** unsubscribed contacts **must never** be
re-subscribed: a statutory boundary under the Spam Act 2003. Archived
contacts can be asked back to Subscribed by an explicit PATCH, but an
archived contact who had unsubscribed stays unsubscribed (Mailchimp
refuses), and the function must treat that answer as an opt-out, not
retry it. A "Non-subscribed" contact (API status `transactional`) who
signs up through a form with a consent line is PATCHed to Subscribed the
same way (fresh, express consent; Andrew, 18 Dec 2026): `status_if_new`
never subscribes an existing contact, so without that step the Journey
can never email them. Cleaned (bounced) contacts are treated as opted
out, never re-added. On GPS-AI sites the template's rules are in
`gps-ai-website-integrations` `references/mailchimp-wiring.md` ("Who
gets emails"), including the logged gap for unsubscribes made by import
or by hand.
