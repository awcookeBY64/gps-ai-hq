# build_social.py - Framework Kit Engine: infographic and LinkedIn carousel (v1.13, 26 Nov 2026)
#
# Reads a kit's content file and builds, for one edition:
#   1. an infographic: one tall image (PNG) and the same as a one-page PDF
#   2. a LinkedIn carousel: a PDF document post (1080 x 1350 per page) and one PNG per slide
# All wording comes from the content file, word for word, so it matches the pages and slides.
# Layout-specific spec builders below turn the content file into blocks; one renderer draws them.
#
# Usage:
#   python3 build_social.py <content.json> <edition key, e.g. E1> <out folder> <file stem> [--assets DIR]
#   file stem example: 2026-11-26_P26-050_AI-Change   ->  ..._Infographic_draft-v01.png/.pdf, ..._Carousel_draft-v01.pdf, slide PNGs in a folder
# Needs: Python 3, Playwright with Chromium. Run in the cloud workspace (as test_page.py).

import json, sys, os, re, html, argparse, base64, pathlib, datetime
from urllib.parse import quote

HERE = pathlib.Path(__file__).resolve().parent

# ---- brand values (gps-ai-html-design-system Section 2, read 26 Nov 2026) ----
NAVY, TEAL, AMBER = '#1F3864', '#007C8A', '#F5A623'
NAVY_LT, LIGHT, BODY, RULE, WHITE = '#EAF0F8', '#F4F6F9', '#2D3748', '#DDE3EC', '#FFFFFF'

# ---- contact values (gps-ai-contact-and-cta-standards Section 1, read 26 Nov 2026) ----
EMAIL = 'andrew.cooke@business-gps.com.au'
BOOKING = 'https://calendly.com/growth-and-profit/gps-ai-discovery-session'
WEBSITE = 'gps-ai.com.au'
NAME, TITLE_SHORT = 'Andrew Cooke', 'Founder & MD, GPS-AI'
BIO_SHORT = '40 years across IBM · Oracle · EY · Australian SMEs · GAICD · London Business School MBA · ISO 42001 AI Management Systems Lead Implementer'
SIGNATURE = 'AI that works for people.'
YEAR = datetime.date.today().year   # copyright year worked out, never typed (contact standards, Copyright default)
VERSION = 'draft-v01'               # set with --version, for example draft-v02
HUB = 'https://gps-ai-growth-hub.netlify.app'

def esc(s):
    return html.escape(str(s), quote=False)

def strip_q(s):
    """Content file questions carry their own straight double quotes; keep them as written."""
    return s

def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()

# ------------------------------------------------------------------------------------------------
# Spec builders: one per layout. Each returns dict(infographic=[...blocks], carousel=[...slides], meta)
# ------------------------------------------------------------------------------------------------

def spec_quadrant_ffwa(D, V):
    """FFWA (quadrant layout). People editions and the customer edition."""
    C = D['common']; EL = D['kit']['elements']; SL = C.get('slides', {})
    names, desc, depth, letters = C['names'], V['desc'], C.get('depth', {}), C['letters']
    NS = V.get('next_step') or D['settings'].get('next_step') or {}
    parts = [dict(k=k, n=i + 1, letter=letters[k], name=names[k], desc=desc[k], depth=depth.get(k, ''),
                  dark=k in ('fr', 'fe')) for i, k in enumerate(EL)]
    grid = dict(title=V['grid_title'], cols=C['cols'], rows=C['rows'], arrows=C['arrows'],
                cells={p['k']: p for p in parts})
    qs = [dict(letter=p['letter'], name=p['name'], dark=p['dark'],
               q=(V['q'][p['k']].get('open') or V['q'][p['k']].get('ask'))) for p in parts]
    # People editions: "Respond at the same depth" (guide step 4), one line per part in element order.
    # Customer edition (no guide): the positioning statement frame from slide_statement.
    if V.get('guide'):
        respond_title, respond_text = V['guide'][3]
        respond = [x.strip() + '.' for x in respond_text.rstrip('.').split('. ')]
    tool_path = {'E1': 'ai-change', 'E2': 'workplace-change', 'E3': 'customers'}.get(V['key'], '')
    meta = dict(kit=D['kit']['name'], full=D['kit']['full_name'], edition=V['label'], title=V['title'],
                hook=V.get('hook', V['title']), lede=V['lede'], brand_line=SL.get('brand_line', ''),
                campaign=D['settings'].get('cta', {}).get('utm_campaign', ''),
                tool_url=HUB + '/tools/ffwa/' + tool_path + '/' if tool_path else HUB + '/tools/',
                tool_name='the free FFWA tool', cta=V.get('cta', {}))

    # ---------- infographic ----------
    info = [
        dict(t='hero', kicker=meta['kit'] + '  ·  ' + meta['edition'], title=meta['title'],
             sub=meta['full'], line=meta['hook']),
        dict(t='grid', grid=grid, depth_line=SL.get('depth_line', '')),
        dict(t='questions', title=SL.get('questions_title', 'One question to open each quadrant'), items=qs),
        (dict(t='respond', title=respond_title.split(': ')[-1] if ': ' in respond_title else respond_title,
             items=[dict(letter=p['letter'], name=p['name'], dark=p['dark'], text=respond[i] if i < len(respond) else '')
                    for i, p in enumerate(parts)]) if V.get('guide') else
         dict(t='statement', s=V['slide_statement'], parts=parts)),
        dict(t='footer', brand_line=meta['brand_line']),
    ]

    # ---------- carousel ----------
    car = [dict(t='cover', kicker=meta['kit'], hook=meta['hook'], sub=meta['full'], edition=meta['edition'])]
    car.append(dict(t='parts', title=meta['title'], lede=meta['lede'], parts=parts, line=SL.get('depth_line', ''), brand_line=meta['brand_line']))
    for i, (h, txt) in enumerate(V['why']):
        car.append(dict(t='point', label=SL.get('why_title', 'Why it matters') + '  ·  ' + str(i + 1) + ' of ' + str(len(V['why'])),
                        head=h, body=txt))
    car.append(dict(t='grid', grid=grid))
    if V.get('slide_statement'):
        car.append(dict(t='questions', title=SL.get('questions_title'), items=qs))
        car.append(dict(t='statement', s=V['slide_statement'], parts=parts))
    else:
        key = D['industries'][0][0]; P = V['people'][key]; st = SL.get('example_stage', 'during')
        stl = {s[0]: s for s in V.get('stages', [])}.get(st)
        ctx = P['change'][0].upper() + P['change'][1:] + ('. ' + stl[1] + ' (' + stl[2] + ').' if stl else '.')
        rows = [dict(letter=p['letter'], name=p['name'], dark=p['dark'], said=P['st'][st][p['k']][0],
                     means=P['st'][st][p['k']][1]) for p in parts]
        car.append(dict(t='example', title=SL.get('example_title', 'Worked example') + ': ' + P['who'], ctx=ctx, rows=rows))
        car.append(dict(t='questions', title=SL.get('questions_title'), items=qs))
    car.append(dict(t='turn', title=SL.get('turn_title', 'Your turn'), body=NS.get('body', '')))
    F = V.get('fit', {})
    car.append(dict(t='fit', title=C.get('fit_heading', 'Where this fits'), path=F.get('path', []),
                    inside=F.get('inside', []), inside_label=C.get('fit_inside', 'Inside FFWA'),
                    status=C.get('fit_status', {}), credit=F.get('credit', '')))
    car.append(dict(t='close', cta=meta['cta']))
    return dict(meta=meta, infographic=info, carousel=car)



