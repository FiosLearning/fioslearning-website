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
import extras
import links as LK
import corrections
import keywords
import new_lessons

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
    7: ("❤️", "#9b2f4b", ["04-the-digestive-system-and-nutrition", "05-the-circulatory-system", "06-the-respiratory-system", "07-respiration", "08-photosynthesis", "12-human-health", "13-microorganisms-viruses-bacteria-and-fungi"]),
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
    d = corrections.document(os.path.join(SRC, "Detailed_Scheme_to_Match_Themes.docx"), "scheme")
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
    return new_lessons.units(corrections.units(units)), sections


# ---------------------------------------------------------------- parse the master programme
def parse_master():
    d = corrections.document(os.path.join(SRC, "Junior_Cycle_Science_Master_Programme_2026-27_UPDATED.docx"), "master")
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
NAV = [("units", "Units", ""), ("finder", "Find a lesson", "finder/"), ("planner", "Year planner", "planner/"), ("outcomes", "Outcomes", "outcomes/"), ("practicals", "Practicals", "practicals/"), ("teaching", "Teaching", "teaching/"), ("cba", "CBAs", "cba/"), ("resources", "Resource sheets", "resources/")]
EXTRA = {}  # (unit, lesson) -> support / stretch / risk PDF paths


def page(path, title, desc, body, on="", depth=1, student=False):
    up = "../" * depth
    root = "../" * (depth - 1)
    links = "".join('<a href="%s%s"%s>%s</a>' % (root, href if href else "#units" if depth == 1 else "", ' class="on"' if k == on else "", t) for k, t, href in NAV)
    links = links.replace('href=""', 'href="./#units"')
    tag = "JC Science by Theme"
    home = root or "./"
    if student:
        links = '<a href="%sstudents/"%s>Revision by unit</a><a href="%sjc/">JC Science chapters</a><a href="%s">For teachers</a>' % (root, ' class="on"' if student is True else "", up, root + ("unit-%02d/" % student if student is not True else ""))
        tag = "JC Science · Students"
        home = root + "students/"
    bodyattr = ' data-unit="%s"' % student if student and student is not True else ""
    url = BASE_URL + path.replace("index.html", "")
    zipjs = '<script src="%schapterzip.js" defer></script>\n' % up if "data-zip" in body else ""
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
<body{bodyattr}>
<nav class="nav" aria-label="Main"><div class="wrap bar">
  <a class="back" href="{up}"><span aria-hidden="true">←</span><span class="t">Subjects</span></a>
  <a class="brand" href="{home}" aria-label="FIOS Learning, Junior Cycle Science by Theme home">{LOGO}<span class="bw">fios learning</span><span class="tag">{tag}</span></a>
  <button class="menu-b" id="menu-b" type="button" aria-expanded="false" aria-controls="links" aria-label="Menu">☰</button>
  <div class="links" id="links">{links}</div>
</div></nav>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div><h4>FIOS Learning</h4><p>Fios is the Irish word for knowledge. Free science resources for Irish schools, with no sign-up and no ads.</p><p><a href="{up}">← All subjects</a></p></div>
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
{zipjs}</body>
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


def pdf_sub(p):
    k = resources.pages(p)
    return "PDF · %d page%s · %s" % (k, "s" if k > 1 else "", fsize(p))


def lesson_files(info, n, un=None):
    li = info["lessons"].get(n, {}) if info else {}
    out = []
    if li.get("plan"):
        out.append(("📘", "Lesson plan", li["plan"], "PDF · %d page%s · %s" % (resources.pages(li["plan"]), "s" if resources.pages(li["plan"]) > 1 else "", fsize(li["plan"]))))
    if li.get("sheet"):
        out.append(("📗", "Student sheet", li["sheet"], "PDF · %d page%s · %s" % (resources.pages(li["sheet"]), "s" if resources.pages(li["sheet"]) > 1 else "", fsize(li["sheet"]))))
    if li.get("slides"):
        out.append(("📊", "Lesson slides", li["slides"][0], "PowerPoint · %d slides · %s" % (li["slides"][1], fsize(li["slides"][0]))))
    x = EXTRA.get((un, n), {})
    if x.get("support"):
        out.append(("🤝", "Support sheet", x["support"], "Word bank, sentence starters · " + pdf_sub(x["support"])))
    if x.get("stretch"):
        out.append(("🚀", "Stretch sheet", x["stretch"], "Challenge tasks · " + pdf_sub(x["stretch"])))
    if x.get("risk"):
        out.append(("⚠️", "Risk assessment", x["risk"], "Care practical · " + pdf_sub(x["risk"])))
    return out


def lesson(u, n):
    return next(l for l in u["lessons"] if l["n"] == n)


def lesson_card(u, l, colour, info=None):
    c = l["card"]
    lid = "lesson-%d" % l["n"]
    outs = [x.strip() for x in c.get("Outcomes", "").split(",") if x.strip()]
    sc = [x.strip().lstrip("•").strip() for x in c.get("Success criteria", "").split("\n") if x.strip()]
    h = '<details class="lc" id="%s"><summary><span class="n" style="background:%s">%d</span><span class="h"><span class="wk">Lesson %d · Week %d</span><b>%s</b><span class="li">%s</span><span class="act">%s</span></span><span class="tog"><span class="o">Open card ▾</span><span class="c">Close ▴</span></span></summary>' % (
        lid, colour, l["n"], l["n"], l["week"], e(l["title"]), para(c.get("Learning intention", "")), e("★ " + active_name(c)))
    fl = lesson_files(info, l["n"], u["n"])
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
    h += "<h4>Key words</h4><div class=\"tw\">%s</div>" % resources.kw_table(c, u["n"], "t kw3")
    h += '</div><div>'
    h += '<div class="kv"><b>Outcomes</b><div class="chips">%s</div></div>' % "".join(chip(o, "../outcomes/#" + o) for o in outs)
    h += kv("Pacing", c.get("Pacing"))
    h += kv("Prepare beforehand", c.get("Prepare beforehand"))
    h += kv("Equipment and materials", c.get("Equipment / materials"))
    saf = kv("Safety and inclusion", c.get("Safety / inclusion"))
    if c.get("Care"):
        saf = saf[:-6] + '<div class="care"><b>Care:</b> %s See <a href="../practicals/#care">practicals needing extra care</a>.</div></div>' % para(c["Care"])
        if EXTRA.get((u["n"], l["n"]), {}).get("risk"):
            saf = saf.replace("practicals needing extra care</a>.", 'practicals needing extra care</a>, and print the <a href="%s" target="_blank" rel="noopener">risk assessment</a>.' % rel(EXTRA[(u["n"], l["n"])]["risk"]))
    h += saf
    h += kv("Evidence of learning", c.get("Evidence of learning"))
    h += kv("Support and stretch", c.get("Support / Stretch"))
    h += kv("Homework (optional)", c.get("Homework (optional)"))
    h += sim_html(u["n"], l["n"])
    h += "</div></div></details>"
    return h


def sim_html(un, ln):
    items, how = LK.for_lesson(un, ln)
    if not items:
        return '<div class="kv"><b>Simulation or video</b><p class="muted">Hands-on lesson: no simulation needed.</p></div>'
    a = "".join('<a class="sim" href="%s" target="_blank" rel="noopener"><span aria-hidden="true">%s</span> %s <span class="src">%s</span></a>' % (e(url), "🖥️" if sim else "🔗", e(t), e(src)) for t, url, src, sim in items)
    return '<div class="kv"><b>Simulation or video</b>%s<p class="muted">%s</p></div>' % (a, e(how))


