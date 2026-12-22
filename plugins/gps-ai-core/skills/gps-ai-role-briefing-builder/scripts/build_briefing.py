#!/usr/bin/env python3
"""
GPS-AI Role Briefing Builder - v3.5 build + QA engine
=====================================================
The canonical file (assets/it-manager-ai-briefing.html, template v3.4) is the
LITERAL template. This script works on named content regions inside it:

  build    render a role page: canonical boilerplate + role content from JSON
  extract  pull a page's role content back out into JSON (reverse-engineering)
  selftest extract the canonical -> rebuild -> must be byte-identical, then QA

Because build and extract are exact inverses over the same region map, every
generated page is guaranteed byte-identical to the canonical except for the
accent trio and role content. Run selftest after any edit to the canonical
or this script.

USAGE
  python3 build_briefing.py build <role-content.json> --out DIR
  python3 build_briefing.py extract <page.html> <out.json>
  python3 build_briefing.py selftest

A page is only done when QA prints PASS. Assign the accent trio in
references/role-registry.md first, then copy it into the JSON.
"""
import json, re, os, sys, argparse, shutil, subprocess, html as htmllib
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
CANONICAL = os.path.normpath(os.path.join(HERE, '..', 'assets', 'it-manager-ai-briefing.html'))

# ------------------------------------------------------------------ renderers / parsers
RISK_LABEL = {'high': 'HIGH', 'med': 'MED', 'low': 'LOW'}

def p_list_li(s):  return re.findall(r'<li>(.*?)</li>', s)
def r_list_li(v):  return ''.join(f'<li>{x}</li>' for x in v)

def p_stats(s):
    return [list(t) for t in re.findall(r'<div class="stat"><div class="stat-num">(.*?)</div><div class="stat-label">(.*?)</div><div class="stat-source">(.*?)</div></div>', s)]
def r_stats(v):
    return ''.join(f'<div class="stat"><div class="stat-num">{n}</div><div class="stat-label">{l}</div><div class="stat-source">{src}</div></div>' for n, l, src in v)

def p_research(s):
    return [list(t) for t in re.findall(r'<div class="research-card"><h3>(.*?)</h3><p>(.*?)</p></div>', s)]
def r_research(v):
    return ''.join(f'<div class="research-card"><h3>{h}</h3><p>{p}</p></div>' for h, p in v)

def p_selfcheck(s):
    return re.findall(r'<label class="check-item"><input type="checkbox" onchange="scScore\(\)"> (.*?)</label>', s)
def r_selfcheck(v):
    return '\n      '.join(f'<label class="check-item"><input type="checkbox" onchange="scScore()"> {x}</label>' for x in v)

def p_help(s):
    return [list(t)[1:] for t in re.findall(r'<div class="help-step"><div class="step-num">(\d+)</div><div class="step-body"><h3>(.*?)</h3><p>(.*?)</p></div></div>', s)]
def r_help(v):
    return ''.join(f'<div class="help-step"><div class="step-num">{i+1}</div><div class="step-body"><h3>{h}</h3><p>{p}</p></div></div>' for i, (h, p) in enumerate(v))

def p_mandate(s):
    return [list(t) for t in re.findall(r'<div class="mandate-item"><strong>(.*?)</strong> (.*?)</div>', s)]
def r_mandate(v):
    return ''.join(f'<div class="mandate-item"><strong>{a}</strong> {b}</div>' for a, b in v)
def r_mandate_nl(v):
    return '\n      '.join(f'<div class="mandate-item"><strong>{a}</strong> {b}</div>' for a, b in v)

def p_qw(s):
    return [list(t) for t in re.findall(r'<div class="qw-card"><h3>(.*?)</h3><p>(.*?)</p><span class="qw-time">(.*?)</span></div>', s)]
def r_qw(v):
    return '\n      '.join(f'<div class="qw-card"><h3>{h}</h3><p>{p}</p><span class="qw-time">{t}</span></div>' for h, p, t in v)

def p_imp(s):
    return [list(t)[1:] for t in re.findall(r'<div class="imp-item"><span class="imp-num">(\d+)</span><div class="imp-body"><h3>(.*?)</h3><p>(.*?)</p></div></div>', s)]
def r_imp(v):
    return ''.join(f'<div class="imp-item"><span class="imp-num">{i+1}</span><div class="imp-body"><h3>{h}</h3><p>{p}</p></div></div>' for i, (h, p) in enumerate(v))

