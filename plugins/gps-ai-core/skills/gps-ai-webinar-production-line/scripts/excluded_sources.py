#!/usr/bin/env python3
"""
GPS-AI excluded-source register.

Sources on this list must not appear in any GPS-AI material: decks, documents,
HTML tools, emails, LinkedIn copy, video scripts or client deliverables. The
automated QA scripts import this module and fail any file that contains one.

Adding an entry is a deliberate act. Removing one requires evidence that the
original objection has been resolved, and the date and reason recorded.
"""

EXCLUDED = [
    {
        'id': 'mit-nanda-genai-divide-2025',
        'source': 'MIT NANDA, "The GenAI Divide: State of AI in Business 2025", 18 August 2025',
        'claim': 'Approximately 95% of enterprise generative AI pilots fail to produce meaningful results',
        'excluded_on': '2026-08-11',
        'reason': ('Debunked. The research and evidence base do not stand up to scrutiny. '
                   'Andrew Cooke, 11 August 2026.'),
        'scope': 'All GPS-AI material, all projects, permanently until formally reinstated',
        # Patterns are matched case-insensitively against the plain text of any deliverable.
        'patterns': [
            r'\bNANDA\b',
            r'GenAI Divide',
            r'95\s*%\s*of\s+(?:enterprise\s+)?(?:generative\s+)?AI',
            r'95\s*per\s*cent\s+of\s+(?:enterprise\s+)?(?:generative\s+)?AI',
            r'ninety[- ]five\s+per\s+cent\s+of\s+(?:enterprise\s+)?(?:generative\s+)?AI',
            r'95%\s+of\s+(?:AI\s+)?pilots',
        ],
    },
]

# Phrases that legitimately discuss the exclusion itself rather than repeating
# the claim. A file containing only these is not in breach.
ALLOWED_CONTEXT = [
    'excluded source',
    'excluded-source',
    'excluded on',
    'removed from the whole package',
    'do not reinstate',
    'blacklist',
    'must not appear',
    'debunked',
    'breach indicator',
    'match pattern',
    'also excluded by association',
    'search terms that indicate',
]

# The register and the QA machinery necessarily contain the terms they police.
# Scanning them is not a breach.
SELF_EXEMPT = (
    'excluded_sources.py',
    '05-excluded-sources.md',
    'gps-ai-excluded-sources-register.md',
    'qa_docx.py',
    'qa_pptx.py',
)


def scan(text, path=None):
    """Return a list of (entry_id, matched_text) for any breach in `text`.

    Pass `path` when scanning a file: the register and the QA scripts are
    exempt, since they must contain the terms they police.
    """
    import os, re
    if path and os.path.basename(path).lower() in SELF_EXEMPT:
        return []
    hits = []
    lowered = text.lower()
    for entry in EXCLUDED:
        for pat in entry['patterns']:
            for m in re.finditer(pat, text, re.I):
                # Allow a match that sits inside an explicit exclusion statement.
                window = lowered[max(0, m.start() - 320):m.end() + 320]
                if any(ctx in window for ctx in ALLOWED_CONTEXT):
                    continue
                hits.append((entry['id'], m.group(0)))
    return hits


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        for path in sys.argv[1:]:
            t = open(path, encoding='utf-8', errors='ignore').read()
            h = scan(t, path)
            print(f'{"BREACH" if h else "clean "}  {path}' + (f'  {h}' if h else ''))
    else:
        print('GPS-AI excluded sources:')
        for e in EXCLUDED:
            print(f"\n  {e['id']}")
            print(f"    Source:   {e['source']}")
            print(f"    Claim:    {e['claim']}")
            print(f"    Excluded: {e['excluded_on']} - {e['reason']}")
            print(f"    Scope:    {e['scope']}")
