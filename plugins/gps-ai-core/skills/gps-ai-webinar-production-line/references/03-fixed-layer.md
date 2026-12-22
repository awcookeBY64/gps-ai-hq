# The FIXED layer

Contents: 1 Timing map · 2 Q&A protocol · 3 Attendance split procedure ·
4 Mailchimp tag convention · 5 Email cadence · 6 Sales handoff ·
7 Feedback survey · 8 Run of show

Everything here is identical from session to session. Its value is
comparability, so it changes only under the three-session rule in
`02-standards-and-gates.md`.

---

## 1. Timing map, 60 minutes

Adapt by a minute or two per topic. Do not change the structure.

| Time | Beat | Content |
|---|---|---|
| 0:00-0:04 | NOW | Housekeeping, recording and consent notice, hook, opening poll |
| 0:04-0:09 | WHAT | The framework named. Definitions only, no detail |
| 0:09-0:17 | WHY | Verified cases mapped to framework elements |
| 0:17-0:26 | HOW | The framework applied. Mid-session poll at 0:22. Introduce the one-page tool |
| 0:26-0:30 | NOW | One action, chat waterfall, bridge to Q&A |
| 0:30-0:56 | Q&A | Open floor |
| 0:56-1:00 | Close | Recap, toolkit, CTA |

Modality changes at 0:01 chat, 0:03 poll, 0:09 story, 0:15 chat, 0:22 poll,
0:27 waterfall, 0:30 discussion. Longest single-modality stretch is eight
minutes.

**Protected elements when running late,** in priority order: the
highest-consequence corrective action, the one action, the CTA. Everything else
is negotiable. Never compress the Q&A to recover an overrunning education half;
compress the recap instead. The Q&A is why a meaningful share of the audience
registered, and cutting it damages the next session's attendance more than a
short recap damages this one.

---

## 2. Q&A protocol

Seven seed questions in three themes. Structure fixed, content per topic.

**Off-topic questions are a feature, not a problem** - the session is
advertised as open. Three rules:

1. Answer properly if answerable in ninety seconds. Redirecting a fair question
   back to the framework is the vendor move and costs more credibility than the
   tangent costs time.
2. Bridge only where the bridge is real. Do not force a connection.
3. Park and follow up where it needs longer but is relevant. Log it, name the
   person, answer it in the follow-up email. Highest-value follow-up move
   available, and it costs nothing.

**Defer to a Discovery Session only** where the honest answer needs information
not in the room: it depends on the client's contracts, data holdings or
regulatory position; it requires reviewing something confidential; or the
answer is a piece of work rather than an answer. Never defer an answerable
question because the answer is a service.

**Live capture.** Co-host logs every question verbatim with first name and
organisation type. Three uses: parked questions feed the day-three email,
recurring questions across sessions become the next seed bank and the ranked
source for the next topic, and questions asked live are a sales-handoff trigger.

**Silent room escalation.** Open with a registration question read back (Zoom
route) or a seed question, then
name a poll result, then invite one named person with an explicit easy exit.
Never say "no questions? we can finish early" - it reframes a quiet room as a
failed session, and the recording keeps that framing permanently.

---

## 3. Attendance split procedure

Run once per session, same day, roughly fifteen minutes, and finish before
08:00 AWST the next morning.

1. Ask Andrew whether the session ran as a Zoom Webinar or a Zoom meeting
   (`gps-ai-website-integrations` sets sessions up as meetings). For a webinar:
   Zoom, Reports, Webinar, Attendee Report. For a meeting the report and its
   columns are named differently: ask him for a screenshot rather than
   guessing. Export the CSV within ten minutes of closing.
2. Columns that matter: `Email` and the minutes in session (`Time in Session
   (minutes)` on the webinar report). If someone appears on several rows
   (they left and rejoined), total their minutes per email first, so nobody
   lands in two files.
3. Threshold formula, total minutes in column F from row 2:
   `=IF(F2>=36,"full",IF(F2>=1,"partial","exclude"))`
   36 is 60% of the **scheduled** 60 minutes. Keep it fixed so the data stays
   comparable across sessions.
