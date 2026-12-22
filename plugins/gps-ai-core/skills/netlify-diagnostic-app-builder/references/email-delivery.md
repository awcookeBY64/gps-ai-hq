# Email delivery through a Mailchimp Journey (Mode F-B and Mode G)

GPS-AI's standard way to email someone after they submit a Netlify form: no Zapier, no SMTP service, no Mailchimp Transactional. The tag that `subscribe.js` already applies starts a Journey, and the Journey sends the email. Nothing in the code changes; everything is set up in Mailchimp.

```
Visitor submits the form
  -> subscribe.js: PUT member, then POST /tags (for example source-ai-decision-calibrator)
  -> Journey trigger "Contact tagged [tag]" fires (tag absent -> present)
  -> Journey's first email sends, usually within 5 to 15 minutes
```

Building and testing the Journey itself (emails, timing, cloning) belongs to `mailchimp-journey-builder`; this file covers the link between the app and the Journey.

## Is a Journey the right tool?

1. **Does the email change per person** (their score, a unique link)? If yes, either put the result into merge fields and use them in the Journey email, or consider Mailchimp Transactional (a paid add-on, not GPS-AI standard). If no, a standard Journey email.
2. **Must it arrive within 2 minutes?** If yes, a Journey is too slow; treat it as a separate, scoped decision with Andrew. If 5 to 15 minutes is fine, a Journey.
3. **Is the content a fixed asset** (PDF, template, tool link)? If yes, put its public link in the Journey email. If no, build a multi-email Journey (the diagnostic follow-up pattern).

For nearly every GPS-AI case the answer is: the existing tag triggers a Journey whose first email goes "Every day as soon as possible".

## Before setting up the Journey

- [ ] The tag `subscribe.js` applies exists in Mailchimp, lowercase-hyphenated, and matches the code character for character.
- [ ] For F-B, the asset link is public (for Google Drive, "Anyone with the link") - open it in a private browser window to prove it.
- [ ] The Journey email is written and approved before the Journey is switched on.
- [ ] No other Journey triggers on the same tag.

## Journey settings

| Setting | Value |
|---|---|
| Trigger | "Contact tagged [your-tag]" - exact match, case-sensitive |
| Filter who can enter | Empty - no conditions |
| First email schedule | "Every day as soon as possible" |
| Re-entry | On, minimum 5 minutes |
| Gap between later emails | 1 week for diagnostic sequences; none for delivery-only Journeys |
| Status | Active (green badge) - switch on last |

## Testing

Run the matching part of `test-protocol.md` (Part C for email delivery), plus:

| Check | Where | Expect |
|---|---|---|
| Tag applied | Mailchimp contact record | The exact lowercase tag |
| Journey entered | Journey > View report > Total started | Count has gone up by one |
| Email arrived | Inbox | Within 5 to 15 minutes |
| Link works | The email | Asset opens for someone not signed in |
| Nothing after 10 minutes | Spam folder first | Then `failure-modes.md` F8 to F10 |
