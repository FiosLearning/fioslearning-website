"""Adds the built teaching slides and lesson plans to physics/manifest.json and files-meta.json,
then rebuilds the chapter overview pages.  Usage: python3 register.py 1 2 3   (or "all")"""
import json, os, sys, importlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
from pypdf import PdfReader
from pptx import Presentation

def run(nums):
    mp = os.path.join(ROOT, "physics", "manifest.json"); M = json.load(open(mp))
    fm_p = os.path.join(ROOT, "files-meta.json"); FM = json.load(open(fm_p))
    for n in nums:
        d = os.path.join(ROOT, "physics", "teach", "%02d" % n)
        if not os.path.isdir(d): continue
        ch = importlib.import_module("ch%02d" % n).CH
        g = "ch%02d" % n
        M["files"] = [f for f in M["files"] if not (f["g"] == g and f["s"] in ("Teaching PowerPoints", "Lesson Plans"))]
        new = [dict(g=g, s="Teaching PowerPoints", t="Teaching slides: %d lessons (PowerPoint)" % len(ch["lessons"]), p="teach/%02d/ch%02d-teaching-slides.pptx" % (n, n))]
        for i, L in enumerate(ch["lessons"]):
            for ext, lab in (("pdf", "PDF"), ("docx", "Word")):
                new.append(dict(g=g, s="Lesson Plans", t="Lesson %d plan: %s (%s)" % (i + 1, L["title"], lab), p="teach/%02d/ch%02d-lesson-%d.%s" % (n, n, i + 1, ext)))
        # keep chapter files together: insert after the chapter's last file
        idx = max([k for k, f in enumerate(M["files"]) if f["g"] == g] or [len(M["files"]) - 1]) + 1
        M["files"][idx:idx] = new
        for f in new:
            rel = "physics/" + f["p"]; fp = os.path.join(ROOT, rel); kb = round(os.path.getsize(fp) / 1024)
            if fp.endswith(".pdf"): pg = len(PdfReader(fp).pages)
            elif fp.endswith(".pptx"): pg = len(Presentation(fp).slides)
            else: pg = None
            FM[rel] = [pg, kb]
        print("registered chapter", n, len(new), "files")
    json.dump(M, open(mp, "w"), ensure_ascii=False, separators=(",", ":"))
    json.dump(FM, open(fm_p, "w"), separators=(",", ":"))
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "physics_teach", "search_sync.py")], check=True, cwd=ROOT)
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_pages.py")], check=True, cwd=ROOT)

if __name__ == "__main__":
    a = sys.argv[1:]; run(range(1, 32) if a == ["all"] else [int(x) for x in a])
