# Reference 06 - Quality checks and copy audit

## Contents
- A. Pre-hand-off copy checklist
- B. Copy audit protocol
- C. Test variants
- D. GPS-AI copy failure modes

This file checks copy before it goes to a builder. Voice, British English, banned words, signature phrases and framework names are checked by `gps-ai-brand-qa` before the page goes live; they are not repeated here.

---

## A. Pre-hand-off copy checklist

Mark every item Pass, Fail or N/A. Fix each Fail before hand-off, or list it in the hand-off note if Andrew accepts it for now.

### Audience and offer
- [ ] The four questions (Reference 01) were answered before writing
- [ ] Named the specific person this page is for, in a sentence
- [ ] Opening line uses their language, not GPS-AI jargon
- [ ] Copy depth matches the awareness level
- [ ] One primary CTA only

### Copy test
- [ ] Every element is specific: a real audience, pain or outcome, not a category
- [ ] Every bullet could only have been written by GPS-AI
- [ ] Subheads tell the story when scanned without the body
- [ ] Active voice wherever it reads naturally

### Claims and proof
- [ ] Proof sequence: data, client outcome, credentials, publications
- [ ] Every statistic has a named, dated source, or is a `[verified statistic with named source]` placeholder
- [ ] Client stories are real and consented, or `[real anonymised client story]` placeholders
- [ ] Size range, where used, is "$3M to $250M turnover and 20 to 250 staff" in full, or "20 to 250 staff" alone in a short qualifier line; no other range
- [ ] The only results claim is "Most clients identify measurable value within 90 days"; no guarantee, ALIGN duration or capacity claim unless Andrew confirmed it for this page
- [ ] Credentials appear once, as one whole form from `gps-ai-contact-and-cta-standards` Section 2

### Contact, CTA and compliance
- [ ] Button wording from the contact skill's CTA library, or a new one following its Section 5
- [ ] Booking link is the one in the contact skill Section 1, with its tracking tags in HTML
- [ ] Email links open the email chooser; no bare `mailto:` links
- [ ] Every form carries the trust line from `gps-ai-html-design-system` (form component), unchanged
- [ ] Reassurance line under each button matches the ask (Reference 03)

### Hand-off note
- [ ] Page type and builder named (`netlify-diagnostic-app-builder` for a form, `gps-ai-prototype-builder` for a page without one)
- [ ] CTA destination and form fields stated
- [ ] The tag the page needs is named, for the builder to confirm against `mailchimp-journey-builder` `references/06-gps-ai-defaults.md` Section 2
- [ ] Thank-you page agreed as a page, not a pop-up or toast
- [ ] Video script written if the thank-you page has a video
- [ ] Open placeholders listed

---

## B. Copy audit protocol

1. Run the checklist above. Mark each item Pass, Fail or N/A.
2. For each Fail, write what it says now, which rule it breaks, and what it should say instead.
3. Rank the failures:
   - **Critical** - blocks conversion or creates a compliance or trust risk (an invented claim, a missing trust line). Fix before launch.
   - **High** - likely to reduce conversion. Fix before launch if time allows.
   - **Medium** - reduces quality. Fix in the next revision.
   - **Low** - polish. Fix when the page is next updated.
4. Present the audit report with every failure listed, then revised copy for Critical and High items. Ask Andrew before revising the whole page.

If the audit suggests the problem is not the words (wrong traffic, wrong offer, a broken form), say so and hand to `landing-page-funnel-expert` for diagnosis.

---

## C. Test variants

Test design (what to test, sample size, how long to run it, how to read the result) belongs to `landing-page-funnel-expert`. This skill writes the variants its test plan asks for. Typical copy variables, for reference when writing them:

| Variable | Variant pair |
|---|---|
| Headline | Problem-led against outcome-led |
| CTA button | Two specific actions, for example "Get My Score" against "Begin Assessment" |
| Opening paragraph | Pain-first against solution-first |
| First proof block | Data point against client story |
| Form | Name and email against email only |

Change one variable per variant, and keep everything else identical.

---

## D. GPS-AI copy failure modes

These have appeared on real GPS-AI pages.

### Copy
- Credentials in the headline: Andrew's authority is earned by mid-page, not assumed at the top.
- Jargon as explanation: "holistic, end-to-end AI transformation ecosystem" says nothing about what happens to the client.
- Two competing CTAs on one page: remove the weaker one.
- Passive voice: "results will be delivered" becomes "we deliver results".
- Generic bullets: "save time" and "increase efficiency" appear on thousands of pages and prove nothing.

### Hand-off
- No success screen after a form submission: the hand-off note asks for a visible confirmation.
- Bare `mailto:` links: use the email chooser.
- No tag named in the hand-off note: the builder has to guess, and the Journey may not fire.

### Trust
- A form with no trust line.
- Credentials repeated more than once.
- A client quote with no specific outcome, or a story Andrew has not confirmed.
- A booking link that goes anywhere other than the GPS-AI discovery session in the contact skill.