def p_scen(s):
    return [list(t) for t in re.findall(r'<div class="scenario-card"><div class="year">(.*?)</div><h3>(.*?)</h3><p>(.*?)</p><div class="planning-q">(.*?)</div></div>', s)]
def r_scen(v):
    return ''.join(f'<div class="scenario-card"><div class="year">{y}</div><h3>{h}</h3><p>{p}</p><div class="planning-q">{q}</div></div>' for y, h, p, q in v)

def p_leave(s):
    return [list(t) for t in re.findall(r'<div class="leave-card"><strong>(.*?)</strong>(.*?)</div>', s)]
def r_leave(v):
    return '\n      '.join(f'<div class="leave-card"><strong>{a}</strong>{b}</div>' for a, b in v)

def p_thead(s):
    return re.findall(r'<th scope="col">(.*?)</th>', s)
def r_thead(v):
    return '<tr>' + ''.join(f'<th scope="col">{x}</th>' for x in v) + '</tr>'

def p_rows(s):
    out = []
    for tool, use, surf, risk, lbl, action in re.findall(
            r'<tr><td><strong>(.*?)</strong><br>(.*?)</td><td>(.*?)</td><td class="risk-(high|med|low)">(HIGH|MED|LOW)</td><td>(.*?)</td></tr>', s):
        out.append([tool, use, surf, risk, action])
    return out
def r_rows(v):
    return '\n          '.join(
        f'<tr><td><strong>{tool}</strong><br>{use}</td><td>{surf}</td><td class="risk-{risk}">{RISK_LABEL[risk]}</td><td>{action}</td></tr>'
        for tool, use, surf, risk, action in v)

def p_next(s):
    return [list(t) for t in re.findall(r'<div class="next-step-card"><h4>(.*?)</h4><p>(.*?)</p></div>', s)]
def r_next(v):
    return ''.join(f'<div class="next-step-card"><h4>{h}</h4><p>{p}</p></div>' for h, p in v)

def p_faq(s):
    out = []
    for fid, q, a in re.findall(r'<div class="acc-item"(?: id="(.*?)")?><button class="acc-btn" onclick="toggleAcc\(this\)" aria-expanded="false">(.*?)</button><div class="acc-body"><div class="acc-body-inner">(.*?)</div></div></div>', s):
        out.append([q, a, fid] if fid else [q, a])
    return out
def r_faq(v):
    items = []
    for it in v:
        q, a = it[0], it[1]
        fid = f' id="{it[2]}"' if len(it) > 2 and it[2] else ''
        items.append(f'<div class="acc-item"{fid}><button class="acc-btn" onclick="toggleAcc(this)" aria-expanded="false">{q}</button><div class="acc-body"><div class="acc-body-inner">{a}</div></div></div>')
    return '\n    '.join(items)

