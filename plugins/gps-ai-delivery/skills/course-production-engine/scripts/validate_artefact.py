#!/usr/bin/env python3
"""
validate_artefact.py - programmatic validation checks for course production engine artefacts.

Always runs:
  - banned-character check (em-dash, en-dash, curly quotes)
  - frontmatter checks if the file has YAML frontmatter (parses, name valid, description <= 1024)
  - no bare mailto link

Optional:
  --require "s1||s2"   required substrings (structural completeness)
  --brand BRANDPACK     check that no 6-hex colour outside the brand palette appears

Usage:
  python validate_artefact.py <file> [--brand BRANDPACK] [--require "s1||s2"] [--type TYPE]

Exit code 0 if all checks pass, 1 otherwise.
"""
import sys
import re
import argparse

try:
    import yaml
except ImportError:
    yaml = None

DESC_LIMIT = 1024
NAME_LIMIT = 64
BANNED = {
    'em-dash (U+2014)': '\u2014',
    'en-dash (U+2013)': '\u2013',
    'left curly quote (U+2018)': '\u2018',
    'right curly quote (U+2019)': '\u2019',
    'left curly double-quote (U+201C)': '\u201C',
    'right curly double-quote (U+201D)': '\u201D',
}


def check_banned(text):
    results = []
    for label, ch in BANNED.items():
        n = text.count(ch)
        results.append(('no ' + label, n == 0, '' if n == 0 else 'found %d' % n))
    return results


def split_frontmatter(text):
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.S)
    if not m:
        return None, text
    return m.group(1), m.group(2)


def check_frontmatter(fm_text):
    results = []
    if yaml is None:
        return [('YAML library available', False, 'pyyaml not installed')]
    try:
        fm = yaml.safe_load(fm_text)
        results.append(('frontmatter YAML parses', True, ''))
    except Exception as e:
        return [('frontmatter YAML parses', False, str(e))]
    if not isinstance(fm, dict):
        return results + [('frontmatter is a mapping', False, 'not a mapping')]
    name = fm.get('name', '') or ''
    desc = fm.get('description', '') or ''
    results.append(('name present', bool(name), '' if name else 'missing'))
    if name:
        ok = bool(re.fullmatch(r'[a-z0-9-]+', name))
        results.append(('name format (lowercase, digits, hyphen)', ok, '' if ok else repr(name)))
        results.append(('name length <= %d' % NAME_LIMIT, len(name) <= NAME_LIMIT, 'len %d' % len(name)))
    results.append(('description present', bool(desc), '' if desc else 'missing'))
    if desc:
        ok = len(desc) <= DESC_LIMIT
        results.append(('description length <= %d' % DESC_LIMIT, ok,
                        'len %d (margin %d)' % (len(desc), DESC_LIMIT - len(desc))))
    return results


def check_no_bare_mailto(text):
    n = len(re.findall(r'mailto:\S', text))
    return [('no bare mailto link', n == 0, '' if n == 0 else 'found %d' % n)]


def check_required(text, required):
    results = []
    for s in required:
        s = s.strip()
        if not s:
            continue
        present = s in text
        results.append(('required present: ' + s[:40], present, '' if present else 'missing'))
    return results


def brand_palette(brand_text):
    palette = set()
    if yaml is None:
        return palette
    for b in re.findall(r'```yaml\n(.*?)```', brand_text, re.S):
        try:
            d = yaml.safe_load(b) or {}
            cols = (d.get('brand') or {}).get('colours') or {}
            for v in cols.values():
                if isinstance(v, str) and re.fullmatch(r'[0-9A-Fa-f]{6}', v):
                    palette.add(v.upper())
        except Exception:
            pass
    return palette


def check_brand_colours(text, brand_text):
    palette = brand_palette(brand_text)
    if not palette:
        return [('brand palette parsed from brand pack', False, 'no colours found')]
    found = set(m.upper() for m in re.findall(r'(?<![0-9A-Za-z])#?([0-9A-Fa-f]{6})(?![0-9A-Za-z])', text))
    off = sorted(c for c in found if c not in palette)
    return [('no off-brand 6-hex colours', len(off) == 0, '' if not off else 'off-brand: ' + ', '.join(off))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--brand')
    ap.add_argument('--require', default='')
    ap.add_argument('--type', default='')
    args = ap.parse_args()

    text = open(args.file, encoding='utf-8').read()
    results = []
    results += check_banned(text)
    fm_text, _ = split_frontmatter(text)
    if fm_text is not None:
        results += check_frontmatter(fm_text)
    results += check_no_bare_mailto(text)
    if args.require:
        results += check_required(text, args.require.split('||'))
    if args.brand:
        results += check_brand_colours(text, open(args.brand, encoding='utf-8').read())

    print('Validation: %s' % args.file)
    failed = 0
    for name, ok, detail in results:
        if not ok:
            failed += 1
        print('  %s %s%s' % ('[ok]' if ok else '[X]', name, (' - ' + detail) if detail else ''))
    print('RESULT: %s (%d checks, %d failed)' % ('PASS' if failed == 0 else 'FAIL', len(results), failed))
    sys.exit(0 if failed == 0 else 1)


if __name__ == '__main__':
    main()
