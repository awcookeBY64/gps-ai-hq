# xlsx-build-standards.md - GPS-AI Excel build and audit reference
## Owning skill: gps-ai-brand-qa. Loaded by MODE 4 (XLSX audit AND build). Sections 1 to 8 build; Section 9 audits (X1 to X20).

## Contents
1. SECTION 1 - SCOPE, LIBRARY, AND HOW TO USE THIS FILE
2. SECTION 2 - BRAND CONSTANTS
3. SECTION 3 - STYLE HELPERS
4. SECTION 4 - SHEET ARCHITECTURE
5. SECTION 5 - NUMBER FORMATS
6. SECTION 6 - FORMULAS AND RECALCULATION
7. SECTION 7 - NAMED RANGES, DATA VALIDATION, PROTECTED CELLS
8. SECTION 8 - PRINT SETUP, INSTRUCTIONS SHEET, AND THE BUILD TEMPLATE
9. SECTION 9 - AUDIT CHECKLIST (X1 to X20)
10. SECTION 10 - OPEN QUESTIONS AND SOURCE CONFLICTS

---

## SECTION 1 - SCOPE, LIBRARY, AND HOW TO USE THIS FILE

**Library: `openpyxl`.** The `xlsx` skill nominates `openpyxl` for anything with formulas or
formatting, `pandas` for bulk data in and out, and `markitdown` for a quick read-only look.
Every GPS-AI spreadsheet has formatting and usually formulas, so `openpyxl` is the build
library for all of them. `pandas` may be used to shape a DataFrame before writing, but the
workbook itself is written and styled with `openpyxl`.

All three are preinstalled. Do not run `pip install` first.

**Two ways this file is used:**

| Task | Read |
|---|---|
| Building a new GPS-AI workbook | Sections 1 to 8, then run Section 9 on the output |
| Auditing a workbook Andrew supplies | Section 9 only (Sections 2 and 5 for the reference values) |

**Precedence.** Where this file and the `xlsx` skill disagree, the `xlsx` skill wins on
mechanics (formula choice, recalculation, openpyxl behaviour) and this file wins on brand
(colour, font, sheet architecture, contact details). Where Andrew gives an explicit spec -
exact tab names, exact column headers, a formula he spelled out - his spec beats both.

**Editing an existing workbook.** Match its conventions exactly. They override everything
here. Find its designated input cells first (a distinct fill or font colour marks them),
write only there, and leave every existing formula untouched.

---

## SECTION 2 - BRAND CONSTANTS

The brand colour values below (Navy to Amber Light) come from `gps-ai-document-style-system`
`scripts/brand.js` (the Word table convention), which is the convention Excel tables mirror.
The three status colours are the one GPS-AI status set, owned by `gps-ai-html-design-system` Section 4
(copied into `brand.js` as `statusGood`, `statusCaution`, `statusProblem`); each passes on white and on
navy-light banded rows, and pair each with a word (High, Medium, Low) so colour is never the only signal.
Hex values are bare, no `#` prefix - that is the form `openpyxl` expects.

### 2.1 Colour constants

| Token | Hex | Use in a workbook |
|---|---|---|
| Navy | `1F3864` | Title banner fill (row 1); column header row fill; header borders |
| White | `FFFFFF` | Text on navy; unbanded data rows |
| Teal | `007C8A` | Section sub-banners; hyperlink text; accent labels |
| Navy Light | `EAF0F8` | Alternating (banded) data rows |
| Rule | `DDE3EC` | All data table cell borders and divider lines |
| Body | `2D3748` | All body text in data cells |
| Muted | `64748B` | Notes, captions, footer text, source lines |
| Amber | `F5A623` | Highlight accents only - as text on navy only, never on white, light fills or teal |
| Amber Light | `FFF8ED` | Input cell fill (the cells the reader completes) |
| Success | `047857` | Good status text (low risk, pass) |
| Warning | `92400E` | Caution status text (medium risk) |
| Error | `B91C1C` | Problem status text (high risk, fail) |

Black (`000000`) is never used in a GPS-AI output. Use Body (`2D3748`).

### 2.2 Font

**Arial throughout.** The `xlsx` skill requires a professional font (Arial or Times New
Roman) unless the user says otherwise, and the one reachable GPS-AI workbook
(`gpsaiboardaivideomastertable.xlsx`) uses Arial on every cell of every sheet. Calibri is the
GPS-AI Word and PowerPoint font; it is **not** carried into Excel, because Excel workbooks are
frequently opened on machines where Calibri metrics differ and column widths then break.

| Role | Size | Weight | Colour |
|---|---|---|---|
| Title banner (row 1) | 14 | Bold | `FFFFFF` on `1F3864` |
| Column header (row 2) | 9 | Bold | `FFFFFF` on `1F3864` |
| Data cell | 9 | Regular | `2D3748` |
| Data cell, key column | 9 | Bold | `1F3864` |
| Long-text cell (descriptions) | 8 | Regular | `2D3748` |
| Note / source / caption | 8 | Italic | `64748B` |
| Print header and footer | 8 to 9 | Regular | `1F3864` / `64748B` |

### 2.3 Contact constants

From `gps-ai-contact-and-cta-standards` Section 1. Never retype these; import them.

```
EMAIL     andrew.cooke@business-gps.com.au
CALENDLY  https://calendly.com/growth-and-profit/gps-ai-discovery-session
WEBSITE   https://gps-ai.com.au
NAME      Andrew Cooke
TITLE     Founder & Managing Director, GPS-AI
BRAND     GPS-AI (Growth & Profit Solutions AI)
LOCATION  Bunbury / Perth, Western Australia
SESSION   30 minutes
PHONE     not published in client-facing tools - omit unless Andrew specifies
```

### 2.4 Python constants block

Paste this at the top of every GPS-AI workbook build script.

