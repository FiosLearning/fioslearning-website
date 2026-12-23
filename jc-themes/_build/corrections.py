"""Corrections to the department's planning documents, applied as the site is built.

The source Word and PowerPoint files are never changed. Each entry replaces wording from those files on the
site, in the PDFs and in the slides. The build stops if an entry no longer matches anything, so that a
correction already made in a source document is taken out of this list.
"""
import re

ALL = ("scheme", "master", "pack") + tuple("slides%02d" % n for n in range(1, 13))
# (where, wording in the source, corrected wording). where: a document, or None for every document.
TEXT = [
    # safety
    (None, "two sealed jars with a thermometer in each –", "two vacuum flasks or insulated jars with a thermometer in each, plugged loosely with cotton wool so that gas can escape (never sealed) –"),
    (None, "Resistors (e.g. 10 Ω, 20 Ω, 50 Ω), low-voltage supply fixed at 3–6 V, ammeter,", "Resistors (e.g. 47 Ω, 100 Ω, 220 Ω, rated 0.25 W or more), low-voltage supply fixed at 3 V, milliammeter (or ammeter that reads mA),"),
    (None, "Resistors (10, 20, 50 Ω), meters", "Resistors (47, 100, 220 Ω, 0.25 W or more), milliammeter, voltmeter"),
    (None, "Two jars with thermometers, germinating", "Two vacuum flasks or insulated jars with thermometers, cotton wool, germinating"),
    (None, "V = I × R. Components may warm; switch off between readings.", "V = I × R. At 3 V a 47 Ω resistor gives off about 0.2 W. Lower values or a higher voltage can overheat a small resistor (10 Ω at 6 V gives off 3.6 W). Components may warm; switch off between readings."),
    (None, "Test the pH of three household liquids safely at home (no tasting).", "With an adult, test the pH of three of these at home: lemon juice, vinegar, milk, tap water, or a pinch of bread soda in water. Do not taste or mix them, and never test bleach or any cleaning product. No pH paper? Predict acid, neutral or alkali instead."),
    # Assessment Task (Circular 0062/2026)
    ("master", "Related to CBA 2 learning outcomes; 10% of the SEC grade (per scheme).", "Not completed by third years in 2026/27 or 2027/28; the final examination carries 100% of the marks (Circular 0062/2026). Check the current circular for later groups."),
    ("scheme", "Lesson 9 falls after the CBA 2 window, so treat it as Assessment Task and exam preparation.", "Lesson 9 falls after the CBA 2 window, so treat it as exam preparation."),
    (None, "so treat it as Assessment Task and examination preparation.", "so treat it as examination preparation."),
    (None, "note a limitation. Assessment Task/exam practice.", "note a limitation. Exam practice."),
    ("scheme", "The Assessment Task follows the second CBA. The four descriptors are", "Third years in 2026/27 and 2027/28 do not complete an Assessment Task, and the final examination carries 100% of the marks (Circular 0062/2026). The four CBA descriptors are"),
    ("scheme", "for the June examination and the Assessment Task.", "for the June examination."),
    ("scheme", "give a manageable revision programme alongside the Assessment Task.", "give a manageable revision programme."),
    # science and working
    (None, "(e.g. 35 cm after distraction)", "(e.g. 28 cm after distraction)"),
    (None, "you used last year (Unit 1)", "you used in Unit 1"),
    (None, "Start with 100 tokens for the producer; at each step pass only 10% to the next level (the rest is “lost” as heat, movement and waste).", "Give the producer 1,000 energy units (100 tokens worth 10 units each). At each step pass on only 10%: 100 units, then 10, then 1 (use a paper slip for the last one). The rest is “lost” as heat, movement and waste."),
    (None, "E = m × g × h = 2 × 10 × 1.5 = 30 J.", "Exit question: E = m × g × h = 0.5 × 10 × 2 = 10 J. Homework: 2 × 10 × 1.5 = 30 J."),
    (None, "Calculate the power of a 60 W bulb over 2 s of use (energy).", "Calculate the energy used by a 60 W bulb in 2 s."),
    (None, "Group number tells you how many atoms combine (valency).", "The group number helps you find the valency (combining power): groups 1 to 4 have valency 1, 2, 3 and 4; groups 5, 6 and 7 have valency 3, 2 and 1 (8 minus the group number); group 8 is 0."),
    (None, "Acid + alkali → salt + water. Use small quantities.", "Acid + alkali → salt + water. In the demo, bicarbonate and vinegar also give off carbon dioxide, so expect fizzing: acid + carbonate → salt + water + carbon dioxide. Add it slowly in an open container. Use small quantities."),
    (None, "Why does the hottest bottle not produce the most gas?", "Why might the hottest bottle not produce the most gas?"),
    (None, "(cool = slow, 45 °C = fastest, higher = less)", "(cool = slow, about 35 °C = fast, 45 °C = similar or a little less, higher = much less)"),
    (None, "Speed = distance ÷ time = 20 ÷ 15 = 1.3 m/s.", "Exit question: speed = distance ÷ time = 1.5 ÷ 0.75 = 2 m/s. Homework: 20 ÷ 15 = 1.3 m/s."),
    (None, "a = 4 ÷ 2 = 2 m/s².", "Exit question: a = 3 ÷ 2 = 1.5 m/s². Homework: 4 ÷ 2 = 2 m/s²."),
    (None, "Rotate through the stations (8 minutes each).", "Rotate through the five stations (6 minutes each)."),
    (None, "Role cards for a scientist, a rural resident, a satellite company, a policymaker and a taxpayer.", "Role cards (Resource Pack R13) for a climate scientist, a rural resident, a space-technology company, a policymaker, an environmental campaigner and a taxpayer."),
    # wording that belongs in the planning document only
    ("scheme", "This lesson addresses CW10 (sustainability of materials), which the original scheme did not tag to this unit.", "This lesson addresses CW10 (sustainability of materials)."),
    ("slides02", "This lesson addresses CW10 (sustainability of materials), which the original scheme did not tag to this unit.", "This lesson addresses CW10 (sustainability of materials)."),
    ("scheme", "this lesson addresses (see Section 5).", "this lesson addresses."),
    # data sheets
    ("pack", "140+", "270+"),
    ("pack", "\x00369", "370"),
]
PACING = ("starter and steps 1–2 (set-up and data collection). Period 2 (58 min): steps 3–4 (analysis, graph or write-up) and plenary.",
          "starter and steps 1–2 (planning and teacher sign-off). Period 2 (58 min): steps 3–4 (data collection, graph and evaluation) and plenary.")