# ------------------------------------------------------------------ region map (document order)
# (key, start_anchor, end_anchor, parser, renderer)  parser/renderer None => raw string
S = '\U0001F4AA'; W = '\u26A0\uFE0F'; O = '\U0001F4A1'; T = '\u26A1'
REGIONS = [
    ('title',            '<title>', '</title>', None, None),
    ('meta',             '<meta name="description" content="', '">', None, None),
    ('a',                '--role:', ';', None, None),
    ('am',               '--role-mid:', ';', None, None),
    ('al',               '--role-lt:', ';', None, None),
    ('hero_grad',        'linear-gradient(135deg,var(--navy) 0%,', ' 100%)', None, None),
    ('navbrand',         '<div class="nav-brand">', '</div>', None, None),
    ('badge',            '<div class="hero-badge">', '</div>', None, None),
    ('h1',               '<h1>', '</h1>', None, None),
    ('herosub',          '</h1>\n  <p>', '</p>', None, None),
    ('current_as_at',    'Briefing current as at ', '</p>', None, None),
    ('emailsubj',        "onclick=\"openEmail(CONTACT.email,'", "')\"", None, None),
    ('summary1',         '<div class="summary-card">\n      <p>', '</p>', None, None),
    ('summary2',         '</p>\n      <p>', '</p>\n    </div>', None, None),
    ('stats',            '<div class="stats-strip">\n      ', '\n    </div>', p_stats, r_stats),
    ('research',         '<div class="research-grid">\n      ', '\n    </div>', p_research, r_research),
    ('selfcheck',        '<div class="selfcheck-box">\n      ', '\n      <div class="selfcheck-score"', p_selfcheck, r_selfcheck),
    ('ffwa_intro',       'Wants &amp; Aspirations</h2>\n    <p class="section-intro">', '</p>', None, None),
    ('ffwa.frustrations', f'<h3>\U0001F624 Frustrations</h3>\n        <ul>', '</ul>', p_list_li, r_list_li),
    ('ffwa.frustrations_r', '<div class="gps-response"><span>GPS-AI:</span> ', '</div>', None, None),
    ('ffwa.fears',       f'<h3>\U0001F630 Fears</h3>\n        <ul>', '</ul>', p_list_li, r_list_li),
    ('ffwa.fears_r',     '<div class="gps-response"><span>GPS-AI:</span> ', '</div>', None, None),
    ('ffwa.wants',       f'<h3>\U0001F3C6 Wants</h3>\n        <ul>', '</ul>', p_list_li, r_list_li),
    ('ffwa.wants_r',     '<div class="gps-response"><span>GPS-AI:</span> ', '</div>', None, None),
    ('ffwa.aspirations', f'<h3>\U0001F680 Aspirations</h3>\n        <ul>', '</ul>', p_list_li, r_list_li),
    ('ffwa.aspirations_r', '<div class="gps-response"><span>GPS-AI:</span> ', '</div>', None, None),
    ('help',             '<div class="help-steps">\n      ', '\n    </div>', p_help, r_help),
    ('clarity_intro',    '<p class="clarity-strip-intro">', '</p>', None, None),
    ('mandate_intro',    'What the Law Already Expects</h2>\n    <p class="section-intro">', '</p>', None, None),
    ('mandate',          '<div class="mandate-list">\n      ', '\n    </div>', p_mandate, r_mandate),
    ('mandate_cta',      '<p class="inline-cta-text">', '</p>', None, None),
    ('quickwins',        '<div class="qw-grid">\n      ', '\n    </div>', p_qw, r_qw),
    ('swot_persp',       '<h2>Your AI SWOT - ', ' Perspective</h2>', None, None),
    ('swot.s',           f'<h3>{S} Strengths</h3><ul>', '</ul>', p_list_li, r_list_li),
    ('swot.w',           f'<h3>{W} Weaknesses</h3><ul>', '</ul>', p_list_li, r_list_li),
    ('swot.o',           f'<h3>{O} Opportunities</h3><ul>', '</ul>', p_list_li, r_list_li),
    ('swot.t',           f'<h3>{T} Threats</h3><ul>', '</ul>', p_list_li, r_list_li),
    ('swot_cta',         '<p class="inline-cta-text on-dark-text">', '</p>', None, None),
    ('stakes_good',      '<h3>\u2705 If You Act Now</h3><p>', '</p>', None, None),
    ('stakes_bad',       '<h3>\u274C If You Wait</h3><p>', '</p>', None, None),
    ('imp_h2',           '<!-- \u2500\u2500 IMPERATIVES \u2500\u2500 -->\n<section>\n  <div class="container">\n    <h2>', '</h2>', None, None),
    ('imperatives',      '</h2>\n    ', '\n  </div>\n</section>', p_imp, r_imp),
    ('board_h2',         'id="board-brief">\n  <div class="container">\n    <h2>', '</h2>', None, None),
    ('board_intro',      '<p class="section-intro">', '</p>', None, None),
    ('boardbrief',       '<div class="mandate-list">\n      ', '\n    </div>', p_mandate, r_mandate_nl),
    ('scenarios',        '<div class="scenarios-grid">\n      ', '\n    </div>', p_scen, r_scen),
    ('andrew_bridge',    '<h3>Who Is Andrew Cooke?</h3>\n      <p>', '</p>', None, None),
    ('leavebehind',      '<div class="leave-grid">\n      ', '\n    </div>', p_leave, r_leave),
    ('table_headers',    '<thead>', '</thead>', p_thead, r_thead),
    ('table_rows',       '<tbody>\n          ', '\n        </tbody>', p_rows, r_rows),
    ('nextsteps',        '<div class="next-steps-grid">\n        ', '\n      </div>', p_next, r_next),
    ('peer_label',       'Know another ', ' wrestling with this?', None, None),
    ('faq',              '<h2>Frequently Asked Questions</h2>\n    ', '\n  </div>\n</section>', p_faq, r_faq),
    ('footer_label',     '<p class="footer-version">', ' &middot; v3.4 &middot; ', None, None),
    ('footer_date',      ' &middot; v3.4 &middot; ', '</p>', None, None),
    ('utm',              'utm_campaign=', "'", None, None),
]

