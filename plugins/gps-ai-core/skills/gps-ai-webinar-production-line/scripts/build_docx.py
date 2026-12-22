#!/usr/bin/env python3
"""
GPS-AI branded Word builder.
Markdown in, GPS-AI branded .docx out, per gps-ai-document-style-system
(the GPS-AI Word rules; checked by gps-ai-brand-qa word-checklist.md).

Implements the visual spec in python-docx (the style system is written
against docx-js; the spec is the output, not the library).
"""
import re, os, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ── BRAND TOKENS ──────────────────────────────────────────────────────
# Source of truth: colours and font from gps-ai-document-style-system; contact
# details from gps-ai-contact-and-cta-standards. Colours and contact details are
# copied here; if either skill changes a value, change it here too (checked in
# the skill's quality gate 2). The bio is never copied: see bio_forms below.
NAVY      = '1F3864'
TEAL      = '007C8A'
AMBER     = 'F5A623'
AMBER_LT  = 'FFF8ED'
NAVY_LT   = 'EAF0F8'
BODY      = '2D3748'
MUTED     = '64748B'
BORDER    = 'DDE3EC'   # one border colour everywhere (13 Nov 2026)
WHITE     = 'FFFFFF'
DANGER    = 'C0392B'
COVER_TTL = 'C8D8F0'
COVER_SUB = '8FB4D8'
COVER_AUT = 'AABBCC'
COVER_ORG = '8FB4D8'   # was 7A9DC0 (4.1:1 on navy, fails AA)

FONT = 'Calibri'
# Assets: an assets/ folder beside this script first (a copied build folder),
# otherwise the skill's own assets/ folder one level up.
_HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = next((d for d in (os.path.join(_HERE, 'assets'),
                           os.path.join(os.path.dirname(_HERE), 'assets'))
               if os.path.isdir(d)), os.path.join(_HERE, 'assets'))
LOGO_REV = os.path.join(ASSETS, 'gpsai-logo-reverse-tight.png')
LOGO_STD = os.path.join(ASSETS, 'gpsai-logo-tight.png')

CONTACT = {
    'email': 'andrew.cooke@business-gps.com.au',
    'calendly': 'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
    'website': 'gps-ai.com.au',
    'name': 'Andrew Cooke',
    'title': 'Founder & Managing Director, GPS-AI',
    'location': 'Bunbury / Perth, Western Australia',
}
# Andrew's bio forms are not copied here: bio_forms.py reads them from
# gps-ai-contact-and-cta-standards Section 2 at build time (through
# gps-ai-document-style-system scripts/bio.js), and the build stops if it cannot.
# No photo in Word (contact skill Block D rule; Andrew, 12 Nov 2026).
sys.path.insert(0, _HERE)
from bio_forms import forms_or_stop


# ── XML HELPERS ───────────────────────────────────────────────────────
def _shade(el, fill):
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), fill)
    el.append(sh)

def cell_shade(cell, fill):
    _shade(cell._tc.get_or_add_tcPr(), fill)

def para_shade(p, fill):
    _shade(p._p.get_or_add_pPr(), fill)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement('w:tcMar')
    for tag, val in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        n = OxmlElement(f'w:{tag}')
        n.set(qn('w:w'), str(val)); n.set(qn('w:type'), 'dxa'); mar.append(n)
    tcPr.append(mar)

def no_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}'); e.set(qn('w:val'), 'none'); e.set(qn('w:sz'), '0')
        borders.append(e)
    tblPr.append(borders)

def grid_borders(table, colour=BORDER, sz=4):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz))
        e.set(qn('w:space'), '0'); e.set(qn('w:color'), colour)
        borders.append(e)
    tblPr.append(borders)

def left_bar(cell, colour, width=24):
    """Coloured left border on a cell, used for callouts."""
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    e = OxmlElement('w:left')
    e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(width))
    e.set(qn('w:space'), '0'); e.set(qn('w:color'), colour)
    borders.append(e)
    for edge in ('top', 'bottom', 'right'):
        n = OxmlElement(f'w:{edge}'); n.set(qn('w:val'), 'none'); n.set(qn('w:sz'), '0')
        borders.append(n)
    tcPr.append(borders)

