# Reference 04 - Testing Protocol

Load for Mode D, and at the end of every Mode A/B/C build. Run **via the
real capture path**, never by manual tag application - manual tagging
bypasses the upstream function and hides bugs.

---

## Contents
1. SECTION 1 - PRE-TEST SETUP
2. SECTION 2 - THE FOUR-POINT CHECK
3. SECTION 3 - MERGE TAG VERIFICATION
4. SECTION 4 - UTM VERIFICATION
5. SECTION 5 - FULL-SEQUENCE TEST
6. SECTION 6 - MULTI-DEVICE CHECK
7. SECTION 7 - CLEAN UP AND VERDICT

---

## SECTION 1 - PRE-TEST SETUP

**Test contact:**
- Clean email (not previously permanently deleted from Mailchimp)
- No `+alias` suffix (handled inconsistently) for diagnostics and stand-alone forms. On a GPS-AI site or its rehearsal, use the test identities in `gps-ai-website-testing` (`andrew.cooke+<purpose><n>@business-gps.com.au`, a fresh one per rehearsal), which the site templates handle correctly (proved Nov 2026)
- 3+ letter name, no numbers or symbols (FNAME validation)

**Observation windows (open all before submitting):**
- Netlify function logs → Functions → `subscribe` → **Real-time mode**
- Mailchimp audience search (search bar at top)
- Journey report → Automations → your Journey → View Report
- Test inbox on desktop AND mobile
- GA4 Realtime (optional, for end-to-end attribution)

**Capture baseline:** note current "Total started" count; you'll watch it increment.

---

## SECTION 2 - THE FOUR-POINT CHECK

Submit via the real capture mechanism. Within 60 seconds, verify all four.

### Check 1: Function / form succeeds

**Netlify-fed:** real-time logs show
- `Contact status after PUT: subscribed`
- `Step 2 tags cleared` then `Step 3 tags applied …` listing the source tag, `ai-business-newsletter`, `diagnostic-taken` and the band tag (wording from the netlify-diagnostic-app-builder template)

**Form-fed:** form shows success state.

**Red flags:**
- `Missing Mailchimp env vars` → `MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID` or `MAILCHIMP_DC` missing or misspelt, or Netlify not redeployed after setting
- `Your merge fields were invalid` → FNAME validation failed all three attempts
- No logs at all → function not deployed (check zip structure) or form action pointing to wrong URL

### Check 2: Contact in Mailchimp

Search the test email in the audience. Expected:
- Status: **Subscribed**
- Tags include: source tag + segmentation tag + **`ai-business-newsletter`** (not on a GPS-AI site with its newsletter switch off: SKILL.md rule 3). Under Pattern 4 (a sign-up with its own series, SKILL.md rule 11): `welcome-hold` instead, no newsletter tag yet; then run the Pattern 4 test in `06-gps-ai-defaults.md` Section 3A
- FNAME populated (or empty if fallback fired)

**Red flags:**
- Not found → function did not reach PUT
- Status "Archived" → function did not fire PATCH re-subscribe
- Missing `ai-business-newsletter` → upstream function or Journey tag
  step needs fixing (see `references/06-gps-ai-defaults.md` §3), unless
  the source is a GPS-AI site with its newsletter switch off (SKILL.md
  rule 3), where its absence is correct
- Missing source tag → Step 3 of subscribe pattern failed

### Check 3: Journey "Total started" increments

Journey report → counter +1; contact appears at first email stage.

**Red flags (counter unchanged after 2 min):**
- Journey is Draft/Paused → check badge
- Trigger tag mismatch (case-sensitive) → compare character-for-character
- Entry filter blocking → should be empty
- Re-entry disabled + contact has been in before

### Check 4: First email arrives

Test inbox, within **1-2 minutes**. Check spam folder too.

**Red flags:**
- Nothing after 5 min → delivery issue, check Mailchimp's delivery
  reporting for the contact