4. **Match before tagging.** Export the contacts carrying the site's
   registration tag (`source-<prefix>-registration` on template v2.0; the
   site's README is the final word), after `gps-ai-website-testing`'s
   Workflow 5 ("nobody missed") has brought in any flagged registrations.
   Match the Zoom rows to it on email. List every attendee who does not match
   (registered on Zoom only, or joined with another email) for Andrew, who
   says which registration each belongs to, if any. Nobody is guessed.
5. Save two email-only files of matched people, one per segment. Tell Andrew
   which Journeys the tags will start and get his yes
   (`mailchimp-journey-builder` rule 7). Then Mailchimp, Audience, Import
   contacts, **update existing contacts only**, applying
   `<prefix>-attended-full` or `<prefix>-attended-partial`. Importing matches
   only matters: "update existing" would otherwise tag any existing contact,
   for example a newsletter reader who registered on Zoom alone.
6. Derive the no-show segment in Mailchimp: the registration tag present,
   both attended tags absent. This includes anyone who filled in the site's
   form but never registered on Zoom. Apply `<prefix>-noshow` in bulk.
7. **Check the counts** before the journeys send: full plus partial plus
   no-show equals the registration tag count, and nobody holds two of the
   three. Because no-show is worked out from the other two, the sum always
   balances when tagging went right: a difference means a tag landed outside
   the registration tag or on someone twice. Email mismatches are caught at
   step 4, not here.

**Late split.** If the split runs after 08:00 the next morning, the journeys
send when the tags go on, not at 08:00. Tell Andrew, and add the tags during
working hours AWST.

On the site's own form route (Correction 4 in `SKILL.md`) there are two
streams unless Andrew wants three: tag everyone matched at step 3 (full or
partial) `<prefix>-attended`, and derive the did-not-attend segment as in
step 6 (`<prefix>-noshow`).

A one-minute floor separates partial from no-show. Zoom sometimes records a few
seconds for a registrant whose connection failed at the joining screen, and
treating that as partial attendance sends an email about a session they never
saw.

**Keep this manual** at a fortnightly cadence. Fifteen reliable minutes beats
an automation maintained against Zoom's reporting API. Revisit when the cadence
goes weekly or when someone other than Andrew runs it, at which point the
failure mode shifts from effort to inconsistency.

---

## 4. Mailchimp tag convention

Tags follow GPS-AI's Mailchimp convention, owned by `mailchimp-journey-builder`
(its `references/06-gps-ai-defaults.md` Section 2): lowercase, hyphens, no
spaces, registered with that skill before first use. Mailchimp treats capitals
as a different tag, so `WEB-ATTENDED-FULL` and `web-attended-full` would be two
tags splitting one segment.

**Tags the site writes.** On a GPS-AI site, the registration, role, referral and
recording tags come from the site's prefix (`mailchimp.tagPrefix` in
`site.json`); the full list is in the site's README under "Mailchimp tags". Read
it rather than memory. The recording requests (`<prefix>-recording`) replace the
old replay waiting list.

**Tags this skill adds**, on the same prefix: `<prefix>-attended-full`,
`<prefix>-attended-partial`, `<prefix>-attended` (site's own form route only), `<prefix>-noshow`, `<prefix>-replay-gated`,
`<prefix>-reminded`, `<prefix>-dayof`, `<prefix>-nurture-1`,
`<prefix>-toolkit-sent`, `<prefix>-nurture-2`, `<prefix>-conversion-offered`,
`<prefix>-reinvited`, and `<prefix>-recording-ready` (added by hand at T+1 to
release the recording Journey; no Journey starts from it; `mailchimp-journey-builder`
creates it before building that Journey). Each session in a series has its own prefix (for example
`aiw-01`, then `aiw-02`), changed when the site moves to the next session
(Correction 4 in `SKILL.md`), so one session's tags never mix with another's.

**Cross-series tags**, also registered with `mailchimp-journey-builder`:
`web-series-member` (never removed), `web-attended-2plus`, `web-manual-thread`
(**checked as an exclusion on every automated journey**), the Mini-Diagnostic's
own started and completed tags (ask Andrew or `mailchimp-journey-builder` for
their names; the diagnostic is not yet in its register), and `converted-discovery-booked` (exits every sequence).

A standalone page outside a GPS-AI site (only when Andrew asks for one) follows
the same convention with a prefix registered the same way.

Prefixes stay short and stable, since they appear in a dozen
places. No tag is ever deleted after a session - tags are the historical
record; retire the segment definitions instead.

Every journey checks, as its first steps, that one tag is present and the
conflicting tags are absent, so a tagging error cannot deliver two sequences to
one person. The checks are If/Else rules after the starting point; the entry
filter stays empty (`mailchimp-journey-builder`).

---

## 5. Email cadence

Pre-event: confirmation immediately (on a GPS-AI site, the site's own
confirmation Journey on its registration tag), value at T-7 07:30, reminder at
T-1 16:00, day-of at 08:00. On the Zoom route the reminders carry the Zoom
registration link, worded for people who stopped after the site's form
(Correction 4 in `SKILL.md`), and the day-of email is skipped for now: the
template's Zoom-route consent says "a reminder", singular (Andrew, 11 Nov
2026). It returns once the template's wording says "reminders". Post-event, all first sends at 08:00 the following morning:
full attendance three emails at day 0, 3 and 12; no-show three at day 0, 5 and
12; partial two at day 0 and 7.

All times AWST. Morning sends land before the working day fills; the
afternoon-before reminder lands while tomorrow is still being planned.

