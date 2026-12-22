# Reference 01 - Prerequisites

Load before opening Mailchimp's Journey builder. Every item must be
confirmed READY, created now, or explicitly marked OUT-OF-SCOPE with user
acknowledgement. Half of all Journey failures trace to a prerequisite that
wasn't ready.

**Pair with:** `assets/kickoff-worksheet.md` (blank intake template) and
`scripts/validate_prerequisites.py` (takes the filled worksheet as JSON,
returns category-by-category status).

---

## Contents
1. SECTION 1 - KICK-OFF WORKSHEET
2. SECTION 2 - THE 10 CATEGORIES
3. SECTION 3 - AUDIT OUTPUT

---

## SECTION 1 - KICK-OFF WORKSHEET

Copy `assets/kickoff-worksheet.md` and fill it with the user. If any
required field is unanswerable, stop and resolve before proceeding.

The worksheet captures: Journey name · purpose · audience scope · trigger
mechanism · email count & timing · CTA destination · UTM campaign name ·
exit condition · `ai-business-newsletter` tag pattern · compliance basis ·
blockers.

---

## SECTION 2 - THE 10 CATEGORIES

Work through in order. Each depends only on earlier categories.

### 1. Strategic decisions

- [ ] Journey **purpose** - one sentence, specific outcome for specific
      contact type (not "follow up with leads")
- [ ] Target contact definition - who enters, who explicitly does not
- [ ] Success metric + numeric target, decided before launch
- [ ] Exit conditions (clicked CTA, replied, completed, unsubscribed)
- [ ] Relationship to other Journeys - any overlap documented

### 2. Upstream capture

- [ ] Traffic source(s) identified
- [ ] Capture mechanism live and tested
- [ ] **If Netlify function:** deployed, `MAILCHIMP_API_KEY` /
      `MAILCHIMP_LIST_ID` / `MAILCHIMP_DC` all set (exact names - a wrong
      env var name, e.g. the retired `MC_API_KEY`, is a confirmed real
      cause of "Missing Mailchimp env vars" failures), three-step
      Mailchimp pattern implemented (PUT → PATCH if archived → clear
      tags → apply tags), `ai-business-newsletter` in `applyTags`
      (see `assets/subscribe-js-snippet.js`)
- [ ] Form field → merge field mapping documented
- [ ] Junk data handling: FNAME three-attempt strategy, archived contact
      PATCH, permanently-deleted error path

### 3. Mailchimp audience

- [ ] Audience ID confirmed (GPS-AI: `26ac9983ae` on `us6`)
- [ ] Required merge fields exist: EMAIL, FNAME, plus any custom fields
      this build sends - Mailchimp silently drops writes to non-existent
      fields. If this is a diagnostic-type build storing a score/tier,
      those fields must be namespaced per app (`{APPCODE}SCORE` /
      `{APPCODE}TIER`, e.g. `KVASCORE`/`KVATIER`) - never generic
      `SCORE`/`TIER` - see `references/06-gps-ai-defaults.md` §2A and the
      app code register there. Reserve/record this app's code before
      creating the fields.
- [ ] `LNAME` and `FNAME` confirmed **not** Required on this audience,
      unless this build genuinely collects a last name. Confirmed real
      cause of a production failure: a Required `LNAME` blocked every
      merge-field PATCH on an *existing* contact (new-contact creation
      wasn't blocked the same way, which is why it can look like the
      app "mostly works"). Check Audience → Settings → Audience fields
      and merge tags - the "Required" toggle, not the field's existence.
- [ ] Tags pre-created (naming convention: `references/06-gps-ai-defaults.md` §2):
      trigger tag, source tag, segmentation/band tags (app-code-prefixed,
      §2A), `ai-business-newsletter`
- Newsletter items above do not apply to a GPS-AI site with its newsletter
  switch off (SKILL.md rule 3). `scripts/validate_prerequisites.py` will
  still report them as BLOCKED there: that answer is expected, not a fault.

### 4. Sending infrastructure

- [ ] Sending domain authenticated: SPF, DKIM, DMARC all verified green
- [ ] From-name, from-email, reply-to decided and consistent across sequence
- [ ] Physical mailing address present in Audience settings (legally
      required; blocks send if missing)
