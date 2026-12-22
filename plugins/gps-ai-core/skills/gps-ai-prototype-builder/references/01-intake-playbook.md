# Reference 01 - Intake Playbook

Questions for each mode, asked one at a time, and the routing check that comes first.

## Routing check - does this belong here?

```
Does the page collect an email, register someone, or talk to Mailchimp?
  -> netlify-diagnostic-app-builder (any capture form, gate or diagnostic)
Is it part of a webinar system (registration, reminders, attendance)?
  -> gps-ai-webinar-production-line plans it; this skill builds only the
     standalone pages it specifies with no capture form (Mode T)
Is it a lead magnet funnel?
  -> gps-ai-lead-magnet-builder
Is it a multi-page site, or an app with sign-in or stored data?
  -> say so; gps-ai-app-prd-builder for apps
Otherwise:
  Thank-you or confirmation page            -> Mode T
  Worksheet, notes tool, print-to-PDF tool  -> Mode I
  Existing page or tool to fix              -> Mode R
```

## Questions by mode

Read any uploaded files first and ask only what they don't answer.

**Mode T - thank-you or confirmation page**
1. What has the visitor just done, and what should they feel next?
2. Event date, time and time zone for a countdown, if any?
3. Video to embed, or a placeholder?
4. Primary call to action: AI Opportunity Finder, discovery session, or both?
5. Calendar add links needed?

**Mode I - interactive tool**
1. What does the person fill in or work through, and what do they take away?
2. Does it need to print? If so, how many pages?
3. Text inputs, or read-only?
4. Should it remember entries between visits? (Use localStorage only in a standalone page, never in a Claude artifact preview.)

**Mode R - repair**
1. What is the symptom?
2. The existing files.
3. What has been tried already?

## Traps

- Asking about colours or fonts: they are fixed by `gps-ai-html-design-system`.
- Asking about content the uploaded files already answer.
- Building before the scope confirmation is approved.
