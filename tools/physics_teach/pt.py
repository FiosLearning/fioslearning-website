"""FIOS Learning – LC Physics teaching resources builder.

For each chapter file (chNN.py, which defines CH) this builds:
  physics/teach/NN/chNN-teaching-slides.pptx   one editable deck for the whole chapter, split into lessons
  physics/teach/NN/chNN-lesson-L.docx / .pdf   one 60-minute lesson plan per lesson (Word to edit, PDF to print)

Usage:  python3 tools/physics_teach/pt.py 14        (or several numbers, or "all")
Needs python-pptx, python-docx, Pillow, matplotlib and LibreOffice (for the PDFs).
"""
import importlib, json, os, re, subprocess, sys, shutil, tempfile
from PIL import ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import docx
from docx.shared import Pt as DPt, Cm, RGBColor as DRGB
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IMG = os.path.join(HERE, "img")
sys.path.insert(0, HERE)

C = dict(bg="#FBF8EF", navy="#10284A", blue="#1D4E89", gold="#E0A800", gold2="#FFD166", ink="#14263F", mute="#5A6B80",
         card="#FFFFFF", line="#E3DFD2", green="#2E7D4F", red="#B3261E", soft="#EEF3FA", goldsoft="#FFF6DA")
FONT = "Calibri"
# DejaVu Sans is wider than Calibri, so text that fits when measured with it will fit in PowerPoint
MEAS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MEASB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_fc = {}

def rgb(h): h = h.lstrip("#"); return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

def font(size, bold=False):
    k = (size, bold)
    if k not in _fc: _fc[k] = ImageFont.truetype(MEASB if bold else MEAS, int(size * 10))
    return _fc[k]

def lines_needed(text, size, width_in, bold=False):
    """how many lines a paragraph needs at this point size in a box this wide (inches)"""
    f = font(size, bold); maxw = width_in * 72 * 10 * 0.97
    n = 0
    for para in str(text).split("\n"):
        words = para.split(" "); cur = ""; n += 1
        for w in words:
            t = (cur + " " + w).strip()
            if f.getlength(t) <= maxw: cur = t
            else:
                n += 1; cur = w
    return n

_cf = {}
def lines_c(text, size, width_in):
    """line count measured with Carlito (same widths as Calibri), with a 8% safety margin"""
    if size not in _cf: _cf[size] = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf", int(size * 10))
    f = _cf[size]; maxw = width_in * 72 * 10 * 0.92; n = 0
    for para in str(text).split("\n"):
        cur = ""; n += 1
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if f.getlength(t) <= maxw: cur = t
            else: n += 1; cur = w
    return n

def fits(paras, size, w_in, h_in, bold=False, gap=0.35):
    tot = sum(lines_needed(p, size, w_in, bold) for p in paras) * size * 1.2 / 72 + max(0, len(paras) - 1) * size * gap / 72
    return tot <= h_in

def best(paras, w_in, h_in, start=28, low=14, bold=False, gap=0.35):
    s = start
    while s > low and not fits(paras, s, w_in, h_in, bold, gap): s -= 1
    if not fits(paras, s, w_in, h_in, bold, gap):
        raise ValueError("Text does not fit (%.1f x %.1f in): %r" % (w_in, h_in, paras[:2]))
    return s


def nb(t):
    """keep numbers in one piece: 375 000 J, 9.8 m s⁻², 3.0 × 10⁸ never break across lines"""
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", "\u00a0", t)
    t = re.sub(r"(?<=[\d⁰¹²³⁴⁵⁶⁷⁸⁹]) (?=(?:×|kg|g|m|s|J|W|N|Pa|Hz|V|A|Ω|C|K|°|%|km|cm|mm|kW|MW|MJ|kJ|eV|MeV|nm|μ|T|mol)\b)", "\u00a0", t)
    t = re.sub(r"× (?=\d)", "×\u00a0", t)
    return t


