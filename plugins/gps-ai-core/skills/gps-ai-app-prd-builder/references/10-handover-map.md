# 10 - Hand-offs, definition of done and the client handover pack

This skill is the architect and planner. Specialist skills are the trades. Two skills doing the
same job drift apart and give conflicting instructions, so hand off rather than duplicate.

## 1. Hand-off map

| Skill | Hand off when |
|---|---|
| `founder-guided-golive` | Walking Andrew through putting any change live: SQL, Netlify upload, environment variables, secrets, live test |
| `netlify-diagnostic-app-builder` | Building, fixing or deploying any Netlify page that captures an email, registers someone or talks to Mailchimp: diagnostics, lead-magnet gates, webinar registration, capture forms |
| `gps-ai-lead-magnet-builder` | Planning a lead magnet funnel and writing its content, landing copy and nurture emails |
| `gps-ai-prototype-builder` | Stand-alone pages that collect no contact details: thank-you and confirmation pages, interactive worksheets, print-to-PDF tools |
| `app-ux-integration-plan` | A change to an existing app that spans several screens, a new tier or user type, or navigation. Its decisions come back to this skill's Decision_Log and PRD before any build brief |
| `awp-build-brief` and the other `awp-*` skills | Any work on the AI Workforce Planner. `awp-build-brief` is the hard gate before AWP code changes and takes small fixes directly; this skill's PRD and build plan are its inputs for structural work. AWP go-live checks are in `awp-netlify-supabase-deploy` |
| `supabase-netlify-invite-access` | Invitation-only access for a Netlify + Supabase app |
| `gps-ai-html-design-system` | Styling during the build; tokens for mockups |
| `gps-ai-contact-and-cta-standards` | Contact details and calls to action in GPS-AI apps |
| `mailchimp-journey-builder` | Creating or changing Mailchimp journeys, tags and merge fields |
| `ai-agent-builder` | An AI assistant (GPT, Copilot agent, Gem or Claude Project) rather than an app |
| `iso-42001-implementation` | Governance work beyond this app (AIMS, Statement of Applicability, policies) |
| `gps-ai-content-verifier` | Checking prices, legal dates and other changing facts cited in the PRD |
| `gps-ai-filing-system` | Where every project file goes; new project IDs and codes; which tools GPS-AI uses |
| `gps-ai-document-style-system` | A branded Word copy of the PRD or build plan, when Andrew or a client asks for Word |
| `gps-ai-brand-qa` | Before any client-facing deliverable (including the polished PRD) is finalised |
| `skills-changelog` | Recording changes to this or any other skill |
| `product-management:write-spec` | Specifications that aren't apps (a service offering, a process) |

**Boundary rule:** do not modify any existing skill while running this one. If a hand-off reveals
that another skill should change, propose the change to Andrew as a separate step and make it only
with his explicit yes.

## 2. Definition of done (PRD section 14)

All must be true:
1. Every requirement's "how we'll know it works" check has passed, with the date.
2. Every "Must fix before launch" security and AI risk is closed.
3. The go-live live test (via `founder-guided-golive`) has passed.
4. PRD, build plan and decision log are current and versioned.
5. Andrew has signed off; for client-owned apps the client has signed off and received the
   handover pack.

## 3. Client handover pack (client-owned apps)

Switches on PRD section 13 from intake, because ownership decisions shape the stack and accounts.

1. **Ownership and accounts:** a list of every service account (hosting, database, domain, email,
   payments, AI provider, GitHub), in the client's name, with GPS-AI's access level and when it
   ends. Transfer steps for any account GPS-AI set up temporarily.
2. **Credentials:** handed over through a password manager share or the client's own vault, never
   written in documents, email or chat. The client rotates any key GPS-AI has seen.
3. **Hosting and running costs:** what they will be billed, by whom, and the spending caps in place.
4. **Documents:** the PRD, build plan, decision log, risk register with open items, AI evidence pack
   (if AI is used) and a one-page "how this app works" summary for their staff.
5. **Support arrangement:** who fixes what, response times, how to request changes (and that
   changes start with a Change PRD), and what happens if the arrangement ends.
6. **Training:** a short walk-through for the client's admin, ideally recorded.
7. **Sign-off:** client name, role, date, "accepted / accepted with notes".
