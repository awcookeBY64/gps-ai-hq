#!/usr/bin/env python3
"""
generate_kickoff.py - Mailchimp Journey Builder skill

Generates a filled kick-off worksheet markdown file from intake answers
provided via JSON or command-line flags. Use at the start of Mode A to
capture user decisions in a reusable format.

Usage:
    python scripts/generate_kickoff.py --from-json intake.json
    python scripts/generate_kickoff.py --journey-name "X" --purpose "Y" ...
    python scripts/generate_kickoff.py --help

Output goes to stdout by default, or to --output path if specified.
"""

import argparse
import json
import sys
from pathlib import Path

TEMPLATE = """# Journey Kick-Off - {journey_name}

**Date drafted:** {date}
**Drafted by:** {drafter}

---

## Purpose (one sentence)

{purpose}

## Target contact

**Who enters:** {who_enters}
**Who does NOT enter:** {who_does_not_enter}

## Success metrics

**Primary:** {primary_metric}
**Target value:** {primary_target}
**Secondary:** {secondary_metrics}

## Trigger mechanism

**Upstream source:** {upstream_source}
**Audience ID:** {audience_id}
**Trigger tag (exact spelling):** `{trigger_tag}`

## Sequence shape

**Number of emails:** {email_count}
**Timing between:** {wait_between}
**First email schedule:** {first_schedule}

## Conversion point

**Primary CTA destination:** {cta_destination}
**Primary CTA copy:** {cta_copy}

## Exit condition

{exit_condition}

## UTM scheme

- `utm_source`   = `{utm_source}`
- `utm_medium`   = `{utm_medium}`
- `utm_campaign` = `{utm_campaign}`
- `utm_term`     = `{utm_term}`
- `utm_content`  = per email: {utm_content_list}

## Newsletter tag pattern

{newsletter_pattern}

## Compliance basis

{compliance_basis}

## Blockers

{blockers}

---

**Next step:** run `python scripts/validate_prerequisites.py --config [config.json]`
to verify all 10 prerequisite categories are READY before starting the build.
"""

DEFAULTS = {
    'drafter': 'Andrew Cooke',
    'audience_id': '26ac9983ae',
    'upstream_source': 'Netlify function (subscribe.js)',
    'email_count': 3,
    'wait_between': '1 week',
    'first_schedule': 'Every day as soon as possible',
    'cta_destination': 'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
    'cta_copy': 'Book a Discovery Session →',
    'utm_source': 'mailchimp',
    'utm_medium': 'email',
    'newsletter_pattern': 'Pattern 1 - applied by upstream subscribe.js function',
    'compliance_basis': 'Single opt-in via form (Australian Spam Act 2003)',
    'blockers': 'None',
    'secondary_metrics': 'Open rate Email 1, click rate to Calendly Email 2',
    'primary_target': 'Not yet set',
    'who_does_not_enter': 'Contacts already tagged converted-discovery-booked',
    'exit_condition': 'Complete all 3 emails (consider goal-based exit on Calendly visit)',
}


def render(data):
    from datetime import date
    merged = dict(DEFAULTS)
    merged.update({k: v for k, v in data.items() if v is not None})
    merged.setdefault('date', date.today().isoformat())

    # Format UTM content list
    uc = merged.get('utm_content_per_email', [])
    if uc:
        merged['utm_content_list'] = ', '.join(f'`{c}`' for c in uc)
    else:
        merged['utm_content_list'] = '(to be set per email)'

    # Fill missing required fields with placeholders
    required = ['journey_name', 'purpose', 'who_enters', 'primary_metric',
                'trigger_tag', 'utm_campaign', 'utm_term']
    for r in required:
        if r not in merged or not merged[r]:
            merged[r] = f'[TODO: {r}]'

    return TEMPLATE.format(**merged)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--from-json', help='Load intake data from a JSON file')
    parser.add_argument('--journey-name')
    parser.add_argument('--purpose')
    parser.add_argument('--who-enters')
    parser.add_argument('--primary-metric')
    parser.add_argument('--trigger-tag')
    parser.add_argument('--utm-campaign')
    parser.add_argument('--utm-term')
    parser.add_argument('--output', '-o', help='Write to file instead of stdout')
    args = parser.parse_args()

    data = {}
    if args.from_json:
        data.update(json.loads(Path(args.from_json).read_text()))
    # Override from flags
    for flag in ['journey_name', 'purpose', 'who_enters', 'primary_metric',
                 'trigger_tag', 'utm_campaign', 'utm_term']:
        v = getattr(args, flag, None)
        if v is not None:
            data[flag] = v

    if not data:
        parser.print_help()
        print("\nNo input provided - supply --from-json or CLI flags.", file=sys.stderr)
        return 2

    output = render(data)
    if args.output:
        Path(args.output).write_text(output)
        print(f"Wrote kick-off worksheet to {args.output}", file=sys.stderr)
    else:
        print(output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
