from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image as PImage

GREEN = RGBColor(0x17, 0x3a, 0x24); GOLD = RGBColor(0xd9, 0xb4, 0x4a); CREAM = RGBColor(0xf7, 0xf5, 0xee)
INK = RGBColor(0x1d, 0x2a, 0x20); MUTED = RGBColor(0x5c, 0x6a, 0x5f); MOD = RGBColor(0x7a, 0x2e, 0x3a)
FONT = "Calibri"; IMG = "/home/claude/tybuild/img/"

def rect(sl, x, y, w, h, col, shape=MSO_SHAPE.RECTANGLE):
    s = sl.shapes.add_shape(shape, x, y, w, h); s.fill.solid(); s.fill.fore_color.rgb = col; s.line.fill.background(); s.shadow.inherit = False; return s

def text(sl, x, y, w, h, t, size, col=INK, bold=False, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = t
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = col; r.font.name = FONT; return tb

def slides(L, path, modname):
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    W, H = prs.slide_width, prs.slide_height; blank = prs.slide_layouts[6]
    # title slide
    sl = prs.slides.add_slide(blank); rect(sl, 0, 0, W, H, GREEN); rect(sl, 0, H - Inches(0.35), W, Inches(0.35), GOLD)
    text(sl, Inches(0.8), Inches(0.6), Inches(11), Inches(0.5), "FIOS LEARNING · TY SCIENCE · " + modname.upper(), 16, GOLD, True)
    text(sl, Inches(0.8), Inches(2.0), Inches(11.5), Inches(1.0), "Lesson %d" % L["n"], 28, CREAM, False)
    text(sl, Inches(0.8), Inches(2.8), Inches(11.5), Inches(1.6), L["title"], 54, CREAM, True)
    text(sl, Inches(0.8), Inches(4.6), Inches(11), Inches(1.2), L["hook"], 22, RGBColor(0xd9, 0xe6, 0xdc))
    text(sl, Inches(0.8), Inches(6.3), Inches(8), Inches(0.5), "The Case of the Vanishing Trophy", 16, GOLD, True)
    sl.notes_slide.notes_text_frame.text = "Hook: " + L["hook"]
    for i, d in enumerate(L["slides"]):
        sl = prs.slides.add_slide(blank); rect(sl, 0, 0, W, H, CREAM)
        rect(sl, 0, 0, W, Inches(1.25), GREEN); rect(sl, 0, Inches(1.25), W, Inches(0.07), GOLD)
        text(sl, Inches(0.6), Inches(0.18), Inches(11.5), Inches(0.95), d["t"], 34, CREAM, True, MSO_ANCHOR.MIDDLE)
        text(sl, W - Inches(2.4), Inches(0.42), Inches(1.9), Inches(0.5), "Lesson %d" % L["n"], 14, GOLD, True, align=PP_ALIGN.RIGHT)
        has_img = bool(d.get("img")); wide = False
        if has_img:
            ip = IMG + d["img"] + ".png"; iw, ih = PImage.open(ip).size; wide = iw / ih > 1.9
        n = len(d["b"])
        size = 30 if n <= 4 else (27 if n <= 5 else 24)
        if has_img and not wide: size = min(size, 26)
        if wide: size = min(size, 24)
        bw = Inches(5.5) if (has_img and not wide) else Inches(12.0)
        rect(sl, Inches(0.6), Inches(1.75), Inches(0.09), Inches(0.62 * n * size / 30 + 0.2) if not wide else Inches(0.5 * n + 0.1), GOLD)
        tb = sl.shapes.add_textbox(Inches(0.9), Inches(1.65), bw, Inches(5.2)); tf = tb.text_frame; tf.word_wrap = True
        for j, b in enumerate(d["b"]):
            p = tf.paragraphs[0] if j == 0 else tf.add_paragraph(); p.space_after = Pt(14 if not wide else 8)
            r = p.add_run(); r.text = b; r.font.size = Pt(size); r.font.color.rgb = INK; r.font.name = FONT
        if has_img:
            if wide:
                top = Inches(1.75 + 0.52 * n + 0.3); maxw, maxh = Inches(11.6), H - top - Inches(0.7)
                sc = min(maxw / iw, maxh / ih); pw, ph = int(iw * sc), int(ih * sc)
                sl.shapes.add_picture(ip, (W - pw) // 2, top, pw, ph)
            else:
                maxw, maxh = Inches(6.6), Inches(5.0); sc = min(maxw / iw, maxh / ih); pw, ph = int(iw * sc), int(ih * sc)
                sl.shapes.add_picture(ip, W - Inches(0.5) - pw, Inches(1.65) + (maxh - ph) // 2, pw, ph)
        text(sl, Inches(0.6), H - Inches(0.5), Inches(8), Inches(0.35), "FIOS Learning · TY Science · " + modname, 11, MUTED)
        text(sl, W - Inches(1.6), H - Inches(0.5), Inches(1.0), Inches(0.35), str(i + 2), 11, MUTED, align=PP_ALIGN.RIGHT)
        if d.get("notes"): sl.notes_slide.notes_text_frame.text = d["notes"]
    prs.core_properties.title = "Lesson %d: %s" % (L["n"], L["title"]); prs.core_properties.author = "FIOS Learning"
    prs.save(path)