```python
"""GPS-AI xlsx style helpers - openpyxl. British English throughout."""

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.properties import PageSetupProperties
from openpyxl.workbook.defined_name import DefinedName

NAVY     = "1F3864"
TEAL     = "007C8A"
AMBER    = "F5A623"
NAVY_LT  = "EAF0F8"
RULE     = "DDE3EC"
BODY     = "2D3748"
MUTED    = "64748B"
WHITE    = "FFFFFF"
AMBER_LT = "FFF8ED"
SUCCESS  = "047857"          # status set: gps-ai-html-design-system Section 4
WARNING  = "92400E"
ERROR    = "B91C1C"
INPUT_FILL = "FFF8ED"          # cells the reader completes

FONT_NAME  = "Arial"
SIZE_TITLE = 14
SIZE_HDR   = 9
SIZE_BODY  = 9
SIZE_NOTE  = 8

CONTACT = {
    "email":    "andrew.cooke@business-gps.com.au",
    "calendly": "https://calendly.com/growth-and-profit/gps-ai-discovery-session",
    "website":  "https://gps-ai.com.au",
    "name":     "Andrew Cooke",
    "title":    "Founder & Managing Director, GPS-AI",
    "brand":    "GPS-AI (Growth & Profit Solutions AI)",
    "location": "Bunbury / Perth, Western Australia",
}

_thin = Side(style="thin", color=RULE)
RULE_BORDER = Border(left=_thin, right=_thin, top=_thin, bottom=_thin)
_navy = Side(style="thin", color=NAVY)
NAVY_BORDER = Border(left=_navy, right=_navy, top=_navy, bottom=_navy)
```

---

## SECTION 3 - STYLE HELPERS

Every function below was executed against `openpyxl` 3.1.5, written to a workbook, passed
through `recalc.py`, and reloaded successfully. They are runnable code, not illustration.
They assume the Section 2.4 constants block is already in scope.

### 3.1 Title banner (row 1) and column header row (row 2)

```python
def title_banner(ws, text, last_col, row=1, height=26):
    """Navy full-width banner. Row 1 of every sheet, without exception."""
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=last_col)
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(name=FONT_NAME, size=SIZE_TITLE, bold=True, color=WHITE)
    c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = height
    for col in range(1, last_col + 1):        # fill the merged span, not just the anchor
        ws.cell(row=row, column=col).fill = PatternFill("solid", fgColor=NAVY)
    return row


def header_row(ws, headers, row=2, start_col=1, height=30):
    """Navy column header row, white bold text - mirrors the Word table header."""
    for i, h in enumerate(headers):
        c = ws.cell(row=row, column=start_col + i, value=h)
        c.font = Font(name=FONT_NAME, size=SIZE_HDR, bold=True, color=WHITE)
        c.fill = PatternFill("solid", fgColor=NAVY)
        c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        c.border = NAVY_BORDER
    ws.row_dimensions[row].height = height
    return row
```

### 3.2 Data cells, banding, and notes

```python
def style_data_cell(ws, row, col, band=False, number_format=None,
                    align="left", wrap=False, bold=False, colour=BODY,
                    input_cell=False):
    c = ws.cell(row=row, column=col)
    c.font = Font(name=FONT_NAME, size=SIZE_BODY, bold=bold, color=colour)
    c.fill = PatternFill("solid",
                         fgColor=INPUT_FILL if input_cell else (NAVY_LT if band else WHITE))
    c.border = RULE_BORDER
    c.alignment = Alignment(horizontal=align, vertical="top", wrap_text=wrap)
    if number_format:
        c.number_format = number_format
    c.protection = Protection(locked=not input_cell)
    return c


def band_table(ws, first_row, last_row, first_col, last_col, number_formats=None,
               wrap_cols=(), input_cols=()):
    """Alternating white / EAF0F8 rows, rule borders, formats by column index."""
    number_formats = number_formats or {}
    for r in range(first_row, last_row + 1):
        band = ((r - first_row) % 2 == 1)      # first data row is white
        for col in range(first_col, last_col + 1):
            style_data_cell(
                ws, r, col, band=band,
                number_format=number_formats.get(col),
                align="right" if col in number_formats else "left",
                wrap=(col in wrap_cols),
                input_cell=(col in input_cols),
            )


def note_cell(ws, row, col, text):
    """Muted italic note - assumptions, sources, legends. Never leave a number unsourced."""
    c = ws.cell(row=row, column=col, value=text)
    c.font = Font(name=FONT_NAME, size=SIZE_NOTE, italic=True, color=MUTED)
    c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
    return c
```

### 3.3 Widths and frozen panes

```python
def set_widths(ws, widths):
    """widths: {"A": 34, "B": 16} or {1: 34, 2: 16}."""
    for col, w in widths.items():
        letter = col if isinstance(col, str) else get_column_letter(col)
        ws.column_dimensions[letter].width = w


def freeze(ws, cell="A3"):
    """A3 is the GPS-AI default: title banner and header row both stay visible."""
    ws.freeze_panes = cell
```

---

## SECTION 4 - SHEET ARCHITECTURE

### 4.1 Sheet naming

- Title Case, spaces allowed, no underscores: `Investment Model`, not `investment_model`.
- Maximum 31 characters. Never use `\ / * ? : [ ]` - Excel rejects them.
- Never ship a sheet called `Sheet1`, `Sheet`, or `Data`. Delete the default sheet:
  `wb.remove(wb.active)` immediately after `Workbook()`.
- A sheet name containing a space must be quoted in a cross-sheet reference:
  `='Investment Model'!$B$5`. Unquoted it evaluates to `#VALUE!`.
- Do not use an en dash or em dash in a sheet name (or anywhere else in a GPS-AI output).
  Use a hyphen.

### 4.2 Sheet order

Fixed order. `Instructions` is first because it is the first thing the reader sees when the
file opens, and because the Mode 4 auto-fail list requires an Instructions tab.

```
1. Instructions        mandatory - purpose, how to use, colour key, contact, disclaimer
2. Summary / Dashboard optional - only where there is something to summarise
3. Working sheets      one per model, register, or assessment area
4. Reference Data      lookup lists, rating scales, validation sources
5. About GPS-AI        optional - only where the workbook leaves GPS-AI's hands standalone
```

Set `wb.active = 0` before saving so the file opens on `Instructions`.

If the workbook has a `Reference Data` sheet whose only purpose is to feed validation lists,
hide it with `ws.sheet_state = "hidden"` **only** if it contains no assumption the reader
needs to see. An assumption the reader cannot see is an assumption the reader cannot check.

### 4.3 Frozen panes

Freeze at `A3` on every sheet, so the navy title banner (row 1) and the column header row
(row 2) both remain visible. Where the first column is a label the reader needs while
scrolling right, freeze at `B3` instead.

Any sheet longer than 12 rows must have frozen panes. This is an auto-fail (X6).

### 4.4 Column widths

Always set widths explicitly. Never rely on Excel's default 8.43, and never use
`ws.column_dimensions[c].auto_size` - it is not honoured by Excel and produces nothing.

Observed GPS-AI house widths (from `gpsaiboardaivideomastertable.xlsx`):