def keep_together(p, with_next=False):
    pf = p.paragraph_format
    pf.keep_together = True
    if with_next:
        pf.keep_with_next = True

def cant_split(table):
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement('w:cantSplit'); trPr.append(cs)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)

def set_table_width_dxa(table, dxa):
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn('w:tblW')):
        tblPr.remove(old)
    w = OxmlElement('w:tblW')
    w.set(qn('w:w'), str(dxa)); w.set(qn('w:type'), 'dxa')
    tblPr.append(w)
    grid = table._tbl.find(qn('w:tblGrid'))
    if grid is not None:
        cols = grid.findall(qn('w:gridCol'))
        if cols:
            each = dxa // len(cols)
            for c in cols:
                c.set(qn('w:w'), str(each))

def set_table_indent(table, dxa):
    tblPr = table._tbl.tblPr
    ind = OxmlElement('w:tblInd')
    ind.set(qn('w:w'), str(dxa)); ind.set(qn('w:type'), 'dxa')
    tblPr.append(ind)

def set_row_height_exact(row, dxa):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement('w:trHeight')
    h.set(qn('w:val'), str(dxa)); h.set(qn('w:hRule'), 'exact')
    trPr.append(h)

_TBLPR_ORDER = ['tblStyle', 'tblpPr', 'tblOverlap', 'bidiVisual', 'tblStyleRowBandSize',
                'tblStyleColBandSize', 'tblW', 'jc', 'tblCellSpacing', 'tblInd',
                'tblBorders', 'shd', 'tblLayout', 'tblCellMar', 'tblLook']

def order_tblPr(tblPr):
    """Put a table's settings in the order the Word schema requires. Appending
    borders after python-docx's own settings leaves them out of order, which
    LibreOffice forgives but Word may refuse."""
    for el in sorted(list(tblPr), key=lambda e: _TBLPR_ORDER.index(e.tag.split('}')[1])
                     if e.tag.split('}')[1] in _TBLPR_ORDER else len(_TBLPR_ORDER)):
        tblPr.append(el)


def _fld_simple(paragraph, instr, size, colour):
    """A <w:fldSimple> page field with a cached value of 1, the form brand QA
    Word D4 counts (the Word twin of docx-js new SimpleField('PAGE', '1'))."""
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), instr)
    r = OxmlElement('w:r'); rPr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), FONT)
    c = OxmlElement('w:color'); c.set(qn('w:val'), colour)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(int(size * 2)))
    rPr.append(rf); rPr.append(c); rPr.append(sz)
    t = OxmlElement('w:t'); t.text = '1'
    r.append(rPr); r.append(t); fld.append(r)
    paragraph._p.append(fld)


def add_footer(sec, size=8, width_dxa=9026, right_dxa=1800):
    """Standard GPS-AI Word footer (brand QA Word D2 and D4; the same layout as
    gps-ai-document-style-system standardFooter): a two-column table with a top
    rule in BORDER. Left: the compact footer line from
    gps-ai-contact-and-cta-standards Reference 04 Block D, with Andrew's name.
    Right: "Page X of Y" from PAGE and NUMPAGES fields."""
    fp = sec.footer.paragraphs[0]
    t = sec.footer.add_table(rows=1, cols=2, width=Emu(width_dxa * 635))
    t.autofit = False
    set_table_width_dxa(t, width_dxa)
    tblPr = t._tbl.tblPr
    bd = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}')
        if edge == 'top':
            e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4')
            e.set(qn('w:space'), '0'); e.set(qn('w:color'), BORDER)
        else:
            e.set(qn('w:val'), 'none'); e.set(qn('w:sz'), '0')
        bd.append(e)
    tblPr.append(bd)
    # Fixed layout and explicit column widths: set_table_width_dxa splits the
    # grid evenly, which squeezed the contact line onto two lines.
    # (t.autofit = False above already wrote tblLayout fixed.)
    order_tblPr(tblPr)
    for gc, w in zip(t._tbl.find(qn('w:tblGrid')).findall(qn('w:gridCol')),
                     (width_dxa - right_dxa, right_dxa)):
        gc.set(qn('w:w'), str(w))
    c0, c1 = t.cell(0, 0), t.cell(0, 1)
    c0.width = Emu((width_dxa - right_dxa) * 635); c1.width = Emu(right_dxa * 635)
    for c in (c0, c1):
        set_cell_margins(c, 60, 0, 0, 0)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_before = Pt(4); p0.paragraph_format.space_after = Pt(0)
    r0 = p0.add_run(f"GPS-AI  |  {CONTACT['name']}  |  {CONTACT['email']}  |  {CONTACT['website']}")
    p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_before = Pt(4); p1.paragraph_format.space_after = Pt(0)
    p1.add_run('Page ')
    _fld_simple(p1, 'PAGE', size, MUTED)
    p1.add_run(' of ')
    _fld_simple(p1, 'NUMPAGES', size, MUTED)
    for p in (p0, p1):
        for r in p.runs:
            r.font.name = FONT; r.font.size = Pt(size)
            r.font.color.rgb = RGBColor.from_string(MUTED)
    # Remove the stray empty paragraph the footer starts with
    fp._p.getparent().remove(fp._p)
    return t


