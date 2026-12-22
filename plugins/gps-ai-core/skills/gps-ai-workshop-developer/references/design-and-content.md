# Design and content development

Load for Phase 1 (design) and Phase 2 (content). Slide density, layout and building the deck belong to `presentation-architect`; this file covers the workshop-specific pieces only.

### PHASE 1: DESIGN (2-4 hours)

**Step 1: Define Learning Objectives**

Use Bloom's Taxonomy levels:
- **Knowledge:** What should participants know?
- **Comprehension:** What should they understand?
- **Application:** What should they be able to do?
- **Analysis:** How should they evaluate situations?
- **Synthesis:** What should they be able to create?
- **Evaluation:** How should they think differently?

**GPS-AI Workshops Focus:**
- Knowledge: AI fundamentals, governance principles
- Application: Framework usage, prompt engineering
- Evaluation: Use case prioritisation, risk assessment

**Step 2: Structure the content (opening, core, application, closing)**

```
OPENING (10% of time)
├── Hook (problem statement or provocative question)
├── Context (why this matters now)
└── Outcomes preview (what they'll achieve)

CORE CONTENT (70% of time)
├── Section 1: Foundation concepts
├── Section 2: Framework/methodology
├── Section 3: Application examples
├── Section 4: Advanced considerations
└── [Interactive activity every 20 minutes]

APPLICATION (15% of time)
├── Practice exercise
├── Personal planning
└── Commitment/next steps

CLOSING (5% of time)
├── Key takeaways summary
├── Q&A
├── Next steps CTA
└── Thank you + logistics
```

**Step 3: Design Interactive Activities**

**Timing Rules:**
- Every 15-20 minutes: Change modality (lecture → discussion → exercise)
- Every 45-60 minutes: Major break or highly interactive activity
- Every section: At least one engagement opportunity

**Activity Mix:**
- 30% presentation/lecture
- 30% discussion (whole group, breakouts)
- 30% exercises/application
- 10% breaks and transitions

**Claude Prompt Template:**

```
SKILL: gps-ai-workshop-developer


TOPIC: [Workshop topic, e.g., "AI Governance for Mid-Market Organisations"]
AUDIENCE: [Participant profile, e.g., "COOs and IT Directors, $10-100M revenue companies"]
DURATION: [e.g., "Half-day, 3.5 hours"]
FORMAT: [Virtual/In-person/Hybrid]

LEARNING OBJECTIVES:
1. [Knowledge objective]
2. [Application objective]
3. [Evaluation objective]

GENERATE:
1. Workshop outline with section timing
2. Interactive activity recommendations for each section
3. Assessment/knowledge check ideas
4. Pre-work requirements (if any)
5. Post-workshop application assignments
```

---


---

## Content development

Slides: write the slide plan, then hand the deck to `presentation-architect` (it owns the density rule, Gamma and PowerPoint builds, and brand QA afterwards). Speaker notes use the GPS-AI format described there.

**Workbook/Handout Structure**

```
WORKBOOK SECTIONS:
1. Cover page with outcomes
2. Agenda/schedule
3. Pre-assessment (if applicable)
4. Notes pages for each section
5. Exercise templates
6. Framework diagrams (full-page)
7. Checklists and job aids
8. Action planning template
9. Resources and next steps
10. Post-assessment (if applicable)
```

**Facilitator Guide Template**

```
FOR EACH SECTION:
├── Time allocation (with buffer)
├── Opening script (word-for-word for first 2 sentences)
├── Key talking points (bullets)
├── Transition language to next section
├── Activity instructions (step-by-step)
├── Common questions and answers
├── Timing cues ("at 45-min mark, start wrapping up")
└── Technical notes (polls, breakouts, screen shares)
```

**Claude Prompt Template:**

```
SKILL: gps-ai-workshop-developer


WORKSHOP: [Name]
SECTION: [Specific section, e.g., "Section 2: [the session's one GPS-AI framework]"]
TIME: [15 minutes]

KEY MESSAGES:
- [Message 1]
- [Message 2]
- [Message 3]

GENERATE:
1. Slide sequence with titles (following the slide density rule in presentation-architect)
2. Speaker notes for each slide
3. Visual recommendations (describe images, diagrams, data viz needed)
4. Activity integration (where and what type)
5. Transition script to next section
```

---
