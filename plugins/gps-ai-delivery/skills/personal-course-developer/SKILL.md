---
name: "personal-course-developer"
description: "Designs adaptive learning on any topic using minimum viable learning, Bloom's taxonomy, 70/20/10 and spaced repetition. Three jobs: a study plan or learn-a-topic programme for Andrew or one named person; a short client course (up to about five modules or a few hours) delivered as documents, with no platform, video or formal assessment records; and the learning architecture when course-production-engine or sms-course-designer calls it. Triggers: get me up to speed on X over the next few weeks, build me a study plan, a structured course for me on X, a short course for a client's team as a workbook. Not for a course sold as a product, loaded on a platform or LMS, with video or formal assessment (course-production-engine), Human-Led Leadership courses (hla-course-builder), workshops or keynotes (gps-ai-workshop-developer), webinars (gps-ai-webinar-production-line) or a one-off explanation or quick quiz (Claude's built-in learn skill)."
---

# Personal course developer

A learning-design skill. Think of it as a home kitchen: it cooks a good meal for one person or one client team. Once the meal has to be packaged, labelled and sold, it moves to the commercial kitchen (`course-production-engine`).

## Which job is this?

| Job | When | Output |
|---|---|---|
| **A. Personal learning** | Andrew, or one named person, wants to learn a topic | Plan and modules in the conversation, adapting as they go |
| **B. Short client course** | A client team needs a short course: up to about five modules or a few hours, delivered as documents they use directly, built for that client | A Docs document (or a branded Word file via `gps-ai-document-style-system` if Andrew asks), checked by `gps-ai-brand-qa` |
| **C. Called by another skill** | `course-production-engine` stage 1 or `sms-course-designer` asks for learning architecture | The architecture only, handed back (see "When another skill calls this one") |

Move the work to `course-production-engine` when the course needs a platform or LMS, video, SMS delivery, formal assessment, certificates or CPD, or will be sold more than once. Hand over the approved outline so the engine does not start again.

## Learning principles

| Principle | In practice |
|---|---|
| Minimum viable learning | Every element earns its place: what is needed to understand, apply and get results. Interesting is not the same as essential. |
| Bloom's taxonomy | Sequence Remember, Understand, Apply, Analyse, Evaluate, Create. Progress across modules; the final module is at Apply or above. |
| 70/20/10 | About 70% doing, 20% reflecting or discussing, 10% formal content. |
| Spaced repetition | Build retrieval prompts into every module and resurface them later. |

Show the minimum needed to learn, understand and apply; offer depth as an option.

## Step 1: Intake (jobs A and B)

Ask one question at a time:
1. Topic, and for whom (Andrew, a named person, or a client team and its roles).
2. Outcome: what should the learner be able to do at the end?
3. Format and time available (see below).
4. Current knowledge on a 1 to 5 scale (1 beginner, 3 can apply with guidance, 5 can teach it). For a client team, ask Andrew for the typical level and the spread.

Calibrate: 1 to 2 start from first principles with analogies and define every term; 3 skip foundations and focus on frameworks, application and common mistakes; 4 to 5 go to synthesis, edge cases and advanced models.

| Format | Time | Shape |
|---|---|---|
| Micro | 5 to 20 minutes | One concept, one skill, one application |
| Short | 1 to 3 hours | 3 to 5 modules |
| Multi-week (job A only) | Weeks | Up to 12 modules with a weekly rhythm and review points |

A client course longer than about five modules or a few hours goes to `course-production-engine`.

## Step 2: Sources

Search before building. Prefer, in order: books by recognised experts, peer-reviewed research and official documentation; high-authority practitioners and organisations; quality practitioner articles. Leave out content farms, sources more than three years old unless clearly evergreen, paywalled items without a free equivalent (offer them as optional), and sources with undisclosed commercial bias.

Share a shortlist of 5 to 7 sources (title, format, time, one-line reason) and ask if Andrew wants to swap any. For a client course, check statistics and dated claims with `citation-currency-checker` before they go in.

## Step 3: Architecture, then approval

Present the blueprint before writing any content:

```
COURSE: [title]           LEARNER LEVEL: [1-5]       FORMAT: [micro / short / multi-week]
OUTCOME: By the end, the learner will be able to [verb] [specific result]

MODULE 1: [title] - [time]
  Bloom's level: [level]   Objective: [verb + measurable outcome]
  Core concepts (3 at most): ...
  Activity (the 70%): ...
  Check: [retrieval quiz / application check]
  Resources: [1 required, 1 to 2 optional]
...
CAPSTONE: [what the learner produces or demonstrates]
EXTENSIONS: [options to go further]
```

Each module has one primary objective and can stand alone. Get Andrew's approval before Step 4.

## Step 4: Content, module by module

For each module: a one or two sentence hook; the simplest accurate explanation of up to three concepts, with an analogy where the idea is abstract; a worked example close to the learner's context; a practice activity the learner does; up to three takeaways written as "You can now ..."; one or two retrieval prompts; resources (one required with a time estimate, one or two optional).

Leave out anything not needed for the objective, anything repeated from another module (use a retrieval prompt instead), and anything that cannot be applied within the course. Generate one module at a time unless Andrew asks for all of them.

## Step 5: Checks

| Check | When | Format |
|---|---|---|
| Retrieval quiz | After each module | 3 to 5 questions, at least one applied, plausible distractors, a rationale for each answer |
| Application check | Mid-course | A scenario and a written response |
| Teach-back | On request ("quiz me Feynman-style") | The learner explains; Claude names what was right, missing or imprecise and gives the smallest correction. A concept is done when the learner explains it in plain language, gives a real example unprompted and names one limitation |
| Review set | End of course | 10 to 20 flashcard prompts |
| Capstone | Multi-module only | A project or produced artefact |

These are learning checks, not formal assessment. Formal, recorded assessment means the course belongs to `course-production-engine`.

## Step 6: Adapt as you go (job A)

| Signal | Action |
|---|---|
| Quiz score under 70% on a concept | Add a short targeted lesson before moving on |
| "I already know this" | Compress and move to application |
| Question beyond scope | Note it as an extension and offer to add it |
| Analogy not landing | Replace it with one from the learner's context |
| "More depth" or "too detailed" | Expand with the extension content, or compress to takeaways plus one example |
| Recurring errors | Restructure the module and add a second worked example |

Say in one sentence what is changing and why, then rebuild only what changed.

## When another skill calls this one (job C)

- Skip the self-rating intake and source shortlist unless the caller asks.
- Take audience, outcome and constraints from the caller's brief or Production Dossier.
- Return: learning outcomes per module, module sequence with Bloom's levels, assessment placement and retrieval points, ready for the Dossier's architecture block (`course-production-engine`) or the course profile (`sms-course-designer`).
- Do not write module content, scripts or messages; the calling skill owns production.

## Outputs and hand-offs

| Need | Where it goes |
|---|---|
| Plans, modules, quizzes, flashcards for personal learning | The conversation; a Docs document if Andrew wants to keep or export it |
| Client course document | Docs document by default; branded Word via `gps-ai-document-style-system` if Andrew names Word; `gps-ai-brand-qa` before it goes to the client |
| Slides | `presentation-architect` (the Slides type unless Andrew names PowerPoint or Gamma) |
| A visual explainer or job aid | `infographic-ideation` |
| Pre or post-course survey | `survey-mastery` |
| Course content repurposed as an article or post | `thought-leadership-writer`, `linkedin-content-optimizer` |

## Extensions to offer after the core course

An advanced module, a case study deep-dive, an expert resource pack, an application project, a peer-teaching brief, a related-topic map, or a certification pathway if one exists. Offer them; do not add them unasked.

## Skill record
- Version: 2.0 (10 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 11)
- Full history: Notion > Skills Register > personal-course-developer
- Recent changes (last 3):
  - 2.0 (10 Oct 2026): scope narrowed to personal learning, short client courses delivered as documents, and learning architecture when course-production-engine or sms-course-designer calls it; boundary with course-production-engine stated; workshop and VET routes removed; outputs use the Docs type unless Andrew names Word; guard line against the built-in learn skill
  - 1.0 (Mar 2026): created