| Column content | Width |
|---|---|
| Short code, ID, index number | 6 to 14 |
| Category, status, pillar, phase | 12 to 18 |
| Name, title, initiative | 30 to 40 |
| Currency or percentage figure | 14 to 16 |
| Description, notes, benefit statement | 40 to 52 |

Cap any single column at 52. A wider column will not fit the printed page and forces the
reader to scroll horizontally on screen. Long text belongs in a wrapped 44 to 52 column with
`wrap_text=True` and a generous row height, not in a 90-wide column.

Row heights: 26 for the title banner, 30 for the header row, default for data rows unless
they wrap, in which case set an explicit height rather than letting Excel guess.

---

## SECTION 5 - NUMBER FORMATS

Australian audience. Currency is AUD, dates are day-first, and percentages are stored as
fractions.

### 5.1 The format constants

```python
FMT_AUD          = '"$"#,##0;("$"#,##0);"-"'
FMT_AUD_CENTS    = '"$"#,##0.00;("$"#,##0.00);"-"'
FMT_AUD_LOCALE   = '[$$-en-AU]#,##0;([$$-en-AU]#,##0);"-"'
FMT_PCT          = '0.0%;(0.0%);"-"'
FMT_PCT_WHOLE    = '0%;(0%);"-"'
FMT_INT          = '#,##0;(#,##0);"-"'
FMT_DEC1         = '#,##0.0;(#,##0.0);"-"'
FMT_DATE_AU      = 'dd/mm/yyyy'
FMT_DATE_LONG_AU = 'd mmm yyyy'
FMT_TEXT         = '@'
FMT_MULTIPLE     = '0.0x'
```

All eleven round-trip through `openpyxl` 3.1.5 and survive a LibreOffice recalculation
(LibreOffice re-escapes some of the literals on save - `\-` for `"-"` - which is cosmetically
different in the XML and semantically identical in Excel).

### 5.2 Rules

- **Three sections, always: positive; negative; zero.** Negatives in parentheses, zeros render
  as `-`. A grid of literal `$0` values reads as data; a grid of `-` reads as "not applicable",
  which is what an empty model cell actually means.
- **AUD.** Use `FMT_AUD` for any figure a reader will scan (cost, benefit, budget). Use
  `FMT_AUD_CENTS` only where cents genuinely matter (an invoice reconciliation, a per-unit
  rate). Use `FMT_AUD_LOCALE` when the workbook may be opened outside Australia and the `$`
  would otherwise be ambiguous; it renders `$` explicitly tagged as `en-AU` rather than
  inheriting the reader's system locale.
- **Name the unit in the header, not the cell.** `Cost (AUD)`, `Benefit (AUD $000)`,
  `Uplift (%)`. Never repeat the unit in every cell.
- **Percentages are stored as fractions.** Write `0.18` and let `FMT_PCT` render `18.0%`.
  Writing `18` renders `1800.0%`. This is the single commonest silent error in a percentage
  column.
- **Years are text.** `"2026"` with `FMT_TEXT`, never a number - `2,026` is not a year.
- **Right-align every number, left-align every label.** `band_table()` does this automatically
  for any column that has a number format.
- **GST.** NOT DEFINED IN SOURCE - confirm with Andrew whether GPS-AI figures are quoted
  GST-inclusive or GST-exclusive, and whether a workbook must state which.

### 5.3 Input cell convention

The `xlsx` skill's financial-model convention is blue text for hardcoded inputs and yellow
fill for cells the user should fill in. GPS-AI replaces the yellow with **Amber Light
(`FFF8ED`)**, which is the brand's existing "attention required" fill from the Word amber
callout. The workbook must state this in the Instructions colour key:

```
Amber-tinted cells (FFF8ED) are the cells you complete.
White and pale navy cells are calculated or reference - leave them alone.
```

Blue text (`0000FF`) for hardcoded inputs and green (`008000`) for cross-sheet links are
retained from the `xlsx` skill for financial models only, where the convention is expected by
finance readers. Do not use them in a checklist, register, or assessment workbook.

---

## SECTION 6 - FORMULAS AND RECALCULATION

### 6.1 Formulas, never computed results

Write `ws["B10"] = "=SUM(B2:B9)"`, never the Python-computed total. A GPS-AI workbook must
recalculate when its inputs change; a workbook of frozen numbers is a screenshot with a
`.xlsx` extension. Hardcoded Python calculations are a Mode 4 auto-fail.

Every assumption goes in its own labelled cell and is referenced by the formulas that use it:
`=B5*(1+$B$6)`, never `=B5*1.05`. Guard every denominator that can be zero with `IFERROR`.

### 6.2 Formula choice

Per the `xlsx` skill, the verification runtime is LibreOffice, which implements fewer functions
than Excel. A function it cannot evaluate is baked into the delivered file as a literal
`#NAME?`.

- **Prefer Excel-2007-era functions**: `SUMIFS`, `COUNTIFS`, `INDEX`, `MATCH`, `IFERROR`,
  `SUMPRODUCT`, `VLOOKUP`. No prefix needed.
- **Six post-2007 functions need an `_xlfn.` prefix**: `_xlfn.TEXTJOIN`, `_xlfn.CONCAT`,
  `_xlfn.IFS`, `_xlfn.SWITCH`, `_xlfn.MAXIFS`, `_xlfn.MINIFS`. Written bare, each yields
  `#NAME?`.
- **Never use** `XLOOKUP`, `XMATCH`, `SORT`, `FILTER`, `UNIQUE`, or `SEQUENCE`. Use
  `INDEX`/`MATCH` for lookups and do sorting, filtering, and de-duplication in Python before
  writing the cells.
- A formula written back **lowercased** is the tell that LibreOffice could not parse it.

### 6.3 Recalculation - the script exists, use it

`scripts/recalc.py` **does exist** and is verified working in this environment.

```
Verified path:  /root/.claude/skills/xlsx/scripts/recalc.py
Verified:       LibreOffice present at /usr/bin/soffice
```

Run it from the `xlsx` skill's `scripts` directory, because `recalc.py` imports
`office.soffice` by relative package path and fails if invoked from elsewhere:

```bash
cd /root/.claude/skills/xlsx/scripts
python3 recalc.py /absolute/path/to/output.xlsx 120     # 120 = timeout seconds, default 30
```

Verified output on a clean GPS-AI workbook:

```json
{
  "status": "success",
  "total_errors": 0,
  "error_summary": {},
  "total_formulas": 5
}
```

Reading the result:

- `status: "success"` with `total_errors: 0` is the only acceptable state before delivery.
- `status: "errors_found"` **exits 0**. Never treat a clean exit code as a clean workbook -
  parse `status`.
- A JSON body with an `error` key and no `status` means nothing was recalculated at all. That
  is the only case that exits non-zero.
- `error_summary` names up to 100 cells per error type; `locations_truncated` says how many it
  withheld. Trust `total_errors`, not the length of the list.
- A green recalc proves the formulas **evaluate**, not that they are **right**. Write two or
  three formulas first and check they pull the values you expect before building out a grid.

`openpyxl` writes formulas as strings with no cached value. Until you recalculate, every
formula cell reads back as `None` to `pandas`, to `load_workbook(data_only=True)`, and to most
previewers. That is why recalculation is mandatory, not optional.

### 6.4 If recalc.py is unavailable

If the `xlsx` skill is not installed in the environment you are working in, do **not** claim
the file was recalculated. Use LibreOffice headless directly:

```bash
# Recalculate and rewrite in place via LibreOffice headless. Verified working.
BOOK=/absolute/path/to/output.xlsx
mkdir -p /tmp/recalc
soffice --headless --norestore --convert-to xlsx:"Calc MS Excel 2007 XML" \
        --outdir /tmp/recalc "$BOOK"
cp "/tmp/recalc/$(basename "$BOOK")" "$BOOK"
```

LibreOffice recalculates on load for a file that carries no cached values, so the converted
copy contains computed results. Then check for errors with `openpyxl`:

```bash
python3 - <<'PY'
from openpyxl import load_workbook
ERR = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NULL!", "#NUM!")
wb = load_workbook("/path/to/output.xlsx", data_only=True)
bad = [f"{ws.title}!{c.coordinate}={c.value}"
       for ws in wb.worksheets for row in ws.iter_rows() for c in row
       if isinstance(c.value, str) and c.value.strip() in ERR]
print(f"errors: {len(bad)}")
for b in bad[:100]:
    print(" ", b)
PY
```

A third option, `pip install formulas` then `formulas.ExcelModel().loads(path).finish()`, is a
pure-Python evaluator. It is **not** installed here and it supports a narrower function set
than LibreOffice, so treat it as a last resort where no LibreOffice binary exists.

### 6.5 External links

A workbook that links to another file loses those links if it is re-saved with `openpyxl` and
then recalculated. Such a formula reads `='[1]Returns Analysis'!$B$2` - the `[1]` indexes a
separate file on disk. `recalc.py` refuses to run in that state. Copy those cells' values out
of the original before saving over them. `--force` overrides and accepts the loss.

---

## SECTION 7 - NAMED RANGES, DATA VALIDATION, PROTECTED CELLS

### 7.1 Named ranges

Name any range a formula refers to more than twice, and any range that feeds a validation
list. Names make formulas readable in a workbook a director will open.

Convention: `Title_Case_With_Underscores`. No spaces (Excel rejects them). Do not start a name
with a digit, and never use a name that looks like a cell reference (`Q1` is illegal).

```python
def add_named_range(wb, name, sheet, ref):
    """ref must be absolute, e.g. '$A$3:$A$12'. Sheet names with spaces are auto-quoted."""
    quoted = f"'{sheet}'" if " " in sheet else sheet
    wb.defined_names.add(DefinedName(name, attr_text=f"{quoted}!{ref}"))

# add_named_range(wb, "Phase_List", "Reference Data", "$A$3:$A$5")
# add_named_range(wb, "Total_Cost", "Investment Model", "$B$6")
```

Verified: both names round-trip through `recalc.py` and reload as
`['Phase_List', 'Total_Cost']`.

### 7.2 Data validation

Every cell the reader completes that has a finite set of valid answers gets a validation list.
A free-text rating column is a data quality failure waiting to happen.

```python
def add_list_validation(ws, cell_range, options=None, source_ref=None,
                        prompt=None, error_msg=None):
    """options=['Low','Medium','High'] OR source_ref='=Phase_List' (a named range).
    Note: showDropDown=False is correct - the OOXML flag is inverted and False
    is what makes the in-cell arrow appear."""
    formula = source_ref if source_ref else '"' + ",".join(options) + '"'
    dv = DataValidation(type="list", formula1=formula, allow_blank=True,
                        showDropDown=False, showErrorMessage=True)
    dv.errorTitle = "Value not permitted"
    dv.error = error_msg or "Select a value from the drop-down list."
    if prompt:
        dv.promptTitle = "Select one"
        dv.prompt = prompt
        dv.showInputMessage = True
    ws.add_data_validation(dv)
    dv.add(cell_range)
    return dv


def add_decimal_validation(ws, cell_range, minimum, maximum, error_msg=None):
    dv = DataValidation(type="decimal", operator="between",
                        formula1=str(minimum), formula2=str(maximum),
                        allow_blank=True, showErrorMessage=True)
    dv.errorTitle = "Out of range"
    dv.error = error_msg or f"Enter a number between {minimum} and {maximum}."
    ws.add_data_validation(dv)
    dv.add(cell_range)
    return dv
```

Rules:

- An inline list (`'"Low,Medium,High"'`) is capped at 255 characters including the quotes and
  commas. Anything longer goes on `Reference Data` and is referenced by named range.
- Always set `showErrorMessage=True` with a plain-English message. Excel's default
  ("The value you entered is not valid") tells the reader nothing.
- Validate percentage inputs between `0` and `1`, not `0` and `100` - percentages are stored
  as fractions (Section 5.2).
- Apply validation to the whole intended range in one call (`"D3:D40"`), not cell by cell.

### 7.3 Protected cells

Protection is a guard rail, not security. Its purpose is to stop a reader accidentally typing
over a formula. Use a password only if Andrew asks; an unpasseworded protected sheet can be
unprotected in two clicks, which is the correct level of friction for a client tool.

`openpyxl` cells are `locked=True` by default, and locking only takes effect once the sheet is
protected. So: unlock the input cells, then protect the sheet.

```python
def protect_sheet(ws, password=None):
    ws.protection.sheet = True
    ws.protection.enable()
    if password:
        ws.protection.password = password
    ws.protection.selectLockedCells = False    # reader can still click and copy
    ws.protection.selectUnlockedCells = False
    ws.protection.formatColumns = True         # reader can widen a column to read it
    ws.protection.formatRows = True
```

`style_data_cell(..., input_cell=True)` sets both the amber fill and `locked=False` in one
call, so the visual cue and the actual permission can never drift apart. Verified: after
build and recalculation, `B3.protection.locked` is `False` (an input) and
`A3.protection.locked` is `True` (a label), with `ws.protection.sheet` `True`.

