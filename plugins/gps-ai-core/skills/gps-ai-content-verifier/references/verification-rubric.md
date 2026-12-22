# Verification Rubric

Reference file for `gps-ai-content-verifier`. Read it at Step 2, when classifying claims, and keep it open through Step 3. Shared standards are pointed to, not copied: framework names live in gps-ai-brand-qa, framework wording in ai-transformation-consulting, contact details in gps-ai-contact-and-cta-standards, RTO Standards clauses in rto-compliance-checker, and the age rule in citation-currency-checker.

## Contents

1. Claim types
2. Source quality tiers
3. Australian sources
4. Dated claims
5. GPS-AI consistency checks
6. Contact and brand details

---

## 1. Claim types

### Statistical
Numbers, percentages, survey results, adoption rates, financial figures, market sizes.
- Find the original source, not an article quoting it. Note the publication date and edition.
- Distinguish global from Australian figures, and survey samples (for example "large enterprises") from the whole population.
- Mark it as a dated claim for Step 3c; citation-currency-checker judges whether it is too old.
- Typical GPS-AI examples: AI adoption rates (McKinsey, Gartner, Deloitte, AICD surveys), Australian business statistics (ABS, Jobs and Skills Australia, Regional Development Australia, CSIRO), ROI and productivity claims from AI studies, VET enrolment and workforce data.

### Causal
X causes Y; X leads to Z.
- Look for research that establishes the causal link, not just a correlation.
- If the evidence is only correlational, suggest "is associated with" or "may contribute to".

### Definitional
What something is, how it works, what a term means.
- Check authoritative sources: standards bodies, regulators, academic definitions, vendor documentation.
- For AI terms: ISO/IEC 42001, the NIST AI Risk Management Framework, the EU AI Act, IEEE and the model provider's own documentation.

### Predictive
What will happen: forecasts and trends.
- Identify who made the forecast and how credible they are.
- MOSTLY TRUE if the direction is supported but the exact figure is contested.
- Recommend attributing every prediction to its source ("Gartner forecasts...") rather than stating it as fact.

### Attributional
Who said, published or researched something.
- Confirm the quote or finding exists in the named source, in that form.
- Watch for misattribution, a paraphrase presented as a quote, and a finding credited to the outlet that reported it rather than the body that produced it.

### Regulatory or legislative
What a law requires, what a standard mandates, what a regulator enforces.
- Check the primary source: the Act, the standard or the regulator's own guidance. A secondary summary is not enough for a compliance-critical claim.
- Every regulatory claim is also a dated claim (Step 3c).
- Whether a law applies to a unit, lesson or document belongs to legislative-compliance-checker.

### Proprietary (GPS-AI IP)
Claims about GPS-AI's own frameworks, products, methods and concepts. See SKILL.md Step 3a for where the names come from.
- No external verification. Check instead:
  1. Name and count: correct form and number of elements (gps-ai-brand-qa content checklist, Section B, checks B1 to B3).
  2. Wording: matches the master version in ai-transformation-consulting `references/gps-ai-frameworks.md`.
  3. Consistency: does not contradict another GPS-AI position (section 5).
  4. Attribution: GPS-AI or Andrew Cooke is named as the source where the content needs it.

---

## 2. Source quality tiers

### Tier 1 - Primary and authoritative
- Original research (peer-reviewed journals, published studies)
- Australian Government sources (ABS, ATO, ASQA, DEWR, Jobs and Skills Australia, Parliament, legislation registers)
- International standards bodies (ISO, IEEE, NIST, OECD)
- Regulators (ASIC, APRA, OAIC, Fair Work Commission, the WA Training Accreditation Council)
- GPS-AI's own skill references, for proprietary claims only

### Tier 2 - High-quality secondary
- Major research and advisory firms (McKinsey, Deloitte, PwC, KPMG, Gartner, IDC)
- Established professional bodies (AICD, CA ANZ, CPA Australia, AITD)
- Media with editorial standards (AFR, The Australian, ABC)
- University research centres (ANU, UNSW, UWA, Curtin; WA first)
- AI organisations' own research publications (Anthropic, OpenAI, Google DeepMind)

