# Lean Mastery Framework: The Seven Domains

This framework defines the complete skill set required for Lean mastery, organized into seven mutually exclusive domains that collectively exhaust the discipline.

---

## Domain 1: Lean Thinking & Systems Insight

*The philosophical foundation and systems perspective*

### 1.1 Value Definition
Translate customer, regulator, and internal stakeholder needs into clear "value" and service levels. Distinguish value-adding activities from waste.

**For knowledge work**: Value is often invisible (decisions, approvals, insights) - requires explicit definition.

### 1.2 End-to-End Systems Thinking
See flow across functions; recognize that local optimization often degrades system performance. Understand upstream and downstream dependencies.

**Key insight**: Making one department faster while creating bottlenecks elsewhere reduces overall system throughput.

### 1.3 Waste Recognition for All Work Types
Identify the 8 wastes (DOWNTIME) in knowledge and service work:
- **Defects**: Errors requiring rework, unclear requirements, incomplete information
- **Overproduction**: Reports no one reads, excessive documentation, answering unasked questions
- **Waiting**: For decisions, approvals, information, other people, systems to respond
- **Non-utilized talent**: People doing work below their capability level
- **Transportation**: Unnecessary movement of information, documents, handoffs
- **Inventory**: WIP in inboxes, partially completed work, backlog of decisions
- **Motion**: Searching for files, excessive meetings, context-switching
- **Extra-processing**: Gold-plating, excessive review cycles, redundant approvals

### 1.4 Flow and Pull Logic
Understand how demand variability, capacity constraints, queue dynamics, and handoffs create delay and errors. Design systems where work is pulled by demand rather than pushed by schedule.

**Critical for knowledge work**: Pull means starting work when capacity exists, not when work arrives.

### 1.5 Theory of Constraints Fundamentals
Find and manage the system constraint. Understand that optimizing non-constraints creates inventory buildup without improving throughput.

**Five Focusing Steps**:
1. Identify the constraint
2. Exploit the constraint (maximize its output)
3. Subordinate everything else to the constraint
4. Elevate the constraint (add capacity)
5. Return to step 1 (prevent inertia from becoming new constraint)

### 1.6 Gemba Discipline
"Go see" where work happens. Trust process data and observation over narratives. Humans are unreliable narrators - they describe the "happy path" while actual work includes exceptions, workarounds, and rework loops.

**Practice**: Spend time observing actual work before designing improvements.

---

## Domain 2: Process & Value Stream Analysis

*Diagnostic capability to understand current reality*

### 2.1 Process Scoping
Define the right process boundary, start/end triggers, and handoff points unambiguously. Choose scope based on customer journey or strategic focus area.

**Common mistake**: Scoping too narrowly (single department) when problem spans entire value stream.

### 2.2 Current State Value Stream Mapping
Create VSM or service blueprint using credible data, not opinions. Include:
- Process steps and decision points
- Lead time and cycle time for each step
- Queue time / waiting time
- Work-in-progress inventory
- % Complete and Accurate (%C&A) at handoffs
- Information flows

**For knowledge work**: Map decision flows, approval chains, information transfer.

### 2.3 Work Observation at Gemba
Capture how work actually happens, including:
- Exception paths (often 40% of volume but 0% of documentation)
- Workarounds that bypass official process
- Rework loops caused by quality issues or incomplete information
- Shadow processes invisible to management

**Method**: Direct observation, day-in-the-life shadowing, process mining from system logs.

### 2.4 Process Mining for Truth-Finding
Use system event logs to see actual execution paths, cycle times, and bottlenecks. Process mining reveals:
- Actual process variants vs documented process
- Where delays really occur
- Rework frequency and patterns
- Bottleneck analysis

**Tools**: Celonis, UiPath Process Mining, Microsoft Process Advisor

### 2.5 Performance Data Collection
Measure what matters:
- **Lead time**: Total elapsed time from customer request to delivery
- **Cycle time**: Actual work time (excludes waiting)
- **WIP**: Work started but not completed
- **Queue time**: Time waiting between process steps
- **First-time-right (FTR)**: Percentage completed without rework
- **Rework %**: Percentage requiring rework
- **Demand profiles**: Volume, variety, variability over time

