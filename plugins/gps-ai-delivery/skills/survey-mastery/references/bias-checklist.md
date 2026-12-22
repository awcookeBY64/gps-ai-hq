# Bias Identification and Mitigation

Checklist for spotting and reducing survey bias: twelve biases, then a checklist by phase. For GPS-AI scored diagnostics, the owner rules in `netlify-diagnostic-app-builder` Step 2 and `gps-ai-lead-magnet-builder` `references/09-diagnostic-tools.md` Sections C and D win over anything here (see SKILL.md, "GPS-AI scored diagnostics").

## Contents

- Overview
- 1. Social Desirability Bias
- 2. Acquiescence Bias (Yea-Saying)
- 3. Non-Response Bias
- 4. Response Order Bias (Primacy/Recency)
- 5. Question Order Bias
- 6. Framing Bias
- 7. Response Scale Bias
- 8. Sampling Bias
- 9. Demand Characteristics
- 10. Recency Bias
- 11. Halo Effect
- 12. Confirmation Bias (Analyst Bias)
- Comprehensive Bias Prevention Checklist
- Recognising Irredeemable Bias

---

## Overview

Bias systematically skews survey results away from truth. Most organisational surveys overstate positivity due to multiple bias sources. Good survey design actively reduces them.

---

## 1. Social Desirability Bias

### What It Is
Respondents answer in ways they believe are socially acceptable rather than honestly.

### Why It Matters
Leads to inflated positive scores and masks real problems. Organisations believe things are better than they are.

### How to Recognise

**Red Flags:**
- Uniformly high scores on sensitive topics
- Lack of variance on questions about values or ethics
- Disconnect between survey scores and observed behaviours
- Scores improve when anonymity is emphasised

**Example:**
"I always act with integrity" receives 95% "Strongly Agree"
→ Likely social desirability (reality is more nuanced)

### Mitigation Strategies

**Design Phase:**
- **Guarantee anonymity explicitly** in introduction and reminder
- **Use behavioural indicators** instead of attitude statements
  - Bad: "Are you a team player?"
  - Better: "How often do you volunteer to help colleagues?"
- **Frame questions neutrally** without obvious "right answer"
  - Bad: "Do you support our important diversity initiatives?"
  - Better: "To what extent do diversity initiatives affect your work?"
- **Separate identity from response** (no email collection)
- **Third-party administration** where possible (external consultant)

**Analysis Phase:**
- Compare with behavioural data (actual turnover, performance, utilisation)
- Look for inconsistencies (high satisfaction but high turnover)
- Weight open-ended responses heavily (less subject to desirability bias)

---

## 2. Acquiescence Bias (Yea-Saying)

### What It Is
Tendency to agree with statements regardless of content. Respondents favour "Agree" over "Disagree."

### Why It Matters
Inflates agreement scores and masks true disagreement. Creates false consensus.

### How to Recognise

**Red Flags:**
- Consistently high agreement across all statements
- Respondents agree with contradictory statements
- Pattern of checking "Agree" down the column
- Higher agreement than behavioural data suggests

**Example:**
80% agree with "We move too quickly on decisions"
AND
75% agree with "We move too slowly on decisions"
→ Acquiescence bias likely

### Mitigation Strategies

**Design Phase:**
- **Use behavioural frequency scales** when possible
  - Replace: "I agree we have good communication" (agreement scale)
  - With: "How often do you receive timely information?" (frequency scale)
- **General surveys only: include some reverse-coded items** (sparingly; never in GPS-AI scored diagnostics, where a higher score always means better practice)
  - "Clear communication" + "Confusing messages" should correlate negatively
  - Too many reverses confuse respondents
- **General surveys only: use forced-choice questions** for critical constructs
  - "Which better describes reality: A or B?"
- **Avoid leading statement structure**
  - Bad: "Our excellent leadership team..."
  - Better: "The leadership team..."

