"""Build click-by-click framework slides from a kit content file.

Usage:
  python build_slides.py --content <kit>.content.json --edition E1 --out <deck>.pptx [--base assets/kit-base.pptx]
Then run animate_slides.py on the output, then gate.py.

Layouts: quadrant (2x2 frameworks such as FFWA) and sequence (parts in order, such as the five-part empathy map;
see slides_sequence.py). Quadrant slides built:
  v1.10, when the edition's notes include 'title': seven slides (slides_quadrant.py): hook, why it matters, the iceberg,
  the grid, then a worked example and one question per quadrant (customer editions: the questions, then the statement),
  and where it fits with your turn. Otherwise the older set: 1. depth slide (when the content file has common.depth),
  2. the grid, 3. the statement (editions with slide_statement).
Click groups are named bN_; shapes whose names contain _c_ wipe in, the rest fade (animate_slides.py).
All wording comes from the content file. All meaningful text 20pt, labels included (v1.10; Andrew, 21 Nov 2026).
"""
import argparse, copy, json, os, sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--content', required=True); ap.add_argument('--edition', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--base', default=os.path.join(HERE, 'assets', 'kit-base.pptx'))
A = ap.parse_args()
D = json.load(open(A.content, encoding='utf8')); VKEY = A.edition
V = [v for v in D['editions'] if v['key'] == VKEY][0]; C = D['common']; N = {VKEY: V['notes']}
SL = C.get('slides', {})
# Brand colours. Text is never set in the muted grey on a light background.
NAVY, TEAL, BODY, WATER, WHITE = [RGBColor.from_string(h) for h in ('1F3864','007C8A','2D3748','CFE7EA','FFFFFF')]
MUTED = BODY
ICE = RGBColor.from_string('F4F9FA'); LIGHT = RGBColor.from_string('F4F6F9')
I = 914400
prs = Presentation(A.base)
src = [s for s in prs.slides if any(sh.name.startswith('s_title') for sh in s.shapes)][0]
KEEP = len(prs.slides._sldIdLst)
def new_slide(title):
    s = prs.slides.add_slide(src.slide_layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    for sh in src.shapes:
        if sh.name.startswith(('s_title', 's_r_', 'Slide Number')): s.shapes._spTree.append(copy.deepcopy(sh._element))
    for sh in s.shapes:
        if sh.name.startswith('s_title'):
            p = sh.text_frame.paragraphs[0]; p.runs[0].text = title
            for r in p.runs[1:]: r.text = ''
    return s
def set_notes(s, text):
    ns = s.notes_slide
    if ns.notes_text_frame is None:
        for sh in src.notes_slide.shapes:
            if sh.is_placeholder and 'BODY' in str(sh.placeholder_format.type):
                ns.shapes._spTree.append(copy.deepcopy(sh._element)); break
    ns.notes_text_frame.text = text
def tb(s, name, x, y, w, h, lines, size, colour, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, italic=False):
    b = s.shapes.add_textbox(int(x*I), int(y*I), int(w*I), int(h*I)); b.name = name
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for a in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf, a, 0)
    for i, ln in enumerate(lines if isinstance(lines, list) else [lines]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        for txt, sz, col, bd, *it in (ln if isinstance(ln, list) else [(ln, size, colour, bold)]):
            r = p.add_run(); r.text = txt; f = r.font; f.name = 'Calibri'; f.size = Pt(sz); f.bold = bd; f.italic = bool(it and it[0]) or italic; f.color.rgb = col
    return b
def rect(s, name, x, y, w, h, fill=None, line=None, lw=2.0, shape=MSO_SHAPE.RECTANGLE):
    r = s.shapes.add_shape(shape, int(x*I), int(y*I), int(w*I), int(h*I)); r.name = name
    if fill is None: r.fill.background()
    else: r.fill.solid(); r.fill.fore_color.rgb = fill
    if line is None: r.line.fill.background()
    else: r.line.color.rgb = line; r.line.width = Pt(lw)
    return r
def letter(s, name, x, y, d, ch, col, size):
    c = rect(s, name, x, y, d, d, fill=col, shape=MSO_SHAPE.OVAL); tf = c.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for a in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf, a, 0)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = ch
    f = r.font; f.name = 'Calibri'; f.size = Pt(size); f.bold = True; f.color.rgb = WHITE
def poly(s, name, pts, fill, line, lw):
    fb = s.shapes.build_freeform(int(pts[0][0]*I), int(pts[0][1]*I), scale=1.0)
    fb.add_line_segments([(int(x*I), int(y*I)) for x, y in pts[1:]], close=True)
    sh = fb.convert_to_shape(); sh.name = name; sh.fill.solid(); sh.fill.fore_color.rgb = fill; sh.line.color.rgb = line; sh.line.width = Pt(lw)
