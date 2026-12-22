#!/usr/bin/env python3
"""
GPS-AI Sector Briefing - page check (v2.0)

Checks a sector briefing page built from assets/legal-briefing-master.html
against references/05-qa-checklist.md: contact and calls to action, the
current email chooser, analytics, brand and responsive rules, the fixed
section structure, the bio (read from the contact skill; needs Node) and house style. It does not check the capture
function or deploy (netlify-diagnostic-app-builder owns those) or voice and
banned words (gps-ai-brand-qa).

Usage:
  python3 validate-briefing.py PAGE.html [--draft]

--draft allows bracketed placeholders ([verified statistic needed: ...],
[source needed: ...], [real anonymised client story]) so a draft can be checked before Andrew
fills them; without it, any placeholder fails the page.
Exit code 0 = every check passed.
"""
import argparse
import html as htmllib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

CONTACT_SKILL, STYLE_SKILL = 'gps-ai-contact-and-cta-standards', 'gps-ai-document-style-system'


def flat(text):
    """Line breaks and runs of spaces count as one space, so wrapping never matters."""
    return re.sub(r'\s+', ' ', text).strip()


def skill_roots():
    """Folders that may hold the GPS-AI skills, most specific first."""
    here = Path(__file__).resolve()
    roots = [Path(os.environ['GPSAI_SKILLS_ROOT'])] if os.environ.get('GPSAI_SKILLS_ROOT') else []
    roots.append(here.parents[2])  # this skill's skills folder
    synced = Path.home() / '.claude' / 'skills' / 'synced'
    if synced.is_dir():
        roots.extend(sorted(x for x in synced.iterdir() if x.is_dir()))
    return roots + [Path('/mnt/skills/user'), Path.home() / '.claude' / 'skills']


def copyright_default():
    """The copyright default from the contact skill's Section 1 (never typed in).
    Returns (line, problem), for example ('\u00a9 Andrew Cooke [year]', '')."""
    # The same folder the bio is read from (contact skill and bio.js together).
    skill = next((r / CONTACT_SKILL / 'SKILL.md' for r in skill_roots()
                  if (r / STYLE_SKILL / 'scripts' / 'bio.js').is_file() and (r / CONTACT_SKILL / 'SKILL.md').is_file()), None)
    if skill is None:
        return None, f'{STYLE_SKILL}/scripts/bio.js and {CONTACT_SKILL} not found together'
    m = re.search(r'^\| Copyright default[^|]*\| `([^`]+)` \|', skill.read_text(encoding='utf-8'), re.M)
    if not m or '[year]' not in m.group(1):
        return None, f'no "Copyright default" row with [year] in {CONTACT_SKILL} Section 1'
    return m.group(1), ''