DERIVED = {'hero_grad', 'footer_date'}

def missing_fields(c):
    """Content fields the canonical needs that this JSON lacks (empty list = complete)."""
    miss = []
    for key, *_ in REGIONS:
        if key in DERIVED:
            continue
        if '.' in key:
            a, b = key.split('.')
            if not isinstance(c.get(a), dict) or b not in c[a]:
                miss.append(key)
        elif key not in c:
            miss.append(key)
    return miss

def _get(c, key):
    if key == 'hero_grad':    return c['a']
    if key == 'footer_date':  return c['current_as_at']
    if '.' in key:
        a, b = key.split('.'); return c[a][b]
    return c[key]

def _set(c, key, val):
    if key == 'hero_grad':
        return  # derived; extractor validates separately
    if key == 'footer_date':
        c.setdefault('current_as_at', val); return
    if '.' in key:
        a, b = key.split('.'); c.setdefault(a, {})[b] = val
    else:
        c[key] = val

def walk(html):
    """Yield (key, start_idx_of_inner, end_idx_of_inner, parser, renderer) in order."""
    cur = 0
    for key, start, end, pf, rf in REGIONS:
        i = html.find(start, cur)
        assert i >= 0, f'region start not found: {key}'
        j = i + len(start)
        k = html.find(end, j)
        assert k >= 0, f'region end not found: {key}'
        yield key, j, k, pf, rf
        cur = k

def extract(html):
    c = {}
    for key, j, k, pf, rf in walk(html):
        inner = html[j:k]
        val = pf(inner) if pf else inner
        if key == 'hero_grad':
            pass  # validated in selftest via render
        _set(c, key, val)
    return c

def build(html, c):
    out, cur = [], 0
    for key, j, k, pf, rf in walk(html):
        out.append(html[cur:j])
        val = _get(c, key)
        out.append(rf(val) if rf else str(val))
        cur = k
    out.append(html[cur:])
    return ''.join(out)

# ------------------------------------------------------------------ ANDREW'S LONG BIO (read, never copied)
# The Andrew block carries the Long form from gps-ai-contact-and-cta-standards
# Section 2, read at build time through gps-ai-document-style-system
# scripts/bio.js. Build puts the current form into the page; the gate checks it
# is there whole. If it cannot be read, the build stops: never type it in.
CONTACT_SKILL, STYLE_SKILL = 'gps-ai-contact-and-cta-standards', 'gps-ai-document-style-system'
# Found by position, never by wording: the second <p> after the block heading
# (the first is the role's bridge sentence).
LONG_PARAGRAPH = re.compile(r'(<h3>Who Is Andrew Cooke\?</h3>\s*<p>.*?</p>\s*<p>)(.*?)(</p>)', re.S)

class BioError(Exception):
    pass

def _skill_roots():
    roots = [Path(os.environ['GPSAI_SKILLS_ROOT'])] if os.environ.get('GPSAI_SKILLS_ROOT') else []
    roots.append(Path(HERE).resolve().parents[1])            # this skill's skills folder
    synced = Path.home() / '.claude' / 'skills' / 'synced'
    if synced.is_dir():
        roots.extend(sorted(x for x in synced.iterdir() if x.is_dir()))
    return roots + [Path('/mnt/skills/user'), Path.home() / '.claude' / 'skills']

_long = None
def long_bio_html():
    """The Long form, one line, with & written as &amp; as the page needs."""
    global _long
    if _long is not None:
        return _long
    node = shutil.which('node')
    if not node:
        raise BioError('Node is not installed, so bio.js cannot run')
    bio = next((r / STYLE_SKILL / 'scripts' / 'bio.js' for r in _skill_roots()
                if (r / STYLE_SKILL / 'scripts' / 'bio.js').is_file() and (r / CONTACT_SKILL / 'SKILL.md').is_file()), None)
    if bio is None:
        raise BioError(f'{STYLE_SKILL}/scripts/bio.js and {CONTACT_SKILL} not found together in one skills folder')
    js = ('const b = require(' + json.dumps(str(bio)) + ');'
          'process.stdout.write(JSON.stringify({source: b.source, long: b.oneLine("long")}));')
    r = subprocess.run([node, '-e', js], capture_output=True, text=True)
    if r.returncode != 0:
        raise BioError('bio.js failed: ' + r.stderr.strip())
    data = json.loads(r.stdout)
    if data.get('source') != 'contact skill':
        raise BioError('bio.js could not read the contact skill and fell back to its spare copies')
    _long = htmllib.escape(data['long'], quote=False)
    return _long

