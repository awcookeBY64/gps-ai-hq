# 08 - AI features and governance (aligned with ISO/IEC 42001)

Applies whenever any feature sends data to an AI model or shows AI-generated output (scoring,
personalised reports, document analysis, chat). GPS-AI sells governance-first AI; its own apps
should show that practice, not just describe it.

## 1. Which version

| Situation | Version |
|---|---|
| Tier 1, or internal GPS-AI tools | **Light** |
| Tier 2 internal or prospect-facing with low-impact output | **Light**, upgraded to Full if output could influence a decision about a person or organisation |
| Client-facing, client-owned, or Tier 3 | **Full** |

## 2. Light version (five items, plain English)

1. **Purpose:** what the AI does in this app, and what it must not do.
2. **Data sent:** exactly what goes to the AI provider, whether any of it is personal or
   confidential, and how it is minimised (e.g. "only the answers, never the name or email").
3. **Cost per use:** estimated cost per call and per month (AUD), with a spending cap.
4. **Human oversight:** who checks the output, when, and what users are told about relying on it.
5. **Failure handling:** what the user sees if the AI is slow, unavailable or returns something
   unusable (a fallback message or a pre-written result), and how wrong outputs are reported and
   corrected.

## 3. Full version (light, plus seven items)

1. **AI risk assessment:** a short table of AI-specific risks (wrong or biased output, fabricated
   facts, inappropriate content, over-reliance, data leakage, prompt injection, model change) with
   likelihood, impact, priority and treatment, using the same scale as the security register.
   Where a risk is also a security risk, cross-reference the S-number rather than duplicating it.
2. **Accuracy and testing approach:** a set of test inputs with expected qualities of output
   (at least 7 for Tier 2, 15 for Tier 3), including awkward and adversarial cases; who reviews the
   results; the pass standard; when tests are re-run (before go-live, after any prompt or model
   change).
3. **Transparency to users:** where and how users are told AI is involved, its limits, and who to
   contact.
4. **Provider data terms:** whether the provider retains or trains on submitted data under the
   account type used, where data is processed, and retention period. Check the provider's current
   commercial terms at the time of writing and date-stamp the finding.
5. **Model change management:** pin the model version where possible; how a new model is
   tested before switching; who approves.
6. **ISO/IEC 42001 alignment:** map the controls in place to the relevant control areas of the
   standard (for example AI policy, roles and responsibilities, AI system impact assessment, data
   for AI systems, information for interested parties, use of AI systems, third-party
   relationships). **Name control areas only where confident; verify against the current standard
   or `iso-42001-implementation`'s references; never invent clause or control numbers.** If unsure
   of a number, describe the area in words.
7. **Evidence pack:** a short list of the artefacts that prove the above (this PRD section, the
   test results file, the transparency notice, the decision log entries, the provider terms
   snapshot), and where each is filed. For client-owned apps this pack is part of the handover.

## 4. Design patterns to recommend

- Keep instructions to the model separate from user-supplied text; treat pasted documents as data,
  never as instructions.
- Send the minimum data; strip names and contact details unless the feature needs them.
- Put AI calls in a server function, never the browser, so keys stay secret and caps can apply.
- Check the host's time limit for server functions (check the current figure on the host's own
  pages). Long AI responses can exceed it, so design for streaming, background processing or
  splitting the work into parallel calls from the start.
- Where personal or confidential text goes to the AI, compare processing locations: some
  providers or cloud platforms offer Australian-region processing and zero or short retention.
  Sending data overseas triggers APP 8 duties, so record the choice and reason as a high-stakes
  decision.
- Show AI output as a draft or recommendation with a clear label, not as a final verdict, where it
  affects decisions about people.
- Prefer pre-written, tested content over live AI generation when the content doesn't need to be
  unique (as chosen for the Overhang Diagnostic): cheaper, faster and fully predictable.

## 5. Hand-off

For a full AIMS gap assessment, Statement of Applicability or policy suite beyond this app, use
`iso-42001-implementation`.
