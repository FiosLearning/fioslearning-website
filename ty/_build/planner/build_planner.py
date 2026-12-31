#!/usr/bin/env python3
"""Builds ty/planner/planner-data.json, which the TY planner page reads.

Run from anywhere after a lesson's equipment, title or timing changes:  python3 ty/_build/planner/build_planner.py
It stops with a list if a lesson has equipment that isn't in items.txt or rules.txt.
"""
import json
import re
from pathlib import Path

from sets import LABS, PARTS, SETS, SINGLES, STARTERS

HERE = Path(__file__).resolve().parent
TY = HERE.parents[1]

# Rows that are printed, made in an earlier lesson or already in every room. Printing checklists cover the printing.
NOT_BOUGHT = re.compile(
    r"\.pdf|\.pptx|shared folder|\bcards?\b(?! |, a4|board)|cards, |card sets?$|sheets?$|slips|forms|certificates|rubric|journal|"
    r"diar|handbook|poster|signs|files?$|notebook|template|charts?$|programmes|labels, care|tokens|script|tracker|planner|guide|"
    r"profile|budget|letter$|statements|grids|maps?$|props|instruments|kits|game boards|rota|panel|scale|bingo|play money|wheels|"
    r"calendar|report card|catalogue|bill$|picture|mats?$|running order|passes|numbers|key$|tables?$|data|envelope or|launch lane|"
    r"log|cheque|board$|board space|pages?$|materials for|outfits|crew sub|dyed squares|mark ii|bridges from|trial pots|living pots|"
    r"wall space|fan station|tables and cloths|projector|cash box|^water|warm |^tap water|bottle of tap|limp|kit order|phone charger|"
    r"school library|hoop or paper|€5|ball and a", re.I)
UNITS = {
    "g": [("kg", 1000), ("g", 1), ("teaspoons?", 5)], "kg": [("kg", 1), ("g", .001), ("litres?", 1.5)],
    "ml": [("ml", 1), ("litres?", 1000), ("cm³", 1)], "litres": [("litres?", 1)],
    "m": [("m", 1), ("cm", .01), ("ball", 20)], "cm": [("cm", 1), ("m", 100)],
    "tablespoons": [("tablespoons?", 1), ("teaspoons?", 1 / 3)],
}

items, aliases, rules, kits, problems = {}, [], [], {}, []


def lines(name):
    return [x for x in (HERE / name).read_text(encoding="utf-8").splitlines() if x.strip() and x[0] != "#"]


def matches(pattern, text):
    return text == pattern or (pattern.endswith("*") and text.startswith(pattern[:-1]))


def item(start):
    """The item whose name starts with (or else contains) the text; the shortest if there are several."""
    start = start.strip().lower()
    found = [n for n in items if n.lower().startswith(start)] or [n for n in items if start in n.lower()]
    if not found:
        raise SystemExit(f"rules.txt or modules.txt names an item that isn't in items.txt: {start}")
    return min(found, key=len)


def amount(text, unit, name=""):
    """The number to buy from an amount such as '3 to 6' or '1.5 litres'. None if it can't be read."""
    text = text.replace(",", "").replace("½", "0.5")
    if unit == "ml" and "drops" in text:
        return 10
    if unit in UNITS:
        for word, factor in UNITS[unit]:
            found = re.search(r"([\d.]+)\s*" + word + r"\b", text)
            if found:
                return float(found[1]) * factor
        return None
    text = re.sub(r"\([^)]*\)", "", text).strip()
    if re.match(r"optional|as |if ", text, re.I):
        return 0
    if re.match(r"a (few|pair)|shared|plenty", text, re.I):
        return 1 if name and items[name][1] == "S" else 4
    found = re.search(r"([\d.]+) to ([\d.]+)", text)
    if found:
        return float(found[1 if name == "Balances" else 2])
    found = re.search(r"[\d.]+", text)
    if found:
        return float(found[0])
    return 1 if re.search(r"pack|one|box|quarter|small", text, re.I) else None


def put(lesson, name, n):
    if n > 0:
        kit = kits.setdefault(lesson, {})
        kit[name] = round(max(kit.get(name, 0), n) if items[name][1] in "RS" else kit.get(name, 0) + n, 2)


def ruled(value, text, name):
    """An amount in rules.txt: a number, or an @ code that reads the row."""
    numbers = [float(x) for x in re.findall(r"[\d.]*\d", text.replace(",", ""))]
    if value == "@F":   # half-tracks: each length of lagging is cut in two
        return numbers[0] / 2
    if value == "@G":   # gloves are listed in pairs or boxes
        return 100 if "box" in text else numbers[0] * (2 if "pair" in text else 1)
    if value == "@2":
        return numbers[-1]
    if value == "@S":
        return amount(text, "g") or 30
    if value == "@B":
        return amount(text, "g") or 45
    if value == "@":
        return amount(text, items[name][2], name)
    return float(value)


