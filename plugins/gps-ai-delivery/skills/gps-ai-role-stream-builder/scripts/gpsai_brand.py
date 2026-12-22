# -*- coding: utf-8 -*-
"""
GPS-AI Word document brand module.

Reverse-engineered directly from real shipped GPS-AI files (the COO stream
production package, the CTO/CDO stream, and the ED3 module-level Executive
Briefing). These templates are the shipped role stream look, kept
deliberately: gps-ai-brand-qa lists role stream documents as a named
exception, and gps-ai-document-style-system is the house standard for
other GPS-AI Word documents. Do not restyle these templates to it.

This module implements all three GPS-AI Word document visual templates
described in references/03-brand-and-document-types.md:

  Template A - internal navy header-band (Stream Production Package, Tool docs)
  Template B - plain document, no header/footer (Lesson and Knowledge Check docs)
  Template C - cover page + running header/footer (Executive Briefing)

Templates A and B share the same body-content helpers (h1/h2/h3/body/
bullet/rule/field_table/data_table/callout_box) because they differ only
in header/footer treatment and body text colour. Template C has its own
set of body helpers (prefixed brief_) because its visual language
(bordered H1s, checkbox lines, a two-column anchors table) is genuinely
different, not a variant of Template A/B.

Dependencies: python-docx (`pip install python-docx --break-system-packages`)
and Node, which runs gps-ai-document-style-system scripts/bio.js to read
Andrew's Medium bio from gps-ai-contact-and-cta-standards (medium_bio()).
"""

import datetime
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------------------------------------------------------------------
# Design tokens - see references/03-brand-and-document-types.md
# ---------------------------------------------------------------------------

NAVY = RGBColor(0x1F, 0x38, 0x64)
TEAL = RGBColor(0x00, 0x7C, 0x8A)
AMBER = RGBColor(0xF5, 0xA6, 0x23)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BODY = RGBColor(0x2D, 0x37, 0x48)
SECONDARY = RGBColor(0x64, 0x74, 0x8B)
DANGER = RGBColor(0xC0, 0x39, 0x2B)
# Status set: copies of gps-ai-html-design-system Section 4 (good, caution,
# problem). They pass as text on white and light fills and carry white text
# as fills. The older bright pair failed at 2.9:1.
WARNING = RGBColor(0x92, 0x40, 0x0E)
SUCCESS = RGBColor(0x04, 0x78, 0x57)
PROBLEM = RGBColor(0xB9, 0x1C, 0x1C)
LESSON_TEXT = RGBColor(0x22, 0x22, 0x22)
SLATE = RGBColor(0x44, 0x54, 0x6A)

LIGHT_FILL = "EEF2F6"
CALLOUT_FILL_HEX = "EAF0F8"   # navy-light
NAVY_HEX = "1F3864"
TEAL_HEX = "007C8A"
AMBER_HEX = "F5A623"
WHITE_HEX = "FFFFFF"
DANGER_HEX = "C0392B"
WARNING_HEX = "92400E"
SUCCESS_HEX = "047857"
PROBLEM_HEX = "B91C1C"

FONT = "Calibri"

# Copies of gps-ai-contact-and-cta-standards Section 1. That skill owns
# these values: if it changes, update them here to match.
CONTACT_TITLE = "Founder & Managing Director, GPS-AI"
CONTACT_EMAIL = "andrew.cooke@business-gps.com.au"
CONTACT_WEBSITE = "gps-ai.com.au"
CONTACT_NAME = f"Andrew Cooke | {CONTACT_TITLE}"
CONTACT_LINE = f"{CONTACT_EMAIL} | {CONTACT_WEBSITE}"
# Year computed at build time in Perth (the build machine may run on UTC), never typed.
CURRENT_YEAR = datetime.datetime.now(ZoneInfo("Australia/Perth")).year
# The copyright line is read from the contact skill by copyright_line() below.

