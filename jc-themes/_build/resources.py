"""Teacher and student resources for JC Science by Theme.

Called from build.py. For every lesson it makes a lesson plan (PDF), a student activity sheet (PDF) and the
lesson's own slides (PPTX, cut from the unit deck). For every unit it makes a lesson-plan booklet, a student
booklet, revision notes, a retrieval quiz with answers, and a technician and preparation list (all PDF).

Revision notes and quiz questions come from the matching chapters of the FIOS Junior Cycle Science site
(jc/data.json), so they stay in step with that site. PDFs are drawn by headless Chromium (render_pdf.js),
and a PDF is only redrawn when its HTML changes.
"""
import copy, hashlib, html, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, ".."))
CACHE = os.path.join(HERE, ".cache")
JC = os.path.join(OUT, "..", "jc", "data.json")


def e(s):
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- shared print stylesheet
CSS = """
@page{size:A4;margin:14mm 14mm 16mm}
*{box-sizing:border-box}
body{margin:0;font:10.5pt/1.42 'Source Sans 3',Arial,sans-serif;color:#1d2a20}
h1,h2,h3{font-family:Sora,Arial,sans-serif;font-weight:700;margin:0;line-height:1.2}
.band{color:#fff;border-radius:10px;padding:12px 16px;margin-bottom:10px;display:flex;justify-content:space-between;gap:12px;align-items:flex-end}
.band .k{font-size:8.5pt;font-weight:700;text-transform:uppercase;letter-spacing:.06em;opacity:.9}
.band h1{font-size:17pt;margin-top:2px}
.band .r{font-size:8.5pt;text-align:right;opacity:.92;white-space:nowrap}
.meta{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:9pt;color:#5c6a5f;margin:0 0 8px}
.meta b{color:#1d2a20}
h2{font-size:11pt;margin:10px 0 4px;color:var(--c)}
h3{font-size:10pt;margin:8px 0 3px}
p{margin:0 0 5px}
ul,ol{margin:0 0 6px;padding-left:18px}
li{margin:1px 0}
.box{border:1.2px solid #cfc9b6;border-radius:8px;padding:7px 10px;margin:0 0 7px;break-inside:avoid}
.soft{background:#f7f5ee}
.care{border-color:#c0392b;background:#fdecea}
.ans{border-color:#2b3f8c;background:#eef1fb}
.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
table{border-collapse:collapse;width:100%;font-size:9.5pt;margin:0 0 6px}
th,td{border:1px solid #cfc9b6;padding:4px 6px;text-align:left;vertical-align:top}
th{background:#efece1;font-family:Sora,Arial,sans-serif;font-size:8.5pt}
td.t{white-space:nowrap;width:1%;font-weight:700;color:#5c6a5f}
tr.star td{background:#fff4d1}
.lines div{border-bottom:1px solid #b8b2a0;height:7.5mm}
.grid td{height:7mm}
.tick{display:inline-block;width:11px;height:11px;border:1.3px solid #1d2a20;border-radius:2px;margin-right:6px;vertical-align:-1px}
.chips span{display:inline-block;border:1px solid #cfc9b6;border-radius:6px;padding:0 6px;margin:0 4px 3px 0;font-size:9pt;background:#fff}
.pb{break-before:page}
.kwt td:first-child{font-weight:700;width:30%}
.q{margin:0 0 6px;break-inside:avoid}
.q .o{display:flex;flex-wrap:wrap;gap:2px 16px;margin:2px 0 0 16px;font-size:9.5pt}
.small{font-size:8.5pt;color:#5c6a5f}
.big{font-size:12pt;line-height:1.5}
.starter{font-style:italic;color:#4a574d;margin:5px 0 0}
.write td{height:8mm}
.tw{margin:0 0 6px}
"""
# Static (not variable) font files, so Chromium embeds real fonts rather than bulky Type 3 outlines.
FD = "file://" + os.path.join(HERE, "fonts") + "/"
FONTS = "<style>" + "".join("@font-face{font-family:'%s';src:url(%s%s) format('woff2');font-weight:%s;font-style:%s}" % x for x in [
    ("Source Sans 3", FD, "source-sans-3-latin-400-normal.woff2", 400, "normal"), ("Source Sans 3", FD, "source-sans-3-latin-400-italic.woff2", 400, "italic"),
    ("Source Sans 3", FD, "source-sans-3-latin-600-normal.woff2", 600, "normal"), ("Source Sans 3", FD, "source-sans-3-latin-700-normal.woff2", 700, "normal"),
    ("Sora", FD, "sora-latin-700-normal.woff2", 700, "normal"), ("Sora", FD, "sora-latin-800-normal.woff2", 800, "normal")]) + "</style>"


