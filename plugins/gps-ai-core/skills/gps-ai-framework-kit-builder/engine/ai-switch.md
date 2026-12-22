# Switching the AI helper on: the checklist

Framework pages have no AI inside for now. Each page keeps a reserved place for a "Help me draft" button, off by default (`settings.ai.enabled: false`). This checklist is what Andrew and Claude work through **before** that changes. It follows GPS-AI's own order: literacy before capability, governance before deployment.

Do not build the AI feature until all five checks are complete and Andrew has signed off. Then plan the build with gps-ai-app-prd-builder.

## 1. Privacy

People type real situations into these pages: names, health, money, workplace conflict. Today nothing leaves their browser. An AI helper would send what they type to an AI provider.

- What would be sent, to which provider, and where is it processed and stored? Is any of it kept or used for training?
- Can the helper work on the minimum: one field, with names stripped out?
- Check the current Australian Privacy Act obligations with an adviser before launch, including notice at the point of collection, overseas disclosure, and the transparency rules for automated decisions added by the 2024 amendments.
- Update the GPS-AI privacy policy (gps-ai.com.au/privacy, P26-046) before the helper goes live.
- Say on the page, beside the button, what happens to the text, in one plain sentence.

## 2. Confidentiality

- Client versions: the client's information must never reach a provider the client has not agreed to. Default: the helper stays off in client mode unless the client agrees in writing.
- Workshop mode: participants may type about colleagues in the room. Default: off in workshop mode.
- Show a warning before first use: do not enter names or anything you would not put in an email to a stranger.

## 3. Cost

- Estimate the cost per use (input plus output) and the monthly cost at expected use, with a cap.
- Decide who pays: free for lead magnet visitors, included for Growth Hub members, or off.
- Set a limit per visitor and a monthly spending limit with the provider, and a plain message when the limit is reached.

## 4. Governance

Treat the helper as an AI system under GPS-AI's own ISO/IEC 42001 approach.

- **Purpose:** what the helper is for (drafting suggestions for the user's own map) and what it is not for (judging or labelling a person).
- **Risk:** what could go wrong (a wrong or harmful suggestion, a stereotype, a privacy leak), how likely, how serious, and the control for each.
- **Human in charge:** the helper suggests; the user decides. Nothing it writes goes into the map until the user accepts it.
- **Records:** add it to GPS-AI's AI register with its owner, provider, model, version and review date.
- **Testing:** test it with realistic and awkward inputs before launch, and record the results.

## 5. Sign-off and review

- Andrew signs off each mode separately (workshop, take-home, lead magnet, client, hub).
- Record the decision, the date and the review date in the project brief and the Notion Project Register.
- Review every six months, and whenever the provider, model or law changes.

## Once signed off

1. Plan the build with gps-ai-app-prd-builder (it covers security, privacy and running cost).
2. Switch it on for one mode only, with `build_page.py --ai-on`, and test it.
3. Brand QA and the Gauntlet before it goes live.