# ---------------------------------------------------------------------------
# Andrew's written credentials: the Medium form from gps-ai-contact-and-cta-
# standards Section 2, read at build time through gps-ai-document-style-system
# scripts/bio.js (Andrew, 13 Nov 2026). Never typed in here. Spoken
# introductions in the video scripts are voice, not a bio form.
# ---------------------------------------------------------------------------
_CONTACT_SKILL, _STYLE_SKILL = "gps-ai-contact-and-cta-standards", "gps-ai-document-style-system"
_medium = None


def _skill_roots():
    """Skills folders that hold both the contact skill and the style system's bio.js,
    most specific first, so the bio and the copyright line come from the same place."""
    roots = [Path(os.environ["GPSAI_SKILLS_ROOT"])] if os.environ.get("GPSAI_SKILLS_ROOT") else []
    roots.append(Path(__file__).resolve().parents[2])  # this skill's skills folder
    synced = Path.home() / ".claude" / "skills" / "synced"
    if synced.is_dir():
        roots.extend(sorted(x for x in synced.iterdir() if x.is_dir()))
    roots += [Path("/mnt/skills/user"), Path.home() / ".claude" / "skills"]
    return [r for r in roots if (r / _STYLE_SKILL / "scripts" / "bio.js").is_file()
            and (r / _CONTACT_SKILL / "SKILL.md").is_file()]


_copyright = None


def copyright_line():
    """The copyright default from gps-ai-contact-and-cta-standards Section 1, exactly
    as written there, with this year (Andrew, 13 Nov 2026; Template A named GPS-AI
    as the owner before then). Stops the build if it cannot be read."""
    global _copyright
    if _copyright is not None:
        return _copyright

    def stop(why):
        sys.exit("STOPPED, nothing built: could not read the copyright line from "
                 + _CONTACT_SKILL + ": " + why + ". Fix that and build again; never type it in.")

    roots = _skill_roots()
    if not roots:
        stop(_STYLE_SKILL + "/scripts/bio.js and " + _CONTACT_SKILL + " not found together")
    text = (roots[0] / _CONTACT_SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r"^\| Copyright default[^|]*\| `([^`]+)` \|", text, re.M)
    if not m or "[year]" not in m.group(1):
        stop('no "Copyright default" row with [year] in Section 1')
    _copyright = m.group(1).replace("[year]", str(CURRENT_YEAR))
    return _copyright


def medium_bio():
    """{'credentials': one line, 'keynote': one line}; stops the build if it cannot be read."""
    global _medium
    if _medium is not None:
        return _medium

    def stop(why):
        sys.exit("STOPPED, nothing built: could not read Andrew's Medium bio from "
                 + _CONTACT_SKILL + ": " + why + ". Fix that and build again; never type the bio in.")

    node = shutil.which("node")
    if not node:
        stop("Node is not installed, so bio.js cannot run (run this in the Claude app's workspace, "
             "or ask Claude to install Node)")
    bio = next((r / _STYLE_SKILL / "scripts" / "bio.js" for r in _skill_roots()), None)
    if bio is None:
        stop(_STYLE_SKILL + "/scripts/bio.js and " + _CONTACT_SKILL + " not found together")
    js = ("const b = require(" + json.dumps(str(bio)) + ");"
          "process.stdout.write(JSON.stringify({source: b.source, m: b.mediumParts()}));")
    try:
        r = subprocess.run([node, "-e", js], capture_output=True, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        stop("bio.js did not answer within 30 seconds")
    if r.returncode != 0:
        stop("bio.js failed: " + r.stderr.strip())
    if r.stderr.strip():
        print("note from bio.js: " + r.stderr.strip(), file=sys.stderr)
    data = json.loads(r.stdout)
    if data.get("source") != "contact skill":
        stop("bio.js fell back to its spare copies")
    _medium = {"credentials": data["m"]["credentials"], "keynote": data["m"]["keynote"]}
    return _medium


# ---------------------------------------------------------------------------
# Low-level OOXML helpers
# ---------------------------------------------------------------------------

def _set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def _set_cell_margins(cell, top=40, bottom=40, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement('w:tcMar')
    for tag, val in (('top', top), ('bottom', bottom), ('left', left), ('right', right)):
        node = OxmlElement(f'w:{tag}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        mar.append(node)
    tcPr.append(mar)


def _no_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'), 'none')
        e.set(qn('w:sz'), '0')
        e.set(qn('w:color'), 'FFFFFF')
        borders.append(e)
    tcPr.append(borders)


def _set_table_borders(table, color="D9DDE3", sz=4):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'), 'single')
        e.set(qn('w:sz'), str(sz))
        e.set(qn('w:color'), color)
        borders.append(e)
    tblPr.append(borders)


def add_run(paragraph, text, size=10.5, color=BODY, bold=False, italic=False,
            font=FONT, caps=False):
    run = paragraph.add_run(text)
    run.font.name = font
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), font)
    if caps:
        capsEl = OxmlElement('w:caps')
        rPr.append(capsEl)
    return run


def spacer(doc, pt=8):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(pt)
    p.paragraph_format.space_before = Pt(0)
    return p


def new_document():
    """Standard A4 page setup shared by every GPS-AI document template."""
    doc = Document()
    section = doc.sections[0]
    section.page_height = Cm(29.7)
    section.page_width = Cm(21.0)
    section.top_margin = Cm(1.6)
    section.bottom_margin = Cm(1.6)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)
    normal = doc.styles['Normal']
    normal.font.name = FONT
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = BODY
    return doc