def doc(title, colour, body, foot):
    return ('<!DOCTYPE html><html lang="en-IE"><head><meta charset="utf-8"><title>%s</title><meta name="foot" content="%s">%s<style>:root{--c:%s}%s</style></head><body>%s</body></html>') % (e(title), e(foot), FONTS, colour, CSS, body)


def band(colour, kicker, title, right=""):
    return '<div class="band" style="background:%s"><div><div class="k">%s</div><h1>%s</h1></div><div class="r">%s</div></div>' % (colour, e(kicker), e(title), right)


# ---------------------------------------------------------------- lesson pieces
def flow_rows(text):
    rows = []
    for line in [x.strip() for x in text.split("\n") if x.strip()]:
        m = re.match(r"(Starter|Plenary):\s*(?:\((\d+ min)\)\s*)?(.*)", line)
        if m:
            rows.append((m.group(2) or ("~8 min" if m.group(1) == "Plenary" else ""), m.group(1), m.group(3), False))
            continue
        m = re.match(r"★ Active learning:\s*(.*)", line)
        if m:
            rows.append(("", "★ Active learning", m.group(1), True))
            continue
        m = re.match(r"(\d+)\.\s*\((~?\d+ min)\)\s*(.*)", line)
        if m:
            rows.append((m.group(2), "Step " + m.group(1), m.group(3), False))
            continue
        m = re.match(r"(.+?)\s*\((\d+ min)\)\s*(★)?:\s*(.*)", line)  # Period 2 plan lines
        if m:
            rows.append((m.group(2), m.group(1) + (" ★" if m.group(3) else ""), m.group(4), bool(m.group(3))))
            continue
        rows.append(("", "", line, False))
    return rows


def flow_table(text, clean):
    h = "<table><tbody>"
    for t, stage, what, star in flow_rows(text):
        h += '<tr%s><td class="t">%s</td><td class="t">%s</td><td>%s</td></tr>' % (' class="star"' if star else "", e(t), e(stage), e(clean(what)))
    return h + "</tbody></table>"


def plenary(card):
    m = re.search(r"^Plenary:\s*(.*)$", card.get("Lesson flow", ""), re.M)
    q = m.group(1).strip() if m else ""
    return re.sub(r"^Exit (ticket|question):\s*", "", q, flags=re.I)


def steps(card):
    return [r[2] for r in flow_rows(card.get("Lesson flow", "")) if r[1].startswith("Step")]


def is_practical(card):
    m = re.search(r"★ Active learning:.*", card.get("Lesson flow", ""))
    s = m.group(0).lower() if m else ""
    return any(k in s for k in ("practical", "investigation", "fieldwork", "test", "microscopy", "circuit", "survey", "measurement"))


def outcomes_text(codes, OUTCOMES):
    return "".join('<li><b>%s</b> %s</li>' % (e(c), e(OUTCOMES.get(c, {}).get("text", ""))) for c in codes)


