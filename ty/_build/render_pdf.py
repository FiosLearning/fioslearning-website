from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                Flowable, KeepTogether, Image, PageBreak, CondPageBreak)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from PIL import Image as PImage

FD = "/home/claude/tybuild/fonts/"
for n, f in [("SS", "SS3-Reg.ttf"), ("SS-Semi", "SS3-Semi.ttf"), ("SS-Bold", "SS3-Bold.ttf"), ("SS-Black", "SS3-Black.ttf"), ("SS-It", "SS3-Ital.ttf")]:
    pdfmetrics.registerFont(TTFont(n, FD + f))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("SS", normal="SS", bold="SS-Bold", italic="SS-It", boldItalic="SS-Bold")

GREEN = colors.HexColor("#173a24"); GREEN2 = colors.HexColor("#2e7d32"); GOLD = colors.HexColor("#d9b44a")
CREAM = colors.HexColor("#f7f5ee"); INK = colors.HexColor("#1d2a20"); MUTED = colors.HexColor("#5c6a5f")
LINE = colors.HexColor("#cfc9b6"); SOFT = colors.HexColor("#efece1"); MOD = colors.HexColor("#7a2e3a")
RED = colors.HexColor("#9b1c24"); AMBER = colors.HexColor("#fff4d1")
IMG = "/home/claude/tybuild/img/"

KIND_COL = {"Worksheet": colors.HexColor("#2e7d32"), "Activity": colors.HexColor("#b3541e"), "Lesson plan": colors.HexColor("#2b3f8c"),
            "Answer key": colors.HexColor("#7a2e3a"), "Teacher guide": colors.HexColor("#173a24"), "Case File": colors.HexColor("#7a2e3a"),
            "Equipment and preparation": colors.HexColor("#8a5a00"), "Safety notes": colors.HexColor("#9b1c24"),
            "Rubric and feedback": colors.HexColor("#2b3f8c"), "Portfolio reflection": colors.HexColor("#1f6b5c"), "Certificate": GOLD}

st = {}
def S(name, **kw):
    base = dict(fontName="SS", fontSize=11, leading=15, textColor=INK, spaceAfter=0)
    base.update(kw); st[name] = ParagraphStyle(name, **base); return st[name]
S("body"); S("small", fontSize=9.5, leading=12.5, textColor=MUTED); S("h1", fontName="SS-Black", fontSize=22, leading=26, textColor=GREEN)
S("h2", fontName="SS-Bold", fontSize=13.5, leading=17, textColor=GREEN, spaceBefore=9, spaceAfter=4)
S("h3", fontName="SS-Bold", fontSize=11.5, leading=15, textColor=INK, spaceBefore=4, spaceAfter=2)
S("cell", fontSize=10, leading=13); S("cellb", fontName="SS-Bold", fontSize=10, leading=13)
S("cellh", fontName="SS-Bold", fontSize=10, leading=13, textColor=colors.white)
S("q", fontSize=11, leading=15, leftIndent=16, firstLineIndent=-16, spaceBefore=6)
S("bul", fontSize=11, leading=15, leftIndent=12, firstLineIndent=-9, spaceBefore=1.5)
S("hook", fontName="SS-It", fontSize=11.5, leading=15, textColor=MUTED)
S("center", alignment=TA_CENTER)

def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def P(t, s="body"): return Paragraph(t, st[s])
def bullets(items, s="bul"): return [P("•&nbsp;&nbsp;" + esc(i), s) for i in items]

class Lines(Flowable):
    def __init__(self, n, w=None, gap=8.2*mm): super().__init__(); self.n = n; self.w = w; self.gap = gap
    def wrap(self, aw, ah): self.aw = self.w or aw; return self.aw, self.n * self.gap + 2
    def draw(self):
        c = self.canv; c.setStrokeColor(LINE); c.setLineWidth(0.6)
        for i in range(self.n): y = self.n*self.gap - (i+1)*self.gap + 2; c.line(16, y, self.aw, y)

class Box(Flowable):
    def __init__(self, label, h): super().__init__(); self.label = label; self.h = h
    def wrap(self, aw, ah): self.aw = aw if self.label else self.h; return self.aw, self.h
    def draw(self):
        c = self.canv; c.setStrokeColor(LINE if self.label else GREEN); c.setLineWidth(1); c.roundRect(0, 0, self.aw, self.h, 6, stroke=1, fill=0)
        if self.label: c.setFont("SS-Semi", 9.5); c.setFillColor(MUTED); c.drawString(8, self.h - 14, self.label)

class Circles(Flowable):
    def __init__(self, labels): super().__init__(); self.labels = labels
    def wrap(self, aw, ah): self.aw = aw; return aw, 62*mm
    def draw(self):
        c = self.canv; n = len(self.labels); w = self.aw / n; r = min(w/2 - 8, 24*mm)
        for i, l in enumerate(self.labels):
            cx = w*i + w/2; cy = 62*mm - r - 4
            c.setStrokeColor(INK); c.setLineWidth(1.2); c.circle(cx, cy, r)
            c.setFont("SS-Bold", 10.5); c.setFillColor(GREEN); c.drawCentredString(cx, cy - r - 13, l)
            c.setFont("SS", 9); c.setFillColor(MUTED); c.drawCentredString(cx, cy - r - 25, "Magnification: ______")

