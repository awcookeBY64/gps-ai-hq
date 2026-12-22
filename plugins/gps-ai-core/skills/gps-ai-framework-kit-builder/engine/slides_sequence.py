# Sequence layout slides for build_slides.py (run inside its namespace: prs, V, C, D, N, VKEY, helpers).
# Seven slides, each with speaker notes from the edition's notes (keys in brackets):
#   1 the hook (title)   2 why it matters (why)   3 the parts in order, one per click (map)
#   4 a worked example (example)   5 the opening question for each part (questions)
#   6 how each part feeds FFWA, a grid with no crossing lines (ffwa)   7 where it fits, and the practice task (fit)
# Click groups are bN_; shapes whose names contain _c_ wipe in, the rest fade. Body 20pt; 18pt only for labels.
FL = dict(C['feeds_label'], **V.get('feeds_label', {}))
FLS = dict(FL, **C.get('slides', {}).get('feeds_label', {}), **V.get('slide_feeds_label', {}))
K = D['kit']; FILL = K.get('fill_order', K['elements']); n = len(FILL)
X0, XW = 0.7, 11.93
TAGC = {'Assumed': BODY, 'Heard': TEAL, 'Observed': NAVY}
def chevron(s, name, x, y, w, h, col):
    c = rect(s, name, x, y, w, h, fill=col, shape=MSO_SHAPE.ISOSCELES_TRIANGLE); c.rotation = 90; return c
def down(s, name, x, y, h, col):
    line(s, name, x, y, x, y + h, col, 3.0, head=True)

# 1. The hook
a = new_slide(V['title'])
tb(a, 'lede', X0, 1.75, XW, 1.3, V['lede'], 22, BODY)
FWD = 1.7; PG = 0.5; PW = (XW - FWD - n * PG) / n; PY = 3.45
for i, k in enumerate(FILL):
    x = X0 + i * (PW + PG)
    rect(a, 'p_r_' + k, x, PY, PW, 1.55, fill=WHITE, line=NAVY)
    letter(a, 'p_n_' + k, x + 0.15, PY + 0.15, 0.5, str(i + 1), NAVY, 20)
    tb(a, 'p_t_' + k, x + 0.12, PY + 0.75, PW - 0.2, 0.75, C['names'][k], 20, NAVY, bold=True)
    if i < n - 1: chevron(a, 'p_a_%d' % i, x + PW + 0.1, PY + 0.62, 0.3, 0.32, TEAL)
