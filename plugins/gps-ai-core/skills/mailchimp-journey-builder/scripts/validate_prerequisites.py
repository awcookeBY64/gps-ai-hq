#!/usr/bin/env python3
"""
validate_prerequisites.py - Mailchimp Journey Builder skill

Takes a Journey configuration JSON file (see assets/journey-config.json
for the template) and returns a category-by-category READY/BLOCKED
status report matching the format in references/01-prerequisites.md §3.

Usage:
    python scripts/validate_prerequisites.py --config path/to/config.json
    python scripts/validate_prerequisites.py --template    # print JSON template
    python scripts/validate_prerequisites.py --help

Exit code 0 = all categories READY or explicitly OUT-OF-SCOPE.
Exit code 1 = at least one BLOCKED category.
Exit code 2 = invalid config file.

Stdlib-only. No external dependencies.
"""

import argparse
import json
import sys
import re
from pathlib import Path

# GPS-AI canonical constants - single source of truth lives in
# references/06-gps-ai-defaults.md §1
GPS_AI = {
    'list_id':       '26ac9983ae',
    'server':        'us6',
    'newsletter_tag': 'ai-business-newsletter',
    'calendly_url':  'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
    'andrew_email':  'andrew.cooke@business-gps.com.au',
}


def category_result(name, status, notes=None):
    return {'category': name, 'status': status, 'notes': notes or []}


def validate_strategic(cfg):
    notes = []
    issues = []
    if not cfg.get('purpose') or len(cfg.get('purpose', '')) < 20:
        issues.append('purpose missing or too vague (<20 chars)')
    if not cfg.get('target_contact'):
        issues.append('target_contact not defined')
    if not cfg.get('success_metric'):
        issues.append('success_metric not defined')
    if not cfg.get('exit_condition'):
        issues.append('exit_condition not defined')
    status = 'BLOCKED' if issues else 'READY'
    return category_result('1. Strategic decisions', status, issues)


def validate_upstream(cfg):
    issues = []
    upstream = cfg.get('upstream', {})
    if not upstream.get('mechanism'):
        issues.append('upstream mechanism not identified')
    if upstream.get('mechanism') == 'netlify_function':
        fn = upstream.get('netlify', {})
        if not fn.get('deployed'):
            issues.append('Netlify function not confirmed deployed')
        # 'mc_api_key_set' is the old config key name, still accepted
        if not fn.get('mailchimp_api_key_set', fn.get('mc_api_key_set')):
            issues.append('MAILCHIMP_API_KEY env var not confirmed set')
        if not fn.get('three_step_pattern_verified'):
            issues.append('three-step Mailchimp pattern not verified in subscribe.js')
        # Pattern 4 (email order, 18 Dec 2026): welcome-hold at sign-up instead of the newsletter tag
        if not (fn.get('newsletter_tag_in_applytags') or fn.get('welcome_hold_in_applytags')):
            issues.append(f'{GPS_AI["newsletter_tag"]} (or welcome-hold, Pattern 4) not confirmed in applyTags array')
    return category_result('2. Upstream capture', 'BLOCKED' if issues else 'READY', issues)


def validate_audience(cfg):
    issues = []
    aud = cfg.get('audience', {})
    if aud.get('id') != GPS_AI['list_id'] and not cfg.get('non_gps_ai'):
        issues.append(f'audience ID should be {GPS_AI["list_id"]} for GPS-AI builds '
                      f'(got: {aud.get("id")!r})')
    required_fields = aud.get('merge_fields', [])
    if 'EMAIL' not in required_fields:
        issues.append('EMAIL merge field not listed')
    if 'FNAME' not in required_fields:
        issues.append('FNAME merge field not listed')
    tags_created = aud.get('tags_pre_created', [])
    if GPS_AI['newsletter_tag'] not in tags_created:
        issues.append(f'{GPS_AI["newsletter_tag"]} tag not confirmed pre-created')
    if not cfg.get('trigger_tag'):
        issues.append('trigger_tag not specified')
    elif cfg['trigger_tag'] not in tags_created:
        issues.append(f'trigger tag {cfg["trigger_tag"]!r} not confirmed pre-created')
    # Naming convention check
    for t in tags_created:
        if t != t.lower():
            issues.append(f"tag {t!r} contains uppercase (convention: lowercase only)")
        if '_' in t or ' ' in t:
            issues.append(f"tag {t!r} uses underscore or space (convention: hyphens only)")
    return category_result('3. Mailchimp audience', 'BLOCKED' if issues else 'READY', issues)


