"""Add click-by-click animation to a built deck. Usage: python animate_slides.py <in.pptx> <out.pptx>
Groups shapes by their bN_ name prefix (one click per group, in number order). Names containing _c_ wipe in; the rest fade."""
import re, sys, zipfile, collections
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src); zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
pat = re.compile(r'<p:(sp|pic|cxnSp)>\s*<p:nv(?:Sp|Pic|CxnSp)Pr>\s*<p:cNvPr id="(\d+)" name="(b(\d+)_[^"]*)"')
for item in zin.infolist():
    data = zin.read(item.filename)
    if re.match(r'ppt/slides/slide\d+\.xml$', item.filename):
        xml = data.decode('utf8')
        groups = collections.OrderedDict(); kinds = {}; names = {}
        for k, sid, name, n in pat.findall(xml):
            groups.setdefault(int(n), []).append(sid); kinds[sid] = k; names[sid] = name
        c = [2]
        def nid():
            c[0] += 1; return c[0]
        clicks = []
        for n in sorted(groups):
            effs = []
            for j, sid in enumerate(groups[n]):
                node = 'clickEffect' if j == 0 else 'withEffect'
                wipe = '_c_' in names[sid]
                pid, sub, filt, dur = ('22', '8', 'wipe(left)', '1200') if wipe else ('10', '0', 'fade', '500')
                effs.append(f'<p:par><p:cTn id="{nid()}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold" grpId="0" nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set><p:animEffect transition="in" filter="{filt}"><p:cBhvr><p:cTn id="{nid()}" dur="{dur}"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>')
            a, b = nid(), nid()
            clicks.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>' + ''.join(effs) + '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
        bld = ''.join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for n in groups for s in groups[n] if kinds[s] == 'sp')
        timing = ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>' + ''.join(clicks) + '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>' + (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>')
        xml = re.sub(r'<p:timing>.*?</p:timing>', '', xml, flags=re.S)
        xml = xml.replace('</p:clrMapOvr>', '</p:clrMapOvr>' + timing, 1) if '</p:clrMapOvr>' in xml else xml.replace('</p:cSld>', '</p:cSld>' + timing, 1)
        print(item.filename, {n: [names[s] for s in groups[n]] for n in groups})
        data = xml.encode('utf8')
    zout.writestr(item, data)
zout.close()
