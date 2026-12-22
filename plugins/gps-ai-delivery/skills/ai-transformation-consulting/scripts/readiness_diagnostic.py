#!/usr/bin/env python3
"""
GPS-AI Readiness Mini-Diagnostic Tool

Interactive assessment tool for organisational AI readiness across the 5 canonical
dimensions (Strategic Clarity, Data Readiness, Workforce Capability, Governance and
Risk, Change Readiness). Interpretation belongs to gps-ai-diagnostic-analyser.
Generates scored report with recommendations and consulting opportunities.

Usage:
    python3 readiness_diagnostic.py [--output-file FILENAME] [--format FORMAT]

Formats: markdown (default), json, html

Example:
    python3 readiness_diagnostic.py --output-file assessment_report.md
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

# Dimension definitions and scoring criteria
DIMENSIONS = {
    "strategic_clarity": {
        "name": "Strategic Clarity",
        "description": "Understanding of problems, value at stake, and strategic alignment",
        "questions": [
            {
                "id": "sc1",
                "question": "Have you identified specific operational problems or friction points where AI could create value?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - we're exploring AI but haven't defined specific problems",
                    "2": "Somewhat - we have general ideas but not well-defined problems",
                    "3": "Yes - we've identified and documented specific operational challenges"
                }
            },
            {
                "id": "sc2",
                "question": "Can you quantify the business value at stake (time, cost, quality, revenue) for your priority AI use cases?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - we haven't quantified value",
                    "2": "Partially - rough estimates only",
                    "3": "Yes - we have clear metrics and quantified value"
                }
            },
            {
                "id": "sc3",
                "question": "Are your AI initiatives aligned with strategic business objectives?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - AI initiatives are technology-driven experiments",
                    "2": "Somewhat - some alignment but not systematic",
                    "3": "Yes - all AI initiatives map to strategic priorities"
                }
            },
            {
                "id": "sc4",
                "question": "Do you understand which problems are good candidates for AI vs. other solutions?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - we're unsure which problems AI can solve",
                    "2": "Somewhat - basic understanding but uncertain",
                    "3": "Yes - we can assess AI suitability systematically"
                }
            }
        ]
    },
    
    "workforce_capability": {
        "name": "Workforce Capability",
        "description": "AI literacy and capability across leadership and teams to make informed decisions",
        "questions": [
            {
                "id": "wc1",
                "question": "Can your leadership team distinguish between AI hype and realistic AI capabilities?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - leadership relies heavily on media and vendor claims",
                    "2": "Somewhat - mixed understanding across leadership",
                    "3": "Yes - leadership has realistic understanding of AI capabilities and limitations"
                }
            },
            {
                "id": "wc2",
                "question": "Do your teams understand AI well enough to use it effectively and safely?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - teams lack basic AI understanding",
                    "2": "Somewhat - pockets of knowledge but inconsistent",
                    "3": "Yes - teams have appropriate AI literacy for their roles"
                }
            },
            {
                "id": "wc3",
                "question": "Has your organisation invested in AI education or training programmes?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - no formal AI training",
                    "2": "Minimal - ad-hoc training or individual learning",
                    "3": "Yes - systematic role-based AI training programmes"
                }
            },
            {
                "id": "wc4",
                "question": "Can your organisation make informed decisions about AI investments and risks?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - AI decisions are intuitive or vendor-driven",
                    "2": "Somewhat - some analytical rigour but inconsistent",
                    "3": "Yes - systematic evaluation of AI initiatives"
                }
            }
        ]
    },
    
    "data_readiness": {
        "name": "Data Readiness",
        "description": "Data accessibility, quality, and technical infrastructure readiness",
        "questions": [
            {
                "id": "dr1",
                "question": "Is the data required for your priority AI use cases accessible and available?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - data is scattered, siloed, or unavailable",
                    "2": "Partially - some data available but significant gaps",
                    "3": "Yes - required data is accessible and available"
                }
            },
            {
                "id": "dr2",
                "question": "Do you understand the quality and structure of your data for AI applications?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - data quality is unknown or poor",
                    "2": "Somewhat - aware of issues but not well-documented",
                    "3": "Yes - data quality is assessed and documented"
                }
            },
            {
                "id": "dr3",
                "question": "Are your systems and infrastructure capable of supporting AI integration?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - significant technical constraints or legacy systems",
                    "2": "Partially - some capability but integration challenges",
                    "3": "Yes - systems can support AI integration"
                }
            },
            {
                "id": "dr4",
                "question": "Do you have appropriate data security and access controls in place?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - data controls are inadequate",
                    "2": "Basic - controls exist but gaps for AI use cases",
                    "3": "Yes - robust data security and access controls"
                }
            }
        ]
    },
    
    "governance_risk": {
        "name": "Governance and Risk",
        "description": "Guardrails, policies, and risk management for safe AI adoption",
        "questions": [
            {
                "id": "gr1",
                "question": "Do you have clear policies or guidelines for acceptable AI use?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - no AI policies or guidelines",
                    "2": "Informal - guidelines exist but not documented/enforced",
                    "3": "Yes - formal AI acceptable use policy in place"
                }
            },
            {
                "id": "gr2",
                "question": "Are decision rights and accountability for AI initiatives clearly defined?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - unclear who owns AI decisions",
                    "2": "Partially - some clarity but gaps in authority",
                    "3": "Yes - clear decision rights and escalation paths"
                }
            },
            {
                "id": "gr3",
                "question": "Do you have standards for reviewing and validating AI outputs?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - AI outputs used without systematic review",
                    "2": "Ad-hoc - inconsistent review practices",
                    "3": "Yes - documented review standards (e.g., 5-Point Human Check)"
                }
            },
            {
                "id": "gr4",
                "question": "Is there appropriate risk assessment for AI initiatives?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - no risk assessment process",
                    "2": "Basic - general risk review but not AI-specific",
                    "3": "Yes - systematic AI risk assessment (e.g., 3-tier model)"
                }
            }
        ]
    },
    
    "change_readiness": {
        "name": "Change Readiness",
        "description": "Organisational readiness, adoption support, and change management",
        "questions": [
            {
                "id": "cr1",
                "question": "Are your teams ready and willing to adopt AI-enabled ways of working?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - significant resistance or fear",
                    "2": "Mixed - pockets of enthusiasm, areas of resistance",
                    "3": "Yes - teams are ready and willing to adopt AI"
                }
            },
            {
                "id": "cr2",
                "question": "Have you identified and addressed concerns or resistance to AI adoption?",
                "weight": 2.0,
                "scoring": {
                    "1": "No - concerns not identified or addressed",
                    "2": "Somewhat - aware of concerns but limited action",
                    "3": "Yes - systematic approach to understanding and addressing concerns"
                }
            },
            {
                "id": "cr3",
                "question": "Do you have capability to support users through AI adoption (training, support, change management)?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - limited support capability",
                    "2": "Basic - some support but not systematic",
                    "3": "Yes - comprehensive change and adoption support"
                }
            },
            {
                "id": "cr4",
                "question": "Are there champions or advocates to drive AI adoption within teams?",
                "weight": 1.5,
                "scoring": {
                    "1": "No - no identified champions",
                    "2": "Informal - some enthusiasm but not structured",
                    "3": "Yes - identified and supported AI champions"
                }
            }
        ]
    }
}

# Canonical dimension order (matches gps-ai-diagnostic-analyser)
DIMENSIONS = {k: DIMENSIONS[k] for k in [
    "strategic_clarity", "data_readiness", "workforce_capability",
    "governance_risk", "change_readiness"]}

# Scoring thresholds
# Provisional bands on the same five-band, 1-5 scale as gps-ai-diagnostic-analyser.
# Questions are answered 1-3, so the weighted percentage runs from 33.3 to 100;
# score_1_to_5 maps that range onto 1-5 (all 1s = 1.0, all 3s = 5.0), read at one
# decimal with halves rounding up. The analyser uses score_1_to_5 when present
# and sets the final band and the ALIGN, PROVE or SCALE stage.
MATURITY_LEVELS = {
    "leading": {"min": 4.5, "label": "Leading", "description": "Expand proven use cases and embed AI in the operating rhythm"},
    "ready": {"min": 3.8, "label": "Ready", "description": "Strong foundation; a contained, measured pilot is appropriate"},
    "developing": {"min": 3.1, "label": "Developing", "description": "Readiness building; structure and governance are the priority"},
    "emerging": {"min": 2.1, "label": "Emerging", "description": "Isolated pockets of readiness; no coherent foundation"},
    "not_ready": {"min": 1.0, "label": "Not Ready", "description": "Foundational work before any AI investment"},
}


def score_1_to_5(percentage: float) -> float:
    """1-5 equivalent of a weighted percentage from 1-3 answers (33.3% = 1.0, 100% = 5.0)."""
    from decimal import Decimal, ROUND_HALF_UP
    value = max(1.0, min(5.0, 6 * percentage / 100 - 1))
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def maturity_for(percentage: float) -> str:
    """Band key for a weighted percentage, using the analyser's 1-5 bands."""
    from decimal import Decimal, ROUND_HALF_UP
    score = Decimal(str(score_1_to_5(percentage))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    for level, band in MATURITY_LEVELS.items():
        if score >= Decimal(str(band["min"])):
            return level
    return "not_ready"


def clear_screen():
    """Clear the terminal screen."""
    print("\n" * 2)


def print_header(text: str):
    """Print formatted header."""
    print("\n" + "=" * 70)
    print(text.center(70))
    print("=" * 70 + "\n")


def print_section(text: str):
    """Print formatted section header."""
    print("\n" + "-" * 70)
    print(text)
    print("-" * 70 + "\n")


def get_organisation_info() -> Dict[str, str]:
    """Collect organisation information."""
    print_header("GPS-AI READINESS MINI-DIAGNOSTIC")
    
    print("Welcome to the GPS-AI Readiness Assessment.")
    print("This tool evaluates organisational readiness for AI adoption across 5 dimensions.\n")
    
    org_info = {
        "organisation_name": input("Organisation name: ").strip(),
        "contact_name": input("Your name: ").strip(),
        "contact_role": input("Your role: ").strip(),
        "assessment_date": datetime.now().strftime("%Y-%m-%d")
    }
    
    return org_info


def assess_dimension(dimension_key: str, dimension_data: Dict) -> Dict:
    """Conduct assessment for a single dimension."""
    print_section(f"Dimension: {dimension_data['name']}")
    print(f"{dimension_data['description']}\n")
    
    responses = []
    total_score = 0
    max_score = 0
    
    for i, question in enumerate(dimension_data['questions'], 1):
        print(f"Question {i}/{len(dimension_data['questions'])}:")
        print(f"{question['question']}\n")
        
        # Display options
        for score, description in sorted(question['scoring'].items()):
            print(f"  {score}. {description}")
        
        # Get response
        while True:
            try:
                response = input("\nYour answer (1-3): ").strip()
                if response in ['1', '2', '3']:
                    score_value = int(response)
                    break
                print("Please enter 1, 2, or 3")
            except ValueError:
                print("Please enter 1, 2, or 3")
        
        # Calculate weighted score
        weighted_score = score_value * question['weight']
        max_weighted = 3 * question['weight']
        
        total_score += weighted_score
        max_score += max_weighted
        
        responses.append({
            "id": question['id'],
            "question": question['question'],
            "response": score_value,
            "weight": question['weight'],
            "weighted_score": weighted_score
        })
        
        print()  # Blank line between questions
    
    # Calculate percentage
    percentage = (total_score / max_score * 100) if max_score > 0 else 0
    
    # Determine maturity level
    maturity_level = maturity_for(percentage)
    
    return {
        "dimension": dimension_data['name'],
        "responses": responses,
        "total_score": total_score,
        "max_score": max_score,
        "percentage": percentage,
        "score_1_to_5": score_1_to_5(percentage),
        "maturity_level": maturity_level,
        "maturity_label": MATURITY_LEVELS[maturity_level]['label'],
        "maturity_description": MATURITY_LEVELS[maturity_level]['description']
    }


def calculate_overall_readiness(dimension_results: List[Dict]) -> Dict:
    """Calculate overall readiness from dimension results."""
    total_score = sum(d['total_score'] for d in dimension_results)
    max_score = sum(d['max_score'] for d in dimension_results)
    percentage = (total_score / max_score * 100) if max_score > 0 else 0
    
    # Determine overall maturity
    maturity_level = maturity_for(percentage)
    
    return {
        "total_score": total_score,
        "max_score": max_score,
        "percentage": percentage,
        "score_1_to_5": score_1_to_5(percentage),
        "maturity_level": maturity_level,
        "maturity_label": MATURITY_LEVELS[maturity_level]['label'],
        "maturity_description": MATURITY_LEVELS[maturity_level]['description']
    }


def identify_friction_points(dimension_results: List[Dict]) -> List[Dict]:
    """Identify top friction points from dimension results."""
    friction_points = []
    
    # Sort dimensions by percentage (lowest first)
    sorted_dimensions = sorted(dimension_results, key=lambda x: x['percentage'])
    
    # Take bottom 3 as friction points
    for dim in sorted_dimensions[:3]:
        # Find lowest-scoring questions in this dimension
        low_responses = [r for r in dim['responses'] if r['response'] == 1]
        
        friction_points.append({
            "dimension": dim['dimension'],
            "percentage": dim['percentage'],
            "maturity_label": dim['maturity_label'],
            "low_scoring_areas": len(low_responses),
            "priority": "High" if dim['percentage'] < 40 else "Medium" if dim['percentage'] < 70 else "Low"
        })
    
    return friction_points


def generate_recommendations(dimension_results: List[Dict], overall: Dict) -> List[Dict]:
    """Generate prioritised recommendations."""
    recommendations = []
    
    # Sort dimensions by percentage to prioritise improvements
    sorted_dimensions = sorted(dimension_results, key=lambda x: x['percentage'])
    
    for dim in sorted_dimensions[:3]:  # Top 3 priority dimensions
        dim_name = dim['dimension']
        
        # Generate specific recommendations based on dimension
        if "Strategic Clarity" in dim_name:
            recommendations.append({
                "dimension": dim_name,
                "priority": "1" if dim['percentage'] < 40 else "2" if dim['percentage'] < 70 else "3",
                "actions": [
                    "Conduct use case identification workshop to define specific operational problems",
                    "Quantify value at stake (time, cost, quality) for top 3-5 problems",
                    "Map AI initiatives to strategic business objectives"
                ],
                "timeline": "30 days",
                "engagement_opportunity": "Strategic AI roadmap development and use case prioritisation"
            })
        
        elif "Workforce Capability" in dim_name:
            recommendations.append({
                "dimension": dim_name,
                "priority": "1" if dim['percentage'] < 40 else "2" if dim['percentage'] < 70 else "3",
                "actions": [
                    "Conduct executive education session on AI fundamentals and realistic expectations",
                    "Develop role-based AI training programmes",
                    "Establish AI champions network with regular knowledge-sharing"
                ],
                "timeline": "60 days",
                "engagement_opportunity": "Executive AI literacy programme and champion training"
            })
        
        elif "Data Readiness" in dim_name:
            recommendations.append({
                "dimension": dim_name,
                "priority": "1" if dim['percentage'] < 40 else "2" if dim['percentage'] < 70 else "3",
                "actions": [
                    "Conduct data assessment for priority AI use cases",
                    "Document data quality, accessibility, and integration requirements",
                    "Address critical data security and access control gaps"
                ],
                "timeline": "60-90 days",
                "engagement_opportunity": "Data readiness assessment and architecture review"
            })
        
        elif "Governance and Risk" in dim_name:
            recommendations.append({
                "dimension": dim_name,
                "priority": "1" if dim['percentage'] < 40 else "2" if dim['percentage'] < 70 else "3",
                "actions": [
                    "Draft AI acceptable use policy and review standards",
                    "Establish AI Council or governance forum with clear decision rights",
                    "Implement 3-tier risk classification and approval process"
                ],
                "timeline": "60 days",
                "engagement_opportunity": "AI governance framework design and AI Council establishment"
            })
        
        elif "Change Readiness" in dim_name:
            recommendations.append({
                "dimension": dim_name,
                "priority": "1" if dim['percentage'] < 40 else "2" if dim['percentage'] < 70 else "3",
                "actions": [
                    "Conduct stakeholder assessment to understand concerns and resistance",
                    "Develop change management and communication plan",
                    "Establish support mechanisms (training, champions, feedback loops)"
                ],
                "timeline": "30-60 days",
                "engagement_opportunity": "Change readiness assessment and adoption programme design"
            })
    
    return sorted(recommendations, key=lambda x: x['priority'])


def generate_markdown_report(org_info: Dict, dimension_results: List[Dict], 
                             overall: Dict, friction_points: List[Dict], 
                             recommendations: List[Dict]) -> str:
    """Generate markdown-formatted report."""
    report = []
    
    # Header
    report.append("# AI Readiness Assessment Report")
    report.append(f"## {org_info['organisation_name']}\n")
    report.append(f"**Assessment Date**: {org_info['assessment_date']}")
    report.append(f"**Conducted By**: {org_info['contact_name']} ({org_info['contact_role']})")
    report.append(f"**Methodology**: GPS-AI Readiness Mini-Diagnostic (5 Dimensions)\n")
    report.append("---\n")
    
    # Executive Summary
    report.append("## Executive Summary\n")
    report.append(f"**Overall Readiness**: {overall['maturity_label']} ({overall['score_1_to_5']:.1f} out of 5, provisional)")
    report.append(f"**Assessment**: {overall['maturity_description']}\n")
    
    report.append("### Dimension Scores\n")
    for dim in dimension_results:
        report.append(f"- **{dim['dimension']}**: {dim['maturity_label']} ({dim['score_1_to_5']:.1f} out of 5)")
    report.append("\n")
    
    # Detailed Results by Dimension
    report.append("---\n")
    report.append("## Detailed Results by Dimension\n")
    
    for dim in dimension_results:
        report.append(f"### {dim['dimension']}\n")
        report.append(f"**Readiness Level**: {dim['maturity_label']} ({dim['percentage']:.0f}%)")
        report.append(f"**Description**: {dim['maturity_description']}\n")
        
        # Question-level details
        report.append("**Responses**:\n")
        for resp in dim['responses']:
            score_label = "Strong" if resp['response'] == 3 else "Partial" if resp['response'] == 2 else "Gap"
            report.append(f"- {score_label}: {resp['question']}: **{resp['response']}/3**")
        report.append("\n")
    
    # Friction Points
    report.append("---\n")
    report.append("## Critical Friction Points\n")
    report.append("These dimensions require immediate attention:\n")
    
    for i, fp in enumerate(friction_points, 1):
        report.append(f"\n### {i}. {fp['dimension']} ({fp['priority']} Priority)")
        report.append(f"**Current State**: {fp['maturity_label']} ({fp['percentage']:.0f}%)")
        report.append(f"**Low-Scoring Areas**: {fp['low_scoring_areas']} critical gaps identified\n")
    
    # Recommendations
    report.append("---\n")
    report.append("## Recommended Next Steps\n")
    
    for rec in recommendations:
        report.append(f"\n### Priority {rec['priority']}: {rec['dimension']}")
        report.append(f"**Timeline**: {rec['timeline']}\n")
        report.append("**Actions**:")
        for action in rec['actions']:
            report.append(f"1. {action}")
        report.append(f"\n**GPS-AI Support Available**: {rec['engagement_opportunity']}\n")
    
    # Consulting Pathways
    report.append("---\n")
    report.append("## GPS-AI Consulting Engagement Opportunities\n")
    report.append("Based on your assessment results, GPS-AI can support:\n")
    
    for rec in recommendations[:3]:  # Top 3
        report.append(f"\n**{rec['dimension']}**:")
        report.append(f"- {rec['engagement_opportunity']}")
        report.append(f"- Typical duration: {rec['timeline']}")
    
    report.append("\n---\n")
    report.append("## About This Assessment\n")
    report.append("The GPS-AI Readiness Mini-Diagnostic evaluates organisational readiness across five critical dimensions:")
    report.append("- **Strategic Clarity**: Problem definition, value understanding and strategic alignment")
    report.append("- **Data Readiness**: Data access, quality and technical foundation")
    report.append("- **Workforce Capability**: AI literacy and skills for informed decision-making")
    report.append("- **Governance and Risk**: Guardrails, decision rights and safe-use policies")
    report.append("- **Change Readiness**: Adoption readiness and change capability\n")
    
    report.append("**GPS-AI Philosophy**: AI is 20% technology, 80% psychology. ")
    report.append("This assessment focuses on the organisational factors that determine AI adoption success.\n")
    
    report.append("---\n")
    report.append("**Contact GPS-AI**")
    report.append("- Andrew Cooke, Founder & Managing Director, GPS-AI")
    report.append("- Email: andrew.cooke@business-gps.com.au")
    report.append("- Web: gps-ai.com.au\n")
    
    return "\n".join(report)


def main():
    """Main assessment function."""
    # Parse arguments
    output_file = None
    output_format = "markdown"
    
    if "--output-file" in sys.argv:
        idx = sys.argv.index("--output-file")
        if idx + 1 < len(sys.argv):
            output_file = sys.argv[idx + 1]
    
    if "--format" in sys.argv:
        idx = sys.argv.index("--format")
        if idx + 1 < len(sys.argv):
            output_format = sys.argv[idx + 1].lower()
    
    # Collect organisation info
    org_info = get_organisation_info()
    
    # Conduct assessment for each dimension
    dimension_results = []
    
    for dim_key, dim_data in DIMENSIONS.items():
        result = assess_dimension(dim_key, dim_data)
        dimension_results.append(result)
        
        # Show progress
        print(f"\nDone - {dim_data['name']}: {result['maturity_label']} ({result['percentage']:.0f}%)\n")
        input("Press Enter to continue...")
        clear_screen()
    
    # Calculate overall readiness
    overall = calculate_overall_readiness(dimension_results)
    
    # Identify friction points
    friction_points = identify_friction_points(dimension_results)
    
    # Generate recommendations
    recommendations = generate_recommendations(dimension_results, overall)
    
    # Generate report
    if output_format == "markdown":
        report = generate_markdown_report(org_info, dimension_results, overall, 
                                         friction_points, recommendations)
        
        # Output report
        if output_file:
            Path(output_file).write_text(report)
            print(f"\nAssessment report saved to: {output_file}\n")
        else:
            print("\n" + report)
    
    elif output_format == "json":
        report_data = {
            "organisation": org_info,
            "dimensions": dimension_results,
            "overall": overall,
            "friction_points": friction_points,
            "recommendations": recommendations
        }
        
        report = json.dumps(report_data, indent=2)
        
        if output_file:
            Path(output_file).write_text(report)
            print(f"\nAssessment report saved to: {output_file}\n")
        else:
            print("\n" + report)
    
    # Summary
    print_header("ASSESSMENT COMPLETE")
    print(f"Overall Readiness: {overall['maturity_label']} ({overall['percentage']:.0f}%)\n")
    print("Top Priority Dimensions:")
    for fp in friction_points:
        print(f"  - {fp['dimension']}: {fp['maturity_label']} ({fp['percentage']:.0f}%)")
    print()


if __name__ == "__main__":
    main()
