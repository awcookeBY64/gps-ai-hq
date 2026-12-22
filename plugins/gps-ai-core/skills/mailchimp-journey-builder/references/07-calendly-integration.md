# Reference 07 - Calendly Integration

Load for any Journey driving contacts to Calendly. Covers event setup,
attribution gap, and exit-on-booking patterns.

---

## Contents
1. SECTION 1 - THE ATTRIBUTION GAP
2. SECTION 2 - ATTRIBUTION OPTIONS
3. SECTION 3 - CALENDLY EVENT CONFIGURATION
4. SECTION 4 - MULTI-JOURNEY CALENDLY STRATEGY
5. SECTION 5 - POST-BOOKING JOURNEY EXIT

---

## SECTION 1 - THE ATTRIBUTION GAP

**Calendly does not forward UTM parameters to GA4 by default.** Email
click sends contact to a Calendly page; Calendly doesn't have your GA4
tag; GA4 never sees the click. Attribution stops at Calendly's door.

This catches most teams by surprise. Mailchimp shows clicks happening;
GA4 shows zero email traffic; everyone wonders what's broken. The answer
is architectural, not a bug.

Three paths to fix, in order of sophistication.

---

## SECTION 2 - ATTRIBUTION OPTIONS

### Option A - Trust Mailchimp's click tracking (simplest)

**Gives you:** per-email click rates in Journey report, per-link click
counts, answer to "which email drives the most Calendly clicks"

**Doesn't give you:** booking attribution per email, cross-platform
funnel visibility in GA4

**When:** v1 launch, <100 clicks/month, pragmatic default.

**Setup:** nothing - Mailchimp click tracking is automatic.

### Option B - Calendly → GA4 integration (recommended at scale)

**Gives you:** full attribution from email click → event page view →
booking completion, in GA4

**When:** once you have 50+ clicks/month or want per-email optimisation.

**Setup:**
1. GA4 → Admin → Data Streams → copy Measurement ID (`G-XXXXXXXXXX`)
2. Calendly → Integrations → Google Analytics → paste ID → save
3. Calendly → Account → Tracking → enable default events (page view,
   schedule page view, invitee added, invitee canceled)
4. Verify in GA4 Realtime: open Calendly event page with UTM-laden URL,
   confirm session appears with campaign attribution
5. GA4 → Admin → Events → create conversion event `booking_confirmed`
   matching Calendly's "invitee added" event; mark as conversion
6. End-to-end test: click from real test email, complete test booking,
   verify GA4 Reports → Acquisition → filter by campaign shows the conversion

### Option C - Pre-Calendly landing page (most sophisticated)

Own-domain landing page with GA4, embeds Calendly or redirects to it.
Full attribution control, adds remarketing capability, supports A/B
testing. Overkill for GPS-AI's current scale.

**When:** 500+ clicks/month, per-click optimisation commercially meaningful.

### GPS-AI recommendation by stage

| Stage | Option |
|---|---|
| Journey v1 launch | A - trust Mailchimp |
| After 50+ clicks/month | Upgrade to B |
| After 500+ clicks/month | Consider C |

---

## SECTION 3 - CALENDLY EVENT CONFIGURATION

Every Journey driving to Calendly needs a purpose-matched event.
Generic "Discovery Session" pages break conversion when the Journey
emails set specific framing expectations.

### 3.1 Event basics (GPS-AI standard)

```
Name:         GPS-AI Discovery Session
URL slug:     gps-ai-discovery-session
Duration:     30 minutes
Calendar:     Andrew's primary
Meeting type: Video (Zoom or Google Meet)
Timezone:     Australia/Perth (or contact's detected)
```

### 3.2 Event description

Must match the framing of the Journey emails. If the emails talk
about rebuilding a strategy kernel, the Calendly page cannot open with
"Let's talk about AI". Use the canonical context-specific description
for each Journey's discovery session. For Strategy Health Check:

> Most leaders have a strategic plan. Very few have a real strategy.
>
> You've already taken the Strategy Health Check. You've seen the score.
> You probably already know, in your gut, which dimension is doing the
> most damage.
>
> This session is about what to do next.
>
> [Full description continues per gps-ai-contact-and-cta-standards skill]

### 3.3 Booking form fields - keep minimal

Required: Name, Email. Every extra field reduces conversion.

Optional (maximum one): "What's the one strategy question you're sitting
with right now?" - surfaces context before the call.

Do NOT require: phone number (kills first-time conversion), company name
(inferable from email domain), role (can discuss on call).

### 3.4 Buffer and availability

- Before event: 5 min (prep and context recall)
- After event: 15 min (notes and follow-up capture)
- Available slots: 3-5 days/week, morning AND afternoon (respect leader
  calendars - don't just offer 9-to-5)
- Maximum 3 back-to-back slots (prevent exhaustion)

### 3.5 Confirmation and reminders

- Confirmation email: immediate, with meeting link
- Reminder 1: 24 hours before
- Reminder 2: 1 hour before
- Branded with GPS-AI logo and colours

### 3.6 Post-booking redirect

Optional: redirect to a thank-you page on `gps-ai.com.au` offering one
piece of pre-read material (e.g. Rumelt primer for Strategy Health Check
bookings). Keeps the conversation momentum going.

---

## SECTION 4 - MULTI-JOURNEY CALENDLY STRATEGY

### Option 1: single event, UTM-distinguished

All Journeys link to the same Calendly event; distinguished by UTM
parameters in GA4.

**Pros:** simpler calendar management, consistent booking experience
**Cons:** can't customise event description per Journey source

### Option 2: per-Journey events

Each Journey has its own dedicated event
(`strategy-health-check-discovery`, `ai-readiness-discovery`, etc.).

**Pros:** maximum framing match
**Cons:** calendar management complexity grows linearly

### GPS-AI recommendation

- 1-3 active Journeys → Option 1 with UTM distinction
- 4+ active Journeys → migrate to Option 2

---

## SECTION 5 - POST-BOOKING JOURNEY EXIT

Contacts who book should stop receiving the follow-up sequence -
otherwise you're nurturing someone already converting.

### Option 1 - Calendly webhook → Zapier → tag (most reliable)

1. Calendly webhook fires on booking creation
2. Zapier catches webhook
3. Zapier applies `converted-discovery-booked` tag to Mailchimp contact
4. Each email step has a pre-send check: "if contact has
   `converted-discovery-booked`, skip"

Requires Zapier. Most reliable.

### Option 2 - Goal-based exit

Journey settings → Goals → add goal "Contact visited [Calendly URL]"
→ action = End Journey.

Simpler but fires on visit, not actual booking. A contact who opens
Calendly and doesn't book still exits.

### Option 3 - No exit logic

Accept that a small percentage receive follow-up emails after booking.
Monitor complaint rates; upgrade if complaints appear.

### GPS-AI recommendation

- v1 → Option 3 (acceptable at low scale)
- Once Zapier is in the stack → Option 1