- Spam folder → SPF/DKIM/DMARC issue
- Subject shows `*|FNAME|*` → merge tag not rendering (see §3)

---

## SECTION 3 - MERGE TAG VERIFICATION

Open received email.

**Greeting check:**
- ✓ "Hi Andrew,"  (real name rendered)
- ✓ "Hi there," (fallback fired - acceptable)
- ✗ "Hi ," (broken - fix the merge tag syntax)

**Ctrl+F the received email for `*|`** - none should appear. Any
remaining `*|` characters indicate unrendered merge tags.

Fix: verify exact syntax `*|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*`
(case-sensitive, pipes not parentheses).

---

## SECTION 4 - UTM VERIFICATION

Right-click the primary CTA in the received email → **Copy link address**
→ paste into a text editor.

**Expected structure** (parameter order may vary):
```
https://calendly.com/growth-and-profit/gps-ai-discovery-session
  ?utm_content=email-1-reframe
  &utm_source=mailchimp
  &utm_medium=email
  &utm_campaign=strategy-health-check-followup
  &utm_term=shc
```

**Automate:** `python scripts/verify_utms.py "<pasted-url>"` returns
pass/fail per parameter.

**Check manually:**
- All 5 parameters present with non-empty values
- `utm_campaign` matches NEW Journey (not leftover from cloned source)
- `utm_content` differs across emails 1, 2, 3 (test each to verify)

**Common issues:**
- All UTMs missing → GA tracking off at email level → Edit tracking panel
- UTMs empty → values not saved → expand each field with chevron, re-enter
- `utm_content` missing → Mailchimp panel doesn't expose it → use
  hardcoded fallback in link URL (see `references/02-build-sequence.md` §3.7)
- `utm_campaign` shows old name → cloned Journey, not updated → edit
  every email's tracking panel

---

## SECTION 5 - FULL-SEQUENCE TEST

Three options for verifying emails 2 and 3 also work:

| Option | Speed | Reliability |
|---|---|---|
| **A. Patient** - wait the real interval | Slow (days/weeks) | Highest |
| **B. Accelerated** - temporarily set waits to 5 min | Fast (~15 min) | High |
| **C. Per-email test send** - use Mailchimp's Send Test on each | Instant | Verifies content only, not wait/transition logic |

**If using Option B:** set a reminder to restore original wait durations
before activation. Production Journey with 5-min waits instead of 1-week
waits is a disaster.

---

## SECTION 6 - MULTI-DEVICE CHECK

- [ ] Desktop render (Gmail web, Outlook web)
- [ ] Mobile render (iOS Mail, Gmail app) - 60%+ of business email is
      read on mobile
- [ ] CTA click from mobile - Calendly/destination renders correctly

---

## SECTION 7 - CLEAN UP AND VERDICT

- [ ] Archive (don't permanently delete) the test contact **the same day**. Joining the audience starts other emails within minutes: "#1 - GPS-AI, Welcome - Immediate" after about 2 minutes, "ai-onboarding-sequence-no-lead-magnet", "Welcome new contacts" after 2 hours, and the classic "Change Success Diagnostic 1" one week later. Use Andrew's own test addresses (Section 1), so these land in his inbox; the 6-day limit is the outer safety net
- [ ] Document test result: date, outcome, issues found, resolution

**Verdict format:**

```
TESTING VERDICT - [Journey Name]
═══════════════════════════════
Check 1 (Function):            PASS/FAIL
Check 2 (Contact + tags):      PASS/FAIL
  - source tag:                YES/NO
  - ai-business-newsletter:    YES/NO/N/A (site switch off)
Check 3 (Journey started):     PASS/FAIL
Check 4 (Email received):      PASS/FAIL
Merge tag rendering:           PASS/FAIL
UTM parameters complete:       PASS/FAIL
Mobile rendering:              PASS/FAIL

VERDICT: [GREEN - ready / RED - do not activate]
ISSUES: [list]
NEXT ACTION: [activate / fix X / escalate]
```

Any failure on critical checks → do not activate.
