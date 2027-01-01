"""Adds or updates TY missions on the site.
   python3 tools/add_ty_missions.py <folder holding missions.json and M12/, M13/ ...> [more folders]
Copies the six files of each mission into ty/missions/m<nn>/, puts its text in ty/missions/missions.json in number order
refreshes files-meta.json and makes the files smaller (see shrink_files.py). Then run: python3 tools/build_pages.py"""
import json, os, shutil, subprocess, sys
from add_ty_set import ROOT, clean, pages
FILES = ["slides.pptx", "worksheet.pdf", "teacher-guide.pdf", "answer-key.pdf", "missed-it.pdf", "poster.pdf"]
KEYS = ["n", "folder", "title", "icon", "strand", "colour", "prep", "level", "big", "blurb", "learn", "equipment", "before", "hook",
        "steps", "explain", "expect", "tips", "safety", "pack", "extension", "home"]

mp, jp = os.path.join(ROOT, "files-meta.json"), os.path.join(ROOT, "ty", "missions", "missions.json")
FM, D = json.load(open(mp)), json.load(open(jp))
have = {m["n"]: m for m in D["missions"]}
for src in sys.argv[1:]:
    for m in json.load(open(os.path.join(src, "missions.json")))["missions"]:
        gone = [k for k in KEYS if not m.get(k)]
        if gone or m["folder"] != "m%02d" % m["n"]: sys.exit("mission %s: missing %s" % (m["n"], ", ".join(gone) or "folder name"))
        out = os.path.join(ROOT, "ty", "missions", m["folder"]); os.makedirs(out, exist_ok=True)
        for f in FILES:
            shutil.copyfile(os.path.join(src, m["folder"].upper(), f), os.path.join(out, f))
            FM["ty/missions/%s/%s" % (m["folder"], f)] = [pages(os.path.join(out, f)), max(1, round(os.path.getsize(os.path.join(out, f)) / 1024))]
        have[m["n"]] = {k: clean(v) for k, v in m.items()}
D["missions"] = [have[n] for n in sorted(have)]
if sorted(have) != list(range(1, len(have) + 1)): sys.exit("the page needs missions numbered 1, 2, 3 ... with no gaps")
json.dump(D, open(jp, "w"), ensure_ascii=False, indent=1)
json.dump(FM, open(mp, "w"), separators=(",", ":"))
subprocess.run([sys.executable, os.path.join(ROOT, "tools", "shrink_files.py"), os.path.join(ROOT, "ty", "missions")], check=True)
print("%d missions" % len(D["missions"]))
