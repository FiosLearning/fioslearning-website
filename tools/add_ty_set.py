"""Adds or updates one TY resource bank set on the site.
   python3 tools/add_ty_set.py <folder holding set.json, L01/, L02/ ... and shared/>
Copies the files into ty/bank/<id>/, refreshes ty/bank/index.json (the short list the TY page and search load first)
and files-meta.json, and makes the files smaller (see shrink_files.py). Then run: python3 tools/build_pages.py"""
import json, os, re, shutil, subprocess, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STD = ["slides.pptx", "worksheet.pdf", "teacher-guide.pdf", "answer-key.pdf", "at-home.pdf"]
LIGHT = ["n", "folder", "title", "topic", "minutes", "room", "prep", "laptops", "big", "blurb"]
KINDS = ["module", "unit", "one-off"]

def pages(p):
    if p.endswith(".pptx"):
        return sum(1 for n in zipfile.ZipFile(p).namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, text=True, check=True).stdout)[1])

UP = str.maketrans("0123456789.−-", "⁰¹²³⁴⁵⁶⁷⁸⁹·⁻⁻")

def plain(t):
    """The TY page shows set.json as plain text, so <sup> becomes real superscripts and other tags go."""
    t = re.sub(r"<sup>(.*?)</sup>", lambda m: m[1].translate(UP), t)
    return re.sub(r"</?(b|i|em|strong)>", "", t)

def clean(v):
    return plain(v) if isinstance(v, str) else [clean(x) for x in v] if isinstance(v, list) else v

def main(src):
    D = json.loads(json.dumps(json.load(open(os.path.join(src, "set.json"))), ensure_ascii=False), object_hook=lambda o: {k: clean(v) for k, v in o.items()})
    if not re.fullmatch(r"[a-z]+(-[a-z]+)*", D["id"]): sys.exit("set id must be lower-case words joined by hyphens")
    files = ["shared/" + x["file"] for x in D.get("shared", [])]
    for l in D["lessons"]:
        files += [l["folder"] + "/" + f for f in STD + [x["file"] for x in l.get("extras", [])]]
    bad = [f for f in files if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9._-]+\.(pdf|pptx)", f) or ".." in f or not os.path.isfile(os.path.join(src, f))]
    if bad: sys.exit("missing or not allowed: " + ", ".join(bad))
    dst = os.path.join(ROOT, "ty", "bank", D["id"])
    if os.path.isdir(dst): shutil.rmtree(dst)
    mp = os.path.join(ROOT, "files-meta.json"); FM = json.load(open(mp)); pre = "ty/bank/%s/" % D["id"]
    FM = {k: v for k, v in FM.items() if not k.startswith(pre)}
    for f in files:
        out = os.path.join(dst, f); os.makedirs(os.path.dirname(out), exist_ok=True)
        shutil.copyfile(os.path.join(src, f), out)
        FM[pre + f] = [pages(out), max(1, round(os.path.getsize(out) / 1024))]
    json.dump(D, open(os.path.join(dst, "set.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(FM, open(mp, "w"), separators=(",", ":"))
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "shrink_files.py"), dst], check=True)  # keeps the site under the 1 GB limit
    ip = os.path.join(ROOT, "ty", "bank", "index.json"); I = json.load(open(ip))
    row = {k: D.get(k) for k in ("id", "title", "kind", "icon", "blurb")}
    row["shared"] = D.get("shared", []); row["lessons"] = [{**{k: l.get(k) for k in LIGHT}, "extras": l.get("extras", [])} for l in D["lessons"]]
    ids = [s["id"] for s in I["sets"]]
    if D["id"] in ids: I["sets"][ids.index(D["id"])] = row
    else: I["sets"].append(row)
    I["sets"].sort(key=lambda s: KINDS.index(s["kind"]))
    json.dump(I, open(ip, "w"), ensure_ascii=False, indent=1)
    # the homepage's TY file total
    n = sum(1 for d, _, fs in os.walk(os.path.join(ROOT, "ty")) if "_build" not in d for f in fs if f.endswith((".pdf", ".pptx")))
    hp = os.path.join(ROOT, "index.html"); h = open(hp).read()
    open(hp, "w").write(re.sub(r"const TY=\{files:\d+\}", "const TY={files:%d}" % n, h))
    print("%s: %d lessons, %d files" % (D["title"], len(D["lessons"]), len(files)))

if __name__ == "__main__": main(sys.argv[1])