### Tier 3 - Acceptable with caution
- Industry trade publications
- Vendor white papers (note the likely bias)
- Well-established blogs by recognised experts
- Conference proceedings

### Tier 4 - Use sparingly and flag
- General news without specialist reporters
- LinkedIn articles, Andrew's own included (they state a position; they do not verify a fact)
- Undated web pages
- Content with no clear author

### Tier 5 - Not verification
- Wikipedia as the source (it can point to one)
- Social media posts
- Anonymous sources
- AI-generated summaries, including search-engine AI answers
- Content farms and SEO-driven pages

---

## 3. Australian sources

### Primary sources by domain

| Domain | Primary source |
|---|---|
| VET and RTOs | Standards for RTOs 2025: clauses via rto-compliance-checker `references/standards-2025.md`; ASQA; the WA Training Accreditation Council for WA-registered RTOs; training.gov.au; the AQF |
| AI governance | ISO/IEC 42001:2023; Australian Government AI policy and guidance (Department of Industry, Science and Resources and its National AI Centre); check the issuing body and currency live |
| Tax and financial services | ATO, ASIC, APRA |
| Directors and governance | AICD, Corporations Act 2001 |
| Workplace | Fair Work Act 2009, Fair Work Commission |
| Workforce and skills | DEWR, Jobs and Skills Australia |
| Privacy | Privacy Act 1988, OAIC guidance |
| WA | legislation.wa.gov.au and the relevant WA department or regulator (WA departments have been renamed and merged, so confirm the current name live); Regional Development Australia |

### AI adoption in Australia
Sources to check: National AI Centre reports; Deloitte AI Institute Australia; Tech Council of Australia; AICD AI governance surveys; the Australian Institute for Machine Learning; DEWR and Jobs and Skills Australia workforce reports.

Claims to watch:
- "X% of Australian businesses use AI": the source, sample and date decide whether it stands.
- AI and job displacement claims presented as Australian when the study is overseas.
- Statements about Australia's AI regulation (principles-based or mandatory): the position has been moving, so it is a dated claim for citation-currency-checker.
- Australian Public Service AI policy positions.

### VET and RTO sector
- The Standards for RTOs 2025 replaced the 2015 Standards; a claim that cites the 2015 Standards as current is wrong. Take clause numbers from rto-compliance-checker `references/standards-2025.md`, not from memory.
- ASQA is the national regulator; WA-only RTOs are regulated by the Training Accreditation Council.
- training.gov.au is the authority for units and qualifications; the AQF governs qualification levels.
- Volume of learning is an AQF concept: check figures against the AQF for the qualification level.

### Regional WA
South West Development Commission; Regional Development Australia South West; Bunbury Geographe economic statistics; WA Department of Training and Workforce Development; Chamber of Commerce and Industry WA.

---

## 4. Dated claims

citation-currency-checker owns GPS-AI's one rule for how old is too old, and the check against the live source. The verifier sets no age limit of its own. Hand it every dated claim (SKILL.md Step 3c) and fold its status into the rating using the table there.

---

## 5. GPS-AI consistency checks

Names and element counts come from gps-ai-brand-qa content checklist Section B; exact wording from ai-transformation-consulting `references/gps-ai-frameworks.md`. On top of those, check:

### Method
- ALIGN to PROVE to SCALE is presented in that order.
- FFWA runs Frustrations, Fears, Wants, Aspirations: negative to positive, never reversed.
- "AI is 20% technology, 80% psychology" is not inverted or altered.
- The 5-Point Human Check uses the master version in the frameworks file (section 1E). An older five-item version (accuracy, confidentiality, bias, compliance, fit for purpose) is a wrong version: flag it.

### Terms
- Beneficial and Detrimental Offloading are used the right way round.
- Hollow Pipeline means capability erosion ("AI fills the output gap but empties the skills"), not a sales pipeline problem.
- Workslop Problem means AI-assisted output that looks finished but is low quality.

---

## 6. Contact and brand details

If the content includes Andrew's contact details, bio, credentials or a booking link, check them against `gps-ai-contact-and-cta-standards` (Sections 1 and 2). Do not keep a copy here, because copies drift. Brand, voice and banned words are checked by gps-ai-brand-qa, not this skill.
