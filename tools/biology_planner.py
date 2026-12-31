"""Builds biology/planner/planner-data.json, which the Biology year planner reads. Run it again if chapters, notes or practicals change."""
import json, os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "biology")
load = lambda f: json.load(open(os.path.join(B, f), encoding="utf-8"))
notes, WAIT = load("notes.json"), {6: "Needs 30 minutes to stand", 14: "Check the plates after 2 days", 15: "Check the plates after 4 to 5 days", 17: "Check the seeds after 5 days"}
data = {"chapters": [{"n": c["n"], "t": c["title"], "s": [[s["t"], len(s["b"]), 1 if s["hl"] else 0] for s in notes[str(c["n"])]]} for c in load("manifest.json")["chapters"]],
        "labs": [{"n": x["n"], "c": x["c"], "t": x["title"], "kit": [k.strip() for k in x["app"].split(";")], **({"w": WAIT[x["n"]]} if x["n"] in WAIT else {})} for x in load("exps.json")],
        # the order in biology/f/Course-Scheme-of-Work.pdf
        "order": {"5": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21], "6": [14, 15, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]}}
json.dump(data, open(os.path.join(B, "planner", "planner-data.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
