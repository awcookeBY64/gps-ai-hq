# Survey Analysis Methods

How to interpret survey data for decisions. Run `scripts/analyze_survey.py` first for the descriptive tables (see SKILL.md); this file covers what to do with them. Results go to a Sheets artifact by default. For GPS-AI scored diagnostics, report the owner's bands (Aligning, Proving, Scaling), not thresholds from here.

## Contents

- Foundational Principles
- Descriptive Statistics
- Comparative Analysis
- Correlation Analysis
- Qualitative Analysis
- Advanced Analysis Techniques
- Response Quality Indicators
- Reporting Frameworks
- Analysis Workflow
- Common Analysis Pitfalls
- Analysis Checklist

---

## Foundational Principles

1. **Look beyond averages** - Most insight lives in variance and differences
2. **Segment strategically** - Compare groups that matter for decisions
3. **Triangulate findings** - Combine quantitative and qualitative data
4. **Focus on implications** - Every finding should inform action
5. **Be honest about limitations** - Acknowledge what data cannot tell you

---

## Descriptive Statistics

### Measures of Central Tendency

**Mean (Average):**
- Sum all responses ÷ number of responses
- Use for: Normally distributed data
- Caution: Sensitive to outliers
- Example: Average satisfaction score = 3.7/5.0

**Median:**
- Middle value when responses are ordered
- Use for: Skewed distributions, ordinal data
- Advantage: Not affected by outliers
- Example: Median confidence level = 4/5

**Mode:**
- Most frequent response
- Use for: Categorical data, identifying patterns
- Useful for: Understanding most common sentiment
- Example: Most common response = "Agree"

**When to Report:**
- Report mean for normally distributed interval data
- Report median for skewed data or small samples
- Report mode for categorical or highly bimodal data
- Always report which measure you're using

### Measures of Spread

**Standard Deviation:**
- Measures spread around the mean
- High SD = high disagreement/variance
- Low SD = consensus/agreement
- Example: Mean = 3.5, SD = 1.2 (high variance suggests divergent views)

**Range:**
- Difference between highest and lowest value
- Simple but informative
- Example: Responses ranged from 1 to 5 (full scale used)

**Interquartile Range (IQR):**
- Middle 50% of responses
- Robust to outliers
- Good for understanding typical variation

**Interpretation:**
- High variance questions signal areas needing attention
- Low variance with low scores = consensus problem
- Low variance with high scores = consensus strength
- High variance = segment analysis critical

### Frequency Distributions

**What to Analyse:**
- Count of each response option
- Percentage of each response
- Cumulative percentages
- Visual: Histograms and bar charts

**Pattern Recognition:**
- **Normal distribution:** Bell curve, centred
- **Bimodal distribution:** Two peaks, polarised views
- **Skewed distribution:** Bunched at one end
- **Flat distribution:** Even spread, no consensus

**What Each Pattern Means:**

**Bimodal Example:**
```
Strongly Disagree: 35%
Disagree: 5%
Neutral: 10%
Agree: 8%
Strongly Agree: 42%
```
→ Signals polarisation, need segment analysis to understand why

**Skewed Example:**
```
Strongly Disagree: 2%
Disagree: 3%
Neutral: 10%
Agree: 35%
Strongly Agree: 50%
```
→ Strong consensus, potential ceiling effect, limited room for improvement

---

## Comparative Analysis

### Segment Comparison

**Common Segments:**
- Role (Executive, Manager, Individual Contributor)
- Function (Sales, Operations, Finance, Marketing)
- Tenure (< 1 year, 1-3 years, 3-5 years, 5+ years)
- Location (Office A, Office B, Remote)
- Team/Department
- Demographics (when relevant to decisions)

**How to Compare:**

**Side-by-side means:**
```
Question: "I have the resources I need"
Executives: 4.2/5.0
Managers: 3.1/5.0
ICs: 2.5/5.0
```
→ Clear hierarchy disconnect on resource perception

**Percentage agreeing (Top 2 Box):**
```
Question: "Communication is effective"
% Agree + Strongly Agree:
- Sales: 75%
- Operations: 45%
- Finance: 80%
```
→ Operations experiencing communication gaps

**Statistical Significance:**
- Use t-tests or ANOVA to test if differences are meaningful
- Report p-values for academic rigour
- Practical significance > statistical significance
- Difference of 0.3+ on 5-point scale often meaningful

### Time-Series Analysis

**For Repeated Surveys:**
- Track same questions over time
- Calculate change scores (Time 2 - Time 1)
- Identify trends (improving, declining, stable)
- Compare change rates across segments

**Example:**
```
Trust Score:
Q1 2023: 3.2
Q2 2023: 3.5 (+0.3)
Q3 2023: 3.8 (+0.3)
Q4 2023: 4.0 (+0.2)
```
→ Consistent improvement trend

**What to Watch:**
- Sustained trends (3+ time points)
- Acceleration or deceleration
- Divergence between segments
- Improvement plateau

### Benchmark Comparison

**Internal Benchmarks:**
- Compare to previous survey cycles
- Compare to organisational targets
- Compare across divisions/units

