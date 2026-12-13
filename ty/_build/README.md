# TY Science build scripts

Module 1 resources (PDFs and .pptx in `ty/csi/`) are generated from the lesson content in `m1_a.py` and `m1_b.py`.

To change a lesson: edit the content file, then run

    python3 make_fonts.py <SourceSans3[wght].ttf> <SourceSans3-Italic[wght].ttf>   # once
    python3 diagrams.py && python3 art.py
    python3 m1_extra.py   # builds everything for the CSI module

Paths at the top of the scripts assume the working folder `/home/claude/tybuild`; change them if you run this elsewhere.
Needs Python with reportlab, python-pptx, matplotlib, Pillow and fontTools.
