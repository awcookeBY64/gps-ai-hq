# Reference 01 - Content schema
## gps-ai-sector-briefing-builder

Contents: 1 How to use this file · 2 Placeholders · 3 The example (Legal) · 4 Field rules

## 1. How to use this file

Read in Phase 2. The content JSON is the single record of a briefing's words: fill it, get Andrew's approval, then build the page from the master (Reference 02). Save it beside the page, for example `<sector>-briefing/<sector>.content.json`.

The example below is the structure of the live Legal page (June 2026), cleaned to house style. It is illustrative only: its figures, quotes and sources have not been re-verified, so never reuse them without checking. Every new sector is researched from scratch (Reference 03).

## 2. Placeholders

Nothing is invented to fill a gap. Until Andrew confirms or a source is found, use a bracketed placeholder:

- `[verified statistic needed: topic]` for a number with no primary source
- `[source needed: claim]` for a regulatory or factual claim that could not be confirmed
- `[real anonymised client story]` for the vignette, until Andrew supplies a real one: sector, region, the problem, the result, and permission confirmed

`scripts/validate-briefing.py` fails a final page that still contains one (use `--draft` while they remain).

## 3. The example (Legal)

```json
{
  "meta": {
    "sector_id": "legal",
    "sector_label": "Legal",
    "sector_accent": "#2C5F8A",
    "source_tag": "legal-governance-checklist",
    "utm_campaign": "legal-sector-briefing",
    "lead_magnet": "AI Governance Checklist",
    "lead_magnet_desc": "The five governance questions every Australian law firm must answer before December 2026 - in a one-page PDF you can table at your next partners meeting.",
    "date_label": "June 2026",
    "audience_badge": "For Principals & Partners of Australian Law Firms"
  },
  "hero": {
    "title": "The Legal Profession's AI Reckoning Has Arrived",
    "subtitle": "What the 2026 research wave means for your practice, your pricing, your clients, and your professional obligations",
    "intro_para": "Australia is now one of the most AI-mature legal markets in the world - 98% of Australian legal professionals use AI in some capacity, outpacing the US, UK, and Canada. Yet experimentation is not transformation, and most firms are carrying hidden governance risk they have not yet named. The barriers to AI transformation in law are overwhelmingly human, not technical. The tools work. The ROI is demonstrable. What is missing is leadership.",
    "how_to_use": "This briefing is written to be read in sequence, shared with your management committee, and used as the basis for a structured conversation about where your firm sits and what decisions need to be made before December 2026. The 60-second self-check near the end will show you how urgently you need to act.",
    "archetypes": [
      {"label": "Managing partner of a commercial or corporate firm?", "text": "Your primary exposure is governance and pricing - addressed directly in the regulatory snapshot and the five questions."},
      {"label": "Founding partner of a boutique practice?", "text": "Your primary concern is competitive positioning and client retention - start with the SWOT and the practice area matrix."},
      {"label": "Senior partner at a mid-tier firm with national clients?", "text": "Your most urgent issue is the AI governance advisory opportunity your clients now need. The 'What This Means for Your Clients' section is written for you."}
    ]
  },
  "stats": [
    {"num": "90%+", "label": "Law firm leaders who have experimented with AI - experimentation is now universal, but governance is not", "source": "ALPMA/Dye & Durham Report, 2025"},
    {"num": "50%", "label": "Licensees with no policies addressing AI fairness or bias, and no audit mechanisms for AI outputs - half the profession is ungoverned", "source": "ASIC Report 798, 2024"},
    {"num": "98%", "label": "Australian legal professionals now using AI - the highest rate among comparable common-law jurisdictions worldwide", "source": "Clio Legal Trends Report, 2025"},
    {"num": "61%", "label": "Mid-size firms ranking client satisfaction as their top 2026 priority - what clients mean by \"satisfaction\" is now changing", "source": "Actionstep Midsize Law Firm Priorities, 2026"},
    {"num": "45%", "label": "C-suite executives reporting AI ROI below expectations - the gap between experimentation and genuine transformation is costly", "source": "Harvard Business Review, 2025"},
    {"num": "50%", "label": "Lawyers now calling AI a major threat - up 14 percentage points in a single year. The perception of urgency is accelerating fast.", "source": "Thomson Reuters Institute, 2026"}
  ],
  "argument": "Australian law firms are the most AI-exposed professional services sector in the world. They are experimenting broadly and governing almost none of it. A regulatory cliff is approaching - December 2026 - and most practices are not positioned for it. The firms that will define Australian legal practice in three years are not the ones with the most AI tools. They are the ones that made four deliberate decisions in 2026: they governed their AI use, they repriced their value, they developed their people deliberately, and they positioned themselves as the trusted AI governance adviser for their clients. This briefing is about those four decisions.",
  "regulatory": {
    "section_label": "Compliance & Governance Context",
    "section_title": "The regulatory environment governing AI in legal practice",
    "banner_text": "What Australian law firm principals must understand about AI obligations in 2026",
    "cards": [
      {"icon": "⚠️", "title": "ASIC REP 798 - AI Governance Failures", "body": "ASIC's 2024 review found 50% of licensees had no policies addressing AI fairness or bias, most did not inform clients about AI involvement in decision-making, and many had no monitoring mechanisms for AI outputs. [source needed: ASIC 2026 guidance to licensees on AI and cyber resilience]"},
      {"icon": "🔐", "title": "Privacy Act 1988 - ADM Transparency Rule", "body": "The Privacy Act's Automated Decision-Making transparency rule takes effect 10 December 2026. Law firms using AI to assist in advice, document review, or client recommendations must document and disclose AI involvement. Most firms are not yet compliant."},
      {"icon": "📋", "title": "Professional Conduct Rules - Duty of Competence", "body": "Solicitors' professional conduct rules in all Australian jurisdictions require competent practice. As AI tools become standard in legal work, competence increasingly includes understanding how those tools operate, their limitations, and how to supervise their outputs."},
      {"icon": "🛡️", "title": "Cyber Security Act 2024 - Ransomware Reporting", "body": "Firms over $3 million turnover must report ransomware payments within 72 hours. Law firms hold highly sensitive client data and are prime targets. AI tools that process client data add new attack surfaces if not properly governed."}
    ]
  },
  "pull_quote": {
    "bridge": "The research says the same thing, more plainly than most consultants will:",
    "quote": "The only real problem with AI adoption in law firms is the lawyers themselves - not as a criticism, but as recognition that the barriers are overwhelmingly human, not technical. The technology works. The ROI is demonstrable. What is missing is leadership.",
    "citation": "Practice Proof, January 2026 (citing ALPMA/Dye & Durham and Clio research)"
  },
  "swot": {
    "strengths": [
      {"title": "Legal judgement cannot be automated", "body": "AI compresses research, drafting, and document review time - but it cannot exercise the professional judgement, client relationship skills, and ethical reasoning that define excellent legal practice. The more AI handles routine tasks, the more valuable the human layer becomes."},
      {"title": "Document-intensive work yields dramatic efficiency gains", "body": "Clifford Chance reduced document review from three weeks to four days using AI, whilst flagging 31% more risk items. Firms that redeploy the hours saved into client advisory work will grow revenue without growing headcount."},
      {"title": "Trust and confidentiality are structural advantages", "body": "Legal professional privilege and the solicitor-client relationship create a trust framework that AI platforms cannot replicate. Clients in complex, high-stakes matters want a trusted solicitor exercising judgement - not an algorithm."},
      {"title": "SME firms can move faster than large firms", "body": "LEAP's 2026 profitability report notes that AI platforms built for large firms are poorly suited to SME legal practice. Boutique firms that deploy AI tools designed for their scale and reprice accordingly can now deliver quality indistinguishable from larger competitors at better margins."}
    ],
    "weaknesses": [
      {"title": "Billable hours reward inefficiency - and clients know it", "body": "The billable-hour model creates a structural disincentive to efficiency. As AI normalises faster delivery, clients will increasingly question invoices for tasks that AI can perform in minutes."},
      {"title": "Most firms have no AI governance framework", "body": "Despite 90%+ of firm leaders experimenting with AI tools, most Australian law firms have no formal AI governance policy, no AI use register, and no documented protocols for how AI outputs are reviewed before reaching clients."},
      {"title": "Junior lawyer development is at risk - and the culture makes it harder to fix", "body": "AI adoption creates a legitimacy inversion - junior lawyers often understand the tools better than senior partners but lack the authority to drive adoption decisions. This requires a principal to own it."},
      {"title": "Data handling for AI tools is largely ungoverned", "body": "Law firms routinely feed confidential client information into AI tools without assessing whether those tools meet the Australian Privacy Principles or the Cyber Security Act 2024."}
    ],
    "opportunities": [
      {"title": "Reprice to fixed fees before clients demand it", "body": "Firms that proactively introduce fixed-fee models for AI-enabled work capture the margin upside of efficiency gains. Firms that defend billable hours until clients force the issue will negotiate from weakness."},
      {"title": "Become the AI governance adviser for business clients", "body": "The firms that have worked through their own AI governance will be the ones clients trust to guide theirs. Firms that develop this capability in 2026 capture a new revenue stream that did not exist in 2024."},
      {"title": "Capture mobile demand from larger firms", "body": "As large firm fees rise and their AI adoption creates pricing dislocation, cost-sensitive SME clients are actively seeking alternatives. A well-positioned boutique practice is a compelling option."},
      {"title": "Specialise in sectors that need trusted legal AI guidance", "body": "Healthcare, financial services, aged care, and construction clients are navigating AI adoption under sector-specific regulatory frameworks. High-value, relationship-intensive work that resists commoditisation."}
    ],
    "threats": [
      {"title": "AI-native legal platforms are targeting your clients directly", "body": "Harvey, Luminance, CoCounsel, and a growing cohort of Australian legal AI platforms are positioning as direct substitutes for routine legal work. The clients most at risk are SMEs."},
      {"title": "Professional conduct liability for AI errors is crystallising", "body": "A solicitor who relies on an AI-generated summary without adequate review will not be able to attribute liability to the AI vendor. Most PI policies were written before AI-assisted practice was contemplated."},
      {"title": "Regulatory enforcement is imminent", "body": "The Privacy Act ADM transparency rule deadline is 10 December 2026. [source needed: regulator statement on AI governance enforcement]"},
      {"title": "The trust advantage erodes if AI is deployed carelessly", "body": "A single high-profile incident - AI advice causing harm, confidential data leaked through a vendor, or a matter lost due to unreviewed AI output - can destroy a practice's reputation."}
    ]
  },
  "client_layer": {
    "section_title": "What this means for your clients",
    "cards": [
      {"num": "01", "subtitle": "Your clients are in the same position you are", "title": "Their AI governance obligations are identical - and they are equally unprepared", "body": "The Privacy Act ADM transparency rule, the Cyber Security Act 2024, and ASIC expectations apply to your clients, not just to your practice. Most Australian businesses using AI in client-facing work have no governance framework, no AI use register, and no documented review process."},
      {"num": "02", "subtitle": "What clients mean by \"satisfaction\" is changing", "title": "Faster turnaround, transparent pricing, and AI literacy are becoming baseline expectations", "body": "The answer increasingly includes faster turnaround enabled by AI, transparent fixed-fee pricing that does not penalise efficiency, and confidence that their legal adviser understands the AI governance landscape they are navigating themselves."},
      {"num": "03", "subtitle": "The AI governance advisory opportunity is real", "title": "The firms that govern their own AI use are the ones clients will trust to advise on theirs", "body": "As AI becomes standard in business practice, clients will increasingly look to their trusted legal adviser for guidance on AI vendor contracts, AI liability allocation, regulatory compliance, and governance frameworks."}
    ]
  },
  "matrix": {
    "section_title": "AI impact across Australian legal practice areas",
    "intro": "Different practice areas have different AI adoption profiles, regulatory exposures, and competitive dynamics. Use this as a starting point for your partnership conversation.",
    "col_headers": ["Practice Area", "AI Readiness", "Key Tools Available", "Primary Risk / Governance Exposure"],
    "rows": [
      ["Commercial / Corporate", "High", "Harvey, CoCounsel, Luminance - contract analysis, due diligence, M&A", "Data sovereignty with offshore AI vendors; ADM transparency for advice-based outputs"],
      ["Property / Conveyancing", "High", "Actionstep AI, LEAP AI - title searches, contract prep, compliance", "Fixed-fee pricing pressure most acute; efficiency gains visible to clients immediately"],
      ["Employment Law", "Medium", "Research and drafting AI; limited specialist tools", "ADM exposure for advice on termination and discrimination; professional conduct risk"],
      ["Family Law", "Medium", "Document drafting, research AI - limited specialist tools", "Client trust is the moat; AI deployment must be invisible or fully disclosed"],
      ["Personal Injury / Litigation", "Medium", "Discovery review, case research, document management AI", "Liability for AI-assisted strategy; courts beginning to require AI disclosure"],
      ["Wills & Estates", "Lower", "Document automation, will-drafting tools", "Lower competitive threat now; trust dominant - but pricing pressure is coming"]
    ]
  },
  "imperatives": {
    "section_label": "For Law Firm Principals & Partners",
    "section_title": "Five questions every principal must answer in the next 90 days",
    "bridge": "These questions address the most acute governance risks and competitive gaps identified in the SWOT analysis above. Each is answerable within your current practice structure without external dependency.",
    "items": [
      {"num": "01", "question": "Does your AI governance policy actually exist - and would it survive an ASIC inquiry?", "body": "ASIC's REP 798 finding that 50% of licensees have no AI fairness policies is a preview of future enforcement. The Privacy Act ADM rule takes effect December 2026. The question is not whether your firm uses AI - 90%+ already do. The question is whether your use is documented, reviewed, and defensible."},
      {"num": "02", "question": "Have you actually read your AI vendor contracts against the Australian Privacy Principles?", "body": "Most AI vendor terms of service do not adequately address Australian Privacy Principles, data sovereignty, incident notification, or the ransomware reporting obligations of the Cyber Security Act 2024. This is a practical question with a specific answer for each tool your firm uses."},
      {"num": "03", "question": "Which practice area will you reprice first - before clients initiate the conversation?", "body": "Every firm that waits for clients to initiate the pricing conversation is starting from a weaker negotiating position, with less goodwill and less control over the margin outcome. The firms that move first set the terms of the conversation."},
      {"num": "04", "question": "How will your junior lawyers develop the skills AI is no longer requiring them to practise?", "body": "The deeper question is whether your firm has acknowledged the authority inversion that AI creates - junior lawyers often understand the tools better than senior partners but lack the authority to drive adoption decisions. That requires a principal to own the cultural challenge."},
      {"num": "05", "question": "What does your professional indemnity policy actually cover if an AI output causes harm?", "body": "Most professional indemnity policies were written before AI-assisted legal practice was contemplated. The question to take to your broker is specific: does your coverage address AI-generated advice errors, data breach through an AI vendor, and reliance on incorrect AI output?"}
    ]
  },
  "diagnostic": {
    "title": "Five questions. Honest answers only.",
    "sub": "Answer each question as your firm stands today - not as you intend it to be. There are no partial credits. This is designed to show you where the gaps are, not to score you.",
    "questions": [
      "Your firm has a documented list of AI tools approved for client-facing work, with a named person responsible for keeping it current.",
      "Your professional indemnity policy has been reviewed specifically for AI-assisted advice scenarios in the past 12 months.",
      "Your partnership has had a structured conversation about fixed-fee pricing for at least one AI-enabled practice area.",
      "Your firm has a documented process for reviewing AI outputs before they reach clients, understood by all fee-earners.",
      "Your AI vendor contracts have been reviewed against the Australian Privacy Principles and the Cyber Security Act 2024."
    ],
    "results": {
      "urgent": {"threshold": 3, "title": "⚠ Immediate action required - your firm has significant governance exposure", "body": "Three or more \"no\" answers means your firm is carrying material governance risk today. The December 2026 deadline is not the primary concern - an incident before that date would find you without the documentation or processes needed to demonstrate competent practice. A GPS-AI Discovery Session will identify your three highest-priority actions and give you a clear 30-day starting point."},
      "review": {"threshold": 1, "title": "→ Your firm is partially positioned - targeted action will close the gaps", "body": "One or two \"no\" answers is not a crisis, but each gap is a specific exposure. A 30-minute GPS-AI Discovery Session will identify which gap creates the most acute risk and the fastest path to closing it before December 2026."},
      "good": {"threshold": 0, "title": "✓ Your firm is well-positioned - the opportunity now is competitive advantage", "body": "Five \"yes\" answers means your firm is ahead of most. The next question is whether you are using that governance foundation to position as the trusted AI adviser for your clients - the highest-value opportunity in this briefing."}
    }
  },
  "transformation": {
    "title": "What the firms that navigate 2026 well will look like in 2028",
    "body": "The principals who navigate this period well will not be the ones with the most AI tools. They will be the ones who made four deliberate decisions in 2026 - and made them before they were forced to. Their practices will be more profitable, more defensible against regulatory scrutiny, and more valuable to clients than the ones they run today.",
    "decisions": [
      "They governed their AI use before ASIC required it - and can demonstrate it.",
      "They repriced at least one practice area before clients demanded it - and captured the margin.",
      "They developed their junior lawyers deliberately - and will not face a quality crisis in three years.",
      "They became the trusted AI governance adviser for their clients - before their competitors did."
    ]
  },
  "bio": {
    "vignette": "[real anonymised client story]"
  },
  "cta": {
    "heading": "Your firm's AI position is a governance decision - not just a technology one",
    "body": "Most law firm principals understand the urgency but are uncertain where to start. GPS-AI's 30-minute AI Strategy Discovery Session gives you a clear picture of where your firm sits, where your highest-value moves are, and what a realistic 90-day action plan looks like.",
    "process": "A Discovery Session is a structured 30-minute conversation - no slides, no sales pitch. Andrew reviews your firm's AI tool footprint, your regulatory exposure profile, and your current pricing model, then identifies your three highest-value moves. You leave with a clear starting point, not a proposal to think about."
  },
  "next_steps": {
    "intro": "These are not parallel options - they are a progression. Start with Step 01 and move through the sequence as your confidence and clarity build.",
    "steps": [
      {"num": "01", "title": "Share with your partnership or management committee", "body": "Forward this briefing or share the link ahead of your next partners meeting. Use the SWOT, the practice area matrix, and the regulatory snapshot as the basis for a structured discussion about where your firm sits and what decisions need to be made before December 2026."},
      {"num": "02", "title": "Book a GPS-AI Discovery Session", "body": "A 30-minute conversation with Andrew Cooke - no generic slides, no vendor pitch. A structured discussion about your specific firm, your regulatory exposure, and where the highest-value AI moves are for your practice area and client base."},
      {"num": "03", "title": "Request the AI Governance Gap Assessment", "body": "GPS-AI's structured assessment maps your firm's current AI practices against ASIC expectations, Privacy Act obligations, and ISO/IEC 42001. The output is a prioritised action list specific to your firm's size, practice mix, and regulatory profile."},
      {"num": "04", "title": "Ask about positioning as an AI governance adviser", "body": "If the most compelling opportunity in this briefing is becoming the trusted AI governance adviser for your clients - the new revenue stream that did not exist in 2024 - Andrew can walk you through what that positioning looks like and how to build it for a firm your size."}
    ]
  },
  "sources": "Clio Legal Trends Report 2025; Thomson Reuters Institute 2026 AI in Professional Services Report; ALPMA/Dye & Durham Changing Legal Landscape Report 2025; Actionstep 2026 Australian Midsize Law Firm Priorities Report (n=400); Harvard Business Review AI Survey 2025; ASIC Report 798 (2024); Privacy Act 1988 (Cth) - ADM Transparency Amendment; Cyber Security Act 2024 (Cth); Norton Rose Fulbright AI Compliance Primer 2025; Practice Proof January 2026; LEAP 2026 Profitability Report; Lawyers Weekly May 2026."
}
```

