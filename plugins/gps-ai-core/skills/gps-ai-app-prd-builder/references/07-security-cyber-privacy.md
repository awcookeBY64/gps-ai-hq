# 07 - Security, privacy and cyber risk

Every PRD gets this section, scaled by tier. The output is not a lecture on security; it is a
short list of what could go wrong with *this* app, how likely and how bad, what will be done
about it, why, and in which build stage. Think of it as the building inspector's report, written
before the house is built so the fixes are part of the plans.

Contents: 1. Depth by tier · 2. Privacy baseline · 3. Seven-area cyber assessment · 4. Common
risks in Andrew's stack · 5. Risk register · 6. Remediation plan · 7. Accuracy rules

## 1. Depth by tier

| Tier | Privacy baseline | Cyber assessment | Output |
|---|---|---|---|
| 1 | Short: usually "no personal data stored" confirmed | Light checklist across the seven areas (one line each) | 3-5 risks in the register |
| 2 | Full | Standard: each area assessed against this app | Register of typically 5-11 risks |
| 3 | Full, plus data-flow table | Full: each area in depth, OWASP ASVS used as the checklist for logins, access and data | Full register, typically 9-21 risks |

Overrides: payments, sensitive personal data (health, financial, employment, children) or
client-owned apps pull the assessment up to at least Tier 2, and usually Tier 3.

## 2. Privacy baseline (all tiers)

Answer each in plain English in PRD section 11:

