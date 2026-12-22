# Comprehensive Integration Workflows
## Multi-Skill Combinations for GPS-AI Consulting

This guide provides detailed workflows for combining ai-transformation-consulting with other GPS-AI skills to create complete, high-value deliverables.

---

## Table of Contents

1. [Board-Ready Presentation Workflow](#board-ready-presentation-workflow)
2. [Online Diagnostic and Analysis Workflow](#online-diagnostic-and-analysis-workflow)
3. [Process Improvement with AI Workflow](#process-improvement-with-ai-workflow)
4. [Stakeholder Engagement and Change Workflow](#stakeholder-engagement-and-change-workflow)
5. [Professional Document Production Workflow](#professional-document-production-workflow)
6. [Complete AI Transformation Programme Workflow](#complete-ai-transformation-programme-workflow)
7. [Edge Cases and Troubleshooting](#edge-cases-and-troubleshooting)

---

## Board-Ready Presentation Workflow

**Objective**: Create professional, brand-consistent presentations for board or executive audiences

**Skills Used**: ai-transformation-consulting → presentation-architect → theme-factory

**Estimated Time**: 10-15 minutes  
**Complexity**: Low  
**Value**: Very High (93-95% time savings)

### Step-by-Step Process

#### Step 1: Content Generation (ai-transformation-consulting)

**Prompt Template**:
```
Create a presentation on [TOPIC] for [AUDIENCE].

Requirements:
- Purpose: [Decision/Information/Discussion]
- Duration: [15/30/45 minutes]
- Slide count: [Target number]
- Deliverable type: Strategic/Executive
- Key message: [Main takeaway]

Context: [Provide specific organisational context]
```

**Example**:
```
Create a presentation on AI governance for board of directors.

Requirements:
- Purpose: Board approval of governance framework
- Duration: 30 minutes
- Slide count: 15-20 slides
- Deliverable type: Strategic/Executive
- Key message: Approve $180K investment in AI governance to enable safe, systematic AI adoption

Context: TechManufacture Industries, 5 active AI pilots, no coordinated governance, mid-market manufacturing
```

**Expected Output**:
- Structured slide-by-slide content
- PIIA framework applied
- GPS-AI methodology embedded
- Speaking notes included
- Board-appropriate voice

**Quality Check**:
```bash
python3 scripts/validate_gps_ai_content.py [filename].md --deliverable-type strategic
```

Target score: 85+/100

---

#### Step 2: Format into Presentation (presentation-architect)

**Prompt Template**:
```
Convert this slide-by-slide content into a professional PowerPoint presentation.

Requirements:
- Professional business layout
- Clear visual hierarchy
- Appropriate use of bullet points
- Data formatted in tables where appropriate
- Consistent formatting throughout
- [Board/Executive/Technical]-appropriate design

[Paste structured content from Step 1]
```

**Expected Output**:
- PowerPoint file (.pptx)
- Professional layout applied
- Visual hierarchy established
- Tables and data formatted
- Consistent slide design

**Common Issues and Solutions**:

| Issue | Solution |
|-------|----------|
| Content too dense on slides | Edit content in Step 1 before formatting |
| Inconsistent formatting | Specify "consistent formatting" explicitly in prompt |
| Poor visual hierarchy | Request "clear visual hierarchy with headers and subheaders" |
| Missing speaker notes | Add "include speaker notes from content" to prompt |

---

#### Step 3: Apply Branding (theme-factory) [OPTIONAL]

**Prompt Template**:
```
Apply [BRAND NAME] branding to this presentation.

Brand characteristics:
- Primary colour: [HEX code]
- Accent colour: [HEX code]
- Font: [Font name]
- Style: [Professional/Modern/Conservative/Creative]
- Audience: [Board/Executive/General business]
```

**Example**:
```
Apply GPS-AI brand styling to this presentation.

Brand characteristics:
- Primary colour: Navy blue (#1E3A5F)
- Accent colour: Teal (#00A99D)
- Font: Professional sans-serif
- Style: Professional, trustworthy, modern but not flashy
- Audience: Board directors
```

**Expected Output**:
- Branded presentation
- GPS-AI colours applied
- Consistent visual identity
- Maintained readability

**Quality Check**:
- Branding enhances (not distracts from) content ✓
- Text remains readable (contrast check) ✓
- Professional appearance maintained ✓

---

### Complete Workflow Example

**Input** (5 minutes):
```
Create presentation on AI governance for board directors. Purpose: Board approval. 
Duration: 30 min. Include governance framework, implementation plan, budget request.
```

**Process**:
1. ai-transformation-consulting generates 18-slide content (3 min)
2. Validate content quality (30 sec)
3. presentation-architect formats into PowerPoint (3 min)
4. theme-factory applies GPS-AI branding (2 min)
5. Final review and export (1 min)

**Output** (10 minutes total):
- Professional, brand-consistent, board-ready presentation
- GPS-AI methodology embedded
- Strategic/executive voice maintained
- Ready for immediate delivery

**Traditional Manual Process**: 140-195 minutes  
**Time Savings**: 93-95%

---

## Online Diagnostic and Analysis Workflow

**Objective**: Create, deploy, and analyse online assessments for client organisations

**Skills Used**: ai-transformation-consulting → netlify-diagnostic-app-builder (scored diagnostic) or survey-mastery (internal survey) → gps-ai-diagnostic-analyser and ai-transformation-consulting

**Estimated Time**: 30-45 minutes (initial), 15 minutes (analysis)  
**Complexity**: Medium  
**Value**: High (scalable diagnostics, data-driven consulting)

### Step-by-Step Process

#### Step 1: Design Diagnostic Framework (ai-transformation-consulting)

**Prompt Template**:
```
Create a diagnostic assessment for [TARGET AUDIENCE] to evaluate [CAPABILITY/READINESS].

Requirements:
- Assessment dimensions: [3/5/7 dimensions]
- Target completion time: [5/10/15 minutes]
- Output needed: Scored results with recommendations
- Deliverable type: Diagnostic/Assessment

Organisation context: [Industry, size, maturity]
```

**Example**:
```
Create a diagnostic assessment for mid-market manufacturing executives to evaluate AI readiness.

Requirements:
- Assessment dimensions: 5 dimensions (Strategic Clarity, Data Readiness, Workforce Capability, Governance and Risk, Change Readiness)
- Target completion time: 10-15 minutes
- Output needed: Readiness score, friction points, priority actions
- Deliverable type: Diagnostic/Assessment

Organisation context: $50-250M revenue manufacturers, emerging AI interest
```

**Expected Output**:
- 5 assessment dimensions defined
- 5 questions per dimension (GPS-AI diagnostic rules)
- Scoring on the five-band scale owned by gps-ai-diagnostic-analyser (Not Ready, Emerging, Developing, Ready, Leading), mapped to ALIGN, PROVE or SCALE
- Interpretation guidelines
- Recommendation framework

---

#### Step 2: Build the diagnostic (netlify-diagnostic-app-builder) or an internal survey (survey-mastery)

A scored diagnostic follows the GPS-AI diagnostic rules and is built in Netlify (`netlify-diagnostic-app-builder`); Google Forms is for a client's own internal surveys. The prompt below is for the internal-survey route; for a scored diagnostic, hand the Step 1 framework to netlify-diagnostic-app-builder instead.

**Prompt Template** (internal survey):
```
Convert this framework into a Google Forms survey for internal use (not a scored GPS-AI diagnostic).

Requirements:
- Multi-page form (one dimension per page)
- Progress indicator
- Answer scale stated for each question
- Section headers with dimension descriptions
- Professional formatting

[Paste diagnostic framework from Step 1]
```

**Expected Output**:
- Step-by-step Google Forms build for Andrew (or the client) to create the form
- Multi-page structure
- Clear questions with rating scales
- Section descriptions
- Professional appearance

**Configuration Checklist**:
- [ ] Response collection enabled
- [ ] Email collection (if needed for follow-up)
- [ ] Multiple submissions allowed? (decide based on use case)
- [ ] Results summary available to respondent?
- [ ] Confirmation message configured

---

#### Step 3: Analyse Results and Generate Report (ai-transformation-consulting)

**After receiving survey responses**:

**Prompt Template**:
```
Analyse these diagnostic survey results and generate a readiness report (scores and bands read by gps-ai-diagnostic-analyser).

Survey data: [Paste CSV or summary data]

Report requirements:
- Overall readiness assessment
- Dimension-by-dimension analysis
- Critical friction points identified
- Prioritised recommendations
- Consulting engagement opportunities
- Deliverable type: Diagnostic/Assessment
```

**Expected Output**:
- Executive summary of findings
- Dimension scores and interpretation
- Friction point analysis
- Priority recommendations with timelines
- Natural consulting engagement pathways

**Report Enhancement**:
```bash
# Validate report quality
python3 scripts/validate_gps_ai_content.py readiness_report.md --deliverable-type diagnostic

# If creating presentation format
Use presentation-architect to format findings into slide deck
```

---

### Complete Workflow Example

**Scenario**: Manufacturing client wants to assess AI readiness across leadership team

**Step 1** (15 min): Design 5-dimension diagnostic with 25 questions total (5 per dimension)
**Step 2** (15 min): Build it in Netlify through netlify-diagnostic-app-builder (or a Google Form if it is an unscored internal survey)
**Step 3** (Deploy): Share link with 12 executives, collect responses over 1 week
**Step 4** (15 min): Analyse results, generate readiness report with recommendations

**Consulting Leverage**:
- Diagnostic reveals specific readiness gaps
- Recommendations create natural engagement opportunities
- Report positions GPS-AI as assessment expert
- Follow-up pathways built into recommendations

---

## Process Improvement with AI Workflow

**Objective**: Identify process inefficiencies and evaluate AI application opportunities

**Skills Used**: business-process-improvement → ai-transformation-consulting → ai-transformation-consulting

**Estimated Time**: 2-4 hours (comprehensive analysis)  
**Complexity**: High  
**Value**: Very High (combines operational excellence with AI transformation)

### Step-by-Step Process

#### Step 1: Process Analysis (business-process-improvement)

**Prompt Template**:
```
Analyse the [PROCESS NAME] process for improvement opportunities.

Current state:
- Process steps: [Describe or provide process map]
- Pain points: [Known issues]
- Metrics: [Current performance data]

Analysis needed:
- Value stream mapping
- Waste identification
- Bottleneck analysis
- Improvement opportunity ranking
```

**Expected Output**:
- Value stream map
- Waste analysis (7 wastes identified)
- Bottleneck identification
- Quantified improvement opportunities
- Process improvement recommendations

---

#### Step 2: AI Opportunity Identification (ai-transformation-consulting)

**Prompt Template**:
```
Based on this process analysis, identify AI application opportunities.

Process analysis: [Paste findings from Step 1]

Evaluate for:
- Which inefficiencies could AI address?
- What data is available for AI applications?
- What are the risks and requirements?
- Which opportunities should be prioritised?

Deliverable type: Operational/Implementation
```

**Expected Output**:
- AI use case identification
- Suitability assessment for each use case
- Data requirements and availability
- Risk assessment (using 3-tier model)
- Prioritisation with business case logic

**Key Questions to Answer**:
1. Is AI the right solution or would process redesign be better?
2. What's the realistic value potential (not just theoretical)?
3. What data, systems, and governance are required?
4. What are the adoption challenges?
5. Should we pilot or use alternative approaches?

---

#### Step 3: Implementation Roadmap (ai-transformation-consulting)

**Prompt Template**:
```
Create an implementation roadmap for these AI use cases.

Priority use cases: [From Step 2]

Include:
- Sequencing and dependencies
- Quick wins vs. strategic bets
- Governance requirements
- Change management approach
- Stage-gate milestones
- Resource and budget estimates

Deliverable type: Operational/Implementation
```

**Expected Output**:
- Phased implementation plan
- Quick wins identified (3-6 month horizon)
- Strategic initiatives defined (6-18 months)
- Governance framework requirements
- Change management approach
- Resource and investment estimates

---

### Complete Workflow Example

**Scenario**: Manufacturing client wants to improve quote-to-order process

**Step 1** (90 min): business-process-improvement analysis
- Maps current 23-step process
- Identifies 8 hours average cycle time
- Finds bottlenecks in pricing review (3 hours) and technical validation (2 hours)
- Quantifies $400K annual opportunity (time savings + faster quote conversion)

**Step 2** (45 min): ai-transformation-consulting AI opportunity assessment
- Identifies 3 AI use cases:
  1. Automated pricing optimisation (High priority, Tier 2 risk)
  2. Technical specification validation (Medium priority, Tier 2 risk)
  3. Quote content generation (Quick win, Tier 1 risk)
- Assesses data availability (pricing history excellent, specs moderate, templates good)
- Recommends sequencing: #3 (quick win) → #1 (high value) → #2 (enabling capability)

**Step 3** (45 min): ai-transformation-consulting implementation roadmap
- Phase 1 (3 months): Quote content generation pilot
- Phase 2 (6 months): Pricing optimisation pilot
- Phase 3 (12 months): Technical validation (after data enrichment)
- Governance: Establish review standards, approval process
- Change: Champion network, training programme
- Budget: $180K total investment, $400K annual value target

**Deliverables**:
1. Process analysis report (business-process-improvement)
2. AI opportunity assessment (ai-transformation-consulting)
3. Implementation roadmap (ai-transformation-consulting)
4. Executive presentation (presentation-architect + theme-factory)

**Consulting Engagement Value**:
- Combined expertise in process improvement AND AI
- Data-driven recommendations (not vendor-driven)
- Clear ROI and business case
- Implementation support opportunities

---

## Stakeholder Engagement and Change Workflow

**Objective**: Understand stakeholder perspectives and design effective change strategy

**Skills Used**: stakeholder-empathy-mapping → ai-transformation-consulting → ai-transformation-consulting

**Estimated Time**: 3-5 hours (comprehensive programme)  
**Complexity**: Medium-High  
**Value**: High (change success critical to AI adoption)

### Step-by-Step Process

#### Step 1: Stakeholder Analysis (stakeholder-empathy-mapping)

**Prompt Template**:
```
Map stakeholder perspectives for [CHANGE INITIATIVE].

Stakeholders:
- [List key stakeholder groups: executives, managers, frontline, IT, etc.]

For each group, assess:
- Current understanding of AI/change
- Concerns and fears
- Motivations and wants
- Potential resistance patterns
- Influence and impact level
```

**Expected Output**:
- Stakeholder empathy maps
- Resistance pattern identification
- Influence network analysis
- Engagement priority ranking
- Key concerns by stakeholder group

---

#### Step 2: Change Strategy Design (ai-transformation-consulting)

**Prompt Template**:
```
Design a change strategy for AI adoption based on stakeholder analysis.

Stakeholder insights: [Paste findings from Step 1]

Apply FFWA framework:
- Frustrations: What problems are stakeholders experiencing?
- Fears: What concerns must be addressed?
- Wants: What motivates stakeholders?
- Aspirations: What outcomes do they desire?

Deliverable type: Operational/Implementation
```

**Expected Output**:
- FFWA-based change strategy
- Stakeholder-specific messaging
- Addressing resistance strategies
- Quick wins to build momentum
- Champion identification and development
- Communication plan framework

---

#### Step 3: Communication and Training Materials (ai-transformation-consulting)

**Prompt Template**:
```
Create change communication and training materials.

Change strategy: [From Step 2]

Materials needed:
- Executive briefing (for leadership buy-in)
- Manager talking points (for cascading communication)
- FAQ addressing key concerns
- Training curriculum outline (role-based)
- Champion programme design

Deliverable types: Mix of Marketing/Education and Operational/Implementation
```

**Expected Output**:
- Executive briefing deck
- Manager communication toolkit
- Comprehensive FAQ
- Role-based training curriculum
- Champion programme materials

---

### Complete Workflow Example

**Scenario**: Enterprise deploying AI Council governance model, anticipating resistance

**Step 1** (60 min): stakeholder-empathy-mapping
- Identifies 5 stakeholder groups: Board, C-suite, Department heads, IT, Frontline
- Maps concerns:
  * Board: "Will this slow innovation?" "What's the ROI?"
  * Dept heads: "More bureaucracy?" "Loss of autonomy?"
  * IT: "More work for us?" "Unclear accountability?"
  * Frontline: "AI replacing jobs?" "Will I need new skills?"

**Step 2** (90 min): ai-transformation-consulting change strategy
- Applies FFWA framework:
  * Frustrations: Siloed AI efforts, unclear decisions, risk exposure
  * Fears: Bureaucracy, loss of control, job loss, skill gaps
  * Wants: Clear guidance, safe experimentation, support
  * Aspirations: Innovation, competitive advantage, efficiency
- Designs stakeholder-specific messaging
- Identifies quick wins (clear decision path = faster approvals, not slower)

**Step 3** (120 min): ai-transformation-consulting communication materials
- Board briefing: Risk-to-opportunity framing, ROI focus
- Manager toolkit: Governance as enabler, FAQ, talking points
- Frontline communications: Job enhancement (not replacement), training support
- Champion programme: 20 champions across departments, monthly community

**Results**:
- Proactive change management (not reactive)
- Stakeholder-specific engagement
- Resistance patterns addressed before they emerge
- Natural consulting engagement (champion training, communication support)

---

## Professional Document Production Workflow

**Objective**: Create professional, brand-consistent Word documents

**Skills Used**: ai-transformation-consulting → gps-ai-document-style-system → gps-ai-brand-qa

**Estimated Time**: 15-20 minutes  
**Complexity**: Low  
**Value**: High (professional quality, time savings)

### Step-by-Step Process

#### Step 1: Content Generation (ai-transformation-consulting)

**Prompt Template**:
```
Create a [DOCUMENT TYPE] on [TOPIC].

Requirements:
- Audience: [Target audience]
- Purpose: [Decision/Information/Reference]
- Length: [Target pages or word count]
- Deliverable type: [Strategic/Diagnostic/Operational]
- Sections to include: [List required sections]
```

**Example**:
```
Create an AI governance policy document.

Requirements:
- Audience: All employees
- Purpose: Reference guide for acceptable AI use
- Length: 8-12 pages
- Deliverable type: Operational/Implementation
- Sections: Purpose, Scope, Policy statements, Review standards, Approval process, Definitions
```

**Expected Output**:
- Structured document content
- GPS-AI methodology embedded
- Appropriate voice/tone
- Complete sections

---

#### Step 2: Build the Branded Word File (gps-ai-document-style-system)

Hand the approved content to `gps-ai-document-style-system`, which holds the GPS-AI brand tokens, cover page, callouts, tables and signature block as importable code, and builds the `.docx`. Bio and contact details come from `gps-ai-contact-and-cta-standards`. If Andrew supplies a client template instead, keep its structure and branding (`assets/template-examples/template-integration-guide.md`).

**Expected Output**:
- Branded GPS-AI Word document (.docx)
- Cover page, heading styles, headers, footers and page numbers
- Verification run and every page rendered and checked

---

#### Step 3: Brand QA (gps-ai-brand-qa)

Run `gps-ai-brand-qa` Mode 2 (Word) last, before anything goes to the client.

---

### Use Cases and Examples

**Board Papers**:
1. ai-transformation-consulting (PIIA structure, governance recommendations)
2. gps-ai-document-style-system (branded Word build)
3. gps-ai-brand-qa (pre-delivery check)

**Policy Documents**:
1. ai-transformation-consulting (acceptable use policy, review standards)
2. gps-ai-document-style-system (numbered clauses, branded build)
3. gps-ai-brand-qa (pre-delivery check)

**Strategic Plans**:
1. ai-transformation-consulting (roadmap, initiatives, business cases)
2. gps-ai-document-style-system (branded build, tables, timelines)
3. gps-ai-brand-qa (pre-delivery check)

---

## Complete AI Transformation Programme Workflow

**Objective**: Design comprehensive multi-month AI transformation programme

**Skills Used**: Multiple skills in sequence and parallel

**Estimated Time**: 8-12 hours (full programme design)  
**Complexity**: Very High  
**Value**: Exceptional (complete transformation roadmap)

### Programme Components

#### Phase 1: Assessment (Weeks 1-4)

**Workflow 1: Organisational Readiness**
- ai-transformation-consulting → Readiness diagnostic design
- survey-mastery → Online assessment deployment
- ai-transformation-consulting → Results analysis and report

**Workflow 2: Stakeholder Understanding**
- stakeholder-empathy-mapping → Stakeholder analysis
- ai-transformation-consulting → Change strategy design

**Deliverables**:
- Readiness assessment report
- Stakeholder engagement plan
- Executive briefing presentation

---

#### Phase 2: Strategy Development (Weeks 5-8)

**Workflow 3: Use Case Identification**
- business-process-improvement → Process analysis
- ai-transformation-consulting → AI opportunity assessment
- ai-transformation-consulting → Use case prioritisation

**Workflow 4: Governance Design**
- ai-transformation-consulting → Governance framework
- ai-transformation-consulting → Policy development
- gps-ai-document-style-system → Policy documentation

**Deliverables**:
- AI strategic roadmap
- Prioritised use case portfolio
- Governance framework
- Board approval package (presentation-architect + theme-factory)

---

#### Phase 3: Foundation Building (Weeks 9-16)

**Workflow 5: Literacy Development**
- ai-transformation-consulting → Training curriculum design
- ai-transformation-consulting → Workshop materials
- presentation-architect → Training presentations

**Workflow 6: Governance Implementation**
- ai-transformation-consulting → AI Council charter
- ai-transformation-consulting → Review standards
- ai-transformation-consulting → 90-day playbook

**Deliverables**:
- Executive education programme
- Role-based training materials
- AI Council operating model
- Policy suite

---

#### Phase 4: Pilot Execution (Weeks 17-28)

**Workflow 7: Pilot Design**
- ai-transformation-consulting → Pilot proposals
- ai-transformation-consulting → Success criteria
- ai-transformation-consulting → Stage-gate evaluation

**Workflow 8: Change Management**
- ai-transformation-consulting → Communication materials
- ai-transformation-consulting → Champion programme
- survey-mastery → Adoption tracking surveys

**Deliverables**:
- Pilot project plans
- Stage-gate evaluation framework
- Change management toolkit
- Adoption dashboards

---

### Integration Map

```
ASSESSMENT ──┬──> STRATEGY ──┬──> FOUNDATION ──┬──> PILOT ──> SCALE
             │               │                 │
     ┌───────┴───────┐  ┌────┴────┐       ┌────┴────┐
     │               │  │         │       │         │
Readiness      Stakeholder  Use Cases  Governance  Literacy  Pilots
Diagnostic     Analysis     Portfolio  Framework   Programmes  Execution
     │               │  │         │       │         │
     │               │  │         │       │         │
ai-tc ─> survey  empathy  bpi ─> ai-tc  ai-tc    ai-tc ──> ai-tc
     └> ai-tc    ─> ai-tc      └> ai-tc ─> doc-style ─> pres-a ─> survey

Legend:
ai-tc = ai-transformation-consulting
bpi = business-process-improvement
pres-a = presentation-architect
empathy = stakeholder-empathy-mapping
doc-style = gps-ai-document-style-system
brand-qa = gps-ai-brand-qa
```

---

## Edge Cases and Troubleshooting

### Common Integration Issues

#### Issue 1: Content Loss During Format Transfer

**Problem**: Information from Step 1 (content generation) doesn't appear in Step 2 (formatting)

**Solutions**:
1. **Verify complete content transfer**: Copy ALL content, including headers and metadata
2. **Check for formatting conflicts**: Remove any special characters or formatting that may cause parsing issues
3. **Explicit instructions**: In formatting prompt, say "include ALL content from the input, do not omit any sections"
4. **Review before finalising**: Always review formatted output against original content

**Prevention**:
- Save content from Step 1 before formatting
- Use plain text transfer (copy/paste into plain text editor first)
- Explicit "include everything" instruction in formatting prompt

---

#### Issue 2: GPS-AI Methodology Lost in Formatting

**Problem**: Professional formatting skill doesn't preserve GPS-AI frameworks or voice

**Solutions**:
1. **Validate BEFORE formatting**: Run validation script on Step 1 output
2. **Explicit preservation instructions**: "Maintain GPS-AI frameworks and terminology exactly as written"
3. **Review GPS-AI elements**: Check that signature phrases, odd-numbered frameworks, and voice are preserved
4. **Iterate if needed**: Go back to Step 1 and strengthen GPS-AI elements before reformatting

**Prevention**:
- Always validate content before formatting
- Use formatting skills for structure/appearance, not content
- Make content edits in Step 1, not after formatting

---

#### Issue 3: Over-Formatting or Design Distraction

**Problem**: Branding or design overwhelms content readability

**Solutions**:
1. **Readability first**: Explicitly request "maintain readability, branding should enhance not distract"
2. **Conservative branding**: For board/executive audiences, err on side of conservative professional design
3. **Contrast check**: Ensure text has sufficient contrast with backgrounds
4. **Test printability**: Check if document/presentation is readable when printed in greyscale

**Prevention**:
- Specify audience in branding prompt (board = conservative, workshop = more creative)
- Request "professional and subtle" branding for executive audiences
- Always preview before delivering

---

#### Issue 4: Diagnostic Survey Design Complexity

**Problem**: Complex diagnostic framework difficult to translate to online survey

**Solutions**:
1. **Simplify first**: Review diagnostic questions - can they be answered with simple scales?
2. **Break into stages**: Use multi-page surveys (one dimension per page)
3. **Progress indicators**: Help respondents know how much remains
4. **Test before deployment**: Have 2-3 people test survey before wide distribution
5. **Scoring transparency**: Decide if respondents see scores immediately or receive report later

**Prevention**:
- Design with survey platform constraints in mind
- Keep questions simple and unambiguous
- Test survey flow before deployment
- Have clear scoring and reporting plan before building survey

---

#### Issue 5: Multi-Skill Workflow Complexity

**Problem**: Workflow has too many steps or skills, becoming unwieldy

**Solutions**:
1. **Simplify**: Can some steps be combined or eliminated?
2. **Automate**: For repeated workflows, create templates and standard prompts
3. **Batch work**: Group similar tasks (all content generation together, all formatting together)
4. **Document**: Create workflow checklist for complex multi-step processes
5. **Delegate**: Some steps may be better handled by client team with guidance

**Prevention**:
- Start simple, add complexity only if value justifies
- Create templates for common workflows
- Document standard operating procedures
- Know when "good enough" is better than "perfect"

---

### Decision Trees

#### When to Use Multi-Skill vs. Single-Skill Workflows

```
START: What deliverable do you need?

└─> Board/Executive presentation with professional design?
    ├─> YES: Use multi-skill (ai-tc → pres-a → theme)
    └─> NO: Continue

└─> Professional document requiring brand compliance?
    ├─> YES: Use multi-skill (ai-tc → doc-style → brand-qa)
    └─> NO: Continue

└─> Diagnostic tool for client deployment?
    ├─> YES: Use multi-skill (ai-tc → survey → ai-tc)
    └─> NO: Continue

└─> Process improvement with AI opportunities?
    ├─> YES: Use multi-skill (bpi → ai-tc → ai-tc)
    └─> NO: Continue

└─> Quick content for internal use only?
    ├─> YES: Use single skill (ai-tc only)
    └─> NO: Evaluate based on requirements
```

#### When to Stop and When to Continue Iterating

```
After generating output, ask:

└─> Does it meet functional requirements?
    ├─> NO: Iterate on content (back to ai-tc)
    └─> YES: Continue

└─> Does it pass validation (85+ score)?
    ├─> NO: Fix GPS-AI methodology issues, re-validate
    └─> YES: Continue

└─> Is additional formatting needed?
    ├─> YES: Apply formatting skills (pres-a, doc-style)
    └─> NO: Continue

└─> Does it need brand compliance?
    ├─> YES: Apply branding (theme, doc-style), then brand-qa
    └─> NO: Continue

└─> Is it ready for client delivery?
    ├─> YES: DONE - Deliver
    └─> NO: Identify gap, iterate

STOPPING RULE: If you've iterated 3+ times without improvement, reassess requirements or simplify approach
```

---

## Quick Reference: Skill Combinations by Use Case

| Use Case | Skill Workflow | Time | Complexity |
|----------|---------------|------|------------|
| **Board presentation** | ai-tc → pres-a → theme | 10-15 min | Low |
| **Policy document** | ai-tc → doc-style → brand-qa | 15-20 min | Low |
| **Readiness diagnostic** | ai-tc → survey → ai-tc | 30-45 min | Medium |
| **Process AI analysis** | bpi → ai-tc → ai-tc | 2-4 hours | High |
| **Change strategy** | empathy → ai-tc → ai-tc | 3-5 hours | Med-High |
| **Full transformation programme** | Multiple in sequence | 8-12 hours | Very High |
| **Workshop materials** | ai-tc → pres-a | 20-30 min | Low-Med |
| **Strategy document** | ai-tc → doc-style | 15-20 min | Low |
| **Quick internal content** | ai-tc only | 5-10 min | Very Low |

---

## Prompt Templates Library

### Template 1: Board Presentation
```
Create a presentation on [TOPIC] for board of directors.

Purpose: [Decision/Information/Update]
Duration: [Minutes]
Key message: [Main takeaway]
Decision requested: [Specific approval or action]

Context:
- Organisation: [Name and industry]
- Current situation: [Brief context]
- Strategic alignment: [How this connects to strategy]

Deliverable type: Strategic/Executive
```

### Template 2: Diagnostic Assessment
```
Create a diagnostic assessment for [AUDIENCE] to evaluate [CAPABILITY].

Dimensions: [3/5/7 specific dimensions]
Questions per dimension: [Number]
Completion time: [Target minutes]
Scoring: [Describe scale]

Output needed:
- Overall score and maturity level
- Dimension scores
- Priority recommendations
- Consulting engagement opportunities

Deliverable type: Diagnostic/Assessment
```

### Template 3: Policy Document
```
Create an [POLICY NAME] policy document.

Scope: [Who/what it applies to]
Purpose: [Why policy exists]
Key requirements: [3-5 main policy statements]
Review standards: [Quality checks required]
Approval process: [Who approves what]

Audience: [All employees / Specific roles]
Deliverable type: Operational/Implementation
```

### Template 4: Change Strategy
```
Design a change strategy for [INITIATIVE].

Stakeholder insights: [Paste from stakeholder analysis]

Apply FFWA framework:
- Frustrations: [Current pain points]
- Fears: [Concerns to address]
- Wants: [Motivations]
- Aspirations: [Desired outcomes]

Deliverable type: Operational/Implementation
Include: Stakeholder messaging, resistance strategies, quick wins, champion programme
```

---

**Document Version**: 1.0  
**Last Updated**: January 25, 2026  
**Maintained By**: GPS-AI  
**Contact**: andrew.cooke@business-gps.com.au
