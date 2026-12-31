#!/usr/bin/env python3
"""Builds one plain, fast, indexable page per chapter (JC, LC Physics, LC Chemistry, LC Ag, LC Biology) and per TY module,
plus sitemap.xml. Everything comes from the data files the subject apps already use, so nothing
here is new content: it is the same chapters, sections, key words and files, laid out so search
engines and busy teachers can see what each chapter contains before opening anything.

Run from the repository root:  python3 tools/build_pages.py
"""
import json, os, re, html, shutil, datetime, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://fioslearning.github.io/fioslearning-website/"
META = json.load(open(os.path.join(ROOT, "files-meta.json")))
SEARCH = json.load(open(os.path.join(ROOT, "search.json")))
# JC Science by Theme units and the JC chapters each one covers (built by tools/build_jct_index.py)
_JT = os.path.join(ROOT, "jc-themes", "lessons.json")
JT_UNITS = json.load(open(_JT))["units"] if os.path.exists(_JT) else []
TODAY = datetime.date.today().isoformat()
E = lambda s: html.escape(str(s), quote=True)

def slug(s):
    s = s.lower().replace("’", "").replace("'", "").replace("&", "and")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def pad(n): return "%02d" % int(n)

def fmeta(rel):
    m = META.get(rel)
    if not m: return ""
    pg, kb = m
    size = ("%.1f MB" % (kb / 1024)) if kb >= 1024 else ("%d KB" % max(kb, 1))
    if rel.endswith(".docx"):
        return "Word · %s (editable)" % size
    if rel.endswith(".pptx"):
        return "PowerPoint · %s slide%s · %s" % (pg, "" if pg == 1 else "s", size)
    return "PDF · %s page%s · %s" % (pg, "" if pg == 1 else "s", size)

def defs_for(code, n):
    """key words with definitions from the shared search index (type 3 rows)"""
    return [(r[2], r[3]) for r in SEARCH["r"] if r[0] == code and r[1] == 3 and len(r) > 4 and r[4] == n and r[3]]

def simple_for(sub, n):
    """simple English meanings (field p in the subject's defs.json), keyed by key word"""
    return {d["t"]: d["p"] for d in json.load(open(os.path.join(ROOT, sub, "defs.json"))) if d["c"] == n and d.get("p")}

LOGO = ('<svg viewBox="0 0 64 64" width="34" height="34" aria-hidden="true"><rect width="64" height="64" rx="15" fill="#16324F"/>'
        '<path d="M25 52V27c0-8.5 5.2-13.5 13-13.5" fill="none" stroke="#FFD166" stroke-width="6.5" stroke-linecap="round"/>'
        '<path d="M37.5 13.5C41 6.5 49 4.8 55 6.5c-.6 7-5.6 12.6-13 12.9-2.6.1-4.6-2.2-4.5-5.9z" fill="#8CC152"/>'
        '<path d="M15 33.5h26" stroke="#4FC3C3" stroke-width="5.5" stroke-linecap="round"/><circle cx="48" cy="33.5" r="3.8" fill="#FFD166"/></svg>')

