"""Validate a Board AI Video Series companion tool (.docx).

Usage: python3 validate_tool.py PATH/TO/TOOL.docx [PATH/TO/gps-ai-contact-and-cta-standards/SKILL.md]

Runs the ten checks in gps-ai-boardai-tool-creator Section 7. The email and website
are read from gps-ai-contact-and-cta-standards (found automatically, or passed as the
second argument). Exits 0 only when all ten pass.
"""
import glob, os, re, sys, zipfile


def find_contact_skill(arg=None):
    rel = os.path.join('gps-ai-contact-and-cta-standards', 'SKILL.md')
    home = os.path.expanduser('~')
    candidates = [arg, os.environ.get('GPSAI_CONTACT_SKILL')]
    candidates += glob.glob(os.path.join(home, '.claude/skills/synced/*', rel))
    candidates += [os.path.join(home, '.claude/skills', rel)]
    candidates += glob.glob(os.path.join('/mnt/skills/*', rel))
    for c in candidates:
        if c and os.path.exists(c):
            return c
    sys.exit('gps-ai-contact-and-cta-standards SKILL.md not found: pass its path as the second argument')


def contact_values(path):
    md = open(path, encoding='utf-8').read()

    def cell(label):
        m = re.search(r'^\|\s*' + re.escape(label) + r'\s*\|\s*([^|]+?)\s*\|', md, re.M)
        if not m:
            sys.exit(f'Contact skill has no "{label}" row in Section 1')
        t = re.search(r'`([^`]+)`', m.group(1))
        return t.group(1) if t else m.group(1)

    return cell('Email'), cell('Website')


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    f = sys.argv[1]
    email, website = contact_values(find_contact_skill(sys.argv[2] if len(sys.argv) > 2 else None))
    with zipfile.ZipFile(f) as z:
        names = z.namelist()
        doc = z.read('word/document.xml').decode('utf-8')
        hdr = z.read('word/header1.xml').decode('utf-8') if 'word/header1.xml' in names else ''
        ftr = z.read('word/footer1.xml').decode('utf-8') if 'word/footer1.xml' in names else ''
    allx = doc + hdr + ftr
    checks = {
        'File opens (valid ZIP)':              os.path.getsize(f) > 5000,
        'Navy header (1F3864)':                '1F3864' in hdr,
        'Amber tool name (F5A623) in header':  'F5A623' in hdr,
        'Footer email correct':                email in ftr,
        'Footer website correct':              website in ftr,
        'Teal section labels (007C8A)':        '007C8A' in doc,
        'Teal board meeting band':             'Table at Your Next Board Meeting' in doc,
        'WHEN/WHO/WHAT NEXT present':          all(x in doc for x in ['WHEN:', 'WHO:', 'WHAT NEXT:']),
        'No em or en dashes':                  '\u2014' not in allx and '\u2013' not in allx,
        'No bare mailto links':                'mailto:' not in allx,
    }
    all_pass = True
    for k, v in checks.items():
        print(f"{'PASS' if v else 'FAIL'}  {k}")
        all_pass = all_pass and v
    print('\nResult:', 'ALL PASS' if all_pass else 'FIX FAILURES BEFORE DELIVERING')
    sys.exit(0 if all_pass else 1)


if __name__ == '__main__':
    main()