def lesson_plan_body(u, l, colour, clean, OUTCOMES):
    c = l["card"]
    outs = [x.strip() for x in c.get("Outcomes", "").split(",") if x.strip()]
    sc = [x.strip().lstrip("•").strip() for x in c.get("Success criteria", "").split("\n") if x.strip()]
    b = band(colour, "%s · Unit %d · Lesson %d · Week %d" % (u["year"], u["n"], l["n"], l["week"]), l["title"], "Lesson plan<br>%s" % e(u["title"]))
    b += '<div class="box soft"><b>Learning intention:</b> %s</div>' % e(clean(c.get("Learning intention", "")))
    b += '<div class="two"><div class="box"><h3>Success criteria</h3><ul>%s</ul></div><div class="box"><h3>Learning outcomes</h3><ul class="small">%s</ul></div></div>' % ("".join("<li>%s</li>" % e(x) for x in sc), outcomes_text(outs, OUTCOMES))
    b += '<div class="box"><b>Key words:</b> %s<br><b>Pacing:</b> %s</div>' % (e(c.get("Key words", "")), e(clean(c.get("Pacing", ""))))
    b += '<div class="two"><div class="box"><h3>Prepare beforehand</h3><p>%s</p></div><div class="box"><h3>Equipment and materials</h3><p>%s</p></div></div>' % (e(clean(c.get("Prepare beforehand", ""))), "<br>".join(e(clean(x)) for x in c.get("Equipment / materials", "").split("\n")))
    b += "<h2>Lesson flow</h2>" + flow_table(c.get("Lesson flow", ""), clean)
    if c.get("Teacher note"):
        b += '<div class="box"><h3>Teacher note: the science and common misconceptions</h3><p>%s</p></div>' % e(clean(c["Teacher note"]))
    if c.get("Expected results / model answer"):
        b += '<div class="box ans"><h3>Expected results and model answer</h3><p>%s</p></div>' % e(clean(c["Expected results / model answer"]))
    saf = '<div class="box%s"><h3>Safety and inclusion</h3><p>%s</p>%s<p class="small">☐ Risk assessment checked &nbsp; ☐ Equipment counted &nbsp; ☐ Practical trialled</p></div>' % (
        " care" if c.get("Care") else "", e(clean(c.get("Safety / inclusion", ""))), ("<p><b>Care:</b> %s</p>" % e(clean(c["Care"]))) if c.get("Care") else "")
    b += saf
    ss = [x for x in c.get("Support / Stretch", "").split("\n") if x.strip()]
    b += '<div class="two"><div class="box"><h3>Evidence of learning</h3><p>%s</p><h3>Homework (optional)</h3><p>%s</p></div><div class="box"><h3>Support and stretch</h3>%s</div></div>' % (
        e(clean(c.get("Evidence of learning", ""))), e(clean(c.get("Homework (optional)", ""))), "".join("<p>%s</p>" % e(clean(x)) for x in ss))
    if c.get("Period 2 plan"):
        b += '<div class="box soft"><h3>Period 2 plan: consolidate and extend (58 min)</h3>%s</div>' % flow_table(c["Period 2 plan"], clean)
    return b


def student_sheet_body(u, l, colour, clean):
    c = l["card"]
    sc = [x.strip().lstrip("•").strip() for x in c.get("Success criteria", "").split("\n") if x.strip()]
    m = re.search(r"★ Active learning:\s*(.*?)\s*(\([^()]*(\([^()]*\))?[^()]*\))?\s*$", c.get("Lesson flow", ""), re.M)
    task = m.group(1) if m else ""
    b = band(colour, "Unit %d · %s · Lesson %d" % (u["n"], u["title"], l["n"]), l["title"], "Student sheet")
    b += '<p class="meta"><span>Name: ______________________________</span><span>Class: __________</span><span>Date: ____________</span></p>'
    b += '<div class="box soft"><b>Today I am learning to:</b> %s</div>' % e(clean(c.get("Learning intention", "")))
    b += '<div class="two"><div class="box"><h3>I can… (tick at the end of the lesson)</h3>%s</div><div class="box"><h3>Key words</h3><div class="chips">%s</div></div></div>' % (
        "".join('<p><span class="tick"></span>%s</p>' % e(re.sub(r"^I can\s*", "", x)) for x in sc), "".join("<span>%s</span>" % e(w.strip()) for w in c.get("Key words", "").split(",") if w.strip()))
    b += '<h2>★ %s</h2>' % e(task)
    st = steps(c)
    if st:
        b += "<ol>%s</ol>" % "".join("<li>%s</li>" % e(clean(x)) for x in st)
    b += '<div class="box care" style="background:#fff7f5"><b>Stay safe:</b> %s</div>' % e(clean(c.get("Safety / inclusion", "")))
    if is_practical(c):
        b += '<h3>My prediction (and why)</h3><div class="lines"><div></div><div></div></div>'
        b += '<h3>Results</h3><table class="grid"><thead><tr><th>What I changed or observed (unit)</th><th>Trial 1</th><th>Trial 2</th><th>Trial 3</th><th>Mean / notes</th></tr></thead><tbody>%s</tbody></table>' % ("<tr><td></td><td></td><td></td><td></td><td></td></tr>" * 4)
        b += '<h3>Conclusion: claim, evidence, reasoning</h3><p class="small">Claim: the answer to the question is… · Evidence: my results show… (two numbers with units) · Reasoning: this happens because…</p><div class="lines"><div></div><div></div><div></div></div>'
        b += '<h3>One limitation and one improvement</h3><div class="lines"><div></div><div></div></div>'
    else:
        b += '<h3>My notes, diagram or answers</h3><div class="box" style="height:58mm"></div>'
        b += '<h3>What I learned</h3><div class="lines"><div></div><div></div><div></div></div>'
    q = plenary(c)
    if q:
        b += '<div class="box soft" style="margin-top:8px"><b>Exit question:</b> %s<div class="lines"><div></div><div></div></div></div>' % e(clean(q))
    hw = c.get("Homework (optional)", "")
    if hw:
        b += '<p class="small"><b>Homework (optional):</b> %s</p>' % e(clean(hw))
    return b