def page(path, title, desc, h1, kicker, crumbs, body, accent, up):
    """path: folder relative to ROOT; up: relative prefix back to ROOT"""
    url = BASE + path.strip("/") + "/"
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]}
    crumb_html = " <span aria-hidden=\"true\">›</span> ".join(
        ('<a href="%s%s">%s</a>' % (up, u, E(n)) if i < len(crumbs) - 1 else '<span aria-current="page">%s</span>' % E(n))
        for i, (n, u) in enumerate(crumbs))
    doc = f"""<!DOCTYPE html>
<html lang="en-IE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="FIOS Learning">
<meta property="og:locale" content="en_IE">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}brand/fios-share.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="FIOS Learning: free Irish science revision and teaching resources">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#173a24">
<link rel="icon" href="{up}brand/fios-mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}brand/page.css">
<script>document.documentElement.className+=" js"</script>
<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
</head>
<body style="--acc:{accent}">
<a class="skip" href="#main">Skip to main content</a>
<header class="top"><div class="w">
<a class="brand" href="{up}">{LOGO}<span><b>fios</b> learning</span></a>
<button class="mbtn" type="button" aria-expanded="false" aria-controls="sitenav" aria-label="Menu">☰</button>
<nav aria-label="Site" id="sitenav"><a href="{up}find/">Resource Finder</a><a href="{up}jc/">JC Science</a><a href="{up}jc-themes/">JC by Theme</a><a href="{up}physics/">LC Physics</a><a href="{up}chemistry/">LC Chemistry</a><a href="{up}ag/">LC Ag Science</a><a href="{up}biology/">LC Biology</a><a href="{up}ty/">TY Science</a></nav>
</div></header>
<script>(function(){{var b=document.querySelector(".top .mbtn"),n=document.getElementById("sitenav");b.onclick=function(){{var o=!n.classList.contains("open");n.classList.toggle("open",o);b.setAttribute("aria-expanded",o);b.textContent=o?"✕":"☰"}}}})();</script>
<main id="main" class="w">
<p class="crumbs">{crumb_html}</p>
<p class="kick">{E(kicker)}</p>
<h1>{E(h1)}</h1>
{body}
</main>
<footer class="foot"><div class="w">
<p><b>FIOS Learning</b> · Grow what you know. Every resource is free to use in class and at home, with no account needed.</p>
<p><a href="{up}find/">Find another resource</a> · <a href="{up}this-day/">This Day in Science</a></p>
</div></footer>
<script src="{up}site.js" defer></script>
</body>
</html>
"""
    d = os.path.join(ROOT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)
    return url

def section(title, inner, sid=None):
    return '<section class="blk"%s><h2>%s</h2>%s</section>' % (' id="%s"' % sid if sid else "", E(title), inner)

def actions(items):
    return '<div class="acts">' + "".join('<a class="act%s" href="%s">%s</a>' % (" pri" if i == 0 else "", E(u), E(t)) for i, (t, u) in enumerate(items)) + "</div>"

def kw_html(pairs, simple=None):
    """simple: optional {key word: simple English meaning}, shown under the definition"""
    if not pairs: return ""
    simple = simple or {}
    lab = "<b>Scientific definition:</b> " if simple else ""
    def one(t, d):
        se = '<dd class="se"><b>Simple English:</b> %s</dd>' % E(simple[t]) if t in simple else ""
        return "<div><dt>%s</dt><dd>%s%s</dd>%s</div>" % (E(t), lab, E(d), se)
    return section("Key words (%d)" % len(pairs), '<dl class="kw">' + "".join(one(t, d) for t, d in pairs) + "</dl>", "key-words")

def res_table(groups, up_subject):
    """one tidy list; the type is shown as a label unless the title already says it"""
    h = '<ul class="res">'
    for name, rows in groups:
        for t, href, fmt in rows:
            lab = "" if (not name or t.lower().startswith(name.lower()[:8])) else '<span class="ty">%s</span>' % E(name)
            h += '<li><span class="nm">%s<a href="%s">%s</a></span><span class="fmt">%s</span></li>' % (lab, E(href), E(t), E(fmt))
    return h + "</ul>"

URLS = []

