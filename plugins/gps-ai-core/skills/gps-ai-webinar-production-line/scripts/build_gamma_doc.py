#!/usr/bin/env python3
"""
Build the Gamma paste document from slides.json.

Two zones in one file:
  Zone 1  cover plus instructions plus the slide-type reference table
  Zone 2  the paste block, on-slide text only

Zone 2 carries no narration, no design notes and no slide-type labels, because
anything present in the pasted text becomes slide content in Gamma.
"""
import json, os
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import build_docx as B
from build_docx import (NAVY, TEAL, AMBER, AMBER_LT, NAVY_LT, BODY, MUTED, BORDER,
                        WHITE, FONT, CONTACT, new_doc, page_setup, cell_shade,
                        set_cell_margins, no_borders, grid_borders, left_bar,
                        cant_split, keep_together, add_inline,
                        set_table_width_dxa, set_table_indent, set_row_height_exact,
                        LOGO_REV, CONTENT_DXA)

DATA = json.load(open('slides.json', encoding='utf-8'))
META, SLIDES = DATA['meta'], DATA['slides']
OUT = 'GPS-AI_When-AI-Goes-Wrong_Gamma-Slide-Document.docx'


def configure_heading_styles(doc):
    """Redefine Word's built-in Heading 1 and List Bullet to GPS-AI brand.

    Gamma's 'split cards by Heading 1' reads the STYLE name on import, not the
    visual formatting, so the eighteen slide titles must carry the real
    Heading 1 style. Instruction-zone headings deliberately do not, so that an
    over-wide selection cannot create extra cards.
    """
    hs = doc.styles['Heading 1']
    hs.font.name = FONT; hs.font.size = Pt(17); hs.font.bold = True
    hs.font.color.rgb = RGBColor.from_string(NAVY)
    hs.paragraph_format.space_before = Pt(18)
    hs.paragraph_format.space_after = Pt(8)
    hs.paragraph_format.keep_with_next = True
    rpr = hs.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), FONT)

    lb = doc.styles['List Bullet']
    lb.font.name = FONT; lb.font.size = Pt(11)
    lb.font.color.rgb = RGBColor.from_string(BODY)
    lb.paragraph_format.space_after = Pt(5)
    lb.paragraph_format.left_indent = Cm(0.7)


def slide_title(doc, text):
    """A real Heading 1, which is what Gamma splits on."""
    p = doc.add_paragraph(style='Heading 1')
    keep_together(p, with_next=True)
    r = p.add_run(text)
    r.font.name = FONT; r.font.size = Pt(17); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(NAVY)
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '12')
    b.set(qn('w:space'), '4'); b.set(qn('w:color'), AMBER)
    bd.append(b); pPr.append(bd)
    return p


def slide_bullet(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(5)
    keep_together(p)
    add_inline(p, text, size=11)
    return p


def h(doc, text, level=1, before=None, after=None):
    sizes = {1: 17, 2: 13, 3: 11}
    colours = {1: NAVY, 2: TEAL, 3: BODY}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before if before is not None else (0 if level == 1 else 12))
    p.paragraph_format.space_after = Pt(after if after is not None else 6)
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


def txt(doc, text, size=10.5, colour=BODY, bold=False, italic=False, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    keep_together(p)
    add_inline(p, text, size=size, colour=colour, bold=bold, italic=italic)
    return p


def numbered(doc, n, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.8)
    p.paragraph_format.first_line_indent = Cm(-0.8)
    p.paragraph_format.space_after = Pt(5)
    keep_together(p)
    r = p.add_run(f'{n}   ')
    r.font.name = FONT; r.font.size = Pt(10.5); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(TEAL)
    add_inline(p, text, size=10.5)
    return p


def callout(doc, lines, kind='amber'):
    colour = AMBER if kind == 'amber' else TEAL
    fill = AMBER_LT if kind == 'amber' else NAVY_LT
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    set_table_width_dxa(t, CONTENT_DXA)
    c = t.cell(0, 0)
    cell_shade(c, fill); left_bar(c, colour, width=28)
    set_cell_margins(c, 130, 130, 190, 190)
    c.paragraphs[0].text = ''
    for i, ln in enumerate(lines):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        add_inline(p, ln, size=10)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)
    return t


