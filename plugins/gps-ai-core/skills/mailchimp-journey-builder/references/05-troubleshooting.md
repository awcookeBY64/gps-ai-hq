# Reference 05 - Troubleshooting

Load first for Mode E. Match observed symptom to cause, verify diagnosis,
apply fix, re-test via Mode D. Never trust "fixed" without a fresh test.

---

## Contents
1. SECTION 1 - DIAGNOSTIC SEQUENCE
2. SECTION 2 - SYMPTOM → CAUSE CHECKLISTS
3. SECTION 3 - REMEDIATION CATALOG
4. SECTION 4 - ESCALATION THRESHOLDS

---

## SECTION 1 - DIAGNOSTIC SEQUENCE

1. **Observe, don't interpret.** Ask the user *"what exactly did you see?"*
   Good: "Submitted at 2:15, Journey report still 0 at 2:30."
   Bad: "Mailchimp is broken."
2. **Match** to one of §2.1-§2.6 below.
3. **Walk the checklist** in order; stop at the first YES match.
4. **Apply remediation** from §3 before re-testing.
5. **Re-test via Mode D.** Always.
6. **Document** in `assets/change-log-template.md`.

**30-minute rule:** never loop on one issue for more than 30 minutes
without escalating or requesting additional information.

---

## SECTION 2 - SYMPTOM → CAUSE CHECKLISTS

### 2.1 "Journey isn't firing"

Walk in order. First YES identifies the cause.

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Badge shows Draft or Paused? | **A1** Not activated |
| 2 | Trigger tag NOT appearing on contacts? | **A2** Upstream not tagging |
| 3 | Tag name mismatch (check case-sensitivity)? | **A3** Name mismatch |
| 4 | Entry filter has any conditions set? | **A4** Filter blocking |
| 5 | Re-entry disabled AND contact has entered before? | **A5** Re-entry disabled |
| 6 | All above NO, waited <5 min? | **A6** Processing delay |

### 2.2 "Contact tagged but no email arrives"

Prerequisite: Journey "Total started" increments (if not → see 2.1).

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Badge now Paused? | **B1** Paused after trigger |
| 2 | Sending domain not authenticated (SPF/DKIM/DMARC)? | **B2** Spam folder |
| 3 | Subject has spam trigger words (free, guaranteed, $$$)? | **B3** Content filter |
| 4 | Contact Activity tab shows "Email sent"? | **B4** User missed/filtered |
| 5 | Activity tab shows no send event? | **B5** Journey step pending |
| 6 | Contact profile shows Email "Non-subscribed" (API status `transactional`) even though the tags arrived? | **C4** Non-subscribed contact never subscribed |

### 2.3 "Contact archived or non-subscribed instead of subscribed"

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Function logs show `Contact status after PUT: archived` but NOT `re-subscribed via PATCH`? | **C1** PATCH step missing |
| 2 | Both PUT archived AND PATCH logged, but still archived? | **C2** PATCH didn't stick (transient) |
| 3 | Function didn't log PUT result at all? | **C3** Function failed before PUT |
| 4 | Function logs `status: transactional` after the PUT, with no `Step 1b PATCH` line? | **C4** Non-subscribed contact never subscribed |

### 2.4 "Duplicate emails sent"

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Two active Journeys using the same trigger tag? | **D1** Clone collision |
| 2 | Re-entry minimum wait <5 minutes? | **D2** Re-entry wait too low |
| 3 | Upstream calling Mailchimp API twice per submit? | **D3** Function retry bug |
| 4 | User submitted form multiple times rapidly? | **D4** Manual resubmit |

### 2.5 "Hi , thanks for..." (merge tag broken)

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Email source shows bare `*|FNAME|*` with no fallback? | **E1** No fallback syntax |
| 2 | Email shows `*|fname|*` lowercase? | **E2** Case error |
| 3 | Email uses `*|FIRSTNAME|*` or `*|FIRST_NAME|*`? | **E3** Wrong merge tag name |
| 4 | Correct `*|IF:FNAME|*...` syntax but contact FNAME empty? | **E4** Empty FNAME on contact |

### 2.6 "GA4 not showing email traffic"

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Destination page (e.g. Calendly) has no GA4 tag installed? | **F1** Attribution blind spot (expected) |
| 2 | UTMs missing from link URL when copied from received email? | **F2** Tracking not enabled on email |
| 3 | Less than 24-48h since test? | Wait for GA4 attribution lag |
| 4 | GA4 filter uses wrong campaign name? | **F3** Filter typo |
| 5 | Everything above correct but still nothing? | **F4** GA4 config issue |

### 2.7 "Merge field PATCH failed: 400 / Invalid Resource" on an EXISTING contact only