fx = X0 + n * (PW + PG)
chevron(a, 'p_a_last', fx - PG + 0.1, PY + 0.62, 0.3, 0.32, TEAL)
rect(a, 'ffwa_r', fx, PY, XW + X0 - fx, 1.55, fill=TEAL, line=TEAL)
tb(a, 'ffwa_t', fx + 0.12, PY, XW + X0 - fx - 0.24, 1.55, 'FFWA', 24, WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tb(a, 'two', X0, 5.2, XW, 1.0, C['two_tools'], 22, NAVY, bold=True)
if C.get('credit_line'): tb(a, 'credit', X0, 6.3, XW, 0.55, (C.get('brand_line', 'GPS-AI') + '. ' + C['credit_line']), 20, BODY)
set_notes(a, V['notes']['title'])

# 2. Why it matters
b = new_slide(SL.get('why_title', 'Why it matters'))
CW3 = (XW - 0.5) / 3
for i, (h, t) in enumerate(V['why']):
    x = X0 + i * (CW3 + 0.25); g = 'b%d' % (i + 1)
    rect(b, g + '_r', x, 1.75, CW3, 4.6, fill=LIGHT)
    tb(b, g + '_t', x + 0.3, 2.0, CW3 - 0.6, 4.1, [[(h, 24, NAVY, True)], [(' ', 12, BODY, False)], [(t, 20, BODY, False)]], 24, NAVY)
set_notes(b, V['notes']['why'])

# 3. The parts, in order (one per click), with an arrow to the next
c = new_slide(SL.get('map_title', C.get('map_heading', 'The parts, in order')))
GAP = 0.36; CW = (XW - GAP * (n - 1)) / n; CY, CH = 1.65, 4.7
for i, k in enumerate(FILL):
    g = 'b%d' % (i + 1); x = X0 + i * (CW + GAP)
    rect(c, g + '_r_card_' + k, x, CY, CW, CH, fill=WHITE, line=NAVY)
    letter(c, g + '_t_num_' + k, x + 0.18, CY + 0.18, 0.55, str(i + 1), NAVY, 20)
    tb(c, g + '_t_name_' + k, x + 0.15, CY + 0.8, CW - 0.3, 0.75, C['names'][k], 22, NAVY, bold=True)
    tb(c, g + '_t_desc_' + k, x + 0.15, CY + 1.55, CW - 0.3, 2.35, V['desc'][k], 20, BODY)
    tb(c, g + '_t_feed_' + k, x + 0.15, CY + 3.85, CW - 0.3, 0.8, [[('→ ' + FLS[k], 20, TEAL, True)]], 20, TEAL)
    if i < n - 1: chevron(c, g + '_a_' + k, x + CW + 0.08, CY + CH / 2 - 0.15, 0.26, 0.3, TEAL)
tb(c, 'hint', X0, 6.62, XW, 0.4, SL.get('map_hint', ''), 20, BODY)
set_notes(c, V['notes']['map'])

# 4. A worked example
ex = V['examples'][D['industries'][0][0]]
d = new_slide(SL.get('example_title', 'Worked example') + ': ' + ex['who'])
tb(d, 'ctx', X0, 1.62, XW, 0.45, ex['context'][0].upper() + ex['context'][1:] + '.', 20, BODY)
RY, RH = 2.2, 0.92
for i, k in enumerate(FILL):
    g = 'b%d' % (i + 1); y = RY + i * RH
    rect(d, g + '_r_' + k, X0, y, XW, RH - 0.1, fill=LIGHT)
    letter(d, g + '_n_' + k, X0 + 0.15, y + 0.16, 0.5, str(i + 1), NAVY, 20)
    tb(d, g + '_p_' + k, X0 + 0.8, y, 2.45, RH - 0.1, C['names'][k], 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    t, tag = ex['entries'].get(k, [['', '']])[0]
    runs = [(t + '  ', 20, BODY, False), ('[' + tag + ']', 20, TAGC.get(tag, BODY), True)]
    tb(d, g + '_e_' + k, X0 + 3.35, y + 0.05, XW - 3.5, RH - 0.2, [runs], 20, BODY, anchor=MSO_ANCHOR.MIDDLE)
set_notes(d, V['notes']['example'])

# 5. The opening question for each part
e = new_slide(SL.get('questions_title', 'One question to open each part'))
for i, k in enumerate(FILL):
    g = 'b%d' % (i + 1); y = 1.75 + i * 0.9
    letter(e, g + '_n_' + k, X0, y + 0.1, 0.5, str(i + 1), NAVY, 20)
    tb(e, g + '_p_' + k, X0 + 0.7, y, 2.6, 0.75, C['names'][k], 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    tb(e, g + '_q_' + k, X0 + 3.4, y, XW - 3.4, 0.75, V['q'][k]['open'], 20, BODY, anchor=MSO_ANCHOR.MIDDLE)
tb(e, 'more', X0, 6.4, XW, 0.45, SL.get('questions_more', 'The page has two more for each part: one to go deeper, one to check you have understood.'), 20, TEAL, bold=True)
set_notes(e, V['notes']['questions'])

# 6. How each part feeds FFWA: parts down the side, quadrants across the top, no crossing lines
f = new_slide(C.get('feeds_heading', 'How each part feeds FFWA'))
Q = ['fr', 'fe', 'wa', 'as']; MX = C['feeds_matrix']; MK = C['feeds_marks']
LW = 3.3; QW = (XW - LW - 0.1 * 4) / 4; HY = 1.6; RH6 = 0.68
for j, q in enumerate(Q):
    x = X0 + LW + 0.1 + j * (QW + 0.1); col = NAVY if q in ('fr', 'fe') else TEAL
    rect(f, 'h_' + q, x, HY, QW, 0.6, fill=col)
    tb(f, 'h_t_' + q, x, HY, QW, 0.6, C['ffwa_names'][q], 20, WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
for i, k in enumerate(FILL):
    g = 'b%d' % (i + 1); y = HY + 0.75 + i * RH6
    letter(f, 'n_' + k, X0, y + 0.11, 0.5, str(i + 1), NAVY, 20)
    tb(f, 'p_' + k, X0 + 0.6, y, LW - 0.6, RH6 - 0.08, C['names'][k], 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    for j, q in enumerate(Q):
        x = X0 + LW + 0.1 + j * (QW + 0.1)
        rect(f, 'cell_%s_%s' % (k, q), x, y, QW, RH6 - 0.08, fill=LIGHT)
        v = MX.get(k, {}).get(q)
        if v:
            fill = {'now': TEAL, 'later': WHITE, 'ev': NAVY}[v]; tc = TEAL if v == 'later' else WHITE
            m = rect(f, '%s_m_%s_%s' % (g, k, q), x + QW / 2 - 0.75, y + 0.12, 1.5, RH6 - 0.32, fill=fill, line=TEAL, lw=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
            tf = m.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            for at in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, at, 0)
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = MK[v]
            r.font.name = 'Calibri'; r.font.size = Pt(20); r.font.bold = True; r.font.color.rgb = tc
leg = []
for v, t in C['feeds_legend']:
    leg += [(t.split(': ')[0] + ': ', 20, NAVY, True), (SL.get('legend_short', {}).get(v, t.split(': ', 1)[1]) + '.   ', 20, BODY, False)]
paras = [leg] + ([[(V.get('slide_feeds_note', V['feeds_note']), 20, NAVY, False)]] if V.get('feeds_note') else [])
tb(f, 'legend', X0, 5.95, XW, 1.05, paras, 20, BODY)
set_notes(f, V['notes']['ffwa'])

# 7. Where it fits, and your turn
h = new_slide(C.get('fit_heading', 'Where this fits'))
F = V.get('fit', {}); PX, PWD = X0, 6.0; y = 1.7
for i, node in enumerate(F.get('path', [])):
    here = node['status'] == 'here'; coming = node['status'] == 'coming'
    ins = (C['fit_inside'] + ': ' + ', '.join(x['name'] + ' (' + C['fit_status'][x['status']].lower() + ')' for x in F.get('inside', []))) if node.get('lens') == 'FFWA' and F.get('inside') else ''
    bh = 1.25 + (0.35 if len(node['role']) > 42 else 0) + ((0.4 if len(ins) <= 42 else 0.75) if ins else 0)
    r = rect(h, 'b1_r_fit_%d' % i, PX, y, PWD, bh, fill=WHITE, line=TEAL if here else NAVY, lw=3.0 if here else 1.5)
    if coming: r.line.dash_style = 4
    lines_ = [[(C['fit_status'][node['status']], 20, TEAL if not coming else BODY, True)], [(node['name'], 22, NAVY, True)], [(node['role'], 20, BODY, False)]]
    if node.get('lens') == 'FFWA' and F.get('inside'):
        lines_.append([(C['fit_inside'] + ': ', 20, NAVY, True)] + [(x['name'] + ' (' + C['fit_status'][x['status']].lower() + ')' + (', ' if j < len(F['inside']) - 1 else ''), 20, BODY, False) for j, x in enumerate(F['inside'])])
    tb(h, 'b1_t_fit_%d' % i, PX + 0.2, y + 0.1, PWD - 0.4, bh - 0.2, lines_, 20, NAVY)
    y += bh
    if i < len(F['path']) - 1: down(h, 'b1_c_fit_%d' % i, PX + 0.6, y + 0.03, 0.28, TEAL); y += 0.34
rect(h, 'b2_r_turn', 7.0, 1.7, X0 + XW - 7.0, 2.9, fill=TEAL)
tb(h, 'b2_t_turn', 7.3, 1.95, X0 + XW - 7.6, 2.5, [[(SL.get('turn_title', 'Your turn'), 26, WHITE, True)], [(' ', 12, WHITE, False)], [(V.get('practice', '').replace('Your turn. ', ''), 22, WHITE, False)]], 22, WHITE)
if F.get('credit'): tb(h, 'credit', 7.0, 4.8, X0 + XW - 7.0, 1.7, F['credit'], 20, BODY)
set_notes(h, V['notes']['fit'])