for line in lines("items.txt"):
    name, shop, how, rest = line.split("|", 3)
    unit, _, names = rest.partition(":")
    items[name] = (shop, how, unit.strip())
    aliases += [(a.strip(), name) for a in names.split(";") if a.strip()]
for line in lines("rules.txt"):
    pattern, out = line.split(" => ")
    rules.append((pattern, [] if out == "-" else [tuple(x.split("=")) for x in out.split(";")]))

index = json.loads((TY / "bank/index.json").read_text(encoding="utf-8"))["sets"]
sets = []
for entry in index:
    full = json.loads((TY / "bank" / entry["id"] / "set.json").read_text(encoding="utf-8"))
    lessons = []
    for l in full["lessons"]:
        code = f"{entry['id']}.{l['n']}"
        for name, qty, _note in l.get("equipment", []):
            low = name.lower().strip()
            options = [(2 * len(a), [(b, "@")]) for a, b in aliases if matches(a, low)]
            options += [(2 * len(a) + 1, b) for a, b in rules if matches(a, low)]
            if not options:
                if not NOT_BOUGHT.search(low):
                    problems.append(f"{code}: {name} ({qty})")
                continue
            for target, value in max(options, key=lambda o: o[0])[1]:
                target = item(target)
                n = ruled(value.strip(), qty, target)
                if n is None:
                    problems.append(f"{code}: can't read the amount of {name} ({qty}) as {target}")
                else:
                    put(code, target, n)
        steps = [[int(re.split(r"\D+", r[0])[1]), re.sub(r"^(Do it|Hook|Predict): *", "", r[1])] for r in l["plan"]]
        lessons.append({"t": l["title"], "m": l["minutes"], "r": int(l["room"] == "lab"), "p": l["prep"],
                        "l": int(bool(l["laptops"])), "s": steps})
    sets.append({"id": entry["id"], "t": full["title"], "k": entry["kind"], "i": entry["icon"],
                 "u": f"#m-bank-{entry['id']}", "L": lessons})
for m in json.loads((TY / "modules.json").read_text(encoding="utf-8"))["modules"]:
    sets.append({"id": m["folder"], "t": m["short"], "k": "module", "i": m["icon"], "u": f"#m-{m['id']}",
                 "whole": int(m["folder"] != "csi"),  # its kit is listed for the module, not lesson by lesson
                 "L": [{"t": l["title"], "m": 60, "r": int(l["n"] in LABS.get(m["folder"], []))} for l in m["lessons"]]})
sets.append({"id": "missions", "t": "TY Missions", "k": "module", "i": "🎯", "u": "#m-missions",
             "L": [{"t": m["title"], "m": 50, "r": int(m["n"] in LABS["missions"]), "p": m["prep"]}
                   for m in json.loads((TY / "missions/missions.json").read_text(encoding="utf-8"))["missions"]]})

for line in lines("modules.txt"):
    code, kit = line.split(": ", 1)
    for x in kit.split(";"):
        target, n = x.split("=")
        put(code if "." in code else code + ".1", item(target), float(n))
if problems:
    raise SystemExit("Add these to items.txt or rules.txt:\n" + "\n".join(problems))


def interests(text):
    return {w[:-1]: int(w[-1]) for w in text.split()}


names = [n for n in items if any(n in k for k in kits.values())]
where = {n: i for i, n in enumerate(names)}
for s in sets:
    if s["id"] in SETS:
        tags, s["good"], s["bad"] = SETS[s["id"]]
        s["tags"] = interests(tags)
        if s["id"] in PARTS:
            s["part"] = 1
    if s["id"] in SINGLES:
        assert len(SINGLES[s["id"]]) == len(s["L"]), s["id"]
        s["one"] = [interests(t) for t in SINGLES[s["id"]]]
    elif s["k"] == "one-off":
        s["one"] = [s["tags"]] * len(s["L"])
    for n, l in enumerate(s["L"], 1):
        kit = kits.get(f"{s['id']}.{n}")
        if kit:
            l["e"] = [[where[k], int(v) if v == int(v) else v] for k, v in kit.items()]
assert all("tags" in s or "one" in s for s in sets)

out = TY / "planner/planner-data.json"
out.write_text(json.dumps({"items": [[n, *items[n]] for n in names], "sets": sets, "starters": STARTERS},
                          ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"{sum(len(s['L']) for s in sets)} lessons, {len(names)} items, {out.stat().st_size // 1024} KB")
