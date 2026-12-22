# Example: Manufacturing Client Prioritisation

An illustrative package showing the method end to end. The client and every figure are made up for teaching; never present them as a real GPS-AI engagement or reuse the figures for a real client.

## Contents
1. Ranking
2. Detailed scoring (all seven use cases, with the arithmetic)
3. Quadrant map
4. Recommended sequence
5. Resources
6. Risks
7. Next steps
8. Hand-offs

## Use Case Prioritisation: [Illustrative manufacturer]

**Date**: [Assessment date]
**Client context**: $45M turnover manufacturer, 120 staff, ERP and a basic CRM, no earlier AI initiatives

In a real engagement this package is a Sheets matrix with live formulas, plus the summary below.

---

### 1. Ranking

Ranked by quadrant first, then weighted total (see `references/quadrant-logic.md` section 3).

| Rank | Use Case | Impact | Feas. | Total | Quadrant | Risk | Effort |
|------|----------|--------|-------|-------|----------|------|--------|
| 1 | Quality Inspection Assist | 4.22 | 4.38 | 4.40 | Priority Pilot | Tier 1 | Light |
| 2 | Quote Generation Speed | 4.00 | 3.88 | 3.95 | Priority Pilot | Tier 1 | Medium |
| 3 | Predictive Maintenance | 4.78 | 2.88 | 3.80 | Strategic Investment | Tier 2 | Heavy |
| 4 | Demand Forecasting | 3.78 | 2.50 | 3.20 | Strategic Investment | Tier 2 | Heavy |
| 5 | Customer Email Triage | 2.78 | 4.62 | 3.75 | Opportunistic | Tier 1 | Light |
| 6 | Inventory Optimisation | 3.22 | 3.88 | 3.65 | Opportunistic | Tier 1 | Medium |
| 7 | Compliance Document Drafting | 2.67 | 3.00 | 2.80 | Deprioritise | Tier 2 | Medium |

Predictive Maintenance ranks below Quote Generation despite its higher impact because it sits in a lower quadrant: feasibility 2.88 is below 3.5.

---

### 2. Detailed Scoring

Formulas: Total = sum of score x weight. Impact = (Value x 20 + Strategic x 15 + Friction x 10) / 45. Feasibility = (Data x 15 + Technical x 10 + Capability x 10 + Effort x 5) / 40.

#### Quality Inspection Assist

| Criterion | Score | Contribution | Notes |
|-----------|-------|--------------|-------|
| Business Value (20%) | 4 | 0.80 | About $180K a year scrap reduction potential |
| Strategic Alignment (15%) | 4 | 0.60 | Core to quality positioning |
| Data Readiness (15%) | 5 | 0.75 | Inspection images already captured |
| Operational Friction (10%) | 5 | 0.50 | Daily pain, 3 FTE on manual inspection |
| Technical Feasibility (10%) | 4 | 0.40 | Standard vision AI, camera integration |
| Governance Fit (10%) | 5 | 0.50 | Tier 1, internal process, human review |
| Capability Readiness (10%) | 4 | 0.40 | QC team engaged, basic training needed |
| Implementation Effort (5%) | 4 | 0.20 | 6-8 weeks with vendor support |
| Quick Win Potential (5%) | 5 | 0.25 | Demo possible in 2 weeks |
| **Total** | | **4.40** | |

Impact = (80 + 60 + 50) / 45 = 190 / 45 = **4.22**. Feasibility = (75 + 40 + 40 + 20) / 40 = 175 / 40 = **4.38**. **Priority Pilot.**

#### Quote Generation Speed