Confirmed real bug, 18 August 2026 (Knowledge Vault Audit) - brand new
contacts subscribed fine, but every retest of an existing contact silently
failed to update their score/tier merge fields, with only the HTTP status
code (not Mailchimp's actual reason) visible in the function log.

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Function log shows only a status code (e.g. `400`), no `title`/`detail`/`errors`? | **G0** Logging gap - fix this FIRST (see §3 G0), then re-test to get the real reason before guessing further |
| 2 | With detail visible: error names a field this app never sends (commonly `LNAME`)? | **G1** That field is marked Required on the audience |
| 3 | Error names one of the fields this app DOES send (e.g. a custom merge field)? | **G2** Merge tag name mismatch - check the Merge tag column (not the Field label) in Mailchimp, character for character |
| 4 | New-member creation (POST/PUT) succeeds but the same contact's later PATCH fails? | Expected with G1 - Mailchimp validates ALL required fields on any merge-field write to an *existing* contact, even ones this request isn't touching; new-member creation isn't gated the same way |

### 2.8 "Contact carries multiple/contradictory band or tier tags"

| # | Check | If YES, cause is |
|---|-------|------------------|
| 1 | Contact has more than one tag from the same band/tier set active at once (e.g. both a "critical" and a "leading" equivalent)? | **H1** Tag exclusivity not implemented - subscribe.js only ever activates the current tag and never deactivates the others |
| 2 | Contact also has an unprefixed/bare version of a band tag from before a namespacing fix? | **H2** Leftover from before Reference 06 §2/§2A was applied - safe to delete manually, code no longer touches it |

---

## SECTION 3 - REMEDIATION CATALOG

| Cause | Fix | Ref |
|-------|-----|-----|
| **A1** Not activated | Turn On (Andrew's yes), verify green badge; then find anyone tagged while it was off and send by hand, with Andrew's yes (SKILL.md rule 9) | Ref 02 §6.2 |
| **A2** Upstream not tagging | Debug function logs, verify tag name in code | netlify-diagnostic-app-builder |
| **A3** Tag name mismatch | Character-compare, fix the wrong one | - |
| **A4** Entry filter blocking | Remove all filter conditions | Ref 02 §1.3 |
| **A5** Re-entry disabled | Enable + 5-min minimum | Ref 02 §1.3 |
| **A6** Processing delay | Wait, retest | - |
| **B1** Reactivation needed | Turn On (Andrew's yes); anyone tagged while it was paused did not enter: send by hand, with Andrew's yes (SKILL.md rule 9) | Ref 02 §6.2 |
| **B2** Spam folder | Resolve SPF/DKIM/DMARC | Ref 01 Cat 4 |
| **B3** Content filter | Rewrite subject | - |
| **B4/B5** Downstream | Check filters, wait states, exit conditions | - |
| **C1** PATCH missing | Update subscribe.js Step 1b, redeploy | netlify-diagnostic-app-builder |
| **C2** PATCH transient | Retry; Mailchimp support if persistent | - |
| **C3** Function failed early | Check `MAILCHIMP_API_KEY`, `MAILCHIMP_LIST_ID`, `MAILCHIMP_DC` (exact names), redeploy | netlify-diagnostic-app-builder |
| **C4** Non-subscribed contact never subscribed | `status_if_new` only applies to brand-new contacts, so a "Non-subscribed" contact who fills in the form stays non-subscribed and no Journey email can reach them. Add the Step 1b PATCH for `transactional` (as for `archived`), redeploy; contacts already caught: subscribe by hand only where the form's consent line covered it, with Andrew's yes (Andrew, 18 Dec 2026; found on the Last Mile hub, P26-070) | netlify-diagnostic-app-builder `references/mailchimp-api.md` |
| **D1** Clone collision | Pause one Journey, update trigger tag | Ref 03 §3 |
| **D2** Re-entry wait low | Set 5-min minimum | Ref 02 §1.3 |
| **D3** Function retry bug | Audit subscribe.js for retry loops | netlify-diagnostic-app-builder |
| **D4** Manual resubmit | Add client-side debounce if frequent | - |
| **E1-E4** Merge tag | Apply IF/ELSE fallback universally | Ref 02 §3.5 |
| **F1** Attribution blind spot | Calendly → GA4 integration | Ref 07 §2 |
| **F2** Tracking off | Enable GA tracking on email | Ref 02 §3.6 |
| **F3** GA4 filter typo | Match to actual UTM value | - |
| **F4** GA4 config issue | Escalate to GA4 specialist | - |
| **G0** Logging gap | Add title/detail/errors capture to every PATCH/tags error branch, redeploy, retest | netlify-diagnostic-app-builder `references/mailchimp-api.md` rule 7 |
| **G1** Required field not sent | Turn off "Required" on that merge field in Mailchimp (Audience fields and merge tags) - scoped to this audience only, doesn't affect other audiences or existing data | Ref 01 |
| **G2** Merge tag mismatch | Compare the Merge tag column (not the label) character-for-character against the code | - |
| **H1** No tag exclusivity, or a retest doesn't restart the Journey | Rewrite tag application to Pattern 1: clear source and every band, then apply source, newsletter and the current band | `assets/subscribe-js-snippet.js`; netlify-diagnostic-app-builder `assets/subscribe-diagnostic.js` |
| **H2** Leftover bare tags | Manually delete from affected contacts once namespacing fix is deployed | - |

---

## SECTION 4 - ESCALATION THRESHOLDS

Stop looping and escalate when:

- Persistent Mailchimp 500 errors → Mailchimp support
- Deliverability issues after SPF/DKIM/DMARC all green → Mailchimp
  deliverability team (IP reputation)
- "Permanently deleted" errors on multiple distinct test emails →
  audience config, Mailchimp support
- GA4 attribution broken across multiple Journeys → GA4 specialist