# ---------------------------------------------------------------- unit documents
def load_jc():
    with open(JC, encoding="utf-8") as f:
        return {c["n"]: c for c in json.load(f)["chapters"]}


def glossary(chapters):
    g = {}
    for c in chapters.values():
        for k in c["kw"]:
            g.setdefault(k[0].lower().strip(), (k[0], k[1]))
    return g


def sense(unit, w):
    """(full, simple) meaning when a word needs a different one from the first chapter that defines it."""
    from definitions import SENSES
    w = w.lower().strip()
    return SENSES.get((unit, w)) or SENSES.get((None, w))


def find_def(g, w, unit=None):
    from definitions import DEFS
    if sense(unit, w):
        return sense(unit, w)[0]
    lo = {k.lower(): v for k, v in DEFS.items()}
    w = w.lower().strip()
    for cand in (w, w.rstrip("s"), w + "s", w.rstrip("es")):
        if cand in g:
            return g[cand][1]
    return lo.get(w, "")


def revision_body(u, colour, slugs, chapters, clean):
    g = glossary(chapters)
    b = band(colour, "%s · Unit %d · %s" % (u["year"], u["n"], u["timing"]), u["title"], "Revision notes")
    b += '<div class="box soft">%s</div>' % e(u["overview"])
    b += "<h2>My “I can” checklist</h2><table><thead><tr><th>Lesson</th><th>I can…</th><th>✓</th></tr></thead><tbody>"
    for l in u["lessons"]:
        sc = [re.sub(r"^I can\s*", "", x.strip().lstrip("•").strip()) for x in l["card"].get("Success criteria", "").split("\n") if x.strip()]
        b += '<tr><td class="t">%d. %s</td><td>%s</td><td style="width:8mm"></td></tr>' % (l["n"], e(l["title"]), "<br>".join(e(x) for x in sc))
    b += "</tbody></table>"
    words, seen = [], set()
    for l in u["lessons"]:
        for w in l["card"].get("Key words", "").split(","):
            w = w.strip()
            if w and w.lower() not in seen:
                seen.add(w.lower())
                words.append(w)
    defined = [(w, find_def(g, w, u["n"])) for w in words]
    b += '<h2>Key words for this unit</h2><table class="kwt"><tbody>%s</tbody></table>' % "".join("<tr><td>%s</td><td>%s</td></tr>" % (e(w), e(d) if d else '<span class="small">Write your own definition: ____________________________________________</span>') for w, d in defined)
    for s in slugs:
        n = int(s.split("-")[0])
        c = chapters.get(n)
        if not c:
            continue
        b += '<div class="pb"></div>' if s == slugs[0] else ""
        b += '<h2>Chapter %d: %s</h2>' % (n, e(c["t"]))
        b += '<div class="box"><h3>What you need to know</h3><ul>%s</ul></div>' % "".join("<li>%s</li>" % e(x) for x in c["lo"])
        if c.get("cf"):
            b += '<div class="box soft"><h3>Don’t mix these up</h3>%s</div>' % "".join('<p><b>%s:</b> %s <i>(%s)</i></p>' % (e(x[0]), e(x[1]), e(x[2])) for x in c["cf"])
        b += '<table class="kwt"><thead><tr><th>Key word</th><th>Meaning</th></tr></thead><tbody>%s</tbody></table>' % "".join("<tr><td>%s</td><td>%s</td></tr>" % (e(k[0]), e(k[1])) for k in c["kw"])
    return b