- [ ] Audience hygiene: bounces suppressed, spam complainers removed

### 5. Content

- [ ] All email copy drafted **outside** Mailchimp (don't write in the
      editor - it's slow and error-prone)
- [ ] Per email: subject (≤50 chars), preview text (≤90 chars, not a
      repeat of subject), opening greeting with merge tag, body,
      sign-off (`{{ANDREW_SIGNOFF}}`, filled by `scripts/fill_signoff.py`),
      then any P.S.
- [ ] Merge tag fallbacks prepared: every `*|FNAME|*` becomes
      `*|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*`
- [ ] Visual design decided: template choice (plain/simple/rich HTML;
      GPS-AI default is near-plain for authenticity)
- [ ] Every CTA link: destination confirmed live, button copy decided,
      UTM strategy decided

### 6. Sequencing

- [ ] Number of emails (GPS-AI default: 3 for follow-up)
- [ ] Timing between emails (GPS-AI default: 1 week)
- [ ] First email schedule: "Every day as soon as possible"
- [ ] Timezone handling decided
- [ ] Exit triggers defined

### 7. Analytics

- [ ] GA4 measurement ID known
- [ ] Mailchimp → GA connection verified ("Connected" badge in tracking
      panel)
- [ ] UTM scheme per `references/06-gps-ai-defaults.md` §6
- [ ] **Calendly attribution decided:** trust Mailchimp clicks (v1) or
      set up Calendly → GA4 integration (see `references/07-calendly-integration.md`)
- [ ] Fallback plan for `utm_content` hardcoding if Mailchimp's Journey
      email tracking panel doesn't expose it (common)

### 8. Compliance

- [ ] Consent basis documented for every contact
- [ ] Regional compliance: Australian Spam Act 2003 default; CAN-SPAM,
      GDPR, CASL only if those contacts exist
- [ ] Unsubscribe handling: link present, honoured immediately,
      unsubscribed contacts **never** re-subscribed by the function
      (legal boundary)

### 9. Brand assets

- [ ] For GPS-AI: constants from `references/06-gps-ai-defaults.md` §1
      and §4 (Andrew's sign-off, filled from the contact skill by
      `scripts/fill_signoff.py`; Calendly link; brand colours)
- [ ] Logo uploaded, images optimised (<100 KB each), alt text written
- [ ] Social share title and description drafted and set (Landing Page >
      Settings > Social share preview), per `gps-ai-lead-magnet-builder`
      Reference 02 Section G (Framework 6) - required for every Mailchimp
      Landing Page, produced as standard, not on request

### 10. Testing infrastructure

- [ ] Clean test email ready (not previously permanently deleted; no
      `+alias`; 3+ character name for FNAME validation)
- [ ] Function logs accessible in real-time mode (Netlify)
- [ ] Mailchimp audience search, Journey report, test inbox, GA4 realtime
      all ready to observe during test

---

## SECTION 3 - AUDIT OUTPUT

After working through Section 2, produce a one-screen summary:

```
PREREQUISITES AUDIT - [Journey Name]
════════════════════════════════════
1. Strategic decisions        [READY/BLOCKED/OUT]
2. Upstream capture           [READY/BLOCKED/OUT]
3. Audience setup             [READY/BLOCKED/OUT]
4. Sending infrastructure     [READY/BLOCKED/OUT]
5. Content                    [READY/BLOCKED/OUT]
6. Sequencing                 [READY/BLOCKED/OUT]
7. Analytics                  [READY/BLOCKED/OUT]
8. Compliance                 [READY/BLOCKED/OUT]
9. Brand assets               [READY/BLOCKED/OUT]
10. Testing infrastructure    [READY/BLOCKED/OUT]

BLOCKERS: [list, or "none"]
OUT-OF-SCOPE: [list with user ack, or "none"]
GATE: [PROCEED / STOP - resolve blockers]
```

Do not proceed to `references/02-build-sequence.md` until GATE = PROCEED.

To automate: save intake as JSON matching `assets/journey-config.json`,
then run `python scripts/validate_prerequisites.py --config [file]`.
