"""Add the Physics teaching slides and lesson plans to search.json (one entry per deck and per lesson plan).
Safe to re-run: old teaching entries are removed first. Entries have no file id, so a search hit opens the chapter."""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SECS = ("Teaching PowerPoints", "Lesson Plans")

def main():
    sp = os.path.join(ROOT, "search.json")
    d = json.load(open(sp, encoding="utf-8"))
    m = json.load(open(os.path.join(ROOT, "physics", "manifest.json"), encoding="utf-8"))
    r = [x for x in d["r"] if not (x[0] == "p" and x[1] == 2 and x[3] in SECS)]
    new = {}
    for f in m["files"]:
        if f["s"] not in SECS: continue
        n = int(f["g"][2:]); t = re.sub(r" \((PDF|Word|PowerPoint)\)$", "", f["t"])
        new.setdefault(n, [])
        e = ["p", 2, t, f["s"], n, ""]
        if e not in new[n]: new[n].append(e)
    for n in sorted(new):
        idx = max((i for i, x in enumerate(r) if x[0] == "p" and x[1] == 2 and len(x) > 4 and x[4] == n), default=len(r) - 1)
        r[idx + 1:idx + 1] = new[n]
    d["r"] = r
    json.dump(d, open(sp, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("teaching entries:", sum(len(v) for v in new.values()))

if __name__ == "__main__":
    main()
