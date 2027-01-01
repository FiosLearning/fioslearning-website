"""Extra teaching content for every deck, drawn from checked site data (January 2027 upgrade).

Per lesson (when the lesson has practice time to spare):
  words    - up to four key words with the scientific definition and a simple English version (physics/defs.json)
  mistakes - the lesson's common mistakes, as a "watch out" slide
  mcq      - two four-option quiz questions with the answer and explanation revealed on click (physics/quiz.json)
Per chapter (after the lessons, not timed): a chapter review with the key formulae, Physics in the news
(physics/cases.json), the remaining key words and the remaining quiz questions.
"""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "physics")
_cache = {}
def data(name):
    if name not in _cache: _cache[name] = json.load(open(os.path.join(ROOT, name + ".json")))
    return _cache[name]

STOP = set("the a an of to and in is are be for on with by as at it its this that from or what which how why when does do their there than into your you they can will one two use used using".split())
def words(t): return {w for w in re.findall(r"[a-z]{3,}", t.lower()) if w not in STOP}

def lesson_text(L):
    bits = [L["title"]] + L["intentions"]
    for b in L["blocks"]:
        bits.append(b.get("t", ""))
        for k in ("pts", "steps"):
            bits += [p if isinstance(p, str) else "" for p in b.get(k, [])]
        for it in b.get("items", []): bits += list(it)
        for r in b.get("rows", []): bits += [str(c) for c in r]
        if b.get("q"): bits.append(b["q"])
        if b.get("f"): bits.append(b["f"])
    bits += [q + " " + a for q, a in L.get("starter", []) + L.get("exit", [])]
    return " ".join(bits)

def take(B, need):
    """take minutes from practice blocks (check down to 4, task down to 8); False if there is not enough"""
    pool = lambda: [x for x in B if x["k"] in ("check", "task") and x["m"] > (4 if x["k"] == "check" else 8)]
    if sum(x["m"] - (4 if x["k"] == "check" else 8) for x in pool()) < need: return False
    for _ in range(need): max(pool(), key=lambda x: x["m"])["m"] -= 1
    return True

def add(ch, n):
    L_all = ch["lessons"]; texts = [lesson_text(L) for L in L_all]; tw = [words(t) for t in texts]
    low = [t.lower() for t in texts]
    # key words: each term goes to the lesson that uses it most (a whole-phrase match counts most)
    defs = [d for d in data("defs") if d["c"] == n]
    pick = {i: [] for i in range(len(L_all))}; spare_words = []
    scored = []
    for d in defs:
        core = re.sub(r"\s*\(.*?\)", "", d["t"]).strip().lower()
        sc = [(low[i].count(core) * 3 + len(words(core) & tw[i]), i) for i in range(len(L_all))]
        best = max(sc); scored.append((best[0], best[1], d))
    for s_, i, d in sorted(scored, key=lambda x: -x[0]):
        (pick[i] if s_ > 0 and len(pick[i]) < 4 else spare_words).append(d)
    # quiz questions: best match by shared words, two per lesson
    qs = [q for q in data("quiz") if q["c"] == n]; qpick = {i: [] for i in range(len(L_all))}; used = set()
    pairs = sorted(((len(words(q["q"] + " " + q["e"] + " " + q["o"][q["a"]]) & tw[i]), i, k) for k, q in enumerate(qs) for i in range(len(L_all))), reverse=True)
    for s_, i, k in pairs:
        if k in used or len(qpick[i]) >= 2: continue
        qpick[i].append(k); used.add(k)
    review = {"words": [], "mcq": [], "mistakes": []}
    for i, L in enumerate(L_all):
        B = L["blocks"]; cs = [j for j, x in enumerate(B) if x["k"] == "check"]; pos = cs[-1] if cs else len(B)
        new = []
        if pick[i]:
            b = dict(k="words", t="Key words", m=3, items=[(d["t"], d["d"], d["p"]) for d in sorted(pick[i], key=lambda d: d["t"].lower())],
                     plan="Key words: read each definition, then its simple English version. Students cover the definitions and test each other.")
            if take(B, 3): new.append(b)
            else: review["words"] += pick[i]
        if L.get("misconceptions"):
            b = dict(k="mistakes", t="Common mistakes", m=2, pts=list(L["misconceptions"]),
                     plan="Common mistakes: ask students why each one is wrong before you explain.")
            if take(B, 2): new.append(b)
            else: review["mistakes"] += L["misconceptions"]
        for k in qpick[i]:
            q = qs[k]; b = dict(k="mcq", t="Quick quiz", m=2, q=q["q"], o=q["o"], a=q["a"], e=q["e"],
                                plan="Quick quiz: students pick A, B, C or D (show of fingers or mini-whiteboards), then click to reveal the answer.")
            if take(B, 2): new.append(b)
            else: review["mcq"].append(q)
        B[pos:pos] = new
        tot = sum(x["m"] for x in B) + L.get("starter_min", 5) + 2 + L.get("exit_min", 5)
        if tot != 60: raise SystemExit("ch%d lesson %d: %d minutes after extras" % (n, i + 1, tot))
    review["words"] += spare_words
    review["mcq"] += [q for k, q in enumerate(qs) if k not in used]
    formulas = []
    for L in L_all:
        for b in L["blocks"]:
            if b["k"] == "formula" and b["f"] not in [f for f, _ in formulas]: formulas.append((b["f"], b["t"]))
    cases = [c for c in data("cases") if c["c"][0] == n][:2] or [c for c in data("cases") if n in c.get("also", [])][:1]
    ch["review"] = dict(words=sorted(review["words"], key=lambda d: d["t"].lower()), mcq=review["mcq"], mistakes=review["mistakes"], formulas=formulas, cases=cases)
    return sum(1 for L in L_all for b in L["blocks"] if b["k"] in ("words", "mistakes", "mcq"))