class Deck:
    def __init__(s, ch):
        s.ch = ch; s.p = Presentation(); s.p.slide_width = Inches(13.333); s.p.slide_height = Inches(7.5)
        s.n = 0; s.log = []

    # primitives
    def rect(s, sl, x, y, w, h, col, line=None, shape=MSO_SHAPE.RECTANGLE, adj=None, lw=1.25):
        sh = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if col: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(col)
        else: sh.fill.background()
        if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        else: sh.line.fill.background()
        sh.shadow.inherit = False
        if adj is not None: sh.adjustments[0] = adj
        return sh

    def text(s, sl, x, y, w, h, paras, size, col=None, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, bullets=False, gap=0.35, runs=None):
        tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
        tf.vertical_anchor = anchor
        for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, Inches(0.04))
        paras = paras if isinstance(paras, list) else [paras]
        for i, t in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
            p.space_after = Pt(size * gap)
            segs = t if isinstance(t, tuple) else ((("• " if bullets else "") + t, bold, col or C["ink"]),)
            for seg in segs:
                r = p.add_run(); r.text = seg[0]; r.font.size = Pt(size); r.font.bold = seg[1]; r.font.color.rgb = rgb(seg[2]); r.font.name = FONT
        return tb

    def fitted(s, sl, x, y, w, h, paras, start=28, low=16, bullets=False, col=None, bold=False, gap=0.35, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
        plain = [("• " if bullets else "") + (p if isinstance(p, str) else "".join(z[0] for z in p)) for p in paras]
        size = best(plain, w - 0.1, h - 0.06, start, low, bold, gap)
        s.text(sl, x, y, w, h, paras, size, col, bold, align, anchor, bullets, gap)
        return size

    def new(s, title, kicker=None, notes=None, dark=False):
        sl = s.p.slides.add_slide(s.p.slide_layouts[6]); s.n += 1
        s.rect(sl, 0, 0, 13.333, 7.5, C["navy"] if dark else C["bg"])
        if not dark:
            s.rect(sl, 0, 0, 13.333, 0.16, C["blue"])
            if kicker: s.text(sl, 0.6, 0.38, 9, 0.4, kicker.upper(), 13, C["blue"], True)
            tsz = best([title], 12.1, 0.95, 36, 24, True)
            s.text(sl, 0.6, 0.7, 12.1, 0.95, title, tsz, C["navy"], True, anchor=MSO_ANCHOR.MIDDLE)
            s.rect(sl, 0.6, 1.68, 1.3, 0.07, C["gold"])
            s.text(sl, 0.6, 7.02, 8, 0.32, "FIOS Learning · LC Physics · Chapter %d: %s" % (s.ch["n"], s.ch["title"]), 11, C["mute"])
            s.text(sl, 11.7, 7.02, 1.0, 0.32, str(s.n), 11, C["mute"], align=PP_ALIGN.RIGHT)
        if notes: sl.notes_slide.notes_text_frame.text = notes
        return sl

    def picture(s, sl, path, x, y, w, h):
        from PIL import Image
        iw, ih = Image.open(path).size; sc = min(w / iw, h / ih)
        pw, ph = iw * sc, ih * sc
        sl.shapes.add_picture(path, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))

    # ---------- slide types ----------
    def title_slide(s):
        ch = s.ch; sl = s.new("", dark=True)
        s.rect(sl, 0, 0, 13.333, 0.16, C["gold"])
        s.text(sl, 0.8, 1.4, 11, 0.5, "LEAVING CERTIFICATE PHYSICS · CHAPTER %d" % ch["n"], 18, C["gold2"], True)
        tsz = best([ch["title"]], 11.6, 2.0, 54, 36, True)
        s.text(sl, 0.8, 2.0, 11.6, 2.0, ch["title"], tsz, "#FFFFFF", True, anchor=MSO_ANCHOR.MIDDLE)
        s.text(sl, 0.8, 4.2, 11.6, 0.9, "Teaching slides for %d lessons of about 60 minutes" % len(ch["lessons"]), 22, "#DCE6F2")
        s.text(sl, 0.8, 6.4, 11.6, 0.5, "FIOS Learning · Grow what you know · Free to use and adapt in your classroom", 14, "#B9C7D8")
        sl.notes_slide.notes_text_frame.text = ("This deck covers the whole chapter, split into lessons. Each lesson starts with a divider slide. "
            "Every slide has teacher notes like these. Matching 60-minute lesson plans (Word and PDF) are on the chapter page.")

    def overview(s):
        ch = s.ch; sl = s.new("In this chapter", "Chapter overview", notes="Use this slide to show students where the chapter is going.")
        n = len(ch["lessons"]); gap = 0.14; h = min(1.12, (4.6 - gap * (n - 1)) / n); y = 2.05
        for i, L in enumerate(ch["lessons"]):
            s.rect(sl, 0.6, y, 7.6, h, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.12)
            s.rect(sl, 0.78, y + h / 2 - 0.25, 0.5, 0.5, C["blue"], shape=MSO_SHAPE.OVAL)
            s.text(sl, 0.78, y + h / 2 - 0.25, 0.5, 0.5, str(i + 1), 18, "#FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
            labs = [b["t"].split(":")[0] for b in L["blocks"] if b["k"] == "lab"]
            sub = ", ".join(labs) if labs else L["intentions"][0]
            if h >= 0.85:
                sz = best([L["title"]], 6.5, h * 0.55, 22, 14, True)
                s.text(sl, 1.45, y + 0.06, 6.6, h * 0.55, L["title"], sz, C["ink"], True, anchor=MSO_ANCHOR.BOTTOM)
                s.text(sl, 1.45, y + 0.06 + h * 0.55, 6.6, h * 0.38, sub, best([sub], 6.5, h * 0.38, 14, 10), C["mute"])
            else:
                sz = best([L["title"]], 6.5, h - 0.08, 22, 13, True)
                s.text(sl, 1.45, y + 0.04, 6.6, h - 0.08, L["title"], sz, C["ink"], True, anchor=MSO_ANCHOR.MIDDLE)
            y += h + gap
        s.rect(sl, 8.6, 2.05, 4.1, 4.6, C["soft"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.05)
        s.text(sl, 8.85, 2.2, 3.7, 0.4, "2025 specification links", 16, C["blue"], True)
        s.fitted(sl, 8.85, 2.65, 3.7, 3.9, ch["spec"], 16, 11, bullets=False, gap=0.5)

    def lesson_divider(s, i, L):
        sl = s.new("", dark=True)
        s.text(sl, 0.8, 1.6, 11, 0.5, "LESSON %d OF %d" % (i + 1, len(s.ch["lessons"])), 20, C["gold2"], True)
        tsz = best([L["title"]], 11.6, 1.8, 48, 30, True)
        s.text(sl, 0.8, 2.2, 11.6, 1.8, L["title"], tsz, "#FFFFFF", True, anchor=MSO_ANCHOR.MIDDLE)
        s.text(sl, 0.8, 4.4, 11.6, 0.6, "Chapter %d: %s" % (s.ch["n"], s.ch["title"]), 20, "#DCE6F2")
        sl.notes_slide.notes_text_frame.text = "Start of lesson %d. The matching lesson plan is ch%02d-lesson-%d (Word or PDF)." % (i + 1, s.ch["n"], i + 1)
        L["_first"] = s.n

    def intentions(s, L):
        sl = s.new("Learning intentions", "Lesson goals", notes="Read these with the class. Come back to them at the end of the lesson.")
        s.text(sl, 0.6, 2.0, 12, 0.5, "By the end of this lesson you should be able to:", 22, C["mute"])
        s.fitted(sl, 0.6, 2.6, 12.1, 4.2, L["intentions"], 28, 18, bullets=True, gap=0.45)

    def qa_pair(s, title, kicker, qs, notes_q, show_answers):
        sl = s.new(title, kicker, notes=notes_q)
        paras = ["%d.  %s" % (i + 1, q) for i, (q, a) in enumerate(qs)]
        s.fitted(sl, 0.6, 2.0, 12.1, 4.8, paras, 30, 16, gap=0.5)
        if show_answers:
            sl2 = s.new("Answers: " + title, kicker, notes="Go through the answers. Ask students to mark their own work.")
            paras = [(("%d.  " % (i + 1), True, C["blue"]), (q + "  ", False, C["mute"]), ("→ " + a, True, C["green"])) for i, (q, a) in enumerate(qs)]
            s.fitted(sl2, 0.6, 2.0, 12.1, 4.8, paras, 26, 14, gap=0.5)

    def concept(s, b):
        sl = s.new(b["t"], b.get("kick", "Key idea"), notes=b.get("note"))
        if b.get("img"):
            s.fitted(sl, 0.6, 2.0, 6.3, 4.85, b["pts"], 26, 15, bullets=True, gap=0.45)
            s.picture(sl, os.path.join(IMG, b["img"]), 7.15, 1.95, 5.6, 4.9)
        else:
            s.fitted(sl, 0.6, 2.0, 12.1, 4.85, b["pts"], 30, 16, bullets=True, gap=0.45)

    def image(s, b):
        sl = s.new(b["t"], b.get("kick", "Diagram"), notes=b.get("note"))
        cap = b.get("cap")
        s.picture(sl, os.path.join(IMG, b["img"]), 0.6, 1.95, 12.1, 4.35 if cap else 4.95)
        if cap: s.fitted(sl, 0.6, 6.35, 12.1, 0.62, [cap], 20, 13, col=C["mute"], align=PP_ALIGN.CENTER)

    def define(s, b):
        sl = s.new(b["t"], b.get("kick", "Definitions to learn"), notes=b.get("note", "Students should learn these word for word: they are asked in the exam."))
        items = b["items"]; n = len(items); h = min(1.7, (4.85 - 0.15 * (n - 1)) / n); y = 2.0
        for term, d in items:
            s.rect(sl, 0.6, y, 12.1, h, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.08)
            s.rect(sl, 0.6, y, 0.12, h, C["gold"])
            sz = best([term], 3.0, h - 0.1, 26, 13, True)
            s.text(sl, 0.9, y + 0.05, 3.0, h - 0.1, term, sz, C["blue"], True, anchor=MSO_ANCHOR.MIDDLE)
            sz = best([d], 8.4, h - 0.12, 28, 13)
            s.text(sl, 4.1, y + 0.06, 8.4, h - 0.12, d, sz, C["ink"], anchor=MSO_ANCHOR.MIDDLE)
            y += h + 0.15

    def formula(s, b):
        sl = s.new(b["t"], b.get("kick", "Formula"), notes=b.get("note"))
        s.rect(sl, 0.6, 2.0, 12.1, 1.45, C["goldsoft"], C["gold"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.12, lw=2)
        sz = best([b["f"]], 11.6, 1.3, 44, 24, True)
        s.text(sl, 0.85, 2.05, 11.6, 1.35, b["f"], sz, C["navy"], True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
        rows = ["%s  =  %s%s" % (sym, name, ("  (%s)" % unit) if unit else "") for sym, name, unit in b.get("where", [])]
        extra = b.get("pts", [])
        paras = rows + extra
        if paras: s.fitted(sl, 0.8, 3.7, 11.9, 3.15, paras, 26, 15, bullets=True, gap=0.35)

    def example(s, b):
        sl = s.new(b["t"], b.get("kick", "Worked example"), notes=b.get("note", "Do this live on the board first, then reveal the steps."))
        s.rect(sl, 0.6, 1.95, 12.1, 1.25, C["soft"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
        s.fitted(sl, 0.85, 2.0, 11.6, 1.15, [b["q"]], 24, 14, col=C["navy"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        s.animate(sl, s.steps_col(sl, 0.85, 3.4, 11.6, 3.45, b["steps"], b.get("ans"), 28, 14))


    # ---------- click-by-click reveal (PowerPoint entrance "Appear" effects, one per click) ----------
    def animate(s, sl, shapes):
        from lxml import etree
        P = "http://schemas.openxmlformats.org/presentationml/2006/main"
        ids = [sh.shape_id for sh in shapes]
        if not ids: return
        k = [2]
        def nid(): k[0] += 1; return k[0]
        clicks = ""
        for spid in ids:
            a, b, c, d = nid(), nid(), nid(), nid()
            clicks += ('<p:par><p:cTn id="%d" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
                       '<p:par><p:cTn id="%d" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                       '<p:par><p:cTn id="%d" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect">'
                       '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="%d" dur="1" fill="hold">'
                       '<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="%d"/></p:tgtEl>'
                       '<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
                       '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>') % (a, b, c, d, spid)
        bld = "".join('<p:bldP spid="%d" grpId="0" animBg="1"/>' % i for i in ids)
        xml = ('<p:timing xmlns:p="%s"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
               '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>%s</p:childTnLst></p:cTn>'
               '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
               '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
               '</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>%s</p:bldLst></p:timing>') % (P, clicks, bld)
        el = etree.fromstring(xml); root = sl._element
        old = root.find("{%s}timing" % P)
        if old is not None: root.remove(old)
        ext = root.find("{%s}extLst" % P)
        if ext is not None: ext.addprevious(el)
        else: root.append(el)

    def hl_badge(s, sl):
        s.rect(sl, 10.75, 0.32, 1.95, 0.42, C["gold2"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.5)
        s.text(sl, 10.75, 0.32, 1.95, 0.42, "Higher Level", 14, C["navy"], True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)

    def steps_col(s, sl, x, y, w, h, steps, ans, start=24, low=14):
        """each step in its own text box, stacked, so each can appear on a click; returns the shapes"""
        paras = list(steps) + (["Answer: " + ans] if ans else [])
        gap_in = 0.12
        size = start
        while size > low:
            tot = sum(lines_c(p, size, w - 0.1) * size * 1.2 / 72 + 0.1 for p in paras) + gap_in * (len(paras) - 1)
            if tot <= h: break
            size -= 1
        tot = sum(lines_c(p, size, w - 0.1) * size * 1.2 / 72 + 0.1 for p in paras) + gap_in * (len(paras) - 1)
        if tot > h: raise ValueError("Steps do not fit: %r" % (paras[:1],))
        shapes = []; yy = y
        for i, p in enumerate(paras):
            hh = lines_c(p, size, w - 0.1) * size * 1.2 / 72 + 0.1
            last = ans and i == len(paras) - 1
            if last:
                bg = s.rect(sl, x - 0.08, yy - 0.03, w + 0.16, hh + 0.06, "#E3F1E8", None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.2)
                tb = s.text(sl, x, yy, w, hh, [(("Answer: ", True, C["green"]), (ans, True, C["green"]))], size)
                shapes.append(bg); shapes.append(tb)
            else:
                tb = s.text(sl, x, yy, w, hh, [((p, False, C["ink"]),)], size); shapes.append(tb)
            yy += hh + gap_in
        return shapes

    def we(s, b):
        """worked example with a labelled diagram; steps appear one click at a time; then a 'Your turn' slide"""
        b = dict(b); b["q"] = nb(b["q"]); b["steps"] = [nb(x) for x in b["steps"]]; b["ans"] = nb(b.get("ans", ""))
        if b.get("yt"): b["yt"] = (nb(b["yt"][0]), nb(b["yt"][1]))
        note = b.get("note", "Read the question with the class and ask what they would do first. Then click to reveal one step at a time, asking for the next step before each click.")
        sl = s.new(b["t"], b.get("kick", "Worked example"), notes=note + " (Each click shows the next step; the answer comes last.)")
        if b.get("hl"): s.hl_badge(sl)
        img = b.get("img")
        qw = 12.1
        s.rect(sl, 0.6, 1.95, qw, 1.2, C["soft"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
        s.fitted(sl, 0.85, 2.0, qw - 0.5, 1.1, [b["q"]], 22, 13, col=C["navy"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        if img:
            s.picture(sl, os.path.join(IMG, img), 7.35, 3.3, 5.35, 3.6)
            shapes = s.steps_col(sl, 0.7, 3.35, 6.4, 3.55, b["steps"], b.get("ans"))
        else:
            shapes = s.steps_col(sl, 0.7, 3.35, 12.0, 3.55, b["steps"], b.get("ans"))
        s.animate(sl, shapes)
        if b.get("yt"):
            q, a = b["yt"]
            sl2 = s.new("Your turn: " + b["t"], "Your turn", notes="Students try this on their own or in pairs (about 3 minutes), using the worked example as a model. Click to show the answer, then students mark their work.")
            if b.get("hl"): s.hl_badge(sl2)
            s.rect(sl2, 0.6, 2.0, 12.1, 2.6, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.06)
            s.rect(sl2, 0.85, 2.25, 0.62, 0.62, C["green"], shape=MSO_SHAPE.OVAL)
            s.text(sl2, 0.85, 2.25, 0.62, 0.62, "?", 24, "#FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
            s.fitted(sl2, 1.75, 2.15, 10.75, 2.3, [q], 28, 15, col=C["ink"], anchor=MSO_ANCHOR.MIDDLE)
            bg = s.rect(sl2, 0.6, 4.9, 12.1, 1.9, "#E3F1E8", None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.08)
            asz = best(["Answer: " + a], 11.5, 1.7, 26, 14, True)
            tb = s.text(sl2, 0.9, 4.95, 11.5, 1.8, [(("Answer: ", True, C["green"]), (a, True, C["green"]))], asz, anchor=MSO_ANCHOR.MIDDLE)
            s.animate(sl2, [bg, tb])

    def table(s, b):
        sl = s.new(b["t"], b.get("kick", "Summary"), notes=b.get("note"))
        head, rows = b["head"], b["rows"]; nc = len(head); nr = len(rows) + 1
        widths = b.get("w") or [12.1 / nc] * nc
        tot_h = min(4.85, 0.62 * nr + 0.2)
        shp = sl.shapes.add_table(nr, nc, Inches(0.6), Inches(2.0), Inches(12.1), Inches(tot_h)); tb = shp.table
        for j, wd in enumerate(widths): tb.columns[j].width = Inches(wd)
        cells = [head] + rows
        # choose one size for the whole table
        size = 22
        while size > 12:
            ok = all(lines_needed(str(cells[i][j]), size, widths[j] - 0.25, i == 0) * size * 1.2 / 72 + 0.12 <= tot_h / nr * 1.6 for i in range(nr) for j in range(nc))
            rows_h = sum(max(lines_needed(str(cells[i][j]), size, widths[j] - 0.25, i == 0) for j in range(nc)) * size * 1.2 / 72 + 0.16 for i in range(nr))
            if rows_h <= 4.85: break
            size -= 1
        for i in range(nr):
            for j in range(nc):
                cell = tb.cell(i, j); cell.text = ""; tf = cell.text_frame; tf.word_wrap = True
                cell.margin_left = cell.margin_right = Inches(0.1); cell.margin_top = cell.margin_bottom = Inches(0.05)
                r = tf.paragraphs[0].add_run(); r.text = str(cells[i][j]); r.font.size = Pt(size); r.font.name = FONT
                r.font.bold = (i == 0); r.font.color.rgb = rgb("#FFFFFF" if i == 0 else C["ink"])
                cell.fill.solid(); cell.fill.fore_color.rgb = rgb(C["blue"] if i == 0 else ("#FFFFFF" if i % 2 else C["soft"]))
        if rows_h > 4.9: raise ValueError("Table too tall: " + b["t"])

    def lab(s, b):
        sl = s.new(b["t"], "Experiment", notes=b.get("note"))
        s.rect(sl, 0.6, 1.95, 12.1, 0.95, C["goldsoft"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.15)
        s.fitted(sl, 0.85, 2.0, 11.6, 0.85, [(("Aim: ", True, C["navy"]), (b["aim"], False, C["ink"]))], 24, 14, anchor=MSO_ANCHOR.MIDDLE)
        s.text(sl, 0.6, 3.1, 6.0, 0.45, "Apparatus", 22, C["blue"], True)
        if b.get("data"):
            s.fitted(sl, 0.6, 3.6, 5.6, 3.25, b["apparatus"], 24, 13, bullets=True, gap=0.25)
            D = b["data"]; rows = D["rows"]; nr, nc = len(rows), len(rows[0])
            s.text(sl, 6.6, 3.1, 6.1, 0.45, D["cap"], 16, C["blue"], True)
            shp = sl.shapes.add_table(nr, nc, Inches(6.6), Inches(3.6), Inches(6.1), Inches(min(3.2, 0.5 * nr))); tb = shp.table
            for i in range(nr):
                for j in range(nc):
                    cell = tb.cell(i, j); cell.text = ""; r = cell.text_frame.paragraphs[0].add_run(); r.text = rows[i][j]
                    r.font.size = Pt(18); r.font.name = FONT; r.font.bold = (i == 0); r.font.color.rgb = rgb("#FFFFFF" if i == 0 else C["ink"])
                    cell.fill.solid(); cell.fill.fore_color.rgb = rgb(C["blue"] if i == 0 else ("#FFFFFF" if i % 2 else C["soft"]))
        elif b.get("img"):
            s.fitted(sl, 0.6, 3.6, 5.2, 3.25, b["apparatus"], 24, 13, bullets=True, gap=0.2)
            s.picture(sl, os.path.join(IMG, b["img"]), 6.0, 3.05, 6.7, 3.85)
        else:
            half = (len(b["apparatus"]) + 1) // 2
            s.fitted(sl, 0.6, 3.6, 5.9, 3.25, b["apparatus"][:half], 24, 13, bullets=True, gap=0.25)
            if b["apparatus"][half:]: s.fitted(sl, 6.8, 3.6, 5.9, 3.25, b["apparatus"][half:], 24, 13, bullets=True, gap=0.25)
        sl2 = s.new(b["t"] + ": method", "Experiment", notes=b.get("note2", "Model the set-up first; then groups work through the steps."))
        s.fitted(sl2, 0.6, 2.0, 12.1, 4.85, ["%d. %s" % (i + 1, m) for i, m in enumerate(b["method"])], 28, 14, gap=0.3)
        sl3 = s.new(b["t"] + ": results and accuracy", "Experiment", notes=b.get("note3", "Students record results in their copies or lab book."))
        s.text(sl3, 0.6, 2.0, 5.9, 0.45, "Results and calculation", 22, C["blue"], True)
        s.fitted(sl3, 0.6, 2.5, 5.9, 4.35, b["results"], 26, 13, bullets=True, gap=0.3)
        s.text(sl3, 6.8, 2.0, 5.9, 0.45, "Precautions and sources of error", 22, C["blue"], True)
        s.fitted(sl3, 6.8, 2.5, 5.9, 4.35, b["precautions"] + (["Safety: " + b["safety"]] if b.get("safety") else []), 26, 13, bullets=True, gap=0.3)

    def task(s, b):
        sl = s.new(b["t"], b.get("kick", "Your turn"), notes=b.get("note"))
        s.rect(sl, 0.6, 2.0, 12.1, 4.85, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.05)
        s.rect(sl, 0.6, 2.0, 0.14, 4.85, C["green"])
        s.fitted(sl, 1.0, 2.2, 11.5, 4.5, b["pts"], 26, 15, gap=0.45)

    def check(s, b):
        s.qa_pair(b["t"], b.get("kick", "Check your understanding"), b["qs"], b.get("note", "Students answer on mini-whiteboards or in their copies. Answers are on the next slide."), True)

    def end(s, L, nxt):
        s.qa_pair("Exit ticket", "Before you go", L["exit"], "Collect answers on a slip of paper or mini-whiteboards to see who needs help next lesson. Answers are on the next slide.", True)
        sl = s.new("Homework and next lesson", "Lesson complete", notes="Homework uses resources that are free on the FIOS Learning chapter page.")
        paras = [(("Homework: ", True, C["blue"]), (L["homework"], False, C["ink"]))]
        if nxt: paras.append((("Next lesson: ", True, C["blue"]), (nxt, False, C["ink"])))
        paras.append((("Look back: ", True, C["blue"]), ("can you do everything on the learning intentions slide?", False, C["ink"])))
        s.fitted(sl, 0.6, 2.1, 12.1, 4.7, paras, 28, 16, gap=0.6)


    # ---------- January 2027 extras: key words, common mistakes, quick quiz, chapter review ----------
    def _word_cards(s, sl, items, y0=2.0, H=4.85):
        n = len(items); gap = 0.15; h = min(1.45, (H - gap * (n - 1)) / n); y = y0
        dh = (h - 0.12) * 0.56; ph = (h - 0.12) - dh
        tsz = min(best([t], 3.0, h - 0.1, 24, 12, True) for t, d, p in items)
        dsz = min(best([d], 8.4, dh, 20, 12) for t, d, p in items)
        psz = min(min(best(["In simple English: " + p], 8.4, ph, 18, 11) for t, d, p in items), dsz)
        for term, d, p in items:
            s.rect(sl, 0.6, y, 12.1, h, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.08)
            s.rect(sl, 0.6, y, 0.12, h, C["gold"])
            s.text(sl, 0.9, y + 0.05, 3.0, h - 0.1, term, tsz, C["blue"], True, anchor=MSO_ANCHOR.MIDDLE)
            s.text(sl, 4.1, y + 0.06, 8.4, dh, nb(d), dsz, C["ink"], anchor=MSO_ANCHOR.BOTTOM)
            pp = [(("In simple English: ", True, C["green"]), (nb(p), False, C["green"]))]
            s.text(sl, 4.1, y + 0.06 + dh, 8.4, ph, pp, psz, anchor=MSO_ANCHOR.TOP)
            y += h + gap

    def _word_groups(s, items):
        for per in (4, 3, 2, 1):
            groups = [items[i:i + per] for i in range(0, len(items), per)]
            ok = True
            for g in groups:
                h = min(1.45, (4.85 - 0.15 * (len(g) - 1)) / len(g)); dh = (h - 0.12) * 0.56; ph = (h - 0.12) - dh
                for term, d, p in g:
                    if not (fits([term], 12, 3.0, h - 0.1, True) and fits([d], 12, 8.4, dh) and fits(["In simple English: " + p], 11, 8.4, ph)): ok = False
            if ok: return groups
        raise ValueError("Key words do not fit: %r" % (items[:1],))

    def words(s, b):
        groups = s._word_groups(b["items"])
        for k, g in enumerate(groups):
            sl = s.new(b["t"] + (" (%d of %d)" % (k + 1, len(groups)) if len(groups) > 1 else ""), "Key words", notes=b.get("note", s.DEFAULT["words"]))
            s._word_cards(sl, g)

    def mistakes(s, b):
        sl = s.new(b["t"], "Watch out", notes=b.get("note", s.DEFAULT["mistakes"]))
        n = len(b["pts"]); gap = 0.2; h = min(1.6, (4.85 - gap * (n - 1)) / n); y = 2.0
        for p in b["pts"]:
            s.rect(sl, 0.6, y, 12.1, h, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.08)
            s.rect(sl, 0.85, y + h / 2 - 0.3, 0.6, 0.6, "#B3261E", shape=MSO_SHAPE.OVAL)
            s.text(sl, 0.85, y + h / 2 - 0.3, 0.6, 0.6, "!", 24, "#FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
            s.text(sl, 1.7, y + 0.06, 10.8, h - 0.12, nb(p), best([p], 10.8, h - 0.12, 26, 14), C["ink"], anchor=MSO_ANCHOR.MIDDLE)
            y += h + gap

    def mcq(s, b, kicker="Quick quiz"):
        sl = s.new(b["t"], kicker, notes=b.get("note", s.DEFAULT["mcq"]) + " Answer: %s (%s)." % ("ABCD"[b["a"]], b["o"][b["a"]]))
        s.rect(sl, 0.6, 1.95, 12.1, 1.2, C["soft"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
        s.fitted(sl, 0.85, 2.0, 11.6, 1.1, [nb(b["q"])], 26, 14, col=C["navy"], bold=True, anchor=MSO_ANCHOR.MIDDLE)
        ow, oh = 5.95, 1.05; xs = (0.6, 6.75); ys = (3.35, 4.55); osz = min(best([nb(o)], ow - 1.2, oh - 0.1, 24, 13) for o in b["o"])
        hit = None
        for k, o in enumerate(b["o"]):
            x, y = xs[k % 2], ys[k // 2]
            s.rect(sl, x, y, ow, oh, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.15)
            s.rect(sl, x + 0.18, y + oh / 2 - 0.28, 0.56, 0.56, C["blue"], shape=MSO_SHAPE.OVAL)
            s.text(sl, x + 0.18, y + oh / 2 - 0.28, 0.56, 0.56, "ABCD"[k], 18, "#FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
            s.text(sl, x + 0.95, y + 0.05, ow - 1.1, oh - 0.1, nb(o), osz, C["ink"], anchor=MSO_ANCHOR.MIDDLE)
            if k == b["a"]:
                hit = s.rect(sl, x - 0.05, y - 0.05, ow + 0.1, oh + 0.1, None, C["green"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.15, lw=4.5)
        bg = s.rect(sl, 0.6, 5.78, 12.1, 1.1, "#E3F1E8", None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.12)
        txt = [(("Answer %s. " % "ABCD"[b["a"]], True, C["green"]), (nb(b["e"]), False, C["green"]))]
        tb = s.text(sl, 0.85, 5.82, 11.6, 1.02, txt, best(["Answer A. " + b["e"]], 11.6, 1.02, 20, 11), anchor=MSO_ANCHOR.MIDDLE)
        s.animate(sl, [hit, bg, tb])

    def review(s):
        R = s.ch.get("review")
        if not R: return
        sl = s.new("", dark=True)
        s.text(sl, 0.8, 1.6, 11, 0.5, "CHAPTER REVIEW", 20, C["gold2"], True)
        s.text(sl, 0.8, 2.2, 11.6, 1.8, "Chapter %d in review" % s.ch["n"], 48, "#FFFFFF", True, anchor=MSO_ANCHOR.MIDDLE)
        s.text(sl, 0.8, 4.4, 11.6, 0.6, "Key formulae, physics in the news, key words and a quiz · for revision, homework or a cover lesson", 20, "#DCE6F2")
        sl.notes_slide.notes_text_frame.text = "The chapter review is not part of the timed lessons. Use it at the end of the chapter, for revision before a test, for homework or in a cover lesson."
        F = R["formulas"]
        for k in range(0, len(F), 6):
            g = F[k:k + 6]
            sl = s.new("Key formulae" + (" (continued)" if k else ""), "Chapter review", notes="Students cover the formula side and recall each one from its name. Remind them which are in the Formulae and Tables booklet.")
            n = len(g); gap = 0.12; h = min(1.0, (4.85 - gap * (n - 1)) / n); y = 2.0
            fsz = min(best([f], 7.3, h - 0.1, 28, 14, True) for f, t in g); lsz = min(best([t], 4.2, h - 0.1, 22, 12, True) for f, t in g)
            for f, t in g:
                s.rect(sl, 0.6, y, 12.1, h, C["card"], C["line"], MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
                s.text(sl, 0.9, y, 4.2, h, t, lsz, C["blue"], True, anchor=MSO_ANCHOR.MIDDLE)
                s.text(sl, 5.2, y, 7.3, h, f, fsz, C["navy"], True, anchor=MSO_ANCHOR.MIDDLE)
                y += h + gap
        for c in R["cases"]:
            sl = s.new(c["title"], "Physics in the news", notes="A real story linked to this chapter (%s, %s). The full story, with exam-style questions and a marking scheme, is in Physics in the news on the FIOS Learning Physics site. Ask: which ideas from this chapter does the story use?" % (c["src"], c["date"]))
            s.text(sl, 0.6, 1.9, 12.1, 0.4, "%s · %s" % (c["src"], c["date"]), 16, C["mute"])
            paras = list(c["summary"])
            while paras:
                try:
                    s.fitted(sl, 0.6, 2.4, 7.6, 4.45, paras, 22, 13, bullets=True, gap=0.3); break
                except ValueError: paras = paras[:-1]
            facts = c.get("facts", [])[:4]
            if facts:
                s.rect(sl, 8.5, 2.4, 4.2, 4.45, C["soft"], None, MSO_SHAPE.ROUNDED_RECTANGLE, 0.06)
                s.text(sl, 8.75, 2.5, 3.8, 0.4, "Key facts", 18, C["blue"], True)
                fp = [((a + ": ", True, C["navy"]), (nb(v), False, C["ink"])) for a, v in facts]
                s.fitted(sl, 8.75, 3.0, 3.8, 3.75, fp, 18, 11, gap=0.3)
        if R["words"]:
            s.words(dict(t="Key words: the rest of the chapter", items=[(d["t"], d["d"], d["p"]) for d in R["words"]]))
        if R["mistakes"]:
            s.mistakes(dict(t="More common mistakes", pts=R["mistakes"][:4]))
        for q in R["mcq"]:
            s.mcq(dict(t="Chapter quiz", q=q["q"], o=q["o"], a=q["a"], e=q["e"]), "Chapter review")

    DEFAULT = {
        "concept": "Take the points one at a time. After the last one, ask a student to explain the idea back in their own words.",
        "image": "Ask students what they notice in the diagram before you explain it, then talk it through using the caption.",
        "define": "Students should learn these word for word: they are asked in the exam.",
        "formula": "Write the formula on the board with its units. Check that students can rearrange it before moving on.",
        "example": "Do this live on the board first, then reveal the steps.",
        "table": "Students copy or annotate the table. Then cover one column and quiz the class on it.",
        "lab": "Check the apparatus is set out before the lesson. Go through the aim, apparatus and safety before groups start.",
        "task": "Circulate while students work. Take answers from two or three students before moving on.",
        "check": "Students answer on mini-whiteboards or in their copies. Answers are on the next slide.",
        "we": "Click to reveal one step at a time. Then students try the Your turn question.",
        "words": "Read each definition, then its simple English version. Students cover the definitions and test each other: the definitions are asked word for word in the exam.",
        "mistakes": "Read each mistake and ask the class why it is wrong before you explain. These come up often in exam answers.",
        "mcq": "Students choose A, B, C or D (show of fingers or mini-whiteboards). Click to highlight the answer and show the explanation.",
    }

    def fill_notes(s, b):
        """every slide of a block gets teacher notes: the block's plan line, timing and a default prompt"""
        head = "About %d minutes. %s" % (b["m"], b.get("plan", "").strip())
        for k in range(b["_slide"], b["_last"] + 1):
            ns = s.p.slides[k - 1].notes_slide.notes_text_frame
            cur = ns.text.strip()
            if k == b["_slide"]:
                ns.text = (head.strip() + "\n\n" + (cur or s.DEFAULT.get(b["k"], ""))).strip()
            elif not cur:
                ns.text = s.DEFAULT.get(b["k"], "")

    def build(s, out):
        s.title_slide(); s.overview()
        for i, L in enumerate(s.ch["lessons"]):
            s.lesson_divider(i, L)
            s.qa_pair("Starter", "Retrieval practice", L["starter"], "Students answer from memory in 3 to 5 minutes. Answers are on the next slide.", True)
            s.intentions(L)
            for b in L["blocks"]:
                b["_slide"] = s.n + 1
                getattr(s, b["k"])(b)
                b["_last"] = s.n
                s.fill_notes(b)
            L["_exit"] = s.n + 1
            s.end(L, s.ch["lessons"][i + 1]["title"] if i + 1 < len(s.ch["lessons"]) else None)
            L["_last"] = s.n
        if s.ch.get("extra"):
            sl = s.new("", dark=True)
            s.text(sl, 0.8, 1.6, 11, 0.5, "EXTRA PRACTICE", 20, C["gold2"], True)
            s.text(sl, 0.8, 2.2, 11.6, 1.8, "More worked examples", 48, "#FFFFFF", True, anchor=MSO_ANCHOR.MIDDLE)
            s.text(sl, 0.8, 4.4, 11.6, 0.6, "Chapter %d: %s · for revision, homework or early finishers" % (s.ch["n"], s.ch["title"]), 20, "#DCE6F2")
            sl.notes_slide.notes_text_frame.text = "These worked examples are not part of the timed lessons. Use them for revision, homework, early finishers or a cover lesson. Each has a Your turn question."
            for b in s.ch["extra"]: s.we(b)
        s.review()
        s.p.save(out)
        return s.n


# ---------------- lesson plans (Word, then PDF through LibreOffice) ----------------
def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcol.lstrip("#")); tcPr.append(sh)

def setwidths(tb, widths):
    tb.autofit = False
    grid = tb._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(int(widths[j].twips if hasattr(widths[j], "twips") else widths[j] / 635)))
    for row in tb.rows:
        for j, w in enumerate(widths): row.cells[j].width = w

def para(d, text, size=11, bold=False, col=None, after=4, italic=False, style=None):
    p = d.add_paragraph(style=style) if style else d.add_paragraph()
    if isinstance(text, str): text = [(text, bold)]
    for t, b in text:
        r = p.add_run(t); r.bold = b; r.italic = italic; r.font.size = DPt(size)
        if col: r.font.color.rgb = DRGB.from_string(col.lstrip("#"))
    p.paragraph_format.space_after = DPt(after); return p

def heading(d, text, size=14):
    p = para(d, text, size, True, C["blue"], after=3); p.paragraph_format.space_before = DPt(10); p.paragraph_format.keep_with_next = True; return p

def bullets(d, items, size=11):
    for it in items:
        p = d.add_paragraph(style="List Bullet"); r = p.add_run(it); r.font.size = DPt(size); p.paragraph_format.space_after = DPt(2)

def plan(ch, i, L, deckname, out_docx):
    d = docx.Document()
    sec = d.sections[0]; sec.page_width = Cm(21); sec.page_height = Cm(29.7)
    for m in ("left_margin", "right_margin"): setattr(sec, m, Cm(1.8))
    sec.top_margin = Cm(1.5); sec.bottom_margin = Cm(1.5)
    st = d.styles["Normal"]; st.font.name = FONT; st.font.size = DPt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    para(d, "FIOS Learning · Leaving Certificate Physics · Lesson plan", 10, True, C["mute"], 2)
    para(d, "Chapter %d: %s" % (ch["n"], ch["title"]), 12, True, C["blue"], 0)
    para(d, "Lesson %d of %d: %s" % (i + 1, len(ch["lessons"]), L["title"]), 18, True, C["navy"], 6)
    t = d.add_table(rows=2, cols=4); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    setwidths(t, [Cm(2.4), Cm(6.0), Cm(2.0), Cm(7.0)])
    vals = [("Duration", "60 minutes"), ("Level", L.get("level", "Higher and Ordinary")), ("Slides", "%s, slides %d–%d" % (deckname, L["_first"], L["_last"])), ("Room", L.get("room", "Classroom"))]
    for k, (a, b) in enumerate(vals):
        c1 = t.cell(k // 2, (k % 2) * 2); c2 = t.cell(k // 2, (k % 2) * 2 + 1)
        c1.text = a; c2.text = b; shade(c1, C["soft"]); c1.paragraphs[0].runs[0].bold = True
        for c in (c1, c2): c.paragraphs[0].runs[0].font.size = DPt(10)
    heading(d, "Specification links (2025 Leaving Certificate Physics)")
    bullets(d, L.get("spec", ch["spec"]), 10)
    heading(d, "Learning intentions")
    para(d, "By the end of the lesson students should be able to:", 11, after=2)
    bullets(d, L["intentions"])
    if L.get("prior"):
        heading(d, "Prior knowledge"); para(d, L["prior"])
    heading(d, "Resources")
    res = ["Teaching slides: %s (slides %d–%d)" % (deckname, L["_first"], L["_last"])] + L.get("resources", [])
    bullets(d, res)
    if L.get("safety"):
        heading(d, "Safety"); para(d, L["safety"])
    heading(d, "Lesson sequence")
    tb = d.add_table(rows=1, cols=4); tb.style = "Table Grid"
    for j, h in enumerate(["Time", "Phase", "What happens", "Slides"]):
        c = tb.rows[0].cells[j]; c.text = h; shade(c, C["blue"]); r = c.paragraphs[0].runs[0]; r.bold = True; r.font.color.rgb = DRGB(255, 255, 255); r.font.size = DPt(10)
    t0 = 0
    for ph, mins, what, sl in L["_seq"]:
        row = tb.add_row().cells
        row[0].text = "%d–%d min" % (t0, t0 + mins); row[1].text = ph; row[2].text = what; row[3].text = sl
        for c in row:
            for r in c.paragraphs[0].runs: r.font.size = DPt(10)
        row[1].paragraphs[0].runs[0].bold = True
        t0 += mins
    setwidths(tb, [Cm(2.3), Cm(2.6), Cm(10.6), Cm(1.9)])
    if t0 != 60: raise ValueError("Lesson %d timings add to %d, not 60" % (i + 1, t0))
    teaching_notes(d, L)
    heading(d, "Questions and answers")
    para(d, "Starter", 11, True, C["navy"], 2)
    for k, (q, a) in enumerate(L["starter"]): para(d, [("%d. %s  " % (k + 1, q), False), ("Answer: " + a, True)], 10.5, after=2)
    for b in L["blocks"]:
        if b["k"] == "check":
            para(d, b["t"], 11, True, C["navy"], 2)
            for k, (q, a) in enumerate(b["qs"]): para(d, [("%d. %s  " % (k + 1, q), False), ("Answer: " + a, True)], 10.5, after=2)
        if b["k"] in ("example", "we"):
            para(d, "Worked example: " + b["t"] + ("  (Higher Level)" if b.get("hl") else ""), 11, True, C["navy"], 2)
            para(d, b["q"], 10.5, after=2)
            for st_ in b["steps"]: para(d, "    " + st_, 10, after=1)
            para(d, "Answer: " + b.get("ans", ""), 10.5, True, after=2)
            if b.get("yt"): para(d, [("Your turn: " + b["yt"][0] + "  ", False), ("Answer: " + b["yt"][1], True)], 10.5, after=4)
        if b["k"] == "mcq":
            para(d, "Quick quiz", 11, True, C["navy"], 2)
            para(d, b["q"] + "  " + "   ".join("%s. %s" % ("ABCD"[j], o) for j, o in enumerate(b["o"])), 10.5, after=2)
            para(d, [("Answer: %s. %s  " % ("ABCD"[b["a"]], b["o"][b["a"]]), True), (b["e"], False)], 10.5, after=4)
    para(d, "Exit ticket", 11, True, C["navy"], 2)
    for k, (q, a) in enumerate(L["exit"]): para(d, [("%d. %s  " % (k + 1, q), False), ("Answer: " + a, True)], 10.5, after=2)
    heading(d, "Differentiation")
    bullets(d, ["Support: " + L["support"], "Stretch: " + L["stretch"]])
    if L.get("misconceptions"):
        heading(d, "Common mistakes to watch for"); bullets(d, L["misconceptions"])
    heading(d, "Homework")
    para(d, L["homework"])
    para(d, "Free to use and adapt in your classroom. FIOS Learning: fioslearning.github.io/fioslearning-website", 9, False, C["mute"], 0, True).paragraph_format.space_before = DPt(14)
    d.save(out_docx)


def _clean(t):
    import re
    return re.sub(r"^\d+\.\s+", "", t)


def teaching_notes(d, L):
    """the key content of each teaching phase, so the plan can be taught from without the slides"""
    heading(d, "Teaching notes: key content")
    t0 = L.get("starter_min", 5) + 2
    for b in L["blocks"]:
        k = b["k"]
        if k in ("check", "example", "we", "mcq"):
            t0 += b["m"]; continue
        para(d, [("%d–%d min · " % (t0, t0 + b["m"]), True), (b["t"], True)], 11, col=C["navy"], after=2)
        if k in ("concept", "task"):
            bullets(d, [_clean(p) for p in b["pts"]], 10.5)
        elif k == "define":
            for term, df in b["items"]: para(d, [(term + ": ", True), (df, False)], 10.5, after=2)
        elif k == "formula":
            para(d, b["f"], 11, True, after=2)
            rows = ["%s = %s%s" % (sym, nm, (" (%s)" % u) if u else "") for sym, nm, u in b.get("where", [])]
            bullets(d, rows + list(b.get("pts", [])), 10.5)
        elif k == "table":
            hd = b["head"]
            for r in b["rows"]:
                if not any(r): continue
                if hd[0] == "" or len(hd) == 2:
                    para(d, [(str(r[0]) + ": ", True), ("; ".join("%s: %s" % (h, c) if h else str(c) for h, c in zip(hd[1:], r[1:]) if c) if hd[0] == "" else str(r[1]), False)], 10.5, after=2)
                else:
                    para(d, "; ".join("%s: %s" % (h, c) for h, c in zip(hd, r) if c), 10.5, after=2)
        elif k == "image":
            para(d, b.get("cap", ""), 10.5, after=2)
        elif k == "words":
            for term, df, pl in b["items"]: para(d, [(term + ": ", True), (df + " ", False), ("Simple English: " + pl, False)], 10.5, after=2)
        elif k == "mistakes":
            bullets(d, b["pts"], 10.5)
        elif k == "lab":
            para(d, [("Aim: ", True), (b["aim"], False)], 10.5, after=2)
            if b.get("data"):
                para(d, [("Data (" + b["data"]["cap"] + "): ", True), ("; ".join(", ".join(r) for r in b["data"]["rows"][1:]), False)], 10.5, after=2)
            para(d, "Method:", 10.5, True, after=1)
            for j, m in enumerate(b["method"]): para(d, "%d. %s" % (j + 1, m), 10.5, after=1)
            if b.get("safety"): para(d, [("Safety: ", True), (b["safety"], False)], 10.5, after=2)
        if b.get("note"): para(d, [("Teacher note: ", True), (b["note"], False)], 10, col=C["mute"], after=4, italic=True)
        t0 += b["m"]


def sequence(L):
    """turn the lesson's blocks into timed phases for the plan"""
    seq = [("Starter", L.get("starter_min", 5), "Retrieval starter: students answer from memory, then self-mark. " + L.get("starter_note", ""), "%d–%d" % (L["_first"] + 1, L["_first"] + 2)),
           ("Intentions", 2, "Share the learning intentions.", str(L["_first"] + 3))]
    for b in L["blocks"]:
        sl = str(b["_slide"]) if b["_slide"] == b["_last"] else "%d–%d" % (b["_slide"], b["_last"])
        seq.append((b.get("phase", {"lab": "Experiment", "task": "Student task", "check": "Check", "example": "Worked example", "we": "Worked example", "words": "Key words", "mistakes": "Teach", "mcq": "Quick quiz"}.get(b["k"], "Teach")), b["m"], b.get("plan", b.get("note", b["t"])), sl))
    seq.append(("Exit ticket", L.get("exit_min", 5), "Exit ticket, then set homework.", "%d–%d" % (L["_exit"], L["_last"])))
    return seq


def merge_we(ch, n):
    """insert or swap in the chapter's worked examples (weNN.py), taking the extra minutes from practice blocks"""
    try:
        wm = importlib.import_module("we%02d" % n); importlib.reload(wm)
    except ModuleNotFoundError:
        return 0
    if hasattr(wm, "art"): wm.art()
    for e in wm.WE:
        b = dict(k="we", t=e["t"], q=e["q"], steps=e["steps"], ans=e["ans"], img=e.get("img"), yt=e.get("yt"), hl=e.get("hl", False),
                 m=e.get("m", 5 if e.get("yt") else 3), plan=e.get("plan", "Worked example: %s, then Your turn." % e["t"]))
        if e.get("note"): b["note"] = e["note"]
        if not e.get("L"):
            ch.setdefault("extra", []).append(b); continue
        L = ch["lessons"][e["L"] - 1]; B = L["blocks"]
        extra = b["m"]
        if e.get("rep"):
            idx = [i for i, x in enumerate(B) if x["t"] == e["rep"] and x["k"] == "example"]
            if not idx: raise SystemExit("ch%d: no example called %r" % (n, e["rep"]))
            extra -= B[idx[0]]["m"]; B[idx[0]] = b
        else:
            if e.get("after"):
                idx = [i for i, x in enumerate(B) if x["t"] == e["after"]]
                if not idx: raise SystemExit("ch%d: no block called %r" % (n, e["after"]))
                pos = idx[-1] + 1
                while pos < len(B) and B[pos]["k"] == "we" and B[pos].get("_ins"): pos += 1
            else:
                cs = [i for i, x in enumerate(B) if x["k"] == "check"]
                pos = cs[-1] if cs else len(B)
            b["_ins"] = True; B.insert(pos, b)
        while extra > 0:
            pool = [x for x in B if x["k"] in ("check", "task") and x["m"] > (4 if x["k"] == "check" else 8)]
            if not pool: raise SystemExit("ch%d lesson %d: not enough practice time for %r" % (n, e["L"], e["t"]))
            max(pool, key=lambda x: x["m"])["m"] -= 1; extra -= 1
        while extra < 0:
            cs = [x for x in B if x["k"] == "check"]
            (cs[-1] if cs else b)["m"] += 1; extra += 1
    for L in ch["lessons"]:
        tot = sum(x["m"] for x in L["blocks"])
        if tot + L.get("starter_min", 5) + 2 + L.get("exit_min", 5) != 60: raise SystemExit("ch%d %s: %d minutes" % (n, L["title"], tot))
    return len(wm.WE)


def to_pdf(paths, outdir):
    prof = tempfile.mkdtemp()
    subprocess.run(["soffice", "-env:UserInstallation=file://" + prof, "--headless", "--convert-to", "pdf", "--outdir", outdir] + paths,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600, check=True)
    shutil.rmtree(prof, ignore_errors=True)


def build(n):
    mod = importlib.import_module("ch%02d" % n); importlib.reload(mod)
    ch = mod.CH
    if hasattr(mod, "art"): mod.art()
    nwe = merge_we(ch, n)
    import ext; nex = ext.add(ch, n)
    out = os.path.join(ROOT, "physics", "teach", "%02d" % n); os.makedirs(out, exist_ok=True)
    deckname = "ch%02d-teaching-slides.pptx" % n
    D = Deck(ch); nslides = D.build(os.path.join(out, deckname))
    docs = []
    for i, L in enumerate(ch["lessons"]):
        L["_seq"] = sequence(L)
        p = os.path.join(out, "ch%02d-lesson-%d.docx" % (n, i + 1)); plan(ch, i, L, deckname, p); docs.append(p)
    to_pdf(docs, out)
    for p in docs:
        if not os.path.exists(p[:-5] + ".pdf"): raise SystemExit("PDF missing: " + p)
    print("Chapter %d: %d slides, %d lesson plans, %d worked examples, %d extra lesson blocks" % (n, nslides, len(docs), nwe, nex))
    return ch


if __name__ == "__main__":
    args = sys.argv[1:]
    nums = range(1, 32) if args == ["all"] else [int(a) for a in args]
    for n in nums: build(n)
