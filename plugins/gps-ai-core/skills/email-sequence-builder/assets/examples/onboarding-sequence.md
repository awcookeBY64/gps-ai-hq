# Client Onboarding Sequence

**Type**: Onboarding
**Target Tier**: N/A (all new clients)
**Emails**: 5
**Duration**: 2 weeks (14 days)
**Conversion Goal**: Onboarding Complete + First Deliverable Reviewed

## Contents
- SEQUENCE OVERVIEW
- EMAIL SEQUENCE
- MAILCHIMP BUILD BRIEF
- BRANCHING LOGIC MAP
- PERSONALISATION REQUIREMENTS
- COMPLIANCE CHECKLIST

---

## SEQUENCE OVERVIEW

**Purpose**: Guide new consulting clients through engagement kickoff, set expectations, deliver early value, and establish communication patterns.

**Metrics to Track**:
- Open rate (target: >70%)
- Click rate on resources (target: >40%)
- Reply rate (target: >50%)
- First deliverable reviewed (target: 100%)

**Exit Conditions**: 
- Onboarding complete (all emails delivered)
- Client requests removal
- Engagement cancelled

---

## EMAIL SEQUENCE

### Email 1: Welcome to GPS-AI

**Subject Line**: Welcome to GPS-AI - Let's get started
**A/B Variant**: *|FNAME|*, your AI transformation begins
**Preview Text**: What to expect over the next 30 days...

**Send Timing**: Day 0 (immediately upon client-active tag)
**Conditional Logic**: None

---

Hi *|FNAME|*,

Welcome to GPS-AI. I'm genuinely excited to partner with you and {{company}} on this AI transformation journey.

**Here's what happens next:**

**This week:**
- You'll receive login details for our collaboration space
- We'll schedule our kickoff call (if not already scheduled)
- I'll send you a brief intake questionnaire

**Over the coming weeks:**
- You'll receive your first deliverables (timeline in our kickoff call)
- We'll establish our communication rhythm
- You'll start seeing quick wins while we build the foundation

**What I need from you:**
- 15 minutes to complete the intake questionnaire (coming tomorrow)
- Availability for our kickoff call
- Names of any key stakeholders I should connect with early

**My commitment to you:**
- Clear, jargon-free communication
- No surprises - you'll always know what's happening
- Practical outcomes, not consulting theatre
- Honest advice, even when it's uncomfortable

If you have any questions before our kickoff, just reply to this email. I read every message personally.

Looking forward to getting started.

Andrew

—
Andrew Cooke
GPS-AI | Your AI Transformation Partner

📞 [Book additional time]({{calendar_link}})
📧 andrew.cooke@business-gps.com.au

---
[Compliance footer]

---

**CTA**: None (informational)
**PS Line**: None

---

### Email 2: Your Intake Questionnaire

**Subject Line**: Quick questionnaire (15 min)
**A/B Variant**: Before our kickoff - 5 questions
**Preview Text**: This helps me prepare for maximum value...

**Send Timing**: Day 1 (after Email 1)
**Conditional Logic**: None

---

*|FNAME|*,

To make sure our kickoff call delivers maximum value, I'd appreciate 15 minutes of your time on this intake questionnaire.

[Complete the questionnaire →]({{questionnaire_link}})

**What I'm asking:**

1. Current AI initiatives (what's running, what's planned)
2. Key stakeholders and decision-makers
3. Biggest challenges or concerns
4. Success definition (what does "good" look like in 6 months?)
5. Any constraints I should know about

**Why this matters:**

I want our kickoff to be strategic, not just administrative. Your answers help me come prepared with relevant questions and initial observations.

Most clients complete it in 10-15 minutes.

[Complete the questionnaire →]({{questionnaire_link}})

Thanks in advance.

Andrew

PS: If you'd prefer to discuss this verbally, let me know and we can cover it in our kickoff call instead.

---
[Compliance footer]

---

**CTA**: Complete questionnaire
**PS Line**: Alternative approach

---

### Email 3: Your Collaboration Space

**Subject Line**: Access to your GPS-AI workspace
**A/B Variant**: Your client portal is ready
**Preview Text**: Where we'll collaborate throughout our engagement...

**Send Timing**: Day 3 (after Email 2)
**Conditional Logic**: None

---

*|FNAME|*,

Your GPS-AI collaboration space is set up and ready.

[Access your workspace →]({{workspace_link}})

**What's in there:**

📁 **Deliverables Folder** - All outputs will appear here
📋 **Progress Tracker** - Current status and upcoming milestones
📑 **Reference Materials** - Relevant frameworks and resources
💬 **Discussion Thread** - Quick questions between calls

**How to use it:**

- Bookmark the link for easy access
- Check back after deliverables are mentioned in our calls
- Use the discussion thread for anything non-urgent
- Email me directly for time-sensitive items

I'll walk you through this briefly in our kickoff call, but wanted you to have access beforehand.

If you have any trouble accessing, just reply to this email.

