#!/usr/bin/env python3
"""
validate_audit.py - Production Dossier audit checker for the Course Audit Analyser.

Reads a Production Dossier markdown file, parses item statuses using the machine-readable
status codes defined in SKILL.md section 4.3, and produces a completion report.

Status codes (must appear in dossier as: | Item Name | MISS |  or similar table format):
  DONE  - complete and deployment-ready
  WIP   - in progress
  PLAN  - planned but not started
  MISS  - missing (required, not planned)
  GAP   - not yet considered
  REV   - needs revision
  DESC  - described but not reviewed

Usage:
  python validate_audit.py <dossier.md> [--format FORMAT] [--strict]

Arguments:
  dossier.md        Path to the Production Dossier markdown file
  --format FORMAT   Course format: video | vet | sms | workshop | hybrid (optional)
  --strict          Exit with code 1 if any MISS or GAP items exist

Examples:
  python validate_audit.py production-dossier.md
  python validate_audit.py production-dossier.md --format video --strict
"""

import sys
import re
import argparse
from pathlib import Path
from collections import Counter

# Status codes and their display labels
STATUS_CODES = {
    'DONE': 'Complete',
    'WIP':  'In progress',
    'PLAN': 'Planned',
    'MISS': 'Missing (launch-blocking)',
    'GAP':  'Gap (not yet considered)',
    'REV':  'Needs revision',
    'DESC': 'Described, not reviewed',
}

# Launch-blocking statuses
BLOCKING_STATUSES = {'MISS', 'GAP'}

# Required sections that a well-formed Production Dossier should contain
REQUIRED_SECTIONS = [
    'course',
    'audience',
    'outcome',
    'format',
    'platform',
    'stage',
]


def parse_table_rows(text):
    """
    Extract rows from markdown tables. Returns list of dicts with 'item' and 'status' keys.
    Looks for table rows where one cell contains a known status code.
    """
    rows = []
    # Match markdown table rows: | col | col | col | ...
    table_row_pattern = re.compile(r'^\|(.+)\|$', re.MULTILINE)

    for match in table_row_pattern.finditer(text):
        cells = [c.strip() for c in match.group(1).split('|')]
        # Skip header and separator rows
        if any(re.match(r'^[-:]+$', c) for c in cells):
            continue
        # Find a cell that is a status code
        status_cell = None
        status_code = None
        item_cell = None
        for i, cell in enumerate(cells):
            if cell.upper() in STATUS_CODES:
                status_code = cell.upper()
                status_cell = i
                # Item is typically the cell before the status
                if i > 0:
                    item_cell = cells[i - 1]
                break
        if status_code and item_cell:
            rows.append({
                'item': item_cell,
                'status': status_code,
                'raw': match.group(0),
            })
    return rows


def check_required_sections(text):
    """Check that the dossier contains key identity fields."""
    results = []
    for section in REQUIRED_SECTIONS:
        # Look for the keyword as a heading, bold, or label (case-insensitive)
        pattern = re.compile(
            r'(^#{1,4}\s.*' + re.escape(section) + r'|'
            r'\*\*' + re.escape(section) + r'\*\*|'
            r'\b' + re.escape(section) + r'\s*:)',
            re.IGNORECASE | re.MULTILINE
        )
        found = bool(pattern.search(text))
        results.append((f'Contains "{section}" field', found,
                        '' if found else f'"{section}" not found in dossier'))
    return results


def check_audit_date(text):
    """Check that an audit date is recorded."""
    date_pattern = re.compile(
        r'(audit.{0,20}date|last.{0,10}audit|reviewed|date.{0,10}audit)',
        re.IGNORECASE
    )
    found = bool(date_pattern.search(text))
    return [('Audit date recorded', found,
             '' if found else 'No audit date found — add after each audit run')]


def check_stage_recorded(text):
    """Check that a production stage is recorded."""
    stage_pattern = re.compile(
        r'(scoping|architecture|content|assessment|packaging|launch.ready|production stage)',
        re.IGNORECASE
    )
    found = bool(stage_pattern.search(text))
    return [('Production stage recorded', found,
             '' if found else 'No production stage found')]


def check_completion_estimate(text):
    """Check that a completion percentage is recorded."""
    pct_pattern = re.compile(r'\b(\d{1,3})\s*%', re.IGNORECASE)
    found = bool(pct_pattern.search(text))
    return [('Completion estimate (%) recorded', found,
             '' if found else 'No completion percentage found — add overall completion estimate')]


def summarise_statuses(rows):
    """Count items by status and identify blockers."""
    counts = Counter(row['status'] for row in rows)
    total = len(rows)
    done = counts.get('DONE', 0)
    blockers = [r for r in rows if r['status'] in BLOCKING_STATUSES]
    completion_pct = round((done / total * 100), 1) if total > 0 else 0.0
    return counts, total, done, blockers, completion_pct


