# Tech Stack - GPS-AI

Confirmed technology stack for content production and distribution.
Items marked [ASSUMPTION] must be verified in FIRST-RUN CONFIGURATION.
Items marked [CONFIRMED] are known from Andrew's established setup.

## Contents
- Email Marketing
- Social Media
- Website & Landing Pages
- Infographics & Visual Content
- Operations & Automation
- Third-Party Publications
- Content Tracking
- Video / Audio
- Speaking & Events
- Update Log

---

## Email Marketing

| Tool | Role | Status |
|---|---|---|
| **Mailchimp** | Broadcast newsletters, one-off announcements, welcome sequences, AND all automated/triggered nurture sequences (Classic Automations) | [CONFIRMED] |
| **ActiveCampaign** | Not used | [CORRECTED 14 August 2026 - Andrew confirmed Mailchimp only] |

**Split logic - corrected 14 August 2026**: Mailchimp handles everything -
manual/broadcast sends (weekly newsletter, one-off announcements) AND all
triggered, automated sequences (post-diagnostic nurture, re-engagement,
onboarding) via Classic Automations. There is no second platform to route
between. The row above previously said ActiveCampaign handled all automated
work - that was never accurate for Andrew's actual setup.

Mailchimp send time: Monday 6:00am AWST (confirmed preference).

---

## Social Media

| Tool | Role | Status |
|---|---|---|
| **LinkedIn** | Primary thought leadership and distribution channel | [CONFIRMED] |
| **Scheduling tool** | Social scheduling for LinkedIn posts (Buffer or SocialBee; Andrew has mentioned SocialBee) | [ASSUMPTION - confirm which one is active] |

LinkedIn posting schedule: Tuesday, Wednesday, Thursday (3×/week).
If no scheduling tool is active, use native LinkedIn scheduling (schedule up to 3 months ahead).

**LinkedIn assets Andrew manages**:
- Personal profile (Andrew Cooke)
- GPS-AI Company Page [status: confirm]
- LinkedIn Newsletter [status: ASSUMPTION - not yet live; treat as Phase 2]

---

## Website & Landing Pages

| Tool | Role | Status |
|---|---|---|
| **Netlify** | Website hosting, landing pages, diagnostic app deployment | [CONFIRMED - primary assumption; verify platform] |
| **ScoreApp** | Diagnostic lead capture and scoring | [ASSUMPTION - confirm if active] |

Blog publishing: Netlify-hosted; 2 posts/month.
Lead magnets: Netlify-hosted HTML apps or PDF delivery via Mailchimp.
If ScoreApp is not active, all diagnostic lead capture defaults to Netlify-native
forms connected to Mailchimp.

---

## Infographics & Visual Content

| Tool | Role | Status |
|---|---|---|
| **Nano Banana** | Infographic image tool, used occasionally (confirmed 11 October 2026; prompt packs from infographic-ideation) | [CONFIRMED] |
| **Canva** | Secondary visual production (social graphics, quote cards) | [CONFIRMED] |

GPS-AI brand in both tools: use the palette and the Barlow font from `gps-ai-html-design-system` (the single source for colour values; do not copy hex codes here).

---

## Operations & Automation

| Tool | Role | Status |
|---|---|---|
| **Notion** | Content inventory, project management, roadmap tracking | [CONFIRMED] |
| **Zapier** | Automation between tools (e.g., ScoreApp → Mailchimp) | [CONFIRMED - corrected 14 August 2026, was "ScoreApp → ActiveCampaign"] |

Notion content inventory location: [to be specified - update this file after first run]

---

## Third-Party Publications

| Publication | Role | Status |
|---|---|---|
| **Accountants Daily** | Primary third-party thought leadership channel | [CONFIRMED - published previously] |
| **CA ANZ In The Black** | Target publication for governance/accounting content | [ASSUMPTION - warm relationship; confirm submission process] |
| **AICD Company Director** | Target for board governance AI content | [FUTURE - Phase 3+] |

Accountants Daily: 800-1,200 words, Word document submission. Soft CTA only (bio + URL).
Submission cadence: quarterly. Editor relationship: [confirm contact name and email].

---

## Content Tracking

| Tool | Role |
|---|---|
| **Google Analytics** | Website traffic, UTM campaign tracking |
| **Mailchimp Analytics** | Email open rates, click rates, unsubscribes |
| **LinkedIn Analytics** | Post reach, engagement, follower growth |
| **Netlify Analytics** | Page views, diagnostic app completions |

UTM naming convention (apply to all links in all distributed assets):
```
utm_source   = [linkedin / mailchimp / netlify / accountants_daily / referral] (removed "activecampaign" 14 August 2026 - not used)
utm_medium   = [post / newsletter / carousel / email / article / lead_magnet / diagnostic]
utm_campaign = [pillar-topic-YYYYMM - e.g., gov-iso42001-accounting-202604]
utm_content  = [variant - e.g., hook_post / framework_post / email_3 / slide_7_cta]
```

---

## Video / Audio

Status: **Active as of 14 August 2026** (corrected - previously listed as
Phase 4/not yet confirmed). A voiceover-over-slides video script and Descript
narration package were built and validated end-to-end in the Review Ceiling
Model campaign, using gps-ai-report-video-pipeline + descript-video-producer.
Route video/audio script requests there - see skill-routing.md.
Likely platforms when published: LinkedIn Video, YouTube (shorts + long-form) -
still to be confirmed with Andrew which platform(s) this specific video will
actually publish to.

---

## Speaking & Events

| Platform | Role |
|---|---|
| **CA ANZ events** | Primary speaking channel - accounting/professional services |
| **AICD events** | Board governance and AI content |
| **Mindshop** | Business advisory AI content |
| **South Regional TAFE** | VET/education AI - education-provider angles in ai-transformation-consulting |
| **Regional Development Australia** | Regional business AI - community impact angles |

Abstract submission lead time: 4-6 months before event date.
Abstract bank: maintain 3 ready-to-submit abstracts at all times (refreshed quarterly).

---

## Update Log

| Date | Change | Changed by |
|---|---|---|
| [Date of first run] | Initial configuration from First-Run setup | Andrew / Claude |
| 14 August 2026 | Corrected ActiveCampaign → Mailchimp-only (Andrew confirmed he does not use ActiveCampaign); fixed Arial → Barlow for HTML/digital assets; updated Video/Audio status from "Phase 4, unconfirmed" to Active, following the Review Ceiling Model campaign build | Andrew / Claude |
| | | |