**External Benchmarks:**
- Industry norms (if available)
- Best-in-class organisations
- Published research findings

**Caution:**
- Ensure comparability (same questions, scales)
- Context matters (industry, size, region)
- Don't over-rely on external benchmarks
- Focus on internal improvement

---

## Correlation Analysis

### Purpose
Identify relationships between constructs to understand drivers and outcomes.

### How to Calculate
- Pearson correlation coefficient (r)
- Range: -1.0 to +1.0
- Interpretation:
  - 0.0 to 0.3: Weak
  - 0.3 to 0.7: Moderate
  - 0.7 to 1.0: Strong

### Example Analysis

**Hypothesis:** Trust drives engagement

Calculate correlation between:
- Trust scores (averaged across trust questions)
- Engagement scores (averaged across engagement questions)

**If r = 0.65:**
→ Strong positive correlation
→ As trust increases, engagement increases
→ Trust likely a driver of engagement

**What to Look For:**

**Expected correlations (validation):**
- Role clarity + Job satisfaction (should correlate)
- Workload + Stress (should correlate negatively)
- Leadership trust + Communication effectiveness (should correlate)

**Unexpected correlations (insights):**
- Training quality + Customer satisfaction (uncover indirect links)
- Meeting effectiveness + Innovation (surface hidden drivers)

**Missing correlations (problems):**
- Strategic alignment + Work priorities (should correlate - if not, signals disconnect)
- Stated values + Observed behaviours (should correlate - if not, signals authenticity gap)

### Correlation vs Causation

**Correlation is not causation.**

**Example:**
High training satisfaction correlates with high productivity.

**Possible explanations:**
1. Training causes productivity (causal)
2. High performers seek more training (reverse causal)
3. Both driven by third factor (e.g., manager quality) (confound)

**Guidance:**
- Report correlations as relationships, not causes
- Use qualitative data to explore mechanisms
- Consider alternative explanations
- Use careful language: "associated with" not "causes"

---

## Qualitative Analysis

### Open-Ended Response Coding

**Thematic Analysis Process:**

1. **Read all responses** to get overall sense
2. **Identify recurring themes** (patterns that appear 3+ times)
3. **Create code book** with theme definitions
4. **Code each response** to one or more themes
5. **Count frequency** of each theme
6. **Select representative quotes** for each theme

**Example:**

**Question:** "What is the biggest barrier to collaboration?"

**Themes Identified:**
- Siloed systems/tools (35% of responses)
- Lack of clear processes (28%)
- Time zone differences (20%)
- Unclear roles/ownership (25%)
- Cultural/trust issues (15%)

*Note: Responses can have multiple themes*

**Representative Quotes:**
"We use different project management tools in each department, so nothing syncs."
"There's no clear process for how to escalate issues across teams."

### Sentiment Analysis

**Simple Approach:**
Categorise responses as:
- Positive
- Negative
- Neutral
- Mixed

**Example:**
```
"I appreciate the effort, but execution has been poor."
→ Sentiment: Mixed (acknowledges positive intent, criticises outcome)
```

**Use Cases:**
- Overall tone assessment
- Identify areas of frustration vs celebration
- Compare sentiment across segments

### Integration with Quantitative Data

**Pattern: Quantitative-Qualitative Triangulation**

**Quantitative Finding:**
Communication effectiveness scored 2.8/5.0 (low)

**Qualitative Analysis:**
- 45% mention "inconsistent messaging"
- 38% mention "learning things secondhand"
- 30% mention "leadership not transparent"

**Integrated Insight:**
Communication problems stem from inconsistent messaging and lack of transparency, not frequency. Fix: Message alignment and leader transparency training.

**Pattern: Explain Variance**

**Quantitative Finding:**
High variance on "I have resources I need" (SD = 1.4)

**Qualitative Analysis:**
Different functions describing different resource gaps:
- Sales: CRM system limitations
- Operations: Staffing shortages
- Marketing: Budget constraints

**Integrated Insight:**
Resource challenge is real but manifests differently across functions. Solutions must be function-specific.

---

## Advanced Analysis Techniques

### Factor Analysis

**Purpose:**
Group related questions into underlying constructs.

**When to Use:**
- Validating survey structure
- Reducing question sets
- Identifying hidden dimensions

**Example:**
10 questions might load onto 3 factors:
- Factor 1: Leadership quality (4 questions)
- Factor 2: Process effectiveness (3 questions)
- Factor 3: Resource adequacy (3 questions)

**Software:**
- SPSS, R, Python (statsmodels)
- Not typically needed for operational surveys
- Useful for research-grade instruments

### Regression Analysis

**Purpose:**
Identify which factors predict outcomes.

**Example:**
Predict employee engagement from:
- Trust
- Role clarity
- Workload
- Recognition

**Output:**
"Trust and role clarity explain 58% of variance in engagement. Workload and recognition not significant predictors."

**When to Use:**
- Large sample sizes (100+ responses)
- Need to identify key drivers
- Building predictive models
- Research contexts

### Net Promoter Score (NPS)

