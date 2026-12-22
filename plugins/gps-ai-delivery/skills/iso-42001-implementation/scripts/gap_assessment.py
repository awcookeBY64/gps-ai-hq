#!/usr/bin/env python3
"""
GPS-AI ISO/IEC 42001 Gap Assessment Tool
=========================================
Interactive CLI assessment tool for Andrew Cooke / GPS-AI.
Conducts a clause-by-clause maturity assessment against ISO/IEC 42001
using a 0-4 maturity scale, with AI System Impact Assessment (ASIA)
specific questions.

Usage:
    python3 gap_assessment.py
    python3 gap_assessment.py --output-dir /path/to/output
    python3 gap_assessment.py --help

Output:
    gap_assessment_results.json  - structured data for use by evidence_checklist_generator.py
    gap_report.md                - formatted gap assessment report
"""

import json
import sys
import os
import argparse
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# Colours for terminal output
# ─────────────────────────────────────────────────────────────────────────────
class Colour:
    NAVY   = "\033[94m"
    TEAL   = "\033[96m"
    AMBER  = "\033[93m"
    RED    = "\033[91m"
    GREEN  = "\033[92m"
    BOLD   = "\033[1m"
    RESET  = "\033[0m"


def c(text, colour):
    return f"{colour}{text}{Colour.RESET}"


# ─────────────────────────────────────────────────────────────────────────────
# Assessment data - clauses and Annex A sample
# ─────────────────────────────────────────────────────────────────────────────
CLAUSES = [
    {
        "id": "4",
        "title": "Context of the Organisation",
        "description": (
            "Have you defined the scope of AI governance, identified affected "
            "stakeholders, and created an inventory of all AI systems in use?"
        ),
        "weight": 1.0,
        "high_priority_gap": False,
        "evidence_hint": "AI system inventory, AIMS scope document, interested parties register",
    },
    {
        "id": "5",
        "title": "Leadership",
        "description": (
            "Has top management approved an AI Policy, established an AI Council "
            "or governance body, and assigned clear accountability for AI systems?"
        ),
        "weight": 1.5,  # Higher weight - governance is critical
        "high_priority_gap": True,
        "evidence_hint": "AI Policy (public), AI Council charter, accountability matrix",
    },
    {
        "id": "6",
        "title": "Planning",
        "description": (
            "Have AI risks been identified and assessed, integrated into the enterprise "
            "risk register, and AI objectives established aligned to business strategy?"
        ),
        "weight": 1.2,
        "high_priority_gap": False,
        "evidence_hint": "AI risk register, risk assessment records, AI objectives document",
    },
    {
        "id": "7",
        "title": "Support",
        "description": (
            "Do staff have defined AI competency requirements, completed awareness training, "
            "and are all AIMS documents controlled with defined review cycles?"
        ),
        "weight": 1.0,
        "high_priority_gap": False,
        "evidence_hint": "Competency framework, training records, document register",
    },
    {
        "id": "8",
        "title": "Operation",
        "description": (
            "Have AI systems been assessed for their impacts on people and society (ASIA), "
            "is there a lifecycle procedure for AI systems, and are third-party AI tools assessed?"
        ),
        "weight": 1.5,  # Higher weight - operational governance is critical
        "high_priority_gap": True,
        "evidence_hint": "ASIA register, lifecycle procedure, third-party AI assessments",
    },
    {
        "id": "9",
        "title": "Performance Evaluation",
        "description": (
            "Are AI governance metrics tracked, is there an internal audit programme "
            "covering AI, and does leadership conduct formal management reviews?"
        ),
        "weight": 1.5,  # Higher weight - evidence of a working system
        "high_priority_gap": True,
        "evidence_hint": "KPI dashboard, internal audit records, management review minutes",
    },
    {
        "id": "10",
        "title": "Improvement",
        "description": (
            "Are governance nonconformities recorded and investigated with root cause "
            "analysis, and is there evidence of continual improvement over time?"
        ),
        "weight": 1.0,
        "high_priority_gap": False,
        "evidence_hint": "Nonconformity log, corrective action records, improvement register",
    },
]