# ---------------------------------------------------------------------------
# Page-number safety
# ---------------------------------------------------------------------------

def add_page_number_field(paragraph, size=8.5, color=WHITE):
    """
    Insert a live PAGE field correctly (inside a run, inside a <w:fldSimple>),
    avoiding the known python-docx PageNumberElement({}) bug that emits a
    bare <w:pgNum/> outside any run - invalid OOXML that LibreOffice
    tolerates but Microsoft Word can corrupt on open. See
    references/03-brand-and-document-types.md. Use this helper any time a
    document needs an actual page number; none of the three pilot templates
    currently do, but a future variant might.
    """
    run = paragraph.add_run()
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.color.rgb = color
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'PAGE')
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = "1"
    r.append(t)
    fld.append(r)
    run._element.addnext(fld)
    return fld


# ---------------------------------------------------------------------------
# Template A - internal navy header-band (Stream Production Package, Tools)
# ---------------------------------------------------------------------------

def add_branded_header(doc, programme_line, title, code_version):
    """3-cell navy header band: GPS-AI / programme | Title | code + version."""
    section = doc.sections[0]
    header = section.header
    header.is_linked_to_previous = False
    for p in list(header.paragraphs):
        p.text = ""
    tbl = header.add_table(rows=1, cols=3, width=Cm(17.0))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    widths = [Cm(5.6), Cm(8.0), Cm(3.4)]
    for i, w in enumerate(widths):
        tbl.columns[i].width = w
    _set_table_borders(tbl, color=NAVY_HEX, sz=0)
    row = tbl.rows[0]

    c0 = row.cells[0]
    _set_cell_shading(c0, NAVY_HEX)
    _no_borders(c0)
    _set_cell_margins(c0, top=60, bottom=60, left=90, right=40)
    c0.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
    add_run(p0, "GPS-AI", size=14, color=WHITE, bold=True)
    p0b = c0.add_paragraph()
    add_run(p0b, programme_line, size=9, color=TEAL, bold=False)

    c1 = row.cells[1]
    _set_cell_shading(c1, NAVY_HEX)
    _no_borders(c1)
    _set_cell_margins(c1, top=70, bottom=70, left=40, right=40)
    c1.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(p1, title, size=15, color=AMBER, bold=True)

    c2 = row.cells[2]
    _set_cell_shading(c2, NAVY_HEX)
    _no_borders(c2)
    _set_cell_margins(c2, top=70, bottom=70, left=40, right=90)
    c2.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(p2, code_version, size=9, color=WHITE)


