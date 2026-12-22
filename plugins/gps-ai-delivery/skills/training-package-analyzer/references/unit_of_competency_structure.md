# Unit of competency structure

Read this when extracting unit fields, or returning structured unit data to another skill. The fields are the same whether the unit comes from training.gov.au or from an accredited course document. Checked 10 October 2026.

## Contents
1. The fields in order
2. Field by field: what to extract
3. Accredited course units (HLA layout)
4. Structured output format
5. Extraction problems and what to do

## 1. The fields in order

Training package units (Application, Elements and Performance Criteria template):

1. Unit code and title
2. Application
3. Prerequisite unit
4. Competency field and unit sector (where given)
5. Elements and performance criteria
6. Foundation skills
7. Unit mapping information
8. Assessment requirements: performance evidence, knowledge evidence, assessment conditions
9. Release information (release number, release date) and status

Some newer training package units use the alternative template, Application of Skills and Knowledge, with knowledge, skills and application in place of elements and performance criteria (Training Package Organising Framework, effective 1 July 2025). If a unit uses that template, report its own headings. Do not force it into elements and performance criteria.

## 2. Field by field: what to extract

**Unit code and title.** Copy exactly. Do not decode a level from a unit code: units are not aligned to AQF levels, and code formats vary by package (see training_package_structure.md).

**Application.** Extract the full text as one block. It says what the unit covers, who it applies to, and whether any licensing applies.

**Prerequisite unit.** Extract the code(s) and any either/or wording, or "Nil".

**Elements and performance criteria.** Keep the exact numbering (1, 1.1, 1.2, 2, 2.1) and the exact wording, including any spelling or grammar slips. Units typically have 2 to 5 elements, each with 2 to 8 criteria; more or fewer is not an error.

**Foundation skills.** Extract each skill label and its context exactly as written, or the unit's statement that they are explicit in the performance criteria. See foundation_skills_framework.md for which framework each label comes from. Do not add ACSF levels unless Andrew asks, and label any you add as indicative.

**Unit mapping information.** Extract what it supersedes and whether the mapping says equivalent or not equivalent. This matters for credit transfer and RPL.

**Performance evidence.** One entry per item. Keep quantities and frequency exactly ("on at least four occasions", "at least two ethical concerns"), because assessment tools must meet them. Keep any "In the course of the above" sub-list with its parent.

**Knowledge evidence.** One entry per item, with nested sub-items kept under their parent.

**Assessment conditions.** Extract:
- where skills must be demonstrated (workplace, simulated environment, or both);
- what must be accessible (documents, equipment, platforms, people);
- any specified scenarios or interactions;
- the assessor requirement, worded as the unit gives it.

Many units still say assessors must meet the requirements of "the Standards for RTOs" or "Standards for RTOs 2015/AQTF". Copy that wording as it stands, then add one note: the current trainer and assessor rules are the 2025 Standards for RTOs and the Credential Policy (TAC WA Registration Standards 2025 for TAC-registered RTOs), owned by rto-compliance-checker.

**Release information and status.** Release number, release date and status, read that day. For an accredited course unit, record the course document's version and date instead.

## 3. Accredited course units (HLA layout)

HLA units in the 52933WA Curriculum Guide (`references/courses/52933WA-curriculum-guide.md`) use this order:

| Field | Notes |
|---|---|
| UNIT CODE, UNIT TITLE | The UNIT TITLE field sometimes differs from the unit heading in capitals or wording; report both if asked |
| APPLICATION, PREREQUISITE UNIT, COMPETENCY FIELD, UNIT SECTOR | |
| ELEMENTS / PERFORMANCE CRITERIA | |
| FOUNDATION SKILLS | Two-column table |
| RANGE OF CONDITIONS | Not a field in current training package units; keep it as written |
| UNIT MAPPING INFORMATION | New HLA units say they do not map to any existing unit |
| TITLE | "Assessment requirements for <code>" |
| PERFORMANCE EVIDENCE, KNOWLEDGE EVIDENCE, ASSESSMENT CONDITIONS | |

Imported units in the same guide (BSBLDR413, BSBPEF403, BSBTWK410/401, CHCDIV001, ICTICT214) follow the same layout, but their text should match the training package release. If a later skill depends on the exact wording of an imported unit, check that release on training.gov.au (or ask Andrew to attach the unit file), and report any difference.

## 4. Structured output format

Use this only when another skill asks for structured data. The default is a plain-English table in chat.

```json
{
  "unit_code": "HLA302",
  "unit_title": "Support ethical thinking in the age of automation",
  "source": "references/courses/52933WA-curriculum-guide.md (Version 1.0 Draft, copied 10 October 2026)",
  "status": "Part of accredited course 52933WA",
  "release": null,
  "application": "<full text>",
  "prerequisite": "Nil",
  "elements": [
    {"number": "1", "title": "Identify ethical concerns in workplace automation",
     "performance_criteria": [{"number": "1.1", "text": "Recognise common ethical risks in the use of data, AI, or automation"}]}
  ],
  "foundation_skills": [{"skill": "Reading", "context": "Interpreting policies, AI use guidelines, and ethical codes"}],
  "range_of_conditions": ["<items, accredited course units only>"],
  "unit_mapping": "<text>",
  "performance_evidence": ["<item>"],
  "knowledge_evidence": ["<item, with any sub-items nested>"],
  "assessment_conditions": {"context": "<text>", "access_to": ["<item>"], "assessor_requirement": "<text as written>"}
}
```

For a training package unit, `source` is the training.gov.au page or attached file, `status` is the status read that day, and `release` is the release number and date.

## 5. Extraction problems and what to do

| Problem | What to do |
|---|---|
| training.gov.au page renders empty | Ask Andrew to download and attach the unit file. Do not fill from memory |
| Older unit with different headings | Find the content by its wording ("evidence of the ability to", "knowledge of") and say which heading the unit used |
| Nested lists | Keep the hierarchy |
| Inconsistent wording inside the source | Copy it as written and report the inconsistency separately |
| Unit spans several pages in a file | Read every page before reporting; check that element numbering is continuous |
| Field missing | Report "not stated in the source". Do not infer it |

Before returning, check: code and title match the source; every element has its criteria; numbering is continuous; the assessment requirements are present; the source and version are stated.