def spec_sequence_emp(D, V):
    """Empathy map (sequence layout, five parts that feed FFWA)."""
    C = D['common']; K = D['kit']; FILL = K.get('fill_order', K['elements']); SL = C.get('slides', {})
    FL = dict(C['feeds_label'], **V.get('feeds_label', {}))
    FLS = dict(FL, **SL.get('feeds_label', {}), **V.get('slide_feeds_label', {}))
    parts = [dict(k=k, n=i + 1, letter=str(i + 1), name=C['names'][k], desc=V['desc'][k], feeds=FLS[k], dark=True)
             for i, k in enumerate(FILL)]
    qs = [dict(letter=p['letter'], name=p['name'], dark=True, q=V['q'][p['k']]['open']) for p in parts]
    path = {'E1': 'ai-change', 'E2': 'workplace-change', 'E3': 'customers'}.get(V['key'], '')
    brand_credit = C.get('brand_line', 'GPS-AI') + '. ' + C.get('credit_line', '')
    feeds = dict(title=C.get('feeds_heading', 'How each part feeds FFWA'), intro=V.get('ffwa_line', ''),
                 quads=[(q, C['ffwa_names'][q]) for q in ('fr', 'fe', 'wa', 'as')], parts=parts,
                 matrix=C['feeds_matrix'], marks=C['feeds_marks'], legend=C['feeds_legend'], note=V.get('feeds_note', ''))
    meta = dict(kit=K['name'], full=C['video'].get('open_sub', ''), edition=V['label'], title=V['title'],
                hook=V['title'], lede=V['lede'], brand_line=brand_credit,
                campaign=D['settings'].get('cta', {}).get('utm_campaign', ''),
                tool_url=HUB + '/tools/empathy-map/' + path + '/' if path else HUB + '/tools/',
                tool_name='the free empathy map', cta=V.get('cta', {}))
    info = [
        dict(t='hero', kicker=K['name'] + '  ·  ' + V['label'], title=V['title'], sub=meta['full'], line=V['lede'], line_small=True, note=brand_credit),
        dict(t='seq', title=C.get('map_heading', 'The parts, in order'), parts=parts, hint=C.get('order_hint', ''),
             feeds_prefix=C.get('dest_label', 'Goes to')),
        dict(t='questions', title=SL.get('questions_title', 'One question to open each part'), items=qs),
        dict(t='feeds', f=feeds),
        dict(t='footer', brand_line=''),
    ]
    ex = V['examples'][D['industries'][0][0]]
    rows = [dict(letter=p['letter'], name=p['name'], dark=True, said=ex['entries'][p['k']][0][0], tag=ex['entries'][p['k']][0][1]) for p in parts]
    car = [dict(t='cover', kicker=K['name'], hook=V['title'], sub=meta['full'], edition=V['label']),
           dict(t='intro_seq', title=C['video'].get('open_title', K['name']), lede=V['lede'], parts=parts, two=C.get('two_tools', ''),
                brand_line=brand_credit)]
    for i, (h, txt) in enumerate(V['why']):
        car.append(dict(t='point', label='Why it matters  ·  ' + str(i + 1) + ' of ' + str(len(V['why'])), head=h, body=txt))
    car.append(dict(t='seqslide', title=C.get('map_heading'), parts=parts, hint=SL.get('map_hint', '')))
    car.append(dict(t='example_tags', title='Worked example: ' + ex['who'], ctx=ex['context'][0].upper() + ex['context'][1:] + '.', rows=rows))
    car.append(dict(t='questions', title=SL.get('questions_title', 'One question to open each part'), items=qs))
    car.append(dict(t='feeds', f=feeds))
    car.append(dict(t='turn', title='Your turn', body=V.get('practice', '').replace('Your turn. ', '')))
    F = V.get('fit', {}); st = C.get('fit_status', {})
    nodes = [dict(state=st.get(n['status'], ''), name=n['name'], text=n['role'], here=n['status'] == 'here', coming=n['status'] == 'coming',
                  inside=(C.get('fit_inside', 'Inside FFWA') + ': ' + ', '.join(x['name'] + ' (' + st.get(x['status'], '').lower() + ')' for x in F.get('inside', [])))
                  if n.get('lens') == 'FFWA' and F.get('inside') else '') for n in F.get('path', [])]
    car.append(dict(t='fitg', title=C.get('fit_heading', 'Where this fits'), nodes=nodes, credit=F.get('credit', '')))
    car.append(dict(t='close', cta=meta['cta']))
    return dict(meta=meta, infographic=info, carousel=car)


def spec_timeline_tcj(D, V):
    """Tasks change before jobs do (timeline: five layers, seven stages). D is the whole content file (one edition)."""
    SL = D['slides']; T = SL['titles']; ex = D['examples'][0]['variants'][0]
    layers = [dict(n=i + 1, name=L['name'], desc=L['desc']) for i, L in enumerate(D['layers'])]
    stages = [dict(label=st['label'], happens=D['pdf']['stageMsgs'][i], action=st['action'], here=(i == D.get('pauseAt'))) for i, st in enumerate(D['stages'])]
    brand = 'A GPS-AI (Growth & Profit Solutions AI) tool.'
    meta = dict(kit=D['title'], full=D['video'].get('openSub', ''), edition='Business leaders', title=D['title'], hook=D['title'],
                lede=D['lede'], brand_line=brand, campaign=D['slug'],
                tool_url=HUB + '/tools/tasks-change/business-leaders/', tool_name='the free Tasks change tool', cta=D['cta'])
    info = [
        dict(t='hero', kicker='Business leaders', title=D['title'], sub=D['video'].get('openSub', ''), line=SL['gapLine']),
        dict(t='layers', title=T[1], layers=layers, fast=SL['fastest'], slow=SL['slowest']),
        dict(t='stages', title=T[4], cols=D['pdf']['cols'], stages=stages, note=D['pdf']['clockNote']),
        dict(t='qlist', title=SL['practiceHead'], items=SL['practice'], after=SL['practiceNext']),
        dict(t='footer', brand_line=brand, extra=SL['sourcesLine']),
    ]
    car = [dict(t='cover', kicker='Free tool', hook=D['title'], sub=D['video'].get('openSub', ''), edition='For business leaders'),
           dict(t='bigtext', text=D['lede'], brand_line=brand)]
    why = D['pdf']['intro']['why']
    for i, (h, txt) in enumerate(why):
        car.append(dict(t='point', label=D['pdf']['intro'].get('whyHead', 'Why it matters') + '  ·  ' + str(i + 1) + ' of ' + str(len(why)), head=h.rstrip('.'), body=txt))
    car.append(dict(t='layers', title=T[1], layers=layers, fast=SL['fastest'], slow=SL['slowest']))
    car.append(dict(t='industries', title=T[5], heads=SL['industryHeads'],
                    rows=[(e['name'], e['variants'][0]['v'][0], e['variants'][0]['v'][4]) for e in D['examples']]))
    car.append(dict(t='stages', title=T[4], stages=stages, note=D['pdf']['clockNote'] + ' ' + SL['sourcesLine']))
    car.append(dict(t='qlist', title=SL['practiceHead'], items=SL['practice'], after=SL['practiceNext']))
    nodes = [dict(state=('Free tool' if f['state'] == 'Free on this site' else f['state']), name=f['name'], text=f['text'], here=f['state'] == 'You are here', coming=f['state'] == 'Coming soon', inside='') for f in D['fits']]
    car.append(dict(t='fitg', title=SL['fitsHead'], nodes=nodes, credit=''))
    car.append(dict(t='close', cta=dict(heading=D['cta']['heading'], body=D['cta']['body'])))
    return dict(meta=meta, infographic=info, carousel=car)


