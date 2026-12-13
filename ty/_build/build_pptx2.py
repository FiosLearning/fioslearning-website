"""Bold, TY-friendly slide decks. Theme: CSI (dark, crime-tape yellow, red, teal)."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from PIL import Image as PImage

def rgb(h): h = h.lstrip("#"); return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
TH = dict(bg="#121417", card="#1E232A", card2="#262C35", y="#FFD400", y2="#E6BE00", w="#F4F1EA", mute="#9AA3AD", r="#E63946", t="#2EC4B6", k="#121417",
          head="Impact", body="Calibri", mono="Courier New", num="Arial Black")
ART = "/home/claude/tybuild/art/"; IMG = "/home/claude/tybuild/img/"
FACTS = {
 1: "Edmond Locard set up one of the world's first police crime laboratories, in Lyon, France, in 1910.",
 2: "Koalas have fingerprints so similar to ours that, even under a microscope, they are hard to tell apart.",
 3: "'Chromatography' comes from Greek words meaning 'colour writing'.",
 4: "Wool shrinks in a hot wash because the tiny scales on its fibres lock together.",
 5: "Fake blood for films and forensic training is often made from syrup and food colouring, just like yours.",
 6: "Uncoiled, the DNA in just one of your cells would stretch about 2 metres.",
 7: "Footprints found at Laetoli in Tanzania were left by human ancestors about 3.6 million years ago.",
 8: "Iodine turns starch blue-black because iodine slots inside the coiled starch molecule.",
 9: "DNA profiling was invented by Professor Alec Jeffreys in England in 1984.",
 10: "A jury in an Irish criminal trial has 12 members.",
}

class Deck:
    def __init__(s):
        s.prs = Presentation(); s.prs.slide_width = Inches(13.333); s.prs.slide_height = Inches(7.5)
        s.W, s.H = s.prs.slide_width, s.prs.slide_height
    def slide(s, bg=None):
        sl = s.prs.slides.add_slide(s.prs.slide_layouts[6])
        s.rect(sl, 0, 0, s.W, s.H, bg or TH["bg"]); return sl
    def rect(s, sl, x, y, w, h, col, shape=MSO_SHAPE.RECTANGLE, line=None, lw=2, rot=0, adj=None, dash=False):
        sh = sl.shapes.add_shape(shape, int(x), int(y), int(w), int(h))
        if col is None: sh.fill.background()
        else: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(col)
        if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        else: sh.line.fill.background()
        if dash: sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        sh.shadow.inherit = False; sh.rotation = rot
        if adj is not None: sh.adjustments[0] = adj
        return sh
    def text(s, sl, x, y, w, h, t, size, col="#F4F1EA", font=None, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, rot=0, spacing=None):
        tb = sl.shapes.add_textbox(int(x), int(y), int(w), int(h)); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = Inches(0.02)
        lines = t if isinstance(t, list) else [t]
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
            if spacing: p.space_after = Pt(spacing)
            r = p.add_run(); r.text = ln; f = r.font; f.size = Pt(size); f.bold = bold; f.color.rgb = rgb(col); f.name = font or TH["body"]
        tb.rotation = rot; return tb
    def shape_text(s, sh, t, size, col, font=None, bold=False, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE):
        tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = Inches(0.12)
        p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = t
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = rgb(col); r.font.name = font or TH["body"]
    def pic(s, sl, path, x, y, w=None, h=None, rot=0):
        p = sl.shapes.add_picture(path, int(x), int(y), int(w) if w else None, int(h) if h else None); p.rotation = rot; return p

    # ---- shared chrome ----
    def chrome(s, sl, L, title, tag=None, tagcol=None, n=None):
        s.pic(sl, ART + "whorl_bg.png", s.W - Inches(5.6), s.H - Inches(5.2), w=Inches(7))
        pill = s.rect(sl, Inches(0.6), Inches(0.38), Inches(3.3), Inches(0.42), tagcol or TH["r"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.5)
        s.shape_text(pill, tag or ("CASE 02  ·  LESSON %02d" % L["n"]), 13, TH["k"] if (tagcol or TH["r"]) in (TH["y"], TH["t"]) else TH["w"], TH["mono"], True)
        s.text(sl, Inches(0.55), Inches(0.85), Inches(12.2), Inches(1.1), title.upper(), 44 if len(title) < 30 else 36, TH["y"], TH["head"], anchor=MSO_ANCHOR.MIDDLE)
        s.rect(sl, Inches(0.6), Inches(1.95), Inches(1.4), Inches(0.08), TH["y"])
        s.text(sl, s.W - Inches(3.3), s.H - Inches(0.5), Inches(2.8), Inches(0.35), "FIOS LEARNING · TY SCIENCE", 10, TH["mute"], TH["mono"], align=PP_ALIGN.RIGHT)
        if n: s.text(sl, Inches(0.6), s.H - Inches(0.5), Inches(1), Inches(0.35), "%02d" % n, 10, TH["mute"], TH["mono"])

    def num_card(s, sl, x, y, w, h, i, txt, size, top=None):
        s.rect(sl, x, y, w, h, TH["card"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.08)
        s.rect(sl, x, y, w, Inches(0.09), top or [TH["y"], TH["t"], TH["r"]][i % 3])
        c = s.rect(sl, x + Inches(0.25), y + Inches(0.35), Inches(0.62), Inches(0.62), [TH["y"], TH["t"], TH["r"]][i % 3], MSO_SHAPE.OVAL)
        s.shape_text(c, str(i + 1), 20, TH["k"], TH["num"], True)
        s.text(sl, x + Inches(0.25), y + Inches(1.15), w - Inches(0.5), h - Inches(1.3), txt, size, TH["w"])

    def chips(s, sl, x, y, w, items, size=22, gap=0.16, colors=None):
        hrow = Inches(0.2 + size / 72 * 1.25 * max(1, 1 + len(max(items, key=len)) // int(w / Inches(1) * 72 / size * 1.9 + 1)))
        for i, t in enumerate(items):
            lines = 1 + len(t) // max(1, int((w - Inches(1)) / Inches(1) * 72 / size * 1.9))
            h = Inches(0.28 + lines * size / 72 * 1.3)
            s.rect(sl, x, y, w, h, TH["card"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.18)
            col = (colors or [TH["y"], TH["t"], TH["r"]])[i % 3]
            s.rect(sl, x, y, Inches(0.12), h, col)
            s.text(sl, x + Inches(0.35), y + Inches(0.08), w - Inches(0.5), h - Inches(0.1), t, size, TH["w"], anchor=MSO_ANCHOR.MIDDLE)
            y += h + Inches(gap)
        return y

    def polaroid(s, sl, img, x, y, maxw, maxh, rot=-2, label="EVIDENCE"):
        iw, ih = PImage.open(img).size; sc = min((maxw - Inches(0.4)) / iw, (maxh - Inches(0.9)) / ih); pw, ph = int(iw * sc), int(ih * sc)
        fw, fh = pw + Inches(0.4), ph + Inches(0.9)
        fx, fy = x + (maxw - fw) // 2, y + (maxh - fh) // 2
        s.rect(sl, fx, fy, fw, fh, "#FFFFFF", rot=rot)
        p = s.pic(sl, img, fx + Inches(0.2), fy + Inches(0.2), w=pw, rot=rot)
        s.text(sl, fx, fy + fh - Inches(0.62), fw, Inches(0.5), label, 16, "#333333", TH["mono"], True, PP_ALIGN.CENTER, rot=rot)
        tp = s.rect(sl, fx + fw // 2 - Inches(0.8), fy - Inches(0.18), Inches(1.6), Inches(0.4), TH["y"], rot=rot + 4); tp.fill.fore_color.brightness = 0

# ---------------- slide types ----------------
def t_title(D, L, modname, case):
    sl = D.slide()
    D.pic(sl, ART + "whorl_red.png", D.W - Inches(7.5), Inches(-1.2), w=Inches(9))
    D.pic(sl, ART + "tape.png", Inches(-1.0), Inches(0.35), w=Inches(15.5), rot=-3)
    D.pic(sl, ART + "csi_L%02d.png" % L["n"], D.W - Inches(5.3), Inches(1.9), w=Inches(4.6))
    tri = D.rect(sl, Inches(0.7), Inches(1.75), Inches(1.15), Inches(1.0), TH["y"], MSO_SHAPE.ISOSCELES_TRIANGLE)
    D.shape_text(tri, str(L["n"]), 26 if L["n"] < 10 else 19, TH["k"], TH["num"], True, anchor=MSO_ANCHOR.BOTTOM)
    tri.text_frame.margin_left = tri.text_frame.margin_right = 0; tri.text_frame.word_wrap = False
    D.text(sl, Inches(2.05), Inches(2.0), Inches(6), Inches(0.6), "EPISODE %02d OF 10" % L["n"], 20, TH["y"], TH["mono"], True)
    tl = L["title"].upper(); size = 80 if len(tl) <= 14 else (64 if len(tl) <= 20 else 50)
    D.text(sl, Inches(0.65), Inches(2.85), Inches(7.2), Inches(2.4), tl, size, TH["w"], TH["head"], anchor=MSO_ANCHOR.TOP)
    D.text(sl, Inches(0.7), Inches(5.25), Inches(7.6), Inches(1.2), L["hook"], 22, TH["y"])
    D.rect(sl, 0, D.H - Inches(0.62), D.W, Inches(0.62), "#0B0C0E")
    D.text(sl, Inches(0.7), D.H - Inches(0.52), Inches(12), Inches(0.4), "CSI: FORENSIC SCIENCE   ·   " + case.upper() + "   ·   FIOS LEARNING TY SCIENCE", 12, TH["mute"], TH["mono"], True)
    sl.notes_slide.notes_text_frame.text = "Hook: " + L["hook"]

def t_mission(D, L, d, n):
    sl = D.slide(); D.chrome(sl, L, "Your mission", "MISSION BRIEFING", TH["t"], n)
    k = len(d["b"]); gap = Inches(0.3); w = (D.W - Inches(1.2) - gap * (k - 1)) // k
    for i, b in enumerate(d["b"]):
        D.num_card(sl, Inches(0.6) + i * (w + gap), Inches(2.5), w, Inches(3.9), i, b, 28)
    D.text(sl, Inches(0.6), Inches(6.55), Inches(10), Inches(0.4), "By the end of this lesson you'll be able to do all three.", 16, TH["mute"])

def t_starter(D, L, d, n, mins):
    sl = D.slide(); D.chrome(sl, L, d["t"], "STARTER", TH["t"], n)
    bs = [b for b in d["b"] if not b.startswith("Lesson ")]
    qs = [b for b in bs if b.endswith("?")]
    big = qs[-1] if qs else bs[0]; rest = [b for b in bs if b != big]
    D.text(sl, Inches(0.6), Inches(2.4), Inches(9.6), Inches(1.7), big, 40, TH["w"], TH["body"], True)
    y = Inches(4.3)
    for b in rest:
        D.rect(sl, Inches(0.62), y + Inches(0.16), Inches(0.14), Inches(0.14), TH["y"], MSO_SHAPE.OVAL)
        D.text(sl, Inches(0.95), y, Inches(9.3), Inches(0.55), b, 22, "#C9CED4"); y += Inches(0.55)
    c = D.rect(sl, D.W - Inches(2.7), Inches(2.4), Inches(2.0), Inches(2.0), TH["r"], MSO_SHAPE.OVAL)
    D.shape_text(c, "%d MIN" % mins, 30, TH["w"], TH["head"])
    p = D.rect(sl, D.W - Inches(3.05), Inches(4.7), Inches(2.7), Inches(0.5), TH["y"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.5)
    D.shape_text(p, "THINK · PAIR · SHARE", 14, TH["k"], TH["mono"], True)

def t_cards(D, L, d, n):
    sl = D.slide(); D.chrome(sl, L, d["t"], None, None, n)
    b = d["b"]; k = len(b)
    if k <= 4:
        gap = Inches(0.3); w = (D.W - Inches(1.2) - gap * (k - 1)) // k
        size = 28 if k <= 3 else 24
        if max(len(x) for x in b) > 70: size -= 3
        for i, t in enumerate(b): D.num_card(sl, Inches(0.6) + i * (w + gap), Inches(2.45), w, Inches(4.0), i, t, size)
    else:
        cols = 2 if k <= 6 else 2; rows = (k + 1) // 2; gap = Inches(0.22)
        w = (D.W - Inches(1.2) - gap) // 2; h = (Inches(4.55) - gap * (rows - 1)) // rows
        for i, t in enumerate(b):
            x = Inches(0.6) + (i % 2) * (w + gap); y = Inches(2.35) + (i // 2) * (h + gap)
            D.rect(sl, x, y, w, h, TH["card"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12)
            c = D.rect(sl, x + Inches(0.2), y + (h - Inches(0.55)) // 2, Inches(0.55), Inches(0.55), [TH["y"], TH["t"], TH["r"]][i % 3], MSO_SHAPE.OVAL)
            D.shape_text(c, str(i + 1), 16, TH["k"], TH["num"], True)
            import re; t2 = re.sub(r"^\d+[.\s]\s*", "", t)
            D.text(sl, x + Inches(0.95), y, w - Inches(1.1), h, t2, 21 if k > 6 else 23, TH["w"], anchor=MSO_ANCHOR.MIDDLE)

def t_image(D, L, d, n, label="EVIDENCE"):
    sl = D.slide(); D.chrome(sl, L, d["t"], None, None, n)
    iw, ih = PImage.open(IMG + d["img"] + ".png").size; wide = iw / ih > 1.9
    if wide:
        D.polaroid(sl, IMG + d["img"] + ".png", Inches(0.6), Inches(2.15), D.W - Inches(1.2), Inches(3.25), -1, label)
        k = len(d["b"]); gap = Inches(0.25); w = (D.W - Inches(1.2) - gap * (k - 1)) // k
        for i, t in enumerate(d["b"]):
            x = Inches(0.6) + i * (w + gap); y = Inches(5.55)
            D.rect(sl, x, y, w, Inches(1.35), TH["card"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12)
            D.rect(sl, x, y, Inches(0.12), Inches(1.35), [TH["y"], TH["t"], TH["r"]][i % 3])
            D.text(sl, x + Inches(0.3), y, w - Inches(0.45), Inches(1.35), t, 20 if len(t) < 60 else 17, TH["w"], anchor=MSO_ANCHOR.MIDDLE)
    else:
        D.chips(sl, Inches(0.6), Inches(2.4), Inches(5.6), d["b"], 23)
        D.polaroid(sl, IMG + d["img"] + ".png", Inches(6.5), Inches(2.2), Inches(6.4), Inches(4.9), -2.5, label)

def t_lab(D, L, d, n, mins):
    sl = D.slide(); D.chrome(sl, L, d["t"].replace("Activity: ", "").replace("Activity", "Lab time"), "LAB TIME", TH["y"], n)
    sl.shapes[-6] if False else None
    y = Inches(2.35)
    for i, b in enumerate(d["b"]):
        c = D.rect(sl, Inches(0.6), y, Inches(0.62), Inches(0.62), TH["y"], MSO_SHAPE.OVAL); D.shape_text(c, str(i + 1), 18, TH["k"], TH["num"], True)
        lines = 1 + len(b) // 44
        sz = 26 if len(d["b"]) <= 4 else 22
        D.text(sl, Inches(1.45), y + Inches(0.02), Inches(7.1), Inches(0.5 * lines + 0.2), b, sz, TH["w"], anchor=MSO_ANCHOR.TOP)
        y += Inches((0.5 if sz == 26 else 0.42) * lines + 0.35)
    c = D.rect(sl, D.W - Inches(3.6), Inches(2.3), Inches(1.6), Inches(1.6), TH["y"], MSO_SHAPE.OVAL); D.shape_text(c, "%d MIN" % mins, 26, TH["k"], TH["head"])
    s = D.rect(sl, D.W - Inches(4.35), Inches(4.2), Inches(3.75), Inches(2.4), TH["r"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.08)
    D.text(sl, D.W - Inches(4.15), Inches(4.3), Inches(3.4), Inches(0.5), "STAY SAFE", 22, TH["w"], TH["head"])
    sf = L["safety"][0]
    if sf.startswith("None beyond"): sf = "Listen to every team, and question the evidence, not the people."
    D.text(sl, D.W - Inches(4.15), Inches(4.85), Inches(3.4), Inches(1.7), sf, 16, TH["w"])

def t_case(D, L, d, n):
    sl = D.slide(); D.chrome(sl, L, d["t"].replace("Case update: ", "").replace("Case update", "Case update"), "CASE UPDATE", TH["r"], n)
    st = D.rect(sl, D.W - Inches(4.3), Inches(0.5), Inches(3.6), Inches(0.9), None, line=TH["r"], lw=4, rot=-7)
    D.shape_text(st, "CASE UPDATE", 30, TH["r"], TH["head"])
    has = bool(d.get("img")); w = Inches(5.6) if has else Inches(3.7)
    x0, y0 = Inches(0.6), Inches(2.4)
    for i, b in enumerate(d["b"]):
        if has: x, y, ww, hh = x0, y0 + i * Inches(1.45), w, Inches(1.25)
        else: x, y, ww, hh = x0 + (i % 3) * Inches(4.05), y0 + (i // 3) * Inches(2.25), w, Inches(1.95)
        sh = D.rect(sl, x, y, ww, hh, "#FFE45C" if i % 2 == 0 else "#FFF3A6", rot=(-1.5 if i % 2 == 0 else 1.5))
        D.rect(sl, x + ww // 2 - Inches(0.12), y - Inches(0.1), Inches(0.24), Inches(0.24), TH["r"], MSO_SHAPE.OVAL)
        D.text(sl, x + Inches(0.2), y + Inches(0.1), ww - Inches(0.4), hh - Inches(0.2), b, 22 if has else 24, TH["k"], anchor=MSO_ANCHOR.MIDDLE, rot=(-1.5 if i % 2 == 0 else 1.5))
    if has: D.polaroid(sl, IMG + d["img"] + ".png", Inches(6.6), Inches(2.1), Inches(6.3), Inches(5.0), 2, "EVIDENCE")

def t_fact(D, L, n):
    sl = D.slide(TH["y"])
    D.text(sl, D.W - Inches(5.2), Inches(-1.3), Inches(5), Inches(9), "?", 480, TH["y2"], TH["head"], align=PP_ALIGN.RIGHT)
    D.text(sl, Inches(0.8), Inches(0.9), Inches(10), Inches(1.4), "DID YOU KNOW?", 72, TH["k"], TH["head"])
    D.rect(sl, Inches(0.85), Inches(2.35), Inches(2.0), Inches(0.12), TH["k"])
    D.text(sl, Inches(0.8), Inches(2.8), Inches(9.0), Inches(3.4), FACTS[L["n"]], 38, TH["k"], TH["body"], True)
    D.text(sl, Inches(0.8), D.H - Inches(0.7), Inches(9), Inches(0.4), "CASE 02 · LESSON %02d · FORENSIC FACT FILE" % L["n"], 13, "#5a4a00", TH["mono"], True)

def t_exit(D, L, d, n):
    sl = D.slide(); D.chrome(sl, L, "Exit ticket", "BEFORE YOU GO", TH["t"], n)
    x, y, w, h = Inches(0.9), Inches(2.4), D.W - Inches(1.8), Inches(4.3)
    D.rect(sl, x, y, w, h, TH["w"], MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.06)
    for cy in (y + h // 2,):
        D.rect(sl, x - Inches(0.3), cy - Inches(0.3), Inches(0.6), Inches(0.6), TH["bg"], MSO_SHAPE.OVAL)
        D.rect(sl, x + w - Inches(0.3), cy - Inches(0.3), Inches(0.6), Inches(0.6), TH["bg"], MSO_SHAPE.OVAL)
    stub = Inches(2.6)
    ln = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, int(x + stub), int(y + Inches(0.3)), int(x + stub), int(y + h - Inches(0.3)))
    ln.line.color.rgb = rgb("#9AA3AD"); ln.line.width = Pt(2.5); ln.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    D.text(sl, x + Inches(0.2), y + Inches(0.5), stub - Inches(0.4), Inches(3.3), ["EXIT", "TICKET"], 54, TH["r"], TH["head"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    D.text(sl, x + Inches(0.2), y + h - Inches(0.75), stub - Inches(0.4), Inches(0.4), "ADMIT ONE · LESSON %02d" % L["n"], 11, "#555555", TH["mono"], True, PP_ALIGN.CENTER)
    yy = y + Inches(0.45)
    for i, q in enumerate(d["b"]):
        c = D.rect(sl, x + stub + Inches(0.4), yy, Inches(0.6), Inches(0.6), TH["k"], MSO_SHAPE.OVAL); D.shape_text(c, str(i + 1), 18, TH["y"], TH["num"], True)
        D.text(sl, x + stub + Inches(1.2), yy - Inches(0.02), w - stub - Inches(1.5), Inches(1.1), q, 24, TH["k"], anchor=MSO_ANCHOR.TOP)
        yy += Inches(1.2)

def t_next(D, L, nxt, n, case):
    sl = D.slide()
    D.pic(sl, ART + "tape.png", Inches(-1.0), D.H - Inches(1.4), w=Inches(15.5), rot=2)
    if nxt:
        D.text(sl, Inches(0.8), Inches(1.0), Inches(11), Inches(0.6), "NEXT TIME ON CSI: BALLYFIOS", 24, TH["y"], TH["mono"], True)
        D.text(sl, Inches(0.75), Inches(1.7), Inches(8.2), Inches(2.4), nxt["title"].upper(), 66, TH["w"], TH["head"])
        D.text(sl, Inches(0.8), Inches(4.2), Inches(8.0), Inches(1.2), nxt["hook"], 24, "#C9CED4")
        D.pic(sl, ART + "csi_L%02d.png" % nxt["n"], D.W - Inches(4.6), Inches(1.0), w=Inches(3.8))
    else:
        D.text(sl, Inches(0.8), Inches(1.2), Inches(11), Inches(2.0), "CASE CLOSED", 110, TH["y"], TH["head"])
        D.text(sl, Inches(0.8), Inches(3.4), Inches(8.5), Inches(1.5), "Great detective work. Add your Case File and reflection to your TY portfolio.", 28, TH["w"])
        st = D.rect(sl, D.W - Inches(4.6), Inches(1.4), Inches(3.8), Inches(1.6), None, line=TH["r"], lw=6, rot=-10)
        D.shape_text(st, "SOLVED", 54, TH["r"], TH["head"])

def phase(L, *names):
    for m, p, w in L["plan"]:
        if any(p.startswith(n) for n in names): return "%s (%d min): %s" % (p, m, w)
    return ""

def note_for(L, kind, d, extra=""):
    if kind == "starter": base = phase(L, "Starter")
    elif kind == "mission": base = "Read the mission aloud. Success criteria: " + " / ".join(L["success"])
    elif kind == "lab": base = phase(L, "Activity", "Prepare", "Court") + " Safety: " + " ".join(L["safety"])
    elif kind == "case": base = phase(L, "Case update", "Careers", "Verdict")
    elif kind == "exit": base = phase(L, "Plenary", "Reflection", "Case update and plenary") + " Homework or portfolio: " + L["homework"]
    elif kind == "fact": base = "Fact slide: read it out and ask the class if it surprises them. Useful as a brain break between teaching and the practical."
    else: base = phase(L, "Teach")
    return ((extra + "\n\n") if extra else "") + "LESSON PLAN: " + base

def slides(L, path, modname, nxt=None, case="The Case of the Vanishing Trophy"):
    D = Deck(); t_title(D, L, modname, case)
    D.prs.slides[0].notes_slide.notes_text_frame.text = "Hook: " + L["hook"] + "\n\nBEFORE THE LESSON: " + " ".join(L["prep"]) + "\n\nLEARNING INTENTIONS: " + " / ".join(L["intentions"])
    plan = {p: m for m, p, _ in L["plan"]}
    starter_m = L["plan"][0][0]; act_m = next((m for m, p, _ in L["plan"] if p.startswith("Activity") or p in ("Court", "Prepare")), 25)
    acts = [m for m, p, _ in L["plan"] if p.startswith("Activity") or p in ("Court", "Prepare")] or [25]; ai = 0
    n = 2; fact_done = False
    for i, d in enumerate(L["slides"]):
        t = d["t"]; tl = t.lower()
        if i == 0: t_starter(D, L, d, n, starter_m); kind = "starter"
        elif tl == "learning intentions": t_mission(D, L, d, n); kind = "mission"
        elif tl.startswith("exit ticket") or tl in ("plenary",) or (i == len(L["slides"]) - 1): t_exit(D, L, d, n); kind = "exit"
        elif tl.startswith("case update") or tl.startswith("meet the suspects"): t_case(D, L, d, n); kind = "case"
        elif tl.startswith("activity") or tl.startswith("plan your case") or tl.startswith("in court"):
            t_lab(D, L, d, n, acts[min(ai, len(acts) - 1)]); ai += 1; kind = "lab"
        elif d.get("img"): t_image(D, L, d, n); kind = "teach"
        else: t_cards(D, L, d, n); kind = "teach"
        D.prs.slides[-1].notes_slide.notes_text_frame.text = note_for(L, kind, d, d.get("notes", ""))
        n += 1
        if i == 2 and not fact_done:
            t_fact(D, L, n); D.prs.slides[-1].notes_slide.notes_text_frame.text = note_for(L, "fact", None); n += 1; fact_done = True
    t_next(D, L, nxt, n, case)
    D.prs.slides[-1].notes_slide.notes_text_frame.text = ("Teaser for next lesson: " + nxt["title"] + ". Remind students to bring their Case File.") if nxt else "Read the epilogue from the answer key, then hand out certificates."
    D.prs.core_properties.title = "Lesson %d: %s" % (L["n"], L["title"]); D.prs.core_properties.author = "FIOS Learning"
    D.prs.save(path)
