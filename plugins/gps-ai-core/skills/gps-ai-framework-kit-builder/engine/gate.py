"""PowerPoint-safe gate (brand QA Mode 3C checks S1 to S7) for a built deck.
Usage: python gate.py <deck.pptx>   Exit code 0 when no problems are found."""
import re, glob, os, sys, tempfile, zipfile
deck = os.path.abspath(sys.argv[1]); work = tempfile.mkdtemp(); zipfile.ZipFile(deck).extractall(work); os.chdir(work)
probs = []
ct = open('[Content_Types].xml').read()
for f in glob.glob('ppt/slides/slide*.xml'):
    x = open(f).read(); n = f.split('/')[-1]
    ids = re.findall(r'<p:cNvPr id="(\d+)"', x)
    if len(ids) != len(set(ids)): probs.append(n + ' S1 duplicate shape ids')
    if any(int(v) < 0 for v in re.findall(r'(?:cx|cy|x|y)="(-?\d+)"', x)): probs.append(n + ' S2 negative size/position')
    sp = set(re.findall(r'<p:sp>\s*<p:nvSpPr>\s*<p:cNvPr id="(\d+)"', x))
    for t in set(re.findall(r'spTgt spid="(\d+)"', x)):
        if t not in ids: probs.append(n + ' S3 animation targets missing shape ' + t)
    for t in re.findall(r'bldP spid="(\d+)"', x):
        if t not in sp: probs.append(n + ' S3 build entry on non-shape ' + t)
    ctn = re.findall(r'<p:cTn id="(\d+)"', x)
    if len(ctn) != len(set(ctn)): probs.append(n + ' S4 duplicate timing ids')
    r = open('ppt/slides/_rels/' + n + '.rels').read()
    for tgt in re.findall(r'Target="([^"]+)"', r):
        if not os.path.exists(os.path.normpath(os.path.join('ppt/slides', tgt))): probs.append(n + ' S5 missing part ' + tgt)
for f in glob.glob('ppt/slideLayouts/*.xml') + glob.glob('ppt/slideMasters/*.xml') + glob.glob('ppt/notesSlides/*.xml'):
    ids = re.findall(r'<p:cNvPr id="(\d+)"', open(f).read())
    if len(ids) != len(set(ids)): probs.append(f + ' S1 duplicate ids')
for m in glob.glob('ppt/media/*'):
    if 'Extension="%s"' % m.rsplit('.', 1)[1] not in ct: probs.append('S6 no content type for ' + m)
if glob.glob('**/*vba*', recursive=True): probs.append('S7 macros present')
if any('TargetMode="External"' in open(p, errors='ignore').read() for p in glob.glob('**/*.rels', recursive=True)): probs.append('S7 external links present')
print('problems:', probs or 'none')

sys.exit(1 if probs else 0)