SPEC = {'FFW': spec_quadrant_ffwa, 'EMP': spec_sequence_emp, 'TCJ': spec_timeline_tcj}

# ------------------------------------------------------------------------------------------------
# Renderer
# ------------------------------------------------------------------------------------------------

def css(assets):
    fonts = ''.join(
        "@font-face{font-family:'Barlow';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}" %
        (w, b64(os.path.join(assets, 'barlow-latin-%d-normal.woff2' % w))) for w in (400, 500, 600, 700, 800))
    return fonts + """
:root{--navy:%s;--teal:%s;--amber:%s;--navy-lt:%s;--light:%s;--body:%s;--rule:%s;--white:%s;}
*{box-sizing:border-box;margin:0;padding:0}
html,body{font-family:'Barlow',sans-serif;color:var(--body);-webkit-font-smoothing:antialiased}
h1,h2{text-wrap:balance}
.tile{display:inline-flex;align-items:center;justify-content:center;border-radius:50%%;font-weight:800;color:#fff;flex:none}
.tile.dark{background:var(--navy)} .tile.lt{background:var(--teal)}
""" % (NAVY, TEAL, AMBER, NAVY_LT, LIGHT, BODY, RULE, WHITE)


def tile(letter, dark, size):
    return '<span class="tile %s" style="width:%dpx;height:%dpx;font-size:%dpx">%s</span>' % (
        'dark' if dark else 'lt', size, size, int(size * 0.52), esc(letter))


def bottom_html(text, s, label_w):
    return ('<div style="border:3px solid %s;border-top:none;height:%dpx;border-radius:0 0 10px 10px;margin:0 4%%"></div>'
            '<div style="margin-top:%dpx;font-weight:700;color:%s">%s</div>') % (TEAL, s(18), s(8), NAVY, esc(text))

def grid_html(g, scale=1.0, numbers=True, label_w=120, mid_w=96):
    """2 x 2 grid with axis labels and the four arrows. scale: 1.0 for the carousel slide."""
    s = lambda v: int(v * scale)
    cells = g['cells']
    def cell(k, pos):
        p = cells[k]
        bg = 'var(--navy)' if p['dark'] else 'var(--teal)'
        num = ('<span style="font-size:%dpx;font-weight:700;color:%s;margin-right:%dpx">%d</span>' % (
            s(26), AMBER if p['dark'] else WHITE, s(10), p['n'])) if numbers else ''
        dep = ('<div style="margin-top:%dpx;font-size:%dpx;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:%s">%s</div>' % (
            s(14), s(20), AMBER if p['dark'] else WHITE, esc(p['depth']))) if p.get('depth') else ''
        return ('<div style="grid-area:%s;background:%s;border-radius:%dpx;padding:%dpx %dpx;color:#fff;display:flex;flex-direction:column;justify-content:center">'
                '<div style="font-size:%dpx;font-weight:700;line-height:1.1">%s%s</div>'
                '<div style="font-size:%dpx;line-height:1.3;margin-top:%dpx">%s</div>%s</div>') % (
            pos, bg, s(14), s(26), s(22), s(36), num, esc(p['name']), s(25), s(10), esc(p['desc']), dep)
    A = g['arrows']
    lab = 'font-size:%dpx;font-weight:600;color:var(--navy);text-align:center;line-height:1.15' % s(22)
    axis = 'font-size:%dpx;font-weight:700;color:var(--teal);text-align:center;line-height:1.15' % s(22)
    axis2 = 'display:block;font-size:%dpx;font-weight:500;color:var(--body)' % s(20)
    arrow_h = lambda d: ('<svg width="%d" height="%d" viewBox="0 0 60 20"><line x1="%s" y1="10" x2="%s" y2="10" stroke="%s" stroke-width="3"/>'
                         '<polygon points="%s" fill="%s"/></svg>') % (s(60), s(20), '4' if d > 0 else '16', '44' if d > 0 else '56', TEAL,
                         '44,3 58,10 44,17' if d > 0 else '16,3 2,10 16,17', TEAL)
    two_h = ('<svg width="%d" height="%d" viewBox="0 0 60 20"><line x1="16" y1="10" x2="44" y2="10" stroke="%s" stroke-width="3"/>'
             '<polygon points="16,3 2,10 16,17" fill="%s"/><polygon points="44,3 58,10 44,17" fill="%s"/></svg>') % (s(60), s(20), TEAL, TEAL, TEAL)
    down = ('<svg width="%d" height="%d" viewBox="0 0 20 50"><line x1="10" y1="2" x2="10" y2="36" stroke="%s" stroke-width="3"/>'
            '<polygon points="3,34 10,48 17,34" fill="%s"/></svg>') % (s(20), s(50), TEAL, TEAL)
    cols, rows = g['cols'], g['rows']
    return ('<div style="display:grid;grid-template-columns:%dpx minmax(0,1fr) %dpx minmax(0,1fr);grid-template-rows:auto 1fr %dpx 1fr auto;'
            'grid-template-areas:\'. ch1 . ch2\' \'rh1 fr top wa\' \'. left . right\' \'rh2 fe . as\' \'. . bot bot\';column-gap:%dpx;row-gap:%dpx">'
            '<div style="grid-area:ch1;%s">%s<span style="%s">%s</span></div>'
            '<div style="grid-area:ch2;%s">%s<span style="%s">%s</span></div>'
            '<div style="grid-area:rh1;%s;align-self:center">%s<span style="%s">%s</span></div>'
            '<div style="grid-area:rh2;%s;align-self:center">%s<span style="%s">%s</span></div>'
            '%s%s%s%s'
            '<div style="grid-area:top;display:flex;flex-direction:column;align-items:center;justify-content:center;%s">%s<span>%s</span></div>'
            '<div style="grid-area:left;display:flex;align-items:center;justify-content:center;gap:%dpx">%s<span style="%s;text-align:left">%s</span></div>'
            '<div style="grid-area:right;display:flex;align-items:center;justify-content:center;gap:%dpx">%s<span style="%s;text-align:left">%s</span></div>'
            '<div style="grid-area:2/2/5/5;pointer-events:none"></div>'
            '</div>'
            '<div style="%s;margin-top:%dpx">%s</div>') % (
        label_w, mid_w, s(96), s(10), s(10),
        axis, esc(cols[0][0]), axis2, esc(cols[0][1]),
        axis, esc(cols[1][0]), axis2, esc(cols[1][1]),
        axis, esc(rows[0][0]), axis2, esc(rows[0][1]),
        axis, esc(rows[1][0]), axis2, esc(rows[1][1]),
        cell('fr', 'fr'), cell('wa', 'wa'), cell('fe', 'fe'), cell('as', 'as'),
        lab, two_h, esc(A['top']),
        s(10), down, lab, esc(A['left']),
        s(10), down, lab, esc(A['right']),
        lab + ';padding-left:%dpx' % label_w, s(12), bottom_html(A['bottom'], s, label_w))