def quiz_body(u, colour, slugs, chapters, answers=True):
    pool = []
    for s in slugs:
        c = chapters.get(int(s.split("-")[0]))
        if c:
            qs = [q for q in c["q"] if q.get("o")]
            mc = [q for q in qs if len(q["o"]) > 2]
            pool.append(mc + [q for q in qs if len(q["o"]) <= 2])
    from quiz_fixes import EXTRA_QUESTIONS, prepare
    pool = prepare(u["n"], pool)
    picked, i = list(EXTRA_QUESTIONS.get(u["n"], [])), 0
    while len(picked) < 20 and any(pool):
        p = pool[i % len(pool)]
        if p:
            # take every third question so the quiz spreads across the chapter
            q = p.pop(0)
            picked.append(q)
        i += 1
    b = band(colour, "%s · Unit %d" % (u["year"], u["n"]), u["title"], "Retrieval quiz")
    b += '<p class="meta"><span>Name: ______________________________</span><span>Class: __________</span><span>Score: ____ / %d</span></p>' % len(picked)
    b += '<p class="small">%s</p>' % ("Circle the best answer. Use it as a low-stakes starter, a homework or a revision check. Answers are on the last page." if answers else "Circle the best answer. Check your answers with your teacher, or try the self-marking quizzes on the FIOS Junior Cycle Science chapter pages.")
    L = "ABCD"
    for k, q in enumerate(picked, 1):
        b += '<div class="q"><b>%d.</b> %s<div class="o">%s</div></div>' % (k, e(q["q"]), "".join("<span>%s&nbsp;&nbsp;%s</span>" % (L[j], e(o)) for j, o in enumerate(q["o"])))
    if not answers:
        return b, len(picked)
    b += '<div class="pb"></div>' + band(colour, "Teacher copy · Unit %d" % u["n"], "Quiz answers", "")
    b += "<table><thead><tr><th>Q</th><th>Answer</th></tr></thead><tbody>%s</tbody></table>" % "".join("<tr><td class=\"t\">%d</td><td>%s&nbsp;&nbsp;%s</td></tr>" % (k, L[q["a"]], e(q["o"][q["a"]])) for k, q in enumerate(picked, 1))
    b += '<p class="small">Questions come from the quizzes on the matching FIOS Junior Cycle Science chapters.</p>'
    return b, len(picked)


def prep_body(u, colour, clean):
    b = band(colour, "%s · Unit %d · for the technician and teacher" % (u["year"], u["n"]), u["title"], "Preparation list")
    b += '<p class="small">Planning basis: 24 students in six groups of four. Check every practical against your school’s safety statement, chemical procedures and risk assessments. Warm water means about 40–45 °C from a jug filled by the teacher, never boiling.</p>'
    b += "<table><thead><tr><th>Week</th><th>Lesson</th><th>Prepare beforehand</th><th>Equipment and materials</th><th>Safety</th><th>Ready</th></tr></thead><tbody>"
    for l in u["lessons"]:
        c = l["card"]
        saf = clean(c.get("Safety / inclusion", "")) + (("  Care: " + clean(c["Care"])) if c.get("Care") else "")
        b += '<tr%s><td class="t">%d</td><td><b>%d. %s</b></td><td>%s</td><td>%s</td><td>%s</td><td style="width:9mm"></td></tr>' % (
            ' style="background:#fdecea"' if c.get("Care") else "", l["week"], l["n"], e(l["title"]), e(clean(c.get("Prepare beforehand", ""))), "<br>".join(e(clean(x)) for x in c.get("Equipment / materials", "").split("\n")), e(saf))
    return b + "</tbody></table>"


# ---------------------------------------------------------------- slides per lesson
def split_slides(src, dst_dir, n_unit):
    from pptx import Presentation
    p = Presentation(src)
    starts = []
    for i, s in enumerate(p.slides):
        t = " ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        m = re.match(r"\s*Lesson (\d+):", t)
        if m and i and not any(x[1] == int(m.group(1)) for x in starts):
            starts.append((i, int(m.group(1))))
        if t.strip().startswith("End of unit"):
            end_i = i
    total = len(p.slides)
    out = {}
    for k, (i, ln) in enumerate(starts):
        j = starts[k + 1][0] if k + 1 < len(starts) else end_i
        keep = set(range(i, j))
        q = Presentation(src)
        lst = q.slides._sldIdLst
        for idx, sid in reversed(list(enumerate(list(lst)))):
            if idx not in keep:
                q.part.drop_rel(sid.rId)
                lst.remove(sid)
        dst = os.path.join(dst_dir, "L%02d-slides.pptx" % ln)
        q.save(dst)
        out[ln] = (dst, len(keep))
    return out