# ---------------- Leaving Cert Physics, Chemistry, Ag Science and Biology ----------------
LC = {
    "physics": dict(code="p", name="LC Physics", long="Leaving Cert Physics", accent="#1d4e89",
                    order=["Revision Notes", "Keywords and Definitions", "Worked Examples", "Common mistakes", "A3 Poster",
                           "Student Worksheets", "Numerical practice", "Chapter Tests", "Examination Questions", "Exam preparation",
                           "Flashcards", "Games", "Crosswords and Word Searches", "Simulation", "Teaching PowerPoints", "Lesson Plans"]),
    "chemistry": dict(code="c", name="LC Chemistry", long="Leaving Cert Chemistry", accent="#a83a17",
                    order=["Revision Notes", "Keywords and Definitions", "Worked Examples", "Common mistakes", "A3 Poster",
                           "Student Worksheets", "Numerical practice", "Chapter Tests", "Examination Questions", "Exam preparation",
                           "Flashcards", "Games", "Crosswords and Word Searches", "Simulation", "Teaching PowerPoints"]),
    "ag": dict(code="a", name="LC Ag Science", long="Leaving Cert Agricultural Science", accent="#4f7d1f",
               order=["Student Notes", "Revision Notes", "Key Words", "Diagrams", "Worksheets", "Practical Activities",
                      "Case Studies", "Multiple Choice Questions", "Examination Questions", "Marking Schemes", "Exam Preparation",
                      "Exam preparation", "Flashcards", "Teaching PowerPoints", "2027 specification", "2027 marking schemes"]),
    "biology": dict(code="b", name="LC Biology", long="Leaving Cert Biology", accent="#8a2a62",
               order=["Student Notes", "Key Words", "Worksheets", "Practical Activities", "Multiple Choice Questions",
                      "Examination Questions", "Marking Schemes", "Flashcards", "Teaching PowerPoints"]),
}
WORDS = {"Revision Notes": "revision notes", "Student Notes": "notes", "Student Worksheets": "worksheets", "Worksheets": "worksheets",
         "Chapter Tests": "a chapter test", "Examination Questions": "exam questions", "Marking Schemes": "marking schemes",
         "Keywords and Definitions": "key words", "Key Words": "key words", "Practical Activities": "practical activities",
         "Case Studies": "case studies", "Flashcards": "flashcards", "Worked Examples": "worked examples", "Simulation": "a simulation",
         "Multiple Choice Questions": "multiple-choice questions", "Games": "games", "Diagrams": "diagrams", "Teaching PowerPoints": "teaching slides", "Lesson Plans": "lesson plans"}