# ---------------- shared pieces for the other layouts ----------------
TAGCOL = {'Assumed': BODY, 'Heard': TEAL, 'Observed': NAVY}

def statement_html(st, fs=1.0):
    f = lambda v: int(v * fs)
    rows = ''
    for i, (name, line) in enumerate(st['steps']):
        last = i == len(st['steps']) - 1
        rows += ('<div style="display:flex;gap:%dpx;align-items:center;padding:%dpx 0;border-top:2px solid var(--rule)">'
                 '<span class="tile %s" style="width:%dpx;height:%dpx;font-size:%dpx">%d</span>'
                 '<div style="width:%dpx;flex:none;font-size:%dpx;font-weight:700;color:var(--navy)">%s</div>'
                 '<div style="font-size:%dpx;line-height:1.3">%s</div></div>') % (
            f(20), f(14), 'lt' if last else 'dark', f(48), f(48), f(24), i + 1, f(200), f(25), esc(name), f(25), esc(line))
    rule = ' '.join(st.get('rule', []))
    return rows + '<div style="font-size:%dpx;font-weight:700;color:var(--teal);margin-top:%dpx">%s</div>' % (f(25), f(14), esc(rule))


def feeds_html(F, fs=1.0, label_w=260):
    f = lambda v: int(v * fs)
    head = ''.join('<div style="background:%s;color:#fff;font-weight:700;font-size:%dpx;text-align:center;padding:%dpx 4px;border-radius:8px">%s</div>' % (
        NAVY if q in ('fr', 'fe') else TEAL, min(f(22), 27), f(12), esc(n)) for q, n in F['quads'])
    body = ''
    for p in F['parts']:
        body += '<div style="display:flex;align-items:center;gap:%dpx"><span class="tile dark" style="width:%dpx;height:%dpx;font-size:%dpx">%s</span><span style="font-size:%dpx;font-weight:700;color:var(--navy)">%s</span></div>' % (
            f(12), f(40), f(40), f(21), p['letter'], f(23), esc(p['name']))
        for q, n in F['quads']:
            v = F['matrix'].get(p['k'], {}).get(q)
            chip = ''
            if v:
                bg = {'now': TEAL, 'later': WHITE, 'ev': NAVY}[v]; col = TEAL if v == 'later' else WHITE
                chip = '<span style="display:inline-block;background:%s;color:%s;border:2px solid %s;border-radius:999px;padding:%dpx %dpx;font-size:%dpx;font-weight:700">%s</span>' % (
                    bg, col, TEAL if v != 'ev' else NAVY, f(5), f(16), f(21), esc(F['marks'][v]))
            body += '<div style="background:var(--light);border-radius:8px;display:flex;align-items:center;justify-content:center;min-height:%dpx">%s</div>' % (f(58), chip)
    legend = ''.join('<div style="margin-top:%dpx"><b style="color:var(--navy)">%s:</b> %s</div>' % (f(4), esc(t.split(': ')[0]), esc(t.split(': ', 1)[1])) for v, t in F['legend'])
    note = '<div style="margin-top:%dpx;color:var(--navy)">%s</div>' % (f(8), esc(F['note'])) if F.get('note') else ''
    return ('<div style="display:grid;grid-template-columns:%dpx repeat(4,1fr);gap:%dpx;align-items:stretch"><div></div>%s%s</div>'
            '<div style="font-size:%dpx;line-height:1.35;margin-top:%dpx">%s%s</div>') % (label_w, f(8), head, body, f(22), f(14), legend, note)


def layers_html(L, fast, slow, fs=1.0):
    f = lambda v: int(v * fs); n = len(L); out = ''
    for i, l in enumerate(L):
        w = 100 - i * (70 / (n - 1))
        out += ('<div style="padding:%dpx 0;border-top:2px solid var(--rule)">'
                '<div style="display:flex;align-items:baseline;gap:%dpx"><span style="font-size:%dpx;font-weight:700;color:var(--teal)">%d</span>'
                '<span style="font-size:%dpx;font-weight:700;color:var(--navy)">%s</span></div>'
                '<div style="font-size:%dpx;line-height:1.3;margin-top:%dpx">%s</div>'
                '<div style="height:%dpx;width:%.0f%%;background:%s;border-radius:6px;margin-top:%dpx"></div></div>') % (
            f(14), f(14), f(28), i + 1, f(30), esc(l['name']), f(24), f(4), esc(l['desc']), f(12), w, TEAL if i == 0 else NAVY, f(10))
    ends = ('<div style="display:flex;justify-content:space-between;font-size:%dpx;font-weight:700;color:var(--teal);margin-bottom:%dpx">'
            '<span>%s: %s</span><span>%s: %s</span></div>') % (f(22), f(8), esc(fast), esc(L[0]['name']), esc(slow), esc(L[-1]['name']))
    return ends + out


def stages_html(S, cols=None, fs=1.0):
    f = lambda v: int(v * fs); out = ''
    if cols:
        out += ('<div style="display:grid;grid-template-columns:%dpx 1fr 1fr;gap:%dpx;font-size:%dpx;font-weight:700;color:var(--teal);'
                'text-transform:uppercase;letter-spacing:.06em;padding-bottom:%dpx">%s</div>') % (
            f(210), f(22), f(19), f(8), ''.join('<span>%s</span>' % esc(c) for c in cols))
    for i, st in enumerate(S):
        bg = 'var(--navy-lt)' if st['here'] else 'transparent'
        happens = '<div style="font-size:%dpx;line-height:1.3">%s</div>' % (f(22), esc(st['happens'])) if cols else ''
        grid = '%dpx 1fr 1fr' % f(210) if cols else '%dpx 1fr' % f(250)
        out += ('<div style="display:grid;grid-template-columns:%s;gap:%dpx;align-items:start;padding:%dpx %dpx;border-top:2px solid var(--rule);background:%s;border-radius:6px">'
                '<div style="display:flex;gap:%dpx;align-items:flex-start"><span class="tile %s" style="width:%dpx;height:%dpx;font-size:%dpx">%d</span>'
                '<span style="font-size:%dpx;font-weight:700;color:var(--navy);line-height:1.2">%s</span></div>%s'
                '<div style="font-size:%dpx;line-height:1.3;font-weight:600;color:var(--navy)">%s</div></div>') % (
            grid, f(22), f(12), f(10), bg, f(12), 'lt' if st['here'] else 'dark', f(38), f(38), f(19), i + 1, f(23), esc(st['label']), happens, f(22), esc(st['action']))
    return out


