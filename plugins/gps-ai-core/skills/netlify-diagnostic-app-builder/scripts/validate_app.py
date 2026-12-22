#!/usr/bin/env python3
"""GPS-AI Netlify app validator - v4.0 (8 October 2026).

Automated checks from references/05-qa-rubric.md. Check IDs match the rubric.

Usage (any combination of files; give what exists):
  python3 validate_app.py --html index.html --sub netlify/functions/subscribe.js \
      --toml netlify.toml [--extra-html thank-you.html] [--functions netlify/functions/get-report.js] \
      [--zip deploy.zip]
  --sub is for functions that call Mailchimp; --functions for any other function files.

Exit code 0 = no P1 failures (P2 warnings may remain); 1 = at least one P1 failure;
2 = a file could not be read.
"""
import argparse, re, sys, zipfile, os

GA4 = 'G-M5GSBDZSF5'
CLARITY = 'wzp681748c'
CSP_NEED = {
    'script-src': ['https://www.googletagmanager.com', 'https://www.google-analytics.com', 'https://www.clarity.ms'],
    'connect-src': ['https://www.google-analytics.com', 'https://analytics.google.com',
                    'https://region1.google-analytics.com', 'https://www.clarity.ms', 'https://c.bing.com'],
    'img-src': ['https://www.google-analytics.com', 'https://www.clarity.ms'],
}

results = []  # (id, severity, ok, message)


_label = ''


def check(cid, sev, ok, msg):
    if cid.startswith('S') and _label:
        msg = f'{msg} [{_label}]'
    results.append((cid, sev, bool(ok), msg))


def read(path):
    try:
        with open(path, encoding='utf-8') as f:
            return f.read()
    except OSError as e:
        print(f'Cannot read {path}: {e}')
        sys.exit(2)


def html_checks(html, label, main=True, function_names=None):
    tag = '' if main else f' ({label})'
    check('H1', 'P1', GA4 in html, f'GA4 measurement ID {GA4} present{tag}')
    check('H2', 'P1', CLARITY in html, f'Microsoft Clarity project {CLARITY} present{tag}')
    check('H3', 'P1', not re.search(r'href=["\']mailto:', html, re.I),
          f'no bare mailto: links - email links use openEmail(){tag}')
    if not main:
        return
    endpoints = re.findall(r'/\.netlify/functions/([A-Za-z0-9_-]+)', html)
    if function_names is not None:
        missing = sorted(set(e for e in endpoints if e not in function_names))
        check('H4', 'P1', endpoints and not missing,
              'form calls a function that exists' + (f' - missing: {", ".join(missing)}' if missing else
                                                     ('' if endpoints else ' - no /.netlify/functions/ call found')))
    check('H5', 'P2', '_redirects' not in html, 'no _redirects reference (redirects live in netlify.toml)')
    bad_open = [m for m in re.findall(r'window\.open\(([^)]*)\)', html) if '_blank' in m and 'noopener' not in m]
    check('H6', 'P2', not bad_open, "window.open(..., '_blank') passes 'noopener,noreferrer'")
    check('H7', 'P2', 'progress_pct' not in html, 'progressPct (camelCase), not progress_pct')
    check('H8', 'P2', not re.search(r'\.style\.color\s*=\s*info\.color', html), 'badge colour uses a design token, not info.color')
    check('H9', 'P2', not re.search(r'id=["\']r-email-notice["\'][^>]*class=["\'][^"\']*\bshow\b|class=["\'][^"\']*\bshow\b[^>]*id=["\']r-email-notice["\']', html),
          'r-email-notice is not hard-coded with class "show"')
    check('H10', 'P2', 'startFresh(' not in html, 'one freshStart() function, no startFresh() wrapper')
    check('H11', 'P2', re.search(r':root\s*{[^}]*--navy', html, re.S) and not re.search(r'var\(--(primary|accent|text|bg|border)\)', html),
          ':root token block uses current names (--navy, --teal...), no deprecated --primary/--accent/--text/--bg/--border')
    check('H12', 'P2', 'Barlow' in html, 'Barlow font loaded')
    cal = re.findall(r'href=["\'](https://calendly\.com/[^"\']*)', html)
    check('H14', 'P2', all('utm_source=' in c for c in cal), 'every Calendly link in an href carries utm tags' + ('' if cal else ' (no Calendly href found - check how the CTA builds its link)'))
    check('H18', 'P2', 'counter(pages)' not in html, 'print CSS uses counter(page) only, not counter(pages)')
    keys = sorted(set(re.findall(r'localStorage\.(?:get|set|remove)Item\(\s*[\'"`]([^\'"`]+)', html)))
    if keys:
        print('  info: localStorage keys used (must be unique in the series - rubric M5):', ', '.join(keys))