**Question Format:**
"How likely are you to recommend [organisation/product] to others?" (0-10 scale)

**Calculation:**
- Promoters (9-10): count as positive
- Passives (7-8): count in the total only
- Detractors (0-6): subtract

NPS = % Promoters - % Detractors

**Example:**
- 50% Promoters
- 30% Passives
- 20% Detractors
→ NPS = +30

**Interpretation** (rough guide; benchmarks vary by sector, so compare with the client's own trend first):
- Above +30: strong
- 0 to +30: room to improve
- Below 0: more detractors than promoters; act on this first

**Follow-up:**
Follow the score with an open "Why?" question to understand it.

---

## Response Quality Indicators

### Red Flags

**Straight-Lining:**
- Same response to all questions
- Suggests inattention or satisficing
- Filter out or analyse separately

**Speeding:**
- Completion time < 50% of median
- May indicate low-quality responses
- Check if responses make sense

**Inconsistent Responses:**
- Contradictory answers to related questions
- Example: High satisfaction but would not recommend
- May signal confusion or poor question design

### Response Rate Analysis

**Calculate:**
- Response rate = (Completed surveys ÷ Invited respondents) × 100

**Benchmarks:**
- Internal surveys: 60-80% good, 40-60% acceptable, <40% concern
- External surveys: 20-40% good, 10-20% acceptable, <10% concern

**Non-Response Bias Check:**
- Compare early vs late respondents
- If significantly different, bias likely
- Weight results or acknowledge limitation

---

## Reporting Frameworks

### Executive Summary Structure

**1. Context (2-3 sentences)**
- What was surveyed, when, why
- Response rate and sample characteristics

**2. Key Findings (3-5 findings)**
- Most important insights
- Framed as tensions or decisions
- Quantitative + qualitative evidence

**3. Implications (1 per finding)**
- What this means for decisions
- Recommended actions
- Trade-offs to consider

**4. Next Steps**
- Immediate actions
- Further analysis needed
- Timeline for follow-up

### Dashboard Design

Default: a Sheets artifact built from the script's CSV tables, unless Andrew names a format.

**Effective Dashboards Include:**

**Overview Metrics:**
- Overall participation rate
- Average scores by construct
- Distribution of responses

**Segment Comparisons:**
- Side-by-side segment scores
- Highlight largest gaps
- Show trends over time

**Priority Areas:**
- Highlight lowest-scoring items
- Show highest-variance items
- Flag items with concerning trends

**Qualitative Insights:**
- Word clouds from open-ended responses
- Representative quotes
- Theme frequency

**Design Principles:**
- One page if possible
- Visual hierarchy (most important top-left)
- Consistent colour coding
- Annotations to guide interpretation

---

## Analysis Workflow

### Step-by-Step Process

**1. Clean Data (First)**
- Remove incomplete responses (if <80% complete)
- Check for straight-lining
- Verify response quality indicators
- Document cleaning decisions

**2. Descriptive Statistics (Foundation)**
- Calculate mean, median, SD for all questions
- Create frequency distributions
- Identify high-variance questions

**3. Segment Analysis (Core)**
- Compare key segments
- Calculate segment means and differences
- Test statistical significance where appropriate

**4. Correlation Analysis (Relationships)**
- Identify related constructs
- Look for expected and unexpected relationships
- Note missing correlations (signals problems)

**5. Qualitative Coding (Depth)**
- Code open-ended responses thematically
- Count theme frequencies
- Select representative quotes

**6. Integration (Synthesis)**
- Combine quantitative and qualitative insights
- Look for patterns across analysis types
- Identify areas of convergence and divergence

**7. Reporting (Action)**
- Structure findings around decisions
- Pair insights with implications
- Provide clear recommendations

---

## Common Analysis Pitfalls

### What to Avoid

**Over-averaging:**
- Reporting only means masks important variation
- Always examine distribution and variance

**Cherry-picking:**
- Highlighting only supportive findings
- Report full picture, including uncomfortable truths

**Over-interpreting:**
- Making causal claims from correlational data
- Generalising from small samples or low response rates

**Data dumping:**
- Presenting every finding without prioritisation
- Focus on 3-5 key insights maximum

**Ignoring qualitative data:**
- Numbers without narratives lack context
- Always integrate open-ended responses

**Segment proliferation:**
- Creating too many segments dilutes findings
- Stick to 3-5 meaningful segments maximum

**Lack of action orientation:**
- Describing problems without implications
- Every finding should inform a decision

---

## Analysis Checklist

Before finalising analysis:

- [ ] Data cleaned and quality-checked
- [ ] Descriptive statistics calculated for all questions
- [ ] Key segments compared
- [ ] High-variance questions identified and investigated
- [ ] Qualitative data coded thematically
- [ ] Quantitative and qualitative data integrated
- [ ] Findings prioritised (3-5 key insights)
- [ ] Each finding paired with implication
- [ ] Limitations acknowledged
- [ ] Recommendations actionable and specific
- [ ] Results presented clearly for decision-makers
- [ ] Plan for closing loop with participants

Analysis is not about finding everything interesting in the data. It is about finding what matters for decisions.