**Analysis Phase:**
- Check for response patterns (straight-lining)
- If reverse-coded items were used, check they correlate negatively with their pair
- If acquiescence detected, focus on extremes ("Strongly Agree" only)

---

## 3. Non-Response Bias

### What It Is
People who don't respond differ systematically from those who do. Results don't represent full population.

### Why It Matters
Creates biased sample. Often the most dissatisfied or disengaged don't respond.

### How to Recognise

**Red Flags:**
- Low response rate (<60% internal, <20% external)
- Certain segments consistently under-represented
- Results inconsistent with other data sources
- Improved scores when response rate drops

**Example:**
Response rate drops from 75% to 50% between surveys, but scores improve
→ Suggests dissatisfied employees stopped responding

### Mitigation Strategies

**Design Phase:**
- **Make participation psychologically safe**
  - Guarantee anonymity
  - Explain how feedback will be used constructively
  - No retaliation policy clear
- **Keep survey short** (reduces abandonment)
- **Optimise timing** (avoid busy periods, holidays)
- **Multiple reminder strategy**
  - Send 1-2 reminders only
  - Space reminders 3-5 days apart
  - Last reminder: "Last chance" framing

**Deployment Phase:**
- **Credible sponsor** sends invitation
- **Clear value proposition**: "Your input shapes [specific decision]"
- **Time estimate** honest and visible
- **Mobile-friendly** format (many will complete on phone)

**Analysis Phase:**
- **Calculate response rates by segment**
  - If certain groups under-represented, note limitation
- **Compare early vs late respondents**
  - If significantly different, late respondents may resemble non-respondents
  - Weight results accordingly or report separately
- **Acknowledge limitation** in reporting
  - "Results represent X% of population and may not reflect views of non-respondents"

---

## 4. Response Order Bias (Primacy/Recency)

### What It Is
Respondents favour options presented first (primacy) or last (recency) in lists.

### Why It Matters
Order affects choices, creating artificial preferences.

### How to Recognise

**Red Flags:**
- First or last option selected disproportionately
- Pattern persists across similar questions
- Results change when order randomised

**Example:**
Multiple choice question with 5 options consistently shows 35% selecting first option
→ Primacy bias likely

### Mitigation Strategies

**Design Phase:**
- **Randomise option order** where appropriate
  - Good for: unordered lists (features, priorities)
  - Don't randomise: ordered scales (Strongly Disagree → Strongly Agree)
- **Balance question order** across respondents
  - Randomise question sequence (where platform allows)
  - Or deliberately vary order across versions
- **Shorter option lists** when possible (5-7 maximum)
- **Alphabetise** unordered lists when randomisation unavailable

**Analysis Phase:**
- If order not randomised, acknowledge as limitation
- Compare first vs middle vs last option selection rates
- Consider downweighting edge options if bias evident

---

## 5. Question Order Bias

### What It Is
Earlier questions influence responses to later questions by priming certain thoughts or setting expectations.

### Why It Matters
Context created by prior questions changes interpretation and responses.

### How to Recognise

**Red Flags:**
- Scores differ when question order changes
- Dramatically different results in replication with different order
- Logical inconsistencies in response patterns

**Example:**
Asking about specific problems before overall satisfaction → Lowers satisfaction scores
Asking about overall satisfaction first → Higher scores (no priming)

### Mitigation Strategies

**Design Phase:**
- **Place critical questions early** (while attention high and unprimed)
- **General before specific** (overall satisfaction before specific issues)
- **Think about question flow**
  - Avoid "leading" respondents through logic
  - Minimise emotional carryover between questions
- **Separate potentially biasing questions**
  - Don't put morale question immediately after layoff questions
- **Test different orders** in pilot (if critical decision)

**Analysis Phase:**
- Acknowledge if question order may have influenced results
- If replicating survey, keep same order for comparability
- Note order effects as limitation if discovered

---

## 6. Framing Bias

