#!/usr/bin/env python3
"""
GPS-AI participant workbook - When AI Goes Wrong.
Six pages, each self-contained. Nothing splits across a page boundary.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import build_docx as B
from build_docx import (NAVY, TEAL, AMBER, AMBER_LT, NAVY_LT, BODY, MUTED, BORDER,
                        WHITE, DANGER, FONT, CONTACT, LOGO_REV, add_footer, forms_or_stop,
                        cell_shade, set_cell_margins, no_borders, grid_borders,
                        left_bar, cant_split, keep_together, add_inline,
                        set_table_width_dxa, set_table_indent, set_row_height_exact,
                        new_doc, page_setup)

CONTENT = 9026
SESSION_TITLE = 'When AI Goes Wrong'
SUBTITLE = 'Five patterns every SME leader should recognise'


# ── PRIMITIVES ────────────────────────────────────────────────────────
def txt(doc, text, size=10.5, colour=BODY, bold=False, italic=False,
        before=0, after=5, align=None, inline=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if align:
        p.alignment = align
    keep_together(p)
    if inline:
        add_inline(p, text, size=size, colour=colour, bold=bold, italic=italic)
    else:
        r = p.add_run(text)
        r.font.name = FONT; r.font.size = Pt(size); r.font.bold = bold
        r.font.italic = italic; r.font.color.rgb = RGBColor.from_string(colour)
    return p

def h(doc, text, level=1, before=None, after=None):
    sizes = {1: 17, 2: 12.5, 3: 11}
    colours = {1: NAVY, 2: TEAL, 3: BODY}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before if before is not None else (0 if level == 1 else 12))
    p.paragraph_format.space_after = Pt(after if after is not None else (7 if level == 1 else 5))
    keep_together(p, with_next=True)
    r = p.add_run(text)
    r.font.name = FONT; r.font.size = Pt(sizes[level]); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(colours[level])
    if level == 1:
        pPr = p._p.get_or_add_pPr()
        bd = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
        b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '12')
        b.set(qn('w:space'), '4'); b.set(qn('w:color'), AMBER)
        bd.append(b); pPr.append(bd)
    return p

def eyebrow(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(2)
    keep_together(p, with_next=True)
    r = p.add_run(text.upper())
    r.font.name = FONT; r.font.size = Pt(8); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(TEAL)
    pf = r.font.element.get_or_add_rPr()
    sp = OxmlElement('w:spacing'); sp.set(qn('w:val'), '40'); pf.append(sp)
    return p

def numbered(doc, n, text, size=10.5):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.8)
    p.paragraph_format.first_line_indent = Cm(-0.8)
    p.paragraph_format.space_after = Pt(5)
    keep_together(p)
    r = p.add_run(f'{n}   ')
    r.font.name = FONT; r.font.size = Pt(size); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(TEAL)
    add_inline(p, text, size=size)
    return p

def writeline(doc, label='', lines=1, size=10, gap=16):
    """Ruled write-on lines.

    Built as a one-column table with a bottom border per row. Consecutive
    paragraphs carrying identical borders are merged by Word into a single
    bordered block, which silently collapses N requested lines into one -
    a table row cannot be merged that way, so every line renders.
    """
    if label:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(2)
        keep_together(p, with_next=True)
        r = p.add_run(label)
        r.font.name = FONT; r.font.size = Pt(size); r.font.bold = True
        r.font.color.rgb = RGBColor.from_string(NAVY)

    t = doc.add_table(rows=lines, cols=1)
    t.autofit = False
    no_borders(t)
    set_table_width_dxa(t, CONTENT)
    set_table_indent(t, 0)
    for row in t.rows:
        set_row_height_exact(row, int(gap * 26))   # ~gap pt of writing height
        c = row.cells[0]
        c.width = Cm(16.6)
        set_cell_margins(c, 0, 0, 0, 0)
        tcPr = c._tc.get_or_add_tcPr()
        borders = OxmlElement('w:tcBorders')
        b = OxmlElement('w:bottom')
        b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4')
        b.set(qn('w:space'), '0'); b.set(qn('w:color'), 'B9C6D8')
        borders.append(b)
        for edge in ('top', 'left', 'right'):
            n = OxmlElement(f'w:{edge}')
            n.set(qn('w:val'), 'none'); n.set(qn('w:sz'), '0')
            borders.append(n)
        tcPr.append(borders)
        pp = c.paragraphs[0]
        pp.paragraph_format.space_before = Pt(0)
        pp.paragraph_format.space_after = Pt(0)
        pp.add_run().font.size = Pt(size)
    cant_split(t)
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(3)
    return t

def callout(doc, lines, kind='amber', size=10):
    colour = AMBER if kind == 'amber' else TEAL
    fill = AMBER_LT if kind == 'amber' else NAVY_LT
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    set_table_width_dxa(t, CONTENT)
    c = t.cell(0, 0); c.width = Cm(16.0)
    cell_shade(c, fill); left_bar(c, colour, width=28)
    set_cell_margins(c, 130, 130, 190, 190)
    c.paragraphs[0].text = ''
    for i, ln in enumerate(lines):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        add_inline(p, ln, size=size, link_colour=NAVY)
    cant_split(t)
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(2)
    return t

def page_break(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_break(WD_BREAK.PAGE)
    return p


# ── COVER ─────────────────────────────────────────────────────────────
def cover(doc):
    sec = doc.sections[0]
    page_setup(sec, cover=True)
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    no_borders(t)
    set_table_width_dxa(t, 11906); set_table_indent(t, 0)
    set_row_height_exact(t.rows[0], 16838)
    cell = t.cell(0, 0); cell.width = Cm(21.0)
    cell_shade(cell, NAVY)
    set_cell_margins(cell, top=2500, bottom=1440, left=1560, right=1440)

    lp = cell.paragraphs[0]
    lp.paragraph_format.space_after = Pt(20)
    if os.path.exists(LOGO_REV):
        lp.add_run().add_picture(LOGO_REV, width=Cm(5.4))

    bar = cell.add_table(rows=1, cols=1)
    bar.autofit = False; no_borders(bar)
    set_table_width_dxa(bar, 2400); set_row_height_exact(bar.rows[0], 110)
    bc = bar.cell(0, 0); cell_shade(bc, AMBER); set_cell_margins(bc, 0, 0, 0, 0)
    bp = bc.paragraphs[0]; bp.paragraph_format.space_after = Pt(0)
    bp.add_run().font.size = Pt(3)

    def cp(text, size, colour, bold=False, after=6, before=0, caps=False):
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        r = p.add_run(text.upper() if caps else text)
        r.font.name = FONT; r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = RGBColor.from_string(colour)
        if caps:
            rPr = r.font.element.get_or_add_rPr()
            sp = OxmlElement('w:spacing'); sp.set(qn('w:val'), '60'); rPr.append(sp)
        return p

    cp('', 6, NAVY, after=16)
    cp('Participant workbook', 9.5, AMBER, bold=True, after=12, caps=True)
    cp(SESSION_TITLE, 30, WHITE, bold=True, after=8)
    cp(SUBTITLE, 13, 'C8D8F0', after=30)
    cp('A 60-minute session for Australian SME owners and leaders. Thirty minutes on '
       'the five patterns in which AI deployments fail, then thirty minutes of open Q&A.',
       10.5, '8FB4D8', after=34)

    # Name / date write-on lines, light on navy
    for label in ('Name', 'Organisation', 'Date'):
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(15)
        pPr = p._p.get_or_add_pPr()
        bd = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
        b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '6')
        b.set(qn('w:space'), '3'); b.set(qn('w:color'), '6B8CB8')
        bd.append(b); pPr.append(bd)
        r = p.add_run(label)
        r.font.name = FONT; r.font.size = Pt(9.5); r.font.bold = True
        r.font.color.rgb = RGBColor.from_string('8FB4D8')

    cp('', 6, NAVY, after=26)
    cp(f"{CONTACT['name']}  ·  {CONTACT['title']}", 10.5, 'AABBCC', after=3)
    cp(f"Growth & Profit Solutions AI  ·  {CONTACT['location']}", 9.5, '8FB4D8', after=14)  # was 7A9DC0 (4.1:1, fails)
    cp('AI that works for people.', 10, AMBER, bold=True, after=0)


def body_section(doc):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.9); sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.2); sec.right_margin = Cm(2.2)
    sec.header_distance = Cm(0.9); sec.footer_distance = Cm(0.9)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False

    hp = sec.header.paragraphs[0]
    hp.paragraph_format.space_after = Pt(3)
    r = hp.add_run(f'{SESSION_TITLE}  ·  Participant workbook')
    r.font.name = FONT; r.font.size = Pt(8.5); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(NAVY)
    r2 = hp.add_run('                                                                GPS-AI')
    r2.font.name = FONT; r2.font.size = Pt(8.5); r2.font.bold = True
    r2.font.color.rgb = RGBColor.from_string(TEAL)
    pPr = hp._p.get_or_add_pPr()
    bd = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4')
    b.set(qn('w:space'), '3'); b.set(qn('w:color'), BORDER)
    bd.append(b); pPr.append(bd)

    # Standard footer: Block D line with Andrew's name, "Page X of Y" (brand QA Word D2, D4).
    add_footer(sec, size=7.5, width_dxa=9411)  # 21 cm less two 2.2 cm margins
    return sec


# ── PAGES ─────────────────────────────────────────────────────────────
def page_before(doc):
    h(doc, 'Before we start')
    txt(doc, 'AI deployments do not fail in a thousand creative ways. They fail in five. '
             'Each one gives off a signal months before it becomes expensive, and this '
             'workbook is where those signals get written down against a tool you already own.',
        size=10.5, after=10)

    eyebrow(doc, 'By the end of the first thirty minutes')
    numbered(doc, 1, '**Name** the five patterns in which SME AI deployments fail, and identify which one is closest to your own business.')
    numbered(doc, 2, '**Detect** the early-warning signal for each pattern, before the failure becomes visible or expensive.')
    numbered(doc, 3, '**Apply** one corrective action to a live AI tool in your business within the coming week.')

    eyebrow(doc, 'How to use this workbook')
    numbered(doc, '·', 'Pages 2 and 3 are reference. Read them once, then leave them open.')
    numbered(doc, '·', 'Page 4 is for capture during the session. Two polls, three cases, one question.')
    numbered(doc, '·', 'Page 5 is the tool. It is the only page that matters a week from now.')

    callout(doc, [
        '**One thing to have ready.** The name of one AI tool your business is already paying for. '
        'Not one you are considering. One you already have.',
    ], kind='amber')

    writeline(doc, 'The tool I am bringing to this session', lines=1)
    writeline(doc, 'What I would most like answered in the open Q&A', lines=3, gap=18)


def page_patterns(doc):
    h(doc, 'The five failure patterns')
    txt(doc, 'Each pattern is what happens when one of the five Fit Filters gets skipped. '
             'Tick the ones you recognise as you go.', size=10, after=8)
    rows = [
        ['#', 'Pattern', 'What it looks like from the inside', 'Filter', 'Seen it'],
        ['1', 'The Answer Nobody Needed',
         'The tool was impressive in the demo. Six months on it works, and changes nothing.', 'Problem', ''],
        ['2', 'The Quiet Boycott',
         'Licences bought, training delivered, announcement made. Usage sits with two enthusiasts.', 'People', ''],
        ['3', 'The Extra Step',
         'The tool sits beside the work rather than inside it, so using it is additional work.', 'Process', ''],
        ['4', 'The Unchecked Output',
         'Something crossed the boundary with no human in the way. Data went in, or output went out.', 'Protection', ''],
        ['5', 'The Pilot That Never Ended',
         'A trial that quietly became a subscription. No success measure, so no decision was required.', 'Payback', ''],
    ]
    t = doc.add_table(rows=1, cols=5)
    t.autofit = False
    grid_borders(t)
    widths = [520, 2050, 4136, 1120, 900]
    set_table_width_dxa(t, CONTENT)
    grid = t._tbl.find(qn('w:tblGrid'))
    for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(w))
    for i, htxt in enumerate(rows[0]):
        c = t.rows[0].cells[i]; c.width = Emu(widths[i] * 635)
        cell_shade(c, NAVY); set_cell_margins(c, 60, 60, 90, 90)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        add_inline(p, htxt, size=8.5, colour=WHITE, bold=True)
    for ri, row in enumerate(rows[1:]):
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            c = cells[ci]; c.width = Emu(widths[ci] * 635)
            if ri % 2 == 1:
                cell_shade(c, NAVY_LT)
            if ci == 4:
                cell_shade(c, WHITE if ri % 2 else WHITE)
            set_cell_margins(c, 90, 90, 90, 90)
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            bold = (ci == 1)
            # Teal fails on the pale-blue shaded rows (4.3:1), so navy there.
            col = NAVY if ci in (0, 1) else ((NAVY if ri % 2 == 1 else TEAL) if ci == 3 else BODY)
            add_inline(p, val, size=9, colour=col, bold=bold,
                       link_colour=NAVY if ri % 2 == 1 else TEAL)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    callout(doc, [
        '**The line worth remembering.** Not one of these five is a technology failure. '
        'Every one is a decision, and every one was made before the tool was switched on.',
    ], kind='teal')

    writeline(doc, 'The pattern closest to my own business, and why', lines=5, gap=18)


def page_session(doc):
    h(doc, 'During the session')

    eyebrow(doc, 'Opening poll')
    txt(doc, 'Have you ever quietly stopped using an AI tool your business paid for?', size=10, after=4)
    txt(doc, 'The room said:', size=10, after=3)
    writeline(doc, '', lines=2, gap=16)

    eyebrow(doc, 'Three documented cases')
    txt(doc, 'Note which pattern each one is, and the one detail worth repeating to your team.', size=10, after=6)
    rows = [
        ['Case', 'Pattern', 'The detail worth repeating'],
        ['Deloitte Australia, $440,000 government report', '', ''],
        ['A Victorian solicitor, practising certificate varied', '', ''],
        ['Jobs and Skills Australia, workers hiding AI use', '', ''],
    ]
    t = doc.add_table(rows=1, cols=3)
    t.autofit = False
    grid_borders(t)
    widths = [3500, 1200, 4326]
    set_table_width_dxa(t, CONTENT)
    grid = t._tbl.find(qn('w:tblGrid'))
    for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(w))
    for i, htxt in enumerate(rows[0]):
        c = t.rows[0].cells[i]; c.width = Emu(widths[i] * 635)
        cell_shade(c, NAVY); set_cell_margins(c, 60, 60, 90, 90)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        add_inline(p, htxt, size=8.5, colour=WHITE, bold=True)
    for row in rows[1:]:
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            c = cells[ci]; c.width = Emu(widths[ci] * 635)
            set_cell_margins(c, 190, 190, 90, 90)
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            add_inline(p, val, size=9, colour=NAVY if ci == 0 else BODY)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    eyebrow(doc, 'Mid-session poll')
    txt(doc, 'Which signal have you seen in the last month? Mine was:', size=10, after=3)
    writeline(doc, '', lines=2, gap=16)

    eyebrow(doc, 'Anything else worth capturing')
    writeline(doc, '', lines=7, gap=18)


def page_tool(doc):
    h(doc, 'The Failure Pattern Check')
    txt(doc, 'Name up to three AI tools the business already pays for. Work down the five signals '
             'and tick every one that is **true today**, not the ones that might become true. '
             'Honest beats generous.', size=10, after=8)

    signals = [
        ('1', 'Nobody can name the person who asked for it.',
         'Write the problem it solves in one sentence. If that sentence cannot be written, stop paying.'),
        ('2', 'Licences paid for materially exceed weekly active users.',
         'Ask three non-users what stops them. With curiosity, not correction.'),
        ('3', 'People do the task twice, once in the tool and once the old way.',
         'Map where the tool sits in the real workflow. If it is not on the path, move it or remove it.'),
        ('4', 'No named person checks output before it reaches a client or regulator.',
         'Name the checker. One person, one step, written down. Do this one first.'),
        ('5', 'Nobody can say whether it worked, and it has renewed at least once.',
         'Set the finish line even if late. One measure, one date, one decision.'),
    ]
    header = ['#', 'The signal, and what to do about it', 'Tool 1', 'Tool 2', 'Tool 3']
    widths = [480, 5346, 1066, 1067, 1067]
    t = doc.add_table(rows=1, cols=5)
    t.autofit = False
    grid_borders(t)
    set_table_width_dxa(t, CONTENT)
    grid = t._tbl.find(qn('w:tblGrid'))
    for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(w))
    for i, htxt in enumerate(header):
        c = t.rows[0].cells[i]; c.width = Emu(widths[i] * 635)
        cell_shade(c, NAVY); set_cell_margins(c, 70, 70, 90, 90)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        if i >= 2:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_inline(p, htxt, size=8.5, colour=WHITE, bold=True)

    for ri, (num, sig, act) in enumerate(signals):
        cells = t.add_row().cells
        for ci in range(5):
            cells[ci].width = Emu(widths[ci] * 635)
            set_cell_margins(cells[ci], 110, 110, 90, 90)
            if ri % 2 == 1 and ci < 2:
                cell_shade(cells[ci], NAVY_LT)
        p0 = cells[0].paragraphs[0]; p0.paragraph_format.space_after = Pt(0)
        # Teal fails on the pale-blue shaded rows (4.3:1), so navy there.
        add_inline(p0, num, size=9.5, colour=NAVY if ri % 2 == 1 else TEAL, bold=True)
        p1 = cells[1].paragraphs[0]; p1.paragraph_format.space_after = Pt(2)
        add_inline(p1, sig, size=9.5, colour=NAVY, bold=True)
        p2 = cells[1].add_paragraph(); p2.paragraph_format.space_after = Pt(0)
        # Muted fails on the shaded rows (4.2:1), so body there.
        add_inline(p2, act, size=8.5, colour=BODY if ri % 2 == 1 else MUTED)
        for ci in (2, 3, 4):
            pp = cells[ci].paragraphs[0]
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pp.paragraph_format.space_after = Pt(0)
            rr = pp.add_run(' ')
            rr.font.size = Pt(12)

    tally = t.add_row().cells
    for ci in range(5):
        tally[ci].width = Emu(widths[ci] * 635)
        cell_shade(tally[ci], NAVY_LT)
        set_cell_margins(tally[ci], 110, 110, 90, 90)
    pt = tally[1].paragraphs[0]; pt.paragraph_format.space_after = Pt(0)
    add_inline(pt, 'SIGNALS SHOWING', size=8.5, colour=NAVY, bold=True)
    for ci in (2, 3, 4):
        pp = tally[ci].paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pp.paragraph_format.space_after = Pt(0)
        rr = pp.add_run(' '); rr.font.size = Pt(12)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)

    callout(doc, [
        '**The pause rule.** One signal is something to fix. Two or more on the same tool usually '
        'means the deployment was rushed, and rushed deployments do not improve on their own. '
        'That is a decision to make this month, not this year.',
    ], kind='amber')


def page_action(doc):
    h(doc, 'My one action')
    callout(doc, [
        'Pick one AI tool the business is using right now. Check it against the five signals '
        '**this week**. If two or more show, that is a decision to make this month, not this year.',
    ], kind='teal')

    writeline(doc, 'The tool I am checking', lines=1)
    writeline(doc, 'I will have done it by', lines=1)
    writeline(doc, 'Who else needs to know, and what I will tell them', lines=2, gap=18)

    h(doc, 'Where to go next', level=2, before=14)
    numbered(doc, 1, '**The AI Readiness Mini-Diagnostic.** About ten minutes, free. The same ground as this page, but across the organisation rather than one tool.')
    numbered(doc, 2, '**A 30-minute Discovery Session.** No deck, no obligation, and you will be told plainly if there is nothing worth doing.')
    numbered(doc, 3, '**Your toolkit arrives within 24 hours.** Recording, this workbook, the quick-reference card and the Named Checker Register.')

    # Andrew's bio, then the call to action (contact skill Section 5: content,
    # Andrew block, CTA). The contact skill's Short form, text only (no photo in Word).
    # Pale-blue panel; navy and body text only (teal fails on #EAF0F8 under 24px).
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    no_borders(t)
    set_table_width_dxa(t, CONTENT)
    c = t.cell(0, 0); c.width = Emu(CONTENT * 635)
    cell_shade(c, NAVY_LT)
    set_cell_margins(c, 140, 140, 170, 170)
    p1 = c.paragraphs[0]; p1.paragraph_format.space_after = Pt(1)
    r = p1.add_run(CONTACT['name'])
    r.font.name = FONT; r.font.size = Pt(12); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(NAVY)
    p2 = c.add_paragraph(); p2.paragraph_format.space_after = Pt(4)
    r2 = p2.add_run(CONTACT['title'])
    r2.font.name = FONT; r2.font.size = Pt(9); r2.font.bold = True
    r2.font.color.rgb = RGBColor.from_string(NAVY)
    p3 = c.add_paragraph(); p3.paragraph_format.space_after = Pt(4)
    add_inline(p3, forms_or_stop()['short'], size=9)  # Short form, read fresh
    p4 = c.add_paragraph(); p4.paragraph_format.space_after = Pt(0)
    add_inline(p4, f"{CONTACT['email']}  ·  {CONTACT['website']}  ·  {CONTACT['location']}",
               size=9, colour=NAVY, bold=True)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    B.add_cta_block(doc,
        'Want to run this across everything, not one tool?',
        'A Discovery Session is 30 minutes on your own situation. No obligation, and you will '
        'be told plainly if there is nothing worth doing.')


# ── BUILD ─────────────────────────────────────────────────────────────
def build(out='GPS-AI_When-AI-Goes-Wrong_Participant-Workbook.docx'):
    forms_or_stop()   # read the bio first, so a failure stops before any build work
    doc = new_doc()
    cover(doc)
    body_section(doc)
    page_before(doc);   page_break(doc)
    page_patterns(doc); page_break(doc)
    page_session(doc);  page_break(doc)
    page_tool(doc);     page_break(doc)
    page_action(doc)
    doc.save(out)
    return out


if __name__ == '__main__':
    print(build())
