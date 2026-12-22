# Reference 03 - Clone and Modify Workflows

Load for Mode B (clone) and Mode C (modify live). These are the two
workflows most likely to produce silent production failures.

**Core principle for cloning:** a cloned Journey is a first draft, not
a shortcut. Assume nothing carried over correctly until you've verified.

**Core principle for modifying live:** real contacts are in-flight. Every
edit must be risk-assessed before execution.

---

## Contents
1. SECTION 1 - CLONE INHERITANCE MATRIX
2. SECTION 2 - MODE B: 10-STEP CLONE WORKFLOW
3. SECTION 3 - CLONE COLLISION MODES
4. SECTION 4 - PRE-ACTIVATION GATES
5. SECTION 5 - MODE C: MODIFYING A LIVE JOURNEY

---

## SECTION 1 - CLONE INHERITANCE MATRIX

### Carries over (usually safe)

- Email body content, merge tags, images, layout
- Wait step durations
- Subject lines and preview text ⚠️ (but they reference the OLD product)
- From-name / from-email
- Journey structure (nodes, branches)
- Goal settings

### Does NOT carry over reliably - the bite list

| Item | State in clone | Required action |
|---|---|---|
| **Trigger tag** | Still points to OLD source tag | **Change first, before anything else** |
| Journey name | Prepended "Copy of" | Rename immediately |
| Status | Draft | Activate only after verification |
| Re-entry enabled | Sometimes resets | Re-verify |
| Entry filter | Inherits if present | Re-verify empty |
| First email schedule | Sometimes resets | Re-verify "every day ASAP" |
| Per-email `utm_campaign` | Inherits OLD value | **Update on every email - silent killer** |
| Hardcoded `utm_content` in links | References OLD email positions | Find and replace in every email |
| In-body product name references | Present throughout | Ctrl+F and replace everywhere |

**The silent killer** is per-email `utm_campaign` inheritance. Clicks
from the new Journey will attribute to the old Journey's campaign in
GA4. You'll think the new Journey isn't working when it's actually
polluting the old one's data.

---

## SECTION 2 - MODE B: 10-STEP CLONE WORKFLOW

Order matters. The trigger tag change must come first because leaving
the old trigger active while you edit means the clone can fire on real
contacts if anyone applies the source tag.

1. **Clone** - Automations → Customer Journeys → `⋮` on source → Copy
2. **Rename** - remove "Copy of", set new name per kick-off sheet
3. **Change trigger tag FIRST** - verify new tag exists in audience
   (create if not), re-verify entry filter empty / re-entry enabled /
   5-min wait
4. **Update Journey-level UTMs** if present - `utm_campaign` especially
5. **Verify newsletter tag handling** - Pattern 1 means checking the
   upstream function; Pattern 2 means checking the cloned tag action
   step is still present (and not duplicated)
6. **Walk each email step** - rename internal step name, rewrite
   subject, rewrite preview text, Edit Email Content → Ctrl+F old
   product name and replace, Ctrl+F `utm_content=` in links and update,
   verify merge tag fallbacks intact, verify CTA destinations
7. **Open tracking panel on each email** - update per-email UTMs,
   especially `utm_campaign`
8. **Walk flowchart visually** - no orphans, correct trigger, correct
   tag action, correct email sequence
9. **Run Review / Check Journey** - fix all warnings
10. **Test via Mode D**, activate, verify green Active badge

---

## SECTION 3 - CLONE COLLISION MODES

### Collision 1: same trigger tag

Symptom: every contact gets duplicate emails from both Journeys.
Cause: Step 3 of the clone workflow was skipped.
Prevention: change trigger tag FIRST.
Detection: Automations → filter by trigger tag → should return one
Journey per tag, not two.

### Collision 2: tag-clearing logic conflict

Symptom: contacts in Journey A unexpectedly exit mid-flow.
Cause: Journey B's upstream function clears tags A depends on.
Prevention: audit both `subscribe.js` functions' tag-clearing arrays.

### Collision 3: newsletter tag double-apply

Not a problem. Mailchimp tag application is idempotent - applying the
same tag twice is harmless. Frequently worried about, rarely an issue.