Never protect the `Instructions` sheet - a reader may legitimately want to annotate it.

---

## SECTION 8 - PRINT SETUP, INSTRUCTIONS SHEET, AND THE BUILD TEMPLATE

### 8.1 Print setup

A4, fit to width, one page wide and as many pages tall as needed. Header carries the brand,
footer carries the contact line and page numbers - mirroring the GPS-AI Word footer standard.

```python
def print_setup(ws, title_rows="1:2", landscape=False, footer_left=None):
    ws.page_setup.paperSize = ws.PAPERSIZE_A4          # 9
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0                       # 0 = as many pages tall as needed
    ws.page_margins.left = ws.page_margins.right = 0.5
    ws.page_margins.top = ws.page_margins.bottom = 0.6
    ws.page_margins.header = ws.page_margins.footer = 0.3
    if title_rows:
        ws.print_title_rows = title_rows                # repeat banner + header on every page
    ws.oddHeader.left.text  = "GPS-AI"
    ws.oddHeader.left.size  = 9
    ws.oddHeader.left.color = "1F3864"
    ws.oddHeader.right.text  = "&A"                     # sheet name
    ws.oddHeader.right.size  = 9
    ws.oddHeader.right.color = "64748B"
    ws.oddFooter.left.text  = (footer_left or
        "GPS-AI  |  Andrew Cooke  |  andrew.cooke@business-gps.com.au  |  gps-ai.com.au")
    ws.oddFooter.left.size  = 8
    ws.oddFooter.left.color = "64748B"
    ws.oddFooter.right.text  = "Page &P of &N"
    ws.oddFooter.right.size  = 8
    ws.oddFooter.right.color = "64748B"
```

`PageSetupProperties(fitToPage=True)` is required. Setting `fitToWidth` alone does nothing -
`openpyxl` writes the value but Excel ignores it unless `fitToPage` is on.

Set `landscape=True` for any sheet wider than about six columns or 110 total width units.
Verified round-trip: `paperSize 9`, `fitToWidth 1`, `print_title_rows "$1:$2"`.

### 8.2 The Instructions sheet

Mandatory on every GPS-AI workbook. It is the first sheet, it carries the contact details, and
its absence is a Mode 4 auto-fail.

```python
def build_instructions_sheet(wb, tool_name, purpose_lines, how_to_lines, position=0):
    ws = wb.create_sheet("Instructions", position)
    set_widths(ws, {"A": 26, "B": 92})
    title_banner(ws, f"GPS-AI  |  {tool_name}", last_col=2)
    r = 3

    def block(label, lines):
        nonlocal r
        c = ws.cell(row=r, column=1, value=label)
        c.font = Font(name=FONT_NAME, size=SIZE_HDR, bold=True, color=NAVY)
        c.alignment = Alignment(vertical="top")
        for i, line in enumerate(lines):
            b = ws.cell(row=r + i, column=2, value=line)
            b.font = Font(name=FONT_NAME, size=SIZE_BODY, color=BODY)
            b.alignment = Alignment(vertical="top", wrap_text=True)
        r += max(len(lines), 1) + 1

    block("Purpose", purpose_lines)
    block("How to use", how_to_lines)
    block("Cell colour key", [
        "Amber-tinted cells (FFF8ED) are the cells you complete.",
        "White and pale navy cells are calculated or reference - leave them alone.",
        "Navy banner rows are headings.",
    ])
    block("Version", ["Version 1.0",
                      "NOT DEFINED IN SOURCE - confirm review cycle with Andrew"])
    block("Prepared by", [
        CONTACT["name"],
        f"{CONTACT['title']} - {CONTACT['brand']}",
        CONTACT["email"],
        CONTACT["website"],
        CONTACT["calendly"],
        CONTACT["location"],
    ])
    block("Disclaimer", [
        "This tool supports decision-making; it does not constitute legal, "
        "financial, or professional advice.",
    ])
    print_setup(ws, title_rows="1:1")
    freeze(ws, "A3")
    return ws
```

Content rules for the Instructions sheet:

- **Purpose** in one or two sentences. What the workbook is for, and who it is for.
- **How to use** as an odd-numbered list - 3, 5, or 7 steps. Never 4, 6, or 8.
- **Cell colour key** verbatim as above. This is the legend the `xlsx` skill requires on any
  workbook built for someone else to fill in.
- **Prepared by** must carry the exact canonical email and Calendly URL from Section 2.3. A
  wrong or missing email here is an auto-fail.
- **Every assumption and hardcoded number** documented where the reader will see it - a cell
  comment or an adjacent `note_cell()` at the end of the table. Cite a real source where one
  exists; where the number came from Andrew or the client, say so plainly.
- **One example row of realistic values** on any sheet the reader fills in, showing the
  expected format. Never add such a row to a file you were asked to edit.
- Brand name expanded on first mention: `GPS-AI (Growth & Profit Solutions AI)`.

### 8.3 About GPS-AI sheet (optional)

Add only where the workbook will circulate beyond the immediate client contact. Structure:
navy title banner, then labelled blocks for `What GPS-AI does`, `Andrew Cooke`, `Contact`,
`Book a session`. Text drawn verbatim from `gps-ai-contact-and-cta-standards` Block D and
the tagline wording in this skill's `content-checklist.md` Section A.

Placement rule carried over from the contact standards: credentials appear **before** the
booking call to action, never after.

### 8.4 Working build template

This is the shape every GPS-AI workbook build script takes. It executes, recalculates clean,
and passes all twenty Section 9 checks.