### 2.6 Demand Analysis
Classify demand:
- **Value demand**: Customer requests for service you exist to provide
- **Failure demand**: Demand caused by not doing something right first time (20-40% of service work)

**Example**: Customer calling to check on order status = failure demand (they shouldn't need to call).

### 2.7 Future State Design
Simplify flow, remove handoffs, create clear demand triggers, reduce batching, establish pull signals. Apply Lean principles:
- Eliminate steps that don't add value
- Combine steps to reduce handoffs
- Change sequence to enable flow
- Create pull from downstream demand
- Level workload to smooth demand

---

## Domain 3: Problem-Solving & Root Cause Discipline

*Systematic investigation and hypothesis-driven improvement*

### 3.1 A3 Thinking
Structured logic on single page (11x17 paper folded to A3 size):
1. **Background**: Why this problem matters (business impact, strategic relevance)
2. **Current State**: What's actually happening (data, observation)
3. **Root Cause Analysis**: Why it's happening (5 Whys, fishbone)
4. **Target State**: What good looks like (measurable)
5. **Countermeasures**: What we'll do (address root causes)
6. **Implementation Plan**: Who, what, when
7. **Follow-up**: How we'll verify success and sustain

**Philosophy**: A3 is a thinking process, not a template. The constraint of one page forces clarity.

### 3.2 Root Cause Investigation
Go beyond symptoms to underlying causes:

**5 Whys**: Ask "why" iteratively (typically 5 times) to reach root cause
- Start with problem statement
- Ask why it occurred
- For each answer, ask why again
- Stop when reaching a process or system issue you can fix

**Ishikawa/Fishbone**: Organize causes into categories (6Ms for manufacturing, 4Ps for services)
- **Manufacturing 6Ms**: Man, Machine, Material, Method, Measurement, Mother Nature (environment)
- **Services 4Ps**: Policies, Procedures, People, Plant (equipment/environment)

**Causal Chain Mapping**: Visualize cause-and-effect relationships, identify primary vs secondary causes

### 3.3 Hypothesis-Driven Improvement
Treat changes as experiments with predicted outcomes:
1. State the hypothesis: "If we do X, then Y will improve by Z"
2. Define success criteria
3. Implement change as controlled experiment
4. Measure actual results
5. Verify or reject hypothesis

**Avoid "solution" mindset**: Don't assume changes will work; prove they work.

### 3.4 Countermeasure Design at Appropriate Level
Address root causes through:
- **Process redesign**: Change how work flows
- **System fixes**: Change policies, procedures, systems
- **Training**: Build capability where lacking
- **Controls**: Mistake-proofing, checkpoints, visual management

**Match countermeasure to cause**: Don't train people to work around a broken process; fix the process.

### 3.5 PDCA Cycle Mastery
Plan-Do-Check-Act as continuous improvement rhythm:
- **Plan**: Identify opportunity, analyze current state, develop improvement plan
- **Do**: Implement change on small scale (pilot)
- **Check**: Measure results, compare to target
- **Act**: Standardize if successful, or adjust and retry if not

**Critical**: PDCA is iterative. Expect multiple cycles to reach target.

### 3.6 Verification and Migration Checking
Confirm:
1. The problem is actually solved (not just symptoms addressed)
2. The problem hasn't migrated elsewhere (shifting burden to another part of system)
3. New problems haven't been created (unintended consequences)

**Follow-up period**: Track performance for 6-12 months to ensure sustained improvement.

---

## Domain 4: Improvement Design & Tool Application

*Creating better future states and implementing Lean mechanisms*

### 4.1 Standard Work
Define best-known method with:
- **Sequence**: Order of steps
- **Timing**: Takt time (rate at which customer demands) and cycle time (rate we can produce)
- **Work-in-progress**: Amount of WIP at each stage
- **Quality checkpoints**: Where and how quality is verified
- **Escalation triggers**: When to deviate from standard and escalate

**For knowledge work**: Standard work for repeatable processes (invoicing, onboarding) but not for expert judgment work (strategy consulting, diagnosis).

### 4.2 Visual Management
Make status, flow, exceptions, and abnormality obvious at a glance:
- **Performance boards**: Metrics visible to team
- **Andon systems**: Signal when help needed
- **Kanban boards**: Visualize WIP and flow
- **Shadow boards**: Tool/supply organization
- **5S labels and markers**: Everything has a place

**Digital environments**: Use collaboration tools (Trello, Jira, Asana) as visual management for knowledge work.

### 4.3 Workload Leveling & Pull Systems
**Heijunka (leveling)**: Smooth production volume and mix to reduce peaks and troughs

**Pull systems**: Work is triggered by downstream demand, not upstream schedule
- **Kanban**: Visual signal (card, empty space) that triggers replenishment
- **Two-bin system**: When first bin empty, order replenishment; use second bin while waiting
- **CONWIP** (Constant WIP): Limit total WIP in system; start new work only when existing work completes

**For knowledge work**: Use WIP limits on kanban boards - don't start new work until existing work completes.

### 4.4 Quality at Source
Build quality in rather than inspect it in:
- **Poka-Yoke (mistake-proofing)**: Design to prevent errors or make them immediately obvious
- **Jidoka**: Automation with human touch; machines stop when defect detected
- **Andon (stop the line)**: Authority to stop work when quality issue discovered
- **Right-first-time design**: Eliminate rework by getting it right initially

**Service examples**: Pre-filled forms, drop-down menus to prevent errors, automated validation.

### 4.5 Kaizen Event Facilitation
Rapid improvement workshops (typically 3-5 days):
- **Pre-work**: Scope problem, assemble team, collect baseline data
- **Day 1**: Understand current state, observe at gemba
- **Day 2**: Root cause analysis, future state design
- **Day 3**: Implement quick wins, plan larger changes
- **Day 4**: Test changes, train team
- **Day 5**: Present results, plan sustainment

**Avoid theatre**: Focus on actual improvement, not impressive-looking workshops.

### 4.6 5S Workplace Organization
**Physical spaces**:
1. **Sort** (Seiri): Remove unnecessary items
2. **Set in order** (Seiton): Organize remaining items for efficiency
3. **Shine** (Seiso): Clean and inspect
4. **Standardize** (Seiketsu): Create standards for above
5. **Sustain** (Shitsuke): Maintain through discipline and audit

**Digital environments**: Apply 5S to:
- File structures and naming conventions
- Email inboxes and folder organization
- Knowledge bases and document repositories
- Templates and standard documents
- Shared drives and collaboration spaces

### 4.7 Quick Changeover (SMED)
Single-Minute Exchange of Die - reduce setup/transition time:
1. Separate internal (machine must be stopped) from external (can do while running) setup
2. Convert internal setup to external where possible
3. Streamline remaining internal setup
4. Eliminate adjustments through standardization

**Knowledge work application**: Reduce context-switching cost by batching similar work types.

---

## Domain 5: Measurement, Performance Management & Control

*Making improvement visible and sustaining gains*

### 5.1 Metric Design for Daily Management
Design metrics that drive right behaviors:
- **Leading indicators**: Predict future performance (WIP level, queue size)
- **Lagging indicators**: Report historical performance (throughput, defects)
- **Balance**: Speed, quality, cost, safety, morale
- **Controllable**: Team can influence the metric
- **Timely**: Frequent enough to act on

**Avoid vanity metrics**: Don't measure what's easy; measure what matters.

### 5.2 Statistical Literacy (Lean-Appropriate)
Understand variation to avoid tampering:
- **Common cause variation**: Natural process variation; don't react to it
- **Special cause variation**: Signal indicating problem; do investigate

**Run charts**: Plot data over time to see trends
**Control charts**: Add upper/lower control limits to distinguish common vs special cause

**When NOT to react**: Process within control limits showing normal variation.

### 5.3 Operational Cadence
Daily management system with tiered huddles:
- **Team huddle (daily, 10 min)**: Review yesterday, plan today, escalate issues
- **Supervisor huddle (daily, 15 min)**: Roll up team issues, coordinate resources
- **Manager huddle (weekly, 30 min)**: Review metrics, remove obstacles
- **Executive huddle (monthly, 1 hour)**: Strategic review, portfolio decisions

**Escalation protocol**: Clear path for issues that can't be resolved at lower tier.

### 5.4 Benefits Realization Tracking
Quantify impact credibly:
- **Time saved**: Hours freed up for value-adding work
- **Errors avoided**: Defects prevented, rework eliminated
- **Throughput increased**: More work completed in same time
- **Risk reduced**: Near-misses prevented, safety improved
- **Cost avoided**: Waste eliminated, efficiency gained

**CFO-grade rigor**: Document assumptions, show calculations, track actual vs projected.

### 5.5 Control Plans & Sustainment Mechanisms
Lock in gains through:
- **Updated standard work**: Document new best practice
- **Audit protocols**: Regular checks to verify adherence
- **Ownership assignment**: Clear accountability for process
- **Visual controls**: Make abnormality obvious
- **Training**: Ensure everyone knows new standard

**Sustainment failure** is the most common reason improvements don't last.

### 5.6 Performance Communication
Report results to stakeholders:
- **Operations**: Detailed metrics, daily/weekly trends
- **Management**: Exception reporting, strategic metrics, monthly/quarterly
- **Executives**: Financial impact, strategic alignment, quarterly/annual
- **Frontline**: Visible boards showing team performance and improvement

---

## Domain 6: People Leadership, Culture & Change

*The 80% - making improvement stick through human systems*

### 6.1 Respect for People in Practice
Not a platitude; a practical requirement:
- **Psychological safety**: People can surface problems without blame
- **Learning behaviors**: Mistakes are learning opportunities
- **Frontline involvement**: Those who do the work design the improvement
- **Problem-solving capability**: Develop people's ability to improve

**Why it matters**: Without psychological safety, problems stay hidden until they become crises.

### 6.2 Coaching Capability
Develop others' problem-solving ability rather than solving for them:
- Ask questions rather than give answers
- Guide through A3 process
- Let them struggle productively
- Provide feedback on thinking, not just output
- Build capability for future problems

**Coaching vs doing**: Solving the problem is fast; building capability is sustainable.

### 6.3 Stakeholder Management
Align diverse groups around improvement:
- **Executives**: Strategic value, financial impact, risk reduction
- **Frontline teams**: Reduced frustration, safer work, clearer processes
- **Unions/HR**: Job security through improvement, not elimination
- **Risk/compliance**: Better controls, auditability, safety
- **IT**: System improvements that support business needs

**Navigate politics**: Understand interests, build coalitions, manage conflicts.

### 6.4 Change Adoption Design
Handle resistance constructively:
- **Understand why people resist**: Often signals legitimate concerns
- **Protect service continuity**: Don't break current process before new one works
- **Build capability**: Train before expecting compliance
- **Create ownership**: Involve people in design
- **Phase implementation**: Pilot before full rollout

**Resistance as information**: Listen to objections; they often reveal design flaws.

### 6.5 Training Design (Role-Based)
Build competence for specific roles and contexts:
- **Operators**: Standard work, visual management, problem-surfacing
- **Team leaders**: Daily management, problem-solving, coaching
- **Managers**: Value stream thinking, strategic deployment, capability development
- **Executives**: Lean strategy, portfolio management, cultural leadership

**Avoid generic training**: "Lean 101 for everyone" rarely builds useful capability.

### 6.6 Behavioral Economics Application
Make the right behavior the easy behavior:
- **Choice architecture**: Design decisions to favor desired action
- **Defaults**: Set default option as the right option
- **Nudges**: Gentle pushes toward better choices
- **Friction reduction**: Remove obstacles to doing right thing
- **Friction addition**: Add obstacles to doing wrong thing

**Example**: Make standard work template the default in system rather than blank document.

### 6.7 Facilitation Mastery
Design workshops that produce results:
- **Clear objectives**: What decisions/commitments are needed
- **Right participants**: Those with knowledge, authority, or implementation role
- **Structured process**: Mix divergent (generate ideas) and convergent (make decisions) thinking
- **Manage conflict**: Surface disagreements productively
- **Drive to action**: Don't end without clear next steps and ownership

**Avoid sticky note theatre**: Workshops should produce commitments, not just documented ideas.

---

## Domain 7: Lean Strategy Deployment & Portfolio Management

*Connecting improvement to organizational strategy*

### 7.1 Hoshin Kanri (Policy Deployment)
Cascade strategic objectives into improvement initiatives:
- **X-Matrix**: Link vision → breakthrough objectives → annual objectives → improvement priorities → metrics
- **Catchball**: Iterative goal-setting between levels (not top-down dictation)
- **Bowling chart**: Track progress on strategic initiatives over time

**Purpose**: Ensure improvement effort focuses on strategic priorities, not random opportunities.

### 7.2 Strategy-to-Work Translation
Convert big goals into actionable initiatives:
- **Strategic goal**: "Improve customer satisfaction"
- **Breakthrough objective**: "Reduce order-to-delivery lead time by 50%"
- **Annual objective**: "Eliminate handoff between order entry and fulfillment"
- **Improvement priority**: "Implement pull system for order processing"
- **Metrics**: Lead time, % on-time delivery, customer satisfaction score

### 7.3 Improvement Portfolio Prioritization
Choose work based on:
- **Strategic impact**: Does it move us toward strategic goals?
- **Feasibility**: Do we have capability and resources?
- **Available capacity**: Can we execute without overwhelming organization?
- **Risk profile**: What happens if we don't improve this?
- **Urgency**: When must this be completed?

**2x2 matrices**: Impact vs effort, urgency vs importance, value vs risk

### 7.4 Governance Frameworks
Ensure improvement work is managed:
- **Portfolio review**: Monthly/quarterly review of all initiatives
- **Resource allocation**: Dedicate capacity for improvement (not just "do it in spare time")
- **Decision rights**: Who approves, escalates, terminates initiatives
- **Benefits tracking**: Are we realizing projected benefits?
- **Sustainment accountability**: Who owns the improved process?

### 7.5 Operating Model Design for Lean
Define how Lean works in your organization:
- **Roles**: Who are the Lean leads, coaches, practitioners, sponsors?
- **Routines**: Daily huddles, portfolio reviews, audits, training
- **Decision rights**: Who can approve changes, allocate resources, stop work?
- **Escalation paths**: How do issues move up hierarchy?
- **Coordination mechanisms**: How do improvement teams collaborate?

**This is the "system for improvement"** that sustains Lean beyond initial initiatives.

### 7.6 Lean Maturity Assessment
Diagnose organizational capability:
- **Awareness**: Do people know what Lean is?
- **Understanding**: Can people apply Lean thinking?
- **Competence**: Do people have Lean skills?
- **Integration**: Is Lean embedded in how we work?
- **Optimization**: Are we continuously improving our improvement capability?

**Maturity models**: CMMI, Shingo Model, customized assessment against the 7 domains.

### 7.7 Benchmarking
Understand industry-specific practices:
- Internal benchmarking: Compare across your sites/divisions
- Competitive benchmarking: Compare to direct competitors
- Functional benchmarking: Compare to best-in-class regardless of industry

**Metrics to benchmark**: Lead time, productivity, quality, cost, inventory turns, space utilization.

---

## Development Pathway by Domain

**Foundation (Years 0-2)**: Build basics across all 7 domains
- Can participate in improvement teams, collect data, implement changes designed by others

**Practitioner (Years 2-5)**: Build depth in domains 2-4
- Can lead well-scoped projects, conduct VSM, facilitate problem-solving

**Lead (Years 5-10)**: Build depth in domains 5-7
- Can design systems, coach others, deploy strategically

**Expert (Years 10+)**: Integration and synthesis
- Can diagnose organizational capability, adapt methodology to context, shape culture

---

*This framework provides comprehensive coverage of all Lean expertise. Each domain is distinct; together they define complete mastery.*
