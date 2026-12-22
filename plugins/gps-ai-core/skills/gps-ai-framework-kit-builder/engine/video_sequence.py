# Sequence layout video for render_video.py (run inside its namespace).
# Scene 0: an opening card (what this is).  Scene 1: the parts appear one by one, left to right, in order.
# Scene 2: how each part feeds FFWA, a grid filled row by row (no crossing lines).
# Scene 3: where this fits (the path of tools), then the two-tools line.
import textwrap
FL = dict(C['feeds_label'], **V.get('feeds_label', {}))
FLS = dict(FL, **C.get('slides', {}).get('feeds_label', {}), **V.get('slide_feeds_label', {}))
K = D['kit']; FILL = K.get('fill_order', K['elements']); N = len(FILL)
X0, XW = 0.7, 11.93
GAP = 0.36; CW = (XW - GAP * (N - 1)) / N; CY, CH = 1.7, 4.45
S1 = 4.6; T_PART = [S1 + 0.6 + i * 5.0 for i in range(N)]
SB = T_PART[-1] + 3.0; S2 = SB + 6.0; T_ROW = [S2 + 0.9 + i * 1.3 for i in range(N)]
S3 = T_ROW[-1] + 4.5; DUR = S3 + 6.5
Q = ['fr', 'fe', 'wa', 'as']; MX = C.get('feeds_matrix', {}); MK = C.get('feeds_marks', {})
F = V.get('fit', {})

def scene_alpha(sec, t0, t1):
    a_in = 1.0 if t0 == 0 else clip((sec - t0) / 0.5)
    a_out = 1.0 if t1 is None else 1 - clip((sec - (t1 - 0.5)) / 0.5)
    return a_in * a_out if sec >= t0 - 0.01 else 0.0

def chev(ax, x, y, a, c=TEAL):
    ax.add_patch(Polygon([(x, y - 0.16), (x + 0.24, y), (x, y + 0.16)], closed=True, color=c, lw=0, alpha=a))

