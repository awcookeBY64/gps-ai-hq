# The five use modes

Build the page once, then choose the mode with `build_page.py --mode`. The content stays the same; only the wrapping changes.

| Mode | Switch | What it adds | Where it goes |
|---|---|---|---|
| Workshop (on screen) | `--mode workshop` | Larger text for projection. No analytics, no call to action | Andrew's laptop or a private claude.ai artifact |
| Participant take-home | `--mode takehome` | The next-step panel, so the page works without Andrew there | Sent after a session, or the participant hub |
| Public lead magnet | `--mode leadmagnet` | GA4 and Clarity, the next-step panel, the Andrew card (Block B), then the booking call to action with tracking tags and the email chooser. Trust before the ask. Email gate on the PDF download only (Andrew, 21 Nov 2026): the page and the Copy button stay free | A public page. The email gate, landing page and Mailchimp tagging belong to gps-ai-lead-magnet-builder and netlify-diagnostic-app-builder |
| Client version | `--mode client --client "Name"` | "Prepared for" line; hidden from search engines. Add client examples by copying the content file into the client project and adding an industry entry for them | Private: the client project folder, never published publicly |
| AI & Business Growth Hub member resource | `--mode hub` | The next-step panel; hidden from search engines; no analytics (the hub has its own) | Placed in the member hub by gps-ai-member-hub-builder |

## Rules that apply to every mode

- Contact details, the Andrew card, the email chooser and the call-to-action wording come only from `blocks/`, which are verbatim copies from gps-ai-contact-and-cta-standards. Never type them in.
- The booking link carries `utm_campaign` from the content file (`settings.cta.utm_campaign`). Add the slug to the tool slug register in the contact standards skill when the page first goes live.
- The footer carries "GPS-AI. AI that works for people." and "© Andrew Cooke" with the current year, worked out in code.
- Run `test_page.py` on every mode you ship. It checks each mode shows what it should.
- Next-step wording is marked `TO CONFIRM` until Andrew approves it; `build_page.py` warns while it is. FFWA's is confirmed (25 Nov 2026): one shared next step for AI change and workplace change, and the customers edition its own (engine v1.10).
- **Sequence kits (from v1.7):** an edition may carry its own booking heading and body in `cta` (keep the standard buttons); the PDF email step is a hook, `window.KIT_PDF_GATE(done)`, defined by the site that hosts a lead magnet page.

## Where the kits live (Andrew, 21 Nov 2026)

The AI & Business Growth Hub members' area is a GPS-AI website built from the site templates (gps-ai-website-starter), with member sign-in. Member versions of every kit go there (`--mode hub`). Some pages are also open to non-members, for example as lead magnets: put those on the same site's public pages where possible, so answers still carry automatically between FFWA and the lens pages; a page published anywhere else falls back to the Copy button.