### What It Is
How a question is framed (positive vs negative, gain vs loss) affects responses.

### Why It Matters
Same reality described differently produces different answers.

### How to Recognise

**Red Flags:**
- Positive framing yields significantly higher scores
- Respondents answer differently to equivalent questions
- Results depend heavily on specific wording choices

**Examples:**

**Framing as gain:**
"75% of employees are satisfied"
→ Sounds positive

**Framing as loss:**
"25% of employees are dissatisfied"
→ Sounds concerning

Same data, different conclusions.

### Mitigation Strategies

**Design Phase:**
- **Use neutral framing**
  - Avoid: "Despite challenges, how satisfied are you?"
  - Better: "How satisfied are you?"
- **Balance positive and negative frames** sparingly
  - But don't overdo it (confuses respondents)
- **Test both frames** in pilot if question is critical
- **Avoid emotionally loaded language**
  - Replace: "Our struggling communication efforts"
  - With: "Our communication practices"

**Reporting Phase:**
- Frame findings neutrally
- Present both positive and negative aspects
- Avoid selective framing in reporting

---

## 7. Response Scale Bias

### What It Is
Scale design itself introduces bias through midpoint effects, endpoint labelling, or inconsistent orientation.

### Why It Matters
Poor scale design produces misleading scores and reduces comparability.

### How to Recognise

**Red Flags:**
- Heavy midpoint use (40%+ neutral): check the wording first
- Respondents avoid endpoints
- Inconsistent results with different scale types
- Confusion about scale meaning

**Examples:**

**Poor labelling:**
Scale: 1 (Poor) to 5 (Excellent)
→ Respondents avoid "Poor" (sounds too harsh)

**Better labelling:**
Scale: 1 (Needs Significant Improvement) to 5 (Excellent)

### Mitigation Strategies

**Design Phase:**
- **Label scales clearly at both ends**
- **Keep orientation consistent** throughout survey
  - Always 1 = Low/Negative, 5 = High/Positive
  - Never mix ascending and descending
- **Use appropriate scale types**
  - Agreement for opinions: Strongly Disagree → Strongly Agree
  - Frequency for behaviours: Never → Always
  - Quality for evaluations: Poor → Excellent
- **General surveys only: consider forced choice** (no midpoint) for critical questions; GPS-AI scored diagnostics keep the midpoint and apply the owner's midpoint test
  - Reduces fence-sitting
  - Use sparingly (can frustrate genuinely neutral respondents)
- **Use consistent scale length** (5-point recommended)

**Analysis Phase:**
- Flag questions with excessive midpoint selection
- Investigate if endpoint avoidance occurs
- Report scale type and labels used

---

## 8. Sampling Bias

### What It Is
Sample doesn't represent target population due to systematic inclusion/exclusion.

### Why It Matters
Results don't generalise to full population. Decisions based on unrepresentative data.

### How to Recognise

**Red Flags:**
- Certain groups significantly over/under-represented
- Convenience sample rather than representative sample
- Access barriers exclude portions of population
- Results conflict with known population characteristics

**Example:**
Survey about workplace flexibility sent only to office-based employees
→ Excludes remote workers' perspectives

### Mitigation Strategies

**Design Phase:**
- **Define target population clearly**
  - Who should be included/excluded and why?
- **Use stratified sampling** when appropriate
  - Ensure adequate representation of key segments
  - Minimum 5 responses per segment for analysis
- **Remove access barriers**
  - Multiple language versions
  - Mobile-friendly format
  - Accessible to people with disabilities
- **Consider timing** (avoid excluding shift workers, travelers)

**Deployment Phase:**
- **Multiple distribution channels**
  - Email + Internal portal + Physical locations
- **Proactive outreach** to under-represented groups
- **Monitor response rates by segment** in real-time
  - Send targeted reminders to low-response segments

**Analysis Phase:**
- **Weight responses** if systematic over/under-representation
- **Report sample characteristics** clearly
- **Acknowledge limitations**
  - "Results represent views of [sample description], may not generalise to [excluded groups]"

