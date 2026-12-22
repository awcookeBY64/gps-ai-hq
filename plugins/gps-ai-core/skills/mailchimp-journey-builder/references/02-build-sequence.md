# Reference 02 - Build Sequence

Load for Mode A execution, after Reference 01 prerequisites audit returns
PROCEED. Six phases, executed in order.

---

## Contents
1. PHASE 1 - JOURNEY CREATION AND TRIGGER
2. PHASE 2 - NEWSLETTER TAG HANDLING
3. PHASE 3 - EMAIL STEPS
4. PHASE 4 - EXIT CONDITIONS (OPTIONAL)
5. PHASE 5 - PRE-LAUNCH REVIEW
6. PHASE 6 - ACTIVATION AND MONITORING
7. ANTI-PATTERNS - CHECK AT EVERY SAVE

---

## PHASE 1 - JOURNEY CREATION AND TRIGGER

**1.1 Create** Automations → Customer Journeys → Create Journey → Build
from scratch. Name per kick-off sheet format:
`[Product] - [Purpose] (vN)`. Select audience `26ac9983ae`.

**1.2 Configure trigger**
- Trigger type: **Contact tagged**
- Tag: select exact trigger tag (must already exist - if it doesn't,
  stop and create it in Audience → Tags first)

**1.3 Entry rules - the three critical settings**

| Setting | Required | Why |
|---|---|---|
| Filter who can enter | **Empty** | Any filter silently blocks eligible contacts |
| Re-entry | **Enabled** | Without this, contacts can only enter once ever |
| Minimum re-entry wait | **5 minutes** | Prevents double-sends, allows same-day retesting |

---

## PHASE 2 - NEWSLETTER TAG HANDLING

Every GPS-AI Journey must apply `ai-business-newsletter`. Pattern choice
is documented in the kick-off sheet. Exception: a GPS-AI site with its
newsletter switch off (SKILL.md rule 3); do not add the tag in the Journey.

**Pattern 4 (a sign-up with its own series, the default for new builds;
SKILL.md rule 11):** verify `subscribe.js` adds `welcome-hold` and not the
newsletter tag; make the Journey's last step remove `welcome-hold` and
add `welcome-ready`. Do not add the newsletter tag in the series: the
welcome adds it. Check the one-time welcome set-up is done
(`references/06-gps-ai-defaults.md` Section 3A); if not, it comes first,
with Andrew's yes.

**Pattern 1 (Netlify-fed, preferred):** verify `subscribe.js` already
applies the tag in its Step 3 (see `assets/subscribe-js-snippet.js`). If
present → skip to Phase 3. If absent → fix the function first; this is
an upstream task, not a Journey build task.

**Pattern 2 (form/webhook-fed):** add an Action step immediately after
the trigger: `+` → Action → Update contact → Add tag →
`ai-business-newsletter`. Flowchart should read:
`Trigger → Tag action → (next)`.

**Circular logic check:** the trigger tag and the newsletter tag must
be different strings. If they collide, you create a re-entry loop.

Full patterns + code: `references/06-gps-ai-defaults.md` §3.

---

## PHASE 3 - EMAIL STEPS

Build one at a time. Complete all sub-steps before moving to the next.

**3.1** Add step: `+` → Send email. Internal step name:
`[Product] [N] - [Short subject hint]`.

