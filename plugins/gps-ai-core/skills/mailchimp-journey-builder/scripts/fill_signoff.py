#!/usr/bin/env python3
"""
fill_signoff.py - Mailchimp Journey Builder skill

Fills Andrew's email sign-off into a draft, read at the moment of use from
gps-ai-contact-and-cta-standards (the only home of his contact details and
bio forms), so a draft is finished and can never carry an old copy.

The sign-off (Reference 06, Section 4):
    Andrew Cooke · <short title>
    <Short form, whole, on one line>
    <email> · <website>

Where it comes from:
    - short title, email, website: the contact skill's SKILL.md Section 1
    - Short form: gps-ai-document-style-system scripts/bio.js, which reads
      the contact skill's Section 2 and checks the form (needs Node)

If any value cannot be read from the contact skill (skill or Node missing,
or bio.js falls back to its spare copies), the script stops and fills
nothing. Copy the sign-off by hand from the contact skill instead; never
from memory or an older email.

Usage:
    python3 scripts/fill_signoff.py --print
        Show the current sign-off (plain lines).
    python3 scripts/fill_signoff.py DRAFT.md [-o OUT.md]
        Replace every {{ANDREW_SIGNOFF}} line in DRAFT.md with the sign-off
        as italic Markdown lines (the template's style). Writes OUT.md, or
        the draft itself when -o is left out. Never run it on the template
        in assets/: copy the template to a draft first.
    --skills-root DIR
        Look for the two skills in DIR first (used by the tests).

Exit codes: 0 done; 1 a value could not be read (nothing filled);
2 usage error, or the draft has no {{ANDREW_SIGNOFF}} marker.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

TOKEN = '{{ANDREW_SIGNOFF}}'
CONTACT = 'gps-ai-contact-and-cta-standards'
STYLE = 'gps-ai-document-style-system'


def skill_roots(extra=None):
    """Folders that may hold the skills, in the same order bio.js uses."""
    roots = []
    if extra:
        roots.append(Path(extra))
    roots.append(Path(__file__).resolve().parents[2])  # this skill's skills folder
    synced = Path.home() / '.claude' / 'skills' / 'synced'
    if synced.is_dir():
        roots.extend(sorted(p for p in synced.iterdir() if p.is_dir()))
    roots.append(Path('/mnt/skills/user'))
    roots.append(Path.home() / '.claude' / 'skills')
    return roots


def find(roots, *parts):
    for r in roots:
        p = r.joinpath(*parts)
        if p.is_file():
            return p
    return None


# A marker on a line of its own is filled. A mention inside backticks (as in
# the template's notes) is left alone. Any other marker is an error.
OWN_LINE = re.compile(r'^[ \t]*' + re.escape(TOKEN) + r'[ \t]*$', re.M)


def stray_markers(text):
    rest = OWN_LINE.sub('', text)
    rest = re.sub(r'`[^`\n]*`', '', rest)
    return TOKEN in rest


def is_template(path):
    p = Path(path).resolve()
    return p.name == 'email-copy-template.md' and p.parent.name == 'assets'


class ReadError(Exception):
    pass


def read_section1(skill_md):
    """Short title, email and website from the contact skill's Section 1 table."""
    text = skill_md.read_text(encoding='utf-8').replace('\r\n', '\n')
    a = text.find('\n## Section 1')
    z = text.find('\n## Section 2', a + 1)
    if a < 0 or z < 0:
        raise ReadError('Section 1 not found in ' + str(skill_md))
    sec = text[a:z]

    def cell(label):
        m = re.search(r'^\|\s*' + re.escape(label) + r'\s*\|\s*(.+?)\s*\|\s*$', sec, re.M)
        if not m:
            raise ReadError('row "' + label + '" not found in Section 1')
        return m.group(1)

    def code(label):
        m = re.match(r'`([^`]+)`', cell(label))
        if not m:
            raise ReadError('row "' + label + '" has no `value` in Section 1')
        return m.group(1)

    title = cell('Title, short')
    email = code('Email')
    website = code('Website')
    if '@' not in email or '.' not in website or 'GPS-AI' not in title:
        raise ReadError('Section 1 values do not look right')
    return title, email, website