# ── INLINE MARKDOWN ───────────────────────────────────────────────────
TOKEN = re.compile(r'(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`|\[[^\]]+?\]\([^)]*?\)|\[[^\]]+?\])')

def add_inline(p, text, size=11, colour=BODY, bold=False, italic=False, font=FONT,
               link_colour=TEAL):
    """Render inline markdown into a paragraph. Links and inline code take
    link_colour: teal on white; pass NAVY on any tinted fill (#EAF0F8 or
    #FFF8ED), where teal fails under 24px."""
    text = text.replace('—', ' - ').replace('–', '-')
    for part in TOKEN.split(text):
        if not part:
            continue
        b, i, c, mono = bold, italic, colour, False
        if part.startswith('**') and part.endswith('**') and len(part) > 4:
            part, b = part[2:-2], True
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            part, i = part[1:-1], True
        elif part.startswith('`') and part.endswith('`') and len(part) > 2:
            part, mono, c = part[1:-1], True, link_colour
        elif part.startswith('[') and '](' in part:
            label = part[1:part.index('](')]
            part, c, b = label, link_colour, True
        elif part.startswith('[') and part.endswith(']'):
            part, c, b = part[1:-1], link_colour, True
        r = p.add_run(part)
        r.font.name = 'Consolas' if mono else font
        r.font.size = Pt(size - 0.5 if mono else size)
        r.font.bold = b; r.font.italic = i
        r.font.color.rgb = RGBColor.from_string(c)
    return p


# ── DOCUMENT SHELL ────────────────────────────────────────────────────
def new_doc():
    doc = Document()
    st = doc.styles['Normal']
    st.font.name = FONT; st.font.size = Pt(11)
    st.font.color.rgb = RGBColor.from_string(BODY)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.15
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), FONT)
    return doc

def page_setup(section, cover=False):
    section.page_width = Cm(21.0); section.page_height = Cm(29.7)
    if cover:
        for m in ('top_margin', 'right_margin', 'bottom_margin', 'left_margin'):
            setattr(section, m, Cm(0))
        section.header_distance = Cm(0); section.footer_distance = Cm(0)
    else:
        section.top_margin = Cm(2.54); section.right_margin = Cm(2.54)
        section.left_margin = Cm(2.54); section.bottom_margin = Cm(3.2)
        section.header_distance = Cm(1.2); section.footer_distance = Cm(1.2)