def add_branded_footer(doc, extra_line=None):
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False
    for p in list(footer.paragraphs):
        p.text = ""
    tbl = footer.add_table(rows=1, cols=1, width=Cm(17.0))
    _set_table_borders(tbl, color=NAVY_HEX, sz=0)
    cell = tbl.rows[0].cells[0]
    _set_cell_shading(cell, NAVY_HEX)
    _no_borders(cell)
    _set_cell_margins(cell, top=90, bottom=90, left=90, right=90)
    p1 = cell.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(p1, extra_line or CONTACT_NAME, size=8.5, color=WHITE)
    p2 = cell.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(p2, CONTACT_LINE, size=8.5, color=WHITE)
    p3 = cell.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(p3, copyright_line(), size=8.5, color=WHITE)


# ---------------------------------------------------------------------------
# Shared body helpers - Templates A and B
# ---------------------------------------------------------------------------

def h1(doc, text, color=NAVY, size=16):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    add_run(p, text, size=size, color=color, bold=True)
    return p


def h2(doc, text, color=TEAL, size=12.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    add_run(p, text, size=size, color=color, bold=True)
    return p


def h3(doc, text, color=NAVY, size=11):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    add_run(p, text, size=size, color=color, bold=True)
    return p


def body(doc, text, size=10.5, color=BODY, italic=False, bold=False,
         space_after=6, space_before=2):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    add_run(p, text, size=size, color=color, italic=italic, bold=bold)
    return p


def bullet(doc, text, size=10.5, color=BODY):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    for r in list(p.runs):
        r.text = ""
    add_run(p, text, size=size, color=color)
    return p


def rule(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(10)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), 'D9DDE3')
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def page_break(doc):
    doc.add_page_break()


def field_table(doc, rows, label_w=Cm(3.6), value_w=Cm(13.0), label_color=WHITE,
                 label_fill=NAVY_HEX, value_color=BODY, zebra=True):
    """A two-column label/value table, navy label cells."""
    tbl = doc.add_table(rows=0, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl)
    for i, (label, value) in enumerate(rows):
        r = tbl.add_row()
        r.cells[0].width = label_w
        r.cells[1].width = value_w
        lc, vc = r.cells
        _set_cell_shading(lc, label_fill)
        _set_cell_margins(lc)
        _set_cell_margins(vc)
        lc.vertical_alignment = WD_ALIGN_VERTICAL.TOP
        vc.vertical_alignment = WD_ALIGN_VERTICAL.TOP
        p = lc.paragraphs[0]
        add_run(p, label, size=9.5, color=label_color, bold=True)
        if zebra and i % 2 == 1:
            _set_cell_shading(vc, "F4F6F8")
        vp = vc.paragraphs[0]
        if isinstance(value, list):
            add_run(vp, value[0] if value else "", size=9.5, color=value_color)
            for extra in value[1:]:
                p2 = vc.add_paragraph()
                add_run(p2, extra, size=9.5, color=value_color)
        else:
            add_run(vp, value, size=9.5, color=value_color)
    return tbl


def data_table(doc, headers, data_rows, col_widths=None, header_fill=NAVY_HEX,
               header_color=WHITE, zebra_fill="F4F6F8"):
    """Standard data table with a navy header row."""
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl)
    hdr = tbl.rows[0]
    for i, htext in enumerate(headers):
        cell = hdr.cells[i]
        _set_cell_shading(cell, header_fill)
        _set_cell_margins(cell)
        if col_widths:
            cell.width = col_widths[i]
        p = cell.paragraphs[0]
        add_run(p, htext, size=9, color=header_color, bold=True)
    for ri, row_vals in enumerate(data_rows):
        r = tbl.add_row()
        for ci, val in enumerate(row_vals):
            cell = r.cells[ci]
            _set_cell_margins(cell)
            if col_widths:
                cell.width = col_widths[ci]
            if ri % 2 == 1:
                _set_cell_shading(cell, zebra_fill)
            p = cell.paragraphs[0]
            add_run(p, str(val), size=9, color=BODY)
    return tbl


def callout_box(doc, lines, fill=LIGHT_FILL, border=NAVY_HEX, title=None, title_color=NAVY):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.rows[0].cells[0]
    _set_cell_shading(cell, fill)
    _set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'), 'single')
        e.set(qn('w:sz'), '6')
        e.set(qn('w:color'), border)
        borders.append(e)
    tcPr.append(borders)
    first = True
    if title:
        p = cell.paragraphs[0]
        add_run(p, title, size=10.5, color=title_color, bold=True)
        first = False
    for line in lines:
        if first:
            p = cell.paragraphs[0]
            first = False
        else:
            p = cell.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        add_run(p, line, size=9.5, color=BODY)
    return tbl