Every email carries sender identity, physical location, stated consent basis
and a functional one-click unsubscribe, per the Spam Act 2003.

On the Zoom route, Zoom's own reminder emails are switched **off**. Its
confirmation email stays **on**, because it carries the unique join link
Mailchimp cannot generate.

---

## 6. Sales handoff

Four behaviours pull a contact out of automation into a personal email from
Andrew within one business day: asked a live question, replied to the T-7 value
email, started but did not complete the Mini-Diagnostic, or downloaded the
highest-consequence artefact **and** started the diagnostic.

A contact in a manual thread carries `web-manual-thread`, which suspends every
automated sequence. Nothing damages a personal email faster than an automated
one arriving underneath it two days later.

---

## 7. Feedback survey

Five questions, identical every session so responses aggregate into a usable
dataset rather than several incomparable ones.

1. Overall rating, five-point scale.
2. Which framework element was most useful? Single choice, plus "none of them".
3. What will you actually do differently in the next month? Open text.
4. What would have made this session better? Open text.
5. Likelihood of recommending a GPS-AI session, zero to ten.

Question 2 aggregated across sessions shows which element the market feels most
acutely, which is direct input to the next topic. Question 3 is phrased as
intent rather than satisfaction, because intent is the better signal and it
produces testimonial material as a by-product.

Do not add a sixth. It reduces completion and tells you nothing these five do
not.

---

## 8. Run of show

| When | Action |
|---|---|
| T-21 | Confirm date. Create the Zoom meeting or webinar with Andrew (`gps-ai-website-integrations` `references/zoom.md`). On the Zoom route, add the registration question to Zoom's form. `gps-ai-website-integrations` wires the link into the site (`zoom.registerUrl`, or `ZOOM_JOIN_URL` with `event.where`). Build both polls |
| T-18 | `mailchimp-journey-builder` registers the tags and builds the journeys, including the site's confirmation and recording Journeys |
| T-16 | On the practice copy: a `+test` registration (`gps-ai-website-testing`) gets the confirmation and the right tags; prove the recording Journey with two fresh `+test` contacts (`mailchimp-journey-builder`, the recording Journey's proof step; the release test needs Andrew's yes); archive all test contacts the same day; then the go/no-go check. Test on a real phone. Fix anything found |
| T-14 | Andrew says yes; the registration page goes live through `gps-ai-public-site-builder` and `gps-ai-website-publish-and-verify`. LinkedIn post 1 |
| T-13 | Check the first real sign-ups are tagged and got the confirmation; run Workflow 5 ("nobody missed") |
| T-10 | LinkedIn post 2 |
| T-8 | Carousel |
| T-7 | Value email sends 07:30. Check mobile rendering |
| T-6 | LinkedIn post 3 |
| T-3 | Confirm the co-host and send them the runbook. Generate and test-scan the closing QR code |
| T-2 | Dry run |
| T-1 | Workflow 5 ("nobody missed") before the reminder. Reminder sends 16:00 (Zoom route: with the Zoom registration link). LinkedIn post 4. Zoom route: Andrew downloads Zoom's registration report (or sends a screenshot); pick three answers to open the Q&A with |
| Day 0, -30min | Pre-flight checklist. Waiting room open at -15min |
| Day 0 | The session |
| Day 0, +10min | Export the attendee report. Save the question log. Note both poll results |
| Day 0, +2hr | Run the attendance split (section 3): match, list unmatched attendees for Andrew, his yes, import, no-show tag, count check |
| Day 0, evening | Upload the full recording so the 08:00 emails can link to it. Put the link into the recording email, send a test and check the link opens, and make the recording Journey's no-wait copy in Draft (`mailchimp-journey-builder`) |
| T+1, 08:00 | The post-event journeys fire (three, or two on the site's own form route). Release the recording Journey to the recording requests, in one sitting: with Andrew's yes, add `<prefix>-recording-ready`, then switch to the no-wait copy (never pause the original first), then send by hand, with his yes, to anyone who asked in between (`mailchimp-journey-builder`) |
| T+1 | Process the cuts (Workstream G). Publish the toolkit links |
| T+2 | Send the manual sales-handoff emails |
| T+3 | Publish the first clip |
| T+7 | Publish the article |
| T+14 | Build the gated replay page. Publish the infographic |
| T+21 | Complete the post-session review |
| T+30 | Full recording expires. Confirm the teaching cut remains live behind the gate. Before it expires (from T+14), point the recording Journey's no-wait copy at the gated replay page, which a recording requester must be able to open without a hub sign-in; send a test and open it signed out. Ask Andrew whether people sent the full-recording link since T+1 get a note with the gated replay. Never turn the copy off while the site's recording form still writes this prefix's tag, or later requests get nothing; off, with Andrew's yes, only once the site moves to the next prefix, the registration route is off or the site is taken down. Retire the paused original (`mailchimp-journey-builder`, recording Journey step 5) |
