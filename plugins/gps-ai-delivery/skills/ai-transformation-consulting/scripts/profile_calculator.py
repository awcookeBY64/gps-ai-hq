#!/usr/bin/env python3
"""
AI-Driven Business Diagnostic: 27-Profile Calculator

Interactive assessment tool evaluating individuals or teams across 3 pillars:
- AI-Aligned Thinking
- AI-Augmented Delivery
- AI-Empowered Influence

Generates one of 27 profiles (Low/Neutral/High combinations) with development roadmap.

Usage:
    python3 profile_calculator.py [--output-file FILENAME] [--format FORMAT]

Formats: markdown (default), json

Example:
    python3 profile_calculator.py --output-file profile_report.md
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

# 27 Profile definitions
PROFILES = {
    "LLL": {
        "name": "The Skeptic",
        "thinking": "Low", "delivery": "Low", "influence": "Low",
        "description": "Resistant to AI adoption, limited understanding, not using AI tools, minimal influence on others' AI adoption",
        "strengths": ["Critical thinking", "Risk awareness"],
        "development_priority": "Critical - Literacy building and exposure to successful AI use cases",
        "development_path": ["Basic AI literacy", "Observe successful pilots", "Small, supported experiments"],
        "timeline": "6-12 months to Neutral baseline"
    },
    "LLN": {
        "name": "The Cautious Observer",
        "thinking": "Low", "delivery": "Low", "influence": "Neutral",
        "description": "Limited AI understanding, not actively using AI, but willing to share observations with peers",
        "strengths": ["Open to learning", "Peer communication"],
        "development_priority": "High - Literacy and hands-on experience",
        "development_path": ["Foundational AI training", "Guided experimentation", "Peer learning groups"],
        "timeline": "3-6 months to neutral thinking/delivery"
    },
    "LLH": {
        "name": "The Reluctant Evangelist",
        "thinking": "Low", "delivery": "Low", "influence": "High",
        "description": "Influential within organization but limited AI understanding/usage - potential misinformation risk",
        "strengths": ["Leadership presence", "Communication skills"],
        "development_priority": "Critical - Prevent misinformation spread",
        "development_path": ["Executive AI education (urgent)", "Curated success stories", "Champion program"],
        "timeline": "1-3 months to neutral thinking (urgent)"
    },
    
    "LNL": {
        "name": "The Experimenter",
        "thinking": "Low", "delivery": "Neutral", "influence": "Low",
        "description": "Using AI tools without deep understanding, limited influence on broader adoption",
        "strengths": ["Hands-on learning", "Practical orientation"],
        "development_priority": "Medium - Build conceptual understanding",
        "development_path": ["Use case analysis", "Understanding AI capabilities/limits", "Document learnings"],
        "timeline": "3-6 months to neutral thinking"
    },
    "LNN": {
        "name": "The Practical User",
        "thinking": "Low", "delivery": "Neutral", "influence": "Neutral",
        "description": "Using AI tools and sharing experiences, but without strategic AI understanding",
        "strengths": ["Practical application", "Peer sharing"],
        "development_priority": "Medium - Strategic context and governance",
        "development_path": ["Strategic AI training", "Governance awareness", "Best practice sharing"],
        "timeline": "3-6 months to neutral thinking"
    },
    "LNH": {
        "name": "The Enthusiastic Amateur",
        "thinking": "Low", "delivery": "Neutral", "influence": "High",
        "description": "Influential and actively using AI, but limited understanding creates governance risk",
        "strengths": ["Enthusiasm", "Influence", "Adoption drive"],
        "development_priority": "High - Governance and risk awareness",
        "development_path": ["AI risk & governance training", "5-Point Human Check adoption", "Responsible influence"],
        "timeline": "1-3 months to neutral thinking (high priority)"
    },
    
    "LHL": {
        "name": "The Shadow IT Risk",
        "thinking": "Low", "delivery": "High", "influence": "Low",
        "description": "Heavy AI usage without governance understanding - compliance and security risk",
        "strengths": ["Productivity focus", "Tool adoption"],
        "development_priority": "Critical - Governance and risk management",
        "development_path": ["AI governance training (urgent)", "Review standards", "Supervised usage"],
        "timeline": "1-2 months to controlled usage (urgent)"
    },
    "LHN": {
        "name": "The Ungoverned Power User",
        "thinking": "Low", "delivery": "High", "influence": "Neutral",
        "description": "Extensive AI usage shared with peers, but limited governance awareness - multiplying risk",
        "strengths": ["Productivity gains", "Tool expertise"],
        "development_priority": "Critical - Immediate governance intervention",
        "development_path": ["Governance framework (immediate)", "Risk assessment", "Champion redirection"],
        "timeline": "Immediate intervention required"
    },
    "LHH": {
        "name": "The Dangerous Influencer",
        "thinking": "Low", "delivery": "High", "influence": "High",
        "description": "High AI usage and influence without governance understanding - highest organizational risk",
        "strengths": ["Innovation drive", "Leadership"],
        "development_priority": "URGENT - Immediate intervention required",
        "development_path": ["Executive governance intervention", "Risk mitigation", "Supervised champion role"],
        "timeline": "Immediate (within 1 week)"
    },
    
    "NLL": {
        "name": "The Informed Skeptic",
        "thinking": "Neutral", "delivery": "Low", "influence": "Low",
        "description": "Understands AI capabilities but not using tools, minimal influence",
        "strengths": ["Informed perspective", "Risk awareness"],
        "development_priority": "Low - Encourage practical application",
        "development_path": ["Safe experimentation spaces", "Low-risk use cases", "Success sharing"],
        "timeline": "6-12 months to neutral delivery (optional)"
    },
    "NLN": {
        "name": "The Thoughtful Observer",
        "thinking": "Neutral", "delivery": "Low", "influence": "Neutral",
        "description": "Good AI understanding, not actively using, shares informed perspectives with peers",
        "strengths": ["Balanced perspective", "Thoughtful analysis"],
        "development_priority": "Low - Hands-on experience building",
        "development_path": ["Practical workshops", "Guided pilots", "Peer mentoring"],
        "timeline": "3-6 months to neutral delivery (optional)"
    },
    "NLH": {
        "name": "The Informed Gatekeeper",
        "thinking": "Neutral", "delivery": "Low", "influence": "High",
        "description": "Strong AI understanding and influence but limited personal usage - potential governance leader",
        "strengths": ["Strategic understanding", "Leadership influence"],
        "development_priority": "Medium - Governance role development",
        "development_path": ["AI Council role", "Governance champion", "Strategic oversight"],
        "timeline": "Immediate - leverage for governance"
    },
    
    "NNL": {
        "name": "The Competent Individual",
        "thinking": "Neutral", "delivery": "Neutral", "influence": "Low",
        "description": "Solid AI understanding and usage, but limited influence on broader adoption",
        "strengths": ["Self-sufficient", "Practical application"],
        "development_priority": "Low - Influence development if desired",
        "development_path": ["Mentoring opportunities", "Documentation", "Success case development"],
        "timeline": "Optional - influence building"
    },
    "NNN": {
        "name": "The Balanced Contributor",
        "thinking": "Neutral", "delivery": "Neutral", "influence": "Neutral",
        "description": "Well-rounded AI capability - solid baseline across all dimensions",
        "strengths": ["Balanced capability", "Reliable performance"],
        "development_priority": "Low - Optimization opportunities",
        "development_path": ["Specialized skill development", "Champion opportunity", "Advanced use cases"],
        "timeline": "Optional - capability deepening"
    },
    "NNH": {
        "name": "The Emerging Champion",
        "thinking": "Neutral", "delivery": "Neutral", "influence": "High",
        "description": "Strong influence with solid AI capability - natural champion candidate",
        "strengths": ["Leadership", "Practical credibility", "Influence"],
        "development_priority": "Medium - Champion development",
        "development_path": ["Champion training", "Advanced AI education", "Governance role"],
        "timeline": "3-6 months to high thinking"
    },
    
    "NHL": {
        "name": "The Cautious Expert",
        "thinking": "Neutral", "delivery": "High", "influence": "Low",
        "description": "Strong AI usage with solid understanding, but limited influence - underutilized asset",
        "strengths": ["Deep practical experience", "Risk-aware usage"],
        "development_priority": "Low - Influence building if aligned with role",
        "development_path": ["Mentoring role", "Documentation", "Knowledge sharing"],
        "timeline": "Optional - leverage expertise"
    },
    "NHN": {
        "name": "The Strong Practitioner",
        "thinking": "Neutral", "delivery": "High", "influence": "Neutral",
        "description": "Extensive AI usage with good understanding, shares practices with peers",
        "strengths": ["Productivity", "Peer influence", "Practical knowledge"],
        "development_priority": "Low - Advanced capability development",
        "development_path": ["Advanced techniques", "Best practice documentation", "Peer mentoring"],
        "timeline": "Optional - specialist development"
    },
    "NHH": {
        "name": "The Effective Champion",
        "thinking": "Neutral", "delivery": "High", "influence": "High",
        "description": "High usage and influence with solid understanding - valuable champion",
        "strengths": ["Credibility", "Adoption drive", "Practical expertise"],
        "development_priority": "Medium - Strategic capability",
        "development_path": ["Strategic AI training", "Governance role", "Executive engagement"],
        "timeline": "3-6 months to high thinking"
    },
    
    "HLL": {
        "name": "The Strategic Thinker",
        "thinking": "High", "delivery": "Low", "influence": "Low",
        "description": "Deep AI understanding but limited practical usage or influence",
        "strengths": ["Strategic insight", "Conceptual clarity"],
        "development_priority": "Medium - Practical application",
        "development_path": ["Hands-on pilot involvement", "Application coaching", "Use case design"],
        "timeline": "3-6 months to neutral delivery"
    },
    "HLN": {
        "name": "The Consultant",
        "thinking": "High", "delivery": "Low", "influence": "Neutral",
        "description": "Strong AI understanding, shares knowledge with peers, but limited personal usage",
        "strengths": ["Knowledge depth", "Advisory capability"],
        "development_priority": "Low - Hands-on credibility building",
        "development_path": ["Pilot participation", "Practical application", "Credibility through doing"],
        "timeline": "Optional - practical experience"
    },
    "HLH": {
        "name": "The Visionary Leader",
        "thinking": "High", "delivery": "Low", "influence": "High",
        "description": "Strategic AI understanding with strong influence - ideal governance/strategy leader",
        "strengths": ["Strategic vision", "Leadership", "Conceptual clarity"],
        "development_priority": "Low - Strategic role optimization",
        "development_path": ["AI Council chair", "Strategic oversight", "Governance champion"],
        "timeline": "Immediate - leverage for strategy/governance"
    },
    
    "HNL": {
        "name": "The Knowledgeable Practitioner",
        "thinking": "High", "delivery": "Neutral", "influence": "Low",
        "description": "Deep understanding with practical usage, but limited influence",
        "strengths": ["Strategic + practical capability", "Informed usage"],
        "development_priority": "Low - Influence development",
        "development_path": ["Mentoring role", "Champion training", "Documentation leadership"],
        "timeline": "Optional - influence building"
    },
    "HNN": {
        "name": "The Solid Professional",
        "thinking": "High", "delivery": "Neutral", "influence": "Neutral",
        "description": "Strong AI understanding, practical usage, shares with peers - high capability baseline",
        "strengths": ["Well-rounded expertise", "Reliable capability"],
        "development_priority": "Low - Advanced specialization",
        "development_path": ["Advanced applications", "Specialist role", "Mentor network"],
        "timeline": "Optional - deepening expertise"
    },
    "HNH": {
        "name": "The Strategic Champion",
        "thinking": "High", "delivery": "Neutral", "influence": "High",
        "description": "Strategic understanding with strong influence - governance and adoption leader",
        "strengths": ["Strategic clarity", "Leadership influence", "Credibility"],
        "development_priority": "Low - Maximize strategic impact",
        "development_path": ["AI Council leadership", "Executive advisor", "Transformation lead"],
        "timeline": "Immediate - maximize leadership impact"
    },
    
    "HHL": {
        "name": "The Expert Practitioner",
        "thinking": "High", "delivery": "High", "influence": "Low",
        "description": "Deep understanding and extensive usage, but limited influence - underutilized expert",
        "strengths": ["Deep expertise", "Productivity", "Best practices"],
        "development_priority": "Low - Leverage expertise",
        "development_path": ["Subject matter expert role", "Advanced use case development", "Documentation"],
        "timeline": "Optional - influence if aligned with role"
    },
    "HHN": {
        "name": "The Power User Expert",
        "thinking": "High", "delivery": "High", "influence": "Neutral",
        "description": "Exceptional understanding and usage, shares with peers - high-value contributor",
        "strengths": ["Deep expertise", "High productivity", "Peer influence"],
        "development_priority": "Low - Advanced specialization",
        "development_path": ["Center of excellence", "Advanced applications", "Innovation projects"],
        "timeline": "Optional - frontier exploration"
    },
    "HHH": {
        "name": "The AI Leader",
        "thinking": "High", "delivery": "High", "influence": "High",
        "description": "Exceptional capability across all dimensions - transformation leader and role model",
        "strengths": ["Complete capability", "Transformation leadership", "Role model"],
        "development_priority": "None - Maximize organizational impact",
        "development_path": ["AI transformation lead", "Executive sponsor", "External thought leadership"],
        "timeline": "Immediate - maximize impact and scale influence"
    }
}

# Assessment questions
ASSESSMENT = {
    "thinking": {
        "name": "AI-Aligned Thinking",
        "description": "Strategic understanding of AI capabilities, limitations, and business application",
        "questions": [
            {
                "q": "Can you distinguish between realistic AI capabilities and hype?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Do you understand when AI is (and isn't) the right solution for a business problem?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Can you explain AI risks and how to mitigate them?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Do you understand the business and organizational factors that determine AI success?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            }
        ]
    },
    "delivery": {
        "name": "AI-Augmented Delivery",
        "description": "Practical usage of AI tools to improve productivity and work quality",
        "questions": [
            {
                "q": "How frequently do you use AI tools in your daily work?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Have you integrated AI into your core workflows and processes?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Do you follow appropriate review standards when using AI outputs?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Can you measure the productivity or quality improvements from your AI usage?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            }
        ]
    },
    "influence": {
        "name": "AI-Empowered Influence",
        "description": "Impact on others' AI adoption through sharing, mentoring, and leadership",
        "questions": [
            {
                "q": "Do you actively share AI insights, tools, or practices with colleagues?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Have you influenced others' decisions about AI adoption or usage?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Do you mentor or coach others on AI usage and best practices?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            },
            {
                "q": "Are you seen as a go-to person for AI-related questions or guidance?",
                "scoring": {"Low": 1, "Neutral": 2, "High": 3}
            }
        ]
    }
}


def print_header(text: str):
    """Print formatted header."""
    print("\n" + "=" * 70)
    print(text.center(70))
    print("=" * 70 + "\n")


def assess_pillar(pillar_name: str, pillar_data: Dict) -> Tuple[str, float]:
    """Assess a single pillar."""
    print(f"\n{'='*70}")
    print(f"{pillar_data['name']}")
    print(f"{'='*70}")
    print(f"{pillar_data['description']}\n")
    
    total_score = 0
    
    for i, q_data in enumerate(pillar_data['questions'], 1):
        print(f"Question {i}/{len(pillar_data['questions'])}:")
        print(f"{q_data['q']}\n")
        print("  1. Low")
        print("  2. Neutral")
        print("  3. High\n")
        
        while True:
            try:
                response = input("Your answer (1-3): ").strip()
                if response in ['1', '2', '3']:
                    total_score += int(response)
                    break
                print("Please enter 1, 2, or 3")
            except ValueError:
                print("Please enter 1, 2, or 3")
        print()
    
    # Calculate average
    avg_score = total_score / len(pillar_data['questions'])
    
    # Determine level
    if avg_score < 1.67:
        level = "Low"
    elif avg_score < 2.34:
        level = "Neutral"
    else:
        level = "High"
    
    return level, avg_score


def generate_profile_code(thinking: str, delivery: str, influence: str) -> str:
    """Generate profile code from pillar levels."""
    code_map = {"Low": "L", "Neutral": "N", "High": "H"}
    return code_map[thinking] + code_map[delivery] + code_map[influence]


def generate_markdown_report(person_info: Dict, thinking_level: str, delivery_level: str,
                             influence_level: str, profile: Dict) -> str:
    """Generate markdown report."""
    report = []
    
    report.append("# AI-Driven Business Diagnostic Report")
    report.append(f"## Individual Profile Assessment\n")
    report.append(f"**Name**: {person_info['name']}")
    report.append(f"**Role**: {person_info['role']}")
    report.append(f"**Organization**: {person_info['organization']}")
    report.append(f"**Assessment Date**: {person_info['date']}\n")
    report.append("---\n")
    
    # Profile Summary
    report.append("## Your Profile: " + profile['name'] + "\n")
    report.append(f"**Profile Code**: {thinking_level[0]}{delivery_level[0]}{influence_level[0]}\n")
    report.append(f"**Description**: {profile['description']}\n")
    
    # Pillar Scores
    report.append("### Pillar Scores\n")
    report.append(f"- **AI-Aligned Thinking**: {thinking_level}")
    report.append(f"- **AI-Augmented Delivery**: {delivery_level}")
    report.append(f"- **AI-Empowered Influence**: {influence_level}\n")
    
    # Strengths
    report.append("### Your Strengths\n")
    for strength in profile['strengths']:
        report.append(f"- {strength}")
    report.append("\n")
    
    # Development Priority
    report.append("### Development Priority\n")
    report.append(f"**Assessment**: {profile['development_priority']}\n")
    
    # Development Path
    report.append("### Recommended Development Path\n")
    report.append(f"**Timeline**: {profile['timeline']}\n")
    report.append("**Steps**:\n")
    for i, step in enumerate(profile['development_path'], 1):
        report.append(f"{i}. {step}")
    report.append("\n")
    
    # About the Model
    report.append("---\n")
    report.append("## About the AI-Driven Business Diagnostic\n")
    report.append("This diagnostic evaluates AI capability across three pillars:\n\n")
    report.append("**AI-Aligned Thinking**: Strategic understanding of AI capabilities, limitations, and business application\n\n")
    report.append("**AI-Augmented Delivery**: Practical usage of AI tools to improve productivity and work quality\n\n")
    report.append("**AI-Empowered Influence**: Impact on others' AI adoption through sharing, mentoring, and leadership\n\n")
    report.append("The model generates 27 distinct profiles (Low/Neutral/High combinations across three pillars), ")
    report.append("each with specific development pathways and organizational implications.\n\n")
    
    # GPS-AI Contact
    report.append("---\n")
    report.append("**GPS-AI Consulting**\n")
    report.append("For personalized AI capability development programs:\n")
    report.append("- Andrew Cooke, Managing Director\n")
    report.append("- Email: andrew.cooke@business-gps.com.au\n")
    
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
    
    # Collect person info
    print_header("AI-DRIVEN BUSINESS DIAGNOSTIC")
    print("27-Profile Assessment\n")
    
    person_info = {
        "name": input("Your name: ").strip(),
        "role": input("Your role: ").strip(),
        "organization": input("Organization: ").strip(),
        "date": datetime.now().strftime("%Y-%m-%d")
    }
    
    # Assess each pillar
    thinking_level, thinking_score = assess_pillar("thinking", ASSESSMENT["thinking"])
    delivery_level, delivery_score = assess_pillar("delivery", ASSESSMENT["delivery"])
    influence_level, influence_score = assess_pillar("influence", ASSESSMENT["influence"])
    
    # Generate profile code
    profile_code = generate_profile_code(thinking_level, delivery_level, influence_level)
    profile = PROFILES[profile_code]
    
    # Display results
    print_header("ASSESSMENT COMPLETE")
    print(f"Your Profile: {profile['name']}\n")
    print(f"AI-Aligned Thinking: {thinking_level}")
    print(f"AI-Augmented Delivery: {delivery_level}")
    print(f"AI-Empowered Influence: {influence_level}\n")
    
    # Generate report
    if output_format == "markdown":
        report = generate_markdown_report(person_info, thinking_level, delivery_level,
                                         influence_level, profile)
        
        if output_file:
            Path(output_file).write_text(report)
            print(f"✅ Profile report saved to: {output_file}\n")
        else:
            print("\n" + report)
    
    elif output_format == "json":
        report_data = {
            "person": person_info,
            "scores": {
                "thinking": {"level": thinking_level, "score": thinking_score},
                "delivery": {"level": delivery_level, "score": delivery_score},
                "influence": {"level": influence_level, "score": influence_score}
            },
            "profile_code": profile_code,
            "profile": profile
        }
        
        report = json.dumps(report_data, indent=2)
        
        if output_file:
            Path(output_file).write_text(report)
            print(f"✅ Profile report saved to: {output_file}\n")
        else:
            print("\n" + report)


if __name__ == "__main__":
    main()