def lc(sub):
    cfg = LC[sub]
    man = json.load(open(os.path.join(ROOT, sub, "manifest.json")))
    try: exps = json.load(open(os.path.join(ROOT, sub, "exps.json")))
    except Exception: exps = []
    out = os.path.join(ROOT, sub, "chapters")
    if os.path.isdir(out): shutil.rmtree(out)
    for c in man["chapters"]:
        n = int(c["n"]); title = c["title"].replace("Hookes", "Hooke’s")
        folder = "%s/chapters/%s-%s" % (sub, pad(n), slug(title))
        up = "../../../"
        files = [f for f in man["files"] if f["g"] == "ch" + pad(n)]
        by = {}
        for f in files: by.setdefault(f["s"], []).append(f)
        secs = [s for s in cfg["order"] if s in by] + [s for s in by if s not in cfg["order"]]
        groups = [(s, [(f["t"], up + sub + "/" + f["p"], fmeta(sub + "/" + f["p"])) for f in by[s]]) for s in secs]
        labs = []
        for e in exps:
            ns = [e["c"]] if e.get("c") else []
            if not ns:
                m = re.search(r"Chapter\s+(\d+)(?:\s*[–-]\s*(\d+))?", e.get("ref") or "")
                if m: ns = list(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
            if n in ns:
                t = re.sub(r"^Classroom activity:\s*", "", e["title"]) + (" (SPA)" if e.get("kind") == "SPA" and sub != "biology" else "") + (" (HL only)" if e.get("lvl") == "HL" else "")
                labs.append((t, up + sub + "/#lab-%s" % e["n"], "Interactive: aim, method, results table and graph"))
        if labs: groups.insert(1, ("Experiments and practical activities", labs))
        kws = defs_for(cfg["code"], n)
        have = [WORDS[s] for s in secs if s in WORDS]
        have = list(dict.fromkeys(have))
        listing = ", ".join(have[:6]) if have else "revision resources"
        desc = "Free %s revision for Chapter %d, %s: %s, plus a self-marking quiz%s." % (
            cfg["long"], n, title, listing, " and experiments" if labs else "")
        nfiles = sum(len(by[s]) for s in secs)
        intro = '<p class="lead">Everything for this chapter in one place: %d printable file%s%s, a self-marking quiz and a printable revision sheet. All free, no account needed.</p>' % (
            nfiles, "" if nfiles == 1 else "s", (", %d experiment%s" % (len(labs), "" if len(labs) == 1 else "s")) if labs else "")
        body = intro + actions([("Open the interactive chapter", up + sub + "/#ch" + pad(n)), ("Self-marking quiz", up + sub + "/#quiz-" + pad(n)),
                                ("Printable revision sheet", up + sub + "/#sheet-" + pad(n))])
        if c.get("secs"):
            body += section("What this chapter covers", '<ul class="cols">' + "".join("<li>%s</li>" % E(s) for s in c["secs"]) + "</ul>")
        if c.get("spec"):
            spec = re.split(r"\s*Facts checked", c["spec"])[0].strip().removeprefix("Specification: ")
            if spec: body += '<p class="spec"><b>Specification links:</b> %s</p>' % E(spec)
        body += section("Resources for this chapter", res_table(groups, sub), "resources")
        body += kw_html(kws, simple_for(sub, n) if sub in ("ag", "chemistry", "biology") else {})
        nav = []
        prev_c = next((x for x in man["chapters"] if int(x["n"]) == n - 1), None)
        next_c = next((x for x in man["chapters"] if int(x["n"]) == n + 1), None)
        if prev_c: nav.append('<a href="../%s-%s/">‹ Chapter %d: %s</a>' % (pad(n - 1), slug(prev_c["title"].replace("Hookes", "Hooke’s")), n - 1, E(prev_c["title"].replace("Hookes", "Hooke’s"))))
        if next_c: nav.append('<a href="../%s-%s/">Chapter %d: %s ›</a>' % (pad(n + 1), slug(next_c["title"].replace("Hookes", "Hooke’s")), n + 1, E(next_c["title"].replace("Hookes", "Hooke’s"))))
        body += '<nav class="pn" aria-label="Other chapters">%s</nav>' % "".join(nav)
        URLS.append(page(folder, "%s – %s Chapter %d | FIOS Learning" % (title, cfg["name"], n), desc, title,
                         "%s · Chapter %d" % (cfg["long"], n),
                         [("Home", ""), (cfg["name"], sub + "/"), ("Chapter %d" % n, folder + "/")], body, cfg["accent"], up))

# ---------------- Junior Cycle Science ----------------
def jc():
    D = json.load(open(os.path.join(ROOT, "jc", "data.json")))
    K = D["kinds"]
    LABEL = {"notes": "Revision notes", "plus": "Revision notes plus", "vis": "Visual learning", "kw": "Key words",
             "ws": "Worksheets: Bronze, Silver and Gold", "quiz": "Printable quiz and retrieval practice", "puz": "Crossword and word search", "prac": "Practical investigation"}
    out = os.path.join(ROOT, "jc", "chapters")
    if os.path.isdir(out): shutil.rmtree(out)
    chs = D["chapters"]
    for i, c in enumerate(chs):
        n = int(c["n"]); title = c["t"]; folder = "jc/chapters/%s-%s" % (pad(n), slug(title)); up = "../../../"
        rows = [(LABEL.get(k, K.get(k, k)), up + "jc/#pdf-%s-%s" % (pad(n), k), "Printable pages (print or save as PDF)") for k in c["f"]]
        inter = []
        if c.get("q"): inter.append(("Self-marking quiz (%d questions)" % len(c["q"]), up + "jc/#quiz-" + pad(n), "Interactive"))
        if c.get("kw"): inter.append(("Key word flashcards (%d cards)" % len(c["kw"]), up + "jc/#cards-" + pad(n), "Interactive"))
        groups = [("", rows)] + ([("", inter)] if inter else [])
        has = [LABEL[k].split(":")[0].lower() for k in c["f"] if k in LABEL]
        desc = "Free Junior Cycle Science revision for %s (%s): %s%s." % (title, c.get("s", ""), ", ".join(dict.fromkeys(has)), ", a self-marking quiz and flashcards" if inter else "")
        body = '<p class="lead">Everything for this chapter in one place: revision notes, key words, worksheets at three levels%s and interactive practice. All free, no account needed.</p>' % (", a practical investigation" if "prac" in c["f"] else "")
        body += actions([("Open the interactive chapter", up + "jc/#ch" + pad(n))] + ([("Self-marking quiz", up + "jc/#quiz-" + pad(n))] if c.get("q") else []) + ([("Flashcards", up + "jc/#cards-" + pad(n))] if c.get("kw") else []))
        if c.get("lo"):
            body += section("What you should be able to do", '<ul>' + "".join("<li>%s</li>" % E(x) for x in c["lo"]) + "</ul>")
        body += section("Resources for this chapter", res_table(groups, "jc"), "resources")
        units = [u for u in JT_UNITS if n in u.get("chapters", [])]
        if units:
            body += section("Teaching this by theme", '<p>This chapter is taught in JC Science by Theme, the three-year teaching programme with ready-to-teach lesson cards:</p><ul>%s</ul>' % "".join(
                '<li><a href="%sjc-themes/%s/">Unit %d: %s</a></li>' % (up, u["dir"], u["n"], E(u["t"])) for u in units), "by-theme")
        body += kw_html([(k[0], k[1]) for k in c.get("kw", [])])
        nav = []
        if i > 0: p = chs[i - 1]; nav.append('<a href="../%s-%s/">‹ %s</a>' % (pad(p["n"]), slug(p["t"]), E(p["t"])))
        if i < len(chs) - 1: q = chs[i + 1]; nav.append('<a href="../%s-%s/">%s ›</a>' % (pad(q["n"]), slug(q["t"]), E(q["t"])))
        body += '<nav class="pn" aria-label="Other chapters">%s</nav>' % "".join(nav)
        URLS.append(page(folder, "%s – Junior Cycle Science | FIOS Learning" % title, desc, title,
                         "Junior Cycle Science · %s" % c.get("s", ""),
                         [("Home", ""), ("JC Science", "jc/"), (title, folder + "/")], body, "#23724a", up))

# ---------------- TY Science modules ----------------
def ty():
    M = json.load(open(os.path.join(ROOT, "ty", "modules.json")))["modules"]
    for m in M:
        if m.get("status") != "ready" or not m.get("folder"): continue
        L = json.load(open(os.path.join(ROOT, "ty", m["folder"], "lessons.json")))
        folder = "ty/" + m["folder"]; up = "../../"
        body = '<p class="lead">%s</p>' % E(m.get("blurb", ""))
        if m.get("big_idea"): body += '<p class="spec"><b>Big idea:</b> %s</p>' % E(m["big_idea"])
        body += actions([("Open the module", up + "ty/#m-" + m["id"]), ("Teacher guide (PDF)", "teacher-guide.pdf"), ("Answer key (PDF)", "answer-key.pdf")])
        h = '<ol class="lessons">'
        for l in L["lessons"]:
            p = "L%s-" % pad(l["n"])
            files = [("Slides", p + "slides.pptx"), ("Lesson plan", p + "lesson-plan.pdf"), ("Worksheet", p + "worksheet.pdf"), ("Activity", p + "activity.pdf")]
            links = "".join('<a href="%s">%s</a><span class="fmt">%s</span>' % (E(u), t, E(fmeta(folder + "/" + u))) for t, u in files if os.path.exists(os.path.join(ROOT, folder, u)))
            h += '<li><h3>Lesson %d: %s</h3>%s<div class="lf">%s</div></li>' % (l["n"], E(l["title"]), ('<p>%s</p>' % E(l["hook"])) if l.get("hook") else "", links)
        h += "</ol>"
        body += section("Lessons (%d one-hour lessons)" % len(L["lessons"]), h, "lessons")
        desc = "Free Transition Year Science module, %s: %d one-hour lessons with PowerPoint slides, lesson plans, worksheets and activities, plus a teacher guide and answer key." % (m["title"], len(L["lessons"]))
        URLS.append(page(folder, "%s – TY Science module | FIOS Learning" % m["title"], desc, m["title"], "Transition Year Science module",
                         [("Home", ""), ("TY Science", "ty/"), (m["title"], folder + "/")], body, "#6a3fa0", up))  # TY Science accent, the same on every module page

# ---------------- TY Missions: one page that lists all the missions ----------------
def missions():
    f = os.path.join(ROOT, "ty", "missions", "missions.json")
    if not os.path.exists(f): return
    D = json.load(open(f)); M = D["missions"]; folder = "ty/missions"; up = "../../"
    def links(rows):
        # slides are teacher-only here because their notes hold the exit ticket answers
        teacher = {"programme/" + f["file"] for f in D.get("programme", []) if f.get("teacher")}
        cls = lambda u: ' class="fios-tonly"' if u in teacher or u.endswith(("slides.pptx", "teacher-guide.pdf", "answer-key.pdf")) else ""
        fcls = lambda u: ' class="fmt fios-tonly"' if cls(u) else ' class="fmt"'
        return "".join('<a%s href="%s">%s</a><span%s>%s</span>' % (cls(u), E(u), E(t), fcls(u), E(fmeta(folder + "/" + u))) for t, u in rows if os.path.exists(os.path.join(ROOT, folder, u)))
    body = '<p class="lead">%d one-off missions for Transition Year. Each one fills a 50-minute class, covers physics, chemistry or biology with basic equipment, and stands alone, so students can join in any week.</p>' % len(M)
    body += actions([("Open the missions", up + "ty/#missions")])
    h = '<ol class="lessons">'
    for x in M:
        p = x["folder"] + "/"
        h += '<li><h3><a href="%s">Mission %d: %s</a></h3><p>%s</p><div class="lf">%s</div></li>' % (up + "ty/#m-missions-%d" % x["n"], x["n"], E(x["title"]), E(x["big"]), links(
            [("Slides", p + "slides.pptx"), ("Worksheet", p + "worksheet.pdf"), ("Teacher guide", p + "teacher-guide.pdf"), ("Answer key", p + "answer-key.pdf"), ("At-home version", p + "missed-it.pdf"), ("A3 poster", p + "poster.pdf")]))
    body += section("Missions (%d)" % len(M), h + "</ol>", "missions")
    if D.get("programme"):
        body += section("Passport, certificates and class packs for Missions 1 to 11", '<div class="lf">%s</div>' % links([(f["title"], "programme/" + f["file"]) for f in D["programme"]]), "programme")
    desc = "Free Transition Year science missions: %d one-off 50-minute classes with PowerPoint slides, worksheets, teacher guides and at-home versions, plus a passport and certificates." % len(M)
    URLS.append(page(folder, "TY Science Missions | FIOS Learning", desc, "TY Science Missions", "Transition Year Science",
                     [("Home", ""), ("TY Science", "ty/"), ("TY Science Missions", folder + "/")], body, "#6a3fa0", up))

# ---------------- TY resource bank: one page per set ----------------
def bank():
    f = os.path.join(ROOT, "ty", "bank", "index.json")
    if not os.path.exists(f): return
    for s in json.load(open(f))["sets"]:
        folder = "ty/bank/" + s["id"]; up = "../../../"; app = up + "ty/#m-bank-" + s["id"]
        def links(rows):
            out = ""
            for t, u, teacher in rows:
                c = " fios-tonly" if teacher else ""
                out += '<a class="%s" href="%s">%s</a><span class="fmt%s">%s</span>' % (c.strip(), E(u), E(t), c, E(fmeta(folder + "/" + u)))
            return out
        body = '<p class="lead">%s</p>' % E(s["blurb"]) + actions([("Open the lessons", app)])
        h = '<ol class="lessons">'
        for l in s["lessons"]:
            p = l["folder"] + "/"
            rows = [("Slides", p + "slides.pptx", 1), ("Worksheet", p + "worksheet.pdf", 0), ("Teacher guide", p + "teacher-guide.pdf", 1), ("Answer key", p + "answer-key.pdf", 1), ("At-home version", p + "at-home.pdf", 0)]
            rows += [(x["title"], p + x["file"], x.get("teacher")) for x in l["extras"]]
            h += '<li><h3><a href="%s-%d">%s</a></h3><p>%s</p><div class="lf">%s</div></li>' % (app, l["n"], E(l["title"]), E(l["big"]), links(rows))
        body += section("Lessons (%d)" % len(s["lessons"]), h + "</ol>", "lessons")
        if s["shared"]: body += section("Whole set", '<div class="lf">%s</div>' % links([(x["title"], "shared/" + x["file"], x.get("teacher")) for x in s["shared"]]), "shared")
        kind = {"module": "module", "unit": "short unit", "one-off": "one-off lessons"}[s["kind"]]
        desc = "Free Transition Year Science %s, %s: %d lessons with PowerPoint slides, worksheets, teacher guides, answer keys and at-home versions." % (kind, s["title"], len(s["lessons"]))
        URLS.append(page(folder, "%s – TY Science %s | FIOS Learning" % (s["title"], kind), desc, s["title"], "Transition Year Science " + kind,
                         [("Home", ""), ("TY Science", "ty/"), (s["title"], folder + "/")], body, "#6a3fa0", up))

# ---------------- Ag Science: the specification for students starting 5th Year from September 2027 ----------------
def ag_2027():
    rows = json.load(open(os.path.join(ROOT, "ag", "spec2027.json"))); up = "../../"; folder = "ag/2027"
    titles = {int(c["n"]): c["title"] for c in json.load(open(os.path.join(ROOT, "ag", "manifest.json")))["chapters"]}
    f = lambda p, t, c: '<a%s href="../%s">%s</a><span class="fmt%s">%s</span>' % (' class="%s"' % c if c else "", p, t, " " + c if c else "", E(fmeta("ag/" + p)))
    body = '<p class="lead">A new Leaving Cert Agricultural Science specification starts in September 2027. These %d resources cover learning outcomes that this site did not cover before.</p>' % len(rows)
    body += '<p class="spec"><b>Who is this for?</b> Students who start 5th Year from September 2027, and their teachers. If you started before then, you follow the current specification and can keep using the <a href="../">32 chapters</a>.</p>'
    body += section("New resources", '<ol class="lessons">' + "".join(
        '<li><h3>%s</h3><p>%s</p><p><b>Learning outcome %s:</b> %s</p><div class="lf">%s%s<a href="../#ch%s">Chapter %d: %s</a></div></li>' % (
            E(r["title"]), E(r["lead"]), r["ref"], E(r["lo"]), f(r["notes"], "Notes and questions", ""), f(r["ms"], "Marking scheme", "fios-tonly"), pad(r["ch"]), r["ch"], E(titles[r["ch"]])) for r in rows) + "</ol>", "resources")
    body += section("What is changing", """<ul><li><b>Written exam:</b> 60% of the marks, at Higher and Ordinary Level.</li>
<li><b>Agricultural Science in Practice Investigation:</b> 40% of the marks, based on a common brief. It takes the place of the Individual Investigative Study, which is worth 25%.</li>
<li><b>Sample papers:</b> check examinations.ie. The practice questions here are our own and are not SEC questions.</li></ul>
<p>Most of the new course is already covered by the 32 chapters. Some chapters cover a new outcome only in part, so check your notes against the specification.</p>
<p><a href="https://ncca.ie/en/senior-cycle/curriculum-developments/agricultural-science">Read about the new specification on the NCCA website</a></p>""", "changes")
    page(folder, "New Ag Science specification 2027 | FIOS Learning",
         "Free resources for the new Leaving Cert Agricultural Science specification from September 2027: colostrum, grass sugar, invasive plants, pig systems, soil trade-offs and more.",
         "New specification from September 2027", "Leaving Cert Agricultural Science", [("Home", ""), ("LC Ag Science", "ag/"), ("2027 specification", folder + "/")], body, LC["ag"]["accent"], up)

lc("physics"); lc("chemistry"); lc("ag"); ag_2027(); lc("biology"); jc(); ty(); missions()
bank()

top = ["", "find/", "this-day/", "jc/", "physics/", "physics/planner/", "chemistry/", "chemistry/planner/", "ag/", "ag/2027/", "ag/planner/", "biology/", "biology/planner/", "ty/", "aac/", "holidays/", "parents/", "prep/"]
# JC Science by Theme is hand-built, not generated here, so list its home page and every sub-page on disk
_JTD = os.path.join(ROOT, "jc-themes")
if os.path.exists(os.path.join(_JTD, "index.html")):
    top.append("jc-themes/")
    top += ["jc-themes/%s/" % d for d in sorted(os.listdir(_JTD))
            if not d.startswith(("_", ".")) and os.path.isfile(os.path.join(_JTD, d, "index.html"))]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in [BASE + t for t in top] + URLS:
    sm.append("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (u, TODAY))
sm.append("</urlset>")
open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
print(len(URLS), "pages built;", len(URLS) + len(top), "URLs in sitemap.xml")

# ---------------- crawlable links from each subject app to its overview pages ----------------
def footer_links(sub, label):
    rows = [u for u in URLS if u.startswith(BASE + sub + "/")]
    if not rows: return
    items = []
    for u in rows:
        rel = u[len(BASE + sub + "/"):]
        d = os.path.join(ROOT, sub, rel, "index.html")
        t = re.search(r"<h1>(.*?)</h1>", open(d).read()).group(1)
        items.append('<a href="%s">%s</a>' % (rel, t))
    blk = ('<!--chapter-pages--><details class="chx"><summary>%s</summary><p>%s</p></details>'
           '<style>.chx{margin:14px 0 0;font-size:.92rem}.chx summary{cursor:pointer;font-weight:700;min-height:40px;display:flex;align-items:center}.chx p{display:flex;flex-wrap:wrap;gap:4px 14px;margin:6px 0 0}.chx a{color:inherit}</style><!--/chapter-pages-->') % (label, " ".join(items))
    f = os.path.join(ROOT, sub, "index.html"); s = open(f).read()
    s = re.sub(r"<!--chapter-pages-->.*?<!--/chapter-pages-->", "", s, flags=re.S)
    # Physics and Ag Science mark the spot, because their scripts also contain "</footer>" (printable sheets)
    slot = "<!--chapter-pages-slot-->"
    i = s.index(slot) if slot in s else s.rfind("</footer>")
    s = s[:i] + blk + s[i:]
    open(f, "w").write(s)

footer_links("physics", "Chapter overview pages")
footer_links("chemistry", "Chapter overview pages")
footer_links("ag", "Chapter overview pages")
footer_links("biology", "Chapter overview pages")
footer_links("jc", "Chapter overview pages")
footer_links("ty", "Module and mission overview pages")
print("footer links added")

# ---------------- homepage totals and the TY counts on the homepage card, so nobody has to edit them by hand ----------------
def totals():
    J = lambda *p: json.load(open(os.path.join(ROOT, *p)))
    def count(*dirs):
        return sum(1 for d in dirs for r, _, fs in os.walk(os.path.join(ROOT, d)) if "_build" not in r for f in fs if f.endswith((".pdf", ".pptx")))
    jt, ty = count("jc-themes/files", "jc-themes/slides"), count("ty")
    lessons = sum(len(u["lessons"]) for u in J("jc-themes", "lessons.json")["units"])
    bank = J("ty", "bank", "index.json")["sets"]
    mods = len(J("ty", "modules.json")["modules"]) + sum(1 for s in bank if s["kind"] == "module")
    oneoff = sum(len(s["lessons"]) for s in bank if s["kind"] == "one-off")
    miss = len(J("ty", "missions", "missions.json")["missions"])
    S, SJ = J("search.json"), J("search-j.json"); rows = S["r"] + SJ["r"]
    chs = sum(len(v) for v in S["ch"].values()) + len(SJ["ch"])
    hol = 16 * len(J("holidays", "sets", "index.json"))  # each holiday science set has 16 resources
    res = sum(1 for r in rows if r[1] == 2) + jt + ty + hol
    kw = sum(1 for r in rows if r[1] == 3)
    stats = ('<div class="stats" id="stats"><div><b>%d</b>chapters</div><div><b>{:,}</b>resources</div><div><b>{:,}</b>key words</div>'
             '<div><b>%d</b>lesson cards</div><div><b>%d</b>courses</div></div>' % (chs, lessons, len(S["ch"]) + 2)).format(res, kw)
    def put(page, *subs):
        f = os.path.join(ROOT, page); s = open(f).read()
        for pat, new in subs:
            s, n = re.subn(pat, lambda m: new, s)
            if n != 1: sys.exit("%s: expected one match for %s, found %d" % (page, pat, n))
        open(f, "w").write(s)
    put("index.html", (r"const JT=\{files:\d+,lessons:\d+\}", "const JT={files:%d,lessons:%d}" % (jt, lessons)),
        (r"const TY=\{files:\d+\}", "const TY={files:%d}" % ty), (r'<div class="stats" id="stats">.*?</div></div>', stats),
        (r"</span> (\d+ )?[Mm]odules</a>", "</span> %d modules</a>" % mods), (r"</span> \d+ missions</a>", "</span> %d missions</a>" % miss),
        (r"</span> (\d+ )?[Oo]ne-off lessons</a>", "</span> %d one-off lessons</a>" % oneoff))
    print("totals: %d chapters, %d resources, %d key words, %d TY modules, %d one-off lessons" % (chs, res, kw, mods, oneoff))
totals()
