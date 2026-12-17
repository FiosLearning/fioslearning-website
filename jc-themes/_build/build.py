#!/usr/bin/env python3
"""Build the FIOS Junior Cycle Science by Theme site (jc-themes/) from the department's planning documents.

Usage:  python3 build.py "/path/to/Theme Approach"

Reads (from the source folder):
  Detailed_Scheme_to_Match_Themes.docx            lesson cards for all 12 units (version 2.3)
  Junior_Cycle_Science_Master_Programme_2026-27_UPDATED.docx   outcome map, equipment and chemicals
  Student_Resource_Pack.docx                       printable templates, data cards and rubrics
  Slides for Units/Slides_Unit_NN.pptx             teaching slides

Writes jc-themes/index.html, one page per unit, the planning pages and cleaned copies of the slides.

The site is public, so the build deliberately leaves out:
  - the Unit Assessments and Mark Schemes document (not read at all)
  - the school's name, its 2026-27 calendar dates, trial logs, sign-off boxes and the
    department's internal review appendices
"""
import html, json, os, re, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph
from pptx import Presentation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import resources

SRC = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/Theme Approach"
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE_URL = "https://fioslearning.github.io/fioslearning-website/jc-themes/"

# ---------------------------------------------------------------- unit look and links
UNITS_META = {
    1: ("🧪", "#2b3f8c", ["29-measurement-in-physics"]),
    2: ("🧱", "#9c4a1a", ["16-materials", "17-elements-compounds-and-mixtures", "18-solutions-crystals-and-solubility-curves", "19-separating-mixtures"]),
    3: ("🌿", "#2e6b30", ["03-the-cell", "14-ecology-and-habitat-study", "15-conservation-of-ecological-biodiversity"]),
    4: ("🌍", "#1d3557", ["37-space-and-the-origin-of-the-universe", "38-the-earth-sun-and-moon"]),
    5: ("⚡", "#8a5a00", ["33-energy-and-energy-conversions", "29-measurement-in-physics"]),
    6: ("⚗️", "#7a2e3a", ["25-structure-of-the-atom", "26-the-periodic-table-and-writing-chemical-formulas", "17-elements-compounds-and-mixtures", "27-metals-and-non-metals", "20-acids-and-bases", "21-chemical-reactions", "22-rates-of-reactions", "23-reactions-between-acids-and-bases", "24-energy-in-chemical-reactions", "28-sustainability"]),
    7: ("❤️", "#9b2f4b", ["04-the-digestive-system-and-nutrition", "05-the-circulatory-system", "06-the-respiratory-system", "07-respiration", "12-human-health", "13-microorganisms-viruses-bacteria-and-fungi"]),
    8: ("🐝", "#1f6f5c", ["14-ecology-and-habitat-study", "08-photosynthesis", "15-conservation-of-ecological-biodiversity", "39-the-water-cycle-carbon-cycle-and-climate-change"]),
    9: ("🚀", "#4a3c8c", ["29-measurement-in-physics", "30-density", "31-speed-displacement-velocity-and-acceleration", "32-forces", "36-a-technological-application-of-physics"]),
    10: ("💡", "#0f5e8a", ["34-current-electricity", "35-constructing-electrical-and-electronic-circuits", "36-a-technological-application-of-physics", "28-sustainability"]),
    11: ("🧬", "#6b3f7a", ["09-human-reproduction", "10-inheritance-and-variation", "11-evolution"]),
    12: ("🌡️", "#3d6b1f", ["39-the-water-cycle-carbon-cycle-and-climate-change", "28-sustainability", "15-conservation-of-ecological-biodiversity", "37-space-and-the-origin-of-the-universe"]),
}
STRAND_NAMES = {"NOS": "Nature of Science", "ES": "Earth & Space", "CW": "Chemical World", "PW": "Physical World", "BW": "Biological World"}
STRAND_CLASS = {"NOS": "ns", "ES": "es", "CW": "cw", "PW": "pw", "BW": "bw"}


def chapter_title(slug):
    """Chapter names come from the Junior Cycle Science site's own data file."""
    try:
        with open(os.path.join(OUT, "..", "jc", "data.json"), encoding="utf-8") as f:
            names = {c["n"]: c["t"] for c in json.load(f)["chapters"]}
        n = int(slug.split("-")[0])
        return "Ch %d: %s" % (n, names[n])
    except (OSError, KeyError, ValueError):
        return re.sub(r"^\d+-", "", slug).replace("-", " ").capitalize()


# ---------------------------------------------------------------- docx helpers
def blocks(d):
    for c in d.element.body.iterchildren():
        if c.tag.endswith("}p"):
            yield Paragraph(c, d)
        elif c.tag.endswith("}tbl"):
            yield Table(c, d)


def sty(p):
    return p.style.name if p.style is not None else ""


def rows(t, dedupe=True):
    out = []
    for r in t.rows:
        cells, prev = [], None
        for c in r.cells:
            if dedupe and c._tc is prev:
                continue
            prev = c._tc
            cells.append(c.text.strip())
        out.append(cells)
    return out


def e(s):
    return html.escape(str(s), quote=True)


def clean(s):
    """Remove internal references that do not belong on a public page."""
    s = re.sub(r"\s*\((?:see )?Audit §[^)]*\)", "", s)
    s = re.sub(r"\s*\(see Unit Assessments with Mark Schemes\)", "", s)
    s = s.replace("expected answer above", "expected answer on the card").replace("expected result above", "expected result on the card")
    s = s.replace("Also needed (added in this scheme):", "Also needed:")
    s = s.replace("Bailieborough Community School", "").replace("(BCS)", "")
    return s.strip()


def para(s):
    return e(clean(s))


def table_html(R, head=True, cls="t", write=False):
    h = '<div class="tw"><table class="%s%s">' % (cls, " write" if write else "")
    start = 0
    if head and R:
        h += "<thead><tr>" + "".join("<th>%s</th>" % e(c) for c in R[0]) + "</tr></thead>"
        start = 1
    h += "<tbody>"
    for r in R[start:]:
        h += "<tr>" + "".join("<td>%s</td>" % "<br>".join(e(clean(x)) for x in c.split("\n") if x.strip()) for c in r) + "</tr>"
    return h + "</tbody></table></div>"


def chip(code, href=None):
    m = re.match(r"([A-Z]+)(\d+)", code)
    cls = STRAND_CLASS.get(m.group(1), "") if m else ""
    if href:
        return '<a class="chip %s" href="%s" title="%s">%s</a>' % (cls, href, e(OUTCOMES.get(code, {}).get("text", "")), e(code))
    return '<span class="chip %s">%s</span>' % (cls, e(code))