### Collision 4: same contact in multiple follow-up sequences

Symptom: inbox fatigue from parallel nurture sends.
Prevention: if undesired, add tag-based exit check (`in-active-followup`
set at start, cleared at end) so contacts can only be in one at a time.
Acceptance: for small-scale GPS-AI nurture, overlap is usually fine.

---

## SECTION 4 - PRE-ACTIVATION GATES

Before activating any cloned Journey, answer out loud:

1. *"If I were a customer of the OLD product, would anything in this
   Journey confuse me?"* - catches leftover references
2. *"If both Journeys ran simultaneously, would the same contact ever
   enter both by accident?"* - catches trigger collisions
3. *"When I look at this Journey's report in a month, will I know which
   Journey the data came from?"* - catches UTM and naming collisions

Can't answer all three cleanly → don't activate yet.

---

## SECTION 5 - MODE C: MODIFYING A LIVE JOURNEY

Real contacts are in-flight. Different risk profile than a clone.

### 5.1 Risk tiers

| Tier | Examples | Procedure |
|---|---|---|
| **LOW** | Typo fix, link URL update, image swap, subject tweak for future emails | Edit in place, save, re-verify badge |
| **MEDIUM** | Add/remove email step, wait duration change, UTM update, CTA change, sender name change | Pause → edit → reactivate → test via Mode D → verify in-flight contacts resume (only for a Journey that is quiet right now; see 5.3) |
| **HIGH** | Trigger tag change, re-entry logic change, branching logic, audience change, structural change | **Do NOT edit in place**: copy-and-switch (5.4): copy, activate the copy, redirect traffic, then pause the original |

### 5.2 LOW risk procedure

1. Open Journey → make edit → save
2. Verify green Active badge still showing
3. Done

Note: email body edits only affect contacts who receive the email AFTER
the save. Already-sent emails can't be retroactively updated.

### 5.3 MEDIUM risk procedure

**Pausing drops new sign-ups; it does not hold them** (seen 9 Nov 2026). Anyone tagged while the Journey is paused never enters it, and adding the tag again later may not restart it. So:
- Keep the pause to a few minutes: have the edit ready before pausing, and test it on a copy rather than inside the pause where you can.
- For a Journey that gets sign-ups through the day (an open registration or enrolment), use the 5.4 route instead, or edit at the quietest time and check afterwards in the Journey report and the audience whether anyone was tagged during the pause. Anyone who was gets the email by hand, with Andrew's yes.

1. Journey report → note in-flight contact counts per stage
2. **Pause** Journey (Andrew's yes), confirm grey Paused badge
3. Make edit, save
4. **Reactivate** at once, verify green Active badge
5. Run Mode D test protocol (a test sign-up during a pause never enters,
   so test after reactivating)
6. Check Journey report - in-flight contacts should still be in their
   waits, not orphaned or restarted

### 5.4 HIGH risk procedure: copy-and-switch

Editing a trigger tag, re-entry logic, or structure on a live Journey
can orphan contacts, send duplicates, or skip steps. Instead copy it and
switch, so there is never a gap in which new sign-ups are dropped:

1. Clone the Journey (Mode B)
2. Make changes in the clone
3. Test via Mode D (on a test tag, so real sign-ups do not enter it yet)
4. **Activate the clone** (Andrew's yes)
5. **Redirect upstream traffic** to the clone's trigger tag (update the
   Netlify function or form). If the clone keeps the **same** trigger tag,
   activate the clone and pause the original in one sitting, then check
   the next sign-ups for double emails
6. Only now **pause the original**; new contacts enter the clone
7. **Monitor 48 hours**: contacts already in the paused original wait
   in place (5.3 step 6); check the report for anyone stuck and send by
   hand, with Andrew's yes
8. When the original is no longer needed: deactivate it and rename it
   `[Name] v1 - REPLACED BY v2 [date]`

### 5.5 Document every Mode C edit

Mailchimp has **no built-in version history**. If you edit and break
something, there's no undo. Use `assets/change-log-template.md` to
record: date, change made, reason, tester, rollback procedure.
