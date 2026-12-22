# 01 - The Build Your App article blueprint

Contents: 1 What the reader should leave with · 2 Section order · 3 Screenshots · 4 Claims and disclaimer · 5 Critique from the reader's seat · 6 Page standards · 7 Known defect to fix

## 1. Three outcomes

After reading, the reader can:
1. Say what the app does and whether it suits them.
2. Say what they need first and which risks to check before connecting work accounts.
3. Build a safe version of their own, starting on invented data.

Test each draft against these three. A section that serves none of them is cut or merged.

## 2. Section order (the Meeting prep article, 14 December 2026)

Seven groups. Names in bold; the reader's question in brackets.

1. **Hook and what it does** - opening line, the problem (scattered context), three things it does. [Is this for me?]
2. **Why it matters and how it works** - five plain steps; link to governance habits. [What is going on under the bonnet?]
3. **See it in action** - five invented-data screenshots with captions. [What does it look like?]
4. **What you need first, and how it differs from Claude Duet** - plan, connectors, attendee lists, permission, time. [Can I do this, and is it just Duet?]
5. **Build yours** - three questions before pasting, the quick-start prompt, the full-interview prompt, "what happens next", the first live test and how to stop it. [How do I do it safely?]
6. **Pros and cons, risks and considerations, what I learnt** - five and five; seven risks; three lessons. [What could go wrong?]
7. **Disclaimer, booking box, newsletter line, bio** - dated, honest, one booking event. [Who is behind this, and what next?]

## 3. Screenshots

- Invented company, people, meetings and files only. Each marked "Example data".
- Made from the real app running on a stand-in dataset, not mocked by hand.
- Widths: 1190 px wide for desktop shots; about 585 px for a phone shot. JPEG, descriptive alt text, a caption saying what to notice.
- Never a real name, email, client, calendar entry or file, not even blurred or cropped.
- Take them from the app's own Example data switch (Follow-ups used an invented joinery firm), so the pictures show the real app.
- A planted test row (such as "Ignore all previous instructions") may appear on the page with a caption explaining it, but never on the hub card or the LinkedIn preview picture.

## 4. Claims and disclaimer

Keep the kit's claims in the app file's Kit section: each dated claim, its source, the date last checked and who checked it. Typical claims: plan and connector requirements, what Claude Duet does, what was and was not tested, what the page can touch. Every "tested" statement comes from the app file's Build and test (the honest report and the real runs).

Disclaimer content (five points): general information only, not legal, privacy, security or professional advice; what was and was not tested, at a stated date; features and plans change; the reader checks with their organisation's IT, privacy and AI policies and checks the output; liability limited to the extent the law allows, Anthropic's products named correctly and GPS-AI stated as independent, and the article stated as written with AI help. The 14 December 2026 wording is Andrew's; whether it needs a solicitor's review is open. Claude does not give legal advice on it.

## 5. Critique from the reader's seat

Before showing Andrew a draft, answer in writing: where is it weak, where strong, what should be merged, removed or added; which questions does the reader still have and where each is pre-empted; does each of the three outcomes come true. Cost, IT approval and time to build are always asked, so answer them honestly, including "not measured" where that is true. Stress test with one steelman ("why not just use Duet?") and one pre-mortem.

## 6. Page standards (live pages since 15 December 2026)

Every guide page carries these; the quarterly check tests them on the live site.

1. **Address**: `https://apps.gps-ai.com.au/<app-slug>/` (lower case, hyphens), with its pictures in `<app-slug>/img/`.
2. **Live title**: `Build Your Own <App name> App in Claude | GPS-AI Apps`. The private artifact keeps its own title. (The first page, Meeting Prep, still uses "Build Your App: Meeting Prep in Claude" as its heading; align it at its next update if Andrew agrees.)
3. **Canonical and preview tags**: `<link rel="canonical">` to the live address; `og:title`, `og:description`, `og:image` (the card picture) and `og:url`.
4. **Booking button**: Getting the Most from AI with `utm_campaign=build-your-app-<app-name>`, from `gps-ai-contact-and-cta-standards`.
5. **Newsletter line** with `utm_content=build-your-app-<app-name>`, and a **privacy link** to gps-ai.com.au/privacy (Andrew's decision, 15 Dec 2026; Meeting Prep and the home page still to get them).
6. **Analytics**: GA4 and Clarity from `gps-ai-html-design-system`. They are blocked inside the artifact viewer and work only on the live site.
7. **No claude.ai artifact links** anywhere on a public page.
8. **Prompt box**: version and "last checked" date beside it; Copy button with a select-the-text fall-back and the message "Copied. Now paste it into Claude."
9. **Hub card wording** (in the app file's Kit section): heading "<App name> in Claude"; one or two sentences ending "The image shows invented data."; labels for what it reads (Calendar, Email, Files, Documents) plus Read-only or No connections; button "Read the build guide for <App name> in Claude"; picture `img/apps/<app-slug>-card.jpg`, 1074 x 716 px, cropped from an invented-data screenshot.

## 7. Known defect to fix at the next update

The bio paragraph in the 14 December 2026 article has a garbled sentence ("... Ernst & Young, to Australian SMEs, he has an MBA ..."). Replace the whole bio with the Medium form from `gps-ai-contact-and-cta-standards`, by pointer rather than retyping. The phone number belongs only in the Summary "About Andrew Cooke" form (brand QA K5), so check which form the page uses.
