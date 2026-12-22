# Quadrant layout, seven slides (v1.10, 26 Nov 2026), run inside build_slides.py's namespace (prs, V, C, D, SL, helpers,
# and slide_iceberg, slide_grid, slide_statement). Used when the edition's notes include 'title'.
# Every kit explains itself: one order everywhere (kit.elements), framework named before it is needed, where it fits.
#   People editions:   1 hook  2 why it matters  3 iceberg  4 grid  5 worked example  6 one question per quadrant  7 where it fits
#   Customer editions: 1 hook  2 why it matters  3 iceberg  4 grid  5 one question per quadrant  6 the statement  7 where it fits
# Speaker notes from the edition's notes: title, why, iceberg, grid, example, questions, statement, fit (one line per [click]).
# Click groups are bN_; shapes whose names contain _c_ wipe in, the rest fade. All meaningful text 20pt or more.
X0, XW = 0.7, 11.93
EL = D['kit']['elements']; n = len(EL)
QCOL = lambda k: NAVY if k in ('fr', 'fe') else TEAL
NS = V.get('next_step') or D['settings'].get('next_step') or {}

def q_hook():
    a = new_slide(V.get('hook', V['title']))
    tb(a, 'lede', X0, 1.7, XW, 1.9, V['lede'], 22, BODY)
    GAP = 0.5; PW = (XW - GAP * (n - 1)) / n; PY = 3.5; PH = 2.5
    for i, k in enumerate(EL):
        x = X0 + i * (PW + GAP)
        rect(a, 'p_r_' + k, x, PY, PW, PH, fill=WHITE, line=QCOL(k))
        letter(a, 'p_l_' + k, x + 0.2, PY + 0.2, 0.75, C['letters'][k], QCOL(k), 28)
        tb(a, 'p_t_' + k, x + 0.2, PY + 1.05, PW - 0.3, 0.55, [[(str(i + 1) + '  ', 20, TEAL, True), (C['names'][k], 22, NAVY, True)]], 22, NAVY)
        if C.get('depth'): tb(a, 'p_d_' + k, x + 0.2, PY + 1.6, PW - 0.3, 0.85, C['depth'][k], 20, BODY)
        if i < n - 1:
            c = rect(a, 'p_a_%d' % i, x + PW + 0.12, PY + PH / 2 - 0.15, 0.27, 0.3, fill=TEAL, line=TEAL, shape=MSO_SHAPE.ISOSCELES_TRIANGLE); c.rotation = 90
    if SL.get('brand_line'): tb(a, 'brand_line', X0, 6.15, XW, 0.5, SL['brand_line'], 20, BODY)
    set_notes(a, V['notes']['title'])

def q_why():
    b = new_slide(SL.get('why_title', 'Why it matters'))
    CW3 = (XW - 0.5) / 3
    for i, (h, t) in enumerate(V['why']):
        x = X0 + i * (CW3 + 0.25); g = 'b%d' % (i + 1)
        rect(b, g + '_r', x, 1.75, CW3, 4.6, fill=LIGHT)
        tb(b, g + '_t', x + 0.3, 2.0, CW3 - 0.6, 4.1, [[(h, 24, NAVY, True)], [(' ', 12, BODY, False)], [(t, 20, BODY, False)]], 24, NAVY)
    set_notes(b, V['notes']['why'])

