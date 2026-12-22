#!/usr/bin/env python3
"""
GPS-AI ISO/IEC 42001 Evidence Checklist Generator
===================================================
Takes gap_assessment_results.json as input and generates a prioritised
audit evidence checklist focused on the lowest-maturity areas first.

Includes specific sections for:
  - Statement of Applicability (SoA) readiness
  - AI System Impact Assessment (ASIA) evidence

Usage:
    python3 evidence_checklist_generator.py gap_assessment_results.json
    python3 evidence_checklist_generator.py gap_assessment_results.json --output-dir /path/to/outputs
    python3 evidence_checklist_generator.py --help

Output:
    audit_evidence_checklist.md - prioritised evidence checklist
"""

import json
import sys
import os
import argparse
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# Evidence catalogue - maps clause/control IDs to specific evidence items
# ─────────────────────────────────────────────────────────────────────────────
CLAUSE_EVIDENCE = {
    "4": [
        {
            "evidence": "AI system inventory",
            "description": "Documented register of all AI systems in scope, including system name, purpose, owner, data inputs, output type, risk tier, and deployment date.",
            "example": "Spreadsheet or database with one row per AI system; includes commercial SaaS tools with embedded AI features.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AI System Owner / Operations Lead",
        },
        {
            "evidence": "AIMS scope statement",
            "description": "Formally approved document defining which AI systems, processes, and organisational units are within the AIMS boundary.",
            "example": "One to two page scope statement signed by CEO/MD; includes rationale for any exclusions.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AI Council Chair",
        },
        {
            "evidence": "Interested parties register",
            "description": "Register of stakeholders who have relevant interests in the AIMS: staff, clients, regulators, communities affected by AI, supply chain.",
            "example": "Table listing: stakeholder group, relevant interest, communication requirement, review date.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "AI Council",
        },
    ],
    "5": [
        {
            "evidence": "AI Policy (public-facing)",
            "description": "Board-approved policy statement published on the organisation website. Covers commitment to responsible AI, principles, governance body, and contact for enquiries.",
            "example": "One-page policy document with signature, date, version number; confirmed published on website with URL and date.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "Critical", 3: "High"},
            "responsible": "CEO/MD (approved); AI Council (maintained)",
        },
        {
            "evidence": "AI Council charter",
            "description": "Charter defining the AI Council's purpose, membership, authority, meeting cadence, and decision-making process.",
            "example": "Formal charter document; includes terms of reference, meeting schedule, and quorum requirements.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AI Council Chair / CEO",
        },
        {
            "evidence": "AI accountability matrix",
            "description": "Document assigning ownership of each AI system to a named business leader (not IT by default).",
            "example": "Table: AI system → business owner → technical contact → governance status.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AI Council",
        },
        {
            "evidence": "Management review minutes (AI items)",
            "description": "Records of AI Council or leadership meetings demonstrating active governance engagement with AI topics.",
            "example": "Meeting minutes showing AI agenda items, decisions made, and actions assigned.",
            "priority_at_rating": {0: "Critical", 1: "High", 2: "High", 3: "Medium"},
            "responsible": "AI Council Secretary / Chair",
        },
    ],
    "6": [
        {
            "evidence": "AI risk register",
            "description": "Register of identified AI risks integrated into the enterprise risk management system.",
            "example": "Risk register with AI risk categories: technical, operational, compliance, societal, reputational. Each risk rated for likelihood and consequence.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "Risk Owner / AI Council",
        },
        {
            "evidence": "AI risk assessment methodology",
            "description": "Documented process for how AI risks are identified, analysed, and evaluated.",
            "example": "Reference to ISO 31000 framework; AI-specific risk dimensions added to existing methodology.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "Risk Manager / AI Council",
        },
        {
            "evidence": "AI objectives",
            "description": "Documented AI objectives aligned to business strategy; business outcome-focused, not technology activity-focused.",
            "example": "Three to five AI objectives with measurable success criteria, owners, and review dates. Approved by AI Council.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "AI Council",
        },
    ],
    "7": [
        {
            "evidence": "AI competency framework",
            "description": "Defined AI governance competency requirements by role: all staff (literacy), AI system operators (process), AI Council members (governance).",
            "example": "Competency matrix: role × required competency × assessment method × current status.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "People and Culture / AI Council",
        },
        {
            "evidence": "AI awareness training records",
            "description": "Records demonstrating that all staff have completed appropriate AI governance awareness training.",
            "example": "LMS completion records or sign-off sheets; training date, content covered, staff name.",
            "priority_at_rating": {0: "High", 1: "High", 2: "High", 3: "Medium"},
            "responsible": "People and Culture / Training Manager",
        },
        {
            "evidence": "AIMS document register",
            "description": "Master list of all AIMS documents with version numbers, approval dates, review dates, and current status.",
            "example": "Document register spreadsheet; all policies, procedures, and records listed with control information.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "AIMS Administrator / Quality Manager",
        },
    ],
    "8": [
        {
            "evidence": "AI System Impact Assessment (ASIA) register",
            "description": "Completed ASIA for each material AI system in scope, addressing impacts on individuals, groups, society, and the organisation.",
            "example": "One ASIA document per AI system; includes: stakeholder impact analysis, severity/likelihood ratings, treatment decisions, AI Council approval.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "Critical", 3: "High"},
            "responsible": "AI System Owner (facilitated by GPS-AI)",
        },
        {
            "evidence": "AI system lifecycle procedure",
            "description": "Documented procedure covering all lifecycle stages: design/procurement gate, development, pre-deployment gate, operation, decommissioning.",
            "example": "Procedure document with stage gates and checklists; evidence of completed checklists for each deployed AI system.",
            "priority_at_rating": {0: "High", 1: "High", 2: "High", 3: "Medium"},
            "responsible": "AI System Owner / Operations",
        },
        {
            "evidence": "Third-party AI system assessments",
            "description": "Assessment records for AI features embedded in commercial software or provided by third-party vendors.",
            "example": "Supplier AI assessment questionnaire (completed); or SoA exclusion rationale with documented review decision.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "Procurement / IT / AI Council",
        },
        {
            "evidence": "Change control records for AI systems",
            "description": "Records of material changes to AI systems, including impact re-assessment where required.",
            "example": "Change request records; updated ASIAs for changed systems; AI Council notification records.",
            "priority_at_rating": {0: "Medium", 1: "Medium", 2: "Medium", 3: "Low"},
            "responsible": "AI System Owner / IT",
        },
    ],
    "9": [
        {
            "evidence": "AIMS KPI dashboard or report",
            "description": "Regular reporting of AI governance performance metrics to the AI Council.",
            "example": "Dashboard showing: ASIA completion rate, training completion, incident count and resolution time, audit findings status.",
            "priority_at_rating": {0: "Critical", 1: "High", 2: "High", 3: "Medium"},
            "responsible": "AI Council / AIMS Administrator",
        },
        {
            "evidence": "Internal audit programme",
            "description": "Documented annual internal audit schedule covering the AIMS scope.",
            "example": "Audit calendar with planned dates, scope per audit, assigned auditor, status.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AIMS Administrator / Quality Manager",
        },
        {
            "evidence": "Internal audit reports",
            "description": "Reports from completed internal audits of the AIMS, including findings, nonconformities, and positive observations.",
            "example": "Audit report per completed audit; signed by auditor and auditee; findings linked to corrective actions.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "Internal Auditor",
        },
        {
            "evidence": "Management review minutes",
            "description": "Minutes of AI Council management reviews demonstrating coverage of all required Clause 9.3 inputs and outputs.",
            "example": "Structured minutes covering: status of previous actions, AI objectives progress, audit findings, risk status, improvement opportunities, resource needs.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "Critical", 3: "High"},
            "responsible": "AI Council Chair / Secretary",
        },
    ],
    "10": [
        {
            "evidence": "Nonconformity and corrective action register",
            "description": "Log of identified AIMS nonconformities with root cause analysis and corrective action records.",
            "example": "NCR register: nonconformity description, root cause, corrective action, owner, due date, verification of effectiveness.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "AIMS Administrator / Quality Manager",
        },
        {
            "evidence": "Improvement register",
            "description": "Record of identified improvement opportunities for the AIMS, with prioritisation and implementation status.",
            "example": "Improvement log: opportunity, source (audit, review, incident), priority, status, owner.",
            "priority_at_rating": {0: "Medium", 1: "Medium", 2: "Medium", 3: "Low"},
            "responsible": "AI Council",
        },
    ],
    "A.2.1": [
        {
            "evidence": "Signed AI Policy with approval record",
            "description": "AI Policy document with signature of CEO/MD; board approval minute or resolution.",
            "example": "Policy PDF with signature, date, version. Meeting minute confirming board approval.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "Critical", 3: "High"},
            "responsible": "CEO/MD / Board",
        },
        {
            "evidence": "Website publication record",
            "description": "Evidence that the AI Policy is publicly accessible on the organisation website.",
            "example": "URL of AI Policy page; screenshot with date showing policy is live.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "Communications / Marketing",
        },
    ],
    "A.2.2": [
        {
            "evidence": "Internal AI Use Policy",
            "description": "Staff-facing policy covering approved tools, data handling restrictions, disclosure requirements, and human oversight obligations.",
            "example": "Policy document with version control; staff acknowledgement records; induction training reference.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AI Council / People and Culture",
        },
    ],
    "A.5": [
        {
            "evidence": "Completed ASIA documents",
            "description": "One ASIA per material AI system in scope; covering individual, group, societal, and organisational impacts.",
            "example": "ASIA template completed per system; stakeholder impact analysis; severity/likelihood matrix; AI Council sign-off.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "Critical", 3: "High"},
            "responsible": "AI System Owner (GPS-AI facilitated)",
        },
        {
            "evidence": "ASIA review records",
            "description": "Evidence that ASIAs have been reviewed at defined intervals or when triggered by system changes.",
            "example": "ASIA review log with date, trigger, changes made, and re-approval record.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "AI System Owner / AI Council",
        },
    ],
    "A.7": [
        {
            "evidence": "Data provenance register",
            "description": "Register documenting the source, type, acquisition basis, and quality status of data used in each AI system.",
            "example": "Register with one entry per data source per AI system; linked to Privacy Act compliance records.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "Data Governance / AI System Owner",
        },
        {
            "evidence": "Bias assessment records",
            "description": "Records of bias assessment conducted on training data and operational outputs for AI systems affecting people.",
            "example": "Bias assessment report per AI system; demographic analysis; treatment actions taken.",
            "priority_at_rating": {0: "High", 1: "High", 2: "High", 3: "Medium"},
            "responsible": "AI System Owner / Data Analyst",
        },
    ],
    "A.9.2": [
        {
            "evidence": "Human oversight matrix",
            "description": "Document specifying for each AI system: what the AI decides autonomously vs. what requires human review before action.",
            "example": "Matrix: AI system × decision type × oversight requirement × reviewer role.",
            "priority_at_rating": {0: "Critical", 1: "Critical", 2: "High", 3: "Medium"},
            "responsible": "AI System Owner / AI Council",
        },
    ],
    "A.10": [
        {
            "evidence": "Third-party AI supplier assessments",
            "description": "Completed assessments of AI features provided by third-party vendors or embedded in commercial software.",
            "example": "Supplier assessment questionnaire per vendor; or documented SoA exclusion rationale for excluded systems.",
            "priority_at_rating": {0: "High", 1: "High", 2: "Medium", 3: "Low"},
            "responsible": "Procurement / IT / AI Council",
        },
    ],
}

