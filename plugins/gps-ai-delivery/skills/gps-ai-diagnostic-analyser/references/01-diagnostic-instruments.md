# Diagnostic Instruments, Bands and Stages

Read this for every analysis: it names the instruments, holds the one band and stage table, and maps each instrument's own dimensions to GPS-AI's five.

## Contents
1. The one band and stage table
2. Converting other scales
3. The five dimensions and each instrument's mapping
4. AI Readiness diagnostic (Mindshop, 2-6)
5. AI Readiness diagnostic from a spreadsheet or another GPS-AI tool (1-5 or 0-100)
6. AI Governance Readiness diagnostic
7. AI Strategy Leadership diagnostic
8. Registering a new instrument

The analyser handles three client-engagement diagnostics only: AI Readiness (usually on the Mindshop platform), AI Governance Readiness and AI Strategy Leadership. Results from website or series lead magnets use the Aligning / Proving / Scaling scale; they stay in Mailchimp and never come here.

## 1. The one band and stage table

Every client diagnostic is read on a 1-5 scale with five bands, and each band sets the ALIGN, PROVE or SCALE stage. Read the band from the score as shown to one decimal place (taken from the two-decimal score), with halves rounding up, so there are no gaps: 2.05 shows as 2.1 (Emerging) and 3.75 as 3.8 (Ready).

| Score (1-5, one decimal) | Band | Stage | What it means |
|---|---|---|---|
| 1.0 to 2.0 | Not Ready | ALIGN | Foundational work before any AI investment |
| 2.1 to 3.0 | Emerging | ALIGN | Isolated pockets of readiness; no coherent foundation |
| 3.1 to 3.7 | Developing | ALIGN | Readiness building; structure and governance are the priority |
| 3.8 to 4.4 | Ready | PROVE | Strong foundation; a contained, measured pilot is appropriate |
| 4.5 to 5.0 | Leading | SCALE | Expand proven use cases and embed AI in the operating rhythm |

The band sets the starting stage. Two checks can hold a client back a stage (never move them forward):
- **ALIGN to PROVE blockers** (1-5 equivalent, read to one decimal like the bands, strictly below): Governance and Risk under 3.0; Workforce Capability under 3.0; Change Readiness under 3.0; Data Readiness under 2.5. Any one keeps the client in ALIGN and is named in the report.
- **PROVE to SCALE blockers:** no documented pilot outcome; no AI council or oversight body; Workforce Capability under 3.0.

Aligning, Proving and Scaling belong to the lead magnet apps only. Do not use them in client diagnostic reports.

## 2. Converting other scales

| Input | Convert to 1-5 | Note in the report |
|---|---|---|
| Mindshop 2-6 | score minus 1 | Show the Mindshop score; use the 1-5 figure for the band |
| `ai-transformation-consulting`'s readiness tool output | Use its `score_1_to_5` values (its 1-3 answers are already mapped to 1-5); older output without them: 6 x percentage / 100 - 1 | Say the scores were converted; the tool's own band is provisional and this table sets the final band |
| Any other 0-100 or percentage score | 1 + (score x 4 / 100) | Say the scores were converted |
| Any other scale | Ask Andrew how it was scored before converting | |

Mindshop equivalents of the band table: Not Ready 2.0 to 3.0; Emerging 3.1 to 4.0; Developing 4.1 to 4.7; Ready 4.8 to 5.4; Leading 5.5 to 6.0.

## 3. The five dimensions and each instrument's mapping

GPS-AI's five dimensions are Strategic Clarity, Data Readiness, Workforce Capability, Governance and Risk, and Change Readiness. Use these names in every output. Where an instrument measures something else, show its own label once with the GPS-AI dimension beside it.

| GPS-AI dimension | Mindshop AI Readiness | AI Governance Readiness | AI Strategy Leadership |
|---|---|---|---|
| Strategic Clarity | Strategy and Direction | (not measured) | C1 Strategic Vision and Clarity |
| Data Readiness | Data and Technology | (driver Data Governance is governance) | C6 Operational and Data Readiness |
| Workforce Capability | Capability and Skills | (not measured) | C3 AI Literacy and Judgement; C7 Learning, Experimentation and Adaptation |
| Governance and Risk | Risk, Ethics, Governance | All nine drivers | C4 Governance and Risk Management |
| Change Readiness | (not measured) | (driver Change Management is governance) | C2 Change Leadership; C5 Culture and Psychological Safety |
| No equivalent | Use Case Maturity and Value | | Parts A and B |

When a dimension is not measured, say so; do not estimate it.

## 4. AI Readiness diagnostic (Mindshop, 2-6)

**Full title:** GPS AI [Year] AI Readiness Diagnostic Report. **Questions:** 15 scored (3 per dimension) and 4 qualitative.

| Constant | Value |
|---|---|
| Answers | Strongly Disagree 2, Disagree 3, Neutral 4, Agree 5, Strongly Agree 6 |
| Dimension score | Mean of its 3 questions |
| Overall | Mean of the five dimension scores |