def status_cell_color(status):
    s = status.strip().lower()
    if s.startswith('red') or s in ('high', 'fail'):
        return PROBLEM_HEX
    if s.startswith('amber') or s in ('medium', 'conditional'):
        return WARNING_HEX
    if s.startswith('green') or s in ('low', 'pass'):
        return SUCCESS_HEX
    return "FFFFFF"


# ---------------------------------------------------------------------------
# Generic block renderer - used by build_tool.py so every tool doc doesn't
# need bespoke hand-written table code (references/05-content-schema.md
# documents the block JSON shape this consumes)
# ---------------------------------------------------------------------------

def render_blocks(doc, blocks):
    for blk in blocks:
        btype = blk.get("type")
        if btype == "heading":
            h2(doc, blk["text"])
        elif btype == "subheading":
            h3(doc, blk["text"])
        elif btype == "body":
            body(doc, blk["text"])
        elif btype == "bullets":
            for item in blk.get("items", []):
                bullet(doc, item)
        elif btype == "table":
            data_table(doc, blk["headers"], blk.get("rows", []))
            spacer(doc, 6)
        elif btype == "field_table":
            field_table(doc, blk.get("rows", []))
            spacer(doc, 6)
        elif btype == "callout":
            callout_box(doc, blk.get("lines", []), title=blk.get("title"))
            spacer(doc, 6)
        elif btype == "rule":
            rule(doc)
        elif btype == "page_break":
            page_break(doc)
        else:
            raise ValueError(f"Unknown tool doc block type: {btype!r}")


# ---------------------------------------------------------------------------
# Template C - cover page + running header/footer (Executive Briefing)
# ---------------------------------------------------------------------------

def brief_new_document():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Twips(1008)
    section.bottom_margin = Twips(1008)
    section.left_margin = Twips(1080)
    section.right_margin = Twips(1080)
    normal = doc.styles['Normal']
    normal.font.name = FONT
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = LESSON_TEXT
    return doc


def brief_setup_sections(doc, running_header_text, running_footer_left, running_footer_right):
    """
    Sets up the first-page-different behaviour: page 1 (cover) gets a
    genuinely blank header/footer, page 2+ gets the running header/footer.
    Call this once, before writing the cover page content. Order matters -
    set different_first_page_header_footer BEFORE clearing the first-page
    header/footer, and set is_linked_to_previous = False on each header/
    footer object before writing into it. Getting this order wrong is the
    most common way this template silently reverts to Word's default
    "same header everywhere" behaviour - see
    references/03-brand-and-document-types.md.
    """
    section = doc.sections[0]
    section.different_first_page_header_footer = True

    section.first_page_header.is_linked_to_previous = False
    for p in list(section.first_page_header.paragraphs):
        p.text = ""
    section.first_page_footer.is_linked_to_previous = False
    for p in list(section.first_page_footer.paragraphs):
        p.text = ""

    header = section.header
    header.is_linked_to_previous = False
    for p in list(header.paragraphs):
        p.text = ""
    p = header.paragraphs[0]
    add_run(p, running_header_text, size=9, color=SLATE)

    footer = section.footer
    footer.is_linked_to_previous = False
    for p in list(footer.paragraphs):
        p.text = ""
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(p, running_footer_left, size=8, color=SLATE)
    p2 = footer.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(p2, running_footer_right, size=8, color=SLATE)

    return section


