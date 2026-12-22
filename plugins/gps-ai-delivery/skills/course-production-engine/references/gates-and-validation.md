# Reference: Gates and validation

Gates control progression. Validation controls quality. Together they enforce the rule: standards
before content, architecture before modules, pilot before scale, and nothing non-compliant or
substandard moves forward.

Contents:
- A. The gate mechanism
- B. Soft quality gates
- C. Hard regulatory STOP gates
- D. The five-pass review (passes 1 to 4)
- E. Pass 5: programmatic validation
- F. The validated bar

---

## A. The gate mechanism

Each blueprint declares its gates. The engine records gate state in the Dossier (`gates`) and checks
the relevant gates before allowing a stage or item to proceed.
- Soft gate: warns and requires a clear pass before proceeding.
- Hard gate: blocks all downstream work absolutely until passed. A hard gate that is pending or
  failed stops production.

The engine checks gates at the start of every session (read protocol) and before producing any item.

---

## B. Soft quality gates (all blueprints)

- Stage 2 standards gate: terminology, module template, knowledge-check standard, and brand and
  document templates are locked before any module content is produced.
- Per-artefact validation gate: an artefact reaches validated status only after the five-pass review
  passes (sections D, E, F).
- Pilot gate: one full module is produced and validated end to end before the cluster is scaled.

---

## C. Hard regulatory STOP gates (VET blueprint)

Content cannot be built until all of these pass:
1. The course document or training package, and the units in scope, are analysed.
2. Volume of learning is calculated and its justification is ready for RTO sign-off (volume-of-learning-calculator). For an accredited course, the hours come from the course document.
3. Assessment mapping is complete against performance criteria, performance evidence, knowledge
   evidence and assessment conditions.
4. Applicable legislation and regulatory requirements are identified and addressed.

These block all downstream production. Do not proceed past a hard gate that has not passed, whatever
the deadline pressure.

---

## D. The five-pass review (passes 1 to 4)

Run on every artefact. Capture the specific improvement made at each pass in the item notes or a
review log; do not record a pass as done without naming what it changed or confirmed. Passes 1 to 4
are manual review; pass 5 (section E) is the scripted check, numbered into the same sequence rather
than run as a separate, unlisted step.

1. Source fidelity: every claim traces to the domain pack source material. No invented criteria, no
   fabricated statistics or attributions.
2. Domain and audience precision: correct regulatory or subject anchors; correct distinctions for
   the audience (for example oversight versus implementation, board versus management, or - for a
   multi-pathway course - correct pathway differentiation at every point the blueprint calls for it);
   correct module sequencing and cross-references.
3. House style: the brand pack applied; language and house style met (for example British English,
   hyphens not em-dashes, no bold for emphasis); contact and CTA conventions correct.
4. Fresh-eyes MECE: nothing missing, nothing overlapping, nothing redundant; the artefact set for
   the module is mutually exclusive and collectively complete.

---

## E. Pass 5: programmatic validation

Run `scripts/validate_artefact.py` for the deterministic checks the blueprint defines. Typical checks:
- Brand colours present and correct per the brand pack; no off-brand colours.
- Footer and contact block correct; no bare contact links.
- No em-dashes or en-dashes anywhere.
- Required structural elements present (per the blueprint, for example the companion tool's seven
  sections, the tracker row's full column set, three knowledge checks each with a rationale).
- Format-specific cues present (for example script pause markers and slide cues).
- Script or session duration within the blueprint's stated range (for example a video module's word
  count against its target minutes) - an artefact outside its own stated range is a pass 5 failure,
  not a stylistic note.
- Frontmatter validity for any skill or structured file (YAML parses, description within limits,
  required fields present).

The script reads the brand pack and the blueprint checklist, so the same script serves every operator
and course type.

---

## F. The validated bar

An item's status may become validated only when all five validation flags in the Dossier are true:
the four manual review passes and pass 5, programmatic validation. Only a validated item may be shown
to the operator or marked complete. This is the single, consistent quality bar across every blueprint.

*(Revised 25 August 2026: this file previously described a "four-pass review" in section D with
programmatic validation as an unnumbered section E, even though the Dossier's validation flags
[production-dossier.md] were already five. Section D and E headings, and every "four-pass" reference,
are renumbered here to match what the flags already tracked - no criteria were added or removed.)*