# ---------------------------------------------------------------- parse the detailed scheme
def parse_scheme():
    d = docx.Document(os.path.join(SRC, "Detailed_Scheme_to_Match_Themes.docx"))
    units, u, mode, lesson, sub = [], None, None, None, None
    sections = {}  # generic capture of sections 1 and 5-11 by heading
    cur = None
    for b in blocks(d):
        if isinstance(b, Paragraph):
            s, t = sty(b), b.text.strip()
            if not t:
                continue
            if s == "Heading 1":
                m = re.match(r"Unit (\d+) – (.*)", t)
                if m:
                    u = dict(n=int(m.group(1)), title=m.group(2), paras=[], diagnostic=[], retrieval=[], supports=[], planner=[], lessons=[], review=[], end="", assess="")
                    units.append(u)
                    mode, cur = "head", None
                    continue
                u, mode = None, None
                cur = t
                sections[cur] = []
                continue
            if u is None:
                if cur is not None:
                    sections[cur].append(("p", s, t))
                continue
            if s == "Heading 3":
                if t == "Before you start the unit":
                    mode = "before"
                elif t.startswith("Week-by-week"):
                    mode = "planner"
                elif t.startswith("Teacher review prompts"):
                    mode = "review"
                else:
                    mode = "skip"
                continue
            if s == "Heading 2":
                m = re.match(r"Week (\d+) \| Lesson (\d+): (.*)", t)
                lesson = dict(week=int(m.group(1)), n=int(m.group(2)), title=m.group(3), card={})
                u["lessons"].append(lesson)
                mode = "lesson"
                continue
            if mode == "head":
                u["paras"].append(t)
            elif mode == "before":
                if t.startswith("Diagnostic"):
                    sub = "diagnostic"
                elif t.startswith("Retrieval"):
                    sub = "retrieval"
                elif t.startswith("Suggested assessment"):
                    u["assess"] = t
                elif s == "List Paragraph":
                    u[sub].append(t)
            elif mode == "planner" and t.startswith("End of unit"):
                u["end"] = t.split(":", 1)[1].strip()
            elif mode == "review":
                u["review"].append(t)
        else:
            R = rows(b)
            if u is None:
                if cur is not None:
                    sections[cur].append(("t", "", R))
                continue
            if mode == "before":
                u["supports"] = R
            elif mode == "planner":
                u["planner"] = R
            elif mode == "lesson":
                for r in R:
                    if len(r) >= 2:
                        lesson["card"][r[0]] = r[1]
    for u in units:
        p = u["paras"]
        yr, timing, weeks = [x.strip() for x in p[0].split("|")][:3]
        u.update(year=yr, timing=timing, weeks=re.sub(r"\s*\(planned.*\)", "", weeks), overview=p[1])
        for x in p:
            if x.startswith("Strands:"):
                u["strands"] = x.split(":", 1)[1].split(".")[0].strip()
            if x.startswith("Outcomes addressed"):
                u["outcomes"] = [c.strip(" .") for c in x.split(":", 1)[1].split(",")]
    return units, sections


# ---------------------------------------------------------------- parse the master programme
def parse_master():
    d = docx.Document(os.path.join(SRC, "Junior_Cycle_Science_Master_Programme_2026-27_UPDATED.docx"))
    sec, h3, out = None, None, {}
    outcomes = {}
    for b in blocks(d):
        if isinstance(b, Paragraph):
            s, t = sty(b), b.text.strip()
            if not t:
                continue
            if s == "Heading 1":
                sec, h3 = t, None
                continue
            if s == "Heading 3":
                h3 = t
                out.setdefault((sec, h3), [])
                continue
            out.setdefault((sec, h3), []).append(("p", s, t))
        else:
            # the outcome map has merged year cells, so keep every column there
            R = rows(b, dedupe=not (sec or "").startswith("5."))
            out.setdefault((sec, h3), []).append(("t", "", R))
            if sec and sec.startswith("5.") and R and R[0][0] == "Code":
                for r in R[1:]:
                    # rows can have merged cells, so read from the ends
                    code, text = r[0], r[1]
                    outcomes[code] = dict(text=text, strand=h3, y1=r[2] if len(r) > 4 else "", y2=r[3] if len(r) > 5 else "", y3=r[-2] if len(r) > 3 else "", flag=r[-1])
    return out, outcomes


def section_html(items, skip_p=()):
    h, inlist = "", False
    for kind, s, x in items:
        if kind == "p":
            if any(x.startswith(k) for k in skip_p):
                continue
            if s in ("List Paragraph", "List Bullet"):
                if not inlist:
                    h += "<ul>"
                    inlist = True
                h += "<li>%s</li>" % para(x)
                continue
            if inlist:
                h += "</ul>"
                inlist = False
            h += "<p>%s</p>" % para(x)
        else:
            if inlist:
                h += "</ul>"
                inlist = False
            h += table_html(x)
    if inlist:
        h += "</ul>"
    return h


# ---------------------------------------------------------------- page chrome
LOGO = '<svg viewBox="0 0 64 64" width="34" height="34" aria-hidden="true"><rect width="64" height="64" rx="15" fill="#16324F"/><path d="M25 52V27c0-8.5 5.2-13.5 13-13.5" fill="none" stroke="#FFD166" stroke-width="6.5" stroke-linecap="round"/><path d="M37.5 13.5C41 6.5 49 4.8 55 6.5c-.6 7-5.6 12.6-13 12.9-2.6.1-4.6-2.2-4.5-5.9z" fill="#8CC152"/><path d="M15 33.5h26" stroke="#4FC3C3" stroke-width="5.5" stroke-linecap="round"/><circle cx="48" cy="33.5" r="3.8" fill="#FFD166"/></svg>'
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='15' fill='%2316324F'/%3E%3Cpath d='M25 52V27c0-8.5 5.2-13.5 13-13.5' fill='none' stroke='%23FFD166' stroke-width='6.5' stroke-linecap='round'/%3E%3Cpath d='M37.5 13.5C41 6.5 49 4.8 55 6.5c-.6 7-5.6 12.6-13 12.9-2.6.1-4.6-2.2-4.5-5.9z' fill='%238CC152'/%3E%3Cpath d='M15 33.5h26' stroke='%234FC3C3' stroke-width='5.5' stroke-linecap='round'/%3E%3Ccircle cx='48' cy='33.5' r='3.8' fill='%23FFD166'/%3E%3C/svg%3E"
NAV = [("units", "Units", ""), ("outcomes", "Outcomes", "outcomes/"), ("practicals", "Practicals & equipment", "practicals/"), ("teaching", "Teaching & assessment", "teaching/"), ("resources", "Resource sheets", "resources/")]


