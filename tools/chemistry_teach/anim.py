"""Builds the <p:timing> XML: a main click sequence, plus reveals that play when a shape is clicked."""
from lxml import etree
NS = 'http://schemas.openxmlformats.org/presentationml/2006/main'
COND0 = '<p:stCondLst><p:cond delay="0"/></p:stCondLst>'

def tgt(i): return f'<p:tgtEl><p:spTgt spid="{i}"/></p:tgtEl>'

def effect(ids, sp, eff, first, grp):
    """eff is 'fade', or ('move', dx, dy) as fractions of the slide."""
    node = 'clickEffect' if first else 'withEffect'
    g = f' grpId="{grp}"' if grp is not None else ''
    a, b, c = next(ids), next(ids), next(ids)
    if eff == 'fade':
        return (f'<p:par><p:cTn id="{a}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold"{g} nodeType="{node}">{COND0}<p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold">{COND0}</p:cTn>{tgt(sp)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
                f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{c}" dur="400"/>{tgt(sp)}</p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>')
    _, dx, dy = eff
    return (f'<p:par><p:cTn id="{a}" presetID="0" presetClass="path" presetSubtype="0" accel="50000" decel="50000" fill="hold"{g} nodeType="{node}">{COND0}<p:childTnLst>'
            f'<p:animMotion origin="layout" path="M 0 0 L {dx:.5f} {dy:.5f}" pathEditMode="relative" ptsTypes="AA"><p:cBhvr><p:cTn id="{b}" dur="700" fill="hold"/>{tgt(sp)}'
            f'<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr></p:animMotion></p:childTnLst></p:cTn></p:par>')

def step(ids, items, text, grp, delay):
    a, b = next(ids), next(ids)
    body = ''.join(effect(ids, i, eff, k == 0, grp if i in text else None) for k, (i, eff) in enumerate(items))
    return (f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold">{COND0}'
            f'<p:childTnLst>{body}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')

def add_timing(slide, main, trig):
    """main: [[(shape, eff), ...], ...]. trig: [(trigger shape, [(shape, eff), ...]), ...]."""
    if not main and not trig: return
    text = {s.shape_id for st in main + [t[1] for t in trig] for s, _ in st if s._element.tag.endswith('}sp')}
    ids = iter(range(2, 10 ** 6)); body = ''; bld = set()
    conv = lambda st: [(s.shape_id, e) for s, e in st]
    if main:
        i = next(ids); inner = ''.join(step(ids, conv(st), text, 0, 'indefinite') for st in main)
        body += (f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{i}" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{inner}</p:childTnLst></p:cTn>'
                 '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
                 '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
        bld |= {(s.shape_id, 0) for st in main for s, _ in st if s.shape_id in text}
    for t, st in trig:
        i = next(ids); on = f'<p:cond evt="onClick" delay="0">{tgt(t.shape_id)}</p:cond>'
        body += (f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{i}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq"><p:stCondLst>{on}</p:stCondLst>'
                 f'<p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync><p:childTnLst>{step(ids, conv(st), text, 1, "0")}</p:childTnLst></p:cTn><p:nextCondLst>{on}</p:nextCondLst></p:seq>')
        bld |= {(s.shape_id, 1) for s, _ in st if s.shape_id in text}
    b = ''.join(f'<p:bldP spid="{i}" grpId="{g}" animBg="1"/>' for i, g in sorted(bld))
    x = (f'<p:timing xmlns:p="{NS}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par></p:tnLst>'
         + (f'<p:bldLst>{b}</p:bldLst>' if b else '') + '</p:timing>')
    root = slide._element; ext = root.find(f'{{{NS}}}extLst'); t = etree.fromstring(x)
    root.append(t) if ext is None else ext.addprevious(t)
