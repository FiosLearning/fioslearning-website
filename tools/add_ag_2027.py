"""Adds the Ag Science resources for the 2027 specification to the site: PDFs, ag/manifest.json, ag/spec2027.json, files-meta.json and search.json.
Usage: python3 tools/add_ag_2027.py FOLDER   (FOLDER has info.json and the PDFs it names). Running it again replaces the same files. It then runs tools/build_pages.py."""
import json, os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = sys.argv[1]
NOTES, MS = "2027 specification", "2027 marking schemes"; FIRST = 392
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
def save(p, d, **k): json.dump(d, open(os.path.join(ROOT, p), "w", encoding="utf-8"), separators=(",", ":"), **k)

M, FM, S = J("ag/manifest.json"), J("files-meta.json"), J("search.json")
info = sorted(json.load(open(os.path.join(SRC, "info.json"), encoding="utf-8")), key=lambda x: x["ch"])
M["files"] = [f for f in M["files"] if f["s"] not in (NOTES, MS)]
S["r"] = [r for r in S["r"] if not (r[0] == "a" and r[1] == 2 and r[3] in (NOTES, MS))]
num, page = FIRST, []
for x in info:
    g, n, files = "ch%02d" % x["ch"], x["ch"], []
    for sec, src, tail in ((NOTES, x["notes"], "notes and questions"), (MS, x["ms"], "marking scheme")):
        rel = "f/%d.pdf" % num; fp = os.path.join(ROOT, "ag", rel); shutil.copyfile(os.path.join(SRC, src + ".pdf"), fp)
        pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", fp], capture_output=True, text=True, check=True).stdout).group(1))
        FM["ag/" + rel] = [pages, round(os.path.getsize(fp) / 1024)]
        t = "2027: %s (%s)" % (x["title"], tail)
        M["files"].insert(max(k for k, f in enumerate(M["files"]) if f["g"] == g) + 1, dict(g=g, s=sec, t=t, p=rel))
        S["r"].insert(max(k for k, r in enumerate(S["r"]) if r[0] == "a" and r[1] == 2 and r[4] == n) + 1, ["a", 2, t, sec, n, str(num)])
        files.append(rel); num += 1
    page.append(dict(ch=n, ref=x["ref"], title=x["title"], lo=x["lo"], lead=x["lead"], notes=files[0], ms=files[1]))
hub = ["a", 1, "New Ag Science specification 2027", "Resources for students starting 5th Year from September 2027", 0, "", "ag/2027/", "2027 specification"]
if not any(len(r) > 6 and r[6] == "ag/2027/" for r in S["r"]):
    S["r"].insert(next(k for k, r in enumerate(S["r"]) if len(r) > 6 and r[6] == "ag/planner/") + 1, hub)
save("ag/manifest.json", M, ensure_ascii=False); save("files-meta.json", FM); save("search.json", S, ensure_ascii=False)
json.dump(page, open(os.path.join(ROOT, "ag/spec2027.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "tools/build_pages.py"], check=True, cwd=ROOT)