def build_cover(doc, title, description, date_line):
    sec = doc.sections[0]
    page_setup(sec, cover=True)
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    no_borders(t)
    set_table_width_dxa(t, 11906)          # full A4 width, full bleed
    set_table_indent(t, 0)
    set_row_height_exact(t.rows[0], 16838) # full A4 height
    cell = t.cell(0, 0)
    cell.width = Cm(21.0)
    cell_shade(cell, NAVY)
    set_cell_margins(cell, top=2600, bottom=1440, left=1560, right=1440)
    cell.paragraphs[0].text = ''

    def cp(text, size, colour, bold=False, after=6, before=0):
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        r = p.add_run(text)
        r.font.name = FONT; r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = RGBColor.from_string(colour)
        return p

    # Reverse logo, legible on navy
    lp = cell.paragraphs[0]
    lp.paragraph_format.space_after = Pt(18)
    if os.path.exists(LOGO_REV):
        lp.add_run().add_picture(LOGO_REV, width=Cm(5.6))

    # Amber accent bar
    bar = cell.add_table(rows=1, cols=1)
    bar.autofit = False
    no_borders(bar)
    set_table_width_dxa(bar, 2400)
    set_row_height_exact(bar.rows[0], 110)
    bc = bar.cell(0, 0); bc.width = Cm(4.2)
    cell_shade(bc, AMBER); set_cell_margins(bc, 0, 0, 0, 0)
    bp = bc.paragraphs[0]; bp.paragraph_format.space_after = Pt(0)
    br = bp.add_run(); br.font.size = Pt(3)
    cp('', 6, NAVY, after=14)
    cp(title, 26, COVER_TTL, after=10)
    if description:
        cp(description, 11, COVER_SUB, after=26)
    cp(f"{CONTACT['name']}  ·  {CONTACT['title']}", 11, COVER_AUT, after=3)
    cp(f"Growth & Profit Solutions AI  ·  {CONTACT['location']}", 10, COVER_ORG, after=3)
    if date_line:
        cp(date_line, 9, COVER_ORG, after=0)

def add_body_section(doc, doc_name):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    page_setup(sec, cover=False)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False

    # Header: title left, GPS-AI right, ruled bottom
    hp = sec.header.paragraphs[0]
    hp.text = ''
    ht = sec.header.add_table(rows=1, cols=2, width=Cm(16.0))
    ht.autofit = False
    no_borders(ht)
    tblPr = ht._tbl.tblPr
    bd = OxmlElement('w:tblBorders')
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4')
    b.set(qn('w:space'), '0'); b.set(qn('w:color'), BORDER)
    bd.append(b); tblPr.append(bd)
    order_tblPr(tblPr)
    c0, c1 = ht.cell(0, 0), ht.cell(0, 1)
    c0.width = Cm(11.5); c1.width = Cm(4.5)
    for c in (c0, c1):
        set_cell_margins(c, 0, 60, 0, 0)
    p0 = c0.paragraphs[0]; p0.paragraph_format.space_after = Pt(2)
    r0 = p0.add_run(doc_name)
    r0.font.name = FONT; r0.font.size = Pt(9); r0.font.bold = True
    r0.font.color.rgb = RGBColor.from_string(NAVY)
    p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_after = Pt(2)
    r1 = p1.add_run('GPS-AI')
    r1.font.name = FONT; r1.font.size = Pt(9); r1.font.bold = True
    r1.font.color.rgb = RGBColor.from_string(TEAL)
    # Remove the stray empty paragraph the header starts with
    hp._p.getparent().remove(hp._p)

    add_footer(sec)
    return sec


# ── BLOCK BUILDERS ────────────────────────────────────────────────────
def add_heading(doc, level, text):
    sizes = {1: 18, 2: 14, 3: 12, 4: 11}
    colours = {1: NAVY, 2: TEAL, 3: BODY, 4: BODY}
    # H3 9.5pt / 2.5pt = style system 190 / 50 DXA (Andrew, 13 Nov 2026; brand QA B5)
    before = {1: 20, 2: 16, 3: 9.5, 4: 8}
    after = {1: 8, 2: 6, 3: 2.5, 4: 3}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before[level])
    p.paragraph_format.space_after = Pt(after[level])
    keep_together(p, with_next=True)
    add_inline(p, text, size=sizes[level], colour=colours[level],
               bold=True, italic=(level == 4))
    return p

def add_para(doc, text, size=11):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(7)
    keep_together(p)
    add_inline(p, text, size=size)
    return p

def add_bullet(doc, text, ordered=False, num=None):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.45)
    p.paragraph_format.space_after = Pt(4)
    keep_together(p)
    marker = f'{num}.  ' if ordered else '•  '
    r = p.add_run(marker)
    r.font.name = FONT; r.font.size = Pt(11); r.font.bold = ordered
    r.font.color.rgb = RGBColor.from_string(TEAL)
    add_inline(p, text)
    return p