def divider(doc, label):
    """Loud separator marking where the paste block begins."""
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    no_borders(t)
    set_table_width_dxa(t, CONTENT_DXA)
    set_table_indent(t, 0)
    c = t.cell(0, 0)
    cell_shade(c, NAVY)
    set_cell_margins(c, 200, 200, 200, 200)
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(label.upper())
    r.font.name = FONT; r.font.size = Pt(13); r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(AMBER)
    rPr = r.font.element.get_or_add_rPr()
    sp = OxmlElement('w:spacing'); sp.set(qn('w:val'), '60'); rPr.append(sp)
    cant_split(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return t


def build():
    doc = new_doc()
    configure_heading_styles(doc)

    # ── Cover ─────────────────────────────────────────────────────────
    B.build_cover(
        doc,
        'Slide Document for Gamma',
        'When AI Goes Wrong: five patterns every SME leader should recognise. '
        'Eighteen slides of on-slide text, ready to paste.',
        META['version'].replace('v1.0, ', ''),
    )
    B.add_body_section(doc, 'When AI Goes Wrong - Gamma slide document')

    # NOTE: the Gamma steps printed below mirror the Gamma rules in the
    # presentation-architect skill. If those rules change, update this block.
    # ── Instructions ──────────────────────────────────────────────────
    h(doc, 'How to use this document')
    txt(doc, 'This file has two zones. Everything above the navy divider is '
             'instruction and reference. Everything below it is slide text and nothing else.')

    callout(doc, [
        '**Select from the navy divider to the end of the document, and paste only that.** '
        'Anything you include from this page becomes a slide in Gamma, including these instructions.',
    ], kind='amber')

    h(doc, 'In Gamma', level=2)
    numbered(doc, 1, 'Choose **Create new**, then **Paste in text**.')
    numbered(doc, 2, 'Paste the selection. Set **Content** to *Preserve* rather than *Generate*, '
                     'so Gamma uses this wording instead of rewriting it.')
    numbered(doc, 3, 'Set **Split cards by** to *Heading 1*. Each slide title in this document '
                     'is a Heading 1, so this produces exactly eighteen cards.')
    numbered(doc, 4, 'Pick a theme, then apply the slide types from the table below. '
                     'Gamma will not infer them.')
    numbered(doc, 5, 'Add the graphics using the design column, and the generator prompts '
                     'in the Workstream B slide script.')

    h(doc, 'Why there are no speaker notes here', level=2)
    txt(doc, 'Gamma turns pasted body text into slide content, so narration pasted alongside '
             'the slide text ends up printed on the slides. The spoken narration lives in the '
             'Workstream B slide script, and the PPTX version of this deck carries it in proper '
             'speaker-notes fields.')

    # ── Slide type reference ──────────────────────────────────────────
    h(doc, 'Slide type and design reference')
    txt(doc, 'The GPS-AI sandwich rule: open DARK, alternate WHITE and AMBER through the body, '
             'close DARK. Every timed audience activity is AMBER without exception, because amber '
             'is the cue that something is expected of the audience.', after=8)

    rows = [['#', 'Type', 'Slide', 'Design note']]
    for s in SLIDES:
        rows.append([str(s['n']), s['type'], s['title'], s.get('design', '')])
    B.add_table(doc, rows)

    txt(doc, '**DARK** navy #1F3864 background, white text, amber accents.  '
             '**AMBER** #F5A623 background, navy text.  '
             '**WHITE** white background, navy headings, #2D3748 body, teal #007C8A accents. '
             'Amber text goes on navy only, never on white, teal or any pale background.', size=9.5, colour=MUTED)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ── Zone 2: the paste block ───────────────────────────────────────
    divider(doc, 'Paste from here to the end')

    for s in SLIDES:
        slide_title(doc, s['title'])
        for b in s.get('bullets', []):
            slide_bullet(doc, b)
        if s.get('subtitle'):
            txt(doc, s['subtitle'], size=11)
        if s.get('subheading'):
            txt(doc, s['subheading'], size=11)
        for extra in s.get('gammaExtra', []):
            slide_bullet(doc, extra)
        if s.get('note'):
            txt(doc, s['note'], size=10, colour=MUTED, italic=True, after=4)

    doc.save(OUT)
    return OUT


if __name__ == '__main__':
    print(build())
