# Quadrant Logic Reference

Impact and feasibility calculation, quadrant placement, ranking and the package layout.

## Contents
1. Composite score formulas
2. Quadrant definitions and boundaries
3. Ranking rule
4. Quadrant strategies
5. Edge cases
6. Package layout (Sheets matrix and summary)
7. Worked example: Automated Invoice Processing

---

## 1. Composite Score Formulas

The composites use the criteria weights within each cluster, divided by the cluster total, so they stay on the 1 to 5 scale.

### Impact Score

```
Impact = (BusinessValue x 20 + StrategicAlignment x 15 + OperationalFriction x 10) / 45
```

Equivalent to weights of 0.444, 0.333 and 0.222. Do not use the rounded 0.44 / 0.33 / 0.22: they add to 0.99 and understate impact slightly.

### Feasibility Score

```
Feasibility = (DataReadiness x 15 + TechnicalFeasibility x 10 +
               CapabilityReadiness x 10 + ImplementationEffort x 5) / 40
```

Equivalent to weights of 0.375, 0.25, 0.25 and 0.125.

Round both to two decimals. In the Sheets matrix, write these as formulas so they recalculate when a score changes.

### Governance Fit

Counts in the weighted total but not in the composites. It can move a use case between quadrants through the governance override (section 5):
- Score of 2 or less flags a "governance blocker".
- Tier 3 use cases need explicit executive approval before piloting.

### Quick Win Potential

Counts in the weighted total, breaks ties and guides sequencing; not part of the composites.

---

## 2. Quadrant Definitions

The two-by-two is a named exception to GPS-AI's odd-numbers rule for client frameworks (like FFWA): four quadrants, each with a distinct action.

```
                       FEASIBILITY
                 Below 3.5        3.5 or more
              +----------------+----------------+
   3.5 or     | STRATEGIC      | PRIORITY       |
   more       | INVESTMENTS    | PILOTS         |
IMPACT        +----------------+----------------+
   Below      | DEPRIORITISE   | OPPORTUNISTIC  |
   3.5        |                |                |
              +----------------+----------------+
```

| Quadrant | Impact | Feasibility |
|----------|--------|-------------|
| Priority Pilots | 3.5 or more | 3.5 or more |
| Strategic Investments | 3.5 or more | below 3.5 |
| Opportunistic | below 3.5 | 3.5 or more |
| Deprioritise | below 3.5 | below 3.5 |

The quadrant comes from impact and feasibility only, never from the weighted total. A use case can have a high total and still be Opportunistic (see the Document Summarisation example in `references/scoring-criteria.md`).

---

## 3. Ranking Rule

1. Order by quadrant: Priority Pilots, then Strategic Investments, then Opportunistic, then Deprioritise.
2. Within a quadrant, order by weighted total, highest first.
3. Ties: lower risk tier, then fewer dependencies, then higher Quick Win score (full tiebreaker list in `references/sequencing-heuristics.md`).

Rank and phase are related but not the same: sequencing (dependencies, resource levelling) decides the phase, so a high-ranked Strategic Investment can still start in Phase 2.

---

## 4. Quadrant Strategies

### Priority Pilots (high impact, high feasibility)

**Profile**: High value and ready to execute.

**Action**:
- Phase 1 candidates
- Move quickly to pilot design
- Assign an executive sponsor
- Define success measures within 2 weeks

**Typical count**: one to three. If more than five land here, re-check the scoring.

**Risk**: Overloading Phase 1. At most two or three pilots at once.

### Strategic Investments (high impact, low feasibility)

**Profile**: High value but execution barriers.

**Action**:
- Identify the specific blocker (data, skills, systems or governance)
- Create a remediation plan with a timeline
- Phase 2 or 3 candidates
- May need a dedicated capability build

**Key question**: "What is the one thing blocking feasibility?"

**Common blockers**:
- Data quality or access: data remediation sprint
- Technical integration: architecture work
- Capability gaps: training programme
- Governance: policy development (see `iso-42001-implementation`)

### Opportunistic (low impact, high feasibility)

**Profile**: Easy to do, limited value.