def validate_sending(cfg):
    issues = []
    s = cfg.get('sending', {})
    if not s.get('spf_verified'):
        issues.append('SPF not confirmed verified')
    if not s.get('dkim_verified'):
        issues.append('DKIM not confirmed verified')
    if not s.get('dmarc_set'):
        issues.append('DMARC policy not confirmed set')
    if not s.get('from_name'):
        issues.append('from_name not set')
    if not s.get('from_email'):
        issues.append('from_email not set')
    if not s.get('physical_address_in_audience'):
        issues.append('physical mailing address not confirmed in audience settings')
    return category_result('4. Sending infrastructure', 'BLOCKED' if issues else 'READY', issues)


def validate_content(cfg):
    issues = []
    emails = cfg.get('emails', [])
    if not emails:
        issues.append('no emails defined')
        return category_result('5. Content', 'BLOCKED', issues)
    for i, e in enumerate(emails, 1):
        if not e.get('subject'):
            issues.append(f'Email {i}: subject missing')
        elif len(e['subject']) > 60:
            issues.append(f'Email {i}: subject >60 chars (target ≤50 for mobile)')
        if not e.get('preview_text'):
            issues.append(f'Email {i}: preview_text missing')
        elif len(e['preview_text']) > 100:
            issues.append(f'Email {i}: preview_text >100 chars (target ≤90)')
        if not e.get('body_drafted'):
            issues.append(f'Email {i}: body_drafted not confirmed')
        if not e.get('merge_tag_fallback_applied'):
            issues.append(f'Email {i}: IF/ELSE fallback for FNAME not confirmed')
    return category_result('5. Content', 'BLOCKED' if issues else 'READY', issues)


def validate_sequencing(cfg):
    issues = []
    seq = cfg.get('sequencing', {})
    if not seq.get('email_count'):
        issues.append('email_count not set')
    if not seq.get('wait_between'):
        issues.append('wait_between not set')
    if seq.get('first_email_schedule') != 'Every day as soon as possible':
        issues.append('first_email_schedule should be "Every day as soon as possible"')
    return category_result('6. Sequencing', 'BLOCKED' if issues else 'READY', issues)


def validate_analytics(cfg):
    issues = []
    a = cfg.get('analytics', {})
    if not a.get('ga4_measurement_id'):
        issues.append('GA4 measurement ID not provided (mark OUT if accepting Option A)')
    if not a.get('utm_campaign'):
        issues.append('utm_campaign not defined')
    if a.get('utm_campaign') and not re.match(r'^[a-z0-9-]+$', a['utm_campaign']):
        issues.append(f'utm_campaign {a["utm_campaign"]!r} uses non-lowercase-hyphen chars')
    if not a.get('utm_term'):
        issues.append('utm_term not defined')
    utm_contents = a.get('utm_content_per_email', [])
    email_count = cfg.get('sequencing', {}).get('email_count', 0)
    if len(utm_contents) != email_count:
        issues.append(f'utm_content_per_email has {len(utm_contents)} values, expected {email_count}')
    return category_result('7. Analytics', 'BLOCKED' if issues else 'READY', issues)


def validate_compliance(cfg):
    issues = []
    c = cfg.get('compliance', {})
    if not c.get('consent_basis'):
        issues.append('consent_basis not documented')
    if not c.get('region'):
        issues.append('regional compliance (AU/US/EU/CA) not specified')
    return category_result('8. Compliance', 'BLOCKED' if issues else 'READY', issues)


def validate_brand(cfg):
    issues = []
    if cfg.get('non_gps_ai'):
        return category_result('9. Brand assets', 'OUT-OF-SCOPE', ['non-GPS-AI build'])
    b = cfg.get('brand', {})
    if not b.get('andrew_credentials_ready'):
        issues.append("Andrew's sign-off not confirmed (scripts/fill_signoff.py --print)")
    if not b.get('logo_uploaded'):
        issues.append('logo not confirmed uploaded to Mailchimp')
    return category_result('9. Brand assets', 'BLOCKED' if issues else 'READY', issues)


def validate_testing(cfg):
    issues = []
    t = cfg.get('testing', {})
    if not t.get('test_email_ready'):
        issues.append('clean test email not confirmed ready')
    if not t.get('observation_windows_ready'):
        issues.append('observation windows (logs, Mailchimp, inbox) not confirmed open')
    return category_result('10. Testing infrastructure', 'BLOCKED' if issues else 'READY', issues)


VALIDATORS = [
    validate_strategic,
    validate_upstream,
    validate_audience,
    validate_sending,
    validate_content,
    validate_sequencing,
    validate_analytics,
    validate_compliance,
    validate_brand,
    validate_testing,
]