def line(s, name, x1, y1, x2, y2, col, w, head=False, tail=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, int(x1*I), int(y1*I), int(x2*I), int(y2*I)); c.name = name
    c.line.color.rgb = col; c.line.width = Pt(w); ln = c.line._get_or_add_ln()
    for flag, tag in ((tail, 'a:headEnd'), (head, 'a:tailEnd')):
        if flag: e = etree.SubElement(ln, qn(tag)); e.set('type', 'triangle'); e.set('w', 'med'); e.set('len', 'med')

if D['kit'].get('layout', 'quadrant') == 'sequence':
    exec(open(os.path.join(HERE, 'slides_sequence.py'), encoding='utf8').read())
    ids = prs.slides._sldIdLst
    for sid in list(ids)[:KEEP]: prs.part.drop_rel(sid.get(qn('r:id'))); ids.remove(sid)
    prs.save(A.out); print('saved', A.out, len(prs.slides)); sys.exit(0)

# ---- quadrant slides, as functions so the order can be chosen ----
def slide_iceberg():
  """The depth slide (iceberg), when the content file has common.depth."""
  # ---- slide 1: depth (iceberg) ----
  if C.get('depth'):
    a = new_slide(V['title']); WL = 2.6
    poly(a, 'ice_tip', [(2.3, WL), (2.6, 2.25), (2.85, 2.35), (3.2, 1.75), (3.45, 1.95), (3.75, 1.55), (4.05, 2.1), (4.4, WL)], WHITE, NAVY, 2.0)
    rect(a, 'b2_water', 0.7, WL, 11.93, 6.85-WL, fill=WATER)
    poly(a, 'b2_body', [(2.3, WL), (4.4, WL), (4.9, 2.95), (5.3, 3.15), (5.55, 3.7), (5.85, 4.4), (5.7, 5.0), (5.4, 5.55), (4.9, 6.05), (4.2, 6.35), (3.4, 6.55), (2.6, 6.3), (2.0, 5.85), (1.5, 5.2), (1.2, 4.5), (1.35, 3.8), (1.7, 3.2), (2.0, 2.85)], ICE, TEAL, 2.0)
    rect(a, 'b2_wline', 0.7, WL-0.04, 11.93, 0.08, fill=TEAL)
    CX, CW, CH = 6.45, 6.18, 0.98
    for g, y, k, lx in (('b1', 1.52, 'fr', 4.0), ('b3', 2.86, 'wa', 5.39), ('b4', 4.08, 'as', 5.81), ('b5', 5.30, 'fe', 5.16)):
        col = NAVY if k in ('fr', 'fe') else TEAL; cy = y + CH/2
        line(a, g + '_l_leader', lx + 0.06, cy, CX, cy, col, 1.5)
        rect(a, g + '_r_card', CX, y, CW, CH, fill=WHITE, line=col)
        letter(a, g + '_t_letter', CX+0.18, y+0.12, 0.74, C['letters'][k], col, 30)
        tb(a, g + '_t_text', CX+1.15, y+0.08, CW-1.3, CH-0.16, [[(C['names'][k], 24, NAVY, True)], [(C['depth'][k], 20, BODY, False)]], 24, NAVY, anchor=MSO_ANCHOR.MIDDLE)
    tb(a, 'b5_t_trust', CX, 6.38, CW, 0.42, SL['depth_line'], 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    set_notes(a, N[VKEY]['iceberg'])

def slide_grid():
  """The grid: pain and gain, now and later."""
  # ---- slide 2: the grid (Andrew's layout) ----
  b = new_slide(V['grid_title'])
  LX, RX, W, TOP, BOT, H = 2.6, 8.15, 4.3, 2.0, 4.85, 1.95
  tb(b, 'ax_pain', LX, 1.48, W, 0.45, [[(C['cols'][0][0] + ': ', 20, NAVY, True), (C['cols'][0][1].lower(), 20, MUTED, False)]], 20, NAVY, align=PP_ALIGN.CENTER)
  tb(b, 'ax_gain', RX, 1.48, W, 0.45, [[(C['cols'][1][0] + ': ', 20, TEAL, True), (C['cols'][1][1].lower(), 20, MUTED, False)]], 20, TEAL, align=PP_ALIGN.CENTER)
  tb(b, 'ax_now', 0.7, TOP+0.5, 1.8, 1.0, [[(C['rows'][0][0], 22, NAVY, True)], [(C['rows'][0][1], 20, MUTED, False)]], 22, NAVY)
  tb(b, 'ax_later', 0.7, BOT+0.5, 1.8, 1.0, [[(C['rows'][1][0], 22, NAVY, True)], [(C['rows'][1][1], 20, MUTED, False)]], 22, NAVY)
  for i, (k, x, y) in enumerate((('fr', LX, TOP), ('wa', RX, TOP), ('fe', LX, BOT), ('as', RX, BOT))):
      col = NAVY if k in ('fr', 'fe') else TEAL
      rect(b, 'q%d_card' % i, x, y, W, H, fill=WHITE, line=col)
      letter(b, 'q%d_letter' % i, x+0.22, y+0.25, 0.95, C['letters'][k], col, 36)
      tb(b, 'q%d_text' % i, x+1.3, y+0.25, W-1.42, H-0.4, [[(C['names'][k], 26, NAVY, True)], [(V['desc'][k], 20, BODY, False)]], 26, NAVY)
  for x, words in ((LX, C['arrows']['left']), (RX, C['arrows']['right'])):
      cx = x + W/2 - 0.9
      line(b, 'b1_l_%d' % int(x*10), cx, TOP+H+0.06, cx, BOT-0.06, NAVY, 3.0, head=True)
      tb(b, 'b1_t_%d' % int(x*10), cx+0.18, TOP+H+0.15, 2.6, 0.6, words, 20, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
  for g, y, words in (('b2', TOP, C['arrows']['top']), ('b3', BOT, C['arrows']['bottom'])):
      ay = y + H - 0.42
      line(b, g + '_l', LX+W+0.08, ay, RX-0.08, ay, NAVY, 3.0, head=True, tail=True)
      tb(b, g + '_t', LX+W+0.02, y+0.15, RX-LX-W-0.04, 1.2, words.split(' '), 20, NAVY, bold=True, align=PP_ALIGN.CENTER)
  set_notes(b, N[VKEY]['grid'])

def slide_statement():
  """Customer editions: the positioning statement."""
  # ---- slide 3 (E3 only): the positioning statement ----
  if V.get('slide_statement'):
      SS = V['slide_statement']
      c = new_slide(SS['title'])
      GW, GH, gx, gy = 2.25, 1.3, [0.7, 3.4], [1.75, 3.65]
      pos = {'fr': (gx[0], gy[0]), 'wa': (gx[1], gy[0]), 'fe': (gx[0], gy[1]), 'as': (gx[1], gy[1])}
      for k, (x, y) in pos.items():
          col = NAVY if k in ('fr', 'fe') else TEAL
          rect(c, 'm_%s' % k, x, y, GW, GH, fill=WHITE, line=col)
          tb(c, 'm_t_%s' % k, x+0.2, y+0.15, GW-0.75, 0.5, C['names'][k], 20, NAVY, bold=True)
      order = [('fr', 1), ('fe', 2), ('wa', 3), ('as', 4)]
      for k, n in order:
          x, y = pos[k]; col = NAVY if k in ('fr', 'fe') else TEAL
          letter(c, 'b%d_n_%s' % (n, k), x+GW-0.62, y+GH-0.62, 0.5, str(n), col, 20)
      line(c, 'b2_p_1', gx[0]+GW/2, gy[0]+GH+0.05, gx[0]+GW/2, gy[1]-0.05, NAVY, 2.5, head=True)
      line(c, 'b3_p_2', gx[0]+GW+0.05, gy[1]+0.15, gx[1]-0.05, gy[0]+GH-0.15, NAVY, 2.5, head=True)
      line(c, 'b4_p_3', gx[1]+GW/2, gy[0]+GH+0.05, gx[1]+GW/2, gy[1]-0.05, NAVY, 2.5, head=True)
      tb(c, 'rule_line', 0.7, 5.3, 4.95, 1.2, [[(SS['rule'][0], 22, NAVY, True)], [(SS['rule'][1], 20, BODY, False)]], 22, NAVY)
      lead = [s[1] for s in SS['steps']]
      names = [s[0] for s in SS['steps']]
      cols = [NAVY, NAVY, TEAL, TEAL, NAVY]
      for i in range(len(names)):
          y = 1.65 + i*0.97
          letter(c, 'b%d_s_n' % (i+1), 6.1, y+0.1, 0.55, str(i+1), cols[i], 20)
          tb(c, 'b%d_s_t' % (i+1), 6.85, y, 5.85, 0.95, [[(names[i], 22, NAVY, True)], [(lead[i], 20, BODY, False, True)]], 22, NAVY)
      set_notes(c, N[VKEY]['statement'])

if 'title' in V['notes']:
  # v1.10: the seven-slide quadrant deck (hook, why, iceberg, grid, example or questions, questions or statement, where it fits)
  exec(open(os.path.join(HERE, 'slides_quadrant.py'), encoding='utf8').read())
else:
  slide_iceberg(); slide_grid(); slide_statement()

ids = prs.slides._sldIdLst
for sid in list(ids)[:KEEP]: prs.part.drop_rel(sid.get(qn('r:id'))); ids.remove(sid)
prs.save(A.out); print('saved', A.out, len(prs.slides))
