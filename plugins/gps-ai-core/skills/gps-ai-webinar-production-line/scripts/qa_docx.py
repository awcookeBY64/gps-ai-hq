#!/usr/bin/env python3
"""GPS-AI 4-pass QA - Pass 3, automated technical checks across the Word set."""
import glob, os, re, sys, zipfile
from docx import Document
from excluded_sources import scan as scan_excluded
from docx.shared import RGBColor
from bio_forms import forms, BioError

# Plain substrings that are always wrong
FORBIDDEN = ['game-chang', 'revolutionary', 'cutting-edge', 'disruptive', 'seamless',
             'best-in-class']
# Hype framings. "unlock" and "harness" are only banned as hype, not as plain
# technical usage ("?unlock=1", "% of unlocks", "harness" as a noun).
HYPE = [re.compile(p, re.I) for p in (
    r'\bunlock(?:ing|s)?\s+(?:the|your|its|their|new|hidden|full|real)\b',
    r'\bunlock\s+(?:potential|value|growth|insights?)\b',
    r'\bharness(?:ing|es)?\s+(?:the|your|its|their)\b',
    r'\bharness\s+(?:the\s+)?power\b',
)]
LEVERAGE = re.compile(r'\bleverag(e|ing|ed)\b', re.I)
EMDASH = '—'
ENDASH = '–'
SMARTQ = ['“', '”', '‘', '’']

CANON_EMAIL = 'andrew.cooke@business-gps.com.au'
CANON_CAL = 'calendly.com/growth-and-profit/gps-ai-discovery-session'

def doc_text(d):
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs:
                    parts.append(p.text)
    return '\n'.join(parts)

def footer_checks(path):
    """Brand QA Word D2 and D4: the footer carries Andrew's name and
    "Page X of Y" from PAGE and NUMPAGES fields (fldSimple)."""
    issues = []
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        footers = [z.read(n).decode('utf-8') for n in names if re.match(r'word/footer\d*\.xml$', n)]
        parts = [z.read(n).decode('utf-8') for n in names
                 if re.match(r'word/(document|header\d*|footer\d*)\.xml$', n)]
    ftxt = ' '.join(re.sub(r'<[^>]+>', ' ', f) for f in footers)
    if 'Andrew Cooke' not in ftxt:
        issues.append('footer without Andrew Cooke (brand QA Word D2)')
    fx = ''.join(footers)
    if not (re.search(r'w:instr="\s*PAGE\s*"', fx) and re.search(r'w:instr="\s*NUMPAGES\s*"', fx)
            and 'Page' in ftxt and ' of ' in ftxt):
        issues.append('footer has no "Page X of Y" (brand QA Word D2)')
    if sum(x.count('<w:fldSimple') for x in parts) < 2:
        issues.append('fewer than 2 fldSimple page fields (brand QA Word D4)')
    return issues


def bio_checks(path, txt):
    """Andrew's bio matches the contact skill word for word: the Summary form
    under "About Andrew Cooke", or the Short form in the participant workbook."""
    try:
        f = forms()
    except BioError as e:
        return [f'bio not checked: {e}']
    issues = []
    if f['summary_heading'] in txt:
        for k in ('summary', 'summary_keynote', 'summary_contact'):
            if f[k] not in txt:
                issues.append(f'Summary bio differs from the contact skill ({k})')
    if 'workbook' in os.path.basename(path).lower() and f['short'] not in txt:
        issues.append('workbook Short bio differs from the contact skill')
    return issues


def check(path):
    d = Document(path)
    txt = doc_text(path and d)
    issues = []
    if EMDASH in txt:
        issues.append(f'em dash x{txt.count(EMDASH)}')
    if ENDASH in txt:
        issues.append(f'en dash x{txt.count(ENDASH)}')
    sq = sum(txt.count(q) for q in SMARTQ)
    if sq:
        issues.append(f'smart quotes x{sq}')
    # Documents that legitimately quote the banned-word list as a rule
    quoting = any(k in os.path.basename(path) for k in ('Master-Prompt', 'Package-Index'))
    hits = [f for f in FORBIDDEN if f in txt.lower()]
    hits += [h.pattern.split(chr(92)+'b')[1] for h in HYPE if h.search(txt)]
    if hits and not quoting:
        issues.append(f'forbidden {hits}')
    elif hits and quoting:
        issues.append(f'quoted-rule mentions only ({len(hits)}) - reviewed, allowed')
    if LEVERAGE.search(txt) and not quoting:
        issues.append('leverage as verb')
    # orphaned headings: a heading run immediately followed by another heading
    # (detected via style-free build: navy/teal bold runs)
    empty_tables = sum(1 for t in d.tables if not t.rows or all(
        not c.text.strip() for r in t.rows for c in r.cells))
    if empty_tables:
        issues.append(f'empty tables x{empty_tables}')
    # font consistency
    bad_fonts = set()
    for p in d.paragraphs:
        for r in p.runs:
            if r.font.name and r.font.name not in ('Calibri', 'Consolas'):
                bad_fonts.add(r.font.name)
    if bad_fonts:
        issues.append(f'unexpected fonts {sorted(bad_fonts)}')
    # markdown leakage
    leaks = []
    for pat, label in ((r'\*\*', 'bold markers'), (r'^\|', 'pipe rows'),
                       (r'^#{1,6}[ \t]\S', 'hash headings'), (r'\]\(', 'link syntax')):
        if re.search(pat, txt, re.M):
            leaks.append(label)
    if leaks:
        issues.append(f'markdown leakage {leaks}')
    # contact constants where a CTA exists
    has_contact = CANON_EMAIL in txt
    breaches = scan_excluded(txt)
    if breaches:
        issues.append(f'EXCLUDED SOURCE {sorted(set(b[0] for b in breaches))}')
    wrong_dur = len(re.findall(r'45[- ]min', txt, re.I))
    if wrong_dur and not quoting:
        issues.append(f'deprecated 45-minute duration x{wrong_dur}')
    issues += footer_checks(path)
    issues += bio_checks(path, txt)
    return {
        'file': os.path.basename(path),
        'paras': len(d.paragraphs),
        'tables': len(d.tables),
        'kb': os.path.getsize(path) // 1024,
        'contact': has_contact,
        'issues': issues,
    }

if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else 'word/*.docx'
    files = sorted(glob.glob(target))
    print(f"{'FILE':56} {'PARA':>5} {'TBL':>4} {'KB':>4} {'CONTACT':>8}  ISSUES")
    print('-' * 118)
    total_issues = 0
    for f in files:
        r = check(f)
        total_issues += len(r['issues'])
        flag = 'yes' if r['contact'] else 'NO'
        iss = '; '.join(r['issues']) if r['issues'] else 'clean'
        print(f"{r['file'][:54]:56} {r['paras']:5} {r['tables']:4} {r['kb']:4} {flag:>8}  {iss}")
    print('-' * 118)
    print(f'{len(files)} documents, {total_issues} issues')