SOA_CHECKLIST = [
    "SoA document exists and has a version number and approval date",
    "All 38 Annex A controls are listed in the SoA",
    "Each control has a documented applicability decision (applicable / not applicable)",
    "Each not-applicable decision has a written justification",
    "Each applicable control has an implementation status (planned / in progress / implemented)",
    "Each implemented control has a reference to evidence of implementation",
    "The SoA has been approved and signed by the AI Council Chair (CEO/MD)",
    "The SoA references the ASIA findings that informed control selection",
    "The SoA has a defined review schedule (minimum annual)",
    "The SoA version aligns with the current AI system inventory scope",
]

ASIA_EVIDENCE_CHECKLIST = [
    "An ASIA process document exists defining when ASIA is required, who conducts it, and who approves it",
    "A completed ASIA exists for every material AI system in the AIMS scope",
    "Each ASIA covers all four impact dimensions: individuals, groups, society, organisation",
    "Each ASIA includes a severity × likelihood assessment for each identified impact",
    "Each ASIA includes documented treatment decisions for identified risks",
    "Each ASIA has been approved by the AI System Owner and the AI Council",
    "ASIAs are reviewed at defined intervals or when triggered by material system changes",
    "ASIA findings are referenced in the SoA to justify control applicability decisions",
    "Third-party AI systems have either a completed ASIA or a documented SoA exclusion rationale",
    "A re-assessment trigger process is documented (what changes trigger a new ASIA)",
]