def page(path, title, desc, body, on="", depth=1):
    up = "../" * depth
    root = "../" * (depth - 1)
    links = "".join('<a href="%s%s"%s>%s</a>' % (root, href if href else "#units" if depth == 1 else "", ' class="on"' if k == on else "", t) for k, t, href in NAV)
    links = links.replace('href=""', 'href="./#units"')
    url = BASE_URL + path.replace("index.html", "")
    doc = f"""<!DOCTYPE html>
<html lang="en-IE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#173a24">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="FIOS Learning">
<meta property="og:locale" content="en_IE">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://fioslearning.github.io/fioslearning-website/brand/fios-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}themes.css">
</head>
<body>
<nav class="nav" aria-label="Main"><div class="wrap bar">
  <a class="back" href="{up}"><span aria-hidden="true">←</span><span class="t">Subjects</span></a>
  <a class="brand" href="{root or './'}" aria-label="FIOS Learning, Junior Cycle Science by Theme home">{LOGO}<span class="bw">fios learning</span><span class="tag">JC Science by Theme</span></a>
  <button class="menu-b" id="menu-b" type="button" aria-expanded="false" aria-controls="links" aria-label="Menu">☰</button>
  <div class="links" id="links">{links}</div>
</div></nav>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div><h4>FIOS Learning</h4><p>Fios is the Irish word for knowledge. Free science resources for Irish schools, with no sign-up and no ads.</p><p><a href="{up}">← All FIOS subjects</a></p></div>
  <div><h4>Junior Cycle Science by Theme</h4><p>A three-year teaching programme for Junior Cycle Science, planned as twelve themed units instead of chapter by chapter. For revision notes and worksheets by chapter, use <a href="{up}jc/">Junior Cycle Science</a>.</p></div>
  <div><h4>For teachers</h4><p>Everything here is free to adapt for your own department. Safety notes are prompts only: check every practical against your school's safety statement, chemical procedures and risk assessments.</p></div>
</div></footer>
<script>
(function(){{var mb=document.getElementById("menu-b"),ln=document.getElementById("links");
mb.addEventListener("click",function(){{var o=ln.classList.toggle("open");mb.setAttribute("aria-expanded",o)}});
function all(o){{[].forEach.call(document.querySelectorAll("details.lc"),function(d){{d.open=o}})}}
[].forEach.call(document.querySelectorAll("[data-all]"),function(b){{b.addEventListener("click",function(){{all(b.getAttribute("data-all")==="open")}})}});
[].forEach.call(document.querySelectorAll("[data-print]"),function(b){{b.addEventListener("click",function(){{all(true);window.print()}})}});
window.addEventListener("beforeprint",function(){{all(true)}});
function hash(){{var h=location.hash.slice(1);if(!h)return;var d=document.getElementById(h);if(d&&d.tagName==="DETAILS"){{d.open=true;d.scrollIntoView()}}}}
window.addEventListener("hashchange",hash);hash();
}})();
</script>
<script src="{up}site.js" defer></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(doc)


# ---------------------------------------------------------------- lesson card
def flow_html(text):
    h = '<ol class="flow">'
    for line in [x.strip() for x in text.split("\n") if x.strip()]:
        line = clean(line)
        m = re.match(r"(Starter|Plenary):\s*(?:\((\d+ min)\)\s*)?(.*)", line)
        if m:
            h += '<li><span class="st">%s</span>%s%s</li>' % (m.group(1), '<span class="tm">%s</span>' % e(m.group(2)) if m.group(2) else "", e(m.group(3)))
            continue
        m = re.match(r"★ Active learning:\s*(.*)", line)
        if m:
            h += '<li class="star"><span class="st">★ Active learning</span><b>%s</b></li>' % e(m.group(1))
            continue
        m = re.match(r"(\d+)\.\s*\((~?\d+ min)\)\s*(.*)", line)
        if m:
            h += '<li><span class="st">Step %s</span><span class="tm">%s</span>%s</li>' % (m.group(1), e(m.group(2)), e(m.group(3)))
            continue
        h += "<li>%s</li>" % e(line)
    return h + "</ol>"


def lines_list(text, strip_bullet=True):
    items = [x.strip().lstrip("•").strip() for x in text.split("\n") if x.strip()]
    return "<ul>" + "".join("<li>%s</li>" % para(x) for x in items) + "</ul>"


def kv(label, value):
    if not value:
        return ""
    parts = [x for x in value.split("\n") if x.strip()]
    inner = "".join("<p>%s</p>" % para(x) for x in parts)
    return '<div class="kv"><b>%s</b>%s</div>' % (e(label), inner)


def active_name(card):
    m = re.search(r"★ Active learning:\s*(.*)", card.get("Lesson flow", ""))
    return m.group(1).strip() if m else ""


def fsize(p):
    return "%d KB" % max(1, round(os.path.getsize(p) / 1024))


def rel(p, depth=1):
    return "../" * depth + os.path.relpath(p, OUT).replace(os.sep, "/")


def lesson_files(info, n):
    li = info["lessons"].get(n, {}) if info else {}
    out = []
    if li.get("plan"):
        out.append(("📘", "Lesson plan", li["plan"], "PDF · %d page%s · %s" % (resources.pages(li["plan"]), "s" if resources.pages(li["plan"]) > 1 else "", fsize(li["plan"]))))
    if li.get("sheet"):
        out.append(("📗", "Student sheet", li["sheet"], "PDF · %d page%s · %s" % (resources.pages(li["sheet"]), "s" if resources.pages(li["sheet"]) > 1 else "", fsize(li["sheet"]))))
    if li.get("slides"):
        out.append(("📊", "Lesson slides", li["slides"][0], "PowerPoint · %d slides · %s" % (li["slides"][1], fsize(li["slides"][0]))))
    return out


def lesson_card(u, l, colour, info=None):
    c = l["card"]
    lid = "lesson-%d" % l["n"]
    outs = [x.strip() for x in c.get("Outcomes", "").split(",") if x.strip()]
    sc = [x.strip().lstrip("•").strip() for x in c.get("Success criteria", "").split("\n") if x.strip()]
    kws = [x.strip() for x in c.get("Key words", "").split(",") if x.strip()]
    h = '<details class="lc" id="%s"><summary><span class="n" style="background:%s">%d</span><span class="h"><span class="wk">Lesson %d · Week %d</span><b>%s</b><span class="li">%s</span><span class="act">%s</span></span><span class="tog"><span class="o">Open card ▾</span><span class="c">Close ▴</span></span></summary>' % (
        lid, colour, l["n"], l["n"], l["week"], e(l["title"]), para(c.get("Learning intention", "")), e("★ " + active_name(c)))
    fl = lesson_files(info, l["n"])
    h += '<div class="lfiles">%s</div>' % "".join('<a class="file" href="%s"%s><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s</span></span></a>' % (rel(p), " download" if p.endswith(".pptx") else ' target="_blank" rel="noopener"', ic, t, sub) for ic, t, p, sub in fl)
    h += '<div class="lcb"><div>'
    h += "<h4>Success criteria</h4><ul>" + "".join("<li>%s</li>" % para(x) for x in sc) + "</ul>"
    h += "<h4>Lesson flow</h4>" + flow_html(c.get("Lesson flow", ""))
    if c.get("Teacher note"):
        h += "<h4>Teacher note: the science and common misconceptions</h4><p>%s</p>" % para(c["Teacher note"])
    if c.get("Expected results / model answer"):
        h += '<div class="p2" style="margin-top:12px"><h4>Expected results and model answer</h4><p>%s</p></div>' % para(c["Expected results / model answer"])
    if c.get("Period 2 plan"):
        h += '<div class="p2"><h4>Period 2 plan: consolidate and extend</h4>' + flow_html(c["Period 2 plan"].replace("Retrieval quiz (", "Retrieval quiz: (")) + "</div>"
    h += '</div><div>'
    h += '<div class="kv"><b>Outcomes</b><div class="chips">%s</div></div>' % "".join(chip(o, "../outcomes/#" + o) for o in outs)
    h += '<div class="kv"><b>Key words</b><p>%s</p></div>' % e(", ".join(kws))
    h += kv("Pacing", c.get("Pacing"))
    h += kv("Prepare beforehand", c.get("Prepare beforehand"))
    h += kv("Equipment and materials", c.get("Equipment / materials"))
    saf = kv("Safety and inclusion", c.get("Safety / inclusion"))
    if c.get("Care"):
        saf = saf[:-6] + '<div class="care"><b>Care:</b> %s See <a href="../practicals/#care">practicals needing extra care</a>.</div></div>' % para(c["Care"])
    h += saf
    h += kv("Evidence of learning", c.get("Evidence of learning"))
    h += kv("Support and stretch", c.get("Support / Stretch"))
    h += kv("Homework (optional)", c.get("Homework (optional)"))
    h += "</div></div></details>"
    return h


# ---------------------------------------------------------------- slides (cleaned public copies)
def clean_slides(n):
    src = os.path.join(SRC, "Slides for Units", "Slides_Unit_%02d.pptx" % n)
    if not os.path.exists(src):
        return None
    p = Presentation(src)
    for s in p.slides:
        if not s.has_notes_slide:
            continue
        tf = s.notes_slide.notes_text_frame
        txt = tf.text
        new = clean(txt)
        if new != txt:
            tf.text = new
    for s in p.slides:  # slide text that points at the expected answers or the private assessment document
        for sh in s.shapes:
            if not sh.has_text_frame:
                continue
            for para_ in sh.text_frame.paragraphs:
                t = para_.text
                nt = clean(t).replace(" See Unit Assessments with Mark Schemes.", " Ask your department for the unit assessment.")
                if nt != t.strip() and para_.runs:
                    para_.runs[0].text = nt
                    for r in para_.runs[1:]:
                        r.text = ""
    dst = os.path.join(OUT, "slides", "unit-%02d-slides.pptx" % n)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    p.save(dst)
    return dst, len(p.slides), os.path.getsize(dst)


# ---------------------------------------------------------------- pages
def unit_card(u, depth_prefix=""):
    ic, col, _ = UNITS_META[u["n"]]
    return ('<a class="unit" href="%sunit-%02d/"><div class="top" style="background:%s"><span class="ic" aria-hidden="true">%s</span><div><div class="num">Unit %d · %s</div><h4>%s</h4></div></div>'
            '<div class="body"><p>%s</p><div class="meta"><span class="tag2">%d lessons</span><span class="tag2">%s</span><span class="tag2">%s</span></div><span class="go">Open unit →</span></div></a>') % (
        depth_prefix, u["n"], col, ic, u["n"], e(u["timing"]), e(u["title"]), e(u["overview"]), len(u["lessons"]), e(u["weeks"]), e(u["strands"]))


def build_index(units, master):
    nl = sum(len(u["lessons"]) for u in units)
    hero = '<svg viewBox="0 0 360 260" width="100%" aria-hidden="true"><g fill="none" stroke-linecap="round"><circle cx="180" cy="130" r="92" stroke="rgba(255,255,255,.18)" stroke-width="2" stroke-dasharray="4 8"/>'
    angles = list(range(12))
    import math
    for i in angles:
        a = -math.pi / 2 + i * 2 * math.pi / 12
        x, y = 180 + 92 * math.cos(a), 130 + 92 * math.sin(a)
        hero += '<circle cx="%.1f" cy="%.1f" r="15" fill="%s" stroke="#fff" stroke-width="2"/><text x="%.1f" y="%.1f" fill="#fff" font-size="12" font-family="Sora,sans-serif" font-weight="700" text-anchor="middle">%d</text>' % (x, y, UNITS_META[i + 1][1], x, y + 4, i + 1)
    hero += '<circle cx="180" cy="130" r="40" fill="#ffd166"/><text x="180" y="126" fill="#3b2c00" font-size="13" font-family="Sora,sans-serif" font-weight="800" text-anchor="middle">Nature of</text><text x="180" y="142" fill="#3b2c00" font-size="13" font-family="Sora,sans-serif" font-weight="800" text-anchor="middle">Science</text></g></svg>'
    b = '<section class="hero"><div class="wrap"><div><span class="eyebrow">Junior Cycle Science · for teachers</span><h1>Teach by <em>theme</em>, not by chapter.</h1>'
    b += "<p>A complete three-year Junior Cycle Science programme built as twelve themed units. Every one of the %d lessons has a ready-to-teach lesson card with success criteria, a timed lesson flow, a hands-on active task, preparation and equipment lists, safety notes and support and stretch ideas, plus editable teaching slides.</p>" % nl
    b += '<div class="facts"><div><b>12</b><span>themed units</span></div><div><b>%d</b><span>lesson cards</span></div><div><b>3</b><span>years, 1st to 3rd</span></div><div><b>46</b><span>learning outcomes mapped</span></div></div>' % nl
    b += '<div class="btns"><a class="btn p" href="#units">Choose a unit →</a><a class="btn g" href="#how">How the programme works</a></div></div>%s</div></section>' % hero

    b += '<section class="sec wrap" id="units"><h2>The twelve units</h2><p class="lead">Four units a year. Nature of Science runs through every unit, and the contextual strands are woven together around the big ideas of Energy and Sustainability. Open a unit for its week-by-week plan, lesson cards, practicals and slides.</p>'
    blurbs = {"1st Year": ("Foundations", "Core scientific language, practical routines, measurement, observation and simple models. High scaffolding; students learn to work safely and scientifically."),
              "2nd Year": ("Development", "Connecting ideas across strands and using evidence, data and models. Students plan parts of investigations, building towards CBA 1, the Extended Experimental Investigation."),
              "3rd Year": ("Application and consolidation", "Applying knowledge to unfamiliar contexts and real issues, building towards CBA 2, the Science in Society Investigation, and the June examination.")}
    for yr in ("1st Year", "2nd Year", "3rd Year"):
        t, s = blurbs[yr]
        b += '<div class="year"><h3><span class="yr">%s</span>%s</h3><p class="sub">%s</p><div class="units">' % (yr, t, s)
        b += "".join(unit_card(u) for u in units if u["year"] == yr)
        b += "</div></div>"
    b += "</section>"

    b += '<section class="sec wrap" id="how"><h2>How the programme works</h2><p class="lead">Each unit is planned at two 58-minute periods a week. A numbered lesson is a teaching sequence rather than a single fixed period, and every teaching week contains at least one ★ active learning task.</p><div class="g4">'
    for ic, t, p in [("🗂️", "Lesson cards", "Learning intention, outcomes, three “I can” success criteria, key words, pacing, preparation, equipment, a timed lesson flow, teacher notes, expected answers, safety, evidence of learning, support, stretch and homework."),
                     ("★", "Active every week", "Every lesson is built around something students do: a practical, a model, fieldwork, a card sort, a debate or a data task. Desk-based tasks were given an active format."),
                     ("📊", "Slides for every unit", "An editable PowerPoint for each unit, with a title, success-criteria, starter, active-learning and plenary slide for every lesson. Speaker notes hold the preparation, teacher notes and expected answers."),
                     ("🧭", "Outcomes that spiral", "The 46 learning outcomes are introduced, developed and revisited across the three years. The outcome map shows exactly which units teach each one.")]:
        b += '<div class="card"><div class="e" aria-hidden="true">%s</div><h3>%s</h3><p>%s</p></div>' % (ic, t, p)
    b += "</div>"
    b += '<h3 style="margin:26px 0 8px;font-size:1.1rem">A standard lesson</h3><div class="g3">'
    for t, p in [("Starter · 5 min", "A retrieval question from the unit bank or the card's own starter. Share the learning intention and success criteria."),
                 ("★ Active learning · about 45 min", "Model the method once, then let students work. Circulate, question and note evidence. Step timings are a guide: adjust to your class."),
                 ("Plenary · about 8 min", "The exit question. Collect or photograph evidence, check it against the success criteria and note misconceptions for next lesson.")]:
        b += '<div class="card"><h3 style="margin-top:0">%s</h3><p>%s</p></div>' % (t, p)
    b += "</div></section>"

    prog = [x for x in master.get(("2. Progression model", None), []) if x[0] == "t"]
    b += '<section class="sec wrap" id="progression"><h2>Progression across the three years</h2><p class="lead">Practical work, inquiry, communication, data handling and evidence evaluation grow in independence from 1st to 3rd Year.</p>'
    if prog:
        b += table_html(prog[0][2])
    cba = [x for x in master.get(("3. Year-at-a-glance", "Where the Classroom-Based Assessments sit"), []) if x[0] == "t"]
    if cba:
        R = [[c.replace(" (per scheme)", "") for c in r] for r in cba[0][2]]
        b += '<h3 style="margin:26px 0 8px;font-size:1.1rem">Where the Classroom-Based Assessments sit</h3>' + table_html(R)
    b += "</section>"

    b += '<section class="sec wrap" id="planning"><h2>Planning across the programme</h2><p class="lead">Whole-programme pages for departments and planning meetings.</p><div class="g4">'
    for ic, t, p, href in [("🧭", "Learning-outcome map", "All 46 outcomes, the units that teach each one, and which ones need retrieval because they are taught in one year only.", "outcomes/"),
                           ("🥽", "Practicals and equipment", "Every lesson's practical, the practical progression, extra-care practicals, and a full equipment and chemicals list.", "practicals/"),
                           ("📝", "Teaching and assessment", "Differentiation and inclusion, Nature of Science progression, CBA support, Big Ideas and Key Skills, and the revision plan.", "teaching/"),
                           ("🖨️", "Student resource sheets", "Practical records, planning templates, CER frames, data cards, role cards, word walls and rubrics, ready to print.", "resources/")]:
        b += '<a class="card" href="%s"><div class="e" aria-hidden="true">%s</div><h3>%s</h3><p>%s</p></a>' % (href, ic, t, p)
    b += "</div></section>"
    page("index.html", "FIOS Learning · Junior Cycle Science by Theme", "A free three-year Junior Cycle Science teaching programme in twelve themed units, with %d lesson cards, practicals, equipment lists and editable slides for teachers." % nl, b, on="units", depth=1)


def build_unit(units, i, master_links, slides, info=None):
    u = units[i]
    n = u["n"]
    ic, col, chapter_slugs = UNITS_META[n]
    chapters = resources.load_jc()
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › %s › Unit %d</p>' % (e(u["year"]), n)
    b += '<div class="mhead" style="background:%s"><span class="ic" aria-hidden="true">%s</span><div><span class="eyebrow">%s · Unit %d · %s</span><h1>%s</h1><p>%s</p></div></div>' % (col, ic, e(u["year"]), n, e(u["timing"]), e(u["title"]), e(u["overview"]))
    b += '<div class="stats"><div class="stat"><b>%d</b><span>lessons</span></div><div class="stat"><b>%s</b><span>teaching weeks</span></div><div class="stat"><b>%d</b><span>learning outcomes</span></div><div class="stat"><b>%s</b><span>strands</span></div></div>' % (len(u["lessons"]), e(u["weeks"].replace(" weeks", "")), len(u["outcomes"]), e(u["strands"]))
    b += '<nav class="toc" aria-label="On this page"><a href="#resources">All resources</a><a href="#plan">Week-by-week plan</a><a href="#before">Before you start</a><a href="#lessons">Lesson cards</a><a href="#practicals">Practicals</a><a href="#end">End of unit</a></nav>'
    b += '<div class="grid2"><div>'
    # planner
    b += '<h2 class="s" id="plan">Week-by-week plan</h2><p class="lead" style="margin-bottom:12px">Two periods a week. In weeks with one lesson, Period 2 is a ready-made consolidate-and-extend period (see the lesson card). The Flex week is for calendars with extra time.</p>'
    R = [r[:] for r in u["planner"]]
    for r in R[1:]:
        r[-1] = r[-1]
    b += table_html(R)
    # before you start
    b += '<h2 class="s" id="before">Before you start the unit</h2>'
    b += '<div class="g2"><div class="card"><h3 style="margin-top:0">Diagnostic starter</h3><p style="margin-bottom:8px">Week 1, 10 minutes, no marks. Students answer in notebooks; note common misconceptions.</p><ol class="qlist">%s</ol></div>' % "".join("<li>%s</li>" % para(x) for x in u["diagnostic"])
    b += '<div class="card"><h3 style="margin-top:0">Retrieval starters</h3><p style="margin-bottom:8px">Use one at the start of a lesson each week, including questions from earlier units.</p><ol class="qlist">%s</ol></div></div>' % "".join("<li>%s</li>" % para(x) for x in u["retrieval"])
    b += '<div class="g2" style="margin-top:14px">'
    icons = {"Literacy and numeracy": "🔤", "Digital options": "💻", "If equipment is limited": "🧰", "Seasonal planning": "🗓️"}
    for k, v in u["supports"]:
        b += '<div class="card"><h3 style="margin-top:0">%s %s</h3><p>%s</p></div>' % (icons.get(k, ""), e(k), para(v))
    b += "</div>"
    if u["assess"]:
        b += '<p class="note" style="margin-top:14px">%s</p>' % para(u["assess"])
    b += "</div><aside class=\"side\">"
    # side: slides
    b += '<div class="card"><h3>Unit resources</h3><div class="files">'
    if slides:
        _, ns, sz = slides
        b += '<a class="file" href="../slides/unit-%02d-slides.pptx" download><span class="fi" aria-hidden="true">📊</span><span><b>Unit %d slides</b><span>PowerPoint · %d slides · %d KB</span></span></a>' % (n, n, ns, round(sz / 1024))
    for p, t, ic, sub in (info or {}).get("unit", []):
        b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s · PDF · %d pages</span></span></a>' % (rel(p), ic, e(t), e(sub), resources.pages(p))
    b += '</div><p style="margin:10px 0 0;font-size:.9rem;color:var(--muted)">Slides are editable .pptx files for PowerPoint, Google Slides or Keynote; speaker notes hold the preparation, teacher notes and expected answers. <a href="#resources">Every resource for this unit →</a></p></div>'
    b += '<div class="card"><h3>Learning outcomes in this unit</h3><div class="chips">%s</div><p style="margin:10px 0 0;font-size:.9rem"><a href="../outcomes/">See the full outcome map →</a></p></div>' % "".join(chip(o, "../outcomes/#" + o) for o in u["outcomes"])
    b += '<div class="card"><h3>Matching FIOS chapters</h3><p style="margin:0 0 8px;font-size:.92rem;color:var(--muted)">Revision notes, key words and Bronze, Silver and Gold worksheets for students.</p><ul>%s</ul></div>' % "".join('<li><a href="../../jc/chapters/%s/">%s</a></li>' % (s, e(chapter_title(s))) for s in chapter_slugs)
    lk = master_links.get("U%d" % n)
    if lk:
        b += '<div class="card"><h3>Links beyond science</h3><ul><li><b>Other subjects:</b> %s</li><li><b>Organisations and data:</b> %s</li><li><b>UN Sustainable Development Goal:</b> %s</li></ul></div>' % (e(lk[0]), e(lk[1]), e(lk[2]))
    b += "</aside></div>"
    # lessons
    b += '<h2 class="s" id="lessons">Lesson cards</h2><p class="lead" style="margin-bottom:10px">Open a card for the full plan. Share the success criteria at the start and check them at the end.</p>'
    b += '<div class="tools"><button class="tbtn" type="button" data-all="open">Open all cards</button><button class="tbtn" type="button" data-all="close">Close all</button><button class="tbtn" type="button" data-print>Print this unit</button></div>'
    for l in u["lessons"]:
        b += lesson_card(u, l, col, info)
    # practicals table
    b += '<h2 class="s" id="practicals">Practicals at a glance</h2><p class="lead" style="margin-bottom:12px">Students record observations or results, then write one conclusion supported by evidence, using the practical record sheet (<a href="../resources/#r1">R1</a>).</p>'
    R = [["Lesson", "★ Active task", "Equipment and materials", "Safety and inclusion"]]
    for l in u["lessons"]:
        c = l["card"]
        saf = c.get("Safety / inclusion", "") + (("\nCare: " + c["Care"]) if c.get("Care") else "")
        R.append(["%d. %s" % (l["n"], l["title"]), active_name(c), c.get("Equipment / materials", ""), saf])
    b += table_html(R)
    b += resources_section(u, info, chapters, slides)
    # end of unit
    b += '<h2 class="s" id="end">End of unit</h2><div class="g2"><div class="card"><h3 style="margin-top:0">Evidence to collect</h3><p>%s</p><p style="margin-top:8px;color:var(--muted);font-size:.94rem">The end-of-unit assessment (30 marks, about 30 minutes) and its mark scheme are kept for departments and are not published here.</p></div>' % para(u["end"])
    b += '<div class="card"><h3 style="margin-top:0">Teacher review prompts</h3><ul class="qlist">%s</ul></div></div>' % "".join("<li>%s</li>" % para(x) for x in u["review"])
    # prev / next
    b += '<div class="pn">'
    if i > 0:
        p = units[i - 1]
        b += '<a href="../unit-%02d/"><small>← Unit %d</small>%s</a>' % (p["n"], p["n"], e(p["title"]))
    if i < len(units) - 1:
        q = units[i + 1]
        b += '<a class="nx" href="../unit-%02d/"><small>Unit %d →</small>%s</a>' % (q["n"], q["n"], e(q["title"]))
    b += "</div></div>"
    page("unit-%02d/index.html" % n, "Unit %d: %s · JC Science by Theme · FIOS Learning" % (n, u["title"]),
         "%s Junior Cycle Science, Unit %d: %s. %d lesson cards with practicals, equipment, safety notes and slides." % (u["year"], n, u["title"], len(u["lessons"])), b, on="units", depth=2)


KIND_ICON = {"notes": "📖", "plus": "📚", "kw": "🔤", "ws": "📝", "quiz": "🎯", "puz": "🧩", "prac": "🧪", "vis": "🖼️"}


def resources_section(u, info, chapters, slides):
    n = u["n"]
    b = '<h2 class="s" id="resources">All resources for this unit</h2><p class="lead" style="margin-bottom:12px">Everything you need to teach the unit: whole-unit packs, a lesson plan, student sheet and slides for every lesson, and the student revision resources from the matching FIOS chapters.</p>'
    b += '<div class="rgrid">'
    if slides:
        _, ns, sz = slides
        b += '<a class="file" href="../slides/unit-%02d-slides.pptx" download><span class="fi" aria-hidden="true">📊</span><span><b>Unit slides</b><span>All lessons · PowerPoint · %d slides · %d KB</span></span></a>' % (n, ns, round(sz / 1024))
    for p, t, ic, sub in (info or {}).get("unit", []):
        b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s · PDF · %d pages · %s</span></span></a>' % (rel(p), ic, e(t), e(sub), resources.pages(p), fsize(p))
    b += "</div>"
    b += '<h3 class="s3">Lesson by lesson</h3><div class="tw"><table class="t"><thead><tr><th>Lesson</th><th>Lesson plan</th><th>Student sheet</th><th>Slides</th></tr></thead><tbody>'
    for l in u["lessons"]:
        fl = {t: (p, sub) for ic, t, p, sub in lesson_files(info, l["n"])}
        cell = lambda k, dl=False: ('<a href="%s"%s>%s</a><br><span class="fmt">%s</span>' % (rel(fl[k][0]), " download" if dl else ' target="_blank" rel="noopener"', "Download" if dl else "Open", e(fl[k][1]))) if k in fl else "–"
        b += '<tr><td><a href="#lesson-%d">%d. %s</a></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (l["n"], l["n"], e(l["title"]), cell("Lesson plan"), cell("Student sheet"), cell("Lesson slides", True))
    b += "</tbody></table></div>"
    kinds = ["notes", "plus", "vis", "kw", "ws", "prac", "quiz", "puz"]
    names = {"notes": "Revision notes", "plus": "Notes plus", "vis": "Visual summary", "kw": "Key words", "ws": "Worksheets", "prac": "Practical", "quiz": "Tests", "puz": "Puzzles"}
    b += '<h3 class="s3">From the FIOS Junior Cycle Science chapters</h3><p class="lead" style="margin-bottom:10px">Printable student resources for the chapters this unit covers. Worksheets come at Bronze, Silver and Gold levels; quizzes and flashcards also work online.</p><div class="chres">'
    for slug in UNITS_META[n][2]:
        cn = int(slug.split("-")[0])
        c = chapters.get(cn)
        if not c:
            continue
        p2 = "%02d" % cn
        links = "".join('<a href="../../jc/#pdf-%s-%s">%s %s</a>' % (p2, k, KIND_ICON[k], names[k]) for k in kinds if k in c.get("f", []))
        if c.get("q"):
            links += '<a href="../../jc/#quiz-%s">✅ Online quiz</a>' % p2
        links += '<a href="../../jc/#cards-%s">🃏 Flashcards</a>' % p2
        b += '<div class="chr"><a class="cht" href="../../jc/chapters/%s/"><span aria-hidden="true">%s</span> Chapter %d: %s</a><div class="chl">%s</div></div>' % (slug, c.get("e", ""), cn, e(c["t"]), links)
    b += "</div>"
    return b


def build_outcomes(units, master, outcomes):
    taught = {}
    for u in units:
        for o in u["outcomes"]:
            taught.setdefault(o, []).append(u["n"])
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Learning outcomes</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Learning-outcome map</h1>'
    b += '<p class="lead">The specification has 46 learning outcomes: Nature of Science 10, Earth &amp; Space 8, Chemical World 10, Physical World 8 and Biological World 10. They are three-year outcomes, so they are introduced, developed and revisited rather than completed in one unit. The unit columns show where each outcome is taught; a unit in brackets touches the outcome without teaching it directly.</p>'
    b += '<p class="note">Outcomes taught in one year only, or with no 3rd-Year unit, need regular retrieval to stay secure for the June examination and the Assessment Task. They are flagged below. See the <a href="../teaching/#revision">retrieval and revision plan</a>.</p>'
    b += '<nav class="toc">' + "".join('<a href="#%s">%s</a>' % (k.lower(), v) for k, v in STRAND_NAMES.items()) + "</nav>"
    for key in ("Nature of Science", "Earth & Space", "Chemical World", "Physical World", "Biological World"):
        items = master.get(("5. Learning-outcome coverage map", key), [])
        tabs = [x for x in items if x[0] == "t"]
        if not tabs:
            continue
        code = [k for k, v in STRAND_NAMES.items() if v == key][0]
        R = tabs[0][2]
        b += '<h2 class="s" id="%s">%s</h2><div class="tw"><table class="t"><thead><tr><th>Code</th><th>Students should be able to…</th><th>1st Year</th><th>2nd Year</th><th>3rd Year</th><th>Lesson cards</th><th>Note</th></tr></thead><tbody>' % (code.lower(), e(key))
        for r in R[1:]:
            oc, text = r[0], r[1]
            cols = r[2:-1]
            while len(cols) < 3:
                cols.append("")
            flag = r[-1]
            flag = re.sub(r"\s*(Now covered by|The Unit \d+ tag was removed|Taught in Unit \d+ Lesson \d+; the).*", "", flag)
            flag = "" if flag.startswith("Spirals") else flag
            def links(s):
                return re.sub(r"U(\d+)", lambda m: '<a href="../unit-%02d/">U%s</a>' % (int(m.group(1)), m.group(1)), e(s))
            uu = " ".join('<a href="../unit-%02d/#lessons">U%d</a>' % (x, x) for x in taught.get(oc, []))
            b += '<tr id="%s"><td>%s</td><td style="font-weight:400">%s</td><td class="c">%s</td><td class="c">%s</td><td class="c">%s</td><td>%s</td><td style="font-weight:400;color:var(--muted)">%s</td></tr>' % (oc, chip(oc), e(text), links(cols[0]), links(cols[1]), links(cols[2]), uu, e(flag.replace("† ", "")))
        b += "</tbody></table></div>"
    b += "</div>"
    page("outcomes/index.html", "Learning-outcome map · JC Science by Theme · FIOS Learning", "Where each of the 46 Junior Cycle Science learning outcomes is taught across twelve themed units.", b, on="outcomes", depth=2)


def build_practicals(units, master, scheme_sections):
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Practicals and equipment</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Practicals and equipment</h1>'
    b += '<p class="lead">Practical work generates evidence for explanation rather than being an isolated activity. Some lessons are better served by a model or a dataset than by a wet-lab experiment. Planning basis: 24 students working in six groups of four.</p>'
    b += '<nav class="toc"><a href="#progression">Progression</a><a href="#record">Practical record</a><a href="#safety">Safety notes</a><a href="#care">Extra-care practicals</a><a href="#all">Every practical</a><a href="#equipment">Equipment</a><a href="#chemicals">Chemicals</a><a href="#buy">What to buy first</a></nav>'
    s6 = scheme_sections.get("6. Practical work, safety and the practical record", [])
    # split section 6 by the generic item stream: first table is progression
    tabs = [x for x in s6 if x[0] == "t"]
    b += '<h2 class="s" id="progression">Practical progression</h2>' + table_html(tabs[0][2])
    b += '<h2 class="s" id="record">The common practical record</h2><div class="card prose"><p><b>Question or aim → prediction → equipment → method → variables (where relevant) → results table or labelled observations → conclusion using evidence → limitation or improvement → safety reflection.</b></p><p>1st Year: give a model method, a word bank and a partly completed table. 2nd Year: students identify the variables and suggest improvements. 3rd Year: more student choice, and students evaluate the method and the evidence. Printable record sheets for each year are in the <a href="../resources/#r1">resource sheets (R1)</a>.</p></div>'
    notes = [x[2] for x in s6 if x[0] == "p" and x[1] == "List Paragraph"]
    imp, refs = [], []
    for x in notes:
        (refs if any(k in x for k in ("Department of Education", "Guidelines on Managing", "Health and Safety Authority", "Check each practical")) else imp).append(x)
    b += '<h2 class="s" id="safety">Safety and implementation notes</h2><div class="g2"><div class="card prose"><ul>%s</ul></div><div class="card prose"><h3 style="margin-top:0">Safety references</h3><ul>%s</ul></div></div>' % (
        "".join("<li>%s</li>" % para(x) for x in imp), "".join("<li>%s</li>" % para(x.replace(" and the draft risk assessments in the Technician and Safety Pack", "")) for x in refs))
    b += '<h2 class="s" id="care">Practicals needing specialist or extra care</h2>' + table_html(tabs[1][2])
    # every practical
    b += '<h2 class="s" id="all">Every practical, unit by unit</h2><p class="lead">The ★ active task for each of the 112 lessons, with equipment and safety. Open the unit for the full lesson card.</p>'
    for u in units:
        ic, col, _ = UNITS_META[u["n"]]
        R = [["Lesson", "★ Active task", "Equipment and materials", "Safety and inclusion"]]
        for l in u["lessons"]:
            c = l["card"]
            R.append(["%d. %s" % (l["n"], l["title"]), active_name(c), c.get("Equipment / materials", ""), c.get("Safety / inclusion", "") + (("\nCare: " + c["Care"]) if c.get("Care") else "")])
        t = table_html(R)
        t = re.sub(r"<td>(\d+)\. ", lambda m: '<td><a href="../unit-%02d/#lesson-%s">%s.</a> ' % (u["n"], m.group(1), m.group(1)), t)
        b += '<details class="lc" style="margin-bottom:10px"><summary><span class="n" style="background:%s">%d</span><span class="h"><span class="wk">%s · %d practicals</span><b>%s</b></span><span class="tog"><span class="o">Show ▾</span><span class="c">Hide ▴</span></span></summary><div style="padding:14px">%s</div></details>' % (col, u["n"], e(u["year"]), len(u["lessons"]), e(u["title"]), t)
    # equipment from master §10
    sec = "10. Equipment, chemicals and resources"
    def tab(h3):
        t = [x for x in master.get((sec, h3), []) if x[0] == "t"]
        return table_html(t[0][2]) if t else ""
    b += '<h2 class="s" id="equipment">Core equipment (highest priority)</h2><p class="lead">Quantities are practical starting estimates, not a requirement to buy everything new. Audit current stock first: mark each item available, low stock or missing, and check expiry dates.</p>' + tab("10.1 Core equipment (highest priority)")
    b += '<h2 class="s">Low-cost consumables and model materials</h2>' + tab("10.2 Low-cost consumables and model materials")
    b += '<h2 class="s" id="chemicals">Chemicals and biological materials</h2><p class="lead">Start with small, school-approved quantities. Use labelled containers, follow the school chemical inventory and safety data sheets, and do not buy a chemical just because it is listed if a safe model or demonstration meets the learning goal.</p>' + tab("10.3 Chemicals and biological materials")
    b += '<h2 class="s">Items the lesson practicals also need</h2>' + tab("10.5 Items the lesson practicals need that the audit does not list")
    buy = master.get((sec, "10.6 What to buy first if the lab is basic"), [])
    b += '<h2 class="s" id="buy">What to buy first if the lab is basic</h2><div class="card prose">%s</div>' % section_html(buy)
    before = master.get((sec, "10.7 Before ordering"), [])
    if before:
        b += '<h2 class="s">Before ordering</h2><div class="card prose">%s</div>' % section_html(before)
    b += "</div>"
    page("practicals/index.html", "Practicals and equipment · JC Science by Theme · FIOS Learning", "Every practical in the twelve-unit Junior Cycle Science programme, with safety notes, extra-care practicals and a full equipment and chemicals list.", b, on="practicals", depth=2)


def build_teaching(scheme_sections):
    S = scheme_sections
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Teaching and assessment</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Teaching and assessment</h1>'
    b += '<p class="lead">The shared approach behind every unit: how to read a lesson card, the standard lesson routine, inclusion, assessment and the Classroom-Based Assessments, and how the Big Ideas, Key Skills and revision are planned across three years.</p>'
    b += '<nav class="toc"><a href="#cards">Lesson cards</a><a href="#approach">Approach</a><a href="#inclusion">Inclusion</a><a href="#assessment">Assessment</a><a href="#nos">Nature of Science</a><a href="#cba">CBAs</a><a href="#big">Big Ideas and Key Skills</a><a href="#revision">Revision plan</a><a href="#links">Links and enrichment</a></nav>'
    s1 = S.get("1. How to use this scheme", [])
    tabs1 = [x for x in s1 if x[0] == "t"]
    R = tabs1[0][2] if tabs1 else []
    R = [[r[0], r[1].replace("A red “Care” box marks specialist practicals (Section 6). A checkbox line reminds you to check the risk assessment.", "A red Care box marks specialist practicals.")] for r in R]
    b += '<h2 class="s" id="cards">Reading a lesson card</h2>' + table_html([["Part of the card", "What it gives you"]] + R)
    # active learning + before every practical
    act = next((x[2] for x in s1 if x[0] == "p" and x[2].startswith("A lesson is active")), "")
    b += '<div class="g2" style="margin-top:14px"><div class="card prose"><h3 style="margin-top:0">What counts as active learning</h3><p>%s</p></div>' % para(act.replace(" (station rotation, gallery walk, evidence line, card game", " (station rotation, gallery walk, evidence line, card game") )
    befs = []
    grab = False
    for x in s1:
        if x[0] == "p" and x[2].startswith("Read the card and the safety note"):
            grab = True
        if grab and x[0] == "p" and x[1] == "List Paragraph":
            befs.append(x[2])
    b += '<div class="card prose"><h3 style="margin-top:0">Before every practical</h3><ul>%s</ul></div></div>' % "".join("<li>%s</li>" % para(x.replace(", and record the result in the unit Trial Log", "")) for x in befs)
    s8 = S.get("8. Differentiation, inclusion, literacy and numeracy", [])
    approach = [x for x in s8 if x[0] == "p"][:5]
    b += '<h2 class="s" id="approach">Teaching and learning approach (all units)</h2><div class="card prose"><ul>%s</ul></div>' % "".join("<li>%s</li>" % para(x[2]) for x in approach)
    t8 = [x for x in s8 if x[0] == "t"]
    b += '<h2 class="s" id="inclusion">Differentiation and inclusion</h2>' + (table_html(t8[0][2]) if t8 else "")
    lit = [x[2] for x in s8 if x[0] == "p"][5:8]
    b += '<div class="card prose" style="margin-top:14px"><h3 style="margin-top:0">Literacy and numeracy across the programme</h3><ul>%s</ul></div>' % "".join("<li>%s</li>" % para(x) for x in lit)
    s7 = S.get("7. Assessment and Classroom-Based Assessment", [])
    t7 = [x for x in s7 if x[0] == "t"]
    p7 = [x[2] for x in s7 if x[0] == "p"]
    intro = p7[0]
    bullets = [x.replace("End-of-unit assessments with mark schemes are provided in the companion Unit Assessments document; rubrics", "Rubrics") for x in p7[1:6]]
    b += '<h2 class="s" id="assessment">Assessment</h2><div class="card prose"><p>%s</p><ul>%s</ul></div>' % (para(intro), "".join("<li>%s</li>" % para(x) for x in bullets))
    b += '<h3 style="margin:18px 0 8px">Assessment emphasis by year</h3>' + table_html(t7[0][2])
    b += '<h2 class="s" id="nos">Nature of Science progression</h2>' + table_html(t7[1][2])
    b += '<h2 class="s" id="cba">Classroom-Based Assessments</h2>' + table_html(t7[2][2])
    rs = p7[6:]
    b += '<div class="card prose" style="margin-top:14px"><h3 style="margin-top:0">Supporting the CBAs: reasonable support</h3><ul>%s</ul></div>' % "".join("<li>%s</li>" % para(x) for x in rs)
    s9 = S.get("9. Cross-curricular tracking: Big Ideas and Key Skills", [])
    t9 = [x for x in s9 if x[0] == "t"]
    b += '<h2 class="s" id="big">Big Ideas: where Energy and Sustainability are taught</h2>' + table_html(t9[0][2])
    b += '<h3 style="margin:18px 0 8px">Junior Cycle Key Skills</h3>' + table_html(t9[1][2])
    s10 = S.get("10. Retrieval and revision plan", [])
    t10 = [x for x in s10 if x[0] == "t"]
    p10 = [x[2] for x in s10 if x[0] == "p"]
    b += '<h2 class="s" id="revision">Retrieval and revision plan</h2><p class="lead">%s</p>%s<p class="lead" style="margin-top:12px">%s</p>' % (para(p10[0]), table_html(t10[0][2]), para(p10[1]) if len(p10) > 1 else "")
    s11 = S.get("11. Links to other subjects, organisations and the SDGs", [])
    t11 = [x for x in s11 if x[0] == "t"]
    p11 = [x[2] for x in s11 if x[0] == "p"]
    R = t11[0][2]
    R = [R[0]] + [[re.sub(r"U(\d+)", lambda m: "Unit " + m.group(1), r[0])] + r[1:] for r in R[1:]]
    b += '<h2 class="s" id="links">Links to other subjects, organisations and the SDGs</h2><p class="lead">%s</p>%s<p class="lead" style="margin-top:12px">%s</p>' % (para(p11[0]), table_html(R), para(p11[1]) if len(p11) > 1 else "")
    b += "</div>"
    page("teaching/index.html", "Teaching and assessment · JC Science by Theme · FIOS Learning", "How the twelve-unit Junior Cycle Science programme is taught and assessed: lesson cards, inclusion, CBAs, Nature of Science progression and revision.", b, on="teaching", depth=2)
    links = {}
    for r in t11[0][2][1:]:
        links[r[0]] = (r[1], r[2], r[3])
    return links


def build_resources():
    d = docx.Document(os.path.join(SRC, "Student_Resource_Pack.docx"))
    out, cur, inlist = [], None, False
    toc = []
    intro_table = None
    for b in blocks(d):
        if isinstance(b, Paragraph):
            s, t = sty(b), b.text.strip()
            if not t:
                continue
            if s == "Heading 1":
                if cur is not None:
                    if inlist:
                        cur.append("</ul>")
                        inlist = False
                    out.append(cur)
                m = re.match(r"(R\d+)\.\s*(.*)", t)
                rid = m.group(1).lower() if m else ""
                toc.append((rid, t))
                cur = ['<section class="rs card" id="%s"><h2>%s</h2>' % (rid, e(t))]
                continue
            if cur is None:
                continue
            if s in ("Heading 2", "Heading 3"):
                if inlist:
                    cur.append("</ul>")
                    inlist = False
                cur.append("<h3>%s</h3>" % e(t))
            elif s == "List Paragraph":
                if not inlist:
                    cur.append("<ul>")
                    inlist = True
                cur.append("<li>%s</li>" % e(t))
            else:
                if inlist:
                    cur.append("</ul>")
                    inlist = False
                cur.append("<p>%s</p>" % para(t.replace("support the Detailed Scheme (version 2.0)", "support the lesson cards")))
        else:
            R = rows(b)
            if cur is None:
                intro_table = R
                continue
            if inlist:
                cur.append("</ul>")
                inlist = False
            blanks = sum(1 for r in R for c in r if not c.strip())
            write = blanks > 0
            twocol_form = all(len(r) <= 2 for r in R) and write
            R2 = [[c.replace(" /  /  / ", "").replace(" /  / ", "").replace(" / ", "") if c.strip(" /") == "" else re.sub(r"(\s*/\s*)+$", "", c) for c in r] for r in R]
            cur.append(table_html(R2, head=not twocol_form, write=write))
    if cur is not None:
        if inlist:
            cur.append("</ul>")
        out.append(cur)
    out.sort(key=lambda c: int(re.search(r'id="r(\d+)"', c[0]).group(1)))
    toc.sort(key=lambda x: int(x[0][1:]))
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Student resource sheets</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Student resource sheets</h1>'
    b += '<p class="lead">Printable templates, data cards, role cards, word walls and rubrics used by the lesson cards. Data values are rounded and should be checked against the cited source before use; fictional data are labelled. Use your browser\'s Print button to print a sheet, or the whole set.</p>'
    if intro_table:
        R = [["Sheet", "Resource (and where it is used)"]] + intro_table[1:]
        t = table_html(R)
        t = re.sub(r"<td>R(\d+)</td>", lambda m: '<td><a href="#r%s">R%s</a></td>' % (m.group(1), m.group(1)), t)
        b += t
    b += '<div style="margin-top:22px">' + "".join("".join(c) + "</section>" for c in out) + "</div></div>"
    page("resources/index.html", "Student resource sheets · JC Science by Theme · FIOS Learning", "Printable practical records, planning templates, CER frames, data cards, word walls and rubrics for Junior Cycle Science.", b, on="resources", depth=2)


def main():
    units, scheme_sections = parse_scheme()
    master, outcomes = parse_master()
    global OUTCOMES
    OUTCOMES = {}
    for key in STRAND_NAMES.values():
        for x in master.get(("5. Learning-outcome coverage map", key), []):
            if x[0] == "t":
                for r in x[2][1:]:
                    OUTCOMES[r[0]] = {"text": r[1]}
    build_index(units, master)
    links = build_teaching(scheme_sections)
    drawn = 0
    for i, u in enumerate(units):
        sl = clean_slides(u["n"])
        info, k = resources.make_unit(u, UNITS_META[u["n"]][1], UNITS_META[u["n"]][2], clean, OUTCOMES, sl[0] if sl else None)
        drawn += k
        build_unit(units, i, links, sl, info)
    print("drew", drawn, "PDFs")
    build_outcomes(units, master, outcomes)
    build_practicals(units, master, scheme_sections)
    build_resources()
    print("built", len(units), "units,", sum(len(u["lessons"]) for u in units), "lesson cards ->", OUT)


OUTCOMES = {}
if __name__ == "__main__":
    main()
