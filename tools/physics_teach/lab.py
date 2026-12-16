"""Builds an experiment block for the slides from physics/exps.json, so the teaching slides use exactly
the same aim, apparatus and method as the site's Experiment lab."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EXPS = {int(e["n"]): e for e in json.load(open(os.path.join(ROOT, "physics", "exps.json")))}

def spec(n):
    e = EXPS[n]; m = re.search(r"Specification outcome\s+(.*)$", e["ref"])
    return ("Experiment %d (%s): specification outcome %s" % (n, e["title"], m.group(1).strip())) if m else None

def labfrom(n, m, img=None, plan=None, note=None):
    e = EXPS[n]; T = e.get("teach", {})
    app = [a.strip().rstrip(".") for a in re.split(r",\s*(?![^()]*\))", e["app"]) if a.strip()]
    if app and app[-1].startswith("and "): app[-1] = app[-1][4:]
    app = [a[0].upper() + a[1:] for a in app]
    res = [e["graph"].split(" Plot your graph on graph paper")[0]] + ([T["Expected result"]] if T.get("Expected result") else [])
    pre = []
    if T.get("Precautions"): pre.append(T["Precautions"])
    if T.get("Main sources of error"): pre.append("Sources of error: " + T["Main sources of error"])
    return dict(k="lab", t="Experiment %d: %s" % (n, e["title"]), aim=e["aim"], apparatus=app, method=e["method"],
                results=res, precautions=pre, img=img, m=m, safety=T.get("Safety"),
                plan=plan or ("Experiment %d: %s. Groups follow the method on the slides and record results in the Experiment lab on the FIOS site or in lab books." % (n, e["title"])),
                note=note or ("The FIOS Experiment lab (physics/#lab-%d) has the same method, a results table and a graph for students to fill in." % n))