# ─────────────────────────────────────────────────────────────────────────────
# Core logic
# ─────────────────────────────────────────────────────────────────────────────
def load_results(json_path):
    if not os.path.exists(json_path):
        print(f"Error: File not found: {json_path}", file=sys.stderr)
        print("Run gap_assessment.py first to generate gap_assessment_results.json", file=sys.stderr)
        sys.exit(1)
    try:
        with open(json_path, encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Could not parse JSON file: {e}", file=sys.stderr)
        sys.exit(1)
    return data


def get_priority(rating, priority_map):
    """Get priority label for a given rating, defaulting to Low for high ratings."""
    if rating >= 4:
        return None  # No evidence gap at Level 4
    return priority_map.get(rating, "Low")


def priority_sort_key(priority):
    order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}
    return order.get(priority, 4)


def generate_checklist(data):
    all_results = data.get("clause_results", []) + data.get("annex_a_results", [])

    # Sort: Critical first, then by rating ascending
    all_results_sorted = sorted(
        all_results,
        key=lambda r: (
            0 if r.get("is_critical_gap") else 1,
            r["rating"],
            -r.get("weight", 1.0),
        ),
    )

    sections = []

    for result in all_results_sorted:
        item_id  = result["id"]
        rating   = result["rating"]
        evidence_items = CLAUSE_EVIDENCE.get(item_id, [])
        if not evidence_items:
            continue

        section_lines = []
        has_content = False

        for item in evidence_items:
            priority = get_priority(rating, item["priority_at_rating"])
            if priority is None:
                continue
            has_content = True
            section_lines.append({
                "priority": priority,
                "evidence": item["evidence"],
                "description": item["description"],
                "example": item["example"],
                "responsible": item["responsible"],
            })

        if has_content:
            sections.append({
                "id": item_id,
                "title": result["title"],
                "rating": rating,
                "is_critical": result.get("is_critical_gap", False),
                "items": section_lines,
            })

    return sections