# Minutes for the four steps where the even split did not fit what the step asks for.
TIMES = {(1, 1): (20, 4, 10, 10), (1, 2): (16, 10, 12, 6), (1, 3): (6, 22, 8, 8), (2, 3): (22, 4, 10, 8), (4, 4): (14, 10, 10, 10),
         (4, 8): (7, 20, 9, 8), (5, 1): (16, 12, 8, 8), (5, 5): (8, 20, 10, 6), (6, 9): (8, 21, 8, 7), (9, 1): (26, 6, 4, 8),
         (9, 8): (31, 4, 5, 4), (10, 7): (21, 9, 7, 7), (12, 2): (6, 18, 10, 10)}
SEASON = {9: "September–October: indoor; no constraints.", 10: "October–December: indoor; no constraints."}

used = set()


def fix(text, where):
    for i, (w, old, new) in enumerate(TEXT):
        if w not in (None, where):
            continue
        if old.startswith("\x00"):  # the whole cell must match
            if text.strip() == old[1:]:
                used.add(i)
                text = new
        elif old in text:
            used.add(i)
            text = text.replace(old, new)
    return text


def _fix_paragraph(p, where):
    runs = p.runs
    old = "".join(r.text for r in runs)
    new = fix(old, where)
    if new != old:
        runs[0].text = new
        for r in runs[1:]:
            r.text = ""


def document(path, where):
    """Open a Word file with the corrections applied (in memory only)."""
    import docx
    from docx.text.paragraph import Paragraph
    from docx.oxml.ns import qn
    d = docx.Document(path)
    for p in d.element.body.iter(qn("w:p")):
        _fix_paragraph(Paragraph(p, d), where)
    return d


def units(us):
    """Corrections that depend on the unit or lesson."""
    for u in us:
        if u["n"] in SEASON:
            u["supports"] = [[k, SEASON[u["n"]] if k == "Seasonal planning" else v] for k, v in u["supports"]]
        for l in u["lessons"]:
            c = l["card"]
            key = (u["n"], l["n"])
            if key == (1, 10):
                assert PACING[0] in c["Pacing"]
                c["Pacing"] = c["Pacing"].replace(*PACING)
            for k, mins in enumerate(TIMES.get(key, ()), 1):
                c["Lesson flow"], n = re.subn(r"(?m)^(\s*%d\.\s*\()~\d+ min\)" % k, r"\g<1>~%d min)" % mins, c["Lesson flow"])
                assert n == 1, (key, k)
    return us


def slides(p, un):
    """Apply the corrections to a slide deck, notes included."""
    where, timed = "slides%02d" % un, set()
    for s in p.slides:
        shapes = [x for x in s.shapes if x.has_text_frame]
        for x in shapes:
            for q in x.text_frame.paragraphs:
                if q.runs:
                    _fix_paragraph(q, where)
        if s.has_notes_slide:
            for q in s.notes_slide.notes_text_frame.paragraphs:
                if q.runs:
                    _fix_paragraph(q, where)
                    if un == 1 and PACING[0] in q.text:
                        q.runs[0].text = q.text.replace(*PACING)
                        for r in q.runs[1:]:
                            r.text = ""
        texts = [x.text_frame.text.strip() for x in shapes]
        m = next((re.match(r"Lesson (\d+) ·", t) for t in texts if re.match(r"Lesson (\d+) ·", t)), None)
        if "Active learning" not in texts or not m or (un, int(m.group(1))) not in TIMES:
            continue
        ln = int(m.group(1))
        for x in shapes:
            if re.fullmatch(r"~\d+ min", x.text_frame.text.strip()):
                num = next(y for y in shapes if re.fullmatch(r"\d", y.text_frame.text.strip()) and abs(y.top - x.top) < 100000)
                k = int(num.text_frame.text)
                x.text_frame.paragraphs[0].runs[0].text = "~%d min" % TIMES[(un, ln)][k - 1]
                timed.add((ln, k))
    want = {(ln, k) for (n, ln) in TIMES if n == un for k in (1, 2, 3, 4)}
    assert timed == want, (un, want - timed)


def check():
    left = [TEXT[i][:2] for i in range(len(TEXT)) if i not in used]
    if left:
        raise SystemExit("Corrections that no longer match the source documents: %s" % left)