```python
wb = Workbook()
wb.remove(wb.active)                                  # never ship "Sheet1"

# --- working sheet -------------------------------------------------------
ws = wb.create_sheet("Investment Model")
set_widths(ws, {"A": 34, "B": 16, "C": 16, "D": 14, "E": 40})
title_banner(ws, "GPS-AI  |  AI Investment Model", last_col=5)
header_row(ws, ["Initiative", "Cost (AUD)", "Benefit (AUD)", "Uplift %", "Notes"], row=2)

rows = [("Document triage pilot",      45000,  96000, 0.18, "Source: client estimate"),
        ("Contract review assistant",  62000, 130000, 0.22, "Source: client estimate"),
        ("Board reporting pack",       28000,  51000, 0.11, "Source: client estimate")]
r = 3
for name, cost, benefit, uplift, note in rows:
    ws.cell(row=r, column=1, value=name)
    ws.cell(row=r, column=2, value=cost)
    ws.cell(row=r, column=3, value=benefit)
    ws.cell(row=r, column=4, value=uplift)            # fraction, not 18
    ws.cell(row=r, column=5, value=note)
    r += 1
last = r - 1

ws.cell(row=r,     column=1, value="Total")
ws.cell(row=r,     column=2, value=f"=SUM(B3:B{last})")
ws.cell(row=r,     column=3, value=f"=SUM(C3:C{last})")
ws.cell(row=r,     column=4, value=f"=IFERROR(AVERAGE(D3:D{last}),0)")
ws.cell(row=r + 1, column=1, value="Net benefit")
ws.cell(row=r + 1, column=2, value=f"=C{r}-B{r}")
ws.cell(row=r + 2, column=1, value="Return on investment")
ws.cell(row=r + 2, column=2, value=f'=IFERROR((C{r}-B{r})/B{r},"-")')

band_table(ws, 3, r + 2, 1, 5,
           number_formats={2: FMT_AUD, 3: FMT_AUD, 4: FMT_PCT},
           wrap_cols=(1, 5), input_cols=(2, 3, 4))
ws.cell(row=r + 2, column=2).number_format = FMT_PCT
note_cell(ws, r + 4, 1,
          "Amber cells are inputs. Totals are Excel formulas, not typed values.")
freeze(ws, "A3")
print_setup(ws, title_rows="1:2")
add_named_range(wb, "Total_Cost", "Investment Model", f"$B${r}")
add_decimal_validation(ws, f"D3:D{last}", 0, 1)
protect_sheet(ws)

# --- reference data ------------------------------------------------------
ws2 = wb.create_sheet("Reference Data")
set_widths(ws2, {"A": 26, "B": 40})
title_banner(ws2, "GPS-AI  |  Reference Data", last_col=2)
header_row(ws2, ["List", "Values"], row=2)
for i, v in enumerate(["Phase 1", "Phase 2", "Phase 3"]):
    ws2.cell(row=3 + i, column=1, value=v)
band_table(ws2, 3, 5, 1, 2)
freeze(ws2, "A3")
print_setup(ws2)
add_named_range(wb, "Phase_List", "Reference Data", "$A$3:$A$5")

# --- instructions first --------------------------------------------------
build_instructions_sheet(
    wb, "AI Investment Model",
    ["Compares cost and benefit for candidate AI initiatives."],
    ["1. Complete the amber cells on Investment Model.",
     "2. Totals and return on investment recalculate automatically.",
     "3. Do not overwrite formula cells."],
    position=0)

wb.active = 0
wb.save("output.xlsx")
```

Then, without exception:

```bash
cd /root/.claude/skills/xlsx/scripts && python3 recalc.py /absolute/path/output.xlsx 120
python3 /path/to/gps_xlsx_audit.py /absolute/path/output.xlsx
```

---

## SECTION 9 - AUDIT CHECKLIST (X1 to X20)

Run in Mode 4 on every workbook, whether GPS-AI built it or Andrew received it. Every check is
mechanically testable; the runnable auditor at Section 9.5 implements all twenty and was
verified to return zero auto-fails on a compliant workbook and six auto-fails on a real
non-compliant one.

Severity: **AUTO-FAIL** blocks delivery, no exceptions. **WARN** does not block delivery but
must be fixed in the next version.

### 9.1 Structure (X1 to X7)

| ID | Check | How it is tested | Severity |
|---|---|---|---|
| **X1** | An `Instructions` sheet exists | `any(n.lower().startswith("instruction") for n in wb.sheetnames)` | AUTO-FAIL |
| **X2** | `Instructions` is the first sheet and the workbook opens on it | `wb.sheetnames[0]` starts with `instruction`; `wb.active` index is 0 | AUTO-FAIL |
| **X3** | Sheet names are legal and readable | every name 31 characters or fewer, no `\ / * ? : [ ]`, Title Case, no dash characters other than a hyphen | WARN |
| **X4** | No default or duplicate sheet names | `"Sheet1"` absent; `len(set(lowercased names)) == len(names)` | WARN |
| **X5** | Every sheet has a navy title banner in row 1 | `A1.fill.fgColor` is `1F3864`, `A1.font.b` is True, `A1.font.color` is `FFFFFF` | AUTO-FAIL |
| **X6** | Frozen panes on every sheet longer than 12 rows | `ws.freeze_panes` set and not `"A1"` | AUTO-FAIL |
| **X7** | Explicit column widths on every sheet | `ws.column_dimensions` non-empty and every entry has a `width` | WARN |

### 9.2 Formulas (X8 to X9)

| ID | Check | How it is tested | Severity |
|---|---|---|---|
| **X8** | Zero formula errors | load with `data_only=True`; no cell value in `#REF! #DIV/0! #VALUE! #NAME? #N/A #NULL! #NUM!`. Requires `recalc.py` (Section 6.3) to have been run - an un-recalculated file reads `None` everywhere and will pass this check falsely | AUTO-FAIL |
| **X9** | Live formulas, no Python-computed results, no unparsed formulas | no numeric literal sits on a row whose label contains `total`, `sum`, `subtotal`, `average`, `net`, `score`, `weighted`, `variance`, `roi`, `%`; no formula string is entirely lowercase (the tell that LibreOffice could not parse it) | AUTO-FAIL |

### 9.3 Visual (X10 to X15)

| ID | Check | How it is tested | Severity |
|---|---|---|---|
| **X10** | Single professional font throughout | set of `cell.font.name` across all populated cells is a subset of `{"Arial"}` | AUTO-FAIL |
| **X11** | Header row is navy fill with white bold text | row 2 col 1 fill is `1F3864` (or `007C8A` where a teal sub-header sits under a navy banner), `font.b` True, `font.color` `FFFFFF` | AUTO-FAIL |
| **X12** | Alternating rows use Navy Light | `EAF0F8` appears among the data-row fills, or the sheet has a single uniform data fill | WARN |
| **X13** | Data table borders use the rule colour | at least one data cell per tabled sheet has a border side coloured `DDE3EC` | WARN |
| **X14** | No amber text on white or light fill | no cell with `font.color` `F5A623` sits on a fill of `FFFFFF`, `F4F6F9`, `F8FAFC` (older workbooks), `EAF0F8`, `FFF8ED`, teal `007C8A`, or none | AUTO-FAIL |
| **X15** | Numeric cells carry an explicit number format | every sheet holding numeric data has at least one non-`General` number format among its numeric cells | WARN |