ANNEX_A_SAMPLE = [
    {
        "id": "A.2.1",
        "title": "AI Policy (Public)",
        "description": "Is there a board-approved AI Policy published on your website?",
        "weight": 1.5,
        "high_priority_gap": True,
        "evidence_hint": "Signed AI Policy with publication date and board approval record",
    },
    {
        "id": "A.2.2",
        "title": "Internal AI Use Policy",
        "description": (
            "Is there a staff-facing policy covering approved AI tools, data handling "
            "restrictions, and human oversight requirements?"
        ),
        "weight": 1.3,
        "high_priority_gap": True,
        "evidence_hint": "Internal AI Use Policy, staff acknowledgement records",
    },
    {
        "id": "A.5",
        "title": "AI System Impact Assessment (ASIA)",
        "description": (
            "Has a formal impact assessment been completed for AI systems that "
            "affect or make decisions about people?"
        ),
        "weight": 1.5,
        "high_priority_gap": True,
        "evidence_hint": "Completed ASIA documents per AI system, AI Council approval records",
    },
    {
        "id": "A.7",
        "title": "Data Governance for AI",
        "description": (
            "Is there a documented process for ensuring AI training and operational data "
            "is lawfully acquired, quality-assessed, and bias-checked?"
        ),
        "weight": 1.2,
        "high_priority_gap": False,
        "evidence_hint": "Data provenance register, data quality assessment records, bias assessment records",
    },
    {
        "id": "A.9.2",
        "title": "Human Oversight",
        "description": (
            "Is there a defined policy or procedure specifying which AI decisions require "
            "human review before action is taken?"
        ),
        "weight": 1.3,
        "high_priority_gap": True,
        "evidence_hint": "Human oversight matrix, lifecycle procedure, Internal AI Use Policy",
    },
    {
        "id": "A.10",
        "title": "Third-Party AI Assessment",
        "description": (
            "Have third-party AI systems (including embedded AI in commercial software) "
            "been assessed and documented in the AIMS?"
        ),
        "weight": 1.0,
        "high_priority_gap": False,
        "evidence_hint": "Third-party AI register, supplier assessment records, SoA exclusion rationale",
    },
]

MATURITY_LABELS = {
    0: "None - No awareness or activity",
    1: "Initial - Ad hoc, reactive, undocumented",
    2: "Developing - Partially documented, inconsistently applied",
    3: "Defined - Documented, consistently applied, reviewed",
    4: "Optimising - Measured, reviewed, continuously improved",
}


# ─────────────────────────────────────────────────────────────────────────────
# Helper functions
# ─────────────────────────────────────────────────────────────────────────────
def banner():
    print()
    print(c("═" * 70, Colour.NAVY))
    print(c("  GPS-AI  |  ISO/IEC 42001 Gap Assessment Tool", Colour.BOLD))
    print(c("  Andrew Cooke  |  Growth & Profit Solutions AI", Colour.TEAL))
    print(c("═" * 70, Colour.NAVY))
    print()
    print("This tool conducts a clause-by-clause maturity assessment against")
    print("ISO/IEC 42001:2023. Ratings use a 0-4 scale:")
    print()
    for level, label in MATURITY_LABELS.items():
        print(f"  {c(str(level), Colour.AMBER)} = {label}")
    print()
    print("Answer each question with 0, 1, 2, 3, or 4.")
    print("You can optionally add a brief evidence note after your rating.")
    print()
    print(c("Press ENTER to begin, or Ctrl+C to exit.", Colour.TEAL))
    try:
        input()
    except KeyboardInterrupt:
        print("\nAssessment cancelled.")
        sys.exit(0)


def get_org_details():
    print(c("\n── Organisation Details ──────────────────────────────────────", Colour.NAVY))
    org_name = input("Organisation name: ").strip() or "Organisation"
    assessor  = input("Assessor name:     ").strip() or "GPS-AI Assessor"
    sector    = input("Sector (e.g. Professional Services, Manufacturing, Local Government): ").strip() or "Not specified"
    print()
    return {"org_name": org_name, "assessor": assessor, "sector": sector}


def prompt_rating(item, index, total, section_label):
    print(c(f"\n[{index}/{total}] {section_label}: {item['id']} - {item['title']}", Colour.BOLD))
    print(f"  {item['description']}")
    print(f"  {c('Evidence examples:', Colour.TEAL)} {item['evidence_hint']}")
    print()

    while True:
        try:
            raw = input(f"  Maturity rating (0-4): ").strip()
            if raw == "":
                print(c("  Please enter a rating between 0 and 4.", Colour.RED))
                continue
            rating = int(raw)
            if 0 <= rating <= 4:
                break
            else:
                print(c("  Rating must be 0, 1, 2, 3, or 4.", Colour.RED))
        except ValueError:
            print(c("  Please enter a whole number between 0 and 4.", Colour.RED))
        except KeyboardInterrupt:
            print(c("\n\n  Assessment interrupted. Progress not saved.", Colour.RED))
            sys.exit(1)

    evidence = input("  Brief evidence note (optional - press ENTER to skip): ").strip()
    label = MATURITY_LABELS[rating]

    is_critical = item["high_priority_gap"] and rating <= 1
    if is_critical:
        print(c(f"  ⚠  Critical gap identified - this is a high-priority area rated {rating}.", Colour.RED))
    elif rating == 4:
        print(c(f"  ✓  Optimising - strong practice in this area.", Colour.GREEN))

    return {
        "id": item["id"],
        "title": item["title"],
        "rating": rating,
        "label": label,
        "evidence_note": evidence,
        "weight": item["weight"],
        "high_priority_gap": item["high_priority_gap"],
        "is_critical_gap": is_critical,
    }