def q_example():
    key = D['industries'][0][0]; P = V['people'][key]; st = SL.get('example_stage', 'during')
    stl = {s[0]: s for s in V.get('stages', [])}.get(st)
    d = new_slide(SL.get('example_title', 'Worked example') + ': ' + P['who'])
    ctx = P['change'][0].upper() + P['change'][1:] + ('. ' + stl[1] + ' (' + stl[2] + ').' if stl else '.')
    tb(d, 'ctx', X0, 1.6, XW, 0.5, ctx, 20, BODY)
    RY, RH = 2.25, 1.08
    for i, k in enumerate(EL):
        g = 'b%d' % (i + 1); y = RY + i * RH
        rect(d, g + '_r_' + k, X0, y, XW, RH - 0.12, fill=LIGHT)
        letter(d, g + '_n_' + k, X0 + 0.15, y + 0.2, 0.55, C['letters'][k], QCOL(k), 22)
        tb(d, g + '_p_' + k, X0 + 0.85, y, 2.3, RH - 0.12, C['names'][k], 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        said, means = P['st'][st][k]
        tb(d, g + '_e_' + k, X0 + 3.2, y + 0.02, XW - 3.35, RH - 0.16, [[(said, 20, NAVY, False)], [(means, 20, TEAL, True)]], 20, BODY, anchor=MSO_ANCHOR.MIDDLE)
    set_notes(d, V['notes']['example'])

def q_questions():
    e = new_slide(SL.get('questions_title', 'One question to open each quadrant'))
    for i, k in enumerate(EL):
        g = 'b%d' % (i + 1); y = 1.75 + i * 1.0
        letter(e, g + '_n_' + k, X0, y + 0.1, 0.55, C['letters'][k], QCOL(k), 22)
        tb(e, g + '_p_' + k, X0 + 0.75, y, 2.5, 0.8, C['names'][k], 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        q = V['q'][k]; tb(e, g + '_q_' + k, X0 + 3.35, y, XW - 3.35, 0.8, q.get('open') or q.get('ask'), 20, BODY, anchor=MSO_ANCHOR.MIDDLE)
    tb(e, 'more', X0, 6.0, XW, 0.8, V.get('slide_questions_more', SL.get('questions_more', '')), 20, TEAL, bold=True)
    set_notes(e, V['notes']['questions'])

def q_fit():
    h = new_slide(C.get('fit_heading', 'Where this fits'))
    F = V.get('fit', {}); PX, PWD = X0, 6.0; y = 1.65; FS = C.get('fit_status', {})
    path = F.get('path', [])
    for i, node in enumerate(path):
        here = node['status'] == 'here'; coming = node['status'] == 'coming'
        bh = 1.2 if len(node['role']) <= 42 else 1.55
        if here and F.get('inside'):
            ins = ', '.join(x['name'] + ' (' + FS.get(x['status'], '').lower() + ')' for x in F['inside'])
            bh += 0.4 if len(ins) <= 30 else 0.72
        r = rect(h, 'b1_r_fit_%d' % i, PX, y, PWD, bh, fill=WHITE, line=TEAL if here else NAVY, lw=3.0 if here else 1.5)
        if coming: r.line.dash_style = 4
        lines_ = [[(FS.get(node['status'], ''), 20, BODY if coming else TEAL, True)], [(node['name'], 22, NAVY, True)], [(node['role'], 20, BODY, False)]]
        if here and F.get('inside'):
            lines_.append([(C.get('fit_inside', 'Inside FFWA') + ': ', 20, NAVY, True)] + [(x['name'] + ' (' + FS.get(x['status'], '').lower() + ')' + (', ' if j < len(F['inside']) - 1 else ''), 20, BODY, False) for j, x in enumerate(F['inside'])])
        tb(h, 'b1_t_fit_%d' % i, PX + 0.2, y + 0.08, PWD - 0.4, bh - 0.16, lines_, 20, NAVY)
        y += bh
        if i < len(path) - 1: line(h, 'b1_c_fit_%d' % i, PX + 0.6, y + 0.03, PX + 0.6, y + 0.3, TEAL, 3.0, head=True); y += 0.34
    rect(h, 'b2_r_turn', 7.0, 1.65, X0 + XW - 7.0, 3.25, fill=TEAL)
    tb(h, 'b2_t_turn', 7.3, 1.9, X0 + XW - 7.6, 2.85, [[(SL.get('turn_title', 'Your turn'), 26, WHITE, True)], [(' ', 12, WHITE, False)], [(NS.get('body', ''), 20, WHITE, False)]], 22, WHITE)
    if F.get('credit'): tb(h, 'credit', 7.0, 5.05, X0 + XW - 7.0, 1.6, F['credit'], 20, BODY)
    set_notes(h, V['notes']['fit'])

q_hook(); q_why(); slide_iceberg(); slide_grid()
if V.get('slide_statement'):
    q_questions(); slide_statement()
else:
    q_example(); q_questions()
q_fit()
