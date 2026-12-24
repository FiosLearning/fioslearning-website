"""Adds or updates one TY pack: files that work with every module, such as a portfolio or a year planner.
   python3 tools/add_ty_pack.py <folder holding pack.json and its files>
Copies the files into ty/packs/<id>/, refreshes ty/packs/index.json (read by the TY page and both searches),
files-meta.json and the homepage's file total. Then run: python3 tools/build_pages.py"""
import json, os, re, shutil, subprocess, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def pages(p):
    if p.endswith(".pptx"):
        return sum(1 for n in zipfile.ZipFile(p).namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, text=True, check=True).stdout)[1])

def main(src):
    D = json.load(open(os.path.join(src, "pack.json")))
    if not re.fullmatch(r"[a-z]+(-[a-z]+)*", D["id"]): sys.exit("pack id must be lower-case words joined by hyphens")
    files = [x["file"] for x in D["files"]]
    bad = [f for f in files if not re.fullmatch(r"[A-Za-z0-9_-]+\.(pdf|pptx|xlsx)", f) or not os.path.isfile(os.path.join(src, f))]
    if bad: sys.exit("missing or not allowed: " + ", ".join(bad))
    dst = os.path.join(ROOT, "ty", "packs", D["id"])
    if os.path.isdir(dst): shutil.rmtree(dst)
    os.makedirs(dst)
    mp = os.path.join(ROOT, "files-meta.json"); FM = json.load(open(mp)); pre = "ty/packs/%s/" % D["id"]
    FM = {k: v for k, v in FM.items() if not k.startswith(pre)}
    for f in files:
        out = os.path.join(dst, f); shutil.copyfile(os.path.join(src, f), out)
        if not f.endswith(".xlsx"): FM[pre + f] = [pages(out), max(1, round(os.path.getsize(out) / 1024))]
    json.dump(FM, open(mp, "w"), separators=(",", ":"))
    ip = os.path.join(ROOT, "ty", "packs", "index.json")
    I = json.load(open(ip)) if os.path.isfile(ip) else {"packs": []}
    row = {k: D[k] for k in ("id", "title", "icon", "blurb", "files")}
    ids = [p["id"] for p in I["packs"]]
    if D["id"] in ids: I["packs"][ids.index(D["id"])] = row
    else: I["packs"].append(row)
    json.dump(I, open(ip, "w"), ensure_ascii=False, indent=1)
    # the homepage's TY file total
    n = sum(1 for d, _, fs in os.walk(os.path.join(ROOT, "ty")) if "_build" not in d for f in fs if f.endswith((".pdf", ".pptx")))
    hp = os.path.join(ROOT, "index.html"); h = open(hp).read()
    open(hp, "w").write(re.sub(r"const TY=\{files:\d+\}", "const TY={files:%d}" % n, h))
    print("%s: %d files" % (D["title"], len(files)))

main(sys.argv[1])