def with_current_bio(html):
    """Put the current Long form into the Andrew block."""
    if not LONG_PARAGRAPH.search(html):
        raise BioError('the Andrew block has no Long bio paragraph to fill (template changed?)')
    return LONG_PARAGRAPH.sub(lambda m: m.group(1) + long_bio_html() + m.group(3), html, count=1)

def bio_or_stop(html):
    try:
        return with_current_bio(html)
    except BioError as e:
        sys.exit("STOPPED, nothing built: could not read Andrew's Long bio from " + CONTACT_SKILL
                 + ': ' + str(e) + '. Fix that and build again; never type the bio in.')

# ------------------------------------------------------------------ COPYRIGHT LINE (read, never copied)
# The footer's first line is the copyright default from
# gps-ai-contact-and-cta-standards Section 1, exactly as written there, with
# the year of the page's "Briefing current as at" date (Andrew, 13 Nov 2026).
# Build puts it in; the gate checks it. If it cannot be read, the build stops.
FOOTER_COPYRIGHT = re.compile(r'(<footer>\s*<p>)(.*?)(</p>)', re.S)
AS_AT = re.compile(r'Briefing current as at (.*?)</p>')

class CopyrightError(Exception):
    pass

_copyright = None
def copyright_template():
    """The copyright default, for example '\u00a9 Andrew Cooke [year]'."""
    global _copyright
    if _copyright is not None:
        return _copyright
    # The same folder the bio is read from (contact skill and bio.js together).
    skill = next((r / CONTACT_SKILL / 'SKILL.md' for r in _skill_roots()
                  if (r / STYLE_SKILL / 'scripts' / 'bio.js').is_file() and (r / CONTACT_SKILL / 'SKILL.md').is_file()), None)
    if skill is None:
        raise CopyrightError(f'{STYLE_SKILL}/scripts/bio.js and {CONTACT_SKILL} not found together in one skills folder')
    m = re.search(r'^\| Copyright default[^|]*\| `([^`]+)` \|', skill.read_text(encoding='utf-8'), re.M)
    if not m or '[year]' not in m.group(1):
        raise CopyrightError(f'no "Copyright default" row with [year] in {CONTACT_SKILL} Section 1')
    _copyright = m.group(1)
    return _copyright

def copyright_html(html):
    """The footer's copyright line for this page, as HTML."""
    m = AS_AT.search(html)
    y = re.search(r'\b(20\d\d)\b', m.group(1)) if m else None
    if not y:
        raise CopyrightError('the page has no "Briefing current as at" date with a year')
    line = copyright_template().replace('[year]', y.group(1))
    return htmllib.escape(line, quote=False).replace('\u00a9', '&copy;')

def with_current_copyright(html):
    """Put the current copyright line into the footer."""
    if not FOOTER_COPYRIGHT.search(html):
        raise CopyrightError('the footer has no copyright paragraph to fill (template changed?)')
    line = copyright_html(html)
    return FOOTER_COPYRIGHT.sub(lambda m: m.group(1) + line + m.group(3), html, count=1)

def finish(html):
    """Bio and copyright line, both read from the contact skill; stop if either cannot be read."""
    html = bio_or_stop(html)
    try:
        return with_current_copyright(html)
    except CopyrightError as e:
        sys.exit('STOPPED, nothing built: could not read the copyright line from ' + CONTACT_SKILL
                 + ': ' + str(e) + '. Fix that and build again; never type it in.')

# ------------------------------------------------------------------ QA GATE (v3.5)

def visible_prose(html):
    """Page text with <style>, <script> and style="..." removed (code spellings are not prose)."""
    prose = re.sub(r'(?s)<style>.*?</style>|<script.*?</script>', '', html)
    return re.sub(r'style="[^"]*"', '', prose)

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