**Use Case Maturity and Value** replaces Change Readiness on this instrument. It measures AI execution maturity: a low score means no active AI programmes, whatever the stated intent.

### Question-to-dimension mapping (locked)

Mindshop does not ask questions in dimension order. Lock this table during extraction and check every Q-reference against it before writing.

| Questions | Dimension |
|---|---|
| Q1, Q2, Q3 | Strategy and Direction |
| Q4, Q5, Q6 | Capability and Skills |
| Q7, Q8, Q9 | Risk, Ethics, Governance |
| Q10, Q11, Q12 | Data and Technology |
| Q13, Q14, Q15 | Use Case Maturity and Value |
| Q16 to Q19 | Qualitative (not scored) |

### Qualitative questions: two framings

Use the FFWA framing in Andrew's brief and the client translation in the client report.

| Q | Prompt | FFWA (brief) | Client report |
|---|---|---|---|
| Q16 | One example of current AI use | Reality check: actual against stated maturity | Current AI use |
| Q17 | Biggest obstacle to adoption | Frustration: the main entry point | Your primary concern |
| Q18 | Where AI has the most untapped potential | Want and Aspiration | The opportunity you see |
| Q19 | Questions or concerns about AI | Fear: name it explicitly | Your open question |

Apply both framings before reading any dimension score; the written answers are often more telling than the numbers.

### Clinical override triggers

| Pattern | Override |
|---|---|
| Q1 Strongly Agree (strategy clear) and Q3 Strongly Disagree (AI value not prioritised) | Strategy and Direction overstates readiness; read it as Emerging at most |
| Q16 describes informal or accidental use only, and Use Case score 3.5 or above | Use Case score is likely overstated; read it one band lower |
| Q18 names specific, ambitious opportunities and the overall is Not Ready | Name the aspiration-foundation gap; it is the consulting entry point |

## 5. AI Readiness diagnostic from a spreadsheet or another GPS-AI tool

Columns for the five GPS-AI dimensions on a 1-5 scale, one row per respondent; or the raw output of `ai-transformation-consulting`'s readiness tool (0-100 per dimension; convert as in section 2). There are no question-level answers, so Q-references are not used; the locked mapping is the column-to-dimension table instead.

## 6. AI Governance Readiness diagnostic

Nine drivers, 3 questions each (27 questions), 1-5 scale, aligned to ISO/IEC 42001 domains: Leadership Commitment, Policy and Compliance, Risk Management, Data Governance, Transparency, Human Oversight, Ethics and Fairness, Change Management, Monitoring and Improvement.

Each driver gets a RAG rating (one decimal, halves up): Red 1.0 to 2.4 (critical gap, immediate action); Amber 2.5 to 3.4 (structured programme needed); Green 3.5 to 5.0 (capable; maintain and improve). The overall score takes its band and stage from section 1. All nine drivers sit under Governance and Risk, so the stage blocker is the overall governance score below 3.0. Results feed `iso-42001-implementation` Mode 1.

## 7. AI Strategy Leadership diagnostic

For executive teams and boards. Four parts:
- **Part A:** five levels of AI strategy adoption (15 questions, 3 per level).
- **Part B:** strategic orientation (9 questions): B1 Substitution, B2 Augmentation, B3 Intent Clarity.
- **Part C:** leadership capabilities (21 questions, 7 factors, C1 to C7; see the mapping in section 3).
- **Part D:** 7 open questions, mapped to FFWA.

Overall band and stage come from section 1. Orientation gap: (B2 minus B1) x 12 / 5. Readings: -5 or below substitution-dominant; above -5 to -1 substitution-leaning; above -1 to 3 balanced; above 3 to 8 augmentation-leaning; above 8 augmentation-dominant.

**Part C combination alerts** (high is 3.5 or above, low is 3.0 or below):

| Factors | Alert |
|---|---|
| High C1, low C2 | Vision without execution |
| High C3, low C5 | Capability without culture |
| High C6, low C4 | Data without oversight |
| Low C5 | A ceiling on innovation whatever the score |
| Low C7 | Cannot improve whatever the starting point |

## 8. Registering a new instrument

Do not analyse an instrument that is not in this file; stop and register it first. Copy this block, give it the next section number and fill every field:

```
## [N]. [Instrument title as it appears on the report cover]
Platform and scale:
Questions: [N] scored ([N] per dimension) and [N] qualitative
Date registered:
Dimension mapping to the five GPS-AI dimensions (or "no equivalent"):
Question-to-dimension table (locked):
Bands: "use section 1" or the conversion needed
Qualitative questions: FFWA framing and client translation
Clinical override triggers (at least one):
Notes:
```

Before first use: every dimension mapped, the question table locked, the qualitative questions given both framings, and the entry checked against at least one real respondent's report.
