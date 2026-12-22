# AI Agent Viability Criteria

Use this rubric to rate each decomposed task as **High**, **Medium**, or **Low**
AI suitability before prioritisation.

---

## HIGH Suitability - Include in scoring

All of the following are true:
- Task has a clear, repeatable input and a defined expected output
- AI can produce the output without requiring live human judgment for the core function
- Errors are recoverable and low-stakes (the user can review and correct)
- No sensitive personal data, regulated advice, or high-liability decisions are involved
- The task is performed frequently enough to justify building and maintaining an agent

**Examples**:
- Drafting a response to a customer enquiry using a set tone and policy
- Summarising a document or meeting notes into a structured format
- Answering FAQs from a defined knowledge base
- Generating a first draft of a standard report or template
- Classifying or routing incoming requests by type

---

## MEDIUM Suitability - Include with caveats noted

One or more of the following apply:
- Output requires human review before acting on it
- Task involves moderate interpretation or judgment within defined parameters
- Some edge cases may require escalation to a human
- Data involved requires care but not exclusion (e.g. internal business data, non-sensitive personal info)
- Occasional errors are tolerable and easy to catch

**Examples**:
- Preparing a briefing document from mixed-quality source material
- Drafting a proposal or recommendation for human sign-off
- Answering questions where the answer may occasionally be ambiguous
- Extracting structured data from unstructured inputs (with validation step)

**Caveat to add in output**: "Recommend human review before action."

---

## LOW Suitability - Exclude from scoring; flag with reason

One or more of the following apply:
- Task requires nuanced human judgment that cannot be codified
- Output has high-stakes consequences if wrong (legal, financial, medical, safety)
- Task involves sensitive personal data without a clear governance framework
- Real-time, live system integration is required and not yet in scope
- Regulatory or compliance framework prohibits AI decision-making on this task
- The task is performed so rarely that build cost exceeds reuse value

**Examples**:
- Making a final hiring or termination decision
- Providing regulated financial, legal, or medical advice
- Processing sensitive health or biometric data without consent/governance
- Real-time physical system control
- One-off, highly bespoke judgement calls

**Output note**: List these tasks in the "Excluded Tasks" section of the internal
brief with the reason. Never silently remove them.

---

## Quick Check - 5 Screening Questions

Ask these for any task you're uncertain about:

1. Can the inputs and expected outputs be clearly described? *(No = Low)*
2. If the agent makes an error, what is the consequence? *(High stakes = Low)*
3. Does this require access to live data or systems not yet connected? *(Yes = Low or defer)*
4. Would a policy or regulator prohibit AI making this decision autonomously? *(Yes = Low)*
5. Is this task performed frequently enough to justify building it? *(No = Low)*