def format_status_report(counts, total, done, blockers, completion_pct):
    """Format the status summary for display."""
    lines = []
    lines.append(f'\nSTATUS SUMMARY ({total} items tracked)')
    lines.append('-' * 40)
    for code, label in STATUS_CODES.items():
        count = counts.get(code, 0)
        if count > 0:
            bar = '#' * count
            lines.append(f'  {code:4}  {label:30}  {count:3}  {bar}')
    lines.append('-' * 40)
    lines.append(f'  Completion estimate: {done}/{total} items DONE ({completion_pct}%)')

    if blockers:
        lines.append(f'\nLAUNCH-BLOCKING ITEMS ({len(blockers)}):')
        for b in blockers:
            lines.append(f'  [{b["status"]}]  {b["item"]}')
    else:
        lines.append('\n  No launch-blocking gaps detected in tracked items.')

    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser(
        description='Validate a Production Dossier against the Course Audit Analyser standards.'
    )
    ap.add_argument('dossier', help='Path to the Production Dossier markdown file')
    ap.add_argument('--format', dest='course_format',
                    choices=['video', 'vet', 'sms', 'workshop', 'hybrid'],
                    help='Course format (optional — for format-specific notes)')
    ap.add_argument('--strict', action='store_true',
                    help='Exit with code 1 if any MISS or GAP items exist')
    args = ap.parse_args()

    dossier_path = Path(args.dossier)
    if not dossier_path.exists():
        print(f'ERROR: Dossier file not found: {dossier_path}')
        sys.exit(1)

    text = dossier_path.read_text(encoding='utf-8')
    print(f'\nDOSSIER AUDIT VALIDATION')
    print(f'File: {dossier_path}')
    if args.course_format:
        print(f'Format: {args.course_format}')
    print('=' * 50)

    # --- Structural checks ---
    all_results = []
    all_results += check_required_sections(text)
    all_results += check_audit_date(text)
    all_results += check_stage_recorded(text)
    all_results += check_completion_estimate(text)

    print('\nSTRUCTURAL CHECKS')
    print('-' * 40)
    failed = 0
    for name, ok, detail in all_results:
        if not ok:
            failed += 1
        status_str = '[ok]' if ok else '[X] '
        detail_str = f' - {detail}' if detail else ''
        print(f'  {status_str}  {name}{detail_str}')

    # --- Status item scan ---
    rows = parse_table_rows(text)
    print(f'\nITEM SCAN: found {len(rows)} status-coded items in dossier tables')

    if rows:
        counts, total, done, blockers, completion_pct = summarise_statuses(rows)
        print(format_status_report(counts, total, done, blockers, completion_pct))
        structural_failures = failed
        blocking_count = len(blockers)
    else:
        print('  No machine-readable status codes found.')
        print('  Use status codes DONE / WIP / PLAN / MISS / GAP / REV / DESC in table cells.')
        structural_failures = failed
        blocking_count = 0

    # --- Format-specific notes ---
    if args.course_format == 'video':
        print('\nFORMAT NOTE (self-paced video):')
        print('  Each module requires 8 artefacts. Check blueprint-video.md definition of done.')
        print('  Module 0 orientation suite and progressive action log are course-level required.')
    elif args.course_format == 'vet':
        print('\nFORMAT NOTE (VET-aligned):')
        print('  Hard gates: course document analysed, volume of learning justified, mapping complete, legislation checked.')
        print('  Check assessment tools against the 2025 Standards with rto-compliance-checker.')
    elif args.course_format == 'sms':
        print('\nFORMAT NOTE (SMS micro-course):')
        print('  Day 0 intake flow, all day scripts, nudge flows, and COMPLETE message are required.')
        print('  Emotional arc review is required before pilot launch.')
    elif args.course_format == 'workshop':
        print('\nFORMAT NOTE (workshop/webinar):')
        print('  Facilitator guide, slide deck, and participant workbook are required before delivery.')
        print('  Registration and confirmation emails must be live before promotion begins.')
    elif args.course_format == 'hybrid':
        print('\nFORMAT NOTE (hybrid):')
        print('  Video spine must meet the full 8-artefact per-module standard.')
        print('  Live components require facilitator readiness and platform-readiness checks.')

    # --- Final result ---
    print('\n' + '=' * 50)
    total_failures = structural_failures

    if args.strict and blocking_count > 0:
        total_failures += blocking_count
        print(f'RESULT: FAIL ({structural_failures} structural checks failed, '
              f'{blocking_count} launch-blocking gaps)')
        sys.exit(1)
    elif total_failures > 0:
        print(f'RESULT: WARNINGS ({total_failures} checks need attention)')
        sys.exit(0)
    else:
        if rows:
            print(f'RESULT: PASS — Dossier is well-formed. '
                  f'Completion: {done}/{total} items ({completion_pct}%)')
        else:
            print('RESULT: PASS (structural checks only — no status-coded items found)')
        sys.exit(0)


if __name__ == '__main__':
    main()