def render_report(journey_name, results):
    lines = []
    lines.append(f"PREREQUISITES AUDIT - {journey_name}")
    lines.append("=" * 60)
    for r in results:
        symbol = {'READY': '✓', 'BLOCKED': '✗', 'OUT-OF-SCOPE': '○'}[r['status']]
        lines.append(f"{symbol} {r['category']:32s} [{r['status']}]")
        for note in r['notes']:
            lines.append(f"    → {note}")
    lines.append("")
    blocked = [r for r in results if r['status'] == 'BLOCKED']
    out_of_scope = [r for r in results if r['status'] == 'OUT-OF-SCOPE']
    lines.append(f"BLOCKERS: {len(blocked)}")
    for r in blocked:
        lines.append(f"  - {r['category']}")
    lines.append(f"OUT-OF-SCOPE: {len(out_of_scope)}")
    for r in out_of_scope:
        lines.append(f"  - {r['category']}")
    lines.append("")
    gate = 'PROCEED' if not blocked else 'STOP - resolve blockers'
    lines.append(f"GATE: {gate}")
    return "\n".join(lines), len(blocked) == 0


def print_template():
    template = {
        "journey_name": "Strategy Health Check - 3-email follow-up (v1)",
        "purpose": "Convert SHC completers into booked discovery sessions",
        "target_contact": "Contacts who complete the 28-question diagnostic",
        "success_metric": "Discovery sessions booked per month",
        "exit_condition": "Complete all 3 emails OR book Calendly session",
        "non_gps_ai": False,
        "trigger_tag": "source-strategy-health-check",
        "upstream": {
            "mechanism": "netlify_function",
            "netlify": {
                "deployed": True,
                "mailchimp_api_key_set": True,
                "three_step_pattern_verified": True,
                "newsletter_tag_in_applytags": True
            }
        },
        "audience": {
            "id": "26ac9983ae",
            "merge_fields": ["EMAIL", "FNAME", "SCORE", "BAND"],
            "tags_pre_created": [
                "source-strategy-health-check",
                "shc-band-good", "shc-band-weak", "shc-band-poor", "shc-band-bad",
                "ai-business-newsletter"
            ]
        },
        "sending": {
            "spf_verified": True,
            "dkim_verified": True,
            "dmarc_set": True,
            "from_name": "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)",
            "from_email": "andrew.cooke@business-gps.com.au",
            "physical_address_in_audience": True
        },
        "emails": [
            {"subject": "Your score isn't the point (here's what is)",
             "preview_text": "What Rumelt saw that most strategy consultants miss.",
             "body_drafted": True, "merge_tag_fallback_applied": True},
            {"subject": "The strategy mistake I see in 8 out of 10 plans",
             "preview_text": "It's not what you think. And it's the cheapest thing to fix.",
             "body_drafted": True, "merge_tag_fallback_applied": True},
            {"subject": "Last note from me - worth 30 minutes?",
             "preview_text": "Direct ask. No follow-up sequence after this one.",
             "body_drafted": True, "merge_tag_fallback_applied": True}
        ],
        "sequencing": {
            "email_count": 3,
            "wait_between": "1 week",
            "first_email_schedule": "Every day as soon as possible"
        },
        "analytics": {
            "ga4_measurement_id": "G-XXXXXXXXXX",
            "utm_campaign": "strategy-health-check-followup",
            "utm_term": "shc",
            "utm_content_per_email": [
                "email-1-reframe",
                "email-2-diagnosis-trap",
                "email-3-direct-ask"
            ]
        },
        "compliance": {
            "consent_basis": "Single opt-in via diagnostic form",
            "region": "AU"
        },
        "brand": {
            "andrew_credentials_ready": True,
            "logo_uploaded": True
        },
        "testing": {
            "test_email_ready": True,
            "observation_windows_ready": True
        }
    }
    print(json.dumps(template, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--config', help='Path to journey config JSON file')
    parser.add_argument('--template', action='store_true',
                        help='Print blank config template and exit')
    args = parser.parse_args()

    if args.template:
        print_template()
        return 0

    if not args.config:
        parser.print_help()
        return 2

    cfg_path = Path(args.config)
    if not cfg_path.exists():
        print(f"ERROR: config file not found: {cfg_path}", file=sys.stderr)
        return 2
    try:
        cfg = json.loads(cfg_path.read_text())
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON in {cfg_path}: {e}", file=sys.stderr)
        return 2

    results = [v(cfg) for v in VALIDATORS]
    report, passed = render_report(cfg.get('journey_name', 'Unnamed Journey'), results)
    print(report)
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())
