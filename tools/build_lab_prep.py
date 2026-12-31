#!/usr/bin/env python3
"""Builds prep/data.json for the lab prep list page (prep/).

Amounts are in tools/lab_prep/<subject>.txt, one block per practical:
  #ch 17            course (ph ch bi ag jc) and practical number. "data" after it means no lab equipment
  e name|qty        equipment      m = materials      c = chemical, with {key@mol/L}, {key%percent}, {key@s} solid or {key}
  p / x / d text    prepare ahead / extra safety note / clearing up
  G = safety glasses for each student, V = disposable gloves for each student
Quantity: 2 (each group), /3 (one between 3 groups), =1 (one for the class), s1 (each student).
~ before a quantity: our suggestion, not on the practical sheet. + before a name: not in the sheet's equipment list.
Titles, sheet equipment and sheet safety notes come from <subject>/exps.json and jc_sheets.txt. Hazards are in chemicals.json."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R, "tools", "lab_prep")
SUBJ = [("jc", "jc", "Junior Cycle Science"), ("bi", "biology", "Leaving Cert Biology"), ("ch", "chemistry", "Leaving Cert Chemistry"),
        ("ph", "physics", "Leaving Cert Physics"), ("ag", "ag", "Leaving Cert Ag Science")]
CH = json.load(open(os.path.join(D, "chemicals.json"), encoding="utf-8")); CH.pop("_about")
UNITS = "cm3 g kg L m cm sheet piece pair set roll bag bottle handful".split()
errs, used = [], set()
nice = lambda s: re.sub(r"\b(c?m)([23])\b", lambda m: m[1] + "²³"[int(m[2]) - 2], s).replace("'", "’")

def qty(q, where):
    m = re.fullmatch(r"(~?)([=/s]?)(\d+(?:\.\d+)?)(?: to (\d+))?(?: (.+))?", q)
    if not m: errs.append("%s: bad quantity %r" % (where, q)); return {}
    o = {"n": float(m[3])}
    if m[1]: o["g"] = 1
    if m[2]: o["k"] = m[2]
    if m[4]: o["hi"] = float(m[4])
    rest = m[5] or ""
    if rest:
        u, _, t = rest.partition(" ")
        if u in UNITS: o["u"] = nice(u)
        else: t = rest
        if t: o["t"] = t
    return o

def parse(path, code):
    P, cur = {}, None
    for i, l in enumerate(open(path, encoding="utf-8"), 1):
        l = l.rstrip("\n"); w = "%s:%d" % (os.path.basename(path), i)
        if not l: continue
        if l[0] == "#":
            a = l[1:].split(); n = int(a[1])
            if a[0] != code or n in P: errs.append(w + ": bad or repeated heading")
            cur = P[n] = {}
            if a[2:] == ["data"]: cur["data"] = 1
        elif l == "G": cur.setdefault("e", []).append({"i": "Safety glasses", "a": 1, "n": 1, "k": "s", "g": 1})
        elif l == "V": cur.setdefault("e", []).append({"i": "Disposable gloves", "a": 1, "n": 1, "k": "s", "g": 1, "u": "pair"})
        elif l[0] in "pxd" and l[1] == " ": cur.setdefault(l[0], []).append(nice(l[2:]))
        elif l[0] in "emc" and l[1] == " " and l.count("|") == 1:
            name, q = l[2:].split("|"); o = qty(q, w)
            if name[0] == "+": o["a"] = 1; name = name[1:]
            m = re.search(r"\s*\{(\w+)(?:([@%])([\d.]+|s))?\}$", name)
            if m:
                name = name[:m.start()]
                if m[1] not in CH: errs.append(w + ": unknown chemical " + m[1]); continue
                c = CH[m[1]]; used.add(m[1]); o["c"] = m[1]
                if m[2] == "%": o["pc"] = float(m[3])
                elif m[3] == "s": o["s"] = 1; "s" in c or errs.append(w + ": no solid hazard")
                elif m[2]: o["m"] = float(m[3]); "bands" in c or errs.append(w + ": no bands")
                elif "t" not in c: errs.append(w + ": needs a strength")
                x = re.search(r"([\d.]+) ?(?:M|mol/L|%)", name)
                if x and m[3] and m[3] != "s" and float(x[1]) != float(m[3]): errs.append(w + ": strength in name and key differ")
            o["i"] = nice(name); cur.setdefault(l[0], []).append(o)
        else: errs.append(w + ": cannot read " + l)
    return P

def cells(r): return [c.strip() for c in r.replace("§", "").split("|")]

out = {"subjects": [], "chem": {}}
for code, folder, name in SUBJ:
    P = parse(os.path.join(D, {"jc": "jc", "bi": "biology", "ch": "chemistry", "ph": "physics", "ag": "ag"}[code] + ".txt"), code)
    L = []
    if code == "jc":
        titles = {c["n"]: c["t"] for c in json.load(open(os.path.join(R, "jc", "data.json"), encoding="utf-8"))["chapters"]}
        src = []
        for l in open(os.path.join(D, "jc_sheets.txt"), encoding="utf-8"):
            a = l.strip().split("|"); src.append({"n": int(a[0]), "title": a[1], "ss": a[2:], "ref": "Chapter " + a[0] + ": " + titles[int(a[0])]})
    else:
        src = json.load(open(os.path.join(R, folder, "exps.json"), encoding="utf-8"))
    if sorted(P) != sorted(e["n"] for e in src): errs.append(code + ": lists and sheets do not match: %s" % sorted(set(P) ^ {e["n"] for e in src}))
    for e in src:
        n = e["n"]; p = dict(P.get(n, {}))
        t = re.sub(r"^(Classroom (activity|practical)( \d)?|Practical \d|SPA( \(Higher Level only\))?|(Secondary data|Field) activity|Activity): ", "", e["title"])
        p.update(n=n, t=nice(t[0].upper() + t[1:]), r=re.sub(r"\s*\|.*", "", e.get("ref", "")).strip())
        if e.get("lvl") == "HL": p["hl"] = 1
        s = list(e.get("ss", []))
        for row in (e.get("risk") or [])[0:]:
            c = cells(row)
            if c[0] == "Hazard" or c[-1] in ("—", "Normal classroom rules"): continue
            s.append(c[0] if len(c) == 1 else c[0] + ": " + (c[1][0].lower() + c[1][1:] + ". " if len(c) > 2 else "") + c[-1])
        pr = (e.get("teach") or {}).get("Precautions")
        if pr and not p.get("data"): s += [pr] if isinstance(pr, str) else pr
        if s: p["s"] = [nice(x.strip().rstrip(".") + ".") for x in s]
        L.append(p)
    out["subjects"].append({"k": code, "f": folder, "t": name, "p": L})
for k in sorted(CH):
    if k not in used: errs.append("chemical never used: " + k)
    out["chem"][k] = {a: ([[b[0], nice(b[1])] for b in v] if a == "bands" else nice(v) if isinstance(v, str) else v) for a, v in CH[k].items()}
if errs: print("\n".join(errs)); sys.exit(1)
f = os.path.join(R, "prep", "data.json")
json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("prep/data.json:", ", ".join("%s %d" % (s["t"], len(s["p"])) for s in out["subjects"]), "·", os.path.getsize(f) // 1024, "KB")