class Grid(Flowable):
    def __init__(self, h=80*mm): super().__init__(); self.h = h
    def wrap(self, aw, ah): self.aw = aw; return aw, self.h
    def draw(self):
        c = self.canv; s = 5*mm; c.setLineWidth(0.3); c.setStrokeColor(colors.HexColor("#d9e6dc"))
        x = 0
        while x <= self.aw + 0.1: c.line(x, 0, x, self.h); x += s
        y = 0
        while y <= self.h + 0.1: c.line(0, y, self.aw, y); y += s
        c.setStrokeColor(colors.HexColor("#9fbfa8")); c.setLineWidth(0.6)
        x = 0
        while x <= self.aw + 0.1: c.line(x, 0, x, self.h); x += s*2
        y = 0
        while y <= self.h + 0.1: c.line(0, y, self.aw, y); y += s*2

def img(name, width):
    p = IMG + name + ".png"; w, h = PImage.open(p).size
    return Image(p, width=width, height=width*h/w)

def tbl(cols, rows, widths=None, head=GREEN, minh=None, zebra=False, fs="cell"):
    data = [[P(esc(c), "cellh") for c in cols]] + [[P(esc(x), "cellb" if j == 0 else fs) for j, x in enumerate(r)] for r in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), head), ("GRID", (0, 0), (-1, -1), 0.6, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("LEFTPADDING", (0, 0), (-1, -1), 6)]
    if minh:
        t._argH = [None] + [minh]*len(rows)
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0: sty.append(("BACKGROUND", (0, i), (-1, i), SOFT))
    t.setStyle(TableStyle(sty)); return t

def callout(title, items, bg=AMBER, border=GOLD):
    inner = [P("<b>" + esc(title) + "</b>", "body")] + (bullets(items) if isinstance(items, list) else [P(esc(items))])
    t = Table([[inner]], colWidths=["100%"])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("BOX", (0, 0), (-1, -1), 1, border), ("LEFTPADDING", (0, 0), (-1, -1), 10),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    return t

def name_line():
    t = Table([[P("Name: ______________________________", "body"), P("Class: __________", "body"), P("Date: __________", "body")]], colWidths=["52%", "24%", "24%"])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 2)])); return t

class Pill(Flowable):
    def __init__(self, text, col): super().__init__(); self.text = text; self.col = col
    def wrap(self, aw, ah): self.w = pdfmetrics.stringWidth(self.text.upper(), "SS-Bold", 9) + 18; return self.w, 18
    def draw(self):
        c = self.canv; c.setFillColor(self.col); c.roundRect(0, 0, self.w, 17, 8.5, stroke=0, fill=1)
        c.setFillColor(colors.white if self.col != GOLD else INK); c.setFont("SS-Bold", 9); c.drawString(9, 5.2, self.text.upper())

def make_doc(path, kind, title, subtitle, story_fn, header_right, landscape_page=False, footer=None):
    size = landscape(A4) if landscape_page else A4
    W, H = size
    def on_page(c, d):
        c.saveState(); c.setFillColor(GREEN); c.rect(0, H - 17*mm, W, 17*mm, stroke=0, fill=1)
        c.setFillColor(GOLD); c.rect(0, H - 18.2*mm, W, 1.2*mm, stroke=0, fill=1)
        c.setFillColor(CREAM); c.setFont("SS-Black", 13); c.drawString(15*mm, H - 10.8*mm, "fios")
        c.setFont("SS-Semi", 13); c.drawString(15*mm + pdfmetrics.stringWidth("fios ", "SS-Black", 13), H - 10.8*mm, "learning")
        c.setFont("SS-Bold", 9); c.setFillColor(GOLD); c.drawString(15*mm + pdfmetrics.stringWidth("fios learning   ", "SS-Black", 13), H - 10.6*mm, "TY SCIENCE")
        c.setFillColor(CREAM); c.setFont("SS-Semi", 9.5); c.drawRightString(W - 15*mm, H - 10.6*mm, header_right)
        c.setFillColor(MUTED); c.setFont("SS", 8.5)
        c.drawString(15*mm, 9*mm, footer or "FIOS Learning · TY Science · Module 2: CSI Forensic Science · Free to print and use in class")
        c.drawRightString(W - 15*mm, 9*mm, "%s · page %d" % (kind, d.page)); c.restoreState()
    doc = BaseDocTemplate(path, pagesize=size, leftMargin=15*mm, rightMargin=15*mm, topMargin=24*mm, bottomMargin=16*mm,
                          title="%s: %s" % (kind, title), author="FIOS Learning", subject="TY Science")
    fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=on_page)])
    story = [Pill(kind, KIND_COL.get(kind, GREEN)), Spacer(1, 5), P(esc(title), "h1")]
    if subtitle: story += [Spacer(1, 3), P(esc(subtitle), "hook")]
    story += [Spacer(1, 8)]
    story += story_fn(doc.width)
    doc.build(story)
