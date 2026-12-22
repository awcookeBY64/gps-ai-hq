# Reference 08 - Worked Example: Strategy Health Check

Concrete artifacts from a real Mode A build. Load alongside the normal
mode references the first time you build a Journey.

**Journey:** GPS-AI Strategy Health Check - 3-email follow-up (v1)
**Upstream:** Netlify subscribe.js, 28-question Rumelt-based diagnostic
**Downstream:** Calendly GPS-AI Discovery Session (45 min)
**Audience:** `26ac9983ae` on `us6`

---

## Contents
1. Filled kick-off worksheet
2. Prerequisites audit result
3. Build decisions log
4. Mode D verdict
5. Lessons captured from this build

---

## 1. Filled kick-off worksheet

```
Purpose:           Convert SHC completers into booked discovery sessions
                   by reframing their score through Rumelt and offering
                   a free 30-minute conversation
Who enters:        Contacts who complete the 28-question SHC and submit
                   the email-capture gate
Who does NOT:      Contacts already tagged converted-discovery-booked
Primary metric:    Discovery sessions booked per month (target: 5/mo)
Secondary:         Email 1 open rate, Email 2 click-through to Calendly

Trigger mechanism: Netlify function (subscribe.js)
Audience ID:       26ac9983ae
Trigger tag:       source-strategy-health-check

Number of emails:  3
Timing:            1 week between
First email:       Every day as soon as possible

CTA destination:   https://calendly.com/growth-and-profit/gps-ai-discovery-session
CTA copy:          Book a Discovery Session →
Exit condition:    Complete all 3 emails (v1 accepts minor over-send)

UTM campaign:      strategy-health-check-followup
UTM term:          shc
UTM content:       email-1-reframe | email-2-diagnosis-trap | email-3-direct-ask

Newsletter pattern: 1 (upstream function applies the tag)
Compliance:        Single opt-in via form, Spam Act 2003 compliant
Blockers:          none
```

The equivalent `journey-config.json` is `assets/journey-config.json` -
pass it to `scripts/validate_prerequisites.py` to get the audit report.

---

## 2. Prerequisites audit result

```
PREREQUISITES AUDIT - Strategy Health Check - 3-email follow-up (v1)
════════════════════════════════════════════════════════════════════
✓ 1. Strategic decisions        READY
✓ 2. Upstream capture           READY (subscribe.js verified,
                                       ai-business-newsletter in applyTags)
✓ 3. Mailchimp audience         READY (6 tags pre-created including
                                       ai-business-newsletter)
✓ 4. Sending infrastructure     READY (SPF/DKIM/DMARC green)
✓ 5. Content                    READY (3 emails drafted,
                                       IF/ELSE fallbacks applied)
✓ 6. Sequencing                 READY
✓ 7. Analytics                  READY (Calendly→GA4 integration = OUT
                                       for v1, revisit at 50+ clicks/mo)
✓ 8. Compliance                 READY
✓ 9. Brand assets               READY
✓ 10. Testing infrastructure    READY

BLOCKERS: none
OUT-OF-SCOPE: Calendly→GA4 integration (user ack)
GATE: PROCEED
```

---

## 3. Build decisions log

| Phase | Decision |
|---|---|
| Trigger | Contact tagged `source-strategy-health-check`, empty filter, re-entry enabled, 5-min min |
| Newsletter tag | Pattern 1 - verified in subscribe.js applyTags |
| Email 1 schedule | Every day ASAP (immediate) |
| Email 1 subject | "Your score isn't the point (here's what is)" |
| Email 1 preview | "What Rumelt saw that most strategy consultants miss." |
| Wait 1 | 1 week (days unit, double-checked) |
| Email 2 subject | "The strategy mistake I see in 8 out of 10 plans" |
| Wait 2 | 1 week |
| Email 3 subject | "Last note from me - worth 30 minutes?" |
| Exit conditions | None for v1; accepts minor over-send |
| UTM tracking | Journey-level UTMs set in tracking panel; `utm_content` **hardcoded into each Calendly link** (Mailchimp panel didn't expose the field in this account) |

---

## 4. Mode D verdict

```
TESTING VERDICT - Strategy Health Check - 3-email follow-up (v1)
═══════════════════════════════════════════════════════════════
Check 1 (Function):            PASS (subscribe.js returned 200;
                                     "Contact status after PUT: subscribed";
                                     "Tags applied: source-strategy-health-check
                                      + shc-band-weak + ai-business-newsletter")
Check 2 (Contact + tags):      PASS
  - source tag:                YES
  - ai-business-newsletter:    YES
  - shc-band-weak:             YES
Check 3 (Journey started):     PASS (Total started +1)
Check 4 (Email received):      PASS (Email 1 arrived in 47 seconds)
Merge tag rendering:           PASS ("Hi TestName," rendered correctly)
UTM parameters complete:       PASS (all 5 present via verify_utms.py)
Mobile rendering:              PASS (iOS Mail, Gmail app)

VERDICT: GREEN - ready for production
ISSUES: none
NEXT ACTION: activate, set 24h/48h/7d monitoring reminders,
             archive test contact
```

---

## 5. Lessons captured from this build

- **Mailchimp's tracking panel did not expose `utm_content`** in this
  account - hardcoded fallback (query string in the link URL inside
  the email body) worked first try. See Ref 02 §3.7.
- **FNAME fallback fired** on test submissions with 2-character names -
  IF/ELSE rendered "Hi there," correctly.
- **Test email was previously archived** from a prior cycle; Step 1b
  PATCH re-subscribed it successfully.
- **GA4 attribution is incomplete for v1** - Calendly has no GA4 tag.
  Mailchimp click reporting provides sufficient optimisation data for
  the first month; upgrade to Calendly→GA4 integration once Journey
  crosses 50 clicks/month.
- **Hypothesis worth testing:** Email 2 (diagnosis-trap insight) will
  outperform Email 1 and Email 3 on Calendly clicks because it delivers
  genuine value without asking. Verify at week 2 review using
  `utm_content` breakdown in GA4 or per-link click counts in Mailchimp.