def add_rule(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4')
    b.set(qn('w:space'), '1'); b.set(qn('w:color'), BORDER)
    bd.append(b); pPr.append(bd)
    return p

def add_callout(doc, lines, kind='teal'):
    colour = TEAL if kind == 'teal' else AMBER
    fill = NAVY_LT if kind == 'teal' else AMBER_LT
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    cell = t.cell(0, 0); cell.width = Cm(16.0)
    cell_shade(cell, fill); left_bar(cell, colour)
    set_cell_margins(cell, 140, 140, 200, 200)
    cell.paragraphs[0].text = ''
    first = True
    for ln in lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(4)
        keep_together(p)
        add_inline(p, ln, size=10.5, link_colour=NAVY)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t

CONTENT_DXA = 9026  # A4 minus 2.54cm margins

def _col_widths(rows, n, total=CONTENT_DXA):
    """Proportional column widths from content length, with sane floors."""
    strip = lambda s: re.sub(r'[*`\[\]()#]', '', s)
    scores = []
    for c in range(n):
        lens = [len(strip(r[c])) for r in rows if c < len(r)]
        if not lens:
            scores.append(1.0); continue
        # weight the mean, but let a long cell pull the column wider
        mean = sum(lens) / len(lens)
        scores.append(max(2.0, mean * 0.7 + max(lens) * 0.3))
    s = sum(scores)
    maxlens = [max([len(strip(r[c])) for r in rows if c < len(r)] or [1]) for c in range(n)]
    floors = [500 if maxlens[c] <= 3 else 950 for c in range(n)]
    raw = [max(int(total * scores[c] / s), floors[c]) for c in range(n)]
    over = sum(raw) - total
    if over > 0:  # trim proportionally from the widest columns
        order = sorted(range(n), key=lambda i: -raw[i])
        for i in order:
            if over <= 0:
                break
            room = raw[i] - floors[i]
            cut = min(room, over)
            raw[i] -= cut; over -= cut
    else:
        raw[max(range(n), key=lambda i: raw[i])] += -over
    return raw

def add_table(doc, rows):
    header, body = rows[0], rows[1:]
    t = doc.add_table(rows=1, cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = False
    grid_borders(t)
    widths = _col_widths(rows, len(header))
    set_table_width_dxa(t, CONTENT_DXA)
    grid = t._tbl.find(qn('w:tblGrid'))
    if grid is not None:
        for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
            gc.set(qn('w:w'), str(w))
    hdr = t.rows[0]
    for i, htxt in enumerate(header):
        c = hdr.cells[i]
        cell_shade(c, NAVY); set_cell_margins(c, 70, 70, 110, 110)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        add_inline(p, htxt, size=9.5, colour=WHITE, bold=True)
    repeat_header(hdr)
    for i, htxt in enumerate(header):
        hdr.cells[i].width = Emu(int(widths[i] * 635))
    for ri, row in enumerate(body):
        cells = t.add_row().cells
        for ci in range(len(header)):
            c = cells[ci]
            c.width = Emu(int(widths[ci] * 635))
            if ri % 2 == 1:
                cell_shade(c, NAVY_LT)
            set_cell_margins(c, 70, 70, 110, 110)
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            txt = row[ci] if ci < len(row) else ''
            add_inline(p, txt, size=9.5, link_colour=NAVY if ri % 2 == 1 else TEAL)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return t

def add_contact_block(doc, heading=True):
    """Closing "About Andrew Cooke" section: the contact skill's Summary form,
    read whole by bio_forms, text only (no photo in Word). Pale-blue panel; navy and
    body text only (teal fails on #EAF0F8 under 24px)."""
    f = forms_or_stop()
    if heading:
        add_heading(doc, 2, f['summary_heading'])
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    no_borders(t)
    cell = t.cell(0, 0); cell.width = Cm(16.0)
    cell_shade(cell, NAVY_LT)
    set_cell_margins(cell, 180, 180, 220, 220)
    p1 = cell.paragraphs[0]; p1.paragraph_format.space_after = Pt(6)
    add_inline(p1, f['summary'], size=10)
    p2 = cell.add_paragraph(); p2.paragraph_format.space_after = Pt(6)
    add_inline(p2, f['summary_keynote'], size=10)
    p3 = cell.add_paragraph(); p3.paragraph_format.space_after = Pt(0)
    add_inline(p3, f['summary_contact'], size=10, colour=NAVY, bold=True)
    cant_split(t)
    return t

def add_cta_block(doc, headline, body, button_text='Book a 30-minute Discovery Session'):
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    cell = t.cell(0, 0); cell.width = Cm(16.0)
    cell_shade(cell, NAVY); no_borders(t)
    set_cell_margins(cell, 220, 220, 240, 240)
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(6)
    r = p.add_run(headline)
    r.font.name = FONT; r.font.size = Pt(14); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(WHITE)
    p2 = cell.add_paragraph(); p2.paragraph_format.space_after = Pt(10)
    r2 = p2.add_run(body)
    r2.font.name = FONT; r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor.from_string('D9E2F0')
    p3 = cell.add_paragraph(); p3.paragraph_format.space_after = Pt(3)
    r3 = p3.add_run(f'→  {button_text}')
    r3.font.name = FONT; r3.font.size = Pt(11.5); r3.font.bold = True
    r3.font.color.rgb = RGBColor.from_string(AMBER)
    p4 = cell.add_paragraph(); p4.paragraph_format.space_after = Pt(0)
    r4 = p4.add_run(CONTACT['calendly'])
    r4.font.name = FONT; r4.font.size = Pt(9)
    r4.font.color.rgb = RGBColor.from_string('AABBCC')
    cant_split(t)
    return t


# ── MARKDOWN PARSER ───────────────────────────────────────────────────
def split_row(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def render_markdown(doc, md, skip_h1=True):
    lines = md.split('\n')
    i = 0
    first_h1_skipped = not skip_h1
    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        s = line.strip()

        if not s:
            i += 1; continue

        # Horizontal rule
        if re.fullmatch(r'-{3,}|\*{3,}|_{3,}', s):
            add_rule(doc); i += 1; continue

        # Table
        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:|-]+\|?$', lines[i+1].strip()):
            rows = [split_row(s)]
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith('|'):
                rows.append(split_row(lines[j].strip())); j += 1
            add_table(doc, rows); i = j; continue

        # Blockquote block -> callout
        if s.startswith('>'):
            block = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                block.append(lines[i].strip().lstrip('>').strip()); i += 1
            block = [b for b in block if b]
            if block:
                add_callout(doc, block, kind='teal')
            continue

        # Headings
        m = re.match(r'^(#{1,6})\s+(.*)$', s)
        if m:
            lvl = min(len(m.group(1)), 4)
            txt = m.group(2).strip()
            if lvl == 1 and not first_h1_skipped:
                first_h1_skipped = True; i += 1; continue
            add_heading(doc, lvl, txt); i += 1; continue

        # Ordered list
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m:
            add_bullet(doc, m.group(2), ordered=True, num=int(m.group(1))); i += 1; continue

        # Unordered list
        m = re.match(r'^[-*•]\s+(.*)$', s)
        if m:
            add_bullet(doc, m.group(1)); i += 1; continue

        # Paragraph (merge soft-wrapped lines)
        buf = [s]; i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith(('#', '|', '>', '-', '*')) or re.match(r'^\d+\.\s', nxt)):
                break
            buf.append(nxt); i += 1
        add_para(doc, ' '.join(buf))


def build(md_path, out_path, title, description, date_line='10 August 2026',
          doc_name=None, contact=True):
    md = open(md_path, encoding='utf-8').read()
    if contact:
        forms_or_stop()   # read the bio first, so a failure stops before any build work
    # Drop the leading H1 + version line, they are replaced by the cover
    doc = new_doc()
    build_cover(doc, title, description, date_line)
    add_body_section(doc, doc_name or title)
    render_markdown(doc, md, skip_h1=True)
    if contact:
        doc.add_paragraph()
        add_contact_block(doc)
    doc.save(out_path)
    return out_path


if __name__ == '__main__':
    print('GPS-AI docx builder loaded.')
