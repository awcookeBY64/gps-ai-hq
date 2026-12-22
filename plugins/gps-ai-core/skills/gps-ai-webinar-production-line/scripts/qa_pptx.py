#!/usr/bin/env python3
"""GPS-AI PPTX brand QA - automated subset of gps-ai-brand-qa Mode 3 auto-fails."""
import sys, re
from pptx import Presentation
from pptx.util import Pt
from excluded_sources import scan as scan_excluded
from bio_forms import forms, BioError

NAVY, TEAL, AMBER, WHITE = '1F3864', '007C8A', 'F5A623', 'FFFFFF'
DANGER, BODY, MUTED = 'C0392B', '2D3748', '64748B'
LIGHT, RULE = 'F4F6F9', 'DDE3EC'
OK_BG = {NAVY, AMBER, WHITE}
CANON_EMAIL = 'andrew.cooke@business-gps.com.au'
CANON_SITE = 'gps-ai.com.au'

path = sys.argv[1] if len(sys.argv) > 1 else 'GPS-AI_When-AI-Goes-Wrong_Deck.pptx'
prs = Presentation(path)

runs, sizes, fonts, colours, texts, bgs = [], [], set(), set(), [], []
paras = []  # each paragraph's whole text, so a line split into pieces still matches
missing_font = 0

for i, slide in enumerate(prs.slides, 1):
    fill = slide.background.fill
    try:
        bgs.append(str(fill.fore_color.rgb))
    except Exception:
        bgs.append('INHERIT')
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        for para in sh.text_frame.paragraphs:
            joined = ''.join(r.text for r in para.runs).strip()
            if joined:
                paras.append(joined)
            for r in para.runs:
                if not r.text.strip():
                    continue
                runs.append((i, r.text))
                texts.append(r.text)
                sz = r.font.size.pt if r.font.size else None
                if sz:
                    sizes.append((i, sz, r.text[:40]))
                if r.font.name:
                    fonts.add(r.font.name)
                else:
                    missing_font += 1
                try:
                    if r.font.color and r.font.color.rgb:
                        colours.add(str(r.font.color.rgb))
                except Exception:
                    pass

alltext = '\n'.join(texts)
try:
    CRED, CRED_PROBLEM = forms()['presentation_credentials'], ''
    if not CRED:
        CRED_PROBLEM = 'the Presentation form in gps-ai-contact-and-cta-standards is not in its expected three parts'
except BioError as e:
    CRED, CRED_PROBLEM = [], str(e)
below18 = [(s, z, t) for s, z, t in sizes if z < 18]
at18 = [(s, z, t) for s, z, t in sizes if z == 18]
below20 = [(s, z, t) for s, z, t in sizes if 18 < z < 20]

checks = [
    ('A1  Title slide background is navy',        bgs[0] == NAVY),
    ('A6  GPS-AI expanded on first appearance',   'Growth & Profit Solutions AI' in alltext),
    ('B1  No body text below 20pt (18pt = caption)', len(below20) == 0),
    ('B2  Nothing below 18pt absolute floor',     len(below18) == 0),
    ('B4/B5  Only Calibri used',                  fonts <= {'Calibri'}),
    ('B6  fontFace set on every run',             missing_font == 0),
    ('B9  No black text',                         '000000' not in colours),
    ('C1/C2  Only the three GPS-AI backgrounds',  set(bgs) <= OK_BG),
    ('C-sandwich  Opens and closes DARK',         bgs[0] == NAVY and bgs[-1] == NAVY),
    # D1: the credential slide carries every credential line of the Presentation
    # bio, read now from gps-ai-contact-and-cta-standards Section 2 (bio_forms.py).
    ('D1  Credential slide carries the current Presentation bio' + ('' if CRED else ' (bio could not be read: ' + CRED_PROBLEM + ')'),
                                                  bool(CRED) and all(line in paras for line in CRED)),
    ('D3  Canonical name and title',              'Founder & Managing Director, GPS-AI' in alltext),
    ('D4  Canonical email',                       CANON_EMAIL in alltext),
    ('D5  Canonical website',                     CANON_SITE in alltext),
    ('CTA  Calendly present',                     'calendly.com/growth-and-profit' in alltext),
    ('CTA  Duration is 30 minutes, never 45',     not re.search(r'45[- ]min', alltext, re.I)),
    ('Notes  Every slide carries speaker notes',
     all(s.has_notes_slide and len(s.notes_slide.notes_text_frame.text.strip()) > 40 for s in prs.slides)),
    ('Punctuation  No em or en dashes',           '—' not in alltext and '–' not in alltext),
    ('Punctuation  No smart quotes',              not any(q in alltext for q in '“”‘’')),
    ('Sources  No excluded source present',       not scan_excluded(alltext)),
]

print(f'{path}')
print(f'{len(prs.slides)} slides  ·  {len(runs)} text runs  ·  fonts {sorted(fonts) or "none"}')
print(f'background sequence: {" ".join("DARK" if b==NAVY else "AMBER" if b==AMBER else "WHITE" if b==WHITE else b for b in bgs)}')
print('-' * 74)
fails = 0
for label, ok in checks:
    if not ok:
        fails += 1
    print(('PASS  ' if ok else 'FAIL  ') + label)
print('-' * 74)
if below18:
    print('Below 18pt:', below18[:6])
if below20:
    print('Between 18 and 20pt:', below20[:6])
print(f'{len(at18)} runs at the 18pt caption floor (footers, source lines, labels)')
print(f'{fails} failure(s)')
sys.exit(1 if fails else 0)
