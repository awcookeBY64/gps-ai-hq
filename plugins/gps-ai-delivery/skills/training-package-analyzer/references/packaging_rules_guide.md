# Packaging rules guide

Read this when checking a proposed unit selection against a qualification's or course's packaging rules. Results are "for RTO sign-off", never "compliant".

## Contents
1. What packaging rules say
2. Elective patterns
3. Import rules
4. Prerequisites and other special rules
5. Checklist
6. Common traps
7. Report format
8. Accredited course example: 52933WA

## 1. What packaging rules say

Packaging rules set how many units make up the qualification and which ones:

```
Total number of units = 18
12 core units plus
6 elective units
```

- **Core units:** compulsory for every learner. They cannot be swapped.
- **Elective units:** chosen from a list, groups or allowed imports, to suit the job role.
- Training package qualifications also state the foundation skills, and sometimes entry or licensing requirements.

The rules on training.gov.au (or in the accredited course document) are the only source. Read them each time. Companion Volumes explain complex rules.

## 2. Elective patterns

**Simple list:** "6 elective units from the list provided".

**Grouped:**
```
6 elective units consisting of:
  - at least 4 from Group A
  - up to 2 from Group B
```

**Specialisation pathways:** a choice between groups for a named specialisation, for example "6 from Group A (Pathway 1) or 6 from Group B (Pathway 2), plus 3 from either group". If the learner is to receive a specialisation, record the chosen pathway.

## 3. Import rules

Typical forms:
- "up to 2 units from any currently endorsed training package or accredited course";
- "units must be at the same or higher AQF level" (qualification level, since units are not levelled);
- "imported units must be relevant to the work outcome".

Flag every imported unit and the rule that allows it. Imported units must be current, and any prerequisites they have also count.

## 4. Prerequisites and other special rules

- **Prerequisites:** shown on the unit itself. If an elective has a prerequisite, the prerequisite must also be in the selection, or already held by the learner. Check prerequisites for imported units too.
- **Minimums and maximums:** "at least 3 units must relate to the industry sector"; "no more than 2 imported".
- **Prohibited combinations:** pairs of units that cannot both be chosen. Read the qualification's own wording.
- **Co-requisites:** rarely stated in current packages. Report only if the source states one.

## 5. Checklist

For each item, report met, not met or unclear, with the reason:

1. Total unit count matches.
2. All core units included.
3. Elective count matches.
4. Group minimums and maximums met.
5. Imported units allowed, within limits, and flagged.
6. All units current (Step 3 in SKILL.md), with the release recorded.
7. Prerequisites included or already held.
8. No prohibited combinations.
9. Any specialisation pathway rule met.
10. Electives fit the work outcome (a judgement for the RTO: note it, do not decide it).

## 6. Common traps

| Trap | What to do |
|---|---|
| "At least 4" read as "exactly 4" | Selecting 5 meets an "at least 4" rule |
| An imported unit is not flagged | Name the rule that permits it |
| A prerequisite is missed | Add it, or choose another elective |
| A superseded unit in an old plan | Name the replacement and note whether it is equivalent |
| The rules text conflicts with the unit list in the same document | Report both and ask Andrew; do not choose one (52933WA has examples, see section 8) |

## 7. Report format

```
Packaging rules check for RTO sign-off
Qualification or course: <code and title> (source and version, date read)

| Rule | Requirement | Proposed selection | Result |
|---|---|---|---|
| Total units | 12 | 12 | Met |
| Core | 7 listed | 7 included | Met |
| Electives | 5, up to 4 imported | 3 HLA + 2 imported | Met |
| Imports | BSBLDR413, CHCDIV001 | current on <date> | Met |
| Prerequisites | none stated | - | Met |

Points for the RTO to confirm: <list>
```

Use words in the Result column (Met, Not met, Unclear), not tick or cross symbols. A training and assessment strategy (TAS) is common practice for recording the selection. rto-compliance-checker owns what an RTO must document.

## 8. Accredited course example: 52933WA

From `references/courses/52933WA-curriculum-guide.md` (Version 1.0 Draft):
- 12 units: 7 core (HLA301-HLA305, HLA313, HLA314) and 5 electives from HLA306-HLA312 and the imported units, with up to 4 imported.
- Imported units listed: BSBLDR413, BSBPEF403, BSBTWK401 (shown as BSBTWK410 elsewhere in the guide), CHCDIV001, ICTICT214.
- The guide's heading says "Core Units (5 required)", but both the rules text and the list under it show 7 core units. Report this as a typo in the heading, and ask Andrew to confirm against the TAC-accredited version.
