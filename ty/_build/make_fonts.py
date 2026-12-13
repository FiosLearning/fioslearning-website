# Makes static Source Sans 3 weights (needed by reportlab) from the variable font.
# Usage: python3 make_fonts.py /path/to/SourceSans3[wght].ttf /path/to/SourceSans3-Italic[wght].ttf
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
out = "/home/claude/tybuild/fonts/"; os.makedirs(out, exist_ok=True)
for n, w, src in [("Reg", 400, 1), ("Semi", 600, 1), ("Bold", 700, 1), ("Black", 900, 1), ("Ital", 400, 2)]:
    f = TTFont(sys.argv[src]); instancer.instantiateVariableFont(f, {"wght": w}, inplace=True)
    for rec in f["name"].names:
        if rec.nameID in (1, 4, 16, 17, 21, 22): rec.string = "FiosSS " + n
        if rec.nameID == 6: rec.string = "FiosSS-" + n
        if rec.nameID == 2: rec.string = "Regular"
    if "STAT" in f: del f["STAT"]
    f.save(out + "SS3-%s.ttf" % n)