1. **What personal data is collected, and why** (purpose for each item; collect nothing "just in
   case").
2. **Where it is stored** - provider and country (e.g. Supabase Sydney region; Mailchimp in the
   US) - **and who can access it** (people and services).
3. **How long it is kept, and how it is deleted** (including when someone asks).
4. **Australian Privacy Principles (APPs):** the collection notice users see, the privacy policy
   link, use only for the stated purpose, overseas disclosure (APP 8) when data goes to US-based
   services such as Mailchimp or an AI provider, access and correction requests, and security of
   the data (APP 11). Note: the Privacy Act's small-business exemption may apply to GPS-AI, but
   many clients are covered, and following the APPs is the expected standard for a governance
   consultancy. Recommend compliance regardless.
5. **Spam Act 2003** for any email capture: consent (an unticked box or clear statement, with
   double opt-in recommended), sender identification, and a working unsubscribe in every message.
6. **Notifiable Data Breaches scheme:** what counts as an eligible breach, who decides, and the
   first steps (contain, assess within 30 days, notify the OAIC and affected people if serious
   harm is likely). For GPS-AI apps, record who would do what in the incident section.

Also flag, for checking at the time of writing: recent Privacy Act reforms (for example the
statutory tort for serious invasions of privacy, and privacy-policy transparency requirements
for automated decisions that significantly affect individuals). Verify the current position and
commencement dates by web search; do not state them from memory.

## 3. Seven-area cyber assessment

For each area: what applies to this app, what could go wrong, current or planned protection.

1. **Logins and access** - who can get in and what they can reach. Strong sign-in (magic links or
   passwords with lockout; multi-factor for admins), roles, admin pages protected, sessions that
   expire, the owner's own access checked before go-live.
2. **Data protection** - encryption in transit (HTTPS everywhere) and at rest (provider default),
   database access rules (Supabase Row Level Security on every table), backups and a tested
   restore, data minimisation.
3. **Secrets and keys** - API keys and passwords live only in the hosting provider's environment
   variables or a password manager; never in page code, documents, screenshots or chat. Separate
   keys for test and live. A plan for rotating a key that leaks.
4. **Input handling** - every form and upload treated as untrusted: validation on the server, not
   just the page; protection against injection and cross-site scripting; file type and size
   limits on uploads; safe handling of text pasted into AI prompts (prompt injection).
5. **Third parties and dependencies** - each connected service's security and data location;
   code libraries from reputable sources, pinned versions, removed when unused; what happens if a
   provider is down or changes terms. Include analytics and session-recording tools (for example
   Microsoft Clarity or Hotjar): they can capture what people type or paste, so mask or switch them
   off on pages where personal or confidential text is entered.
6. **Abuse and availability** - spam and bot sign-ups (honeypot field or CAPTCHA), rate limits on
   functions, spending caps and alerts on AI and other usage-billed services, denial-of-wallet
   (someone running up your AI bill), payment fraud controls via the payment provider.
7. **Monitoring and incident response** - how problems are noticed (error alerts, function logs,
   uptime checks, a weekly glance list for Andrew), who is told, the first three steps in an
   incident, and the data-breach path from §2.6.

**Reference standards:** OWASP Top 10 (current edition) for all tiers; OWASP ASVS (current
version) as the checklist for Tier 3; the ASD Essential Eight where relevant to the organisation
running the app, especially for client-owned apps (it applies to their environment, not just the
app). Name the standard; don't quote control numbers you haven't verified.

## 4. Common risks in Andrew's stack (check each one)

| Stack piece | Typical risk | Typical fix |
|---|---|---|
| Netlify static pages | Secret key placed in page JavaScript | Move the call into a Netlify Function; key in environment variables |
| Netlify Functions | Open endpoint anyone can call repeatedly | Origin check, rate limit, input validation, honeypot |
| Supabase | Tables readable by anyone because Row Level Security is off; service key exposed | RLS on every table with tested policies; service role key only in functions |
| Mailchimp | Consent not recorded; tags or merge fields colliding with other apps on the shared audience | Consent wording and double opt-in; namespace with the app code |
| Stripe / payments | Trusting the browser's "payment succeeded" | Confirm payment by the provider's webhook on the server; test mode first |
| AI APIs | Runaway costs; personal data sent unnecessarily; prompt injection | Spend cap and alerts; send the minimum; separate instructions from user text; human review |
| Netlify Drop deploys | No version history; hard to roll back | Keep each stage's zip; recommend GitHub from Tier 2 |

## 5. Risk register (PRD section 11)

```
| ID | Risk | What it means in plain English | Likelihood | Impact | Priority | What we'll do (how) | Why it matters | Build stage |
|---|---|---|---|---|---|---|---|---|
| S1 | Database tables readable without login | Like leaving the filing cabinet unlocked in reception: anyone who finds the address can read every record | Medium | High | Must fix before launch | Turn on Row Level Security for every table; test with a logged-out browser | Personal data exposure; NDB notification; reputational harm for a governance firm | Stage 1 |
```

Likelihood and impact: **Low / Medium / High**, with a one-clause reason when not obvious.

**Priority:**
1. **Must fix before launch** - any High impact risk, or Medium impact with Medium/High
   likelihood. These are in the definition of done.
2. **Fix soon after launch** - Medium impact with Low likelihood, or Low impact with High
   likelihood; give a target date.
3. **Monitor** - Low/Low; say what would trigger action.

## 6. Remediation plan

1. Every risk is assigned to a named **build stage** (or "post-launch: <date>" for priority 2,
   "monitor: <trigger>" for priority 3). Approval gates are not build stages: if a risk needs a
   decision from Andrew first, put the decision in the open questions and still name the stage
   where the fix will be built.
2. Use the priority levels honestly. If every risk comes out "Must fix before launch", check the
   ratings again; a register where everything is urgent doesn't help Andrew decide what matters.
3. Each stage in the build plan lists the risk IDs it covers, and its check includes a test for
   them where practical (e.g. "open the data page logged out: you should see nothing").
4. "Must fix before launch" items are all closed before go-live; they appear in the definition of
   done.
5. Repeat the assessment before go-live and after any significant change (new data, new
   integration, new user type, AI added), and record the date in the PRD change history.
6. For client-owned apps, hand the register over in the handover pack with the open items, so the
   client knows what they are taking on.

## 7. Accuracy rules

- Describe protections that the chosen tools actually provide; if unsure whether a provider
  offers something (e.g. an Australian region, a spending cap), check by web search before
  writing it into the plan.
- Never include working attack code or step-by-step exploitation detail; describe risks at the
  level needed to fix them.
- Never ask Andrew to paste a secret into chat (see `founder-guided-golive`).