| Criterion | Score | Contribution | Notes |
|-----------|-------|--------------|-------|
| Business Value (20%) | 4 | 0.80 | Win rate tied to response time |
| Strategic Alignment (15%) | 4 | 0.60 | Growth strategy depends on capacity |
| Data Readiness (15%) | 4 | 0.60 | Historical quotes in ERP |
| Operational Friction (10%) | 4 | 0.40 | 2-3 day quote cycle, losing deals |
| Technical Feasibility (10%) | 4 | 0.40 | ERP API available |
| Governance Fit (10%) | 4 | 0.40 | Tier 1-2, sales review before sending |
| Capability Readiness (10%) | 4 | 0.40 | Sales team eager |
| Implementation Effort (5%) | 3 | 0.15 | 2-3 months, needs testing |
| Quick Win Potential (5%) | 4 | 0.20 | Draft quotes demonstrable in 4 weeks |
| **Total** | | **3.95** | |

Impact = (80 + 60 + 40) / 45 = 180 / 45 = **4.00**. Feasibility = (60 + 40 + 40 + 15) / 40 = 155 / 40 = **3.88**. **Priority Pilot.**

#### Predictive Maintenance

| Criterion | Score | Contribution | Notes |
|-----------|-------|--------------|-------|
| Business Value (20%) | 5 | 1.00 | About $400K a year downtime cost at risk |
| Strategic Alignment (15%) | 5 | 0.75 | CEO priority: reduce unplanned downtime |
| Data Readiness (15%) | 3 | 0.45 | Sensor data exists but not centralised |
| Operational Friction (10%) | 4 | 0.40 | Weekly firefighting on equipment |
| Technical Feasibility (10%) | 3 | 0.30 | IoT integration, legacy PLCs |
| Governance Fit (10%) | 4 | 0.40 | Tier 2, maintenance decisions |
| Capability Readiness (10%) | 3 | 0.30 | Maintenance team sceptical |
| Implementation Effort (5%) | 2 | 0.10 | 4-6 months, significant integration |
| Quick Win Potential (5%) | 2 | 0.10 | Value takes 3+ months to show |
| **Total** | | **3.80** | |

Impact = (100 + 75 + 40) / 45 = 215 / 45 = **4.78**. Feasibility = (45 + 30 + 30 + 10) / 40 = 115 / 40 = **2.88**. **Strategic Investment**: the blocker is data centralisation.

#### The other four (scores V, S, D, F, T, G, C, E, Q in criterion order)

| Use case | Scores | Total | Impact | Feasibility | Quadrant |
|---|---|---|---|---|---|
| Demand Forecasting | 4, 4, 2, 3, 3, 4, 3, 2, 2 | 0.80+0.60+0.30+0.30+0.30+0.40+0.30+0.10+0.10 = **3.20** | 170 / 45 = **3.78** | 100 / 40 = **2.50** | Strategic Investment |
| Customer Email Triage | 2, 3, 5, 4, 5, 4, 4, 4, 5 | 0.40+0.45+0.75+0.40+0.50+0.40+0.40+0.20+0.25 = **3.75** | 125 / 45 = **2.78** | 185 / 40 = **4.62** | Opportunistic |
| Inventory Optimisation | 3, 3, 4, 4, 4, 5, 4, 3, 3 | 0.60+0.45+0.60+0.40+0.40+0.50+0.40+0.15+0.15 = **3.65** | 145 / 45 = **3.22** | 155 / 40 = **3.88** | Opportunistic |
| Compliance Document Drafting | 3, 2, 3, 3, 3, 3, 3, 3, 2 | 0.60+0.30+0.45+0.30+0.30+0.30+0.30+0.15+0.10 = **2.80** | 120 / 45 = **2.67** | 120 / 40 = **3.00** | Deprioritise |

---

### 3. Quadrant Map

| | Feasibility below 3.5 | Feasibility 3.5 or more |
|---|---|---|
| **Impact 3.5 or more** | **STRATEGIC INVESTMENTS**: Predictive Maintenance, Demand Forecasting | **PRIORITY PILOTS**: Quality Inspection, Quote Generation |
| **Impact below 3.5** | **DEPRIORITISE**: Compliance Document Drafting | **OPPORTUNISTIC**: Email Triage, Inventory Optimisation |

---

### 4. Recommended Sequence

This package closes ALIGN; Phase 1 starts PROVE. Phases match the roadmap's 90, 180 and 365-day horizons.

**Phase 1 (days 1-90):**

