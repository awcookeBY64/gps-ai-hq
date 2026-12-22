# Sequencing Heuristics Reference

Logic for ordering pilots across three phases that match the roadmap's 90, 180 and 365-day horizons.

## Contents
1. Core principle
2. Sequencing steps
3. Phase definitions (and the link to ALIGN, PROVE, SCALE)
4. Dependency patterns
5. Tiebreaker rules
6. Anti-patterns
7. Example sequence
8. Hand-off notes

---

## 1. Core Principle

**Prove value safely, then scale deliberately.**

Sequence pilots to:
1. Show early wins
2. Build organisational capability
3. Manage dependencies
4. Level resources
5. Carry learning from one pilot to the next

---

## 2. Sequencing Steps

### Step 1: Start with the quadrant

| Priority | Quadrant | Phase |
|----------|----------|-------|
| 1st | Priority Pilots | Phase 1 |
| 2nd | Opportunistic with a high Quick Win score | Phase 1 supplement, if bandwidth allows |
| 3rd | Strategic Investments | Phase 2 or 3, once the blocker is cleared |
| 4th | Deprioritise | Future review, or never |

### Step 2: Map dependencies

For each use case, identify:
- **Data dependencies**: does it need data from another system or process?
- **Capability dependencies**: does it need skills built elsewhere?
- **Infrastructure dependencies**: does it need technology from another pilot?
- **Learning dependencies**: does it benefit from another pilot's lessons?

**Rule**: upstream before downstream.

### Step 3: Apply the Quick Win filter

Within the same priority, a higher Quick Win score goes earlier in the phase. Exception: do not dilute Phase 1 focus for quick wins.

### Step 4: Level resources

Check Phase 1 against realistic capacity:
- At most two or three pilots at once for a mid-market organisation
- One team cannot lead two pilots
- Each pilot needs its own sponsor

If overloaded:
1. Move the lowest-ranked Priority Pilot to early Phase 2, or
2. Stagger within Phase 1 (start one, then the next 30 days later).

### Step 5: Sequence for learning

- First pilot in a low-risk, high-visibility area, to build confidence in the process
- Later pilots can take on harder domains
- Cross-functional pilots early, to build collaboration habits

---

## 3. Phase Definitions

This skill closes the ALIGN stage. Phase 1 is the start of PROVE; Phases 2 and 3 carry PROVE through and prepare for SCALE. The phases are named by their horizon, matching `gps-ai-strategy-roadmap-generator`, so the roadmap can take the sequence as it is.

### Phase 1 (days 1-90)

**Objective**: Show that AI can deliver value safely.

**Characteristics**:
- One to three Priority Pilots
- Low to medium risk (Tier 1 or 2)
- Clear success measures
- Executive visibility
- Process learning valued as much as outcomes

**Exit criteria** (Gate 2, pivot or persevere, at day 90):
- At least one pilot shows measurable value
- Governance process tested
- Team has run a full pilot cycle

### Phase 2 (days 91-180)

**Objective**: Broaden scope and take on harder use cases.

**Characteristics**:
- Continue successful Phase 1 pilots
- Begin Strategic Investments whose blockers are cleared
- Add one or two new pilots
- Extend to new departments or functions

**Exit criteria**:
- Several successful pilots
- Capability building under way
- Clear candidates for scaling (Gate 3)

### Phase 3 (days 181-365)

**Objective**: Embed AI in day-to-day operations.

**Characteristics**:
- Scale successful pilots across the organisation
- Take on the remaining high-value use cases
- Build a sustainable operating model
- Continuous improvement

**Exit criteria**:
- AI part of business-as-usual processes
- Governance running without special effort
- Value tracking in place

---

## 4. Dependency Patterns

**Data foundation**:
```
Data quality work -> Analytics use case -> Prediction use case
```
Data must be clean and accessible before analytics, which must exist before prediction.

**Capability build**:
```
AI literacy programme -> Department pilot -> Cross-functional pilot
```
Understanding before use; team use before organisation-wide use.

**Infrastructure**:
```
API integration -> Single-system AI -> Multi-system AI
```

**Governance**:
```
Policy framework -> Tier 2 pilot -> Tier 3 pilot
```
Controls before higher-risk use cases.

### Dependency matrix template

| Use Case | Depends On | Blocks |
|----------|------------|--------|
| UC1 | None | UC3, UC5 |
| UC2 | None | UC4 |
| UC3 | UC1 | UC6 |
| UC4 | UC2 | None |
| UC5 | UC1 | None |
| UC6 | UC3 | None |

**Sequence from the matrix**: UC1 and UC2 in parallel, then UC3, UC4 and UC5, then UC6.

---

## 5. Tiebreaker Rules

When two use cases are level on quadrant and weighted total:

| Order | Tiebreaker | Reason |
|-------|------------|--------|
| 1 | Lower risk tier | Safer first |
| 2 | Fewer dependencies | Faster start |
| 3 | Higher Quick Win score | Builds momentum |
| 4 | Higher Capability Readiness | Less training overhead |
| 5 | Client preference | Their organisation, their call |

---

## 6. Anti-Patterns

| Anti-pattern | Symptom | Fix |
|---|---|---|
| Phase 1 overload | Four or more pilots in Phase 1 | Cut to two or three: two done well beat five done poorly |
| Dependency blindness | A pilot stalls waiting for upstream work | Map dependencies before sequencing |
| Quick win trap | Every Phase 1 pilot is a low-value quick win | At least one Phase 1 pilot carries real business value |
| Big bang | Every Strategic Investment pushed to Phase 3 | Start the capability build in Phase 1 so Phase 2 is ready |
| Sponsor spread | One executive sponsors several pilots | One pilot per sponsor in Phase 1 |

---

## 7. Example Sequence

Illustrative; quadrants as scored in `references/scoring-criteria.md` and `references/quadrant-logic.md`.

**Use cases**:
1. Document summarisation (Opportunistic: impact 3.22, feasibility 4.38; Quick Win 5; no dependencies)
2. Customer churn prediction (Strategic Investment: data remediation needed)
3. Invoice processing (Priority Pilot: impact 3.89, feasibility 4.00; Quick Win 4; no dependencies)
4. Meeting transcription (Opportunistic, Quick Win 5)
5. Demand forecasting (Priority Pilot, but depends on the data work for #2)
6. Contract review (Strategic Investment: governance build needed)

**Sequence**:

**Phase 1 (days 1-90)**:
- Invoice processing (#3): the lead pilot; Priority Pilot with strong value and no dependencies
- Document summarisation (#1): Phase 1 supplement on a different team; quickest demo, builds confidence
- Preparation: start the data remediation for #2 and the governance framework for #6

**Phase 2 (days 91-180)**:
- Customer churn prediction (#2): data now ready
- Meeting transcription (#4): if there is bandwidth; an easy win

**Phase 3 (days 181-365)**:
- Demand forecasting (#5): depends on the data infrastructure built for #2
- Contract review (#6): governance now in place

---

## 8. Hand-off Notes

- **To `gps-ai-strategy-roadmap-generator`**: the three phases map directly to its 90, 180 and 365-day horizons; pass the matrix, the sequence and the reasons.
- **To `roi-business-case-builder`**: the top one to three pilots, with their scores and assumptions, for a Rapid Estimate or a full case.
- **To `presentation-architect`** (only when a deck is asked for): put the sequencing reasons in the speaker notes, show the phases as a timeline, dependencies as connector lines and each phase in its own colour.
