"""Builds physics/planner/data.json for the Physics "Plan my year" page from the chapter files, the manifest and the teaching decks."""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..", "physics")
sys.path.insert(0, HERE)
man = json.load(open(os.path.join(ROOT, "manifest.json")))
exps = {e["n"]: e for e in json.load(open(os.path.join(ROOT, "exps.json")))}
slugs = {int(d[:2]): d for d in os.listdir(os.path.join(ROOT, "chapters")) if d[:2].isdigit()}
files = {}
for f in man["files"]: files.setdefault(f["g"], []).append(f)
def one(g, s, t=None):
    for f in files.get(g, []):
        if f["s"] == s and (t is None or f["t"].startswith(t)): return f["p"]
out = []
for c in man["chapters"]:
    n = c["n"]; g = "ch%02d" % n; CH = importlib.import_module("ch%02d" % n).CH; L = []
    for i, les in enumerate(CH["lessons"], 1):
        t = les["title"]; hl = bool(re.match(r"HL\b", t)) or t.endswith("(HL)")
        labs = []
        for b in les["blocks"]:
            if b.get("k") == "lab":
                bt = b.get("t") or b.get("title") or ""; m = re.match(r"Experiment (\d+)", bt)
                labs.append({"t": bt, "hl": bool(m and exps.get(int(m.group(1)), {}).get("lvl") == "HL")})
        L.append({"t": t, "hl": hl, "labs": labs, "pdf": "teach/%02d/ch%02d-lesson-%d.pdf" % (n, n, i), "docx": "teach/%02d/ch%02d-lesson-%d.docx" % (n, n, i)})
        for p in (L[-1]["pdf"], L[-1]["docx"]): assert os.path.exists(os.path.join(ROOT, p)), p
    out.append({"n": n, "t": c["title"], "page": "chapters/%s/" % slugs[n], "slides": one(g, "Teaching PowerPoints"), "test": one(g, "Chapter Tests"),
                "ws": one(g, "Student Worksheets"), "eq": one(g, "Examination Questions"), "L": L})
course = {k: next(f["p"] for f in man["files"] if f["g"] == "course" and f["t"] == k) for k in
          ("Complete Course - Revision Checklist", "Mixed Revision Paper 1", "Mixed Revision Paper 2", "Mixed Revision Paper 3", "SEC-Format Practice Paper - Higher Level",
           "SEC-Format Practice Paper - Ordinary Level", "Physics in Practice - Student Guide and Investigative Log", "Physics in Practice - Report Template (SEC formatting)",
           "Physics in Practice - Report Checklist and Self-Assessment", "Examination Technique and Command Words")}
os.makedirs(os.path.join(ROOT, "planner"), exist_ok=True)
json.dump({"chapters": out, "course": course}, open(os.path.join(ROOT, "planner", "data.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "chapters,", sum(len(c["L"]) for c in out), "lessons,", sum(len(l["labs"]) for c in out for l in c["L"]), "labs,", sum(l["hl"] for c in out for l in c["L"]), "HL-only lessons")