## 4. Field rules

### meta
- `sector_id`: lowercase and hyphenated; used in file names and the UTM campaign.
- `sector_accent`: the registry accent (`assets/sector-registry.json`); becomes `--sector`.
- `source_tag`: the registry's `proposed_source_tag` for a new sector (`source-<sector_id>-sector-briefing`), confirmed by `mailchimp-journey-builder` at hand-off. Legal keeps its legacy tag (Reference 04).
- `utm_campaign`: always `<sector_id>-sector-briefing`.
- `lead_magnet`, `lead_magnet_desc`: the name and one-line promise shown above the form. If the lead magnet does not exist yet, say so in the capture brief; `gps-ai-lead-magnet-builder` writes it.
- `date_label`: month and year the content is current to.

### stats (exactly 6)
- In this narrative order: (1) adoption or usage scale, (2) governance gap, (3) sector-specific exposure, (4) client or demand signal, (5) ROI gap, (6) urgency or threat trajectory.
- Each names a primary source and year (not a blog or "industry research") and has been through `gps-ai-content-verifier`, which hands dated claims to `citation-currency-checker`.
- No verified figure for a slot: `[verified statistic needed: topic]`.

### regulatory (4 cards)
- Sector-specific and current. Check every Act, rule and date with `legislative-compliance-checker` before the page is built.