# ---------------------------------------------------------------- slides (cleaned public copies)
def clean_slides(u):
    n = u["n"]
    src = os.path.join(SRC, "Slides for Units", "Slides_Unit_%02d.pptx" % n)
    if not os.path.exists(src):
        return None
    p = Presentation(src)
    corrections.slides(p, n)
    new_lessons.lesson_slides(p, n)
    new_lessons.keyword_slides(p, u, resources.load_jc())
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
    b += '<div class="btns"><a class="btn p" href="#units">Choose a unit →</a><a class="btn g" href="%s" target="_blank" rel="noopener">Getting started guide (PDF)</a><a class="btn g" href="students/">Student revision pages</a></div></div>%s</div></section>' % (rel(GETTING_STARTED, 0), hero)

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
    for ic, t, p, href in [("🔎", "Find a lesson", "Search all lessons by topic, key word, outcome, strand or activity, with every printable file one click away.", "finder/"),
                           ("🗓️", "Year planner", "Make a dated, printable week-by-week plan for your own timetable, holidays and number of periods.", "planner/"),
                           ("🚦", "Getting started guide", "One printable page for departments moving from chapters to themes: what changes, what stays the same, and six steps to switch.", rel(GETTING_STARTED, 0)),
                           ("🎒", "Student revision pages", "A page per unit for students: an “I can” checklist, key words, revision notes and a quiz, with no teacher material.", "students/"),
                           ("🎓", "Classroom-Based Assessments", "Guidance, three-week timelines and planning templates for the EEI and the SSI.", "cba/"),
                           ("🧭", "Learning-outcome map", "All 46 outcomes, the units that teach each one, and which ones need retrieval because they are taught in one year only.", "outcomes/"),
                           ("🥽", "Practicals and equipment", "Every lesson's practical, the practical progression, extra-care practicals, and a full equipment and chemicals list.", "practicals/"),
                           ("📝", "Teaching and assessment", "Differentiation and inclusion, Nature of Science progression, CBA support, Big Ideas and Key Skills, and the revision plan.", "teaching/"),
                           ("🖨️", "Student resource sheets", "Practical records, planning templates, CER frames, data cards, role cards, word walls and rubrics, ready to print.", "resources/")]:
        b += '<a class="card" href="%s"><div class="e" aria-hidden="true">%s</div><h3>%s</h3><p>%s</p></a>' % (href, ic, t, p)
    b += "</div></section>"
    # The home page was simplified by hand (Dec 2026): index.html and programme/index.html are edited directly.
    # This older version is only written if there is no home page, so a rebuild never undoes the simple one.
    if not os.path.exists(os.path.join(OUT, "index.html")):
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
    b += '<div class="card"><h3>Unit resources</h3><button class="btn p" type="button" data-zip style="width:100%;border:0;font-family:inherit;cursor:pointer;margin-bottom:10px">⬇️ Download whole unit</button><div class="files">'
    if slides:
        _, ns, sz = slides
        b += '<a class="file" href="../slides/unit-%02d-slides.pptx" download><span class="fi" aria-hidden="true">📊</span><span><b>Unit %d slides</b><span>PowerPoint · %d slides · %d KB</span></span></a>' % (n, n, ns, round(sz / 1024))
    for p, t, ic, sub in (info or {}).get("unit", []):
        b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s · PDF · %d pages</span></span></a>' % (rel(p), ic, e(t), e(sub), resources.pages(p))
    b += '</div><p style="margin:10px 0 0;font-size:.9rem;color:var(--muted)">Slides are editable .pptx files for PowerPoint, Google Slides or Keynote; speaker notes hold the preparation, teacher notes and expected answers. <a href="#resources">Every resource for this unit →</a></p></div>'
    b += '<div class="card"><h3>🎒 For your students</h3><p style="margin:0 0 8px;font-size:.94rem">A revision page with the “I can” checklist, key words, revision notes and a quiz, and no teacher material. Share the link with your class.</p><p style="margin:0"><a href="../students/unit-%02d/">Student page for Unit %d →</a></p></div>' % (n, n)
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
    b = '<h2 class="s" id="resources">All resources for this unit</h2><p class="lead" style="margin-bottom:12px">Everything you need to teach the unit: whole-unit packs, a lesson plan, slides and three versions of the student sheet (standard, support and stretch) for every lesson, and the student revision resources from the matching FIOS chapters.</p>'
    b += '<div class="rgrid">'
    if slides:
        _, ns, sz = slides
        b += '<a class="file" href="../slides/unit-%02d-slides.pptx" download><span class="fi" aria-hidden="true">📊</span><span><b>Unit slides</b><span>All lessons · PowerPoint · %d slides · %d KB</span></span></a>' % (n, ns, round(sz / 1024))
    for p, t, ic, sub in (info or {}).get("unit", []):
        b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s · PDF · %d pages · %s</span></span></a>' % (rel(p), ic, e(t), e(sub), resources.pages(p), fsize(p))
    b += "</div>"
    b += '<h3 class="s3">Lesson by lesson</h3><div class="tw"><table class="t"><thead><tr><th>Lesson</th><th>Lesson plan</th><th>Student sheet</th><th>Support</th><th>Stretch</th><th>Slides</th></tr></thead><tbody>'
    for l in u["lessons"]:
        fl = {t: (p, sub) for ic, t, p, sub in lesson_files(info, l["n"], n)}
        cell = lambda k, dl=False: ('<a href="%s"%s>%s</a><br><span class="fmt">%s</span>' % (rel(fl[k][0]), " download" if dl else ' target="_blank" rel="noopener"', "Download" if dl else "Open", e(fl[k][1][fl[k][1].find("PDF"):] if "PDF" in fl[k][1] else fl[k][1]))) if k in fl else "–"
        b += '<tr><td><a href="#lesson-%d">%d. %s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (l["n"], l["n"], e(l["title"]), cell("Lesson plan"), cell("Student sheet"), cell("Support sheet"), cell("Stretch sheet"), cell("Lesson slides", True))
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


