# Journey Kick-Off Worksheet (blank)

Fill this in at the start of Mode A. Every line must have a real answer
before proceeding to the build. Save the filled version alongside the
Journey as the change log anchor.

---

## Purpose (one sentence)

*What specific outcome does this Journey produce for what specific
contact type? Not "follow up with leads". Example: "Convert Strategy
Health Check completers into booked discovery sessions."*

**Purpose:**

---

## Target contact

**Who enters:**

**Who does NOT enter:**

---

## Success metrics

**Primary metric (one):**
**Target value:**

**Secondary metrics (max 2):**

---

## Trigger mechanism

**Upstream source:** [ ] Netlify function  [ ] Mailchimp form  [ ] Zapier webhook  [ ] Manual  [ ] Other:

**Audience ID:** 26ac9983ae (GPS-AI default, change if non-standard)

**Trigger tag (exact spelling, lowercase, hyphens):**

---

## Sequence shape

**Number of emails:** (default 3)
**Timing between emails:** (default 1 week)
**First email schedule:** (default: Every day as soon as possible)

---

## Conversion point

**Primary CTA destination URL:**
(GPS-AI default: https://calendly.com/growth-and-profit/gps-ai-discovery-session)

**Primary CTA copy:** (specific not generic - "Book a Discovery Session" not "Contact us")

---

## Exit condition

*When does a contact leave the Journey early?*
[ ] Complete all emails (default)
[ ] Click primary CTA → goal-based exit
[ ] Reply to email
[ ] Manual tag application
[ ] Other:

---

## UTM scheme

- `utm_source`   = `mailchimp`
- `utm_medium`   = `email`
- `utm_campaign` = (Journey-specific, lowercase-hyphens, e.g. `strategy-health-check-followup`)
- `utm_term`     = (short product identifier, e.g. `shc`)
- `utm_content`  = per email, format `email-[N]-[purpose]`:
  - Email 1:
  - Email 2:
  - Email 3:

---

## AI & Business Newsletter tag pattern

*Required - every GPS-AI Journey must apply `ai-business-newsletter`.*

[ ] **Pattern 1** - upstream subscribe.js function applies the tag
[ ] **Pattern 2** - Journey action step applies the tag after trigger
[ ] **Pattern 3** - manual audit (not recommended, document why)
[ ] **Pattern 4** - sign-up has its own series (default): form adds `welcome-hold`; series ends by swapping it for `welcome-ready`; the welcome adds the newsletter tag (Reference 06 Section 3A). One-time welcome set-up done? [ ] yes [ ] no, do it first with Andrew's yes

---

## Compliance basis

**How did contacts consent to receive this?**

**Region:** [ ] AU  [ ] US  [ ] EU  [ ] CA  [ ] Multiple

---

## Blockers

*Anything not yet ready that must be resolved before build starts.*

---

## Sign-off

**Drafted by:**
**Date:**
**Approved to build:** [ ] Yes  [ ] No

---

Once complete, save as JSON matching `assets/journey-config.json` schema,
then run `python scripts/validate_prerequisites.py --config [path]` to
get the formal audit report.
