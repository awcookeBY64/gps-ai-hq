# Promotion and follow-up

Load for Phase 3 (promotion) and Phase 6 (follow-up). The email text below is a brief for `email-sequence-builder`, not final copy. Scheduling: apply the three scheduling rules in `gps-ai-webinar-production-line` (update the join link first, schedule at least 24 hours ahead, check against WA public holidays) to workshop reminders as well. Email copy for a workshop sequence goes to `email-sequence-builder` (Mailchimp), and `mailchimp-journey-builder` builds the Journey. Contact details, booking link and signature always come from `gps-ai-contact-and-cta-standards`; never type them here.

**Landing Page Copywriting**

**Formula: Problem → Solution → Proof → Call-to-Action**

**Essential Elements:**
1. **Headline:** Outcome-focused (e.g., "Build AI Governance That Enables, Not Blocks")
2. **Subheadline:** Qualification (e.g., "For mid-market COOs and IT Directors who need practical AI governance, not enterprise bureaucracy")
3. **What You'll Learn:** 5-7 specific, actionable takeaways (start with verbs)
4. **When & Where:** Date, time, timezone, platform, duration
5. **Who This Is For:** 3-4 bullet points (positive qualification)
6. **Who This Is NOT For:** 1-2 bullet points (negative qualification filters time-wasters)
7. **Your Instructor:** Brief credibility bio (credentials + experience + unique positioning)
8. **Social Proof:** 2-3 testimonials or client logos
9. **Investment:** Price with value justification
10. **Guarantee:** Risk reversal (if paid)
11. **FAQ:** 8-10 common questions
12. **CTA Button:** Action-oriented (e.g., "Reserve My Seat" not "Register")

**Email Sequence (B2B Corporate)**

```
T-14 DAYS: Initial Invitation (Early Bird)
Subject: "[Outcome] - New Workshop for [Audience]"
Content: Problem statement, workshop overview, early bird pricing
CTA: Register now (20% off)

T-10 DAYS: Social Proof Email
Subject: "What [Previous Attendee] said about [Topic]..."
Content: Testimonial, what makes this different, scarcity (only if true)
CTA: Secure your seat

T-7 DAYS: Value Stack Email
Subject: "Everything included in [Workshop Name]"
Content: Detailed deliverables, bonus materials, time investment ROI
CTA: Last chance for early bird pricing

T-3 DAYS: Urgency Email
Subject: "Final seats for [Workshop] - [Day]"
Content: Short reminder, urgency, logistics preview
CTA: Register now (standard pricing)

T-1 DAY: Logistics Email
Subject: "[Workshop] Logistics - Tomorrow at [Time]"
Content: Join link, what to prepare, technical requirements, schedule
CTA: Add to calendar

T-0 DAY (Morning): Final Reminder
Subject: "Starting in [X] hours - [Workshop]"
Content: Join link, last-minute logistics
CTA: Join now (if open registration) or See you soon
```

**Social Media Promotional Content**

**LinkedIn Post Sequence (3 weeks before):**

```
WEEK 3: Announcement Post
Hook: Problem statement or provocative question
Body: Workshop overview, outcomes, date/time
CTA: Link in comments to registration

WEEK 2: Value Post
Hook: "The #1 mistake [audience] makes with [topic]..."
Body: Preview one key framework or insight
CTA: Learn more at [workshop name] - link in comments

WEEK 1: Urgency Post
Hook: "[X] seats remaining for [workshop]..." (only if true)
Body: Who this is for, what you'll walk away with
CTA: Register before [deadline] - link in comments

WEEK 0 (Day Before): Final Call
Hook: "Tomorrow: [Workshop name]"
Body: Quick outcomes list
CTA: Last chance to join - link in comments
```

**Claude Prompt Template:**

```
SKILL: gps-ai-workshop-developer


WORKSHOP: [Name]
AUDIENCE: [Target participant profile]
OUTCOMES: [3-5 specific outcomes]
PRICE: [Investment amount]
DATE: [When]
EARLY BIRD: [Discount details]

GENERATE:
1. Landing page headline options (5 variations)
2. "What You'll Learn" section (7 bullet points)
3. Email subject lines for 6-email sequence
4. LinkedIn post for announcement
5. FAQ section (10 questions with answers)
```