# ---------------- infographic ----------------
def render_infographic(spec, assets):
    m = spec['meta']; W = 1200
    logo_rev = b64(os.path.join(assets, 'gpsai-logo-reverse-tight.png'))
    out = []
    for b in spec['infographic']:
        t = b['t']
        if t == 'hero':
            out.append('''<section style="background:var(--navy);color:#fff;padding:64px 72px 56px">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:24px">
    <div style="font-size:24px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--amber)">%s</div>
    <img src="data:image/png;base64,%s" style="height:62px">
  </div>
  <h1 style="font-size:72px;font-weight:800;line-height:1.02;margin-top:30px">%s</h1>
  <div style="font-size:30px;font-weight:500;margin-top:18px;color:rgba(255,255,255,.9)">%s</div>
  <div style="font-size:%dpx;font-weight:%d;line-height:1.35;margin-top:30px;padding-top:26px;border-top:2px solid rgba(255,255,255,.25)">%s</div>%s
</section>''' % (esc(b['kicker']), logo_rev, esc(b['title']), esc(b['sub']), 27 if b.get('line_small') else 30, 500 if b.get('line_small') else 700, esc(b['line']),
                 ('<div style="font-size:22px;margin-top:18px;color:rgba(255,255,255,.88)">%s</div>' % esc(b['note'])) if b.get('note') else ''))
        elif t == 'grid':
            g = b['grid']
            out.append('''<section style="padding:56px 72px 24px">
  <h2 style="font-size:38px;font-weight:700;color:var(--navy);line-height:1.15;margin-bottom:30px">%s</h2>
  %s
  <div style="margin-top:22px;font-size:26px;font-weight:700;color:var(--teal)">%s</div>
</section>''' % (esc(g['title']), grid_html(g, 1.0), esc(b['depth_line'])))
        elif t == 'questions':
            rows = ''.join('''<div style="display:flex;align-items:center;gap:22px;padding:16px 0;border-top:2px solid var(--rule)">
  %s<div style="width:230px;font-size:26px;font-weight:700;color:var(--navy);flex:none">%s</div>
  <div style="font-size:26px;line-height:1.3">%s</div></div>''' % (tile(i['letter'], i['dark'], 54), esc(i['name']), esc(i['q'])) for i in b['items'])
            out.append('''<section style="padding:40px 72px 20px">
  <h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:14px">%s</h2>%s
</section>''' % (esc(b['title']), rows))
        elif t == 'respond':
            cards = ''.join('''<div style="background:%s;border-radius:14px;padding:22px 22px;display:flex;flex-direction:column;gap:12px">
  <div style="display:flex;align-items:center;gap:12px">%s<span style="font-size:24px;font-weight:700;color:var(--navy)">%s</span></div>
  <div style="font-size:24px;line-height:1.28;color:var(--body)">%s</div></div>''' % (
                'var(--navy-lt)' if i['dark'] else 'var(--light)', tile(i['letter'], i['dark'], 44), esc(i['name']), esc(i['text'])) for i in b['items'])
            out.append('''<section style="padding:36px 72px 40px">
  <h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:22px">%s</h2>
  <div style="display:grid;grid-template-columns:repeat(%d,1fr);gap:16px">%s</div>
</section>''' % (esc(b['title']), len(b['items']), cards))
        elif t == 'statement':
            st = b['s']
            out.append('<section style="padding:36px 72px 40px"><h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:16px">%s</h2>%s</section>' % (
                esc(st['title']), statement_html(st)))
        elif t == 'seq':
            rows = ''
            for j, p in enumerate(b['parts']):
                rows += '''<div style="display:flex;gap:22px;align-items:center;padding:16px 0;border-top:2px solid var(--rule)">
  %s<div style="flex:1"><div style="font-size:28px;font-weight:700;color:var(--navy)">%s</div><div style="font-size:24px;line-height:1.3;margin-top:4px">%s</div></div>
  <div style="flex:none;width:250px;font-size:22px;font-weight:700;color:var(--teal);line-height:1.25">→ %s</div></div>''' % (
                    tile(p['letter'], True, 54), esc(p['name']), esc(p['desc']), esc(p['feeds']))
            out.append('<section style="padding:52px 72px 20px"><h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:14px">%s</h2>%s<div style="font-size:24px;font-weight:600;color:var(--navy);margin-top:16px">%s</div></section>' % (
                esc(b['title']), rows, esc(b['hint'])))
        elif t == 'feeds':
            F = b['f']
            out.append('<section style="padding:36px 72px 40px"><h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:12px">%s</h2><p style="font-size:24px;line-height:1.35;margin-bottom:22px">%s</p>%s</section>' % (
                esc(F['title']), esc(F['intro']), feeds_html(F)))
        elif t == 'layers':
            out.append('<section style="padding:52px 72px 20px"><h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:20px">%s</h2>%s</section>' % (
                esc(b['title']), layers_html(b['layers'], b['fast'], b['slow'])))
        elif t == 'stages':
            out.append('<section style="padding:36px 72px 20px"><h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:18px">%s</h2>%s<div style="font-size:22px;margin-top:12px">%s</div></section>' % (
                esc(b['title']), stages_html(b['stages'], b['cols']), esc(b['note'])))
        elif t == 'qlist':
            items = ''.join('<div style="display:flex;gap:18px;align-items:center;padding:14px 0;border-top:2px solid var(--rule)">%s<div style="font-size:26px;line-height:1.3">%s</div></div>' % (
                tile(str(i + 1), True, 48), esc(q)) for i, q in enumerate(b['items']))
            out.append('<section style="padding:30px 72px 40px"><h2 style="font-size:38px;font-weight:700;color:var(--navy);margin-bottom:12px">%s</h2>%s<div style="font-size:26px;font-weight:700;color:var(--teal);margin-top:16px">%s</div></section>' % (
                esc(b['title']), items, esc(b['after'])))
        elif t == 'footer':
            out.append('''<footer style="margin-top:auto;background:var(--navy);color:#fff;padding:30px 72px;display:flex;justify-content:space-between;align-items:center;gap:30px">
  <div>%s%s
  <div style="font-size:22px;margin-top:6px;color:rgba(255,255,255,.88)">%s  ·  %s  ·  © Andrew Cooke %d</div></div>
</footer>''' % (('<div style="font-size:24px;font-weight:600">%s</div>' % esc(b['brand_line'])) if b.get('brand_line') else '', ('<div style="font-size:21px;margin-top:6px;color:rgba(255,255,255,.88)">%s</div>' % esc(b['extra'])) if b.get('extra') else '', esc(SIGNATURE), WEBSITE, YEAR))
    body = '\n'.join(out)
    return '<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8"><title>%s infographic</title><style>%s body{width:%dpx} .page{width:%dpx;display:flex;flex-direction:column;background:#fff}</style></head><body><div class="page" id="page">%s</div></body></html>' % (
        esc(m['kit']), css(assets), W, W, body)


