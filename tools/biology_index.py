#!/usr/bin/env python3
"""Adds Leaving Cert Biology to the landing page search (search.json) and the page counts and file sizes of its
PDFs and PowerPoints to files-meta.json. Everything comes from biology/manifest.json and biology/defs.json.
Safe to re-run: the old Biology entries are removed first. Needs pdfinfo (poppler-utils).

Run from the repository root:  python3 tools/biology_index.py   then:  python3 tools/build_pages.py
"""
import json, os, re, subprocess, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
def save(p, d, **k): json.dump(d, open(os.path.join(ROOT, p), "w", encoding="utf-8"), separators=(",", ":"), **k)

def pages(path):
    if path.endswith(".pptx"):
        return sum(1 for n in zipfile.ZipFile(path).namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
    if path.endswith(".docx"):  # Word files show their size only, so the count is not used
        return 1
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", path], capture_output=True, text=True, check=True).stdout)[1])

def main():
    M, DEFS, S, FM = load("biology/manifest.json"), load("biology/defs.json"), load("search.json"), load("files-meta.json")
    FM = {k: v for k, v in FM.items() if not k.startswith("biology/")}
    for f in M["files"]:
        rel = "biology/" + f["p"]; path = os.path.join(ROOT, rel)
        FM[rel] = [pages(path), round(os.path.getsize(path) / 1024)]
    # row format: [subject, kind, title, description, chapter, pdf key, link, label]; kinds are listed in index.html
    rows = [["b", 0, c["title"], "", c["n"]] for c in M["chapters"]]
    rows += [["b", 1, s, "", c["n"]] for c in M["chapters"] for s in c["secs"]]
    rows.append(["b", 1, "AAC: Biology in Practice Investigation", "Additional Assessment Component, 40%: rules, stages, log, checklist and report template", 0, "", "biology/#aac", "AAC"])
    rows.append(["b", 1, "Biology year planner for teachers", "Plan your year: 5th or 6th year, your weeks, classes and class length, week by week", 0, "", "biology/planner/", "Planner"])
    for f in M["files"]:
        n = 0 if f["g"] == "course" else int(f["g"][2:])
        rows.append(["b", 2, f["t"], f["s"] if f["s"] != f["t"] else "", n, "", "biology/" + f["p"], {"pptx": "📊 PowerPoint", "docx": "📝 Word"}.get(f["p"].rsplit(".", 1)[1], "📄 PDF")])
    rows += [["b", 3, d["t"], d["d"], d["c"]] for d in sorted(DEFS, key=lambda d: d["t"].lower())]
    S["ch"]["b"] = [[c["n"], c["title"]] for c in M["chapters"]]
    S["r"] = [r for r in S["r"] if r[0] != "b"] + rows
    save("search.json", S, ensure_ascii=False); save("files-meta.json", FM)
    print(len(rows), "search entries;", len(M["files"]), "files measured")

if __name__ == "__main__":
    main()