---


---

### PHASE 6: POST-EVENT FOLLOW-UP

**Immediate (Within 24 Hours)**

**Email 1: Thank You + Recording**

```
SUBJECT: [Workshop Name] - Recording & Resources

Hi [Name],

Thank you for joining [Workshop Name] today. Your engagement and questions made it a great session.

As promised, here are your resources:

📹 RECORDING: [Link] (available for 30 days)
📊 SLIDE DECK: [Link]
📓 WORKBOOK: [Link]
🔗 ADDITIONAL RESOURCES: [Link]

WHAT'S NEXT:

I'd love your feedback - this 3-minute survey helps me improve:
[Survey Link]

CONTINUE THE CONVERSATION:

Want to dive deeper? I offer:
- 30-minute AI readiness consultations: [booking link from gps-ai-contact-and-cta-standards]
- AI Champions Programme: [Link]
- Custom workshops for your team: [email from gps-ai-contact-and-cta-standards]

Questions? Hit reply.

Best,
[signature block from gps-ai-contact-and-cta-standards]
```

**Feedback Survey (3-5 Questions)**

```
1. Overall, how would you rate [Workshop Name]?
   ☆☆☆☆☆ (5-star scale)

2. What was your #1 takeaway?
   [Open text]

3. What would have made this workshop even better?
   [Open text]

4. How likely are you to recommend this workshop to a colleague?
   (0-10 scale - NPS)

5. [OPTIONAL] Would you be willing to provide a testimonial?
   ☐ Yes, contact me
   ☐ No, thanks
```

**Short-Term Follow-Up (3-7 Days)**

**Email 2: Additional Resources + Testimonial Request**

```
SUBJECT: One more thing after [Workshop Name]...

Hi [Name],

Following up on [Workshop Name] - I hope you've had a chance to review the recording and materials.

BONUS RESOURCES:

Based on the questions during the session, I've compiled:
- [Resource 1]: [Link]
- [Resource 2]: [Link]
- [Case Study]: [Link]

HOW'S IMPLEMENTATION GOING?

Many attendees have asked about [common question from session].
I recorded a quick 5-minute video addressing this: [Link]

SHARE YOUR SUCCESS:

If [Workshop Name] was valuable, I'd be grateful if you'd:
- Share with colleagues who'd benefit
- Leave a testimonial (1-2 sentences): [Link]
- Connect on LinkedIn: [Profile URL]

NEXT STEPS:

Still thinking about [topic]? Let's talk:
- Book a 30-minute consultation: [booking link from gps-ai-contact-and-cta-standards]
- Explore AI Champions Programme: [Link]

Best,
Andrew
```

**Medium-Term Follow-Up (2-4 Weeks)**

**Email 3: Check-In + Upsell**

```
SUBJECT: Following up on your AI [topic] goals

Hi [Name],

It's been a few weeks since [Workshop Name]. I'm curious:

Have you been able to [specific action from workshop]?

Many attendees tell me the biggest challenge is [common obstacle].

If you're looking to accelerate your progress, I'm opening up [next opportunity]:

OPTION 1: AI STRATEGY CONSULTATION
One-on-one session to build your 90-day roadmap
Investment: $[price]
Book here: [Link]

OPTION 2: AI CHAMPIONS PROGRAMME
6-week cohort programme to build internal capability
Next cohort starts: [Date]
Learn more: [Link]

OPTION 3: CUSTOM WORKSHOP
Bring this training to your entire team
Custom designed for your context
Details: [email from gps-ai-contact-and-cta-standards]

Not ready for any of these? No worries.

Stay in touch - I send a monthly AI Intelligence Brief: [Subscribe]

Best,
Andrew
```

**Community Building**

**GPS-AI Workshop Alumni (Optional)**

```
PLATFORM: LinkedIn Group or Slack

PURPOSE:
- Ongoing peer learning
- Share implementation wins and challenges
- Early access to new content
- Quarterly live Q&A sessions
- Alumni-only discounts

MODERATION:
- Weekly discussion prompt from Andrew
- Share relevant articles/resources
- Facilitate peer connections
- Promote advanced offerings

VALUE:
- Builds community
- Generates testimonials and case studies
- Creates warm leads for consulting
- Provides ongoing value (justifies premium pricing)
```

---