def run_section(items, section_label, start_index, total):
    results = []
    for i, item in enumerate(items, start=start_index):
        result = prompt_rating(item, i, total, section_label)
        results.append(result)
    return results


def calculate_scores(clause_results, annex_results):
    all_results = clause_results + annex_results

    # Weighted average score
    total_weighted = sum(r["rating"] * r["weight"] for r in all_results)
    total_weight   = sum(r["weight"] for r in all_results)
    weighted_avg   = round(total_weighted / total_weight, 2) if total_weight > 0 else 0

    # Simple average
    simple_avg = round(sum(r["rating"] for r in all_results) / len(all_results), 2)

    # Critical gaps
    critical_gaps = [r for r in all_results if r.get("is_critical_gap")]

    # Priority ranking (lowest rating first, with weight as tiebreaker)
    priority_order = sorted(all_results, key=lambda r: (r["rating"], -r["weight"]))
    top_5_gaps = [r for r in priority_order if r["rating"] <= 2][:5]

    return {
        "weighted_average": weighted_avg,
        "simple_average": simple_avg,
        "critical_gaps": critical_gaps,
        "top_5_gaps": top_5_gaps,
    }


def maturity_band(score):
    if score < 1.0:
        return ("None", Colour.RED)
    elif score < 2.0:
        return ("Initial", Colour.RED)
    elif score < 3.0:
        return ("Developing", Colour.AMBER)
    elif score < 3.5:
        return ("Defined", Colour.GREEN)
    else:
        return ("Optimising", Colour.TEAL)


def print_summary(org_details, scores, clause_results, annex_results):
    band, colour = maturity_band(scores["weighted_average"])
    print()
    print(c("═" * 70, Colour.NAVY))
    print(c("  ASSESSMENT COMPLETE - Summary", Colour.BOLD))
    print(c("═" * 70, Colour.NAVY))
    print(f"\n  Organisation: {org_details['org_name']}")
    print(f"  Sector:       {org_details['sector']}")
    print(f"  Assessor:     {org_details['assessor']}")
    print(f"  Date:         {datetime.now().strftime('%d %B %Y')}")
    print()
    print(f"  Overall Maturity:  {c(str(scores['weighted_average']) + ' / 4.0', colour)}")
    print(f"  Maturity Band:     {c(band, colour)}")
    print()

    if scores["critical_gaps"]:
        print(c(f"  ⚠  CRITICAL GAPS ({len(scores['critical_gaps'])} identified):", Colour.RED))
        for gap in scores["critical_gaps"]:
            print(f"     • {gap['id']} - {gap['title']} (rated {gap['rating']})")
        print()

    if scores["top_5_gaps"]:
        print(c("  TOP PRIORITY GAPS:", Colour.AMBER))
        for i, gap in enumerate(scores["top_5_gaps"], 1):
            print(f"     {i}. {gap['id']} - {gap['title']} (rated {gap['rating']} - {gap['label'].split(' - ')[0]})")
    print()
    print(c("  Full report saved to: gap_report.md", Colour.TEAL))
    print(c("  Structured data saved to: gap_assessment_results.json", Colour.TEAL))
    print()