**Action**:
- Do it if there is bandwidth
- Good for building momentum and testing the pilot process
- Do not over-invest

**Warning**: Do not let easy wins crowd out high-value work.

### Deprioritise (low impact, low feasibility)

**Profile**: Neither valuable nor feasible now.

**Action**:
- Park for future review
- No detailed analysis
- Revisit if conditions change: a strategic shift, new data, better technology, or more capability

---

## 5. Edge Cases

### Exactly on the boundary (3.5)
1. Place it in the higher band.
2. Mark it "borderline".
3. Watch it closely during the pilot.

### Near the boundary (3.3 to 3.7)
Mark it "near boundary": a small change in one score could move it. Consider more discovery, and do not make a borderline case a lead Phase 1 pilot.

### Governance override
If Governance Fit is 2 or less and the use case would otherwise be a Priority Pilot:
- Reclassify it as a Strategic Investment
- Note "governance needed before piloting"
- Recommend governance work in Phase 1

### All use cases in one quadrant
1. Check the scoring calibration (too lenient or too harsh?).
2. If valid, widen the pool of use cases.
3. If still clustered, rank by weighted total within the quadrant.

---

## 6. Package Layout

### Sheets matrix (default)

One row per use case. Columns:
- Use case, description, owner
- The nine scores, with the weights in a header row
- Formulas: weighted total, impact, feasibility, quadrant (with the governance override), rank
- Risk tier, effort band, phase, dependencies
- Flags: assumptions to confirm, borderline or near boundary

### Summary (in chat, or a Docs document if Andrew wants one to share)

```
## Use Case Prioritisation: [Client Name]

### Ranking
| Rank | Use case | Impact | Feasibility | Total | Quadrant | Risk | Effort |

### Quadrant map
| | Feasibility below 3.5 | Feasibility 3.5 or more |
|---|---|---|
| **Impact 3.5 or more** | **STRATEGIC INVESTMENTS**: UC3, UC7 | **PRIORITY PILOTS**: UC1, UC4 |
| **Impact below 3.5** | **DEPRIORITISE**: UC6 | **OPPORTUNISTIC**: UC2, UC5 |

One line per use case: why it sits where it does (for Strategic Investments, the blocker and the path forward).

### Recommended sequence
Phase 1 (days 1-90): [pilots and why first]
Phase 2 (days 91-180): [what follows and why]
Phase 3 (days 181-365): [what follows and why]

### Resources
| Use case | Effort | Key capabilities | Dependencies |

### Risks
Showstoppers (resolve before proceeding): [risk: mitigation]
Manageable (monitor): [risk: mitigation]

### Next steps
[3 or 5 actions, including the decision required]
```

### Chart

Build with the built-in `dataviz` skill:
- x-axis: feasibility (1 to 5); y-axis: impact (1 to 5); guide lines at 3.5
- Bubble size: weighted total
- Colour: risk tier (Tier 1, 2, 3)

---

## 7. Calculation Example

**Use case**: Automated Invoice Processing

| Criterion | Score | Weight | Contribution |
|-----------|-------|--------|--------------|
| Business Value | 4 | 20% | 0.80 |
| Strategic Alignment | 3 | 15% | 0.45 |
| Data Readiness | 4 | 15% | 0.60 |
| Operational Friction | 5 | 10% | 0.50 |
| Technical Feasibility | 4 | 10% | 0.40 |
| Governance Fit | 5 | 10% | 0.50 |
| Capability Readiness | 4 | 10% | 0.40 |
| Implementation Effort | 4 | 5% | 0.20 |
| Quick Win Potential | 4 | 5% | 0.20 |
| **Total** | | 100% | **4.05** |

**Composites**:
- Impact = (4x20 + 3x15 + 5x10) / 45 = (80 + 45 + 50) / 45 = 175 / 45 = **3.89**
- Feasibility = (4x15 + 4x10 + 4x10 + 4x5) / 40 = (60 + 40 + 40 + 20) / 40 = 160 / 40 = **4.00**

**Quadrant**: Priority Pilots (3.89 and 4.00 are both 3.5 or more). Governance Fit 5, so no override.