# ---------------- carousel ----------------
CW, CH = 1080, 1350

def slide_shell(inner, n, total, dark, assets, pad='88px 84px 0'):
    logo = b64(os.path.join(assets, 'gpsai-logo-reverse-tight.png' if dark else 'gpsai-logo-tight.png'))
    bg = 'var(--navy)' if dark else '#fff'
    num_col = 'rgba(255,255,255,.85)' if dark else 'var(--body)'
    return '''<section class="slide" style="background:%s;color:%s">
  <div style="flex:1;display:flex;flex-direction:column;padding:%s">%s</div>
  <div style="display:flex;justify-content:space-between;align-items:center;padding:28px 84px 40px">
    <span style="font-size:24px;font-weight:600;letter-spacing:.1em;color:%s">%d / %d</span>
    <img src="data:image/png;base64,%s" style="height:54px">
  </div>
</section>''' % (bg, '#fff' if dark else 'var(--body)', pad, inner, num_col, n, total, logo)


def H(txt, size=58, col='var(--navy)', mb=36):
    return '<h2 style="font-size:%dpx;font-weight:700;line-height:1.08;color:%s;margin-bottom:%dpx">%s</h2>' % (size, col, mb, esc(txt))


def render_carousel(spec, assets):
    m = spec['meta']; slides = spec['carousel']; N = len(slides); out = []
    for i, s in enumerate(slides, 1):
        t = s['t']
        if t == 'cover':
            inner = '''<div style="font-size:30px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--amber)">%s</div>
<div style="font-size:28px;font-weight:500;margin-top:10px;color:rgba(255,255,255,.9)">%s</div>
<div style="flex:1;display:flex;align-items:center"><h1 style="font-size:104px;font-weight:800;line-height:1.0">%s</h1></div>
<div style="font-size:32px;font-weight:600;padding-bottom:20px;border-bottom:3px solid var(--amber);display:flex;justify-content:space-between;align-items:center">
  <span>%s</span><span style="display:flex;align-items:center;gap:12px;color:rgba(255,255,255,.9);font-size:28px">Swipe
  <svg width="40" height="20" viewBox="0 0 60 20"><line x1="2" y1="10" x2="44" y2="10" stroke="%s" stroke-width="4"/><polygon points="44,2 58,10 44,18" fill="%s"/></svg></span></div>''' % (
                esc(s['kicker']), esc(s['sub']), esc(s['hook']), esc(s['edition']), AMBER, AMBER)
            out.append(slide_shell(inner, i, N, True, assets)); continue
        if t == 'parts':
            rows = ''
            for j, p in enumerate(s['parts']):
                rows += '''<div style="display:flex;align-items:center;gap:26px;padding:22px 0;border-top:2px solid var(--rule)">
  %s<div style="flex:1"><div style="font-size:38px;font-weight:700;color:var(--navy)"><span style="color:var(--teal);margin-right:14px">%d</span>%s</div>
  <div style="font-size:30px;margin-top:4px">%s</div></div></div>''' % (tile(p['letter'], p['dark'], 76), p['n'], esc(p['name']), esc(p['depth']))
            inner = H(s['title'], 60, mb=26) + '<p style="font-size:30px;line-height:1.36">%s</p><div style="margin-top:30px">%s</div><div style="font-size:31px;font-weight:700;color:var(--teal);margin-top:20px">%s</div><div style="font-size:26px;margin-top:auto;padding-top:20px">%s</div>' % (
                esc(s['lede']), rows, esc(s['line']), esc(s.get('brand_line', '')))
        elif t == 'point':
            inner = '''<div style="font-size:26px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--teal)">%s</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<h2 style="font-size:80px;font-weight:800;line-height:1.04;color:var(--navy)">%s</h2>
<div style="width:120px;height:8px;background:var(--teal);margin:48px 0"></div>
<p style="font-size:42px;line-height:1.32">%s</p></div>''' % (esc(s['label']), esc(s['head']), esc(s['body']))
        elif t == 'grid':
            inner = H(s['grid']['title'], 56, mb=30) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % grid_html(s['grid'], 1.22, label_w=92, mid_w=104)
        elif t == 'example':
            rows = ''.join('''<div style="background:var(--light);border-radius:14px;padding:26px 28px;display:flex;gap:24px;align-items:center;margin-top:18px">
  %s<div><div style="font-size:28px;font-weight:700;color:var(--navy);letter-spacing:.02em">%s</div>
  <div style="font-size:33px;line-height:1.28;color:var(--navy);margin-top:4px">%s</div>
  <div style="font-size:33px;line-height:1.28;color:var(--teal);font-weight:700;margin-top:4px">%s</div></div></div>''' % (
                tile(r['letter'], r['dark'], 66), esc(r['name']), esc(r['said']), esc(r['means'])) for r in s['rows'])
            inner = H(s['title'], 56, mb=18) + '<p style="font-size:31px;line-height:1.35;margin-bottom:12px">%s</p><div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % (esc(s['ctx']), rows)
        elif t == 'questions':
            rows = ''.join('''<div style="display:flex;gap:26px;align-items:flex-start;padding:28px 0;border-top:2px solid var(--rule)">
  %s<div><div style="font-size:34px;font-weight:700;color:var(--navy)">%s</div>
  <div style="font-size:36px;line-height:1.3;margin-top:6px">%s</div></div></div>''' % (
                tile(q['letter'], q['dark'], 70), esc(q['name']), esc(q['q'])) for q in s['items'])
            inner = H(s['title'], 58, mb=20) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % rows
        elif t == 'turn':
            inner = '''<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div style="background:var(--teal);border-radius:22px;padding:70px 64px;color:#fff">
<h2 style="font-size:76px;font-weight:800;line-height:1.05">%s</h2>
<p style="font-size:44px;line-height:1.32;margin-top:36px">%s</p></div></div>''' % (esc(s['title']), esc(s['body']))
        elif t == 'fit':
            st = s['status']; boxes = ''
            for j, node in enumerate(s['path']):
                here = node['status'] == 'here'; coming = node['status'] == 'coming'
                ins = ''
                if here and s['inside']:
                    ins = '<div style="font-size:28px;margin-top:10px"><b style="color:var(--navy)">%s:</b> %s</div>' % (
                        esc(s['inside_label']), esc(', '.join(x['name'] + ' (' + st.get(x['status'], '').lower() + ')' for x in s['inside'])))
                boxes += '''<div style="border:%s;border-radius:16px;padding:24px 30px;background:%s">
  <div style="font-size:24px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:%s">%s</div>
  <div style="font-size:40px;font-weight:700;color:var(--navy);margin-top:4px">%s</div>
  <div style="font-size:30px;line-height:1.3;margin-top:4px">%s</div>%s</div>''' % (
                    ('5px solid var(--teal)' if here else ('3px dashed var(--navy)' if coming else '3px solid var(--navy)')),
                    '#fff', 'var(--body)' if coming else 'var(--teal)', esc(st.get(node['status'], '')), esc(node['name']), esc(node['role']), ins)
                if j < len(s['path']) - 1:
                    boxes += '<div style="padding:8px 0 8px 46px"><svg width="22" height="44" viewBox="0 0 20 50"><line x1="10" y1="2" x2="10" y2="36" stroke="%s" stroke-width="3"/><polygon points="3,34 10,48 17,34" fill="%s"/></svg></div>' % (TEAL, TEAL)
            inner = H(s['title'], 60, mb=34) + boxes + ('<p style="font-size:22px;line-height:1.35;margin-top:auto;padding-top:24px">%s</p>' % esc(s['credit']) if s['credit'] else '')
        elif t == 'close':
            cta = s['cta']; photo = b64(os.path.join(assets, 'andrew-cooke-square.jpg')); qr = b64(os.path.join(assets, 'discovery-qr.png'))
            book = BOOKING + '?utm_source=linkedin&utm_medium=social&utm_campaign=' + quote(m['campaign'])
            tool = m['tool_url'] + '?utm_source=linkedin&utm_medium=social&utm_campaign=' + quote(m['campaign'])
            inner = '''<div style="display:flex;gap:30px;align-items:center">
  <img src="data:image/jpeg;base64,%s" style="width:150px;height:150px;border-radius:50%%;border:4px solid var(--amber);object-fit:cover">
  <div><div style="font-size:40px;font-weight:700">%s</div><div style="font-size:28px;color:var(--amber);font-weight:600;margin-top:2px">%s</div>
  <div style="font-size:22px;line-height:1.4;margin-top:8px;color:rgba(255,255,255,.88)">%s</div></div></div>
<div style="height:4px;width:120px;background:var(--amber);margin:44px 0 40px"></div>
<h2 style="font-size:58px;font-weight:800;line-height:1.08">%s</h2>
<p style="font-size:34px;line-height:1.38;margin-top:26px;color:rgba(255,255,255,.92)">%s</p>
<div style="display:flex;gap:34px;align-items:center;margin-top:44px">
  <a href="%s" style="text-decoration:none;flex:1"><div style="background:var(--teal);color:#fff;border-radius:14px;padding:30px 34px;font-size:36px;font-weight:700;text-align:center">Book a free 30-minute discovery session</div></a>
  <div style="background:#fff;border-radius:12px;padding:12px;text-align:center"><img src="data:image/png;base64,%s" style="width:150px;height:150px;display:block"><div style="color:var(--navy);font-size:20px;font-weight:700;margin-top:4px">Scan to book</div></div></div>
<div style="font-size:30px;line-height:1.55;margin-top:44px;color:rgba(255,255,255,.92)">Try %s: <a href="%s" style="color:#fff;font-weight:700">%s &gt; Free tools</a><br>%s</div>
<div style="font-size:30px;font-weight:700;color:var(--amber);margin-top:auto;padding-top:20px">%s</div>''' % (
                photo, NAME, TITLE_SHORT, esc(BIO_SHORT), esc(cta.get('heading', '')), esc(cta.get('body', '')), book, qr,
                esc(m['tool_name']), tool, WEBSITE, EMAIL, esc(SIGNATURE))
            out.append(slide_shell(inner, i, N, True, assets, pad='80px 84px 0')); continue
        elif t == 'statement':
            st = s['s']
            inner = H(st['title'], 58, mb=20) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % statement_html(st, 1.3)
        elif t == 'intro_seq':
            chips = ''
            for j, p in enumerate(s['parts']):
                chips += '<div style="display:flex;align-items:center;gap:18px;padding:14px 0;border-top:2px solid var(--rule)">%s<span style="font-size:34px;font-weight:700;color:var(--navy)">%s</span></div>' % (
                    tile(p['letter'], True, 58), esc(p['name']))
            chips += '<div style="display:flex;align-items:center;gap:18px;padding:14px 0;border-top:2px solid var(--rule)"><span style="background:var(--teal);color:#fff;font-weight:800;font-size:28px;border-radius:10px;padding:10px 18px">FFWA</span><span style="font-size:30px;color:var(--teal);font-weight:700">→ then into FFWA</span></div>' if False else ''
            inner = H(s['title'], 60, mb=22) + '<p style="font-size:31px;line-height:1.36">%s</p><div style="margin-top:22px">%s</div><div style="font-size:30px;font-weight:700;color:var(--teal);margin-top:22px;line-height:1.3">%s</div><div style="font-size:24px;margin-top:auto;padding-top:20px">%s</div>' % (
                esc(s['lede']), chips, esc(s['two']), esc(s['brand_line']))
        elif t == 'seqslide':
            rows = ''
            for j, p in enumerate(s['parts']):
                rows += '<div style="display:flex;gap:22px;align-items:flex-start;padding:20px 0;border-top:2px solid var(--rule)">%s<div><div style="font-size:34px;font-weight:700;color:var(--navy)">%s</div><div style="font-size:28px;line-height:1.3;margin-top:4px">%s</div><div style="font-size:27px;font-weight:700;color:var(--teal);margin-top:6px">→ %s</div></div></div>' % (
                    tile(p['letter'], True, 58), esc(p['name']), esc(p['desc']), esc(p['feeds']))
            inner = H(s['title'], 58, mb=16) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div><div style="font-size:26px;font-weight:600;color:var(--navy);margin-top:12px">%s</div>' % (rows, esc(s['hint']))
        elif t == 'example_tags':
            rows = ''.join('<div style="background:var(--light);border-radius:14px;padding:22px 26px;display:flex;gap:22px;align-items:center;margin-top:16px">%s<div><div style="font-size:28px;font-weight:700;color:var(--navy)">%s</div><div style="font-size:31px;line-height:1.28;margin-top:4px">%s <b style="color:%s">[%s]</b></div></div></div>' % (
                tile(r['letter'], True, 58), esc(r['name']), esc(r['said']), TAGCOL.get(r['tag'], BODY), esc(r['tag'])) for r in s['rows'])
            inner = H(s['title'], 56, mb=18) + '<p style="font-size:31px;line-height:1.35;margin-bottom:8px">%s</p><div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % (esc(s['ctx']), rows)
        elif t == 'feeds':
            F = s['f']
            inner = H(F['title'], 58, mb=16) + '<p style="font-size:28px;line-height:1.35;margin-bottom:24px">%s</p><div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % (esc(F['intro']), feeds_html(F, 1.35, 230))
        elif t == 'fitg':
            boxes = ''
            for j, nd in enumerate(s['nodes']):
                ins = '<div style="font-size:28px;margin-top:10px">%s</div>' % esc(nd['inside']) if nd['inside'] else ''
                boxes += '<div style="border:%s;border-radius:16px;padding:24px 30px"><div style="font-size:24px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:%s">%s</div><div style="font-size:38px;font-weight:700;color:var(--navy);margin-top:4px;line-height:1.15">%s</div><div style="font-size:30px;line-height:1.3;margin-top:6px">%s</div>%s</div>' % (
                    '5px solid var(--teal)' if nd['here'] else ('3px dashed var(--navy)' if nd['coming'] else '3px solid var(--navy)'),
                    'var(--body)' if nd['coming'] else 'var(--teal)', esc(nd['state']), esc(nd['name']), esc(nd['text']), ins)
                if j < len(s['nodes']) - 1:
                    boxes += '<div style="padding:8px 0 8px 46px"><svg width="22" height="44" viewBox="0 0 20 50"><line x1="10" y1="2" x2="10" y2="36" stroke="%s" stroke-width="3"/><polygon points="3,34 10,48 17,34" fill="%s"/></svg></div>' % (TEAL, TEAL)
            inner = H(s['title'], 60, mb=34) + boxes + ('<p style="font-size:22px;line-height:1.35;margin-top:auto;padding-top:24px">%s</p>' % esc(s['credit']) if s['credit'] else '')
        elif t == 'bigtext':
            inner = '<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><p style="font-size:52px;line-height:1.24;font-weight:600;color:var(--navy)">%s</p></div><div style="font-size:26px;padding-top:20px">%s</div>' % (esc(s['text']), esc(s['brand_line']))
        elif t == 'layers':
            inner = H(s['title'], 60, mb=24) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div>' % layers_html(s['layers'], s['fast'], s['slow'], 1.22)
        elif t == 'industries':
            hd = ''.join('<div style="font-size:23px;font-weight:700;color:var(--teal);text-transform:uppercase;letter-spacing:.05em">%s</div>' % esc(h) for h in s['heads'])
            rows = ''.join('<div style="font-size:30px;font-weight:700;color:var(--navy);padding:20px 0;border-top:2px solid var(--rule)">%s</div><div style="font-size:30px;line-height:1.28;padding:20px 0;border-top:2px solid var(--rule)">%s</div><div style="font-size:30px;line-height:1.28;padding:20px 0;border-top:2px solid var(--rule)">%s</div>' % (
                esc(a), esc(b2), esc(c2)) for a, b2, c2 in s['rows'])
            inner = H(s['title'], 60, mb=30) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div style="display:grid;grid-template-columns:230px 1fr 1fr;column-gap:24px;row-gap:0">%s%s</div></div>' % (hd, rows)
        elif t == 'stages':
            inner = H(s['title'], 58, mb=18) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s</div><p style="font-size:22px;line-height:1.35;margin-top:14px">%s</p>' % (stages_html(s['stages'], None, 1.45), esc(s['note']))
        elif t == 'qlist':
            items = ''.join('<div style="display:flex;gap:24px;align-items:flex-start;padding:26px 0;border-top:2px solid var(--rule)">%s<div style="font-size:38px;line-height:1.28">%s</div></div>' % (
                tile(str(i + 1), True, 64), esc(q)) for i, q in enumerate(s['items']))
            inner = H(s['title'], 60, mb=16) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center">%s<div style="font-size:34px;font-weight:700;color:var(--teal);margin-top:24px">%s</div></div>' % (items, esc(s['after']))
        else:
            raise SystemExit('unknown slide type ' + t)
        out.append(slide_shell(inner, i, N, False, assets))
    return '<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8"><title>%s carousel</title><style>%s @page{size:%dpx %dpx;margin:0} .slide{width:%dpx;height:%dpx;display:flex;flex-direction:column;overflow:hidden;page-break-after:always;break-after:page}</style></head><body>%s</body></html>' % (
        esc(m['kit']), css(assets), CW, CH, CW, CH, '\n'.join(out))


