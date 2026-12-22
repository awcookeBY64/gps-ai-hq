# Traffic and awareness

## Contents
- Why this is architecture, not context
- Traffic temperature (cold, warm, hot)
- Traffic-to-page match
- Message-to-market match
- Channel notes
- Awareness mismatch diagnosis
- The two-page rule

---

## Why this is architecture, not context

Where the traffic comes from and how aware the visitor is are the main structural constraints on a page. Get them wrong and no amount of copy, design or testing fixes the mismatch. The most common error is a page written for product-aware readers sent to problem-aware or unaware traffic.

---

## Traffic temperature

### Cold
**Who:** people who have never heard of the business, and may not know the solution category exists.
**Sources:** cold social audiences, video pre-roll, display ads, cold email, cold search content.
**What the page needs:**
- No assumed knowledge of the brand or method.
- Trust built from scratch, quickly.
- Education before selling; longer copy usually works better.
- A lead with the problem or a big idea, not the offer.
- Social proof from people the reader recognises or relates to.
- A low-friction ask: a free resource, a diagnostic, a low-ticket offer or a consultation, not a direct pitch for a large engagement.

Expect lower conversion; cold traffic is an investment in future warm traffic.

### Warm
**Who:** people with some familiarity: they've read content, received emails, attended a webinar or been referred.
**Sources:** email list, retargeting, referrals, repeat visitors, engaged followers.
**What the page needs:**
- A shorter introduction; they know who you are.
- The offer can lead.
- Specific method detail adds credibility rather than confusion.
- A more direct CTA.

Expect noticeably higher conversion than cold traffic; measure the two separately.

### Hot
**Who:** people actively looking for this offer or already deciding: branded searches, trusted referrals, people who have had a sales call.
**Sources:** branded search, direct referrals, post-call follow-up pages, high-intent search.
**What the page needs:**
- Minimal education.
- Remove the last objections and make the action easy.
- Keep it short; long copy can create doubt that wasn't there.
- A clear offer, risk reversal where it is genuine, an easy next step.

---

## Traffic-to-page match

| Traffic source | Temperature | Page lead | Copy length | CTA |
|---|---|---|---|---|
| Cold social prospecting | Cold | Problem or story | Long | Soft (resource or diagnostic) |
| Short-form video, cold | Cold | Curiosity or hook | Medium to long | Low commitment |
| Branded search | Hot | Offer or differentiator | Short to medium | Direct |
| Non-branded search | Warm to hot | Solution category | Medium | Medium to direct |
| Retargeting | Warm | Offer and a genuine reason to act now | Short | Direct |
| Email list | Warm to hot | Familiar, personal | Short | Direct |
| Webinar attendees | Hot | Offer and terms | Short | Very direct |
| Partner referral | Warm | Authority and offer | Medium | Medium |

---

## Message-to-market match

The fastest way to lose a visitor is an ad or post that promises one thing and a page that delivers another. On arrival, the visitor asks: "Is this what I clicked for?"

Three dimensions:
1. **Headline match** - the page headline echoes the ad or post that drove the click: not word for word, but clearly the same conversation.
2. **Offer match** - if the ad promises a free AI governance checklist, the page delivers that checklist, not a different offer.
3. **Tone match** - a warm, conversational ad leads to a warm, conversational page; an authoritative, data-led ad to an authoritative page.

Breaking any of the three raises bounce.

---

## Channel notes

### Paid social (Meta and similar)
- Interruption traffic: the audience wasn't looking for you.
- The first seconds of the ad must answer "is this for me?"
- Mostly mobile: the page must be fast and work well on a phone (check the device split in the page's own analytics).
- Retargeting is often where these funnels pay back.

### Google search
- Intent traffic: the audience is looking for a solution.
- Match the page to the search intent.
- Trust signals matter because visitors are comparing options.
- Speed matters: Google's Quality Score includes landing page experience.

### LinkedIn
- Professional context: authority and credentials carry more weight.
- Usually costs more per lead, with better B2B lead quality.
- Rarely converts on first touch; nurture is essential.
- Content-led funnels work well: a framework or diagnostic, then nurture, then a booking.

### Organic search
- Intent varies: informational pages build trust and end with a clear next step; transactional pages are built to convert as well as rank.
- Speed and Core Web Vitals affect both rankings and conversion.
- For SEO or AI-search visibility audits, use `small-business:seo-ai-visibility`.

### Email
- The highest-trust channel: the reader opted in.
- One clear CTA per email.
- Preview text matters as much as the subject line.
- Segmented sends usually beat one generic send to a varied list.

---

## Awareness mismatch diagnosis

Signals when auditing an under-performing page:
- [ ] High bounce compared with the site's own average, with well-targeted traffic: headline or relevance mismatch
- [ ] Good scroll depth but low conversion: an offer or trust problem, not awareness
- [ ] Low scroll depth on cold traffic: the opening failed to create relevance
- [ ] Strong conversion from email, weak from paid: awareness differs between channels
- [ ] Strong on warm retargeting, weak on cold prospecting: the page is written for warm readers

The fix is rarely "redesign the page". Usually it is one of:
1. A new headline matched to the awareness level of the main traffic source (brief the copy owner).
2. More education and trust-building for cold traffic.
3. Separate pages for traffic sources at very different awareness levels.

---

## The two-page rule

For any significant paid campaign, consider two page variants:

**Page A - cold traffic:** problem-led headline, an educational opening, more proof and trust signals, a lower-commitment CTA (resource or diagnostic).

**Page B - warm or retargeting traffic:** offer-led headline, assumes context, proof focused on results, a direct CTA to the main goal.

One page for both cold and warm traffic usually serves neither well. For GPS-AI, each page brief goes to `gps-ai-landing-page-copy-specialist`.
