# File naming and folder structure

Contents: Naming pattern - Folder structure - Where this lives relative to
the programme's other structure documents - Writing to the device.

Match these exactly. A role stream's files sit alongside seven or eight
siblings from other roles in the same programme, and a naming
inconsistency is the fastest way to make a folder look unmaintained even
when the content inside is solid.

## Naming pattern

All existing role stream filenames start `GPSAI_Exec{ProgrammeShort}_` -
for the Executive AI Implementation Programme (EAII) this is
`GPSAI_ExecAI_`. Existing role stream files keep this older pattern;
`module-asset-naming-linter` owns the current programme prefix list
(`EAII-`, `BAIG-` for the Board AI Governance Development Programme,
`ACGP-` for the AI & Cyber Governance Programme) and does not flag these
files unless Andrew asks to rename them. When editing or re-issuing a
stream, keep the name its sibling files already use. If you're building
for a different programme (see `references/05-content-schema.md`'s
`programme` field), derive the prefix from that programme's own existing
files and the linter's list, and confirm it with Andrew; do not invent
one.

| Artefact | Filename pattern | Worked example (CAIO/CDO) |
|---|---|---|
| Stream Production Package | `GPSAI_Exec{Prog}_{ROLECODE}_StreamProductionPackage_v1_0.docx` | `GPSAI_ExecAI_CAIO_StreamProductionPackage_v1_0.docx` |
| Lesson + Knowledge Check (one per module) | `GPSAI_Exec{Prog}_{MODULECODE}_Lesson_and_KnowledgeCheck_v1_0.docx` | `GPSAI_ExecAI_CAIO1_Lesson_and_KnowledgeCheck_v1_0.docx` |
| Tool doc (one per module) | `GPSAI_Exec{Prog}_{MODULECODE}_{ToolNamePascalCase}_v1_0.docx` | `GPSAI_ExecAI_CAIO1_DataGovernanceStewardshipCharter_v1_0.docx` |
| Executive Briefing (role-level, built by default) | `GPSAI_Exec{Prog}_{ROLECODE}_ExecutiveBriefing_v1_0.docx` | `GPSAI_ExecAI_CAIO_ExecutiveBriefing_v1_0.docx` |

A complete role stream is 8 files: 1 Stream Production Package + 3 Lesson
docs + 3 Tool docs + 1 Executive Briefing. Build and deliver all eight by
default - the Briefing is not a separate request Andrew has to make each
time (see SKILL.md Step 3 and Step 5).

Notes on the pattern:
- `ROLECODE` has no hyphen and no module number (`CAIO`, not `CAIO-CDO` or
  `CAIO/CDO`) - Windows-safe, and matches how sibling role folders are
  already named.
- `MODULECODE` also drops the hyphen from the module code used everywhere
  else in the content (`CAIO-1` in scripts and specs becomes `CAIO1` in
  filenames) - check the sibling package you found in Step 1 to confirm
  this holds for the programme you're extending; it was true for every
  Executive AI Implementation Programme stream checked so far (COO, CTO,
  CAIO).
- The tool filename is the tool's full name in PascalCase with all spaces
  and punctuation stripped, not an abbreviation you invent - "AI Data
  Governance and Stewardship Charter" becomes
  `DataGovernanceStewardshipCharter`, dropping the redundant "AI" prefix
  the same way every existing tool filename does (check: COO's tool files
  don't repeat "AI" either).
- Version suffix is always `v1_0` for a first build. If you are revising
  an existing shipped file rather than building fresh, bump the version
  and say so explicitly to Andrew before overwriting anything: his
  standing rule is to confirm before writing, overwriting or deleting any
  file on his computer. The build scripts write `v1_0` filenames and a
  v1.0 header code, so for a re-issue tell him that and agree how the new
  version is named before saving; never rename existing files
  automatically.

## Folder structure

Every existing role stream lives under a `ROLES` folder as a sibling to
every other role, not nested inside a shared "modules" folder. The
Executive AI Implementation Programme's structure (confirmed by directly
listing the folder - do this in Step 1 rather than assuming names) is:

```
Executive Course/
└── Workstreams/
    └── Workstream 2/
        └── ROLES/
            ├── CEO/
            ├── CFO/
            ├── CHRO/
            ├── CISO/
            ├── CMO/
            ├── COO/
            ├── CTO/
            ├── GC (General Counsel)/
            ├── CAIO-CDO/          <- combined role: hyphenated folder name
            ├── CRO/               <- single-title role: plain folder name
            └── Video Creation Folders/
```

Each role folder holds all 8 of that role's files flat, e.g.:
```
CRO/
├── GPSAI_ExecAI_CRO_StreamProductionPackage_v1_0.docx
├── GPSAI_ExecAI_CRO1_Lesson_and_KnowledgeCheck_v1_0.docx
├── GPSAI_ExecAI_CRO1_EnterpriseAIRiskTaxonomyRegister_v1_0.docx
├── GPSAI_ExecAI_CRO2_Lesson_and_KnowledgeCheck_v1_0.docx
├── GPSAI_ExecAI_CRO2_AIIncidentClassificationEscalationPlaybook_v1_0.docx
├── GPSAI_ExecAI_CRO3_Lesson_and_KnowledgeCheck_v1_0.docx
├── GPSAI_ExecAI_CRO3_BoardAIRiskCommitteeReportingPack_v1_0.docx
└── GPSAI_ExecAI_CRO_ExecutiveBriefing_v1_0.docx
```

The role folder name itself is plain (`CRO`, `CMO`, `COO`) for a
single-title role, or hyphenated for a role that combines two titles
(`CAIO-CDO`) - not every sibling actually hyphenates a dual title (`CTO`
and `CISO` are plain despite covering CTO/CDO and CISO/CIO scope
respectively), and `GC` carries a parenthetical, `GC (General Counsel)`,
rather than an abbreviation alone. There is no single reliable rule here -
always confirm the exact sibling folder naming by listing the `ROLES`
folder directly in Step 1 rather than inferring a pattern from a subset of
siblings.

Do not create a per-module subfolder (`CAIO-1/`, `CAIO-2/`) - every
sibling role stream keeps all of its modules' files flat in the single
role folder, distinguished by filename only.

## Where this lives relative to the programme's other structure documents

The `ROLES` folder sits under the programme's working directory alongside
(not inside) the `Course Structure & Planning` folder that holds the
Complete Module Map and Course Outline referenced in
`references/01-discovery-and-mece.md`. If the programme you're extending
uses different top-level folder names, match what's actually there -
this layout is confirmed for the Executive AI Implementation Programme
specifically, not asserted as universal.

## Writing to the device

If a desktop is connected and the `ROLES` parent folder is already
reachable (it usually will be, since Step 1's discovery needed it too),
ask before writing - per Andrew's standing rule, confirm before any file
is created or overwritten on his computer. A role stream landing all
at once is 7-8 new files; say so plainly in the confirmation ("this will
add 8 new files to the CRO folder, none of which exist yet - shall I save
them?") rather than a generic "want me to save these?" so the scale is
clear before he approves.