Andrew

---
[Compliance footer]

---

**CTA**: Access workspace
**PS Line**: None

---

### Email 4: Before Our Kickoff

**Subject Line**: Preparing for our kickoff call
**A/B Variant**: What we'll cover in our first call
**Preview Text**: Agenda and what to bring...

**Send Timing**: Day 5 (or 1 day before kickoff if scheduled earlier)
**Conditional Logic**: Check if kickoff scheduled; adjust timing

---

*|FNAME|*,

Looking forward to our kickoff call {{kickoff_date}}.

**Here's what we'll cover:**

1. **Alignment** (15 min)
   - Confirm objectives and success metrics
   - Review stakeholder landscape
   - Clarify communication preferences

2. **Discovery** (20 min)
   - Current AI initiatives and status
   - Organisational context and constraints
   - Quick wins vs strategic priorities

3. **Planning** (15 min)
   - First deliverables and timeline
   - Key milestones over engagement
   - Questions and concerns

4. **Next Steps** (10 min)
   - Action items for both of us
   - Next meeting scheduled

**What to bring:**

- Any questions from our conversations so far
- Names of people I should meet early
- Thoughts on your intake questionnaire responses

**Meeting link:** {{meeting_link}}

See you {{kickoff_day}}.

Andrew

PS: If you need to reschedule, just reply and we'll find another time.

---
[Compliance footer]

---

**CTA**: Meeting link (informational)
**PS Line**: Reschedule option

---

### Email 5: Post-Kickoff Recap

**Subject Line**: Kickoff recap + next steps
**A/B Variant**: What we agreed + what happens next
**Preview Text**: Summary of our kickoff call...

**Send Timing**: Day 6 (day after kickoff call)
**Conditional Logic**: Send only after kickoff completed

---

*|FNAME|*,

Great kickoff yesterday. Here's a summary of what we covered and agreed:

**Key Objectives Confirmed:**
{{objectives_list}}

**Success Metrics:**
{{metrics_list}}

**First Deliverables:**
{{deliverables_list_with_dates}}

**Action Items:**

*Andrew:*
{{andrew_action_items}}

**|FNAME|*:*
{{client_action_items}}

**Next Steps:**

Your first deliverable will arrive {{first_deliverable_date}}. I'll send a heads-up email when it's in your collaboration space.

Our next scheduled call: {{next_call_date}}

**Quick reminder on communication:**

- **Urgent items**: Email me directly
- **Non-urgent questions**: Use the workspace discussion thread
- **Deliverable feedback**: Reply to the notification email or mark up the document

If anything isn't clear, just let me know. We're off to a strong start.

Andrew

—
GPS-AI | Your AI Transformation Partner

---
[Compliance footer]

---

**CTA**: None (informational)
**PS Line**: None

---

## MAILCHIMP BUILD BRIEF

For `mailchimp-journey-builder`:

```
Journey name: GPS-AI Client Onboarding
Trigger: client-active tag added (confirm the tag with Andrew)
Emails: 1 Welcome to GPS-AI (send at once); 2 Intake Questionnaire (wait 1 day);
        3 Collaboration Space (wait 2 days); 4 Before Kickoff (wait 2 days;
        timing may need adjusting to the kickoff date)
Email 5 (post-kickoff recap): sent manually, or by a separate mini-Journey triggered
        by a kickoff-completed tag, because its content comes from the actual call
Tags to add as emails send: one sent-marker tag per email (names to be confirmed)
Goal and exit: onboarding-complete tag ends the Journey
Open items: kickoff date and the Email 5 merge fields below
```

**Note on Email 5:** the post-kickoff recap needs personalisation from the actual call, so it is sent manually or by a separate Journey.


---

## BRANCHING LOGIC MAP

```
[Tag: client-active]
    ↓
[Email 1: Welcome] → Wait 1 day
    ↓
[Email 2: Questionnaire] → Wait 2 days
    ↓
[Email 3: Workspace] → Wait 2 days
    ↓
[Email 4: Before Kickoff]
    ↓
[Manual: Kickoff call happens]
    ↓
[Tag: kickoff-completed]
    ↓
[Email 5: Recap] (manual or triggered)
    ↓
[Tag: onboarding-complete]
```

---

## PERSONALISATION REQUIREMENTS

Email 5 requires manual input for:
- {{objectives_list}}
- {{metrics_list}}
- {{deliverables_list_with_dates}}
- {{andrew_action_items}}
- {{client_action_items}}
- {{first_deliverable_date}}
- {{next_call_date}}

**Recommendation**: Create Email 5 as a Mailchimp template with merge fields. Populate after kickoff call before sending manually.

---

## COMPLIANCE CHECKLIST

- [x] Clear sender identification
- [x] Physical address in footer
- [x] Professional unsubscribe option (clients can request removal)
- [x] Non-misleading subject lines
- [x] ABN displayed
- [x] Client relationship established (contract = express consent)