1. **Quality Inspection Assist**
   - *Why first*: top of the Priority Pilots, lowest risk, fastest demo
   - *Learning value*: builds AI confidence on the shop floor
   - *Owner*: QC Manager, with the Operations Director as sponsor
   - *Success measure*: 20% fewer missed defects

2. **Quote Generation Speed**
   - *Why in parallel*: different team (sales), no dependency on #1
   - *Learning value*: proves value in a commercial function
   - *Owner*: Sales Manager, with the Sales Director as sponsor
   - *Success measure*: quote cycle cut from 3 days to same day

3. **Preparation**: start centralising sensor data for Predictive Maintenance
   - *Work*: 6-week data engineering sprint
   - *Owner*: IT lead

**Phase 2 (days 91-180):**

4. **Predictive Maintenance** (from day 91)
   - *Why now*: data foundation ready; Phase 1 built confidence
   - *Owner*: Maintenance Supervisor, with the COO as sponsor
   - *Success measure*: one prevented unplanned outage

5. **Customer Email Triage and Inventory Optimisation** (if bandwidth allows)
   - *Why*: easy wins; Inventory builds on the ERP familiarity from Quote Generation
   - *Owner*: Customer Service Lead; Supply Chain Manager

**Phase 3 (days 181-365):**

6. **Demand Forecasting**
   - *Why later*: depends on the data infrastructure from Predictive Maintenance
   - *Requires*: historical demand plus sensor correlation

7. **Review the deprioritised case**: Compliance Document Drafting
   - *Revisit if*: governance maturity increases or regulatory pressure rises

---

### 5. Resources

| Use Case | Effort | Key Capabilities | Dependencies |
|----------|--------|------------------|--------------|
| Quality Inspection | Medium (6-8 weeks) | Vision AI vendor, camera integration | None |
| Quote Generation | Medium (2-3 months) | ERP API, prompt design | None |
| Predictive Maintenance | Heavy (4-6 months) | IoT, data engineering, machine learning | Data centralisation |
| Customer Email Triage | Light (3-4 weeks) | Email platform integration | None |
| Inventory Optimisation | Medium (2 months) | ERP integration | Quote Generation learning |
| Demand Forecasting | Heavy (4+ months) | Data science, historical data | Predictive Maintenance infrastructure |

---

### 6. Risks

**Showstoppers** (resolve before proceeding):

| Risk | Use Case | Mitigation |
|------|----------|------------|
| Sensor data not accessible | Predictive Maintenance | IT assessment during Phase 1 preparation |
| QC team resistance | Quality Inspection | Early involvement; "assist, not replace" framing |

**Manageable** (monitor):

| Risk | Use Case | Mitigation |
|------|----------|------------|
| ERP API limitations | Quote Generation | API discovery sprint in week 1 |
| Vendor delivery delay | Quality Inspection | Identify a backup vendor |
| Scope creep | All | Clear success measures and stage-gates |

---

### 7. Next Steps

1. **This week**: confirm executive sponsors for the Phase 1 pilots
2. **Week 2**: start Quality Inspection vendor selection
3. **Week 3**: ERP API discovery for Quote Generation
4. **Month 1**: set up AI Council governance (monthly reviews)
5. **Day 90**: Gate 2 review, pivot or persevere, on both pilots

---

### 8. Hand-offs

**For `roi-business-case-builder`**: a Rapid Estimate, then a full case if the board needs one, on Quality Inspection and Quote Generation, using the notes above as starting assumptions (to be validated).

**For `gps-ai-strategy-roadmap-generator`**: the matrix and the three phases feed its opportunity map and its 90, 180 and 365-day horizons.

**For `proposal-generator`**: the Phase 1 pilots as Option A of a GPS-AI engagement to deliver them, with effort bands and success measures.

**For `presentation-architect`** (if a board deck is asked for), seven slides:
1. Executive summary
2. Scoring method
3. Quadrant map (chart from `dataviz`)
4. Phase 1 pilots
5. Resources and timeline
6. Risks and governance
7. Decision requested