def strip_js_comments(js):
    js = re.sub(r'/\*.*?\*/', '', js, flags=re.S)
    return re.sub(r'(?m)^\s*//.*$', '', js)


HTTP_WORDS = {'Content-Type', 'Retry-After', 'Content-Security-Policy', 'X-Frame-Options', 'Cache-Control', 'User-Agent'}


def sub_checks(js, label=''):
    js = strip_js_comments(js)
    global _label
    _label = label
    handler_at = js.find('exports.handler')
    crypto_at = js.find("require('crypto')") if "require('crypto')" in js else js.find('require("crypto")')
    check('S1', 'P1', crypto_at != -1 and (handler_at == -1 or crypto_at < handler_at), "require('crypto') at top level, outside the handler")
    envs_ok = all(f'process.env.{v}' in js for v in ('MAILCHIMP_API_KEY', 'MAILCHIMP_LIST_ID', 'MAILCHIMP_DC'))
    check('S2', 'P1', envs_ok and 'MC_API_KEY' not in js, 'env vars are exactly MAILCHIMP_API_KEY, MAILCHIMP_LIST_ID, MAILCHIMP_DC (no MC_API_KEY)')
    hard = re.search(r'[\'"][0-9a-f]{10}[\'"]', js)
    fallback = re.search(r'process\.env\.MAILCHIMP_[A-Z_]+\s*\|\|', js)
    check('S3', 'P1', not hard and not fallback, 'no hard-coded audience ID and no fallback value after process.env')
    check('S4', 'P1', '/tags' in js, 'tags applied through the /members/{hash}/tags endpoint')
    put_with_tags = False
    for m in re.finditer(r"method:\s*['\"]PUT['\"]", js):
        window = js[max(0, m.start() - 600): m.start() + 600]
        if re.search(r'email_address[^;]{0,400}\btags\b', window, re.S):
            put_with_tags = True
    check('S5', 'P1', not put_with_tags, 'no tags field inside a PUT member body (Mailchimp ignores it silently)')
    post_with_tags = False
    for m in re.finditer(r"method:\s*['\"]POST['\"]", js):
        window = js[max(0, m.start() - 600): m.start() + 600]
        if re.search(r'email_address[^;]{0,400}\btags\b', window, re.S):
            post_with_tags = True
    if post_with_tags:
        check('S15', 'P2', '/tags' in js and 'Member Exists' in js, 'tags in a POST member body are also applied through /tags for returning contacts (never rely on body tags alone)')
    uses_put = bool(re.search(r"method:\s*['\"]PUT['\"]", js))
    post_with_exists = 'Member Exists' in js
    check('S6', 'P2', uses_put or post_with_exists, 'member upsert uses PUT (or POST with a Member Exists branch that updates and re-tags)')
    check('S7', 'P1', not re.search(r'status\s*[!=]==?\s*200\b', js), 'Mailchimp responses tested with res.ok, never status === 200 (the tags call returns 204)')
    check('S8', 'P1', 'archived' in js and re.search(r"method:\s*['\"]PATCH['\"]", js), 'archived contacts re-subscribed with an explicit PATCH (keyword check - confirm by reading)')
    resub = re.search(r"method:\s*['\"]PATCH['\"][^;]{0,300}status['\"]?\s*:\s*['\"]subscribed", js, re.S)
    check('S9', 'P1', not resub or 'unsubscribed' in js, 'unsubscribed contacts are never re-subscribed (Spam Act 2003) (keyword check - confirm by reading)')
    check('S10', 'P1', all(w in js for w in ('title', 'detail', 'errors')), 'Mailchimp error body (title, detail, errors) logged on failure, not just the status (keyword check - confirm by reading)')
    check('S11', 'P2', 'ORGNAME' not in js, 'organisation stored in COMPANY, not ORGNAME')
    bare = re.search(r'[\'"](SCORE|TIER)[\'"]', js) or re.search(r'[\s{,](SCORE|TIER)\s*:', js)
    check('S12', 'P1', not bare, 'result merge fields namespaced ({APPCODE}SCORE/{APPCODE}TIER), never bare SCORE/TIER')
    if re.search(r'band|tier', js, re.I) and '/tags' in js:
        check('S13', 'P2', 'inactive' in js, 'band or tier tags exclusive: current active, every other one inactive (keyword check - confirm by reading)')
    strings = re.findall(r'[\'"`]([A-Za-z0-9]+(?:-[A-Za-z0-9]*)+)[\'"`$]', js)
    bad = sorted({s for s in strings if s not in HTTP_WORDS and not s.startswith(('http', 'MAILCHIMP')) and s != s.lower()})
    check('S14', 'P2', not bad, 'tag names lowercase-hyphenated' + (f' - fix: {", ".join(bad)}' if bad else ''))
    if 'exp-' in js:
        check('S16', 'P2', 'inactive' in js, 'experiment tags cleared (inactive) before the chosen one is applied')