def read_short_form(bio_js):
    """The Short form on one line, through bio.js (which checks the form)."""
    node = shutil.which('node')
    if not node:
        raise ReadError('Node is not installed, so bio.js cannot run')
    js = ('const b = require(' + json.dumps(str(bio_js)) + ');'
          'process.stdout.write(JSON.stringify({source: b.source, text: b.oneLine("short")}));')
    r = subprocess.run([node, '-e', js], capture_output=True, text=True)
    if r.returncode != 0:
        raise ReadError('bio.js failed: ' + r.stderr.strip())
    data = json.loads(r.stdout)
    if data.get('source') != 'contact skill':
        raise ReadError('bio.js could not read the contact skill and fell back to its spare copies'
                        + (' (' + r.stderr.strip() + ')' if r.stderr.strip() else ''))
    if r.stderr.strip():
        # bio.js read the master but warns that its own spare copies differ: harmless here.
        print(r.stderr.strip(), file=sys.stderr)
    return data['text']


def signoff_lines(roots):
    # Take both skills from the same folder. bio.js reads the contact skill that
    # sits beside it, so Section 1 and the Short form then come from one file.
    for r in roots:
        contact = r / CONTACT / 'SKILL.md'
        bio = r / STYLE / 'scripts' / 'bio.js'
        if contact.is_file() and bio.is_file():
            break
    else:
        raise ReadError(CONTACT + ' and ' + STYLE + '/scripts/bio.js not found together in one skills folder')
    title, email, website = read_section1(contact)
    short = read_short_form(bio)
    return ['Andrew Cooke · ' + title, short, email + ' · ' + website]


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Fill Andrew's email sign-off into a draft, read from the contact skill.")
    ap.add_argument('draft', nargs='?', help='draft Markdown file holding {{ANDREW_SIGNOFF}}')
    ap.add_argument('-o', '--output', help='where to write the filled draft (default: the draft itself)')
    ap.add_argument('--print', action='store_true', dest='show', help='show the current sign-off and stop')
    ap.add_argument('--skills-root', help='look for the skills here first')
    args = ap.parse_args(argv)

    if not args.show and not args.draft:
        ap.print_usage(sys.stderr)
        print('Give a draft file, or --print.', file=sys.stderr)
        return 2

    draft_text = None
    if args.draft:
        dp = Path(args.draft)
        if not dp.is_file():
            print('Draft not found: ' + args.draft, file=sys.stderr)
            return 2
        for target in (dp, Path(args.output) if args.output else dp):
            if is_template(target):
                print('That is the template itself. Copy it to a draft first, and write to the draft.',
                      file=sys.stderr)
                return 2
        draft_text = dp.read_text(encoding='utf-8')
        if stray_markers(draft_text):
            print('A ' + TOKEN + ' marker shares its line with other text; put it on a line of its own.',
                  file=sys.stderr)
            return 2
        if not OWN_LINE.search(draft_text):
            print('No ' + TOKEN + ' marker on a line of its own in ' + args.draft + '; nothing to fill.',
                  file=sys.stderr)
            return 2

    try:
        lines = signoff_lines(skill_roots(args.skills_root))
    except ReadError as e:
        print('STOPPED, nothing filled: ' + str(e) + '. Copy the sign-off by hand from '
              + CONTACT + ' (Section 1 and the Short form in Section 2).', file=sys.stderr)
        return 1

    if args.show:
        print('\n'.join(lines))
        if not args.draft:
            return 0

    block = '\n'.join('*' + l + '*' for l in lines)
    count = len(OWN_LINE.findall(draft_text))
    filled = OWN_LINE.sub(lambda m: block, draft_text)
    out = Path(args.output) if args.output else Path(args.draft)
    out.write_text(filled, encoding='utf-8')
    print('Sign-off filled in ' + str(out) + ' (' + str(count) + ' place(s)).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
