"""Adds click-to-reveal animations: every shape named "Reveal N ..." fades in on click N."""
import re, sys
from lxml import etree
from pptx import Presentation
NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

def effect(ids, spid, first, is_sp):
    a, b, c = next(ids), next(ids), next(ids)
    return ('<p:par><p:cTn id="%d" presetID="10" presetClass="entr" presetSubtype="0" fill="hold"%s nodeType="%s">'
            '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            '<p:set><p:cBhvr><p:cTn id="%d" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            '<p:tgtEl><p:spTgt spid="%d"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            '<p:to><p:strVal val="visible"/></p:to></p:set>'
            '<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="%d" dur="400"/><p:tgtEl><p:spTgt spid="%d"/></p:tgtEl></p:cBhvr></p:animEffect>'
            '</p:childTnLst></p:cTn></p:par>') % (a, ' grpId="0"' if is_sp else "", "clickEffect" if first else "withEffect", b, spid, c, spid)

def timing(steps, sps):
    ids = iter(range(3, 100000)); body = ""
    for grp in steps:
        o, i = next(ids), next(ids)
        body += ('<p:par><p:cTn id="%d" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
                 '<p:par><p:cTn id="%d" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>%s</p:childTnLst></p:cTn></p:par>'
                 '</p:childTnLst></p:cTn></p:par>') % (o, i, "".join(effect(ids, s, k == 0, s in sps) for k, s in enumerate(grp)))
    bld = "".join('<p:bldP spid="%d" grpId="0" animBg="1"/>' % s for g in steps for s in g if s in sps)
    return ('<p:timing xmlns:p="%s"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>%s</p:childTnLst></p:cTn>'
            '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
            '</p:childTnLst></p:cTn></p:par></p:tnLst>%s</p:timing>') % (NS, body, "<p:bldLst>%s</p:bldLst>" % bld if bld else "")

def main(f):
    prs = Presentation(f); n = 0
    for sl in prs.slides:
        g, sps = {}, set()
        for k, sh in enumerate(sl.shapes):  # pptxgenjs can repeat an id, and animations need unique ones
            sh._element.xpath(".//p:cNvPr")[0].set("id", str(k + 2))
            m = re.match(r"Reveal (\d+)", sh.name)
            if m:
                g.setdefault(int(m.group(1)), []).append(sh.shape_id)
                if sh._element.tag.endswith("}sp"): sps.add(sh.shape_id)
        if g:
            root = sl._element
            for t in root.findall("{%s}timing" % NS): root.remove(t)
            t = etree.fromstring(timing([g[k] for k in sorted(g)], sps))
            ext = root.find("{%s}extLst" % NS)
            root.append(t) if ext is None else ext.addprevious(t)
            n += 1
    prs.save(f); print(len(prs.slides), "slides,", n, "with click-to-reveal")
main(sys.argv[1])
