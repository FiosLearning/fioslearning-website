#!/usr/bin/env python3
"""Make the student copy of every Biology activity and practical sheet: biology/f/Activity-02.pdf -> Activity-02-student.pdf.

The last page of each sheet is the "Teacher page" (expected results and answers). The student copy is the same sheet without it,
with the page numbers corrected. site.js links to the copy in the student view. Run this again after changing any of the sheets.
Needs: pip install pypdf reportlab
"""
import glob, io, os, re
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "biology", "f")
sheets = [p for p in sorted(glob.glob(F + "/Activity-*.pdf") + glob.glob(F + "/Practical-*.pdf")) if re.search(r"-\d+\.pdf$", p)]
for p in sheets:
    r = PdfReader(p)
    text = [pg.extract_text() for pg in r.pages]
    at = [i for i, t in enumerate(text) if "Teacher page" in t]
    if at != [len(text) - 1]:
        raise SystemExit("%s: expected the teacher page to be the last page only, found %s" % (p, at))
    w, n = PdfWriter(), len(text) - 1
    for i in range(n):
        pg = w.add_page(r.pages[i])
        W, H = float(pg.mediabox.width), float(pg.mediabox.height)
        b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H))
        prac = "Practical" in p                                               # the two kinds of sheet have different footers
        x, right, size, base = (540, 555.6, 6.6, 825.9) if prac else (548, 558.4, 5.6, 826.3)
        c.setFillGray(1); c.rect(x, H - 829, 20, 11, stroke=0, fill=1)         # cover the old "1/3" in the footer
        c.setFillGray(.35); c.setFont("Helvetica", size); c.drawRightString(right, H - base, ("%d / %d" if prac else "%d/%d") % (i + 1, n))
        c.save(); b.seek(0); pg.merge_page(PdfReader(b).pages[0])
        pg.compress_content_streams()
    w.add_metadata({"/Title": "FIOS Biology %s (student copy)" % os.path.basename(p)[:-4].replace("-", " "), "/Author": "FIOS Learning"})
    w.write(p[:-4] + "-student.pdf")
print(len(sheets), "student copies made")
