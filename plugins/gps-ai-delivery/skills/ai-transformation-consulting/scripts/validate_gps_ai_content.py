#!/usr/bin/env python3
"""
GPS-AI Voice and Tone Validation Script

Validates GPS-AI deliverables against quality standards:
- Anti-patterns detection (vendor-speak, tech-first, overpromising, FUD)
- GPS-AI signature phrases presence
- Odd-numbered framework compliance
- Voice/tone appropriateness

Usage:
    python3 validate_gps_ai_content.py <file_path> [--deliverable-type TYPE]
    
Example:
    python3 validate_gps_ai_content.py my_article.md --deliverable-type marketing
"""

import re
import sys
from pathlib import Path
from typing import List, Dict, Tuple

# Anti-patterns to detect
ANTI_PATTERNS = {
    "vendor_speak": [
        r"leverage\s+(?:cutting-edge|leading-edge|state-of-the-art)",
        r"transform\s+your\s+business\s+with\s+(?:our|AI)",
        r"best-in-class\s+(?:AI|solutions|capabilities)",
        r"(?:unlock|harness)\s+the\s+power\s+of\s+AI",
        r"next-generation\s+AI",
        r"revolutionary\s+AI\s+platform",
        r"game-changing\s+(?:AI|solution)",
        r"industry-leading\s+AI",
    ],
    
    "tech_first": [
        r"(?:our|the)\s+(?:LLM|machine\s+learning|deep\s+learning)\s+(?:can|will)",
        r"implement\s+(?:AI|machine\s+learning|neural\s+networks)",
        r"deploy\s+AI\s+infrastructure",
        r"advanced\s+algorithms\s+(?:will|can)",
        r"AI-powered\s+platform",
        r"cutting-edge\s+technology",
    ],
    
    "overpromising": [
        r"AI\s+will\s+revolutionize",
        r"eliminate\s+(?:all|manual)\s+work",
        r"completely\s+automate",
        r"AI\s+solves?\s+(?:the|your)\s+problem",
        r"guaranteed\s+(?:results|ROI|success)",
        r"transform\s+entire\s+operation",
        r"100%\s+(?:accuracy|improvement)",
    ],
    
    "fud": [
        r"(?:competitors|competition)\s+(?:are|is)\s+already\s+ahead",
        r"falling\s+behind",
        r"if\s+you\s+don't\s+act\s+now",
        r"being\s+disrupted",
        r"(?:must|need\s+to)\s+move\s+(?:fast|quickly|immediately)",
        r"urgent(?:ly)?\s+need",
    ],
}

# GPS-AI signature phrases (should be present)
SIGNATURE_PHRASES = {
    "core_philosophy": [
        r"AI\s+is\s+20%\s+technology,?\s+80%\s+psychology",
        r"20%\s+technology,?\s+80%\s+psychology",
    ],
    
    "value_prop": [
        r"cut\s+through\s+(?:the\s+)?hype",
        r"remove\s+overwhelm",
        r"make\s+AI\s+clear,?\s+safe,?\s+and\s+usable",
        r"clarity,?\s+confidence,?\s+(?:and\s+)?capabilities",
    ],
    
    "positioning": [
        r"problems?\s+first,?\s+platforms?\s+second",
        r"build\s+literacy\s+before\s+capability",
        r"strategy\s+over\s+shopping\s+lists?",
        r"human-led\s+AI",
        r"governance\s+as\s+enabler",
    ],
}

# Framework number patterns
FRAMEWORK_PATTERNS = [
    # Numbered lists (e.g., "1. First step")
    r"^\s*(\d+)\.\s+",
    
    # "X steps" or "X dimensions" patterns
    r"(\d+)\s+(?:steps?|dimensions?|pillars?|phases?|principles?|categories?|actions?|factors?)",
    
    # Headers with numbers (e.g., "## 5 Key Principles")
    r"#{1,6}\s+(\d+)\s+",
]