def build_markdown(data, sections):
    org  = data.get("org_name", "Organisation")
    date = datetime.now().strftime("%d %B %Y")
    assessment_date = data.get("assessment_date", "Unknown")[:10]
    weighted = data.get("scores", {}).get("weighted_average", "N/A")

    lines = []
    lines.append("# ISO/IEC 42001 Audit Evidence Checklist")
    lines.append(f"\n**Organisation:** {org}")
    lines.append(f"**Sector:** {data.get('sector', 'Not specified')}")
    lines.append(f"**Assessment Date:** {assessment_date}")
    lines.append(f"**Checklist Generated:** {date}")
    lines.append(f"**Overall Maturity Score:** {weighted} / 4.0")
    lines.append(f"\n---\n")
    lines.append("## How to Use This Checklist\n")
    lines.append("This checklist is prioritised by gap severity - Critical items appear first.")
    lines.append("For each item:")
    lines.append("- **Critical:** Gather this evidence before any audit. Absence is a likely nonconformity.")
    lines.append("- **High:** Required for a credible audit. Significant gap if missing.")
    lines.append("- **Medium:** Expected by auditors. Absence will be noted.")
    lines.append("- **Low:** Good practice. Strengthens the audit case.")
    lines.append(f"\n---\n")

    lines.append("## Evidence Requirements by Clause\n")

    for section in sections:
        flag = " ⚠ CRITICAL GAP" if section["is_critical"] else ""
        lines.append(f"### {section['id']} - {section['title']} (Current Rating: {section['rating']}){flag}\n")

        for item in section["items"]:
            p = item["priority"]
            badge = {"Critical": "🔴 Critical", "High": "🟠 High", "Medium": "🟡 Medium", "Low": "🟢 Low"}.get(p, p)
            lines.append(f"**{badge} | {item['evidence']}**")
            lines.append(f"- *What's needed:* {item['description']}")
            lines.append(f"- *Example:* {item['example']}")
            lines.append(f"- *Responsible:* {item['responsible']}")
            lines.append("")

    lines.append(f"---\n")
    lines.append("## Statement of Applicability (SoA) Readiness\n")
    lines.append("The SoA is the cornerstone governance document of ISO/IEC 42001. Auditors will "
                 "review the SoA first. Confirm each item below:\n")
    for i, item in enumerate(SOA_CHECKLIST, 1):
        lines.append(f"- [ ] {i}. {item}")

    lines.append(f"\n---\n")
    lines.append("## AI System Impact Assessment (ASIA) Evidence\n")
    lines.append("ASIA is the most operationally complex requirement. Auditors expect to review "
                 "a completed ASIA for each material AI system. Confirm each item below:\n")
    for i, item in enumerate(ASIA_EVIDENCE_CHECKLIST, 1):
        lines.append(f"- [ ] {i}. {item}")

    lines.append(f"\n---\n")
    lines.append("## Corrective Action Request (CAR) Template\n")
    lines.append("Use this template for each Critical or High priority gap:\n")
    lines.append("```")
    lines.append("CAR Reference: CAR-YYYY-NNN")
    lines.append("Date Raised: ")
    lines.append("Raised By: ")
    lines.append("Clause / Control: ")
    lines.append("Nonconformity Description: ")
    lines.append("Root Cause Analysis: ")
    lines.append("Corrective Action Required: ")
    lines.append("Action Owner: ")
    lines.append("Due Date: ")
    lines.append("Verification Method: ")
    lines.append("Verification Date: ")
    lines.append("Verified By: ")
    lines.append("Status: Open / In Progress / Closed")
    lines.append("```")

    lines.append(f"\n---\n")
    lines.append(f"*Generated by GPS-AI ISO/IEC 42001 Evidence Checklist Generator | {date}*")

    return "\n".join(lines)


def parse_args():
    parser = argparse.ArgumentParser(
        description="GPS-AI ISO/IEC 42001 Evidence Checklist Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 evidence_checklist_generator.py gap_assessment_results.json\n"
            "  python3 evidence_checklist_generator.py gap_assessment_results.json --output-dir /outputs\n"
        ),
    )
    parser.add_argument(
        "json_file",
        help="Path to gap_assessment_results.json (output from gap_assessment.py)",
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Directory to save the output checklist (default: current directory)",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    data     = load_results(args.json_file)
    sections = generate_checklist(data)
    markdown = build_markdown(data, sections)

    os.makedirs(args.output_dir, exist_ok=True)
    output_path = os.path.join(args.output_dir, "audit_evidence_checklist.md")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown)

    print(f"✅ Audit evidence checklist saved to: {output_path}")
    print()
    print("Next steps:")
    print("  1. Review Critical items first - these are your highest audit risk")
    print("  2. Complete the SoA Readiness checklist")
    print("  3. Complete the ASIA Evidence checklist")
    print("  4. Use the CAR template for each gap that requires corrective action")
    print("  5. Present findings to the AI Council at the next governance meeting")
    print()


if __name__ == "__main__":
    main()
