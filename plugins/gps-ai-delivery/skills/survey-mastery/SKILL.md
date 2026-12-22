---
name: survey-mastery
description: "Designs, deploys and analyses surveys and questionnaires that lead to decisions: question wording, scales, bias checks, Google Forms set-up, piloting, response analysis and reporting. Use when Andrew asks for survey design, a questionnaire, a staff pulse or readiness survey, a client or customer survey (including the 80/20 client audit), course knowledge checks, converting a survey to Google Forms, or analysing survey responses or a Forms export. For GPS-AI scored diagnostics it helps with wording only, under the owner rules. Not for building a diagnostic app or lead-generation tool (netlify-diagnostic-app-builder), reading a client's diagnostic results (gps-ai-diagnostic-analyser), or interviews, usability tests and product research (design-skills:ux-research, design:user-research)."
---

# Survey Mastery

Good surveys do not collect data; they enable decisions. This skill turns a decision into a short, clear instrument, gets it live (Google Forms by default) and turns the responses into findings a leader can act on.

Deliver what was asked at the intended scope. If a better approach exists, say so in a line, then carry on as asked. Ask Andrew for missing context one question at a time. Andrew is not technical: report in plain English, and give hands-on steps (building a form, exporting responses) one at a time, saying what to click and what he should see.

## Pick the route first

| Request | Route |
|---|---|
| A GPS-AI scored diagnostic (lead magnet, readiness or maturity score with bands) | "GPS-AI scored diagnostics" below; the build goes to `netlify-diagnostic-app-builder` |
| A client's own internal survey (staff pulse, readiness, feedback, needs) | Workflow below; Google Forms |
| Course knowledge checks or a course quiz | "Course knowledge checks" below |
| Client or customer survey for the 80/20 client audit | "Client survey for the 80/20 audit" below |
| Analysing responses already collected | "Analysis" below |
| A client's completed GPS-AI engagement diagnostic | `gps-ai-diagnostic-analyser` |
| Interviews, usability tests, product or UX research | `design-skills:ux-research` or `design:user-research` |

Callers: `ai-transformation-consulting` sends a client's own internal survey to be turned into Google Forms (its scored diagnostics go to `netlify-diagnostic-app-builder`); `hormozi-growth-system` sends the 80/20 client audit survey; `course-production-engine` and `course-audit-analyser` send knowledge checks; `iso-42001-implementation` may send gap-assessment wording.

## GPS-AI scored diagnostics (owner rules win)

For any scored GPS-AI diagnostic, the owner rules override this skill's general advice. Read them before drafting:
- `netlify-diagnostic-app-builder` SKILL.md, Step 2 (question rules and the midpoint test);
- `gps-ai-lead-magnet-builder` `references/09-diagnostic-tools.md`, Section C (question design) and Section D (band system and scoring).

