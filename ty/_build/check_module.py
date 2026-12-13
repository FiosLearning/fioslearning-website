import sys, os, re, json, importlib, subprocess, glob
sys.path.insert(0, "/home/claude/tybuild")
M = importlib.import_module(sys.argv[1]); OUT = "/home/claude/fioslearning-website/ty/%s/" % M.FOLDER
probs = []
for L in M.LESSONS:
    n = L["n"]; tot = sum(m for m, _, _ in L["plan"])
    if tot != 60: probs.append("L%d plan totals %d" % (n, tot))
    for k, c in [("intentions", 3), ("success", 3), ("keywords", 6)]:
        if len(L[k]) != c: probs.append("L%d %s=%d" % (n, k, len(L[k])))
    for sec in L["ws"]:
        for q, nl, a in sec.get("qs", []):
            if not a.strip(): probs.append("L%d ws no answer" % n)
    for q, nl, a in L["act"].get("qs", []):
        if not a.strip(): probs.append("L%d act no answer" % n)
    if not L["slides"][-1]["t"].lower().startswith("exit"): probs.append("L%d last slide %s" % (n, L["slides"][-1]["t"]))
    if not any(s["t"].lower().startswith(tuple(M.THEME["words"]["case_prefixes"])) for s in L["slides"]): probs.append("L%d no league/update slide" % n)
    if not any(s["t"].lower().startswith(tuple(M.THEME["words"]["lab_prefixes"])) for s in L["slides"]): probs.append("L%d no lab slide" % n)
    for d in L["slides"]:
        if d.get("img") and not os.path.exists("img/%s.png" % d["img"]): probs.append("L%d missing img %s" % (n, d["img"]))
    for item, _, _ in M.PRINT[n]:
        for f in re.findall(r"([a-z0-9-]+\.pdf)", item):
            if not os.path.exists(OUT + f): probs.append("L%d print refers to missing %s" % (n, f))
    for k in ["slides.pptx", "lesson-plan.pdf", "worksheet.pdf", "activity.pdf"]:
        if not os.path.exists(OUT + "L%02d-%s" % (n, k)): probs.append("missing L%02d-%s" % (n, k))
    if n not in M.FACTS: probs.append("L%d no fact" % n)
    if not os.path.exists("art/%sL%02d.png" % (M.THEME["words"]["prefix"], n)): probs.append("L%d no title art" % n)
if len(M.SUPPORT) != 10: probs.append("support pages %d" % len(M.SUPPORT))
for e in M.EXTRAS:
    if not os.path.exists(OUT + e[0]): probs.append("extra missing " + e[0])
# orphan headings and stale text
for f in sorted(glob.glob(OUT + "*.pdf")):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout).group(1))
    for pg in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-layout", "-f", str(pg), "-l", str(pg), f, "-"], capture_output=True, text=True).stdout
        lines = [l.strip() for l in t.split("\n") if l.strip() and "FIOS Learning · TY Science" not in l]
        if lines and len(lines[-1]) < 40 and lines[-1] in ("Results", "Questions", "Graph", "Method", "Key words", "You will need") : probs.append("orphan heading %s p%d: %s" % (os.path.basename(f), pg, lines[-1]))
        if re.search(r"Module 2: CSI|Ballyfios|Case File", t) and M.FOLDER != "csi": probs.append("stale CSI text in %s p%d" % (os.path.basename(f), pg))
    fo = subprocess.run(["pdffonts", f], capture_output=True, text=True).stdout
    for line in fo.split("\n")[2:]:
        if line and "Helvetica" not in line and " no " in line.split("TrueType")[-1][:20]: probs.append("unembedded font " + os.path.basename(f))
from pptx import Presentation
tot = 0
for f in sorted(glob.glob(OUT + "*.pptx")):
    p = Presentation(f); tot += len(p.slides)
    txt = " ".join(sh.text_frame.text for sl in p.slides for sh in sl.shapes if sh.has_text_frame)
    if re.search(r"CSI|BALLYFIOS|CASE 02|EPISODE", txt) and M.FOLDER != "csi": probs.append("stale CSI text in " + os.path.basename(f))
    if any(not sl.notes_slide.notes_text_frame.text.strip() for sl in p.slides): probs.append("slide without notes in " + os.path.basename(f))
print("slides:", tot, "| PDFs:", len(glob.glob(OUT + "*.pdf")))
print("PROBLEMS:", probs or "none")