def qa(html, utm):
    p, f = [], []
    def chk(ok, lbl): (p if ok else f).append(lbl)
    head = html[:html.find('</head>')]
    prose = visible_prose(html)
    # --- contacts & CTA fidelity (gps-ai-contact-and-cta-standards) ---
    chk('andrew.cooke@business-gps.com.au' in html, 'canonical email')
    chk('calendly.com/growth-and-profit' in html, 'canonical Calendly')
    chk('gps-ai.com.au' in html, 'website')
    chk('const CONTACT' in html, 'CONTACT block')
    chk('href="mailto:' not in html, 'no bare mailto')
    chk('30-minute' in html or '30 minutes' in html, '30 min present')
    chk(re.search(r'45.{0,10}minute', html, re.I) is None, 'no 45-min text')
    chk(html.count('window.open(CALENDLY') == 5, '5 Calendly opens')
    chk('mandate-book-btn' in html and "getElementById('mandate-book-btn')" in html, 'mandate inline btn wired')
    chk('swot-book-btn' in html and "getElementById('swot-book-btn')" in html, 'SWOT inline btn wired')
    # --- CLARITY (fixed descriptions) ---
    chk('clarity-strip-title' in html and 'clarity-strip-intro' in html and 'clarity-card' in html, 'CLARITY v2 grid')
    chk('clarity-word' not in html, 'old clarity-word GONE')
    for d in ['Define the problem, not the platform', 'Build literacy before capability',
              'Connect AI to your strategy', 'Governance as enabler', 'People, not just tools',
              'Stage-gate pilots', 'Share wins, build momentum']:
        chk(d in html, f'CLARITY desc: {d[:22]}')
    # --- FFWA Wants ---
    chk('<h3>\U0001F3C6 Wants</h3>' in html and '<h3>\U0001F3C6 Wins</h3>' not in html, 'FFWA Wants label')
    chk('Wants &amp; Aspirations' in html and 'Wins &amp; Aspirations' not in html, 'FFWA heading')
    # --- core section classes ---
    for cls in ['summary-card', 'stats-strip', 'stat-source', 'research-grid', 'ffwa-grid',
                'gps-response', 'help-steps', 'mandate-list', 'swot-grid', 'stakes-grid',
                'imp-item', 'scenario-card', 'andrew-block', 'cta-box', 'next-step-card',
                'acc-item', 'email-overlay', 'openEmail', 'closeEmail']:
        chk(cls in html, cls)
    # --- Andrew: the Long form whole, as read now from gps-ai-contact-and-cta-standards Section 2 ---
    try:
        chk(html.count(long_bio_html()) == 1 and f'<p>{long_bio_html()}</p>' in html,
            'Andrew: Long bio form, whole, current and once')
    except BioError as e:
        chk(False, f'Andrew: Long bio could not be read ({e})')
    chk(re.search(r'one\s+of\s+the\s+few', html) is None, 'Andrew: no unsourced rarity claim')
    # --- brand and analytics (gps-ai-html-design-system) ---
    chk('fonts.googleapis.com/css2?family=Barlow' in head, 'Barlow font loaded')
    chk(re.search(r"family=I[n]ter|'I[n]ter'", html) is None, 'Barlow only (no retired font)')
    chk('--navy:#1F3864' in html and "--font-primary:'Barlow'" in html, 'design-system tokens')
    chk(re.search(r'var\(--(primary|accent|text|border|surface)\)', html) is None, 'no deprecated token names')
    chk('G-M5GSBDZSF5' in head and 'googletagmanager.com/gtag/js' in head, 'GA4 in head')
    chk('wzp681748c' in head and 'clarity.ms/tag/' in head, 'Clarity in head')
    chk(utm in html, f'UTM slug: {utm}')
    chk('/.netlify/functions/' not in html and 'URLSearchParams' not in html, 'no hidden capture or re-tag call')
    # --- responsive + print ---
    for bp in ['max-width:768px', 'max-width:480px', '@media print']:
        chk(bp in html, bp)
    chk(re.search(r'hover:\s*none', html) is not None, 'touch block')
    chk('html,body{overflow-x:clip}' in html and 'overflow-x:hidden' not in html, 'overflow-x clip, never hidden')
    chk(re.search(r':(?:hover|active|focus(?:-visible|-within)?)[^{}]*\{[^}]*opacity', html) is None, 'no faded hover, tap or focus state')
    chk('.hero, .clarity-strip, footer{ background:#fff !important;' in html
        and '.hero *, .clarity-strip *, footer *{ color:#000 !important; }' in html
        and '.step-num, .imp-num{ background:#fff !important;' in html, 'print: dark areas black on white')
    chk('--warn:#92400E' in html, 'caution colour from the status set')
    chk(focus_ring_ok(html), 'focus ring: navy with white band, never amber (design system components 8.11)')
    grad = re.compile(r'\.(?:hero|cta-box|next-step-card)\b')   # on the hero and CTA box gradients
    faint = [sel for sel, a in see_through_white(html) if a < 0.82 or grad.search(sel)]
    faint += [sel for sel, body in css_rules(html) if grad.search(sel) and '::' not in sel
              and re.search(r'(?<![-\w])color\s*:\s*(?:var\(--amber\)|#f5a623)', body, re.I)]
    chk(not faint, 'white text: .82 or more on navy; solid white, never see-through or amber, on the hero and CTA gradients (design system Section 4)'
        + (f' - fix: {", ".join(faint)}' if faint else ''))
    # ============ v3 structures ============
    chk(len(re.findall(r'class="check-item"', html)) == 10, 'self-check: 10 items')
    chk('function scScore' in html and 'id="sc-score"' in html, 'self-check: scoring wired')
    chk('aria-live="polite"' in html, 'self-check: aria-live')
    chk(len(re.findall(r'class="qw-card"', html)) == 3, 'quick wins: 3 cards')
    chk(len(re.findall(r'class="leave-card"', html)) == 6, 'leave-behind: 6 artefacts')
    chk(len(re.findall(r'class="mandate-item"', html)) == 10, 'mandate(6) + board brief(4)')
    chk(len(re.findall(r'class="acc-item"', html)) == 8, 'FAQ: 8 items')
    chk(html.count('<tr><td><strong>') == 3, 'sample table: 3 rows')
    chk(html.count('scope="col"') == 4, 'sample table: th scope x4')
    chk('role="region" aria-label=' in html and 'tabindex="0"' in html, 'sample table: scrollable region a11y')
    chk('class="jump-row"' in html, 'jump row present')
    for i in ['self-check', 'mandate', 'quick-wins', 'board-brief', 'faq', 'how-we-help', 'faq-90day']:
        chk(f'id="{i}"' in html, f'anchor id={i}')
    chk(html.count('href="#quick-wins"') == 3, 'low band + jump + JS -> quick wins')
    chk(html.count('href="#how-we-help"') == 2, 'high band + JS -> services')
    chk(html.count('href="#faq-90day"') == 2, 'mid band + JS -> 90-day FAQ')
    chk('[id]{scroll-margin-top:64px}' in html, 'blanket scroll offset')
    chk('prefers-reduced-motion:reduce' in html, 'reduced-motion respected')
    chk('openHashFaq' in html and "addEventListener('hashchange'" in html, 'FAQ deep-link auto-open')
    chk('__lastFocus' in html, 'modal focus restore')
    # --- page furniture ---
    chk('<html lang="en-AU">' in html, 'lang en-AU')
    chk('Briefing current as at ' in html, 'date stamp')
    chk(' &middot; v3.4 &middot; ' in html, 'footer version line')
    chk(re.search(r'no\s+cookies|no\s+analytics', prose) is None, 'old privacy footer line gone')
    try:
        m = FOOTER_COPYRIGHT.search(html)
        chk(m is not None and m.group(2) == copyright_html(html), 'footer: copyright default, current')
    except CopyrightError as e:
        chk(False, f'footer: copyright line could not be read ({e})')
    chk('Send them this page' in html, 'share nudge')
    chk('.jump-row,#sc-score{display:none !important}' in html, 'print hides jump row + live score')
    # --- integrity and house style ---
    ids = re.findall(r'id="([^"]+)"', html)
    chk(len(ids) == len(set(ids)), 'no duplicate ids')
    chk(re.search(r'analyz\w*|organiz\w*|prioritiz\w*|behavior\w*|licens\w*|\bcenter\b|\bprogram\b|\badvisor\b', prose) is None, 'British English (prose)')
    chk(re.search('&mdash;|&ndash;|[\u2013\u2014]', prose) is None, 'hyphens, not dashes (prose)')
    chk(re.search('&[lr][sd]quo;|[\u2018\u2019\u201c\u201d]', prose) is None, 'straight quotes (prose)')
    so = len(re.findall(r'<section[\s>]', html)); sc = len(re.findall(r'</section>', html))
    do = len(re.findall(r'<div[\s>]', html));     dc = len(re.findall(r'</div>', html))
    tr = len(re.findall(r'<tr>', html));          trc = len(re.findall(r'</tr>', html))
    chk(so == sc and do == dc and tr == trc, f'tags balanced (sec {so}={sc}, div {do}={dc}, tr {tr}={trc})')
    return p, f