def bio_forms():
    """The Long and Short forms, read now from the contact skill through bio.js
    (never typed in). Returns (long, short, problem); on a problem both are None."""
    node = shutil.which('node')
    if not node:
        return None, None, ('Node is not installed, so bio.js cannot run: run this in the Claude app\'s '
                            'workspace, or ask Claude to install Node')
    bio = next((r / STYLE_SKILL / 'scripts' / 'bio.js' for r in skill_roots()
                if (r / STYLE_SKILL / 'scripts' / 'bio.js').is_file() and (r / CONTACT_SKILL / 'SKILL.md').is_file()), None)
    if bio is None:
        return None, None, f'{STYLE_SKILL}/scripts/bio.js and {CONTACT_SKILL} not found together'
    js = ('const b = require(' + json.dumps(str(bio)) + ');'
          'process.stdout.write(JSON.stringify({source: b.source, long: b.oneLine("long"), short: b.oneLine("short")}));')
    try:
        r = subprocess.run([node, '-e', js], capture_output=True, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        return None, None, 'bio.js did not answer within 30 seconds'
    if r.returncode != 0:
        return None, None, 'bio.js failed: ' + r.stderr.strip()
    if r.stderr.strip():
        print('note from bio.js: ' + r.stderr.strip(), file=sys.stderr)
    d = json.loads(r.stdout)
    if d.get('source') != 'contact skill':
        return None, None, 'bio.js fell back to its spare copies'
    esc = lambda t: flat(htmllib.escape(t, quote=False))
    return esc(d['long']), esc(d['short']), ''


PRINT_DARK = ['.hero', '.argument-block', '.reg-banner', '.transform-block', '.andrew-block', '.cta-box',
              '.site-footer', '.matrix-table th', '.acc-num']   # dark areas of the master (Reference 02, Section 3, item 11)
PRINT_SINGLE = {'.acc-num', '.matrix-table th'}   # no children: their own colour rule is enough


def print_dark_missing(html):
    """Dark areas the print block leaves dark. Each must be hidden (display:none), or get a white
    background and black text on everything inside it (or on itself, for a single element)."""
    blocks = re.findall(r'@media\s*print\s*\{(.*?)\n\}', html, re.S)
    rules = []
    for b in blocks:
        for sel, decl in re.findall(r'([^{}]+)\{([^{}]*)\}', b):
            rules.append(([s.strip() for s in sel.split(',')], decl.replace(' ', '').lower()))
    def has(selector, pattern):
        return any(selector in sels and re.search(pattern, decl) for sels, decl in rules)
    white = r'background(?:-color)?:(?:#fff\b|#ffffff|white|var\(--white\))'
    black = r'(?<![-\w])color:(?:#000\b|#000000|black)'
    missing = []
    for d in PRINT_DARK:
        if has(d, r'display:none'):
            continue
        inside = has(d, black) if d in PRINT_SINGLE else has(d + ' *', black)
        if not (has(d, white) and inside):
            missing.append(d)
    return missing


SECTOR_AREAS = re.compile(r'\.(?:hero|archetype-|transform-|cta-|reg-)')   # on the sector colour or a gradient into it: solid white only


WHITE_ALPHA = re.compile(r'(?<![-\w])color\s*:\s*(?:rgba?\(\s*255[\s,]+255[\s,]+255\s*[,/]\s*([0-9.]+)(%?)\s*\)'
                         r'|#(?:fff|ffffff)([0-9a-f]{1,2})\b)', re.I)


def css_rules(html):
    """(selector, declarations) for every rule in the page's style blocks and style attributes,
    with comments removed and @media and @supports wrappers opened up."""
    css = '\n'.join(re.findall(r'(?is)<style[^>]*>(.*?)</style>', html))
    css = re.sub(r'(?s)/\*.*?\*/', '', css)
    css = re.sub(r'@(?:media|supports)[^{]*\{', '', css)
    rules = [(sel.strip(), body) for sel, body in re.findall(r'([^{}]*)\{([^{}]*)\}', css)]
    for tag, body in re.findall(r'(?is)<(\w+)[^>]*?\sstyle="([^"]*)"', html):
        rules.append((f'inline style on <{tag}>', body))
    return rules


def see_through_white(html):
    """(selector, strength) for every rule that colours text see-through white (design system Section 4)."""
    out = []
    for sel, body in css_rules(html):
        for m in WHITE_ALPHA.finditer(body):
            if m.group(3):
                h = m.group(3)
                a = int(h * 2 if len(h) == 1 else h, 16) / 255
            else:
                a = float(m.group(1)) / (100 if m.group(2) else 1)
            if a < 1:
                out.append((sel, a))
    return out


def focus_ring_ok(html):
    """The design system's focus ring (components 8.11): navy outline with a white band, and no amber ring."""
    rules = [(s, b.replace(' ', '').lower()) for s, b in css_rules(html) if ':focus' in s]
    good = any('outline:3pxsolidvar(--navy)' in b and 'box-shadow:0003pxvar(--white)' in b
               for s, b in rules if ':focus-visible' in s)
    amber = any(re.search(r'(?:outline(?:-color)?|box-shadow):[^;]*(?:--amber|#f5a623)', b) for s, b in rules)
    return good and not amber


def faint_white_text(html):
    """Rules that give text see-through white below .82 (design system Section 4), or any
    see-through white or amber text on the sector colour or a navy-to-sector gradient (the gradient rule).
    Separator dots (classes ending -sep) are decoration, not text (brand QA E9)."""
    bad = []
    for sel, a in see_through_white(html):
        parts = [x.strip() for x in sel.split(',') if not re.search(r'-sep\b', x)]
        if parts and (a < 0.82 or any(SECTOR_AREAS.search(x) for x in parts)):
            bad.append(', '.join(parts))
    for sel, body in css_rules(html):   # amber labels on the sector colour or its gradients (decoration in ::before and ::after is not text)
        parts = [x.strip() for x in sel.split(',') if SECTOR_AREAS.search(x) and '::' not in x]
        if parts and re.search(r'(?<![-\w])color\s*:\s*(?:var\(--amber\)|#f5a623)', body, re.I):
            bad.append(', '.join(parts) + ' (amber)')
    return bad


def visible_prose(html):
    prose = re.sub(r'(?s)<style>.*?</style>|<script.*?</script>|<!--.*?-->', '', html)
    prose = re.sub(r'style="[^"]*"', '', prose)
    return re.sub(r'<[^>]+>', ' ', prose)


def check(html, draft=False):
    results = []

    def chk(ok, label, detail=''):
        results.append((bool(ok), label, detail))

    head = html[:html.find('</head>')] if '</head>' in html else ''
    prose = visible_prose(html)
    count = lambda cls: len(re.findall(r'class="%s"' % cls, html))

    # Contact and calls to action (gps-ai-contact-and-cta-standards)
    chk('andrew.cooke@business-gps.com.au' in html, 'email address present')
    n_cal = html.count('calendly.com/growth-and-profit/gps-ai-discovery-session')
    chk(n_cal >= 5, 'booking link present (5 or more)', f'{n_cal} found')
    links = re.findall(r'href="(https://calendly\.com/[^"]*)"', html)
    links += re.findall(r'const CALENDLY\s*=\s*[^;]*', html)
    no_utm = [l for l in links if 'utm_campaign=' not in l]
    chk(links and not no_utm, 'every booking link carries a UTM campaign', f'{len(no_utm)} without')
    chk('gps-ai.com.au' in html, 'website present')
    chk('href="mailto:' not in html, 'no bare mailto links')
    chk(html.count('openEmail(') >= 3, 'openEmail() used (3 or more)')
    chk(('30-minute' in html or '30-Minute' in html) and re.search(r'(45|90)-?\s?minute', html, re.I) is None,
        '30-minute sessions only')
    chk('id="email-overlay"' in html and 'class="email-opt"' in html and 'id="emailModal"' not in html,
        'current email chooser (contact standards Reference 02)')

    # Analytics, brand and responsive (gps-ai-html-design-system)
    chk('G-M5GSBDZSF5' in head and 'googletagmanager.com/gtag/js' in head, 'GA4 in head')
    chk('wzp681748c' in head and 'clarity.ms/tag/' in head, 'Clarity in head')
    chk('family=Barlow' in head and re.search(r"family=I[n]ter|'I[n]ter'", html) is None, 'Barlow only')
    chk('--navy:#1F3864' in html.replace(' ', '') and '--sector:' in html, 'design-system tokens plus --sector')
    chk('lang="en-AU"' in html, 'lang="en-AU"')
    for bp in ['max-width:768px', 'max-width:480px', '@mediaprint']:
        chk(bp in html.replace(' ', ''), f'responsive block: {bp}')
    chk(re.search(r'hover:\s*none', html) is not None, 'touch block (hover: none)')
    chk(re.search(r':(?:hover|active|focus(?:-visible|-within)?)[^{}]*\{[^}]*opacity', html) is None,
        'no hover, tap or focus state fades with opacity (design system Section 4, responsive 7.10)')
    chk('overflow-x:clip' in html.replace(' ', '') and 'overflow-x:hidden' not in html.replace(' ', ''),
        'overflow-x clip, never hidden (responsive 7.7)')
    missing = print_dark_missing(html)
    chk(not missing, 'print turns dark areas black on white (responsive 7.12)', ', '.join(missing))
    chk(focus_ring_ok(html), 'focus ring: navy with white band, never amber (design system components 8.11)')
    faint = faint_white_text(html)
    chk(not faint, 'white text: .82 or more on navy; solid white, never see-through or amber, on the sector colour and its gradients (design system Section 4)',
        ', '.join(faint))
    chk("gtag('event','diag_result'" in html.replace(' ', ''), 'diagnostic result event')

    # Fixed structure (references/02-building-from-the-master.md)
    chk('hero-badge' in html and 'hero-cred-strip' in html, 'hero badge and credential strip')
    chk(count('archetype-item') == 3, 'three archetypes')
    chk('how-to-use' in html and '<ol' not in html.split('how-to-use', 1)[-1][:400], 'how-to-use is one paragraph')
    chk(count('stat-card') == 6, 'six stat cards', f'{count("stat-card")} found')
    chk('argument-block' in html, 'argument block')
    chk(count('reg-card') == 4, 'four regulatory cards')
    chk(len(re.findall(r'showSwot\(', html)) >= 4 and count('swot-item') == 16, 'SWOT: four tabs, 16 items')
    chk(count('client-impl-card') == 3, 'three client cards')
    chk('matrix-table' in html and len(re.findall(r'<tr>', html)) >= 7, 'matrix with 6 or more rows')
    chk(count('acc-item') + count('acc-item open') == 5, 'five imperatives')
    chk(count('diag-q') == 5 and all(x in html for x in ['diagUrgent', 'diagReview', 'diagGood']),
        'diagnostic: 5 questions, 3 bands')
    chk(count('transform-marker') == 4, 'four transformation decisions')
    chk(count('next-step-card') == 4, 'four next steps')
    chk('qualifying firms' not in html.lower(), 'no "qualifying firms" qualifier')

    # Bio and claims (D22): Long form in the author block, Short form in the hero
    # strip, each whole and as the contact skill has them now; no badges.
    long_f, short_f, problem = bio_forms()
    if problem:
        chk(False, 'bio forms read from the contact skill', problem)
    else:
        page = flat(html)
        i = page.find('<div class="andrew-block"')
        j = page.find('</section>', i)
        block = page[i:j] if i >= 0 and j > i else ''
        chk(page.count(long_f) == 1 and long_f in block,
            'author block carries the Long form, whole and current')
        m = re.search(r'<div class="hero-cred-strip"[^>]*>(.*?)</div>', page)
        strip = m.group(1) if m else ''
        chk(short_f in strip, 'hero credential strip carries the Short form, whole and current')
    chk('class="cred-badge' not in html, 'no credential badges')
    banned = [r'ASIC\s+Aligned', r'only\s+global\s+AI\s+Management', r'one\s+of\s+the\s+few', r'rare\s+in\s+Australia']
    hits = [b for b in banned if re.search(b, html)]
    chk(not hits, 'no unsourced bio claims', ', '.join(hits))

    # Copyright line: the contact skill's copyright default, exactly, with
    # the year of the page's date label (Andrew, 13 Nov 2026).
    line, problem = copyright_default()
    if problem:
        chk(False, 'copyright line read from the contact skill', problem)
    else:
        y = re.search(r'class="header-tag">[^<]*?\b(20\d\d)\b', html)
        fc = re.search(r'<div class="footer-copy">(.*?)(?:<br|</div>)', html, re.S)
        first = flat(fc.group(1)) if fc else ''
        want = line.replace('[year]', y.group(1)) if y else None
        ok = want is not None and first in (want, htmllib.escape(want, quote=False).replace('\u00a9', '&copy;'))
        chk(ok, 'footer copyright line is the copyright default, with the page year', f'found "{first}"')

    # Capture form, page side only
    if 'capture-wrap' in html or '<form' in html:
        chk('Australian Privacy Act 1988 and the Spam Act 2003' in html,
            'trust line under the form (gps-ai-html-design-system wording)')

    # House style
    dashes = len(re.findall('&mdash;|&ndash;|[\u2013\u2014]', prose))
    chk(dashes == 0, 'hyphens, not dashes (visible text)', f'{dashes} found')
    us = re.findall(r'\b\w*(?:analyz|organiz|prioritiz|behavior|favor|color)\w*\b|\bprogram\b|\bcenter\b', prose)
    chk(not us, 'British English (visible text)', ', '.join(sorted(set(us))[:6]))
    if not draft:
        ph = re.findall(r'\[(?:verified statistic needed|source needed|real anonymised client story)[^\]]*\]', prose)
        chk(not ph, 'no placeholders left', f'{len(ph)} found')
    return results


def main():
    ap = argparse.ArgumentParser(description='GPS-AI sector briefing page check')
    ap.add_argument('page')
    ap.add_argument('--draft', action='store_true', help='allow bracketed placeholders')
    a = ap.parse_args()
    html = Path(a.page).read_text(encoding='utf-8', errors='ignore')
    results = check(html, a.draft)
    for ok, label, detail in results:
        print(f"  {'PASS' if ok else 'FAIL'}  {label}" + (f'  ({detail})' if detail and not ok else ''))
    passed = sum(ok for ok, _, _ in results)
    print(f'\n{passed}/{len(results)} checks passed: ' + ('READY for brand QA' if passed == len(results) else 'fix the failures above'))
    sys.exit(0 if passed == len(results) else 1)


if __name__ == '__main__':
    main()