### swot (4 per quadrant)
- Weaknesses item 3 names the authority inversion or culture tension specific to the sector.
- Opportunities item 2 carries the "trusted AI adviser for your clients" angle.
- Threats item 4 addresses reputational asymmetry (the upside is marginal, the downside can end a practice).

### imperatives (5, all questions)
- Written as provocations ("Does your policy actually exist?"), never as directives ("Write your policy").
- Question 1 is about whether a governance policy exists; question 5 is about professional indemnity or insurance cover for AI.

### diagnostic (5 statements)
- Positive statements of good practice, answered yes or no, each testable by a principal without specialist knowledge.
- Mapping: statement 1 to imperative 01, 2 to 05, 3 to 03, 4 to 01, 5 to 02.

### transformation (4 decisions)
- In order: governance, pricing or commercial model, people and capability, client advisory positioning.

### bio.vignette
- A real anonymised client story Andrew has confirmed, with permission: sector-specific, the problem found, the risk exposure, and the commercial result. Otherwise `[real anonymised client story]`.
- The bio itself is not in the JSON: the Long form (author block) and the Short form (hero strip) from `gps-ai-contact-and-cta-standards` Section 2 (Reference 02, Section 3).

### cta
- 30-minute session, never 45 or 90. The process paragraph is three plain sentences.

### Writing
- British English, hyphens never dashes, no banned words (`gps-ai-brand-qa` holds the list). Each card says one thing; no filler or repeated summaries.