# ---------------------------------------------------------------- PDF rendering
def render(jobs):
    """jobs: list of (html, pdf_path). Draws only the PDFs whose HTML has changed."""
    os.makedirs(CACHE, exist_ok=True)
    todo = []
    for h, pdf in jobs:
        key = hashlib.sha1(h.encode()).hexdigest()
        stamp = os.path.join(CACHE, hashlib.sha1(pdf.encode()).hexdigest())
        if os.path.exists(pdf) and os.path.exists(stamp) and open(stamp).read() == key:
            continue
        src = os.path.join(CACHE, key + ".html")
        with open(src, "w", encoding="utf-8") as f:
            f.write(h)
        todo.append({"html": src, "pdf": pdf, "stamp": stamp, "key": key})
    if todo:
        lst = os.path.join(CACHE, "jobs.json")
        with open(lst, "w") as f:
            json.dump(todo, f)
        subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), lst], check=True)
        for t in todo:
            with open(t["stamp"], "w") as f:
                f.write(t["key"])
            os.remove(t["html"])
    return len(todo)


def pages(pdf):
    from pypdf import PdfReader
    return len(PdfReader(pdf).pages)


# ---------------------------------------------------------------- everything for one unit
def make_unit(u, colour, slugs, clean, OUTCOMES, unit_slides_src):
    chapters = load_jc()
    d = os.path.join(OUT, "files", "unit-%02d" % u["n"])
    os.makedirs(d, exist_ok=True)
    jobs, info = [], {"lessons": {}, "unit": []}
    plans, sheets = [], []
    for l in u["lessons"]:
        pb = lesson_plan_body(u, l, colour, clean, OUTCOMES)
        sb = student_sheet_body(u, l, colour, clean)
        plans.append(pb)
        sheets.append(sb)
        lp = os.path.join(d, "L%02d-lesson-plan.pdf" % l["n"])
        ss = os.path.join(d, "L%02d-student-sheet.pdf" % l["n"])
        jobs.append((doc("Lesson plan: %s" % l["title"], colour, pb, "Unit %d · Lesson %d · Lesson plan" % (u["n"], l["n"])), lp))
        jobs.append((doc("Student sheet: %s" % l["title"], colour, sb, "Unit %d · Lesson %d · Student sheet" % (u["n"], l["n"])), ss))
        info["lessons"][l["n"]] = {"plan": lp, "sheet": ss}
    unit_docs = [
        ("lesson-plans.pdf", "All lesson plans", "📘", "Every lesson plan for the unit in one booklet", doc("Lesson plans: " + u["title"], colour, '<div class="pb"></div>'.join(plans), "Unit %d · Lesson plans" % u["n"])),
        ("student-booklet.pdf", "Student booklet", "📗", "Every student sheet for the unit, ready to photocopy", doc("Student booklet: " + u["title"], colour, '<div class="pb"></div>'.join(sheets), "Unit %d · Student booklet" % u["n"])),
        ("revision-notes.pdf", "Revision notes", "📝", "“I can” checklist, key words and what to know, by chapter", doc("Revision notes: " + u["title"], colour, revision_body(u, colour, slugs, chapters, clean), "Unit %d · Revision notes" % u["n"])),
    ]
    qb, nq = quiz_body(u, colour, slugs, chapters)
    unit_docs.append(("retrieval-quiz.pdf", "Retrieval quiz", "✅", "%d multiple-choice questions, answers on the last page" % nq, doc("Retrieval quiz: " + u["title"], colour, qb, "Unit %d · Retrieval quiz" % u["n"])))
    unit_docs.append(("preparation-list.pdf", "Technician and preparation list", "🧰", "What to prepare and gather for every lesson, week by week", doc("Preparation list: " + u["title"], colour, prep_body(u, colour, clean), "Unit %d · Preparation list" % u["n"])))
    for fn, title, ic, sub, h in unit_docs:
        jobs.append((h, os.path.join(d, fn)))
    sq = os.path.join(d, "retrieval-quiz-student.pdf")  # questions only, for the student page
    jobs.append((doc("Retrieval quiz: " + u["title"], colour, quiz_body(u, colour, slugs, chapters, answers=False)[0], "Unit %d · Retrieval quiz" % u["n"]), sq))
    info["student_quiz"] = sq
    n = render(jobs)
    for fn, title, ic, sub, h in unit_docs:
        info["unit"].append((os.path.join(d, fn), title, ic, sub))
    if unit_slides_src:
        for ln, (path, ns) in split_slides(unit_slides_src, d, u["n"]).items():
            info["lessons"][ln]["slides"] = (path, ns)
    return info, n