# ------------------------------------------------------------------ CLI
def load_canonical(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()

def cmd_build(args):
    with open(args.content, encoding='utf-8') as fh:
        c = json.load(fh)
    miss = missing_fields(c)
    if miss:
        print(f'NOT BUILT: {os.path.basename(args.content)} is missing {len(miss)} field(s) the v3.4 template needs:')
        print('   ' + ', '.join(miss))
        print('This usually means it is an older (v2.2 or v3.3) content file. To upgrade it: copy its content')
        print('into a copy of scripts/role-content-template.json (examples/it-manager.content.json shows every')
        print('field filled in), write the missing fields, then build again.')
        return 2
    html = finish(build(load_canonical(args.canonical), c))
    slug = c.get('slug') or c['utm'].replace('-briefing', '')
    os.makedirs(args.out, exist_ok=True)
    out_path = os.path.join(args.out, f'{slug}-ai-briefing.html')
    with open(out_path, 'w', encoding='utf-8') as fh:
        fh.write(html)
    passed, failed = qa(html, c['utm'])
    total = len(passed) + len(failed)
    print(f"{'PASS' if not failed else 'FAIL'} {len(passed)}/{total}  ->  {out_path}  ({len(html)//1024} KB)")
    for x in failed:
        print('   FAIL:', x)
    return 0 if not failed else 1

def cmd_extract(args):
    html = load_canonical(args.page)
    try:
        c = extract(html)
    except AssertionError as e:
        print(f'NOT EXTRACTED: {os.path.basename(args.page)} was not built on template v3.4 ({e}).')
        print('extract reads v3.4 pages only. For an older page, copy its text into a copy of')
        print('scripts/role-content-template.json by hand, then build.')
        return 2
    with open(args.outjson, 'w', encoding='utf-8') as fh:
        json.dump(c, fh, ensure_ascii=False, indent=2)
    print('extracted ->', args.outjson, f'({len(c)} top-level keys)')
    return 0

def cmd_selftest(args):
    html = load_canonical(args.canonical)
    c = extract(html)
    rebuilt = finish(build(html, c))
    if rebuilt != html:
        # locate first divergence for diagnosis
        n = min(len(rebuilt), len(html))
        i = next((x for x in range(n) if rebuilt[x] != html[x]), n)
        print('SELFTEST FAIL: first divergence at byte', i)
        print('  canonical:', repr(html[max(0,i-40):i+40]))
        print('  rebuilt  :', repr(rebuilt[max(0,i-40):i+40]))
        m = LONG_PARAGRAPH.search(html)
        if m and m.start(2) <= i <= m.end(2):
            print('  If this is in the Andrew block, the Long bio in gps-ai-contact-and-cta-standards has changed:')
            print('  copy the current form into the canonical (see template-spec) and run selftest again.')
        m = FOOTER_COPYRIGHT.search(html)
        if m and m.start(2) <= i <= m.end(2):
            print('  This is the footer: the copyright default in gps-ai-contact-and-cta-standards has changed.')
            print('  Copy the current line into the canonical (see template-spec) and run selftest again.')
        return 1
    passed, failed = qa(html, c['utm'])
    total = len(passed) + len(failed)
    print(f'SELFTEST: round-trip byte-identical OK; QA {len(passed)}/{total} {"PASS" if not failed else "FAIL"}')
    for x in failed:
        print('   FAIL:', x)
    return 0 if not failed else 1

def main():
    ap = argparse.ArgumentParser(description='GPS-AI role briefing builder (template v3.4)')
    subs = ap.add_subparsers(dest='cmd', required=True)
    b = subs.add_parser('build');    b.add_argument('content'); b.add_argument('--canonical', default=CANONICAL); b.add_argument('--out', default='/mnt/user-data/outputs')
    e = subs.add_parser('extract');  e.add_argument('page');    e.add_argument('outjson')
    s = subs.add_parser('selftest'); s.add_argument('--canonical', default=CANONICAL)
    args = ap.parse_args()
    sys.exit({'build': cmd_build, 'extract': cmd_extract, 'selftest': cmd_selftest}[args.cmd](args))

if __name__ == '__main__':
    main()