def toml_checks(toml):
    check('T1', 'P1', re.search(r'node_bundler\s*=\s*"esbuild"', toml) and 'zisi' not in toml, 'node_bundler = "esbuild" (never zisi)')
    csp = re.search(r'Content-Security-Policy\s*=\s*"""(.*?)"""', toml, re.S) or re.search(r'Content-Security-Policy\s*=\s*"([^"]*)"', toml)
    if not csp:
        check('T2', 'P1', False, 'Content-Security-Policy header present with analytics domains')
    else:
        text = ' '.join(csp.group(1).split())
        missing = []
        for directive, domains in CSP_NEED.items():
            m = re.search(directive + r'([^;]*)', text)
            have = m.group(1) if m else ''
            missing += [f'{directive} {d}' for d in domains if d not in have]
        check('T2', 'P1', not missing, 'CSP allows GA4 and Clarity' + (f' - missing: {"; ".join(missing)}' if missing else ''))
        check('T3', 'P1', 'api.mailchimp.com' not in text, 'api.mailchimp.com not in the CSP (Mailchimp is called server-side)')
    check('T4', 'P2', re.search(r'for\s*=\s*"/"', toml), 'separate headers block for "/" (no stale page after a redeploy)')


def zip_checks(path, function_names):
    try:
        names = zipfile.ZipFile(path).namelist()
    except (OSError, zipfile.BadZipFile) as e:
        print(f'Cannot open zip {path}: {e}')
        sys.exit(2)
    check('Z1', 'P1', 'netlify.toml' in names and 'index.html' in names, 'netlify.toml and index.html at the root of the zip, not in a subfolder')
    md = [n for n in names if n.lower().endswith('.md')]
    check('Z2', 'P1', not md, 'no .md files in the zip' + (f' - remove: {", ".join(md)}' if md else ''))
    funcs = [n for n in names if n.startswith('netlify/functions/') and n.endswith(('.js', '.mjs', '.mts', '.ts'))]
    check('Z3', 'P1', funcs, 'function file(s) inside netlify/functions/')
    check('Z4', 'P2', '_redirects' not in names, 'no _redirects file')
    junk = [n for n in names if os.path.basename(n) in ('.DS_Store', 'Thumbs.db') or '__MACOSX' in n or n.endswith('.env')]
    check('Z5', 'P1', not junk, 'no stray system files or .env files' + (f' - remove: {", ".join(junk)}' if junk else ''))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--html'); ap.add_argument('--extra-html', action='append', default=[])
    ap.add_argument('--sub', action='append', default=[], help='function file(s) that call Mailchimp; repeat for several')
    ap.add_argument('--functions', action='append', default=[], help='other function files (no Mailchimp checks); repeat for several')
    ap.add_argument('--toml'); ap.add_argument('--zip')
    a = ap.parse_args()
    if not any([a.html, a.sub, a.functions, a.toml, a.zip]):
        ap.print_help(); sys.exit(2)
    allf = a.sub + a.functions
    fnames = {os.path.splitext(os.path.basename(s))[0] for s in allf} if allf else None
    if a.html:
        html_checks(read(a.html), a.html, True, fnames)
    for x in a.extra_html:
        html_checks(read(x), x, False)
    for s in a.sub:
        sub_checks(read(s), os.path.basename(s) if len(a.sub) > 1 else '')
    if a.toml:
        toml_checks(read(a.toml))
    if a.zip:
        zip_checks(a.zip, fnames)

    p1 = [r for r in results if not r[2] and r[1] == 'P1']
    p2 = [r for r in results if not r[2] and r[1] == 'P2']
    for cid, sev, ok, msg in results:
        print(f'{"PASS" if ok else "FAIL"} {cid:<4} {sev}  {msg}')
    print(f'\n{len(results)} checks: {len(results) - len(p1) - len(p2)} passed, {len(p1)} P1 failures, {len(p2)} P2 warnings')
    print('Manual checks still to do: see references/05-qa-rubric.md (M1-M9).')
    sys.exit(1 if p1 else 0)


if __name__ == '__main__':
    main()
