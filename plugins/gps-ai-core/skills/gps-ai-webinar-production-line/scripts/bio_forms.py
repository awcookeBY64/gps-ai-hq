#!/usr/bin/env python3
"""
bio_forms.py - GPS-AI Webinar Production Line

Reads Andrew's bio forms at build time from the master copy in
gps-ai-contact-and-cta-standards (Section 2), through
gps-ai-document-style-system scripts/bio.js, which finds and checks each form.
The Word and workbook builders and the deck check (qa_pptx.py, D1) use this, so no script keeps its own copy and
none can print an old bio. (The deck builder, build_pptx.js, uses bio.js
directly.) Same pattern as mailchimp-journey-builder scripts/fill_signoff.py.

If the forms cannot be read from the contact skill (Node or either skill
missing, or bio.js falls back to its spare copies), the build stops before
anything is written. Fix the cause; never paste a bio in from memory.

    from bio_forms import forms
    f = forms()   # {'summary_heading', 'summary', 'summary_keynote',
                  #  'summary_contact', 'short', 'presentation_credentials'}

    python3 scripts/bio_forms.py    # show what a build would use

Set GPSAI_SKILLS_ROOT to look for the two skills in another folder first.
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

CONTACT = 'gps-ai-contact-and-cta-standards'
STYLE = 'gps-ai-document-style-system'
SUMMARY_HEADING = 'About Andrew Cooke'


class BioError(Exception):
    pass


def skill_roots():
    """The folders bio.js searches, plus GPSAI_SKILLS_ROOT first."""
    roots = []
    extra = os.environ.get('GPSAI_SKILLS_ROOT')
    if extra:
        roots.append(Path(extra))
    p = Path(__file__).resolve().parents
    roots.append(p[min(2, len(p) - 1)])  # this skill's skills folder
    synced = Path.home() / '.claude' / 'skills' / 'synced'
    if synced.is_dir():
        roots.extend(sorted(p for p in synced.iterdir() if p.is_dir()))
    roots.append(Path('/mnt/skills/user'))
    roots.append(Path.home() / '.claude' / 'skills')
    return roots


def find_bio_js():
    # Take bio.js from a folder that also holds the contact skill: bio.js reads
    # the contact skill that sits beside it first.
    for r in skill_roots():
        bio = r / STYLE / 'scripts' / 'bio.js'
        if bio.is_file() and (r / CONTACT / 'SKILL.md').is_file():
            return bio
    raise BioError(STYLE + '/scripts/bio.js and ' + CONTACT + ' not found together in one skills folder')


_cache = None


def forms():
    """The forms the Word builders and qa_pptx.py need, read fresh (once per run)."""
    global _cache
    if _cache is not None:
        return _cache
    node = shutil.which('node')
    if not node:
        raise BioError('Node is not installed, so bio.js cannot run')
    bio = find_bio_js()
    js = ('const b = require(' + json.dumps(str(bio)) + ');'
          'process.stdout.write(JSON.stringify({source: b.source,'
          ' summary: b.paragraphs("summary"), short: b.oneLine("short"),'
          ' presentation: b.form("presentation")}));')
    r = subprocess.run([node, '-e', js], capture_output=True, text=True)
    if r.returncode != 0:
        raise BioError('bio.js failed: ' + r.stderr.strip())
    data = json.loads(r.stdout)
    if data.get('source') != 'contact skill':
        raise BioError('bio.js could not read the contact skill and fell back to its spare copies')
    if r.stderr.strip():
        # bio.js read the master but its own spare copies differ: harmless here.
        print(r.stderr.strip(), file=sys.stderr)
    s = data['summary']
    # The Summary form is four paragraphs: heading, bio, keynote list, contact line.
    if (len(s) != 4 or s[0] != SUMMARY_HEADING or not s[2].startswith('Keynote speaker:')
            or 'andrew.cooke@business-gps.com.au' not in s[3]):
        raise BioError('the Summary form in ' + CONTACT + ' is not in its expected four parts')
    # Same split as build_pptx.js. A reshaped Presentation form only affects the
    # deck check (empty list), never the Word builds.
    blocks = [[ln.strip() for ln in b.split('\n') if ln.strip()]
              for b in re.split(r'\n\s*\n', data['presentation']) if b.strip()]
    pres_ok = len(blocks) == 3 and blocks[2][0].startswith('Keynote speaker:')
    _cache = {
        'summary_heading': s[0],
        'summary': s[1],
        'summary_keynote': s[2],
        'summary_contact': s[3],
        'short': data['short'],
        'presentation_credentials': blocks[1] if pres_ok else [],
    }
    return _cache


def forms_or_stop():
    """forms(), or stop the build with a plain message (nothing is written)."""
    try:
        return forms()
    except BioError as e:
        sys.exit('STOPPED, nothing built: could not read Andrew\'s bio from ' + CONTACT
                 + ': ' + str(e) + '. Fix that and build again; never paste a bio in from memory.')


if __name__ == '__main__':
    for k, v in forms_or_stop().items():
        print(k + ': ' + (' / '.join(v) if isinstance(v, list) else v))
