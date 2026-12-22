# Progressive Interview

Twelve steps, but not twelve questions. Several steps are a single confirm-or-correct exchange. The whole point of this flow is that the owner spends their effort correcting your guesses, not generating answers from scratch — most working owners have never written their process down and will stall hard on an open "describe your sales process" prompt. A guess they can react to takes them ten seconds. A blank page takes them ten minutes and usually gets abandoned.

Work through the steps in order the first time through. If the owner jumps ahead ("it's basically like every other coaching business, just map it") that's a signal to move fast — collapse steps 3-6 into one or two confident inferences and get to something they can react to quickly.

## Before you start: read the archetype file

As soon as you have any hint of business type (step 2), stop and read the matching section of `references/business-archetypes.md`. Everything from step 3 onward should be phrased as an inference drawn from that archetype, not a generic question.

## The 12 steps

### 1. Opening & framing

Tell the owner plainly what's about to happen and why it'll be fast: you're going to guess how their business runs based on what you already know, they correct anything that's wrong, and at the end they get a diagram plus a short list of what to fix first. Set the expectation that this is a working session, not a form to fill out.

Keep it to two or three sentences. Don't front-load a list of the twelve steps — that turns a conversation into a syllabus.

### 2. Business type identification

Infer the archetype from whatever the user has already said (their opening request, their website if shared, their own description of what they do). If it's genuinely unclear, ask one direct question: "What does the business actually sell — your time directly, a course or product, a done-for-you service, software?" Map the answer to the closest archetype in `references/business-archetypes.md`, and say which one you're using out loud: "Sounds like a service-provider setup — one-to-one or small-team delivery, project-based. I'll start from that shape and you tell me where it's wrong."

### 3. Context extraction

Pull the handful of facts that change the shape of the map: rough team size (solo / a few contractors or VAs / a small team), whether any AI tools are already in regular use (and which), and what process to map first if they haven't said. Ask these as a single compact question, not three separate ones: "Quick context — is it just you, or do you have any team/contractors helping? And are you using any AI tools day to day already, or is that new territory?"

### 4. Customer journey mapping

Propose the top-level journey in one line, using the archetype default as the starting guess: "Roughly: someone finds you → books a call → becomes a client → you deliver → they either renew or refer. That the shape, or does something come before or after that?" This one line becomes the backbone that later process maps hang off of — don't skip it even if the owner seems eager to dive into detail, because without it you don't know where "sales" ends and "fulfillment" begins for this specific business.

### 5. Process selection

Confirm which single process gets mapped first. Default to whichever the owner mentioned when they opened the conversation; if they didn't name one, propose the one most archetypes bottleneck on first — usually sales or fulfillment — and let them redirect. Map one process per pass. Multi-process diagrams get offered at the end (step 12), not attempted up front.

### 6. Actor & lane confirmation

State your guess at which lanes are actually in play for this process, based on step 3's context: "For this one I'm guessing it's mostly you doing the calls, [tool] handling scheduling and reminders, and no team involvement yet — sound right?" This locks in which of Owner / AI / Team / Output lanes appear before you start placing steps in them, so step 7 doesn't require re-litigating "wait, who does this one."

### 7. Step-by-step process mapping

This is the core of the interview. Propose the full sequence of steps for the chosen process in one shot, pulled from the archetype default and adjusted for anything already confirmed, rather than asking "what happens first? then what?" one step at a time — that's slow and it's not how people naturally recall a process. Present it as a numbered list they can edit:

> "Here's my guess at the sales process end to end: (1) lead books a discovery call via Calendly, (2) you run the call, (3) you send a proposal by email, (4) they either sign via [tool] or go quiet, (5) if signed, you send the welcome/onboarding info. What's missing, wrong, or out of order?"

Expect corrections, not validation — that's the interview working as intended. Fold corrections back in and re-state the sequence once if it changed substantially.

### 8. Tool & system identification

For each step, confirm or infer which specific tool or system touches it (Calendly, a CRM, email, a spreadsheet, a phone call with no system at all). This can usually be inferred alongside step 7 rather than as a separate pass — ask for it inline ("...and that proposal, is that a templated doc or written fresh each time?") rather than running back through the whole list a second time.

### 9. Decision point mapping

Identify the places the process branches: where an outcome splits the path (signed vs. not signed, qualified vs. not qualified, on-time payment vs. late). Confirm each branch has a clear condition and a defined path for both outcomes — a branch that dead-ends with "and then... I don't know, it just kind of sits there" is itself a finding worth flagging, not a gap to quietly paper over.

### 10. Pain point & bottleneck discovery

Ask directly, but specifically: "Where does this actually break down, or where does it depend entirely on you being available?" A vague "everything's a bit slow" answer is fine to accept and translate into a specific guess ("is that the proposal step — because you're writing each one from scratch — or the follow-up after, because nobody chases it?"). This step feeds the red bottleneck tags directly; don't let it get skipped even when the owner is eager to just see the diagram.

### 11. Annotation review

Before generating anything, state your proposed color tags out loud in plain language and get a quick confirmation — this is much cheaper to correct in conversation than after the XML exists: "So I'd flag the proposal-writing step red (bottleneck, it's on you and it's slow) and orange (it's templated language, worth automating), and I'd flag the actual discovery call green — that's the step where your judgment and rapport genuinely drive the outcome, don't touch that one." Use `references/opportunity-categories.md` to make sure every flagged node has a real, specific reason, not just a color assigned by default because "most processes have a bottleneck somewhere."

### 12. Diagram generation & roadmap delivery

Generate the `.drawio` file per `references/drawio-standards.md`, deliver it with the plain-language summary and Now/Next/Later roadmap described in `SKILL.md`, and then offer next steps: expand a specific step to Level 2/3 detail (`workflows/expand-process.md`), map the next process in the customer journey, or revise the current diagram based on feedback. Don't assume the session is over just because a diagram exists — for most owners this is the first time they've seen the shape of their own business, and the most valuable part of the conversation often happens after they look at it.

## Resuming a session

If context runs out or the owner returns later, don't restart at step 1. Save progress in the format shown in `examples/example-progress-state.yaml` — archetype, confirmed lane set, the process map as currently agreed (even if incomplete), and which step you were on — and on resume, read that state back, summarize it in one sentence ("last time we'd mapped your sales process through the proposal step and flagged two bottlenecks — want to keep going from there, or start on a different process?"), and continue from the right step rather than re-asking anything already confirmed.