def frame(sec, path):
    fig = plt.figure(figsize=(W, H), dpi=DPI); fig.patch.set_facecolor('white')
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    tx = lambda x, y, s, size, c, **k: ax.text(x, y, s, fontsize=size, color=c, **k)
    tx(12.62, 0.45, 'GPS-AI', 12, NAVY, weight='bold', ha='right', va='center')
    tx(0.92, 7.13, VID['footer'], 12, BODY, va='center')
    a0, a1, ab, a2, a3 = scene_alpha(sec, 0, S1), scene_alpha(sec, S1, SB), scene_alpha(sec, SB, S2), scene_alpha(sec, S2, S3), scene_alpha(sec, S3, None)
    # Scene 0: opening card
    if a0 > 0:
        tx(0.7, 2.6, VID.get('open_title', K['name']), 54, NAVY, weight='bold', va='center', alpha=a0)
        ax.add_patch(Rectangle((0.7, 3.25), 1.6, 0.09, color=TEAL, lw=0, alpha=a0))
        tx(0.7, 3.95, VID.get('open_sub', ''), 28, BODY, va='center', alpha=a0)
        tx(0.7, 4.75, V['label'], 22, TEAL, weight='bold', va='center', alpha=a0)
        if C.get('credit_line'): tx(0.7, 6.3, C.get('brand_line', 'GPS-AI') + '. ' + C['credit_line'], 18, BODY, va='center', alpha=a0)
    # Scenes 1 to 3 share the title band
    for a, title in ((a1, V['title']), (ab, C.get('tags_heading', 'Mark every entry')), (a2, C.get('feeds_heading', 'How each part feeds FFWA')), (a3, C.get('fit_heading', 'Where this fits'))):
        if a > 0:
            tx(0.7, 0.88, title, 30, NAVY, weight='bold', va='center', alpha=a)
            ax.add_patch(Rectangle((0.7, 1.36), 1.6, 0.07, color=TEAL, lw=0, alpha=a))
    if a1 > 0:
        cur = max([i for i, t in enumerate(T_PART) if sec >= t] or [-1])
        for i, k in enumerate(FILL):
            a = clip((sec - T_PART[i]) / 0.5) * a1
            if a <= 0: continue
            x = X0 + i * (CW + GAP); on = (i == cur)
            ax.add_patch(Rectangle((x, CY), CW, CH, facecolor='white', edgecolor=TEAL if on else NAVY, lw=3.5 if on else 2, alpha=a))
            ax.add_patch(plt.Circle((x + 0.45, CY + 0.45), 0.27, color=NAVY, alpha=a))
            tx(x + 0.45, CY + 0.46, str(i + 1), 18, 'white', weight='bold', ha='center', va='center', alpha=a)
            tx(x + 0.18, CY + 0.95, textwrap.fill(C['names'][k], 14), 20, NAVY, weight='bold', va='top', alpha=a)
            tx(x + 0.18, CY + 1.85, textwrap.fill(V['desc'][k], 19), 16, BODY, va='top', alpha=a, linespacing=1.3)
            tx(x + 0.18, CY + CH - 0.2, textwrap.fill('→ ' + FLS[k], 19), 16, TEAL, weight='bold', va='bottom', alpha=a)
            if i < N - 1: chev(ax, x + CW + 0.06, CY + CH / 2, a)
        if cur >= 0:
            k = FILL[cur]
            tx(0.7, 6.6, textwrap.fill(V.get('ask_label', C.get('ask_label', 'Ask them')) + ': ' + V['q'][k]['open'], 100), 20, NAVY, weight='bold', va='center', alpha=a1)
    if ab > 0:
        ex = V['examples'][D['industries'][0][0]]; k = FILL[1]; t, tag = ex['entries'][k][0]
        TAGC = {'Assumed': BODY, 'Heard': TEAL, 'Observed': NAVY}
        for i, (tg, meaning) in enumerate(C['tag_key']):
            ta = clip((sec - (SB + 0.5 + i * 0.7)) / 0.4) * ab; y = 1.95 + i * 0.75
            fill = NAVY if tg == 'Observed' else 'white'; ec = TAGC[tg]
            ax.add_patch(Rectangle((0.7, y), 1.7, 0.52, facecolor=fill, edgecolor=ec, lw=2, alpha=ta))
            tx(1.55, y + 0.26, tg, 18, 'white' if tg == 'Observed' else ec, weight='bold', ha='center', va='center', alpha=ta)
            tx(2.65, y + 0.26, meaning[0].upper() + meaning[1:], 20, BODY, va='center', alpha=ta)
        ea = clip((sec - (SB + 2.8)) / 0.5) * ab
        ax.add_patch(Rectangle((7.0, 1.95), 5.63, 2.0, facecolor='#F4F6F9', edgecolor='#F4F6F9', lw=0, alpha=ea))
        tx(7.25, 2.3, C['names'][k] + ' (example)', 16, NAVY, weight='bold', va='center', alpha=ea)
        tx(7.25, 2.65, textwrap.fill(t, 42), 18, BODY, va='top', alpha=ea, linespacing=1.3)
        tx(7.25, 3.65, tag, 18, TAGC[tag] if tag != 'Observed' else NAVY, weight='bold', va='center', alpha=ea)
        ca = clip((sec - (SB + 4.0)) / 0.5) * ab
        ax.add_patch(Rectangle((0.7, 4.75), 3.6, 0.7, color=TEAL, lw=0, alpha=ca))
        tx(2.5, 5.1, C.get('carry_label', 'Carry this into FFWA'), 18, 'white', weight='bold', ha='center', va='center', alpha=ca)
        cw = dict(C['carry'], **V.get('carry', {}))['what']; cw = cw if cw.endswith('.') else cw + '.'
        tx(4.6, 5.1, textwrap.fill(cw, 70), 16, BODY, va='center', alpha=ca)
    if a2 > 0:
        LW = 3.3; QW = (XW - LW - 0.4) / 4; HY = 1.7; RH = 0.74
        for j, q in enumerate(Q):
            x = X0 + LW + 0.1 + j * (QW + 0.1); c = NAVY if q in ('fr', 'fe') else TEAL
            ax.add_patch(Rectangle((x, HY), QW, 0.6, color=c, lw=0, alpha=a2))
            tx(x + QW / 2, HY + 0.3, C['ffwa_names'][q], 20, 'white', weight='bold', ha='center', va='center', alpha=a2)
        for i, k in enumerate(FILL):
            y = HY + 0.75 + i * RH; ra = clip((sec - T_ROW[i]) / 0.5) * a2
            ax.add_patch(plt.Circle((X0 + 0.25, y + RH / 2 - 0.04), 0.22, color=NAVY, alpha=a2))
            tx(X0 + 0.25, y + RH / 2 - 0.03, str(i + 1), 15, 'white', weight='bold', ha='center', va='center', alpha=a2)
            tx(X0 + 0.6, y + RH / 2 - 0.04, C['names'][k], 20, NAVY, weight='bold', va='center', alpha=a2)
            for j, q in enumerate(Q):
                x = X0 + LW + 0.1 + j * (QW + 0.1)
                ax.add_patch(Rectangle((x, y), QW, RH - 0.08, color='#F4F6F9', lw=0, alpha=a2))
                v = MX.get(k, {}).get(q)
                if v and ra > 0:
                    fc = {'now': TEAL, 'later': 'white', 'ev': NAVY}[v]; tc = TEAL if v == 'later' else 'white'
                    ax.add_patch(Rectangle((x + QW / 2 - 0.75, y + 0.12), 1.5, RH - 0.32, facecolor=fc, edgecolor=TEAL, lw=2, alpha=ra))
                    tx(x + QW / 2, y + RH / 2 - 0.04, MK[v], 17, tc, weight='bold', ha='center', va='center', alpha=ra)
        if sec > T_ROW[-1] + 0.6:
            la = clip((sec - T_ROW[-1] - 0.6) / 0.5) * a2
            leg = '   '.join(t + '.' for v, t in C.get('feeds_legend', [])) + ('   ' + V['feeds_note'] if V.get('feeds_note') else '')
            tx(0.7, 6.36, textwrap.fill(leg, 120), 15, BODY, va='top', alpha=la, linespacing=1.35)
    if a3 > 0:
        path_ = F.get('path', []); m = len(path_); NW = 3.4; NG = min((XW - m * NW) / max(m - 1, 1), 1.4) if m > 1 else 0
        for i, node in enumerate(path_):
            na = clip((sec - (S3 + 0.5 + i * 1.0)) / 0.5) * a3
            if na <= 0: continue
            x = X0 + i * (NW + NG); y = 2.0; h = 2.3; here = node['status'] == 'here'; coming = node['status'] == 'coming'
            ax.add_patch(Rectangle((x, y), NW, h, facecolor='white', edgecolor=TEAL if here else NAVY, lw=3.5 if here else 2, ls='--' if coming else '-', alpha=na))
            tx(x + 0.25, y + 0.4, C['fit_status'][node['status']], 16, TEAL if not coming else BODY, weight='bold', va='center', alpha=na)
            tx(x + 0.25, y + 0.95, node['name'], 26, NAVY, weight='bold', va='center', alpha=na)
            tx(x + 0.25, y + 1.45, textwrap.fill(node['role'], 30), 16, BODY, va='top', alpha=na, linespacing=1.3)
            if node.get('lens') == 'FFWA' and F.get('inside'):
                tx(x, y + h + 0.45, textwrap.fill(C['fit_inside'] + ': ' + '; '.join(z['name'] + ' (' + C['fit_status'][z['status']].lower() + ')' for z in F['inside']), 34), 16, NAVY, va='top', alpha=na)
            if i < m - 1: chev(ax, x + NW + NG / 2 - 0.12, y + h / 2, na)
        if sec > S3 + 0.5 + m * 1.0:
            ta = clip((sec - S3 - 0.5 - m * 1.0) / 0.5) * a3
            tx(0.7, 5.42, textwrap.fill(C['two_tools'], 90), 20, NAVY, weight='bold', va='top', alpha=ta, linespacing=1.3)
            cr = ' '.join(x for x in (C.get('credit_line', ''), F.get('credit', '')) if x)
            if cr: tx(0.7, 6.3, textwrap.fill(cr, 105), 16, BODY, va='top', alpha=ta, linespacing=1.3)
    fig.savefig(path, dpi=DPI); plt.close(fig)