def read_file(filepath: str) -> str:
    """Read content from file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def detect_anti_patterns(content: str) -> Dict[str, List[Tuple[str, str]]]:
    """
    Detect anti-patterns in content.
    Returns dict of category -> list of (pattern, matched_text) tuples.
    """
    findings = {}
    
    for category, patterns in ANTI_PATTERNS.items():
        matches = []
        for pattern in patterns:
            for match in re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE):
                matches.append((pattern, match.group(0)))
        
        if matches:
            findings[category] = matches
    
    return findings


def check_signature_phrases(content: str) -> Dict[str, bool]:
    """
    Check if GPS-AI signature phrases are present.
    Returns dict of category -> found (bool).
    """
    results = {}
    
    for category, phrases in SIGNATURE_PHRASES.items():
        found = any(re.search(phrase, content, re.IGNORECASE) for phrase in phrases)
        results[category] = found
    
    return results


def check_framework_numbers(content: str) -> Dict[str, List[int]]:
    """
    Extract framework numbers (e.g., 3, 5, 7) vs. even numbers (2, 4, 6, 8).
    Returns dict with 'odd' and 'even' lists.
    """
    numbers = {'odd': [], 'even': []}
    
    for pattern in FRAMEWORK_PATTERNS:
        for match in re.finditer(pattern, content, re.MULTILINE):
            num = int(match.group(1))
            if 2 <= num <= 8:  # Focus on typical framework sizes
                if num % 2 == 0:
                    numbers['even'].append(num)
                else:
                    numbers['odd'].append(num)
    
    return numbers


def validate_voice_tone(content: str, deliverable_type: str = None) -> Dict[str, any]:
    """
    Validate voice and tone based on deliverable type.
    Returns validation results.
    """
    results = {}
    
    # Check for third-person voice in marketing content
    if deliverable_type == 'marketing':
        # Count second-person pronouns
        you_count = len(re.findall(r'\byou(?:r|\'re|\'ve)?\b', content, re.IGNORECASE))
        total_words = len(content.split())
        
        # Calculate you-usage ratio
        you_ratio = you_count / total_words if total_words > 0 else 0
        
        # Marketing should minimize "you" usage (guideline: <2%)
        results['second_person_usage'] = {
            'count': you_count,
            'ratio': you_ratio,
            'acceptable': you_ratio < 0.02
        }
    
    # Check for business-first framing (business words vs. tech words)
    business_words = len(re.findall(
        r'\b(?:revenue|cost|efficiency|customer|value|profit|growth|risk|strategy|business|operational)\b',
        content, re.IGNORECASE
    ))
    
    tech_words = len(re.findall(
        r'\b(?:algorithm|neural|model|training|deployment|infrastructure|API|platform|cloud)\b',
        content, re.IGNORECASE
    ))
    
    results['business_focus'] = {
        'business_words': business_words,
        'tech_words': tech_words,
        'ratio': business_words / tech_words if tech_words > 0 else float('inf'),
        'business_first': business_words > tech_words * 2  # Should be 2:1 or better
    }
    
    return results


def generate_report(
    filepath: str,
    anti_patterns: Dict,
    signature_phrases: Dict,
    framework_numbers: Dict,
    voice_tone: Dict,
    deliverable_type: str = None
) -> str:
    """Generate validation report."""
    
    report = []
    report.append("=" * 70)
    report.append("GPS-AI CONTENT VALIDATION REPORT")
    report.append("=" * 70)
    report.append(f"\nFile: {filepath}")
    if deliverable_type:
        report.append(f"Deliverable Type: {deliverable_type.title()}")
    report.append("\n")
    
    # Overall Score
    total_score = 0
    max_score = 0
    
    # Anti-Patterns Section
    report.append("-" * 70)
    report.append("ANTI-PATTERNS CHECK")
    report.append("-" * 70)
    
    if anti_patterns:
        report.append("❌ VIOLATIONS DETECTED:\n")
        for category, matches in anti_patterns.items():
            report.append(f"  {category.upper().replace('_', ' ')}:")
            for pattern, matched_text in matches[:3]:  # Show first 3 matches
                report.append(f"    - '{matched_text}'")
            if len(matches) > 3:
                report.append(f"    ... and {len(matches) - 3} more")
            report.append("")
        max_score += 40
    else:
        report.append("✅ PASS: No anti-patterns detected")
        total_score += 40
        max_score += 40
    
    report.append("")
    
    # Signature Phrases Section
    report.append("-" * 70)
    report.append("GPS-AI SIGNATURE PHRASES CHECK")
    report.append("-" * 70)
    
    found_count = sum(1 for found in signature_phrases.values() if found)
    total_categories = len(signature_phrases)
    
    for category, found in signature_phrases.items():
        status = "✅" if found else "⚠️"
        report.append(f"{status} {category.replace('_', ' ').title()}: {'Found' if found else 'Missing'}")
    
    signature_score = (found_count / total_categories) * 20
    total_score += signature_score
    max_score += 20
    
    report.append(f"\nSignature Phrases Score: {found_count}/{total_categories} ({signature_score:.0f}/20 points)")
    report.append("")
    
    # Framework Numbers Section
    report.append("-" * 70)
    report.append("ODD-NUMBERED FRAMEWORKS CHECK")
    report.append("-" * 70)
    
    if framework_numbers['even']:
        report.append(f"⚠️  EVEN-NUMBERED frameworks detected: {sorted(set(framework_numbers['even']))}")
        report.append("    GPS-AI preference is odd-numbered frameworks (3, 5, 7)")
        framework_score = 10
    else:
        report.append("✅ PASS: Only odd-numbered frameworks used")
        framework_score = 20
    
    if framework_numbers['odd']:
        report.append(f"✅ Odd-numbered frameworks found: {sorted(set(framework_numbers['odd']))}")
    
    total_score += framework_score
    max_score += 20
    report.append("")
    
    # Voice and Tone Section
    report.append("-" * 70)
    report.append("VOICE AND TONE CHECK")
    report.append("-" * 70)
    
    if 'second_person_usage' in voice_tone:
        spu = voice_tone['second_person_usage']
        if spu['acceptable']:
            report.append(f"✅ Second-person usage: {spu['count']} instances ({spu['ratio']*100:.1f}%) - Acceptable for marketing")
            voice_score = 10
        else:
            report.append(f"⚠️  Second-person usage: {spu['count']} instances ({spu['ratio']*100:.1f}%) - High for marketing content")
            report.append("    Marketing content should primarily use third person")
            voice_score = 5
        max_score += 10
        total_score += voice_score
    
    bf = voice_tone['business_focus']
    if bf['business_first']:
        report.append(f"✅ Business-first framing: {bf['business_words']} business words vs. {bf['tech_words']} tech words")
        total_score += 10
    else:
        report.append(f"⚠️  Technology-heavy framing: {bf['business_words']} business words vs. {bf['tech_words']} tech words")
        report.append("    GPS-AI content should emphasize business outcomes over technology")
        total_score += 5
    max_score += 10
    
    report.append("")
    
    # Overall Score
    report.append("=" * 70)
    report.append("OVERALL VALIDATION SCORE")
    report.append("=" * 70)
    
    percentage = (total_score / max_score) * 100 if max_score > 0 else 0
    
    report.append(f"\nScore: {total_score:.0f}/{max_score} ({percentage:.0f}%)")
    
    if percentage >= 90:
        report.append("Grade: ✅ EXCELLENT - GPS-AI quality standards met")
    elif percentage >= 80:
        report.append("Grade: ✅ GOOD - Minor improvements recommended")
    elif percentage >= 70:
        report.append("Grade: ⚠️  ACCEPTABLE - Several improvements needed")
    else:
        report.append("Grade: ❌ NEEDS REVISION - Significant issues to address")
    
    report.append("\n")
    
    # Recommendations
    if anti_patterns or found_count < total_categories or framework_numbers['even']:
        report.append("-" * 70)
        report.append("RECOMMENDATIONS")
        report.append("-" * 70)
        report.append("")
        
        if anti_patterns:
            report.append("1. Remove anti-patterns:")
            for category in anti_patterns:
                report.append(f"   - Eliminate {category.replace('_', ' ')}")
        
        if found_count < total_categories:
            missing = [cat for cat, found in signature_phrases.items() if not found]
            report.append("\n2. Add GPS-AI signature phrases:")
            for cat in missing:
                report.append(f"   - Include {cat.replace('_', ' ')} positioning")
        
        if framework_numbers['even']:
            report.append("\n3. Restructure frameworks:")
            report.append("   - Convert even-numbered frameworks to odd-numbered (3, 5, 7)")
            report.append("   - Or provide justification for even-numbered structure")
        
        report.append("")
    
    report.append("=" * 70)
    
    return "\n".join(report)


def main():
    """Main validation function."""
    if len(sys.argv) < 2:
        print("Usage: python3 validate_gps_ai_content.py <file_path> [--deliverable-type TYPE]")
        print("\nDeliverable types: marketing, strategic, diagnostic, operational")
        sys.exit(1)
    
    filepath = sys.argv[1]
    
    # Parse deliverable type if provided
    deliverable_type = None
    if '--deliverable-type' in sys.argv:
        idx = sys.argv.index('--deliverable-type')
        if idx + 1 < len(sys.argv):
            deliverable_type = sys.argv[idx + 1].lower()
    
    # Validate file exists
    if not Path(filepath).exists():
        print(f"Error: File not found: {filepath}")
        sys.exit(1)
    
    # Read content
    content = read_file(filepath)
    
    # Run validations
    anti_patterns = detect_anti_patterns(content)
    signature_phrases = check_signature_phrases(content)
    framework_numbers = check_framework_numbers(content)
    voice_tone = validate_voice_tone(content, deliverable_type)
    
    # Generate and print report
    report = generate_report(
        filepath,
        anti_patterns,
        signature_phrases,
        framework_numbers,
        voice_tone,
        deliverable_type
    )
    
    print(report)
    
    # Exit code based on validation result
    if anti_patterns:
        sys.exit(1)  # Failed validation
    else:
        sys.exit(0)  # Passed validation


if __name__ == "__main__":
    main()
