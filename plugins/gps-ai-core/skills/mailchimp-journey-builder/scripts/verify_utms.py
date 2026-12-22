#!/usr/bin/env python3
"""
verify_utms.py - Mailchimp Journey Builder skill

Takes a URL (typically copied from a received test email's CTA link)
and verifies all 5 expected UTM parameters are present and non-empty.
Reports format matches references/04-testing-protocol.md §4.

Usage:
    python scripts/verify_utms.py "https://calendly.com/...?utm_source=..."
    python scripts/verify_utms.py --help
    python scripts/verify_utms.py --expected-campaign strategy-health-check-followup "<url>"

Exit code 0 = all 5 UTM parameters present and valid.
Exit code 1 = one or more UTMs missing or empty.
Exit code 2 = invalid URL or usage error.

Stdlib-only.
"""

import argparse
import sys
from urllib.parse import urlparse, parse_qs

REQUIRED_UTMS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content']

# Expected canonical values for GPS-AI Journeys (from references/06-gps-ai-defaults.md §6)
EXPECTED_SOURCE = 'mailchimp'
EXPECTED_MEDIUM = 'email'


def check_url(url, expected_campaign=None, expected_term=None):
    issues = []
    warnings = []

    try:
        parsed = urlparse(url)
    except Exception as e:
        return [f"URL parse failed: {e}"], [], {}

    if not parsed.scheme or not parsed.netloc:
        return [f"URL missing scheme or netloc: {url!r}"], [], {}

    qs = parse_qs(parsed.query)
    found = {k: v[0] if v else '' for k, v in qs.items()}

    for utm in REQUIRED_UTMS:
        if utm not in found:
            issues.append(f"missing: {utm}")
        elif not found[utm]:
            issues.append(f"empty: {utm}")

    if found.get('utm_source') and found['utm_source'] != EXPECTED_SOURCE:
        warnings.append(f"utm_source={found['utm_source']!r}, expected {EXPECTED_SOURCE!r}")
    if found.get('utm_medium') and found['utm_medium'] != EXPECTED_MEDIUM:
        warnings.append(f"utm_medium={found['utm_medium']!r}, expected {EXPECTED_MEDIUM!r}")

    if expected_campaign and found.get('utm_campaign') != expected_campaign:
        issues.append(f"utm_campaign={found.get('utm_campaign')!r}, expected {expected_campaign!r}")
    if expected_term and found.get('utm_term') != expected_term:
        issues.append(f"utm_term={found.get('utm_term')!r}, expected {expected_term!r}")

    import re
    if found.get('utm_campaign') and not re.match(r'^[a-z0-9-]+$', found['utm_campaign']):
        warnings.append(f"utm_campaign {found['utm_campaign']!r} not lowercase-hyphens only")
    if found.get('utm_content') and not re.match(r'^[a-z0-9-]+$', found['utm_content']):
        warnings.append(f"utm_content {found['utm_content']!r} not lowercase-hyphens only")

    return issues, warnings, found


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('url', nargs='?', help='URL to check (typically copied from email CTA)')
    parser.add_argument('--expected-campaign',
                        help='Fail if utm_campaign does not match this value exactly')
    parser.add_argument('--expected-term',
                        help='Fail if utm_term does not match this value exactly')
    args = parser.parse_args()

    if not args.url:
        parser.print_help()
        return 2

    issues, warnings, found = check_url(
        args.url, args.expected_campaign, args.expected_term
    )

    print("UTM VERIFICATION")
    print("=" * 50)
    for utm in REQUIRED_UTMS:
        v = found.get(utm, '(missing)')
        symbol = '✓' if v and v != '(missing)' else '✗'
        print(f"  {symbol} {utm:15s} = {v}")
    print()

    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  ⚠ {w}")
        print()

    if issues:
        print("ISSUES:")
        for i in issues:
            print(f"  ✗ {i}")
        print()
        print("VERDICT: FAIL")
        return 1

    print("VERDICT: PASS - all 5 UTM parameters present and valid")
    return 0


if __name__ == '__main__':
    sys.exit(main())