---

## 9. Demand Characteristics

### What It Is
Respondents try to figure out "desired" answer and provide it, even unconsciously.

### Why It Matters
Responses reflect what respondents think you want to hear, not reality.

### How to Recognise

**Red Flags:**
- Results align suspiciously well with stated organisational priorities
- Scores improve immediately after leadership announcement
- Disconnect between survey scores and actual behaviours
- Pattern of responses that tell "good story"

**Example:**
After leadership announces "innovation priority," innovation scores surge
→ Respondents giving desired answer, not honest assessment

### Mitigation Strategies

**Design Phase:**
- **Avoid telegraphing desired answer**
  - Bad: "Our groundbreaking innovation initiatives..."
  - Better: "Innovation efforts..."
- **Mix question types and topics**
  - Don't group all "positive" questions together
  - Vary focus to obscure intent
- **Use behavioural questions** (harder to fake)
  - Replace: "Do you support innovation?"
  - With: "How many improvement ideas have you submitted in past 6 months?"
- **External administration** when possible
  - Third-party less associated with organisational agenda

**Communication Phase:**
- **Emphasise honesty over positivity** in invitation
  - "We need honest feedback, not optimistic projections"
- **Share examples** of prior surveys that led to real change
  - Shows constructive use of negative feedback
- **Avoid leading framing**
  - Not: "Help us become even better!"
  - Better: "Help us understand current reality"

---

## 10. Recency Bias

### What It Is
Respondents over-weight recent events when answering questions about longer time periods.

### Why It Matters
Survey captures snapshot, not representative trend. Results fluctuate based on recent incidents.

### How to Recognise

**Red Flags:**
- Scores dramatically different from prior surveys without structural change
- Recent major event (positive or negative) likely influencing responses
- Qualitative data references recent specific incidents
- Results inconsistent with longer-term trends

**Example:**
Communication scores spike after recent all-hands meeting
→ Recency bias, not sustained improvement

### Mitigation Strategies

**Design Phase:**
- **Specify timeframes explicitly**
  - Not: "Communication is effective"
  - Better: "Over the past 6 months, communication has been effective"
- **Use concrete anchors**
  - "Since January 2025..."
  - "In the past quarter..."
- **Ask about patterns**, not snapshots
  - Not: "Was the last meeting effective?"
  - Better: "How often are meetings effective?"
- **Reference specific initiatives/periods**
  - "During the Q4 transformation..."

**Analysis Phase:**
- **Context matters**: Note recent events that may influence results
- **Compare to prior surveys**: Look for anomalies
- **Combine with behavioural data**: Does survey align with trends?
- **Weight recent vs historical**: Don't over-index on single survey

---

## 11. Halo Effect

### What It Is
Overall impression influences specific evaluations. Positive view of one attribute affects ratings of others.

### Why It Matters
Creates artificially high correlations. Masks specific problems.

### How to Recognise

**Red Flags:**
- Extremely high correlations between logically distinct constructs
- Respondents rate everything high or everything low (no discrimination)
- Pattern: Strong overall opinion → all specific ratings match it
- Lack of variance within individual responses

**Example:**
Respondent loves manager → Rates everything about manager high (communication, feedback, fairness)
Even though realistically, manager may excel in some areas but not others

### Mitigation Strategies

**Design Phase:**
- **Separate overall from specific evaluations**
  - Ask specific questions first, overall last
  - Avoid "overall satisfaction" before detailed questions
- **Use specific, concrete questions**
  - Not: "My manager is great"
  - Better: "My manager provides timely feedback" + "My manager supports my development"
- **Behavioural indicators** reduce halo effect
  - "How often does your manager..." rather than "How good is your manager at..."
- **Randomise question order** to break halo patterns