**3.2 To & From**
- To: default (contact's email from audience)
- From name + from-email: consistent across whole sequence, on
  authenticated domain
- Reply-to: monitored inbox

**3.3 Subject + Preview text**
- Subject ≤50 chars
- Preview text ≤90 chars, complements subject, never a repeat

**3.4 Schedule** - **"Every day as soon as possible"** for the first
email. Subsequent emails same (wait steps control timing). Never
"Send during business hours" unless the business specifically requested it.

**3.5 Paste content** - click Edit Email Content. Paste drafted body.
For GPS-AI: use plain text or near-plain template.

**Merge tag verification:** Ctrl+F for `FNAME`. Replace every bare
`*|FNAME|*` with:
```
*|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*
```

For clone or modify modes: also Ctrl+F the OLD product name and replace
every instance with the NEW product name. Leftover references are the
most common clone bug.

**3.6 GA tracking** - Edit → Tracking. Verify `Track with Google Analytics`
ticked. Expand every UTM parameter with the `^` chevron (the panel
collapses values visually when scrolled - always expand to confirm):

- `utm_source` → `mailchimp`
- `utm_medium` → `email`
- `utm_campaign` → Journey-specific (e.g. `strategy-health-check-followup`)
- `utm_term` → product short identifier (e.g. `shc`)
- `utm_content` → **per-email**, see §3.7

**3.7 `utm_content` handling** - Mailchimp's Journey email tracking panel
exposes `utm_content` in some account versions but not all. Check:

- **If the field is visible in the tracking panel:** set per email
  (`email-1-reframe`, `email-2-diagnosis-trap`, `email-3-direct-ask`)
- **If not (common fallback):** close the tracking panel, open Edit
  Email Content, find the primary conversion link (Calendly), and
  replace its URL with the hardcoded version:

```
https://calendly.com/growth-and-profit/gps-ai-discovery-session?utm_content=email-1-reframe
```

Mailchimp appends its four Journey-level UTMs with `&` automatically,
so the final URL a clicker hits contains all five parameters in any
order. GA4 parses them all.

**If Mailchimp's link editor strips the query string on save:** paste
the full URL as plain text in the email body instead of as a styled
link. Mailchimp usually preserves plain-text URLs unchanged. Ugly but
reliable.

**3.8 Close email**, return to flowchart. Verify green check indicator
on the step.

**3.9 Add wait step** (if not last email): `+` → Wait → duration per
kick-off sheet (GPS-AI default: 1 week). **Double-check the unit** -
"7 hours" vs "7 days" is a common slip.

**3.10 Repeat 3.1-3.9** for each remaining email. Work serially; don't
batch. Finishing each completely before moving on prevents context-switch
errors.

---

## PHASE 4 - EXIT CONDITIONS (OPTIONAL)

If kick-off sheet specifies exit conditions beyond "complete all emails":

- **Goal-based:** Journey settings → Goals → add goal ("Contact visited
  [Calendly URL]"), action = End Journey
- **Tag-based:** check step at start of each email - "if contact has
  `converted-discovery-booked`, skip"
- **Reply-based:** enable "End Journey if contact replies" if your
  Mailchimp plan supports it

Full Calendly exit patterns: `references/07-calendly-integration.md` §6.

---

## PHASE 5 - PRE-LAUNCH REVIEW

**5.1** Click **Review** / **Check Journey** at the top. Fix every
warning Mailchimp surfaces.

**5.2 Flowchart sanity check** - walk top-to-bottom. Expected structure:
`Trigger → [Tag action if Pattern 2] → Email 1 → Wait → Email 2 → Wait
→ Email 3 → End`. No orphaned nodes, no accidental branches, no
dangling waits.

**5.3 Run the full Mode D verification** from
`references/04-testing-protocol.md` - four-point check, merge tag
verification, UTM verification, multi-device check. **Do not activate
until Mode D verdict is GREEN.**

---

## PHASE 6 - ACTIVATION AND MONITORING

**6.1** Click **Turn On** / **Start Sending**.

**6.2 VERIFY THE GREEN ACTIVE BADGE.** Visual check on the Journey
overview. If it shows Draft or Paused, the Journey accepts triggers
silently and sends nothing. The badge is the only reliable proof.

**6.3 Real end-to-end test** - immediately after activation, before
walking away. Submit via the real capture mechanism (not manual tag
application). Run the Mode D four-point check from
`references/04-testing-protocol.md`. First email must arrive within
1-2 minutes.

**6.4 Monitoring schedule**
- 24h: Journey report - Total started reflects traffic
- 48h: bounce rate <2%, spam complaint rate <0.1%
- 7d: GA4 click data flowing under correct campaign name
- Week 2: compare click rates across emails - which is doing the work

**6.5 Document the build.** Journey name, trigger tag, audience, UTM
campaign, activation date, key decisions. Mailchimp has no version
history; this is the only source of truth for future Mode C edits.
Use `assets/change-log-template.md`.

---

## ANTI-PATTERNS - CHECK AT EVERY SAVE

Never do these. Each appears below because it has actually shipped to
production and broken something.

### In Journey build

- Trigger filter / segment condition on entry (silently blocks contacts)
- Disabled re-entry (one-shot-ever, breaks retesting)
- First email schedule set to "during business hours" for a trigger-
  driven follow-up (adds unexpected delay)
- Generic campaign name ("Follow-up Sequence", "Newsletter 1") - GA4
  attribution depends on specificity
- Bare `*|FNAME|*` without IF/ELSE fallback
- Same trigger tag as a source Journey when cloning (#1 clone failure)
- Activating without visually confirming green Active badge

### In content

- Bare `mailto:` links in GPS-AI emails (use styled CTAs to Calendly
  primary, email secondary)
- Subject line copy-pasted from another Journey without rewriting
- Hard-coded "Hi Andrew," or placeholder names that will ship
- Leftover references to the OLD product inside a cloned email body

### In testing

- Testing by manually applying the tag in Mailchimp (bypasses upstream
  function, hides bugs in the three-step subscribe pattern)
- Trusting "delivered" status alone (always check inbox AND spam folder)
- Test email that was previously permanently deleted from Mailchimp
  (API blocks re-import forever)
- Plus-alias test email (`name+test@gmail.com` handled inconsistently)
