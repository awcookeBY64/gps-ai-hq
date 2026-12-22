"""
onet_data.py v1.1 (Jul 2026) - shared O*NET loader, used by onet_refresh_check.py.

For the AI Workforce Planner, point it at a folder of official O*NET Excel
release files (e.g. db_31_0_excel/); FILE_MAP maps the official file names to
logical dataset names, so never rename the files. The .xlsb and consolidated
.xlsx branches are left from the retired AI Role Analyst and are not used.

Install once per session:  pip install openpyxl -q
"""
import os, glob

FILE_MAP = {
    'Occupation Data.xlsx': 'Occupation_Data',
    'Task Statements.xlsx': 'Task_Statements',
    'Task Ratings.xlsx': 'Task_Ratings',
    'Job Zones.xlsx': 'Job_Zones',
    'Job Titles.xlsx': 'Alternate_Titles',
    'Alternate Titles.xlsx': 'Alternate_Titles',
    'Software Skills.xlsx': 'Technology_Skills',
    'Technology Skills.xlsx': 'Technology_Skills',
    'Emerging Tasks.xlsx': 'Emerging_Tasks',
    'Related Occupations.xlsx': 'Related_Occupations',
    'Essential Skills.xlsx': 'Essential_Skills',
    'Transferable Skills.xlsx': 'Transferable_Skills',
    'Work Activities.xlsx': 'Work_Activities',
    'Work Context.xlsx': 'Work_Context',
    'Knowledge.xlsx': 'Knowledge',
    'Tasks to DWAs.xlsx': 'Tasks_to_DWAs',
    'Job Zone Reference.xlsx': 'Job_Zone_Reference',
    'Task Categories.xlsx': 'Task_Categories',
    'Scales Reference.xlsx': 'Scales_Reference',
    'Level Scale Anchors.xlsx': 'Level_Scale_Anchors',
    'GWAs to IWAs to DWAs.xlsx': 'DWA_Reference',
    'GWAs to IWAs.xlsx': 'IWA_Reference',
    'Work Context Categories.xlsx': 'Work_Context_Categories',
    'Education.xlsx': 'Education',
    'Training and Experience.xlsx': 'Training_and_Experience',
    'Sample of Reported Titles.xlsx': 'Sample_of_Reported_Titles',
    'Content Model Reference.xlsx': 'Content_Model_Reference',
}

def default_source(hints=('.', '/mnt/project')):
    """Resolve the active data source: official files in a known folder,
    else the legacy .xlsb if present. v1.1 default order prefers official files."""
    for d in hints:
        if os.path.exists(os.path.join(d, 'Task Ratings.xlsx')):
            return d
    for d in hints:
        for f in glob.glob(os.path.join(d, '*.xlsb')):
            return f
    raise FileNotFoundError('No O*NET data source found in ' + ', '.join(hints))

def _xlsx_rows(path, sheet=None):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True)
    ws = wb[sheet] if sheet else wb.active
    it = ws.iter_rows(values_only=True)
    hdr = next(it)
    for r in it:
        yield dict(zip(hdr, r))
    wb.close()

def rows(source, logical_name):
    """Yield dict rows for a logical dataset name."""
    if os.path.isdir(source):
        fname = next((f for f, s in FILE_MAP.items()
                      if s == logical_name and os.path.exists(os.path.join(source, f))), None)
        if fname is None:
            raise FileNotFoundError(f'No file for {logical_name} in {source}')
        yield from _xlsx_rows(os.path.join(source, fname))
    elif source.lower().endswith('.xlsb'):
        from pyxlsb import open_workbook
        with open_workbook(source) as wb:
            with wb.get_sheet(logical_name) as sh:
                it = sh.rows()
                hdr = [c.v for c in next(it)]
                for r in it:
                    yield dict(zip(hdr, [c.v for c in r]))
    else:  # consolidated .xlsx (+ optional sibling Context workbook)
        import openpyxl
        wb = openpyxl.load_workbook(source, read_only=True)
        names = wb.sheetnames; wb.close()
        if logical_name in names:
            yield from _xlsx_rows(source, logical_name)
            return
        for sib in glob.glob(os.path.join(os.path.dirname(source) or '.', 'ONET_*_Context.xlsx')):
            wb = openpyxl.load_workbook(sib, read_only=True)
            names = wb.sheetnames; wb.close()
            if logical_name in names:
                yield from _xlsx_rows(sib, logical_name)
                return
        raise FileNotFoundError(f'Sheet {logical_name} not in {source} or sibling Context workbook')

def title_column(source):
    """Return the lay-title column name by inspecting the actual header."""
    for r in rows(source, 'Alternate_Titles'):
        return 'Job Title' if 'Job Title' in r else 'Alternate Title'
    return 'Alternate Title'