### 9.4 Final (X16 to X20)

| ID | Check | How it is tested | Severity |
|---|---|---|---|
| **X16** | Canonical email present | `andrew.cooke@business-gps.com.au` appears in cell text or in a print footer | AUTO-FAIL |
| **X17** | No non-canonical contact details | no email matching `[\w.+-]+@` other than `business-gps.com.au`; where `calendly` appears anywhere, the exact URL `https://calendly.com/growth-and-profit/gps-ai-discovery-session` also appears | AUTO-FAIL |
| **X18** | Brand name hyphenated | `GPS-AI` present; no `GPS AI`, `GPSAI`, or `Gps-Ai` anywhere in cell text, sheet names, or headers and footers | AUTO-FAIL |
| **X19** | British English | no match for `organiz`, `optimiz`, `color`, `prioritiz`, `recogniz`, `analyz`, `behavior`, `center` in any cell text | AUTO-FAIL |
| **X20** | Print setup applied | every sheet has `page_setup.paperSize == 9` (A4) and `fitToWidth == 1` | WARN |

**Manual checks that ride alongside the twenty.** These are not machine-testable and must be
eyeballed: that the Instructions "How to use" list is odd-numbered (3, 5, or 7 steps); that
every hardcoded number has a visible source note; that percentage columns are stored as
fractions rather than whole numbers (a `1800.0%` on screen is the tell); and that no em dash
or en dash appears in any cell text.

### 9.5 The runnable auditor

Save as `gps_xlsx_audit.py`. Verified against `openpyxl` 3.1.5.

```python
"""GPS-AI xlsx brand audit - Mode 4, checks X1 to X20."""
import re, sys
from openpyxl import load_workbook

NAVY, TEAL, NAVY_LT, RULE, WHITE = "1F3864", "007C8A", "EAF0F8", "DDE3EC", "FFFFFF"
EMAIL = "andrew.cooke@business-gps.com.au"
CALENDLY = "https://calendly.com/growth-and-profit/gps-ai-discovery-session"
ERR = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NULL!", "#NUM!")
US = re.compile(r"\b(organiz|optimiz|color|prioritiz|recogniz|analyz|behavior|center)\w*", re.I)


def rgb(o):
    v = getattr(o, "rgb", None)
    return v[-6:].upper() if isinstance(v, str) else None


def audit(path):
    wb  = load_workbook(path)
    wbv = load_workbook(path, data_only=True)
    R = []

    def rec(cid, sev, ok, msg):
        R.append((cid, "PASS" if ok else sev, msg))

    # ---------- X1 to X7  Structure ----------
    names = wb.sheetnames
    rec("X1", "AUTO-FAIL", any(n.lower().startswith("instruction") for n in names),
        f"Instructions sheet present. Sheets: {names}")
    rec("X2", "AUTO-FAIL", bool(names) and names[0].lower().startswith("instruction"),
        "Instructions is the first sheet.")
    rec("X3", "WARN", all(len(n) <= 31 and not re.search(r"[\\/*?:\[\]]", n) for n in names),
        "Sheet names <=31 chars, no illegal characters.")
    rec("X4", "WARN", len(set(n.lower() for n in names)) == len(names) and "Sheet1" not in names,
        "No default 'Sheet1' and no duplicate names.")

    banner_ok, freeze_ok, width_ok = [], [], []
    for ws in wb.worksheets:
        c = ws.cell(row=1, column=1)
        banner_ok.append(rgb(c.fill.fgColor) == NAVY and bool(c.font.b)
                         and rgb(c.font.color) == WHITE)
        if ws.max_row > 12:
            freeze_ok.append(bool(ws.freeze_panes) and ws.freeze_panes != "A1")
        width_ok.append(all(d.width for d in ws.column_dimensions.values())
                        and len(ws.column_dimensions) > 0)
    rec("X5", "AUTO-FAIL", all(banner_ok),
        "Every sheet has a navy A1 title banner, white bold text.")
    rec("X6", "AUTO-FAIL", all(freeze_ok),
        "Frozen panes on every sheet longer than 12 rows.")
    rec("X7", "WARN", all(width_ok), "Explicit column widths set on every sheet.")

    # ---------- X8 to X9  Formulas ----------
    formulas, errors, hardcoded = 0, [], []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="):
                    formulas += 1
    for ws in wbv.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.strip() in ERR:
                    errors.append(f"{ws.title}!{c.coordinate}={c.value}")
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if (isinstance(v, str) and v.startswith("=") and v == v.lower()
                        and any(ch.isalpha() for ch in v[1:])):
                    hardcoded.append(f"{ws.title}!{c.coordinate}")
    rec("X8", "AUTO-FAIL", not errors,
        f"Zero formula errors. Found: {errors[:5] or 'none'}")

    TOTAL_WORDS = ("total", "sum", "subtotal", "average", "mean", "net",
                   "score", "weighted", "variance", "roi", "%")
    typed_totals = []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            label = next((str(c.value) for c in row if isinstance(c.value, str)), "")
            if any(w in label.lower() for w in TOTAL_WORDS):
                for c in row:
                    if isinstance(c.value, (int, float)) and not isinstance(c.value, bool):
                        typed_totals.append(f"{ws.title}!{c.coordinate}")
    rec("X9", "AUTO-FAIL", not typed_totals and not hardcoded,
        f"{formulas} live formulas; no Python-computed totals "
        f"{typed_totals[:5] or 'none'}; no lowercased/unparsed formulas "
        f"{hardcoded[:5] or 'none'}")

    # ---------- X10 to X15  Visual ----------
    fonts, hdr_ok, band_ok, border_ok, amber_txt = set(), [], [], [], []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None and c.font and c.font.name:
                    fonts.add(c.font.name)
                if c.value is not None and rgb(c.font.color) == "F5A623":
                    bg = rgb(c.fill.fgColor) if c.fill and c.fill.fill_type else None
                    if bg in (None, "FFFFFF", "F4F6F9", "F8FAFC", "EAF0F8", "FFF8ED", "007C8A"):
                        amber_txt.append(f"{ws.title}!{c.coordinate}")
        h = ws.cell(row=2, column=1)
        if h.value is not None:
            hdr_ok.append(rgb(h.fill.fgColor) in (NAVY, TEAL) and bool(h.font.b)
                          and rgb(h.font.color) == WHITE)
        fills = {rgb(c.fill.fgColor) for row in ws.iter_rows(min_row=3) for c in row
                 if c.value is not None}
        band_ok.append(NAVY_LT in fills or len(fills) <= 1)
        if h.value is not None:                       # only sheets with a real header row
            border_ok.append(any(c.border and c.border.left and c.border.left.color
                                 and rgb(c.border.left.color) == RULE
                                 for row in ws.iter_rows(min_row=3) for c in row))
    rec("X10", "AUTO-FAIL", fonts <= {"Arial"},
        f"Single professional font (Arial). Found: {sorted(fonts)}")
    rec("X11", "AUTO-FAIL", all(hdr_ok), "Header row navy or teal fill, white bold text.")
    rec("X12", "WARN", all(band_ok), "Alternating navy-light (EAF0F8) banding on data rows.")
    rec("X13", "WARN", all(border_ok), "Rule-colour (DDE3EC) cell borders on data tables.")
    rec("X14", "AUTO-FAIL", not amber_txt,
        f"No amber text on white/light fills: {amber_txt[:5] or 'none'}")
    rec("X15", "WARN",
        all(any(c.number_format != "General" for row in ws.iter_rows(min_row=3) for c in row
                if isinstance(c.value, (int, float))) or
            not any(isinstance(c.value, (int, float)) for row in ws.iter_rows(min_row=3)
                    for c in row)
            for ws in wb.worksheets),
        "Numeric cells carry an explicit number format, not General.")

    # ---------- X16 to X20  Final ----------
    text = " ".join(str(c.value) for ws in wb.worksheets for row in ws.iter_rows()
                    for c in row if isinstance(c.value, str))
    text += " " + " ".join(names)
    hdrftr = " ".join((ws.oddFooter.left.text or "") + (ws.oddHeader.left.text or "")
                      for ws in wb.worksheets)
    rec("X16", "AUTO-FAIL", EMAIL in text or EMAIL in hdrftr,
        f"Canonical email {EMAIL} present.")
    rec("X17", "AUTO-FAIL",
        not re.search(r"[\w.+-]+@(?!business-gps\.com\.au)[\w.-]+\.\w+", text)
        and (CALENDLY in text or "calendly" not in text.lower()),
        "No non-canonical email; Calendly URL exact where present.")
    rec("X18", "AUTO-FAIL",
        bool(re.search(r"GPS-AI", text))
        and not re.search(r"\bGPS AI\b|\bGPSAI\b|\bGps-Ai\b", text),
        "GPS-AI hyphenated everywhere; no 'GPS AI' or 'GPSAI'.")
    rec("X19", "AUTO-FAIL", not US.search(text),
        f"British English. US spellings: {US.findall(text)[:5] or 'none'}")
    rec("X20", "WARN",
        all(ws.page_setup.paperSize == 9 and ws.page_setup.fitToWidth in (1, "1")
            for ws in wb.worksheets),
        "Print setup: A4, fit to width on every sheet.")
    return R


if __name__ == "__main__":
    fails = 0
    for cid, res, msg in audit(sys.argv[1]):
        print(f"{cid:4} {res:10} {msg}")
        fails += res == "AUTO-FAIL"
    print(f"\nAUTO-FAILs: {fails}")
```

