"""Render the short animated video for one edition of a kit.

Usage:
  python render_video.py --content <kit>.content.json --edition E1 --out <video>.mp4 [--frames LO HI] [--work <frames folder>]
Without --frames it renders every frame, then encodes with ffmpeg. With --frames it renders only that range
(useful when a session times out) and encodes once the last frame exists.
1920x1080 frames from matplotlib in Carlito; ffmpeg libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart.
Layouts: quadrant, and sequence (video_sequence.py). Quadrant editions with a 'fit' (v1.10) open with a title card and close with
Where this fits and the next step. All wording comes from the content file (common.video for the few on-screen lines).
"""
import argparse, subprocess
import sys, os, json, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon, Rectangle, Circle
for f in fm.findSystemFonts():
    if 'Carlito' in f: fm.fontManager.addfont(f)
plt.rcParams['font.family'] = 'Carlito'
ap = argparse.ArgumentParser(); ap.add_argument('--content', required=True); ap.add_argument('--edition', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--frames', nargs=2, type=int); ap.add_argument('--work')
A = ap.parse_args(); VK = A.edition
D = json.load(open(A.content, encoding='utf8')); V = [v for v in D['editions'] if v['key'] == VK][0]; C = D['common']
SL = C.get('slides', {}); VID = C.get('video', {}); HAS_ST = bool(V.get('slide_statement'))
NAVY, TEAL, BODY, WATER, ICE = '#1F3864', '#007C8A', '#2D3748', '#CFE7EA', '#F4F9FA'
MUTED = BODY  # never muted grey text on a light background
W, H, DPI, FPS = 40/3, 7.5, 144, 30
DUR = 32.0 if HAS_ST else 26.0
WL = 2.6
TIP = [(2.3, WL), (2.6, 2.25), (2.85, 2.35), (3.2, 1.75), (3.45, 1.95), (3.75, 1.55), (4.05, 2.1), (4.4, WL)]
BODYP = [(2.3, WL), (4.4, WL), (4.9, 2.95), (5.3, 3.15), (5.55, 3.7), (5.85, 4.4), (5.7, 5.0), (5.4, 5.55), (4.9, 6.05), (4.2, 6.35), (3.4, 6.55), (2.6, 6.3), (2.0, 5.85), (1.5, 5.2), (1.2, 4.5), (1.35, 3.8), (1.7, 3.2), (2.0, 2.85)]
LX, RX, GW, TOP, BOT, GH = 2.6, 8.15, 4.3, 2.0, 4.85, 1.95
GPOS = {'fr': (LX, TOP), 'wa': (RX, TOP), 'fe': (LX, BOT), 'as': (RX, BOT)}
CARDS = [('fr', 1.52, 4.0, 1.2), ('wa', 2.86, 5.39, 4.6), ('as', 4.08, 5.81, 6.0), ('fe', 5.30, 5.16, 7.4)]
ORDER = {'fr': 0, 'wa': 1, 'fe': 2, 'as': 3}
col = lambda k: NAVY if k in ('fr', 'fe') else TEAL
clip = lambda p: max(0.0, min(1.0, p)); ease = lambda p: p*p*(3-2*p); lerp = lambda a, b, p: a + (b-a)*p
WATER0, WATER1, TRUST, OUT0, OUT1, MOVE0, AX0, COLA, TOPA, BOTA = 2.6, 3.8, 8.8, 11.6, 12.4, 12.0, 14.7, 16.2, 18.0, 19.6
PATH0 = 22.0
def arrow(ax, x1, y1, x2, y2, p, both=False, lw=3, alpha=1):
    if p <= 0: return
    if both:
        xm, ym = (x1+x2)/2, (y1+y2)/2
        xa, ya, xe, ye = lerp(xm, x1, p), lerp(ym, y1, p), lerp(xm, x2, p), lerp(ym, y2, p)
        heads = [(xe, ye, x2-x1, y2-y1), (xa, ya, x1-x2, y1-y2)]
    else:
        xa, ya, xe, ye = x1, y1, lerp(x1, x2, p), lerp(y1, y2, p); heads = [(xe, ye, x2-x1, y2-y1)]
    ax.plot([xa, xe], [ya, ye], color=NAVY, lw=lw, solid_capstyle='butt', alpha=alpha)
    for hx, hy, dx, dy in heads:
        L = (dx*dx+dy*dy)**0.5; ux, uy = dx/L, dy/L; s = 0.13
        ax.add_patch(Polygon([(hx+ux*0.02, hy+uy*0.02), (hx-ux*s-uy*s*0.6, hy-uy*s+ux*s*0.6), (hx-ux*s+uy*s*0.6, hy-uy*s-ux*s*0.6)], closed=True, color=NAVY, lw=0, alpha=alpha))
def frame(sec, path):
    fig = plt.figure(figsize=(W, H), dpi=DPI); fig.patch.set_facecolor('white')
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    tx = lambda x, y, s, size, c, **k: ax.text(x, y, s, fontsize=size, color=c, **k)
    titles = [(0, V['title']), (14.2, V['grid_title'])] + ([(PATH0-0.6, VID['statement_title'])] if HAS_ST else [])
    for i, (t0, txt) in enumerate(titles):
        t1 = titles[i+1][0] if i+1 < len(titles) else 999
        a = (clip((sec-t0)/0.5) if i else 1) * (1 - clip((sec-(t1-0.6))/0.5))
        if i == 1 and sec < 14.2: a = 0
        if i == 0: a = 1 - clip((sec-11.8)/0.5)
        if a > 0: tx(0.7, 0.88, txt, 32, NAVY, weight='bold', va='center', alpha=a)
    ax.add_patch(Rectangle((0.7, 1.36), 1.6, 0.07, color=TEAL, lw=0))
    tx(12.62, 0.45, 'GPS-AI', 12, NAVY, weight='bold', ha='right', va='center')
    tx(0.92, 7.13, VID['footer'], 12, MUTED, va='center')
    fade = 1 - clip((sec-OUT0)/(OUT1-OUT0))
    if fade > 0:
        wp = ease(clip((sec-WATER0)/(WATER1-WATER0)))
        if wp > 0:
            ax.add_patch(Rectangle((0.7, WL), 11.93, (6.85-WL)*wp, color=WATER, lw=0, alpha=fade))
            ax.add_patch(Polygon(BODYP, closed=True, facecolor=ICE, edgecolor=TEAL, lw=2.0, alpha=fade*clip((sec-WATER0-0.4)/0.8)))
            ax.add_patch(Rectangle((0.7, WL-0.04), 11.93, 0.08, color=TEAL, lw=0, alpha=fade))
        ax.add_patch(Polygon(TIP, closed=True, facecolor='white', edgecolor=NAVY, lw=2.0, alpha=fade))
        for k, y, lx, ap in CARDS:
            a = clip((sec-ap)/0.5)*fade
            if a > 0: ax.plot([lx+0.06, 6.45], [y+0.49, y+0.49], color=col(k), lw=1.5, alpha=a)
        a = clip((sec-TRUST)/0.6)*fade
        if a > 0: tx(6.45, 6.59, SL['depth_line'], 20, NAVY, weight='bold', va='center', alpha=a)
    for k, y, lx, ap in sorted(CARDS, key=lambda c: ORDER[c[0]]):
        a = clip((sec-ap)/0.5)
        if a <= 0: continue
        mp = ease(clip((sec-(MOVE0+0.4*ORDER[k]))/1.2)); gx, gy = GPOS[k]
        cx, cy, cw, chh = lerp(6.45, gx, mp), lerp(y, gy, mp), lerp(6.18, GW, mp), lerp(0.98, GH, mp)
        ax.add_patch(Rectangle((cx, cy), cw, chh, facecolor='white', edgecolor=col(k), lw=2.0, alpha=a, zorder=3))
        d = lerp(0.74, 0.95, mp); ox = lerp(0.18, 0.22, mp); oy = lerp(0.12, 0.25, mp)
        ax.add_patch(Circle((cx+ox+d/2, cy+oy+d/2), d/2, color=col(k), alpha=a, zorder=4))
        tx(cx+ox+d/2, cy+oy+d/2+0.02, C['letters'][k], lerp(30, 36, mp), 'white', weight='bold', ha='center', va='center', alpha=a, zorder=5)
        txx = cx + lerp(1.15, 1.3, mp)
        tx(txx, cy+lerp(0.13, 0.22, mp), C['names'][k], lerp(24, 26, mp), NAVY, weight='bold', va='top', alpha=a, zorder=5)
        sy = cy + lerp(0.52, 0.68, mp)
        tx(txx, sy, C['depth'][k], 20, BODY, va='top', alpha=a*(1-clip(mp*2)), zorder=5)
        tx(txx, sy, textwrap.fill(V['desc'][k], 21), 20, BODY, va='top', alpha=a*clip(mp*2-1), zorder=5, linespacing=1.15)
        if HAS_ST:
            n = {'fr': 1, 'fe': 2, 'wa': 3, 'as': 4}[k]; pa = clip((sec-(PATH0+0.9*(n-1)))/0.4)
            if pa > 0:
                ax.add_patch(Circle((gx+GW-0.42, gy+0.42), 0.27, color=col(k), alpha=pa, zorder=6))
                tx(gx+GW-0.42, gy+0.44, str(n), 20, 'white', weight='bold', ha='center', va='center', alpha=pa, zorder=7)
    a = clip((sec-AX0)/0.6)
    if a > 0:
        tx(LX+GW/2-0.6, 1.7, C['cols'][0][0] + ':', 20, NAVY, weight='bold', ha='right', va='center', alpha=a); tx(LX+GW/2-0.5, 1.7, C['cols'][0][1].lower(), 20, MUTED, va='center', alpha=a)
        tx(RX+GW/2-0.6, 1.7, C['cols'][1][0] + ':', 20, TEAL, weight='bold', ha='right', va='center', alpha=a); tx(RX+GW/2-0.5, 1.7, C['cols'][1][1].lower(), 20, MUTED, va='center', alpha=a)
        for yy, a1, a2 in ((TOP, C['rows'][0][0], C['rows'][0][1]), (BOT, C['rows'][1][0], C['rows'][1][1])):
            tx(0.7, yy+0.65, a1, 22, NAVY, weight='bold', va='center', alpha=a); tx(0.7, yy+1.0, a2, 18, MUTED, va='center', alpha=a)
    dim = 1 - 0.75*clip((sec-(PATH0-0.5))/0.5) if HAS_ST else 1
    cp = ease(clip((sec-COLA)/0.9))
    for x, words in ((LX, C['arrows']['left']), (RX, C['arrows']['right'])):
        cx = x + GW/2 - 0.9
        arrow(ax, cx, TOP+GH+0.06, cx, BOT-0.06, cp, alpha=dim)
        if cp > 0: tx(cx+0.18, (TOP+GH+BOT)/2, words, 18, NAVY, weight='bold', va='center', alpha=clip((sec-COLA)/0.6)*dim)
    for t0, y, words in ((TOPA, TOP, C['arrows']['top']), (BOTA, BOT, C['arrows']['bottom'])):
        p = ease(clip((sec-t0)/0.9)); ay = y + GH - 0.42
        arrow(ax, LX+GW+0.08, ay, RX-0.08, ay, p, both=True, alpha=dim)
        if p > 0: tx((LX+GW+RX)/2, y+0.2, words.replace(' ', '\n'), 18, NAVY, weight='bold', ha='center', va='top', alpha=clip((sec-t0)/0.6)*dim, linespacing=1.2)
    if HAS_ST:
        segs = [((LX+GW-0.4, TOP+GH+0.06), (LX+GW-0.4, BOT-0.06)), ((LX+GW+0.06, BOT+0.3), (RX-0.06, TOP+GH-0.3)), ((RX+GW-0.4, TOP+GH+0.06), (RX+GW-0.4, BOT-0.06))]
        for i, ((x1, y1), (x2, y2)) in enumerate(segs):
            p = ease(clip((sec-(PATH0+0.9*i+0.45))/0.5))
            if p > 0: arrow(ax, x1, y1, x2, y2, p, lw=4)
        a = clip((sec-(PATH0+3.6))/0.5)
        if a > 0:
            ax.add_patch(Circle((12.25, 0.88), 0.27, color=NAVY, alpha=a)); tx(12.25, 0.9, '5', 20, 'white', weight='bold', ha='center', va='center', alpha=a)
            tx(11.9, 0.88, 'Check in', 20, NAVY, weight='bold', ha='right', va='center', alpha=a)
    fig.savefig(path, dpi=DPI); plt.close(fig)
# v1.10: quadrant editions with a 'fit' get an opening card (what FFWA stands for) and a closing card (where it fits,
# and the next step), wrapped around the iceberg-to-grid animation, which is unchanged.
OPEN_S, CLOSE_S = 3.5, 6.5
if D['kit'].get('layout', 'quadrant') == 'quadrant' and V.get('fit'):
    core_frame, CORE = frame, DUR
    DUR = OPEN_S + CORE + CLOSE_S
    NS = V.get('next_step') or D['settings'].get('next_step') or {}
    FS = C.get('fit_status', {})
    def card(path_png, draw):
        fig = plt.figure(figsize=(W, H), dpi=DPI); fig.patch.set_facecolor('white')
        ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
        tx = lambda x, y, s, size, c, **k: ax.text(x, y, s, fontsize=size, color=c, **k)
        tx(12.62, 0.45, 'GPS-AI', 12, NAVY, weight='bold', ha='right', va='center')
        tx(0.92, 7.13, VID['footer'], 12, MUTED, va='center')
        draw(ax, tx); fig.savefig(path_png, dpi=DPI); plt.close(fig)
    def draw_open(ax, tx, a):
        tx(0.7, 2.5, VID.get('open_title', D['kit']['name']), 60, NAVY, weight='bold', va='center', alpha=a)
        ax.add_patch(Rectangle((0.7, 3.25), 1.6, 0.08, color=TEAL, lw=0, alpha=a))
        tx(0.7, 3.95, VID.get('open_sub', D['kit']['full_name']), 30, BODY, va='center', alpha=a)
        tx(0.7, 4.75, V['label'], 24, TEAL, weight='bold', va='center', alpha=a)
        for i, k in enumerate(D['kit']['elements']):
            x = 0.7 + i * 1.15
            ax.add_patch(Circle((x + 0.42, 5.85), 0.42, color=col(k), alpha=a, zorder=3))
            tx(x + 0.42, 5.87, C['letters'][k], 30, 'white', weight='bold', ha='center', va='center', alpha=a, zorder=4)
    def draw_close(ax, tx, sec):
        tx(0.7, 0.88, C.get('fit_heading', 'Where this fits'), 32, NAVY, weight='bold', va='center')
        ax.add_patch(Rectangle((0.7, 1.36), 1.6, 0.07, color=TEAL, lw=0))
        path = V['fit']['path']; m = len(path); BW = 3.6; GAP = min(1.2, (11.93 - m * BW) / max(m - 1, 1)) if m > 1 else 0
        for i, node in enumerate(path):
            na = clip((sec - 0.5 * i) / 0.5)
            if na <= 0: continue
            x = 0.7 + i * (BW + GAP); y = 1.85; here = node['status'] == 'here'; coming = node['status'] == 'coming'
            ax.add_patch(Rectangle((x, y), BW, 2.15, facecolor='white', edgecolor=TEAL if here else NAVY, lw=4 if here else 2, ls='--' if coming else '-', alpha=na))
            tx(x + 0.25, y + 0.4, FS.get(node['status'], ''), 20, BODY if coming else TEAL, weight='bold', va='center', alpha=na)
            tx(x + 0.25, y + 0.9, node['name'], 26, NAVY, weight='bold', va='center', alpha=na)
            tx(x + 0.25, y + 1.25, textwrap.fill(node['role'], 28), 20, BODY, va='top', alpha=na)
            if i < m - 1:
                arrow(ax, x + BW + 0.12, y + 1.07, x + BW + GAP - 0.12, y + 1.07, clip((sec - 0.5 * i - 0.3) / 0.4))
        ta = clip((sec - 0.5 * m - 0.2) / 0.6)
        if ta > 0:
            ax.add_patch(Rectangle((0.7, 4.45), 11.93, 2.25, color=TEAL, lw=0, alpha=ta))
            tx(1.0, 4.9, SL.get('turn_title', 'Your turn'), 28, 'white', weight='bold', va='center', alpha=ta)
            tx(1.0, 5.35, textwrap.fill(NS.get('body', ''), 78), 22, 'white', va='top', alpha=ta, linespacing=1.3)
    def frame(sec, path):
        if sec < OPEN_S:
            a = 1 - clip((sec - (OPEN_S - 0.5)) / 0.5)
            card(path, lambda ax, tx: draw_open(ax, tx, a))
        elif sec < OPEN_S + CORE:
            core_frame(sec - OPEN_S, path)
        else:
            card(path, lambda ax, tx: draw_close(ax, tx, sec - OPEN_S - CORE))
if D['kit'].get('layout', 'quadrant') == 'sequence':
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video_sequence.py'), encoding='utf8').read())
WORK = A.work or os.path.join(os.path.dirname(os.path.abspath(A.out)), '_frames_' + VK)
os.makedirs(WORK, exist_ok=True)
TOTAL = int(DUR*FPS); LO, HI = A.frames if A.frames else (0, TOTAL)
for i in range(LO, min(HI, TOTAL)): frame(i/FPS, os.path.join(WORK, 'f%04d.png' % i))
if all(os.path.exists(os.path.join(WORK, 'f%04d.png' % i)) for i in range(TOTAL)):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(WORK, 'f%04d.png'), '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', A.out], check=True)
    print('video saved', A.out, '(frames left in', WORK, 'for checking; move them to _Superseded or delete once approved)')
else:
    print('frames %d to %d rendered; run the remaining ranges, then the video is encoded' % (LO, min(HI, TOTAL)))