Where this skill's general advice differs, do not apply it to a scored diagnostic:
- **Yes/No items:** not used; every item is a gradated statement.
- **Midpoints:** keep the midpoint and apply the owner's midpoint test, rather than forced choice or treating the midpoint as a dumping ground.
- **Reverse-coded or negatively keyed items:** not used; every item is a positive statement where a higher score always means better practice.
- **Scale labels:** the GPS-AI anchors Not at all, Rarely, Sometimes, Mostly, Fully (as used in the owner's midpoint test), not this skill's general label sets.
- **Bands:** Aligning, Proving, Scaling from the owner's table, not the thresholds in this skill's templates or analysis notes.
- **Length:** five questions per dimension, in 1, 3 or 5 dimensions, not 20 to 35 questions.
- **Content:** concept-specific statements written for this diagnostic, not items lifted from `references/question-bank.md`.

What this skill still adds: a sharp construct definition, wording that one person reads one way, and a pilot with a few real leaders. Andrew approves the questions and bands before any build (the owner's gate). Builds go to `netlify-diagnostic-app-builder`; lead magnet framing and the Word version go to `gps-ai-lead-magnet-builder`.

## Workflow for a new survey

1. **Decision context.** Ask what decision the survey informs, who acts on it and what could change. If nobody can answer, say the survey should not go ahead yet.
2. **Constructs.** For each decision, name the thing to measure (readiness, confidence, alignment) and the behaviours or perceptions that show it. Keep causes, symptoms and outcomes apart.
3. **Questions.** One idea per question; neutral, plain English; no leading, loaded or double-barrelled wording. Test each: could a reasonable person read it differently? Start from `references/question-bank.md` and adapt to the context.
4. **Response formats.** See "Scales and formats" below.
5. **Structure.** Critical questions first; related questions grouped; demographics last unless used for routing; open-ended questions at most one or two per section. Aim for 10 to 12 minutes (about 20 to 35 questions) as an upper limit, shorter for a pulse. Respondent-facing sections in odd numbers (3, 5 or 7) where practical.
6. **Bias check.** Run `references/bias-checklist.md` (design phase). The usual three: social desirability (state anonymity and why honesty matters), acquiescence (prefer behavioural frequency items) and non-response (safe to take part, one or two reminders).
7. **Draft for approval.** Send the instrument as a Docs document: introduction (purpose, time, anonymity, how results are used), questions with response options and branching, closing message, and the analysis plan. Andrew approves before anything goes live.
8. **Build in Google Forms.** See "Platform" below.
9. **Pilot.** Five to ten representative people; ask "What felt unclear or repetitive?"; time it; check the export.
10. **Deploy.** A credible sponsor sends it, stating purpose, time and data handling; one or two reminders.
11. **Analyse and report.** See "Analysis" below.
12. **Close the loop.** Share findings with participants quickly: what we heard, what we will do, what we cannot change and why.

For multi-language surveys: translate concepts, not words; back-translate; test with native speakers. For branching: route by role or prior answer, keep to about three paths, document the logic and test every path.

## Scales and formats

- **Scales:** 5-point, both ends labelled, the same orientation throughout (1 low, 5 high). Agreement (Strongly disagree to Strongly agree), frequency (Never to Always), confidence, impact; full label sets in `references/14-domains.md` Domain 4.
- **Midpoint:** keep a true midpoint for general surveys. If many answers sit there, check the wording before considering a forced choice.
- **Other formats:** multiple choice for categories, checkboxes for "select all", dropdown for long lists, ranking for top two or three, Yes/No only for genuine facts (never in scored diagnostics), 0 to 10 for a recommend (NPS) question.
- **Reliability:** for an instrument that must stand up to scrutiny, use three to five items per construct and check internal consistency (Cronbach's alpha) once there is enough data. Reverse-coded items are optional in general surveys, sparingly, and never in GPS-AI scored diagnostics.

## Platform

Google Forms is the default. Use another platform only when Andrew or a client names one, for example Microsoft Forms for a Microsoft 365 client who asks for it (guide in `references/platform-guides.md`); others such as Typeform, SurveyMonkey or Qualtrics exist, but this skill keeps no guide for them.

The connected Google tools cover Docs, Sheets, Slides and Drive, not Forms, so give Andrew a build-ready specification and walk him through it one step at a time (`references/platform-guides.md`, Google Forms). Turn off email collection for anonymous surveys, show a progress bar, test every branch, and link the responses to a Google Sheet.

## Analysis

**Run the script** when there is a CSV of responses (a Google Forms export, or the linked Sheet downloaded as CSV):

```bash
python3 -I scripts/analyze_survey.py responses.csv --out-dir analysis \
  --segment-by "Role" --low-score 2.5 --json
```

- **Input:** one row per respondent, one column per question, text answers as Forms exports them (UTF-8, or a CSV saved from Excel). Known labels (GPS-AI anchors, agreement, frequency, satisfaction, likelihood, "Not at all / Slightly / Moderately / Very / Extremely ...") become 1 to 5, and a 7-point agreement scale 1 to 7; unknown or two-sided labels ("Very poor" / "Very good") stay as categories and are noted in `columns.csv`.
- **Options:** `--segment-by` compares groups (groups under `--min-group`, default 5, are hidden to protect anonymity); `--low-score` flags low items and is off unless given, so set it per survey from the agreed plan (for a scored diagnostic, report bands from the owner's table instead); `--comment-cols`, `--scale-cols`, `--ignore-cols` and `--nps-col` correct any column the script sorts wrongly. Email-address columns are left out.
- **Output:** CSV tables in the out folder (`columns`, `scale_summary`, `distributions`, `nps`, `numbers`, `segments`, `comments`, with filler such as "No" or "N/A" marked), optional `analysis.json`, and `summary.txt`, a short plain-text summary that is also printed. Check `columns.csv` first: each column's detected type.
- Needs pandas 2.0 or later, nothing else.

**Deliver** a Sheets artifact by default, built from the CSV tables, unless Andrew names a file format; a short findings note in a Docs document if he wants a write-up. Read every comment before naming themes; the script does not code them.

**Interpret** with `references/analysis-methods.md`: look past averages to spread and distribution, compare segments that matter for the decision, treat high spread as disagreement worth exploring, and use comments to explain the numbers. For NPS: % promoters (9 to 10) minus % detractors (0 to 6); passives (7 to 8) count in the total only.

**Report** for decision-makers: three to five findings, each paired with its implication, framed as tensions rather than verdicts, with a few selected quotes and the limitations stated. Cover the substance without filler sections or repeated summaries. Run `gps-ai-brand-qa` before anything goes to a client.

## Course knowledge checks

The house standard is `course-production-engine` `references/knowledge-check-standard.md`; read it and follow it, as it wins over this skill. In short: three scenario-based checks per teaching module, each testing a different facet, three or four options (A to D) with one defensible answer and plausible distractors, and a rationale that teaches. This skill supplies the wording discipline (one idea per item, no giveaway options). VET assessment follows the VET blueprint's mapped-assessment rules, with `assessment-mapping-specialist`.

## Client survey for the 80/20 audit

For `hormozi-growth-system` Mode AVATAR: the areas and rules come from that skill (demographics, business stats including LTV, aspirations, buying trigger and process; survey once there are 10 or more clients). Shape it for respondents as three sections: about you and your business; what you wanted when you started; how you chose us. Ask for ranges rather than exact revenue, take LTV and churn from Andrew's own records where he has them, and tell clients if answers are linked to their account (it cannot then be anonymous). With few respondents, read every answer rather than leaning on averages, then hand the results back to the audit's Sort step.

## References and assets

| File | Read when |
|---|---|
| `references/14-domains.md` | Planning a substantial survey; recommended scale labels (Domain 4) |
| `references/question-bank.md` | Drafting general survey questions; not for scored diagnostics |
| `references/bias-checklist.md` | Every draft (design phase) and every analysis (analysis phase) |
| `references/platform-guides.md` | Building in Google Forms, or Microsoft Forms when named |
| `references/analysis-methods.md` | Interpreting results, segment comparisons, NPS, reporting |
| `assets/engagement-pulse-template.md` | A short recurring staff pulse |
| `assets/readiness-assessment-template.md` | Readiness for a named change or initiative (not a scored diagnostic) |
| `scripts/analyze_survey.py` | Any CSV of responses |

## Done means

The instrument maps every question to a decision, Andrew has approved it, the form is tested end to end, and findings are delivered (Sheets artifact, plus a Docs note if wanted) with a plan for closing the loop.

## Skill record
- Version: 2.0 (12 October 2026)
- Optimised for: Sonnet 5.5 (default)
- Reviewed with: skill-optimiser v1.1 (Batch 18)
- Full history: Notion > Skills Register > survey-mastery
- Recent changes (last 3):
  - 2.0 (12 Oct 2026): GPS-AI scored diagnostics section (owner rules win); Google Forms and Sheets defaults; analysis script rewritten for Forms text exports and documented; NPS fix; knowledge checks and 80/20 client survey sections; references and templates aligned, British English
  - 1.0 (8 Jan 2026): original version