def brief_para(doc, space_before=0, space_after=6, align=None, border_bottom=None, border_top=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if align is not None:
        p.alignment = align
    if border_bottom or border_top:
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement('w:pBdr')
        if border_top:
            top = OxmlElement('w:top')
            top.set(qn('w:val'), 'single')
            top.set(qn('w:sz'), str(border_top[1]))
            top.set(qn('w:space'), '8')
            top.set(qn('w:color'), border_top[0])
            pBdr.append(top)
        if border_bottom:
            bottom = OxmlElement('w:bottom')
            bottom.set(qn('w:val'), 'single')
            bottom.set(qn('w:sz'), str(border_bottom[1]))
            bottom.set(qn('w:space'), '4')
            bottom.set(qn('w:color'), border_bottom[0])
            pBdr.append(bottom)
        pPr.append(pBdr)
    return p


def brief_h1(doc, text):
    p = brief_para(doc, space_before=16, space_after=8, border_bottom=(TEAL_HEX, 8))
    add_run(p, text, size=13, color=NAVY, bold=True)
    return p


def brief_h2(doc, text):
    p = brief_para(doc, space_before=12, space_after=6)
    add_run(p, text, size=11.5, color=NAVY, bold=True)
    return p


def brief_body(doc, text, size=10.5, color=LESSON_TEXT, space_after=6):
    p = brief_para(doc, space_after=space_after)
    add_run(p, text, size=size, color=color)
    return p


def brief_checkbox(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(7)
    pPr = p._p.get_or_add_pPr()
    ind = OxmlElement('w:ind')
    ind.set(qn('w:left'), '567')
    ind.set(qn('w:hanging'), '283')
    pPr.append(ind)
    add_run(p, "☐  ", size=10.5, color=TEAL)
    add_run(p, text, size=10.5, color=LESSON_TEXT)
    return p


def brief_callout_box(doc, title, lines):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl, color="auto")
    cell = tbl.rows[0].cells[0]
    _set_cell_shading(cell, CALLOUT_FILL_HEX)
    _set_cell_margins(cell, top=160, bottom=160, left=200, right=200)
    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_after = Pt(3)
    add_run(p0, title, size=10.5, color=NAVY, bold=True)
    for line in lines:
        p = cell.add_paragraph()
        add_run(p, line, size=10.5, color=LESSON_TEXT)
    return tbl


def brief_anchors_table(doc, rows):
    """rows: list of (anchor_label, requirement_text) - anchor_label may
    contain \\n to stack a module tag under the anchor name."""
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl, color="auto")
    tbl.columns[0].width = Cm(4.6)
    tbl.columns[1].width = Cm(11.9)
    hdr = tbl.rows[0]
    for i, htext in enumerate(["Anchor", "What it requires of you"]):
        cell = hdr.cells[i]
        _set_cell_shading(cell, NAVY_HEX)
        _set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        add_run(p, htext, size=9.5, color=WHITE, bold=True)
    for anchor, requirement in rows:
        r = tbl.add_row()
        c0, c1 = r.cells
        _set_cell_shading(c0, "FFFFFF")
        _set_cell_shading(c1, "FFFFFF")
        _set_cell_margins(c0)
        _set_cell_margins(c1)
        anchor_lines = anchor.split("\n")
        first = True
        for line in anchor_lines:
            p = c0.paragraphs[0] if first else c0.add_paragraph()
            first = False
            add_run(p, line, size=9.5, color=LESSON_TEXT, bold=(line == anchor_lines[0]))
        p1 = c1.paragraphs[0]
        add_run(p1, requirement, size=9.5, color=LESSON_TEXT)
    return tbl


def brief_build_cover_page(doc, title_label, title_main, title_sub,
                            signature_line, cluster_line, footer_brand_line):
    p = brief_para(doc, space_before=70, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, title_label, size=11, color=TEAL, bold=True, caps=True)

    p = brief_para(doc, space_before=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, title_main, size=24, color=NAVY, bold=True)

    p = brief_para(doc, space_before=8, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, title_sub, size=13, color=SLATE)

    brief_para(doc, space_before=30, align=WD_ALIGN_PARAGRAPH.CENTER, border_top=(AMBER_HEX, 12))

    p = brief_para(doc, space_before=13, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, signature_line, size=11, color=NAVY, italic=True)

    p = brief_para(doc, space_before=80, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, cluster_line, size=10.5, color=SLATE)

    p = brief_para(doc, space_before=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_run(p, footer_brand_line, size=10.5, color=SLATE)

    doc.add_page_break()


def save(doc, path):
    doc.save(path)
    return path