def save_json(org_details, scores, clause_results, annex_results, output_dir):
    data = {
        "assessment_date": datetime.now().isoformat(),
        "org_name": org_details["org_name"],
        "sector": org_details["sector"],
        "assessor": org_details["assessor"],
        "scores": scores,
        "clause_results": clause_results,
        "annex_a_results": annex_results,
    }
    path = os.path.join(output_dir, "gap_assessment_results.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path


def save_report(org_details, scores, clause_results, annex_results, output_dir):
    band, _ = maturity_band(scores["weighted_average"])
    lines = []
    lines.append(f"# ISO/IEC 42001 Gap Assessment Report")
    lines.append(f"\n**Organisation:** {org_details['org_name']}")
    lines.append(f"**Sector:** {org_details['sector']}")
    lines.append(f"**Assessor:** {org_details['assessor']}")
    lines.append(f"**Date:** {datetime.now().strftime('%d %B %Y')}")
    lines.append(f"\n---\n")

    lines.append(f"## Overall Maturity\n")
    lines.append(f"| Metric | Score |")
    lines.append(f"|--------|-------|")
    lines.append(f"| Weighted Maturity Score | {scores['weighted_average']} / 4.0 |")
    lines.append(f"| Maturity Band | {band} |")
    lines.append(f"| Simple Average | {scores['simple_average']} / 4.0 |")
    lines.append(f"\n---\n")

    if scores["critical_gaps"]:
        lines.append(f"## ⚠ Critical Gaps\n")
        lines.append("The following areas are rated 0 or 1 in high-priority clauses. "
                     "These require immediate attention and should be addressed before "
                     "any certification pathway is considered.\n")
        for gap in scores["critical_gaps"]:
            lines.append(f"- **{gap['id']} - {gap['title']}** (Rating: {gap['rating']} - {gap['label']})")
            if gap.get("evidence_note"):
                lines.append(f"  - Evidence note: {gap['evidence_note']}")
        lines.append(f"\n---\n")

    lines.append(f"## Clause-by-Clause Results\n")
    lines.append("| Clause | Title | Rating | Label |")
    lines.append("|--------|-------|--------|-------|")
    for r in clause_results:
        label_short = r["label"].split(" - ")[0]
        lines.append(f"| {r['id']} | {r['title']} | {r['rating']} | {label_short} |")

    lines.append(f"\n## Annex A Sample Results\n")
    lines.append("| Control | Title | Rating | Label |")
    lines.append("|---------|-------|--------|-------|")
    for r in annex_results:
        label_short = r["label"].split(" - ")[0]
        lines.append(f"| {r['id']} | {r['title']} | {r['rating']} | {label_short} |")

    lines.append(f"\n---\n")
    lines.append(f"## Top Priority Gaps\n")
    if scores["top_5_gaps"]:
        for i, gap in enumerate(scores["top_5_gaps"], 1):
            lines.append(f"### {i}. {gap['id']} - {gap['title']}")
            lines.append(f"**Rating:** {gap['rating']} - {gap['label']}")
            if gap.get("evidence_note"):
                lines.append(f"**Evidence note:** {gap['evidence_note']}")
            lines.append(f"**Why it matters:** Address this gap to progress governance maturity.")
            lines.append("")
    else:
        lines.append("No significant gaps identified - maturity is strong across assessed areas.")

    lines.append(f"\n---\n")
    lines.append(f"## Recommended Next Steps\n")
    lines.append("1. **Prioritise critical gaps** - address any clause rated 0 or 1 first")
    lines.append("2. **Run Mode 2 (Implementation Roadmap)** - generate a phased plan aligned to ALIGN→PROVE→SCALE")
    lines.append("3. **Use evidence_checklist_generator.py** - produce a prioritised audit evidence checklist from these results")
    lines.append("4. **Brief the AI Council** - present gap findings at the next governance meeting")
    lines.append(f"\n---")
    lines.append(f"\n*Report generated by GPS-AI ISO/IEC 42001 Gap Assessment Tool | {datetime.now().strftime('%d %B %Y')}*")

    path = os.path.join(output_dir, "gap_report.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path


# ─────────────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(
        description="GPS-AI ISO/IEC 42001 Gap Assessment Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 gap_assessment.py\n"
            "  python3 gap_assessment.py --output-dir /path/to/outputs\n"
        ),
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Directory to save output files (default: current directory)",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    # Validate output directory
    if not os.path.exists(args.output_dir):
        try:
            os.makedirs(args.output_dir, exist_ok=True)
        except OSError as e:
            print(c(f"Error: Cannot create output directory: {e}", Colour.RED))
            sys.exit(1)

    banner()
    org_details = get_org_details()

    total = len(CLAUSES) + len(ANNEX_A_SAMPLE)

    print(c("\n── Part 1 of 2: ISO/IEC 42001 Clauses (4-10) ─────────────────", Colour.NAVY))
    clause_results = run_section(CLAUSES, "Clause", 1, total)

    print(c("\n── Part 2 of 2: Annex A Sample Controls ──────────────────────", Colour.NAVY))
    annex_results = run_section(ANNEX_A_SAMPLE, "Annex A", len(CLAUSES) + 1, total)

    scores = calculate_scores(clause_results, annex_results)
    print_summary(org_details, scores, clause_results, annex_results)

    json_path   = save_json(org_details, scores, clause_results, annex_results, args.output_dir)
    report_path = save_report(org_details, scores, clause_results, annex_results, args.output_dir)

    print(c("Files saved:", Colour.TEAL))
    print(f"  {json_path}")
    print(f"  {report_path}")
    print()
    print("Run evidence_checklist_generator.py with the JSON file to generate")
    print("a prioritised audit evidence checklist.")
    print()


if __name__ == "__main__":
    main()
