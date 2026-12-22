# Methodology Selection: When to Use Lean vs Six Sigma vs TOC vs Agile vs BPR

Lean is powerful but not universal. Choosing the right methodology depends on problem diagnosis.

---

## The Decision Framework

### Step 1: Diagnose the Problem Type

Ask these diagnostic questions:

| Question | What It Reveals |
|----------|----------------|
| Where is time being lost? | Flow problem (waiting, handoffs, rework) |
| What's causing defects? | Variation problem (inconsistent quality, process capability) |
| What's limiting throughput? | Constraint problem (bottleneck, resource limitation) |
| Does the process fit the business? | Fundamental misalignment (obsolete design) |
| Are requirements clear? | Certainty vs uncertainty (known vs emerging needs) |

### Step 2: Match Problem to Methodology

| Problem Type | Primary Methodology | When to Use |
|--------------|---------------------|-------------|
| **Flow & Waste** | **Lean** | Handoff delays, waiting, unnecessary steps, rework, unclear triggers |
| **Variation & Defects** | **Six Sigma** | High error rates, inconsistent output, process capability issues |
| **Throughput Constraint** | **Theory of Constraints** | One bottleneck limits entire system output |
| **Fundamental Misalignment** | **BPR** | Process designed for obsolete conditions; incremental fixes won't work |
| **Uncertain Requirements** | **Agile** | Requirements emerge through delivery; iterative learning needed |

---

## Lean: For Flow and Waste Problems

### When to Use Lean

**Diagnostic signals**:
- Lead time is much longer than cycle time (lots of waiting)
- Multiple handoffs between people/departments
- Rework loops due to unclear requirements or incomplete information
- Work sitting in queues
- Demand signals unclear (push rather than pull)
- Excessive WIP (work-in-progress)
- Firefighting and expediting

**Primary problem**: Work doesn't flow smoothly from start to finish

### Lean Core Approach
- Map the value stream to see where time is lost
- Identify and eliminate 8 wastes (DOWNTIME)
- Create continuous flow or pull systems
- Standardize stable processes
- Engage people in continuous improvement

### Example Problems Lean Solves
- Order-to-delivery lead time is 14 days but actual work time is 3 hours
- Customer service requests bounce between 5 departments
- Invoices sit in approval queue for days
- Emergency work constantly disrupts planned work

### When NOT to Use Lean
- Process has low lead time but high defect rate (use Six Sigma)
- Single bottleneck limits throughput (use TOC first)
- Process fundamentally wrong for current business model (use BPR)

---

## Six Sigma: For Variation and Defect Problems

### When to Use Six Sigma

