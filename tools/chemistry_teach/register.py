"""Adds the built Chemistry teaching PowerPoints to the site: chemistry/manifest.json, files-meta.json, search.json and the overview pages.
Usage: python3 register.py 5 [6 ...] | all   (decks are chemistry/teach/chNN-teaching-slides.pptx)"""
import json, os, subprocess, sys
from pptx import Presentation
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); SEC, T = "Teaching PowerPoints", "Teaching slides (PowerPoint)"
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

def save(p, d, **k):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f: json.dump(d, f, separators=(",", ":"), **k)

M, FM, S = J("chemistry/manifest.json"), J("files-meta.json"), J("search.json")
for n in (range(1, 27) if sys.argv[1:] == ["all"] else map(int, sys.argv[1:])):
    g, p = "ch%02d" % n, "teach/ch%02d-teaching-slides.pptx" % n; fp = os.path.join(ROOT, "chemistry", p)
    slides = len(Presentation(fp).slides)
    M["files"] = [f for f in M["files"] if not (f["g"] == g and f["s"] == SEC)]
    M["files"].insert(max(k for k, f in enumerate(M["files"]) if f["g"] == g) + 1, dict(g=g, s=SEC, t=T, p=p))
    FM["chemistry/" + p] = [slides, round(os.path.getsize(fp) / 1024)]
    S["r"] = [x for x in S["r"] if not (x[0] == "c" and x[3] == SEC and x[4] == n)]
    S["r"].insert(max(k for k, x in enumerate(S["r"]) if x[0] == "c" and x[1] == 2 and x[4] == n) + 1, ["c", 2, T, SEC, n, "", "chemistry/" + p, "📊 PowerPoint"])
    print("registered chapter", n, slides, "slides")
save("chemistry/manifest.json", M, ensure_ascii=False); save("files-meta.json", FM); save("search.json", S, ensure_ascii=False)
subprocess.run([sys.executable, "tools/build_pages.py"], check=True, cwd=ROOT)