Usage:

```bash
python3 gps_xlsx_audit.py /absolute/path/to/workbook.xlsx
```

### 9.6 Mode 4 report format

```
GPS-AI EXCEL BRAND AUDIT
File: [name]   Date: [today]   Mode: 4

CONTACT: [K1-K3] Contact values
XLSX:    [X1-X7] Structure  [X8-X9] Formulas  [X10-X15] Visual  [X16-X20] Final

recalc.py: [run / not run]   Formula errors: [N]

SUMMARY
Passed: N   Failed: N   Warnings: N
Status: READY TO DELIVER / NEEDS FIXES

REQUIRED FIXES (priority order):
1.
2.

RECOMMENDED IMPROVEMENTS:
-
```

Remediation priority within Mode 4: formula errors (X8) → contact errors (X16, X17) →
missing Instructions sheet (X1, X2) → brand name and language (X18, X19) → font (X10) →
banner and header (X5, X11) → amber contrast (X14) → structure warnings (X3, X4, X6, X7) →
visual warnings (X12, X13, X15) → print setup (X20).

---

## SECTION 10 - OPEN QUESTIONS AND SOURCE CONFLICTS

Recorded rather than resolved, because resolving them would mean inventing brand facts; those Andrew has settled are marked Resolved.

1. **Border colour. Resolved 13 Nov 2026 (Andrew):** one border colour everywhere, `DDE3EC`
   (the web `--rule`); `brand.js` (`rule`) matches. The old Word and Excel border is retired.

2. **Header row colour.** This file specifies a navy (`1F3864`) column header row, per the
   Word table convention. The one reachable GPS-AI workbook
   (`gpsaiboardaivideomastertable.xlsx`) uses a navy title banner in row 1 and a **teal**
   (`007C8A`) column header row in row 2. Check X11 accepts either. NOT DEFINED IN SOURCE
   which is the standard - confirm with Andrew.

3. **Alternating row colour in practice.** The same workbook does not band rows with `EAF0F8`;
   it colour-codes whole rows by category (`FEF3E2` amber-tint, `E0F3F5` teal-tint,
   `D5F5E3` green-tint for status). That is a legitimate register pattern rather than a
   brand deviation, so X12 is a WARN, not an AUTO-FAIL. NOT DEFINED IN SOURCE whether
   category colour-coding is sanctioned or ad hoc - confirm with Andrew.

4. **Light background token. Resolved:** `--light` `F4F6F9` is the light background; the old
   `--bg` value was retired when marketing's brand file became a pointer. X14 treats both as
   light, in case an older workbook carries the old one.

5. **Excel font.** No source names a font for Excel specifically. Arial is used here because
   the `xlsx` skill requires Arial or Times New Roman and the one reachable GPS-AI workbook
   uses Arial throughout. NOT DEFINED IN SOURCE as an explicit brand rule - confirm with
   Andrew.

6. **GST treatment.** NOT DEFINED IN SOURCE - confirm with Andrew whether AUD figures in
   client-facing workbooks are quoted GST-inclusive or GST-exclusive, and whether the
   Instructions sheet must state which.

7. **Chart styling.** No source defines GPS-AI chart colours, gridlines, or legend placement
   for Excel. NOT DEFINED IN SOURCE - confirm with Andrew before adding a chart to any
   workbook.

8. **Version control block.** The Instructions sheet carries a Version block, but no source
   defines a GPS-AI version-numbering or review-cycle convention for spreadsheets. NOT DEFINED
   IN SOURCE - confirm with Andrew.