# ------------------------------------------------------------------------------------------------
def build(content, edition, outdir, stem, assets):
    from playwright.sync_api import sync_playwright
    D = json.load(open(content, encoding='utf-8'))
    if 'kit' in D:
        V = [e for e in D['editions'] if e['key'] == edition][0]
        spec = SPEC[D['kit']['code']](D, V)
    else:   # Tasks change content file: one edition, timeline layout
        spec = SPEC['TCJ'](D, None)
    outdir = os.path.abspath(outdir); os.makedirs(outdir, exist_ok=True)
    ih = os.path.join(outdir, stem + '-Infographic_source.html'); ch = os.path.join(outdir, stem + '-Carousel_source.html')
    open(ih, 'w', encoding='utf-8').write(render_infographic(spec, assets))
    open(ch, 'w', encoding='utf-8').write(render_carousel(spec, assets))
    res = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': 1200, 'height': 1800}, device_scale_factor=2)
        pg.goto('file://' + ih); pg.wait_for_timeout(300)
        h = pg.evaluate("document.getElementById('page').scrollHeight")
        pg.set_viewport_size({'width': 1200, 'height': h})
        png = os.path.join(outdir, stem + '-Infographic_' + VERSION + '.png'); pg.screenshot(path=png, full_page=True)
        pdf = os.path.join(outdir, stem + '-Infographic_' + VERSION + '.pdf')
        pg.pdf(path=pdf, width='1200px', height='%dpx' % h, print_background=True, page_ranges='1')
        res['infographic_height'] = h
        pg2 = br.new_page(viewport={'width': CW, 'height': CH}, device_scale_factor=2)
        pg2.goto('file://' + ch); pg2.wait_for_timeout(300)
        # overflow check: content taller than the slide
        res['overflow'] = pg2.evaluate("""[...document.querySelectorAll('.slide')].map((s,i)=>{const r=s.getBoundingClientRect(),f=s.lastElementChild.getBoundingClientRect(),c=s.firstElementChild;const wide=[...s.querySelectorAll('*')].some(e=>e.children.length==0&&e.getBoundingClientRect().width>0&&e.getBoundingClientRect().right>r.right-60);return (f.bottom>r.bottom+1||c.scrollHeight>c.clientHeight+1||wide)?i+1:0}).filter(Boolean)""")
        cpdf = os.path.join(outdir, stem + '-Carousel_' + VERSION + '.pdf')
        pg2.pdf(path=cpdf, width='%dpx' % CW, height='%dpx' % CH, print_background=True)
        sd = os.path.join(outdir, stem + '-Carousel_' + VERSION + '_slides'); os.makedirs(sd, exist_ok=True)
        n = pg2.evaluate("document.querySelectorAll('.slide').length")
        for k in range(n):
            el = pg2.query_selector_all('.slide')[k]
            el.screenshot(path=os.path.join(sd, '%s-Carousel_slide-%02d.png' % (stem, k + 1)))
        res['slides'] = n
        br.close()
    return res


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('content'); ap.add_argument('edition'); ap.add_argument('outdir'); ap.add_argument('stem')
    ap.add_argument('--assets', default=str(HERE / 'assets' / 'social'))
    ap.add_argument('--version', default='draft-v01')
    a = ap.parse_args()
    VERSION = a.version
    print(json.dumps(build(a.content, a.edition, a.outdir, a.stem, a.assets)))