def year_units(cell, year, taught):
    """Units for one year of the outcome map: taught in a lesson first, then those that only touch it, in brackets."""
    named = {int(x) for x in re.findall(r"U(\d+)", cell)}
    plain = [x for x in taught if (x - 1) // 4 == year]
    touch = sorted(named - set(plain))
    return ", ".join(["U%d" % x for x in plain] + ["(U%d)" % x for x in touch]) or "–"


def build_outcomes(units, master, outcomes):
    taught = {}
    for u in units:
        for o in {x.strip() for l in u["lessons"] for x in l["card"].get("Outcomes", "").split(",") if x.strip()}:
            taught.setdefault(o, []).append(u["n"])
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Learning outcomes</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Learning-outcome map</h1>'
    b += '<p class="lead">The specification has 46 learning outcomes: Nature of Science 10, Earth &amp; Space 8, Chemical World 10, Physical World 8 and Biological World 10. They are three-year outcomes, so they are introduced, developed and revisited rather than completed in one unit. The unit columns show where each outcome is taught; a unit in brackets touches the outcome without teaching it directly.</p>'
    b += '<p class="note">Outcomes taught in one year only, or with no 3rd-Year unit, need regular retrieval to stay secure for the June examination. They are flagged below. See the <a href="../teaching/#revision">retrieval and revision plan</a>.</p>'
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
            cols = [year_units(s, k, taught.get(oc, [])) for k, s in enumerate(cols[:3])]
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
    b += '<h3 style="margin:18px 0 8px" id="risk">Printable risk assessments</h3><p class="lead" style="margin-bottom:10px">One for every practical with a red Care box: hazards, who is at risk, controls, first aid, disposal, a safer alternative and a sign-off line. They are templates to adapt to your own room and class, checked against your school\'s safety statement.</p><div class="rgrid">'
    for u in units:
        for l in u["lessons"]:
            rp = EXTRA.get((u["n"], l["n"]), {}).get("risk")
            if rp:
                b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">⚠️</span><span><b>Unit %d, Lesson %d: %s</b><span>%s · %s</span></span></a>' % (rel(rp), u["n"], l["n"], e(l["title"]), e(active_name(l["card"])), pdf_sub(rp))
    b += "</div>"
    # every practical
    b += '<h2 class="s" id="all">Every practical, unit by unit</h2><p class="lead">The ★ active task for each of the %d lessons, with equipment and safety. Open the unit for the full lesson card.</p>' % sum(len(u["lessons"]) for u in units)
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
    also = tab("10.5 Items the lesson practicals need that the audit does not list").replace("</tbody>", "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % e(x) for x in r) for r in new_lessons.ITEMS) + "</tbody>")
    b += '<h2 class="s">Items the lesson practicals also need</h2>' + also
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
    s8p = [x for x in s8 if x[0] == "p" and not x[1].startswith("Heading")]  # sub-headings are added below
    approach = s8p[:5]
    b += '<h2 class="s" id="approach">Teaching and learning approach (all units)</h2><div class="card prose"><ul>%s</ul></div>' % "".join("<li>%s</li>" % para(x[2]) for x in approach)
    t8 = [x for x in s8 if x[0] == "t"]
    b += '<h2 class="s" id="inclusion">Differentiation and inclusion</h2>' + (table_html(t8[0][2]) if t8 else "")
    lit = [x[2] for x in s8p[5:8]]
    b += '<div class="card prose" style="margin-top:14px"><h3 style="margin-top:0">Literacy and numeracy across the programme</h3><ul>%s</ul></div>' % "".join("<li>%s</li>" % para(x) for x in lit)
    s7 = S.get("7. Assessment and Classroom-Based Assessment", [])
    t7 = [x for x in s7 if x[0] == "t"]
    p7 = [x[2] for x in s7 if x[0] == "p" and not x[1].startswith("Heading")]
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


def build_resources(units):
    d = corrections.document(os.path.join(SRC, "Student_Resource_Pack.docx"), "pack")
    out, cur, inlist = [], None, False
    walls = False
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
            if R[0][0] == "Unit" and R[0][1].startswith("Key words"):  # word walls: every word with both meanings
                chapters = resources.load_jc()
                for u in units:
                    cur.append("<h3>Unit %d: %s</h3>" % (u["n"], e(u["title"])))
                    cur.append('<div class="tw">%s</div>' % keywords.table(keywords.entries(keywords.unit_words(u), u["n"], chapters), "t kw3 kwt"))
                walls = True
                continue
            if R[0][0] == "Year" and "CO₂" in R[0][1]:
                R.append(["2025", "427"])  # NOAA annual mean 427.35 ppm
            blanks = sum(1 for r in R for c in r if not c.strip())
            write = blanks > 0
            twocol_form = all(len(r) <= 2 for r in R) and write
            R2 = [[c.replace(" /  /  / ", "").replace(" /  / ", "").replace(" / ", "") if c.strip(" /") == "" else re.sub(r"(\s*/\s*)+$", "", c) for c in r] for r in R]
            cur.append(table_html(R2, head=not twocol_form, write=write))
    if cur is not None:
        if inlist:
            cur.append("</ul>")
        out.append(cur)
    assert walls, "R15 word walls table not found"
    out.sort(key=lambda c: int(re.search(r'id="r(\d+)"', c[0]).group(1)))
    toc.sort(key=lambda x: int(x[0][1:]))
    # one printable PDF per sheet, plus the whole set
    rd = os.path.join(OUT, "files", "resource-sheets")
    os.makedirs(rd, exist_ok=True)
    jobs, bodies, pdfs = [], [], {}
    for (rid, title), c in zip(toc, out):
        inner = "".join(c[1:])
        body = resources.band("#173a24", "Student resource sheet · JC Science by Theme", title, "Name: ____________________<br>Class: ________") + inner
        bodies.append(body)
        pth = os.path.join(rd, "%s-%s.pdf" % (rid.upper(), re.sub(r"[^a-z0-9]+", "-", title.split(".", 1)[1].lower()).strip("-")[:48]))
        jobs.append((resources.doc(title, "#173a24", body, title.split(".")[0] + " · Student resource sheet"), pth))
        pdfs[rid] = pth
    allp = os.path.join(rd, "all-resource-sheets.pdf")
    jobs.append((resources.doc("Student resource sheets R1–R16", "#173a24", '<div class="pb"></div>'.join(bodies), "Student resource sheets"), allp))
    resources.render(jobs)
    for i, (rid, title) in enumerate(toc):
        out[i][0] = out[i][0].replace("<h2>", '<div class="rsh"><h2>', 1).replace("</h2>", '</h2><a class="pbtn" href="%s" target="_blank" rel="noopener">🖨️ Open PDF to print <span>%s</span></a></div>' % (rel(pdfs[rid]), pdf_sub(pdfs[rid])), 1)
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Student resource sheets</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Student resource sheets</h1>'
    b += '<p class="lead">Printable templates, data cards, role cards, word walls and rubrics used by the lesson cards. Data values are rounded and should be checked against the cited source before use; fictional data are labelled. Each sheet opens as a PDF, ready to print or save.</p>'
    b += '<div class="rgrid" style="margin-bottom:18px"><a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">🖨️</span><span><b>All sixteen sheets</b><span>One PDF to print the whole set · %s</span></span></a></div>' % (rel(allp), pdf_sub(allp))
    if intro_table:
        R = [["Sheet", "Resource (and where it is used)", "PDF"]] + [r + ["R%s" % re.sub(r"\D", "", r[0])] for r in intro_table[1:]]
        t = table_html(R)
        t = re.sub(r"<td>R(\d+)</td>(.*?)<td>R\d+</td>", lambda m: '<td><a href="#r%s">R%s</a></td>%s<td><a href="%s" target="_blank" rel="noopener">Open PDF</a></td>' % (m.group(1), m.group(1), m.group(2), rel(pdfs["r" + m.group(1)])), t, flags=re.S)
        b += t
    b += '<div style="margin-top:22px">' + "".join("".join(c) + "</section>" for c in out) + "</div></div>"
    global RSHEETS
    RSHEETS = pdfs
    page("resources/index.html", "Student resource sheets · JC Science by Theme · FIOS Learning", "Printable practical records, planning templates, CER frames, data cards, word walls and rubrics for Junior Cycle Science.", b, on="resources", depth=2)



# ---------------------------------------------------------------- CBA support
def build_cba(units, cba_docs):
    def lk(un, ln):
        l = lesson(units[un - 1], ln)
        return '<a href="../unit-%02d/#lesson-%d">Unit %d, Lesson %d: %s</a>' % (un, ln, un, ln, e(l["title"]))
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Classroom-Based Assessments</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Classroom-Based Assessments</h1>'
    b += '<p class="lead">Guidance, sample timelines and planning templates for the two Junior Cycle Science CBAs, and where this programme prepares students for each one. Planning support only: judge student work against the official Features of Quality.</p>'
    b += '<nav class="toc"><a href="#check">Check this year</a><a href="#eei">CBA 1: EEI</a><a href="#ssi">CBA 2: SSI</a><a href="#timelines">Timelines</a><a href="#support">Reasonable support</a><a href="#templates">Templates</a><a href="#after">After the CBA</a></nav>'
    b += ('<div class="note" id="check" style="margin:6px 0 22px"><b>Check this year\'s arrangements first.</b> Junior Cycle assessment arrangements have changed in recent years. Under Circular 0062/2026, students in third year in 2026/27 or 2027/28 do not complete the Assessment Task and the final examination carries 100% of the marks. Schools choose one or two CBAs in each subject, with a minimum of one. '
          'Before you plan dates, read <a href="https://assets.gov.ie/static/documents/c55b45ac/JC_Circular_2026_20-05-26_Eng_clean.pdf" target="_blank" rel="noopener">Circular 0062/2026</a> (Junior Cycle arrangements for 2026/27) and the current key dates from <a href="https://www.oide.ie/" target="_blank" rel="noopener">Oide</a> and the NCCA on <a href="https://www.curriculumonline.ie/junior-cycle/junior-cycle-subjects/science/" target="_blank" rel="noopener">curriculumonline.ie</a>.</div>')
    b += '<div class="g2">'
    b += ('<div class="card prose" id="eei"><h2 style="margin-top:0">🔬 CBA 1: Extended Experimental Investigation</h2>'
          '<p><b>When:</b> 2nd Year, completed by the end of the year, over about three weeks of class time.</p>'
          '<p><b>What students do:</b> pose their own question, research the science, form a hypothesis, plan a safe fair test, collect and analyse primary data, draw a conclusion from evidence, evaluate the method and communicate the investigation.</p>'
          '<p><b>Where this programme prepares for it:</b> the investigation skills in every 1st Year unit, then 2nd Year Units 5 to 8, which build planning, variables and evaluation step by step. Good rehearsals:</p><ul>'
          '<li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul></div>') % (lk(1, 10), lk(5, 6), lk(7, 10), lk(8, 8))
    b += ('<div class="card prose" id="ssi"><h2 style="margin-top:0">🌍 CBA 2: Science in Society Investigation</h2>'
          '<p><b>When:</b> 3rd Year, usually at the end of the first term or early in the second term, over about three weeks.</p>'
          '<p><b>What students do:</b> research a science-related issue in society, use and evaluate secondary sources, separate evidence from opinion, consider different points of view and reach an evidence-based conclusion. They present it as a report, multimodal presentation, webpage, model or podcast.</p>'
          '<p><b>Where this programme prepares for it:</b> source and claims work in 2nd Year Units 5 and 8, then 3rd Year Units 9 and 10. Good rehearsals:</p><ul>'
          '<li>%s</li><li>%s</li><li>%s</li><li>%s (direct preparation)</li></ul></div>') % (lk(7, 9), lk(5, 8), lk(10, 8), lk(10, 9))
    b += "</div>"
    b += '<h2 class="s" id="timelines">Sample three-week timelines</h2><p class="lead">Assumes four class periods a week. Move the weeks to fit your timetable and the dates in your school calendar.</p>'
    for name, rows in (("CBA 1: Extended Experimental Investigation (2nd Year)", extras.TIMELINE_EEI), ("CBA 2: Science in Society Investigation (3rd Year)", extras.TIMELINE_SSI)):
        b += '<h3 style="margin:16px 0 8px">%s</h3>' % e(name) + table_html([["When", "Lessons", "What happens"]] + [list(r) for r in rows])
    b += ('<h2 class="s" id="support">Reasonable support</h2><div class="g2"><div class="card prose"><h3 style="margin-top:0">✅ You can</h3><ul><li>Clarify what the task requires.</li><li>Use the NCCA annotated examples to explain the Features of Quality.</li>'
          '<li>Give instructions at set points so students keep to time.</li><li>Check every EEI plan for safety before practical work starts.</li><li>Provide supports for students with special educational needs, in line with how they normally work in class.</li></ul></div>'
          '<div class="card prose"><h3 style="margin-top:0">🚫 Avoid</h3><ul><li>Giving students their question or issue.</li><li>Editing or correcting drafts.</li><li>Giving so much guidance that the work is no longer the student\'s own.</li><li>Using rubrics from class practice in place of the official Features of Quality.</li></ul></div></div>')
    b += '<h2 class="s" id="templates">Planning templates to print</h2><p class="lead" style="margin-bottom:12px">For students to plan and track their own work, and for teachers to plan the three weeks. None of these is a marking scheme.</p><div class="rgrid">'
    for p, t, ic, sub in cba_docs:
        b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s · %s</span></span></a>' % (rel(p), ic, e(t), e(sub), pdf_sub(p))
    for rid, t, ic, sub in (("r6", "R6. Investigation planning templates", "📋", "Structured, guided and open versions by year"), ("r7", "R7. Source-evaluation grid", "🔎", "For checking SSI sources"), ("r16", "R16. Reflection and SLAR meeting plan", "🪞", "Student reflection and department meeting steps")):
        if RSHEETS.get(rid):
            b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">%s</span><span><b>%s</b><span>%s · %s</span></span></a>' % (rel(RSHEETS[rid]), ic, e(t), e(sub), pdf_sub(RSHEETS[rid]))
    b += "</div>"
    b += ('<h2 class="s" id="after">After the CBA</h2><div class="card prose"><p>Teachers judge each student\'s work against the official Features of Quality using the four descriptors: <b>Exceptional</b>, <b>Above expectations</b>, <b>In line with expectations</b> and <b>Yet to meet expectations</b>. '
          'Each CBA is followed by a Subject Learning and Assessment Review (SLAR) meeting, where teachers share samples and agree a common understanding of the descriptors. Resource sheet R16 has a meeting plan and a student reflection template.</p>'
          '<p>The Features of Quality, annotated examples and guidelines are on <a href="https://www.curriculumonline.ie/junior-cycle/junior-cycle-subjects/science/" target="_blank" rel="noopener">curriculumonline.ie</a>. This site does not publish marking material.</p></div>')
    b += "</div>"
    page("cba/index.html", "Classroom-Based Assessments · JC Science by Theme · FIOS Learning", "Guidance, three-week timelines and planning templates for the Junior Cycle Science Extended Experimental Investigation and Science in Society Investigation.", b, on="cba", depth=2)


# ---------------------------------------------------------------- lesson finder
TYPES = [("Fieldwork", ("fieldwork",)), ("Practical", ("practical", "investigation", "data collection")), ("Model or simulation", ("model", "simulation")),
         ("Design and build", ("design", "build")), ("Card sort or game", ("card", "game")), ("Discussion or role-play", ("discussion", "role", "jigsaw", "cooperative")),
         ("Data and research", ("data", "station", "audit", "planning")), ("Presentation", ("presentation",))]


def act_type(card):
    m = re.search(r"★ Active learning:\s*(.*?)\s*(\(([^()]*(\([^()]*\))?[^()]*)\))?\s*$", card.get("Lesson flow", ""), re.M)
    k = (m.group(3) or m.group(1) if m else "").lower()
    for name, keys in TYPES:
        if any(x in k for x in keys):
            return name
    return "Other"


def lesson_index(units):
    out = []
    for u in units:
        ic, col, _ = UNITS_META[u["n"]]
        for l in u["lessons"]:
            c = l["card"]
            outs = [x.strip() for x in c.get("Outcomes", "").split(",") if x.strip()]
            sims, _ = LK.for_lesson(u["n"], l["n"])
            x = EXTRA.get((u["n"], l["n"]), {})
            out.append({
                "u": u["n"], "n": l["n"], "w": l["week"], "t": l["title"], "y": u["year"][0], "ut": u["title"], "c": col, "i": ic,
                "li": clean(c.get("Learning intention", "")), "a": active_name(c), "ty": act_type(c), "o": outs,
                "s": sorted({re.match(r"[A-Z]+", o).group(0) for o in outs if re.match(r"[A-Z]+", o)}),
                "k": keywords.entries(keywords.split(c.get("Key words", "")), u["n"], resources.load_jc()), "care": bool(c.get("Care")),
                "sim": [[t, url] for t, url, src, isim in sims],
                "f": {"plan": rel(info_path(u["n"], l["n"], "plan"), 1), "sheet": rel(info_path(u["n"], l["n"], "sheet"), 1),
                      "sup": rel(x["support"], 1) if x.get("support") else "", "str": rel(x["stretch"], 1) if x.get("stretch") else "", "risk": rel(x["risk"], 1) if x.get("risk") else ""},
            })
    return out


def info_path(un, ln, kind):
    return os.path.join(OUT, "files", "unit-%02d" % un, "L%02d-%s.pdf" % (ln, "lesson-plan" if kind == "plan" else "student-sheet"))


FINDER_JS = r"""
(function(){
var D=window.LESSONS,q=document.getElementById("fq"),fy=document.getElementById("fy"),fu=document.getElementById("fu"),fs=document.getElementById("fs"),fo=document.getElementById("fo"),ft=document.getElementById("ft"),fc=document.getElementById("fc"),fsim=document.getElementById("fsim"),res=document.getElementById("fres"),cnt=document.getElementById("fcount");
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function opt(sel,vals){vals.forEach(function(v){var o=document.createElement("option");o.value=v[0];o.textContent=v[1];sel.appendChild(o)})}
var us={},os={},ts={};D.forEach(function(d){us[d.u]=d.ut;d.o.forEach(function(o){os[o]=1});ts[d.ty]=1});
opt(fu,Object.keys(us).map(function(k){return[k,"Unit "+k+": "+us[k]]}));
opt(fo,Object.keys(os).sort(function(a,b){var x=a.match(/([A-Z]+)(\d+)/),y=b.match(/([A-Z]+)(\d+)/);return x[1]==y[1]?x[2]-y[2]:x[1]<y[1]?-1:1}).map(function(k){return[k,k]}));
opt(ft,Object.keys(ts).sort().map(function(k){return[k,k]}));
var P=new URLSearchParams(location.search);[["q",q],["y",fy],["u",fu],["s",fs],["o",fo],["t",ft]].forEach(function(p){if(P.get(p[0]))p[1].value=P.get(p[0])});
if(P.get("care"))fc.checked=true;if(P.get("sim"))fsim.checked=true;
function hl(s,w){if(!w)return esc(s);var i=s.toLowerCase().indexOf(w);return i<0?esc(s):esc(s.slice(0,i))+"<mark>"+esc(s.slice(i,i+w.length))+"</mark>"+esc(s.slice(i+w.length))}
function run(){
 var w=q.value.trim().toLowerCase(),n=0,h="";
 D.forEach(function(d){
  if(fy.value&&d.y!=fy.value)return;if(fu.value&&d.u!=fu.value)return;if(fs.value&&d.s.indexOf(fs.value)<0)return;
  if(fo.value&&d.o.indexOf(fo.value)<0)return;if(ft.value&&d.ty!=ft.value)return;if(fc.checked&&!d.care)return;if(fsim.checked&&!d.sim.length)return;
  if(w){var hay=[d.t,d.ut,d.li,d.a,d.k.map(function(k){return k[0]}).join(" "),d.o.join(" ")].join(" ").toLowerCase();if(w.split(/\s+/).some(function(x){return hay.indexOf(x)<0}))return}
  n++;
  var f=d.f,files='<a href="'+f.plan+'" target="_blank" rel="noopener">Plan</a><a href="'+f.sheet+'" target="_blank" rel="noopener">Sheet</a>'+(f.sup?'<a href="'+f.sup+'" target="_blank" rel="noopener">Support</a>':'')+(f.str?'<a href="'+f.str+'" target="_blank" rel="noopener">Stretch</a>':'')+(f.risk?'<a href="'+f.risk+'" target="_blank" rel="noopener">⚠️ Risk assessment</a>':'');
  d.sim.forEach(function(s){files+='<a href="'+esc(s[1])+'" target="_blank" rel="noopener">🖥️ '+esc(s[0])+'</a>'});
  h+='<article class="fl"><a class="flh" href="../unit-'+("0"+d.u).slice(-2)+'/#lesson-'+d.n+'"><span class="n" style="background:'+d.c+'">'+d.n+'</span><span><span class="wk">'+d.i+' '+d.y+(d.y=="1"?"st":d.y=="2"?"nd":"rd")+' Year · Unit '+d.u+': '+esc(d.ut)+' · Week '+d.w+'</span><b>'+hl(d.t,w)+'</b></span></a>'+
   '<p>'+hl(d.li,w)+'</p><p class="fa">★ '+hl(d.a,w)+' <span class="tag2">'+esc(d.ty)+'</span>'+(d.care?' <span class="tag2 care2">Care</span>':'')+'</p>'+
   '<div class="chips">'+d.o.map(function(o){return'<a class="chip '+o.replace(/\d+/,"").toLowerCase().replace("nos","ns")+'" href="../outcomes/#'+o+'">'+o+'</a>'}).join("")+'</div>'+
   '<details class="fk"><summary><b>Key words:</b> '+hl(d.k.map(function(k){return k[0]}).join(", "),w)+'</summary><div class="tw"><table class="t kw3"><thead><tr><th>Key word</th><th>Scientific definition</th><th>Simple English</th></tr></thead><tbody>'+d.k.map(function(k){return'<tr><td>'+esc(k[0])+'</td><td>'+esc(k[1])+'</td><td>'+esc(k[2])+'</td></tr>'}).join("")+'</tbody></table></div></details><div class="ff">'+files+'</div></article>'});
 res.innerHTML=h||'<p class="lead">No lessons match. Try fewer filters.</p>';cnt.textContent=n+" of "+D.length+" lessons";
 var s=new URLSearchParams();[["q",q],["y",fy],["u",fu],["s",fs],["o",fo],["t",ft]].forEach(function(p){if(p[1].value)s.set(p[0],p[1].value)});if(fc.checked)s.set("care",1);if(fsim.checked)s.set("sim",1);
 history.replaceState(null,"",location.pathname+(s.toString()?"?"+s:""));
}
[q,fy,fu,fs,fo,ft,fc,fsim].forEach(function(x){x.addEventListener("input",run);x.addEventListener("change",run)});
document.getElementById("freset").addEventListener("click",function(){q.value="";[fy,fu,fs,fo,ft].forEach(function(x){x.value=""});fc.checked=fsim.checked=false;run()});
run();})();
"""


def build_finder(units):
    data = lesson_index(units)
    os.makedirs(os.path.join(OUT, "finder"), exist_ok=True)
    with open(os.path.join(OUT, "finder", "lessons.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    b = '<div class="wrap"><p class="crumb"><a href="../">JC Science by Theme</a> › Find a lesson</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Find a lesson</h1>'
    b += '<p class="lead">Search all %d lessons by topic, key word, learning outcome, strand or type of activity. Every result links to its lesson card and printable files.</p>' % len(data)
    b += ('<form class="finder" onsubmit="return false"><label class="fq"><span>Search</span><input id="fq" type="search" placeholder="Try: enzyme, density, fair test, BW4" autocomplete="off"></label>'
          '<label><span>Year</span><select id="fy"><option value="">All years</option><option value="1">1st Year</option><option value="2">2nd Year</option><option value="3">3rd Year</option></select></label>'
          '<label><span>Unit</span><select id="fu"><option value="">All units</option></select></label>'
          '<label><span>Strand</span><select id="fs"><option value="">All strands</option>%s</select></label>'
          '<label><span>Outcome</span><select id="fo"><option value="">All outcomes</option></select></label>'
          '<label><span>Activity</span><select id="ft"><option value="">All activities</option></select></label>'
          '<div class="fchk"><label><input id="fc" type="checkbox"> Care practicals only</label><label><input id="fsim" type="checkbox"> Has a simulation or video</label><button class="tbtn" id="freset" type="button">Clear</button></div></form>') % "".join(
        '<option value="%s">%s</option>' % (k, e(v)) for k, v in STRAND_NAMES.items())
    b += '<p class="fcount" id="fcount" aria-live="polite"></p><div id="fres" class="fres"></div></div>'
    b += "<script>window.LESSONS=%s;</script><script>%s</script>" % (json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"), FINDER_JS)
    page("finder/index.html", "Find a lesson · JC Science by Theme · FIOS Learning", "Search and filter all %d Junior Cycle Science lessons by topic, key word, learning outcome, strand and activity type." % len(data), b, on="finder", depth=2)
    return data


# ---------------------------------------------------------------- pacing planner
def planner_data(units):
    out = []
    for u in units:
        ic, col, _ = UNITS_META[u["n"]]
        items, flex = [], []
        last = None
        for r in u["planner"][1:]:
            wk, p1, p2 = r[0], r[1], r[2]
            for cell in (p1, p2):
                m = re.match(r"L(\d+)(?::\s*(.*)| continued.*)", cell)
                if wk.startswith("Flex"):
                    flex.append({"t": re.sub(r"^Period \d: ", "", cell), "l": 0, "k": "flex"})
                    continue
                if m:
                    ln = int(m.group(1))
                    last = ln
                    title = m.group(2) or (lesson(u, ln)["title"] + " (continued)")
                    items.append({"t": title, "l": ln, "k": "cont" if "continued" in cell else "lesson"})
                elif cell.startswith("Consolidate"):
                    items.append({"t": "L%d consolidate and extend (Period 2 plan)" % last if last else "Consolidate and extend", "l": last or 0, "k": "p2"})
                else:
                    items.append({"t": cell, "l": last or 0, "k": "other"})
        out.append({"u": u["n"], "t": u["title"], "y": int(u["year"][0]), "c": col, "i": ic, "tm": u["timing"], "items": items, "flex": flex})
    return out


PLANNER_JS = r"""
(function(){
var U=window.PLAN,K="jcthemes-planner-v1",$=function(i){return document.getElementById(i)};
var st=JSON.parse(localStorage.getItem(K)||"null")||{};
function fmt(d){return d.toLocaleDateString("en-IE",{day:"numeric",month:"short"})}
function iso(d){return d.getFullYear()+"-"+("0"+(d.getMonth()+1)).slice(-2)+"-"+("0"+d.getDate()).slice(-2)}
function monday(s){var d=new Date(s+"T12:00:00");var k=(d.getDay()+6)%7;d.setDate(d.getDate()-k);return d}
function defaults(){var now=new Date(),y=now.getMonth()>=6?now.getFullYear():now.getFullYear()-1;return{year:"1",start:y+"-09-01",end:(y+1)+"-05-28",ppw:"2",flex:false,assess:true,off:[iso(monday(y+"-12-25")),iso(monday((y+1)+"-01-01"))],units:null}}
st=Object.assign(defaults(),st);
$("py").value=st.year;$("ps").value=st.start;$("pe").value=st.end;$("pp").value=st.ppw;$("pf").checked=st.flex;$("pa").checked=st.assess;
function unitBoxes(){var h="";U.filter(function(u){return u.y==st.year}).forEach(function(u){var on=!st.units||st.units.indexOf(u.u)>=0;h+='<label class="pu"><input type="checkbox" value="'+u.u+'"'+(on?" checked":"")+'> <span style="background:'+u.c+'"></span>'+u.i+" Unit "+u.u+": "+u.t+"</label>"});$("pun").innerHTML=h;
 [].forEach.call($("pun").querySelectorAll("input"),function(x){x.addEventListener("change",function(){st.units=[].map.call($("pun").querySelectorAll("input:checked"),function(y){return+y.value});save()})})}
function save(){localStorage.setItem(K,JSON.stringify(st));draw()}
function weeks(){var a=[],d=monday(st.start),end=new Date(st.end+"T12:00:00");for(var i=0;i<60&&d<=end;i++){a.push(new Date(d));d.setDate(d.getDate()+7)}return a}
function draw(){
 var W=weeks(),ppw=+st.ppw,seq=[];
 U.filter(function(u){return u.y==st.year&&(!st.units||st.units.indexOf(u.u)>=0)}).forEach(function(u){
  u.items.forEach(function(it){seq.push({u:u,it:it})});
  if(st.flex)u.flex.forEach(function(it){seq.push({u:u,it:it})});
  if(st.assess)seq.push({u:u,it:{t:"End-of-unit assessment and review",l:0,k:"assess"}});
 });
 var wl="";W.forEach(function(w,i){var k=iso(w),off=st.off.indexOf(k)>=0;wl+='<label class="pw'+(off?" off":"")+'"><input type="checkbox" value="'+k+'"'+(off?"":" checked")+'> '+fmt(w)+"</label>"});$("pwk").innerHTML=wl;
 [].forEach.call($("pwk").querySelectorAll("input"),function(x){x.addEventListener("change",function(){var k=x.value,i=st.off.indexOf(k);if(x.checked){if(i>=0)st.off.splice(i,1)}else if(i<0)st.off.push(k);save()})});
 var avail=W.filter(function(w){return st.off.indexOf(iso(w))<0}),cap=avail.length*ppw,p=0,h="",cur=null,tw=0;
 W.forEach(function(w){var k=iso(w);
  if(st.off.indexOf(k)>=0){h+='<tr class="hol"><td>'+fmt(w)+'</td><td colspan="2">No classes (holiday, exams or other)</td></tr>';return}
  tw++;var cells=[];for(var j=0;j<ppw;j++){var s=seq[p++];if(!s){cells.push('<span class="spare">Spare period: revision, catch-up or retrieval</span>');continue}
   var href="../unit-"+("0"+s.u.u).slice(-2)+"/"+(s.it.l?"#lesson-"+s.it.l:""),lab=(s.it.l&&s.it.k!="p2"&&s.it.k!="other"?"L"+s.it.l+": ":"")+s.it.t;
   cells.push('<a class="k-'+s.it.k+'" href="'+href+'"><i style="background:'+s.u.c+'"></i>'+lab+"</a>")}
  var us=[];for(var q=p-ppw;q<p;q++){if(seq[q]&&us.indexOf(seq[q].u)<0)us.push(seq[q].u)}
  h+="<tr><td>"+fmt(w)+'<span class="wn">Week '+tw+"</span></td><td>"+us.map(function(u){return u.i+" Unit "+u.u}).join(", ")+"</td><td>"+cells.join("")+"</td></tr>"});
 $("ptb").innerHTML=h;
 var need=seq.length,msg=need<=cap?"<b>The plan fits.</b> "+need+" periods planned in "+cap+" available ("+(cap-need)+" spare for revision and catch-up).":"<b>Not enough time.</b> The plan needs "+need+" periods but you have "+cap+". "+(need-cap)+" periods will not fit: untick a unit, untick flex weeks, or add more periods a week.";
 $("psum").innerHTML=msg;$("psum").className="note "+(need<=cap?"ok":"warn");
 var left=seq.slice(cap);$("pleft").innerHTML=left.length?"<h3>Does not fit</h3><ul>"+left.map(function(s){return"<li>Unit "+s.u.u+": "+s.it.t+"</li>"}).join("")+"</ul>":"";
 $("ptitle").textContent=["","1st","2nd","3rd"][st.year]+" Year Science plan, "+fmt(new Date(st.start+"T12:00:00"))+" to "+fmt(new Date(st.end+"T12:00:00"))+", "+ppw+" periods a week";
}
$("py").addEventListener("change",function(){st.year=this.value;st.units=null;unitBoxes();save()});
$("ps").addEventListener("change",function(){st.start=this.value;save()});$("pe").addEventListener("change",function(){st.end=this.value;save()});
$("pp").addEventListener("change",function(){st.ppw=this.value;save()});$("pf").addEventListener("change",function(){st.flex=this.checked;save()});$("pa").addEventListener("change",function(){st.assess=this.checked;save()});
$("pprint").addEventListener("click",function(){window.print()});
$("preset").addEventListener("click",function(){localStorage.removeItem(K);st=defaults();$("py").value=st.year;$("ps").value=st.start;$("pe").value=st.end;$("pp").value=st.ppw;$("pf").checked=st.flex;$("pa").checked=st.assess;unitBoxes();save()});
unitBoxes();draw();})();
"""


def build_planner(units):
    data = planner_data(units)
    b = '<div class="wrap"><p class="crumb noprint"><a href="../">JC Science by Theme</a> › Year planner</p><h1 class="noprint" style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Year planner</h1>'
    b += '<p class="lead noprint">Turn the programme into a dated week-by-week plan for your class. Set your start and end dates, how many science periods you have each week, and untick any week with no classes (mid-term, Easter, exams, school trips). The two Christmas weeks start unticked. The plan updates as you go and is saved in this browser.</p>'
    b += ('<div class="planner noprint"><div class="pc"><label><span>Year group</span><select id="py"><option value="1">1st Year</option><option value="2">2nd Year</option><option value="3">3rd Year</option></select></label>'
          '<label><span>First week of classes</span><input id="ps" type="date"></label><label><span>Last week of classes</span><input id="pe" type="date"></label>'
          '<label><span>Science periods a week</span><select id="pp"><option value="2">2 (as the scheme assumes)</option><option value="3">3</option><option value="4">4</option><option value="5">5</option></select></label>'
          '<label class="ck"><input id="pf" type="checkbox"> Include each unit\'s flex week</label><label class="ck"><input id="pa" type="checkbox"> Add an end-of-unit assessment period</label></div>'
          '<div class="pc"><h3>Units to include</h3><div id="pun"></div><h3 style="margin-top:14px">Weeks with classes</h3><p class="small">Untick any week with no science classes.</p><div id="pwk" class="pwk"></div>'
          '<p style="margin-top:12px"><button class="tbtn" id="pprint" type="button">🖨️ Print the plan</button> <button class="tbtn" id="preset" type="button">Start again</button></p></div></div>')
    b += '<div id="psum" class="note"></div><div id="pleft" class="noprint"></div>'
    b += '<h2 class="s" id="ptitle"></h2><div class="tw"><table class="t ptab"><thead><tr><th>Week of</th><th>Unit</th><th>Periods</th></tr></thead><tbody id="ptb"></tbody></table></div>'
    b += '<p class="small" style="margin-top:10px">Each unit runs in the order of the scheme. Where a week has one lesson, its second period is the lesson card\'s ready-made Period 2 plan (consolidate and extend). Lesson links open the lesson card.</p></div>'
    b += "<script>window.PLAN=%s;</script><script>%s</script>" % (json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"), PLANNER_JS)
    page("planner/index.html", "Year planner · JC Science by Theme · FIOS Learning", "Make a dated, printable week-by-week Junior Cycle Science plan for your own timetable and school calendar.", b, on="planner", depth=2)



# ---------------------------------------------------------------- student pages (no teacher material)
SKINDS = [("notes", "📖", "Revision notes"), ("vis", "🖼️", "Visual summary"), ("kw", "🔤", "Key words"), ("ws", "📝", "Worksheets"), ("puz", "🧩", "Puzzles")]

STUDENT_JS = r"""
(function(){var k="jcthemes-ican-"+document.body.getAttribute("data-unit");var s=JSON.parse(localStorage.getItem(k)||"{}");
[].forEach.call(document.querySelectorAll(".ican input"),function(c){c.checked=!!s[c.value];c.addEventListener("change",function(){s[c.value]=c.checked;localStorage.setItem(k,JSON.stringify(s));count()})});
function count(){var a=document.querySelectorAll(".ican input"),n=[].filter.call(a,function(c){return c.checked}).length;var e=document.getElementById("icount");if(e)e.textContent=n+" of "+a.length+" ticked"}count();
var t=document.getElementById("kwtoggle");if(t)t.addEventListener("click",function(){var h=document.getElementById("kwl").classList.toggle("hide");t.textContent=h?"Show the meanings":"Hide the meanings to test yourself"});
[].forEach.call(document.querySelectorAll("#kwl td+td"),function(d){d.addEventListener("click",function(){d.classList.toggle("show")})});
})();
"""


def build_student_unit(units, i, info, chapters):
    u = units[i]
    n = u["n"]
    ic, col, slugs = UNITS_META[n]
    b = '<div class="wrap"><p class="crumb"><a href="../">Students</a> › Unit %d</p>' % n
    b += '<div class="mhead" style="background:%s"><span class="ic" aria-hidden="true">%s</span><div><span class="eyebrow">%s · Unit %d</span><h1>%s</h1><p>%s</p></div></div>' % (col, ic, e(u["year"]), n, e(u["title"]), e(u["overview"]))
    rev = os.path.join(OUT, "files", "unit-%02d" % n, "revision-notes.pdf")
    quiz = info.get("student_quiz")
    b += '<div class="rgrid" style="margin:18px 0 6px">'
    b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">📝</span><span><b>Revision notes</b><span>“I can” checklist, key words and what to know · %s</span></span></a>' % (rel(rev, 2), pdf_sub(rev))
    if quiz:
        b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">✅</span><span><b>Revision quiz</b><span>Multiple-choice questions to print · %s</span></span></a>' % (rel(quiz, 2), pdf_sub(quiz))
    kwp = os.path.join(OUT, "files", "unit-%02d" % n, "key-words.pdf")
    b += '<a class="file" href="%s" target="_blank" rel="noopener"><span class="fi" aria-hidden="true">🔤</span><span><b>Key words</b><span>Scientific definitions and simple English to print · %s</span></span></a>' % (rel(kwp, 2), pdf_sub(kwp))
    b += '<a class="file" href="#practise"><span class="fi" aria-hidden="true">🎯</span><span><b>Practise online</b><span>Self-marking quizzes and flashcards for each chapter</span></span></a>'
    b += "</div>"
    b += '<nav class="toc"><a href="#ican">I can checklist</a><a href="#keywords">Key words</a><a href="#practise">Practise online</a></nav>'
    # I can
    b += '<h2 class="s" id="ican">My “I can” checklist</h2><p class="lead" style="margin-bottom:10px">Tick each one when you are sure you can do it. Your ticks are saved on this device. <b id="icount"></b></p><div class="card ican">'
    for l in u["lessons"]:
        sc = [re.sub(r"^I can\s*", "", x.strip().lstrip("•").strip()) for x in l["card"].get("Success criteria", "").split("\n") if x.strip()]
        b += '<h3>Lesson %d: %s</h3>' % (l["n"], e(l["title"]))
        b += "".join('<label><input type="checkbox" value="%d-%d"> I can %s</label>' % (l["n"], j, e(x)) for j, x in enumerate(sc))
    b += "</div>"
    # key words
    rows = keywords.entries(keywords.unit_words(u), n, chapters)
    b += '<h2 class="s" id="keywords">Key words</h2><p class="lead" style="margin-bottom:10px">%d words for this unit, each with a scientific definition and a simple English meaning. Hide the meanings and test yourself: tap a meaning to check it.</p>' % len(rows)
    b += '<p><button class="tbtn" id="kwtoggle" type="button">Hide the meanings to test yourself</button></p><div class="tw" id="kwl">%s</div>' % keywords.table(rows, "t kw3")
    # practise
    b += '<h2 class="s" id="practise">Practise online and print more</h2><p class="lead" style="margin-bottom:10px">This unit uses these chapters from FIOS Junior Cycle Science.</p><div class="chres">'
    for slug in slugs:
        cn = int(slug.split("-")[0])
        c = chapters.get(cn)
        if not c:
            continue
        p2 = "%02d" % cn
        lk = ""
        if c.get("q"):
            lk += '<a href="../../../jc/#quiz-%s">✅ Self-marking quiz</a>' % p2
        lk += '<a href="../../../jc/#cards-%s">🃏 Flashcards</a>' % p2
        lk += "".join('<a href="../../../jc/#pdf-%s-%s">%s %s</a>' % (p2, k, icn, nm) for k, icn, nm in SKINDS if k in c.get("f", []))
        b += '<div class="chr"><a class="cht" href="../../../jc/chapters/%s/"><span aria-hidden="true">%s</span> Chapter %d: %s</a><div class="chl">%s</div></div>' % (slug, c.get("e", ""), cn, e(c["t"]), lk)
    b += "</div>"
    b += '<div class="pn">'
    if i > 0:
        p = units[i - 1]
        b += '<a href="../unit-%02d/"><small>← Unit %d</small>%s</a>' % (p["n"], p["n"], e(p["title"]))
    if i < len(units) - 1:
        q = units[i + 1]
        b += '<a class="nx" href="../unit-%02d/"><small>Unit %d →</small>%s</a>' % (q["n"], q["n"], e(q["title"]))
    b += "</div></div><script>%s</script>" % STUDENT_JS
    page("students/unit-%02d/index.html" % n, "Unit %d: %s · Revision for students · FIOS Learning" % (n, u["title"]),
         "Revision for Junior Cycle Science Unit %d: %s. An “I can” checklist, key words, revision notes and a quiz." % (n, u["title"]), b, on="students", depth=3, student=n)


def build_students(units, infos):
    chapters = resources.load_jc()
    b = '<div class="wrap"><p class="crumb">Students</p><h1 style="font-size:clamp(26px,4vw,38px);margin-bottom:8px">Revision by unit</h1>'
    b += '<p class="lead">Your science class is taught in twelve units. Pick your unit for an “I can” checklist, the key words, revision notes and a quiz. For more practice, every unit links to the FIOS Junior Cycle Science chapters it uses.</p>'
    for yr in ("1st Year", "2nd Year", "3rd Year"):
        b += '<h2 class="s">%s</h2><div class="units">' % yr
        for u in units:
            if u["year"] != yr:
                continue
            ic, col, _ = UNITS_META[u["n"]]
            b += ('<a class="unit" href="unit-%02d/"><div class="top" style="background:%s"><span class="ic" aria-hidden="true">%s</span><div><div class="num">Unit %d</div><h4>%s</h4></div></div>'
                  '<div class="body"><p>%s</p><span class="go">Revise this unit →</span></div></a>') % (u["n"], col, ic, u["n"], e(u["title"]), e(u["overview"]))
        b += "</div>"
    b += "</div>"
    page("students/index.html", "Revision by unit · JC Science by Theme · FIOS Learning", "Junior Cycle Science revision for students by unit: “I can” checklists, key words, revision notes and quizzes.", b, on="students", depth=2, student=True)
    for i, u in enumerate(units):
        build_student_unit(units, i, infos[u["n"]], chapters)


# ---------------------------------------------------------------- getting started guide (one printable page)
def build_getting_started(nl):
    b = resources.band("#173a24", "FIOS Learning · Junior Cycle Science by Theme", "Getting started: moving from chapters to themes", "For science<br>departments")
    b = "<style>body{font-size:9.6pt;line-height:1.36}li{margin:0}</style>" + b
    b += '<p>The programme teaches the same 46 learning outcomes, CBAs and final exam as any Junior Cycle Science plan. What changes is the order: twelve themed units (four a year) connect ideas from different chapters, so students meet each idea in context and return to it later.</p>'
    b += '<div class="two"><div class="box"><h3>What the site gives you</h3><ul>'
    b += "".join("<li>%s</li>" % x for x in [
        "<b>12 unit pages</b>: week-by-week plans, %d lesson cards with expected answers, slides." % nl,
        "<b>For every lesson</b>: a lesson plan, a student sheet, support and stretch versions, slides.",
        "<b>For every unit</b>: revision notes, a quiz, a student booklet and a preparation list.",
        "<b>Find a lesson</b>: search by topic, key word, outcome, strand or activity.",
        "<b>Year planner</b>: a dated plan for your own timetable and holidays.",
        "<b>Practicals</b>: equipment lists, Care practicals and risk assessments.",
        "<b>CBAs</b>: timelines and planning templates.",
        "<b>Students</b>: a revision page for each unit, with no teacher material."])
    b += "</ul></div><div class=\"box\"><h3>What stays the same</h3><ul><li>The specification, learning outcomes and Key Skills.</li><li>CBA 1 in 2nd Year and CBA 2 in 3rd Year.</li><li>FIOS chapter resources: every unit links to the chapters it uses, and each chapter page links back to its units.</li><li>Your school's safety statement and risk assessments.</li></ul></div></div>"
    b += "<h2>Six steps to switch over</h2><table><tbody>"
    for i, (t, x) in enumerate([
        ("Agree where to start", "A simple approach is to start with 1st Year in September and move each later year group over as it begins a new year. A class already part-way through can join at the next unit."),
        ("Check what is already covered", "For classes that have done some chapters, use the outcome map to find overlaps, then use those lessons as retrieval rather than reteaching."),
        ("Make your year plan", "Open the Year planner, choose the year group, enter your dates and periods a week, and untick the weeks with no classes. Print it for the department plan."),
        ("Get the lab ready", "Give the practicals page and each unit's preparation list to your technician. Audit equipment first and print the risk assessments for the Care practicals."),
        ("Teach the first unit", "Open a lesson card, then print the lesson plan and student sheets or use the slides. Set out the support and stretch sheets so each student can work at the right level."),
        ("Review and share", "At the end of each unit, use the review prompts and the revision quiz, share the student page for revision, and plan the CBAs using the CBA page."),
    ], 1):
        b += '<tr><td class="t">%d</td><td><b>%s.</b> %s</td></tr>' % (i, e(t), e(x))
    b += "</tbody></table>"
    b += '<h2>Common questions</h2><div class="two"><div class="box"><p><b>Do students still use the chapter resources?</b> Yes. The student page for each unit links to the FIOS chapters it uses, for notes, worksheets, quizzes and flashcards.</p><p><b>What if we have fewer than two periods a week?</b> The Year planner shows what fits. The Period 2 consolidate-and-extend lessons and the flex weeks are the first to drop.</p></div><div class="box"><p><b>Are assessments included?</b> Each unit has a revision quiz and evidence to collect. End-of-unit tests and mark schemes are not published on the site.</p><p><b>Can we change the order?</b> Yes, within a year. The outcome map shows which outcomes each unit covers, so you can check nothing is missed.</p></div></div>'
    b += '<div class="box soft"><b>Start here:</b> fioslearning.github.io/fioslearning-website/jc-themes/ &nbsp;·&nbsp; Students: …/jc-themes/students/ &nbsp;·&nbsp; Everything is free, with no account needed. Adapt anything for your department.</div>'
    p = os.path.join(OUT, "files", "getting-started.pdf")
    resources.render([(resources.doc("Getting started with JC Science by Theme", "#173a24", b, "Getting started"), p)])
    return p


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
    global GETTING_STARTED
    GETTING_STARTED = build_getting_started(sum(len(u["lessons"]) for u in units))
    build_index(units, master)
    links = build_teaching(scheme_sections)
    global EXTRA
    EXTRA, cba_docs, drawn = extras.make(units, UNITS_META, clean)
    print("drew", drawn, "extra PDFs")
    drawn = 0
    infos = {}
    for i, u in enumerate(units):
        sl = clean_slides(u)
        info, k = resources.make_unit(u, UNITS_META[u["n"]][1], UNITS_META[u["n"]][2], clean, OUTCOMES, sl[0] if sl else None)
        drawn += k
        infos[u["n"]] = info
        build_unit(units, i, links, sl, info)
    print("drew", drawn, "PDFs")
    build_outcomes(units, master, outcomes)
    build_practicals(units, master, scheme_sections)
    build_resources(units)
    build_cba(units, cba_docs)
    build_finder(units)
    build_planner(units)
    build_students(units, infos)
    corrections.check()
    print("built", len(units), "units,", sum(len(u["lessons"]) for u in units), "lesson cards ->", OUT)


OUTCOMES = {}
RSHEETS = {}
GETTING_STARTED = None
if __name__ == "__main__":
    main()