**Analysis Phase:**
- Check for suspiciously high correlations (r > 0.9)
- Look for lack of discrimination in individual responses
- If halo effect detected, focus on behavioural questions
- Compare aggregate patterns to individual response patterns

---

## 12. Confirmation Bias (Analyst Bias)

### What It Is
Analysts seek and interpret data to confirm pre-existing beliefs.

### Why It Matters
Biased analysis leads to selective reporting and missed insights.

### How to Recognise

**Red Flags:**
- Analysis highlights only supportive findings
- Contradictory data dismissed or explained away
- Cherry-picking of segments or questions
- Conclusions formed before data analysed
- Uncomfortable findings de-emphasised

### Mitigation Strategies

**Analysis Phase:**
- **Pre-register analysis plan** before seeing data
  - Define key questions and segments in advance
  - Commit to reporting all planned analyses
- **Analyse all questions**, not just "interesting" ones
- **Report contrary findings** prominently
- **Seek disconfirming evidence**
  - Actively look for data that contradicts expectations
- **Peer review** analysis before finalising
  - Independent analyst reviews findings
  - Challenge interpretations

**Reporting Phase:**
- **Present full picture**: positive and negative
- **Be transparent about limitations**
- **Acknowledge surprises**: "We expected X but found Y"
- **Avoid spin**: Let data speak

---

## Comprehensive Bias Prevention Checklist

### Design Phase
- [ ] Anonymity guaranteed and explained
- [ ] Questions use neutral, unambiguous language
- [ ] One concept per question (no double-barrelling)
- [ ] No leading or loaded questions
- [ ] Behavioural indicators used where possible
- [ ] Appropriate scale types selected
- [ ] Scale orientation consistent throughout
- [ ] Critical questions placed early
- [ ] Question order logical and unbiased
- [ ] Survey length appropriate (10-12 minutes max)
- [ ] Multiple question types used
- [ ] Open-ended questions included
- [ ] Target population clearly defined
- [ ] Access barriers removed

### Deployment Phase
- [ ] Credible sponsor sends invitation
- [ ] Purpose clearly stated
- [ ] Value of honest feedback emphasised
- [ ] Time estimate provided
- [ ] No retaliation policy communicated
- [ ] Appropriate timing selected
- [ ] Multiple distribution channels used
- [ ] Reminders sent appropriately (1-2 max)
- [ ] Response rates monitored by segment
- [ ] Mobile experience tested

### Analysis Phase
- [ ] Data cleaned appropriately
- [ ] Response quality assessed
- [ ] Non-response bias investigated
- [ ] Segments compared systematically
- [ ] All planned analyses completed
- [ ] Contradictory findings reported
- [ ] Qualitative data analysed rigorously
- [ ] Limitations acknowledged
- [ ] Confirmatory analysis avoided
- [ ] Peer review conducted

### Reporting Phase
- [ ] Full picture presented (positive and negative)
- [ ] Findings paired with implications
- [ ] Context provided (response rate, sample characteristics)
- [ ] Limitations clearly stated
- [ ] Bias mitigation efforts described
- [ ] Recommendations actionable
- [ ] Data not cherry-picked or spun
- [ ] Honest about uncertainties

---

## Recognising Irredeemable Bias

Sometimes surveys are so biased they should not be used for decision-making.

### Warning Signs of Fatally Biased Surveys:
- Response rate <30% internal (<10% external) with no weighting
- Sampling frame excludes key stakeholders
- Leading questions throughout
- Analysis cherry-picks supportive findings only
- Results dramatically contradict all other data sources
- No mitigation strategies employed for known biases
- Sponsor demands specific conclusions

### What to Do:
- Flag limitations prominently
- Do not make high-stakes decisions based on biased data
- Consider re-fielding with bias mitigation
- Use as exploratory only, not confirmatory
- Supplement with other data sources (interviews, behavioural data)

**No survey is perfectly unbiased.** The goal is to minimise bias enough that findings reliably inform decisions. Be transparent about remaining limitations.
