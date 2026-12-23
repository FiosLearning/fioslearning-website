"""Adds the built Ag Science teaching PowerPoints to the site: ag/manifest.json, files-meta.json, search.json and the overview pages.
Usage: python3 register.py 19 [20 ...]   (decks are ag/teach/chNN-teaching-slides.pptx)"""
import json, os, subprocess, sys
from pptx import Presentation
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); SEC = "Teaching PowerPoints"
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

def save(p, d, **k): json.dump(d, open(os.path.join(ROOT, p), "w", encoding="utf-8"), separators=(",", ":"), **k)

M, FM, S = J("ag/manifest.json"), J("files-meta.json"), J("search.json")
for n in map(int, sys.argv[1:]):
    g, p = "ch%02d" % n, "teach/ch%02d-teaching-slides.pptx" % n; fp = os.path.join(ROOT, "ag", p)
    slides = len(Presentation(fp).slides)
    M["files"] = [f for f in M["files"] if not (f["g"] == g and f["s"] == SEC)]
    i = max(k for k, f in enumerate(M["files"]) if f["g"] == g) + 1
    M["files"].insert(i, dict(g=g, s=SEC, t="Teaching slides (PowerPoint)", p=p))
    FM["ag/" + p] = [slides, round(os.path.getsize(fp) / 1024)]
    S["r"] = [x for x in S["r"] if not (x[0] == "a" and x[3] == SEC and x[4] == n)]
    i = max(k for k, x in enumerate(S["r"]) if x[0] == "a" and x[1] == 2 and x[4] == n) + 1
    S["r"].insert(i, ["a", 2, "Teaching slides (PowerPoint)", SEC, n, ""])
    print("registered chapter", n, slides, "slides")
save("ag/manifest.json", M, ensure_ascii=False); save("files-meta.json", FM); save("search.json", S, ensure_ascii=False)
subprocess.run([sys.executable, "tools/build_pages.py"], check=True, cwd=ROOT)