**Diagnostic signals**:
- High defect or error rates
- Inconsistent quality (sometimes good, sometimes bad)
- Process capability issues (process can't reliably meet spec)
- Special cause variation requiring investigation
- Customer complaints about quality, not speed
- Rework due to defects, not unclear requirements
- Scrap or warranty costs

**Primary problem**: Output quality varies unacceptably; defects are too common

### Six Sigma Core Approach (DMAIC)
1. **Define**: Problem statement, customer requirements, project scope
2. **Measure**: Baseline performance, identify Y=f(x) relationships
3. **Analyze**: Root cause analysis, statistical significance testing
4. **Improve**: Design and test solutions, optimize process
5. **Control**: Implement controls, monitor ongoing performance

### Example Problems Six Sigma Solves
- 8% of manufactured parts fail quality inspection
- Medical transcription has 12% error rate
- Process produces output ranging from 85-115 (target is 100±5)
- Inconsistent customer service quality across agents

### When NOT to Use Six Sigma
- Process is stable but slow (use Lean for flow problems)
- Single constraint limits throughput (use TOC)
- Variation is inherent to work type (creative work, expert judgment)

---

## Theory of Constraints (TOC): For Bottleneck Problems

### When to Use TOC

**Diagnostic signals**:
- One resource is always overloaded while others have excess capacity
- Throughput is limited by single process step or resource
- Queue builds up before one specific step
- System performance doesn't improve when optimizing non-constraints
- Adding capacity anywhere except constraint doesn't help

**Primary problem**: Single bottleneck limits entire system throughput

### TOC Core Approach (Five Focusing Steps)
1. **Identify** the constraint (what's limiting throughput?)
2. **Exploit** the constraint (maximize its output without investment)
3. **Subordinate** everything else to the constraint (optimize the system around the constraint)
4. **Elevate** the constraint (add capacity if needed)
5. **Repeat** (prevent inertia from becoming new constraint)

### Example Problems TOC Solves
- Production limited by one piece of equipment
- Hospital discharge delayed by single step (pharmacy)
- Software releases limited by one QA tester
- Order fulfillment limited by warehouse picking capacity

### When NOT to Use TOC
- Multiple bottlenecks (use Lean to reduce WIP and create flow)
- No clear constraint; widespread inefficiency (use Lean)
- Constraint is variation/quality, not capacity (use Six Sigma)

---

## Business Process Reengineering (BPR): For Fundamental Misalignment

### When to Use BPR

**Diagnostic signals**:
- Process designed for obsolete business model or technology
- Incremental improvement can't achieve required performance
- Industry disruption requires radical change
- Current process violates fundamental principles (e.g., sequential when could be parallel)
- Merger/acquisition requires process harmonization
- Strategic shift makes current process wrong

**Primary problem**: Process fundamentally misaligned with current business needs

### BPR Core Approach
1. Start with blank slate - don't assume current process
2. Design ideal process for current business model and technology
3. Challenge all assumptions
4. Think big - 10x improvement, not 10%
5. Implement radical change

### Example Problems BPR Solves
- Insurance claims process designed in 1970s (before computers)
- Bank branch processes when most customers use mobile banking
- Manufacturing process designed for mass production but now need customization
- Paper-based process in digital age

### When NOT to Use BPR
- Process is basically sound but has waste (use Lean)
- Process is sound but has quality issues (use Six Sigma)
- High risk of business disruption (use incremental improvement instead)
- Organizational change capability is low

---

## Agile: For Uncertain Requirements

### When to Use Agile

**Diagnostic signals**:
- Requirements not fully known at start
- Customer needs emerge through delivery
- Market conditions change rapidly
- Innovation and learning required
- Sequential approach creates wrong product
- Feedback loops essential
- Product development or software context

**Primary problem**: Traditional plan-then-execute approach fails because requirements emerge

### Agile Core Approach
- Deliver working product incrementally
- Iterate based on customer feedback
- Time-boxed sprints (1-4 weeks)
- Cross-functional teams
- Prioritize adaptability over plan adherence
- Frequent releases for fast feedback

### Example Problems Agile Solves
- Software product where user needs emerge through use
- New product development with uncertain market response
- Strategic initiative where learning is required
- Complex problem with no known solution

### When NOT to Use Agile
- Requirements are clear and stable (use Lean for operational flow)
- Operational process with repeatable pattern (use Lean)
- High-volume transactional work (use Lean or Six Sigma)
- Safety-critical work requiring formal verification (use structured approach)

---

## Integration: Combining Methodologies

Many real problems require synthesis of multiple approaches:

### Lean + Six Sigma (Lean Six Sigma)
**When**: Process has both flow problems and variation problems

**Approach**:
1. Use Lean VSM to identify where time is lost
2. Use Six Sigma DMAIC where defects/variation are the issue
3. Eliminate waste (Lean) then reduce variation (Six Sigma)

**Example**: Healthcare surgical process
- Lean: Reduce patient waiting time and handoffs
- Six Sigma: Reduce surgical site infections and medication errors

### Lean + TOC
**When**: System has clear bottleneck AND widespread waste

**Approach**:
1. Use TOC to identify and exploit the constraint
2. Use Lean to eliminate waste in non-constraint areas
3. Subordinate non-constraints to the constraint
4. When constraint is elevated, repeat

**Example**: Manufacturing facility
- TOC: Identify bottleneck machine, maximize its utilization
- Lean: Reduce waste in upstream/downstream processes
- Don't optimize non-constraints until constraint is elevated

### Lean + Agile (Lean Agile / DevOps)
**When**: Product development requires learning, but operations require flow

**Approach**:
- Use Agile for product development (uncertain requirements)
- Use Lean for operational processes (deployment, support, infrastructure)
- Combine: Frequent small releases (Agile) with smooth deployment flow (Lean)

**Example**: Software company
- Agile: Develop features iteratively based on user feedback
- Lean: Streamline deployment pipeline, reduce lead time from code to production

### Six Sigma + TOC
**When**: Bottleneck exists AND quality variation is issue

**Approach**:
1. Identify constraint (TOC)
2. Reduce variation at constraint (Six Sigma)
3. Exploit constraint with improved reliability
4. Reduce variation in feeding processes

**Example**: Semiconductor manufacturing
- TOC: Identify bottleneck tool
- Six Sigma: Reduce defect rate at bottleneck (increases effective capacity)

---

## Decision Tree

Use this decision tree to select methodology:

```
START: What's the primary problem?

Is there a single clear bottleneck limiting throughput?
  YES → Use TOC (Theory of Constraints)
  NO → Continue

Are requirements clear and stable?
  NO → Use Agile (for uncertainty and learning)
  YES → Continue

Is the process fundamentally wrong for current business model?
  YES → Use BPR (Business Process Reengineering)
  NO → Continue

What's the dominant issue?
  FLOW (lead time, waiting, handoffs) → Use Lean
  VARIATION (defects, inconsistency) → Use Six Sigma
  BOTH → Use Lean Six Sigma (synthesize)
```

---

## Methodology Comparison Matrix

| Dimension | Lean | Six Sigma | TOC | BPR | Agile |
|-----------|------|-----------|-----|-----|-------|
| **Primary focus** | Flow & waste | Variation & defects | Constraints | Fundamental redesign | Adaptation & learning |
| **Time horizon** | Continuous | 3-6 month projects | Continuous | 6-18 months | Iterative sprints |
| **Change magnitude** | Incremental | Moderate | Focused | Radical | Iterative |
| **Data requirement** | Moderate | High | Moderate | Low initially | Low initially |
| **Risk level** | Low | Moderate | Moderate | High | Low per iteration |
| **Best for** | Flow optimization | Quality improvement | Bottleneck management | Transformation | Product development |
| **Typical improvement** | 20-40% lead time reduction | 50-90% defect reduction | 25-100% throughput increase | 10x performance | Continuous value delivery |

---

## Context-Specific Recommendations

### Manufacturing
- **Primary**: Lean + TOC (flow and constraints)
- **Secondary**: Six Sigma for quality-critical processes
- **Avoid**: Agile for production (use for product development)

### Healthcare
- **Primary**: Lean for patient flow, Six Sigma for safety/quality
- **Secondary**: TOC for capacity-constrained resources (OR, ICU)
- **Avoid**: BPR for clinical care (preserve judgment)

### Technology / Software
- **Primary**: Agile for product development
- **Secondary**: Lean for operational processes (DevOps, support)
- **Avoid**: Heavy Six Sigma for creative work

### Professional Services (Legal, Consulting, Accounting)
- **Primary**: Lean for administrative processes
- **Secondary**: Agile for client engagement projects
- **Avoid**: Over-standardization of professional judgment

### Government / Public Sector
- **Primary**: Lean for citizen service delivery
- **Secondary**: Six Sigma for compliance processes
- **Avoid**: Pure efficiency focus (preserve equity and due process)

### Education (Universities, TAFEs)
- **Primary**: Lean for administrative processes
- **Secondary**: Agile for curriculum development
- **Avoid**: Treating students as products (preserve learning as relationship)

---

## Common Selection Mistakes

### Mistake 1: Methodology Dogma
Using one methodology for all problems because that's what you know.

**Fix**: Diagnose problem first, then select methodology.

### Mistake 2: Tools Over Thinking
Jumping to tools (kanban, DMAIC, Agile ceremonies) without understanding problem.

**Fix**: Understand the problem deeply before selecting approach.

### Mistake 3: Ignoring Context
Applying manufacturing approaches to knowledge work without adaptation.

**Fix**: Adapt methodology to work type and industry context.

### Mistake 4: Paralysis by Analysis
Spending months deciding which methodology instead of making progress.

**Fix**: Choose based on dominant problem type, start improving, adjust as you learn.

### Mistake 5: Certification Bias
Using methodology based on your certification rather than problem needs.

**Fix**: Diagnose objectively; don't let certification drive decision.

---

## Quick Selection Guide

**Use Lean when**:
- Work is waiting, bouncing between departments, sitting in queues
- Lead time is much longer than cycle time
- Firefighting and expediting are common

**Use Six Sigma when**:
- Defect rates are unacceptable
- Quality is inconsistent
- Customer complaints are about quality, not speed

**Use TOC when**:
- One resource is always the bottleneck
- Adding capacity elsewhere doesn't improve throughput
- Queue always builds at same place

**Use BPR when**:
- Process was designed for obsolete conditions
- Incremental improvement can't achieve required results
- Industry disruption requires radical change

**Use Agile when**:
- Requirements are uncertain and emerge through delivery
- Product development with learning required
- Iterative releases with customer feedback

**Use combination when**:
- Multiple problem types exist
- Follow the decision tree above

---

*The methodology is a means, not an end. Choose the approach that fits the problem, not the problem that fits your favored approach.*
