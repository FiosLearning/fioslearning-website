"""Generic TY module builder. A module file supplies lessons and module-level content; this renders
worksheets, activity sheets, lesson plans, slides, and the teacher pack, in the same format as CSI."""
import os, sys, json, importlib
sys.path.insert(0, "/home/claude/tybuild")
from render_pdf import *
from reportlab.pdfgen import canvas as rcanvas

SITE = "/home/claude/fioslearning-website/ty/"

def fname(L, kind): return "L%02d-%s" % (L["n"], kind)
def esc2(t): return esc(t)

class B:
    """Turn simple block tuples into flowables."""
    @staticmethod
    def render(blocks, w):
        out = []
        for b in blocks:
            k = b[0]
            if k == "p": out.append(P(b[1], "body"))
            elif k == "small": out.append(P(b[1], "small"))
            elif k == "h": out.append(P(esc(b[1]), "h2"))
            elif k == "h3": out.append(P(esc(b[1]), "h3"))
            elif k == "img": out.append(img(b[1], w * (b[2] if len(b) > 2 else 1.0)))
            elif k == "table":
                cols, rows = b[1], b[2]; fr = b[3] if len(b) > 3 and b[3] else [1 / len(cols)] * len(cols)
                minh = b[4] * mm if len(b) > 4 and b[4] else None
                out.append(tbl(cols, rows, widths=[w * f for f in fr], minh=minh, zebra=minh is None))
            elif k == "callout": out.append(callout(b[1], b[2], bg=SOFT, border=LINE))
            elif k == "warn": out.append(callout(b[1], b[2], bg=colors.HexColor("#fdecea"), border=RED))
            elif k == "lines": out.append(Lines(b[1]))
            elif k == "box": out.append(Box(b[1], b[2] * mm))
            elif k == "grid": out.append(Grid(b[1] * mm))
            elif k == "axes": out.append(AxesGraph(*b[1:]))
            elif k == "bullets": out += bullets(b[1])
            elif k == "space": out.append(Spacer(1, b[1]))
            elif k == "pagebreak": out.append(PageBreak())
            elif k == "steps":
                rows = [[P("<font size=17><b>%d</b></font>" % (i + 1), "cell"), P("<b>%s</b><br/>%s" % (esc(a), esc(bb)), "cell"), P("<i>%s</i>" % esc(c), "cell")] for i, (a, bb, c) in enumerate(b[1])]
                t = Table(rows, colWidths=[w * .08, w * .55, w * .37]); t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.8, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (0, -1), AMBER), ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
                out.append(t)
            elif k == "cutcards":
                cols = b[2] if len(b) > 2 else 3; items = b[1]; rows = []
                for i in range(0, len(items), cols):
                    rows.append([P(x, "cell") for x in items[i:i + cols]] + [""] * (cols - len(items[i:i + cols])))
                t = Table(rows, colWidths=[w / cols] * cols, rowHeights=[(b[3] if len(b) > 3 else 24) * mm] * len(rows))
                t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 1, MUTED), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
                out.append(t)
            elif k == "keep": out.append(KeepTogether(B.render(b[1], w)))
            else: raise ValueError(k)
        return out

class Builder:
    def __init__(self, modname):
        self.M = importlib.import_module(modname); M = self.M
        self.OUT = SITE + M.FOLDER + "/"; os.makedirs(self.OUT, exist_ok=True)
        self.foot = "FIOS Learning · TY Science · %s · Free to print and use in class" % M.MODNAME
        self.L = M.LESSONS

    def doc(self, file, kind, title, sub, story, hdr=None, land=False):
        make_doc(self.OUT + file, kind, title, sub, story, hdr or self.M.MODNAME, landscape_page=land, footer=self.foot)

    def hdr(self, L): return "%s · Lesson %d" % (self.M.MODNAME, L["n"])

    def act_time(self, L):
        prac = sum(m for m, p, _ in L["plan"] if p.startswith("Activity") or p in ("Prepare", "Showcase"))
        extra = [(m, p) for m, p, _ in L["plan"] if p in self.M.SHEET_PHASES]
        if extra:
            m, p = extra[0]; return "%d minutes (%d for the practical, %d for the %s)" % (prac + m, prac, m, p.lower())
        return "%d minutes" % prac

    # ---------- per lesson ----------
    def worksheet(self, L):
        def story(w):
            s = [name_line(), Spacer(1, 8), P("<b>Learning intentions</b>", "body")] + bullets(L["intentions"]) + [Spacer(1, 4)]
            n = 1
            for sec in L["ws"]:
                s.append(P(esc(sec["h"]), "h2"))
                if sec.get("type") == "keywords":
                    s.append(tbl(["Key word", "Meaning"], [[k, d] for k, d in L["keywords"]], widths=[w * .28, w * .72], zebra=True))
                else:
                    for i, (q, nl, a) in enumerate(sec["qs"]):
                        s.append(KeepTogether([P("<b>%d.</b>&nbsp;&nbsp;%s" % (n, esc(q)), "q"), Lines(nl)])); n += 1
            inner = [P("<b>Check yourself:</b> tick each one you can do.", "body")]
            for x in L["success"]:
                inner.append(Table([[Box("", 11), P(esc(x), "body")]], colWidths=[16, None], style=[("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 3)]))
            t = Table([[inner]], colWidths=["100%"]); t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SOFT), ("BOX", (0, 0), (-1, -1), 1, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
            return s + [Spacer(1, 10), t]
        self.doc(fname(L, "worksheet.pdf"), "Worksheet", "Lesson %d: %s" % (L["n"], L["title"]), L["hook"], story, self.hdr(L))

    def activity(self, L):
        A = L["act"]
        def story(w):
            s = [name_line(), Spacer(1, 6), callout("Aim", A["aim"], bg=SOFT, border=LINE), Spacer(1, 4),
                 P("<b>Time:</b> %s &nbsp;&nbsp; <b>Work in:</b> %s" % (esc(self.act_time(L)), esc(A["groups"])), "body"), P("You will need", "h2")] + bullets(L["equipment"])
            if L["safety"]: s += [Spacer(1, 6), callout("Stay safe", L["safety"], bg=colors.HexColor("#fdecea"), border=RED)]
            s += [P("Method", "h2")] + [P("<b>%d.</b>&nbsp;&nbsp;%s" % (i + 1, esc(m)), "q") for i, m in enumerate(A["method"])]
            s += B.render(A.get("blocks", []), w)
            for t in A.get("tables", []):
                nc = len(t["cols"]); fr = t.get("fr") or [1 / nc] * nc
                s += [CondPageBreak(50 * mm), P(esc(t.get("title", "Results")), "h2"), tbl(t["cols"], t["rows"], widths=[w * f for f in fr], minh=t.get("h", 10) * mm)]
            s += B.render(A.get("after", []), w)
            if A.get("qs"):
                s += [P("Questions", "h2")]
                for i, (q, nl, a) in enumerate(A["qs"]): s.append(KeepTogether([P("<b>%d.</b>&nbsp;&nbsp;%s" % (i + 1, esc(q)), "q"), Lines(nl)]))
            return s
        self.doc(fname(L, "activity.pdf"), "Activity", "Lesson %d: %s" % (L["n"], A["title"]), A["aim"], story, self.hdr(L))

    def lesson_plan(self, L):
        M = self.M
        def story(w):
            info = [["Lesson", "%d of 10 (one hour)" % L["n"]], ["Module", "%s: %s" % (M.MODNAME, M.STORY)], ["TY Student Dimension", L["dimension"]], ["Key competencies", ", ".join(L["competencies"])]]
            t = tbl(["At a glance", ""], info, widths=[w * .28, w * .72], zebra=True)
            s = [t] + [P("Learning intentions", "h2")] + bullets(L["intentions"]) + [P("Success criteria", "h2")] + bullets(L["success"])
            s += [P("Key words", "h2"), P(", ".join(esc(k) for k, _ in L["keywords"]))]
            s += [P("Print before the lesson", "h2"), tbl(["What to print", "Copies (class of 24)", "Notes"], [list(r) for r in M.PRINT[L["n"]]], widths=[w * .45, w * .17, w * .38], zebra=True, head=colors.HexColor("#8a5a00"))]
            s += [P("Equipment", "h2")] + bullets(L["equipment"]) + [P("Before the lesson", "h2")] + bullets(L["prep"])
            s += [Spacer(1, 6), callout("Safety and wellbeing", L["safety"] + ["Check against your school's safety statement and risk assessment."], bg=colors.HexColor("#fdecea"), border=RED)]
            t0 = 0; rows = []
            for mins, ph, what in L["plan"]: rows.append(["%d to %d min" % (t0, t0 + mins), ph, what]); t0 += mins
            s += [P("Lesson outline (%d minutes)" % t0, "h2"), tbl(["Time", "Phase", "What happens"], rows, widths=[w * .15, w * .17, w * .68], zebra=True)]
            s += [P("Differentiation", "h2"), P("<b>Support:</b> " + esc(L["support"]) + " <i>(Support pack, page %d)</i>" % L["n"]), Spacer(1, 3), P("<b>Stretch:</b> " + esc(L["stretch"]))]
            s += [P("Assessment", "h2"), P("<b>During the lesson:</b> questioning, and checking the Activity sheet against the success criteria."),
                  P("<b>Exit ticket:</b> " + esc(" / ".join(L["slides"][-1]["b"]))), P("<b>Homework or portfolio:</b> " + esc(L["homework"]))]
            s += [P("Resources for this lesson", "h2")] + bullets([fname(L, "slides.pptx") + " (PowerPoint, with teacher notes on every slide)", fname(L, "worksheet.pdf"), fname(L, "activity.pdf"),
                                                                  M.BOOKLET["title"] + " (students keep it all module)", "Support pack, page %d" % L["n"], "Answer key (teacher)", "Printing checklist (all lessons)"])
            return s
        self.doc(fname(L, "lesson-plan.pdf"), "Lesson plan", "Lesson %d: %s" % (L["n"], L["title"]), L["hook"], story, self.hdr(L))

    # ---------- module level ----------
    def answer_key(self):
        M = self.M
        def story(w):
            s = [callout("For teachers", "Model answers for every worksheet and activity question. Accept any answer that shows the same understanding. Where results come from students' own data, the answer describes what to expect.", bg=SOFT, border=LINE)]
            s += B.render(M.KEY_INTRO, w)
            for L in self.L:
                s += [CondPageBreak(60 * mm), P("Lesson %d: %s" % (L["n"], esc(L["title"])), "h2")]
                n = 1
                for sec in L["ws"]:
                    for q, _, a in sec.get("qs", []): s.append(P("<b>W%d.</b> %s<br/><font color='#2e7d32'>%s</font>" % (n, esc(q), esc(a)), "q")); n += 1
                for i, (q, _, a) in enumerate(L["act"].get("qs", [])): s.append(P("<b>A%d.</b> %s<br/><font color='#2e7d32'>%s</font>" % (i + 1, esc(q), esc(a)), "q"))
            return s
        self.doc("answer-key.pdf", "Answer key", "Answer key", M.MODNAME + " · model answers for every sheet", story)

    def booklet(self):
        M = self.M; b = M.BOOKLET
        self.doc(b["file"], b["kind"], b["title"], b["sub"], lambda w: [name_line(), Spacer(1, 6)] + B.render(b["blocks"], w))

    def printables(self):
        for p in self.M.PRINTABLES:
            self.doc(p["file"], p["kind"], p["title"], p["sub"], lambda w, p=p: B.render(p["blocks"], w), land=p.get("land", False))

    def support_pack(self):
        def story(w):
            s = [callout("How to use this pack", "One page per lesson, numbered to match the lessons. Each page supports students who need more structure, as described in the lesson plan's Differentiation section. Print only the copies you need.", bg=SOFT, border=LINE), Spacer(1, 4)]
            for i, pg in enumerate(self.M.SUPPORT):
                if i: s.append(PageBreak())
                s += [P("Lesson %d: %s" % (i + 1, esc(pg[0])), "h2")] + B.render(pg[1], w)
            return s
        self.doc("support-pack.pdf", "Support pack", "Support pack", "Differentiation sheets for each lesson, referred to in the lesson plans", story)

    def teacher_guide(self):
        M = self.M; G = M.GUIDE
        mod = [m for m in json.load(open(SITE + "modules.json"))["modules"] if m["id"] == M.ID][0]
        def story(w):
            s = [P("About this module", "h2"), P(esc(mod["blurb"]) + " " + G["about"]), Spacer(1, 4), callout("Big idea", mod["big_idea"], bg=SOFT, border=LINE),
                 P("Why it works for TY students", "h2")] + bullets(G["engage"]) + [
                 P("How it fits the TY Programme Statement", "h2"),
                 P("The NCCA's TY Programme Statement (introduced in all schools from September 2025) asks schools to design TY modules around four Student Dimensions, and says TY should not be used to start Leaving Certificate courses early. This module is a standalone TY experience."),
                 tbl(["Student Dimension", "Where it appears in this module"], G["dims"], widths=[w * .3, w * .7], zebra=True),
                 P("The key competencies of senior cycle used most often are named in each lesson plan.", "small"),
                 CondPageBreak(110 * mm), P("Scheme of work", "h2"),
                 tbl(["Lesson", "Title", "Main activity", "Running game"], [[str(L["n"]), L["title"], L["act"]["title"], g] for L, g in zip(self.L, G["scheme"])], widths=[w * .09, w * .25, w * .28, w * .38], zebra=True),
                 P("Running the module", "h2")] + bullets(G["running"]) + [P("Assessment", "h2")] + bullets(G["assessment"]) + [
                 P("Resources", "h2"), tbl(["File", "Use"], [["L01 to L10 slides (.pptx)", "Editable PowerPoint for each lesson, with teacher notes on every slide"], ["L01 to L10 lesson plans", "Timed one-hour plans with print lists"],
                    ["L01 to L10 worksheets", "Key words and questions"], ["L01 to L10 activity sheets", "Practical instructions and results tables"]] + [[e[1], e[2]] for e in M.EXTRAS if e[0] != "teacher-guide.pdf"], widths=[w * .36, w * .64], zebra=True),
                 Spacer(1, 8), callout("Please check", G["check"] + ["Safety notes are general guidance: check every practical against your school's safety statement and risk assessments."], bg=SOFT, border=LINE)]
            return s
        self.doc("teacher-guide.pdf", "Teacher guide", "%s: teacher guide" % M.MODNAME, M.STORY + " · ten one-hour lessons", story)

    def equipment(self):
        M = self.M
        def story(w):
            s = [P("For a class of 24 working in six teams of four (or twelve pairs). Most items are cheap or already in a school science room or PE store.", "body"),
                 P("Shopping list for the module", "h2"), tbl(["Item", "Quantity"], M.SHOP, widths=[w * .72, w * .28], zebra=True), PageBreak(), P("Lesson by lesson", "h2")]
            for L in self.L:
                s += [KeepTogether([P("Lesson %d: %s" % (L["n"], esc(L["title"])), "h3")] + bullets(L["equipment"]) + [P("<b>Before the lesson:</b> " + esc(" ".join(L["prep"])), "small"), Spacer(1, 6)])]
            return s
        self.doc("equipment-and-preparation.pdf", "Equipment and preparation", "Equipment and preparation", M.MODNAME, story)

    def safety(self):
        M = self.M
        def story(w):
            rows = [[str(L["n"]), L["title"], " ".join(L["safety"])] for L in self.L]
            return [callout("Important", "These notes are general guidance for a typical school. Before each lesson, check it against your school's safety statement, risk assessment procedures and wellbeing policies.", bg=colors.HexColor("#fdecea"), border=RED),
                    P("Lesson by lesson", "h2"), tbl(["Lesson", "Title", "Hazards, wellbeing and control measures"], rows, widths=[w * .09, w * .21, w * .7], zebra=True),
                    P("General points", "h2")] + bullets(M.SAFETY_GENERAL)
        self.doc("safety-notes.pdf", "Safety notes", "Safety and wellbeing notes", M.MODNAME, story)

    def rubric(self):
        M = self.M
        def story(w):
            return [P(M.RUBRIC_INTRO, "body"), Spacer(1, 6), tbl(["Criterion", "Getting there (1)", "Good (2)", "Very good (3)", "Excellent (4)"], M.RUBRIC, widths=[w * .18] + [w * .205] * 4, zebra=True),
                    Spacer(1, 6), P("Team or student: ________________________ &nbsp;&nbsp; Total: ______ / %d &nbsp;&nbsp; Comment:" % (4 * len(M.RUBRIC)), "body"), Lines(2)]
        self.doc("rubric.pdf", "Rubric and feedback", "Lesson 10 rubric", M.MODNAME, story, land=True)

    def reflection(self):
        M = self.M
        def story(w):
            s = [name_line(), Spacer(1, 6), P("Add this sheet to your TY portfolio. Answer honestly: there are no wrong answers.", "body")]
            for h, items in M.REFLECT:
                s.append(P(h, "h2"))
                for q in items: s.append(KeepTogether([P(esc(q), "body"), Lines(3)]))
            s += [P("Rate yourself", "h2"), tbl(["", "Not yet", "Sometimes", "Usually", "Always"], [[x, "", "", "", ""] for x in M.RATE], widths=[w * .4] + [w * .15] * 4)]
            return s
        self.doc("portfolio-reflection.pdf", "Portfolio reflection", "Portfolio reflection", M.MODNAME, story)

    def certificate(self):
        M = self.M; W, H = landscape(A4); c = rcanvas.Canvas(self.OUT + "certificate.pdf", pagesize=(W, H)); c.setTitle("Certificate: " + M.CERT["title"])
        c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setStrokeColor(GREEN); c.setLineWidth(10); c.rect(14 * mm, 14 * mm, W - 28 * mm, H - 28 * mm)
        c.setStrokeColor(GOLD); c.setLineWidth(2); c.rect(20 * mm, 20 * mm, W - 40 * mm, H - 40 * mm)
        c.setFillColor(GREEN); c.setFont("SS-Bold", 14); c.drawCentredString(W / 2, H - 42 * mm, "FIOS LEARNING · TY SCIENCE")
        c.setFont("SS-Black", 40); c.drawCentredString(W / 2, H - 64 * mm, M.CERT["title"])
        c.setFillColor(INK); c.setFont("SS", 15); c.drawCentredString(W / 2, H - 80 * mm, "This certifies that")
        c.setStrokeColor(MUTED); c.setLineWidth(1); c.line(W / 2 - 80 * mm, H - 100 * mm, W / 2 + 80 * mm, H - 100 * mm)
        for i, ln in enumerate(M.CERT["lines"]): c.drawCentredString(W / 2, H - (114 + 8 * i) * mm, ln)
        for x, lab in [(W / 2 - 70 * mm, "Teacher"), (W / 2 + 70 * mm, "Date")]:
            c.line(x - 40 * mm, 48 * mm, x + 40 * mm, 48 * mm); c.setFont("SS-Semi", 12); c.drawCentredString(x, 41 * mm, lab)
        c.setFillColor(GOLD); c.circle(W - 52 * mm, 62 * mm, 15 * mm, stroke=0, fill=1); c.setFillColor(GREEN); c.setFont("SS-Black", 11)
        for i, ln in enumerate(M.CERT["badge"]): c.drawCentredString(W - 52 * mm, (64 - 6 * i) * mm, ln)
        c.showPage(); c.save()

    def printing_checklist(self):
        M = self.M
        def story(w):
            s = [P("Everything to print for the module, lesson by lesson. Copies are for a class of 24 working in six teams of four.", "body"), Spacer(1, 4), callout("Print once at the start", M.PRINT_ONCE, bg=SOFT, border=LINE)]
            for L in self.L:
                s += [KeepTogether([P("Lesson %d: %s" % (L["n"], esc(L["title"])), "h2"), tbl(["☐", "What to print", "Copies", "Notes"], [["", a, b, c] for a, b, c in M.PRINT[L["n"]]], widths=[w * .05, w * .43, w * .14, w * .38], zebra=True, head=colors.HexColor("#8a5a00"))])]
            s += [P("Not printed: teacher resources", "h2")] + bullets(["Lesson plans, slides (.pptx), teacher guide, answer key, equipment list and safety notes are for the teacher; print them only if you prefer paper."])
            return s
        self.doc("printing-checklist.pdf", "Printing checklist", "Printing checklist", M.MODNAME + " · what to print for each lesson", story)

    def export(self):
        M = self.M
        out = {"lessons": [], "extras": M.EXTRAS, "booklet": M.BOOKLET["file"], "booklet_title": M.BOOKLET["title"]}
        for L in self.L:
            out["lessons"].append({"n": L["n"], "title": L["title"], "hook": L["hook"], "intentions": L["intentions"], "success": L["success"], "keywords": L["keywords"],
                                   "equipment": L["equipment"], "safety": L["safety"], "activity": L["act"]["title"], "aim": L["act"]["aim"], "dimension": L["dimension"],
                                   "print": [list(r) for r in M.PRINT[L["n"]]], "files": {k: fname(L, v) for k, v in [("slides", "slides.pptx"), ("plan", "lesson-plan.pdf"), ("worksheet", "worksheet.pdf"), ("activity", "activity.pdf")]}})
        for e in M.EXTRAS: assert os.path.exists(self.OUT + e[0]), e
        json.dump(out, open(self.OUT + "lessons.json", "w"), ensure_ascii=False, separators=(",", ":"))

    def build_all(self):
        from build_pptx3 import slides
        for i, L in enumerate(self.L):
            self.worksheet(L); self.activity(L); self.lesson_plan(L)
            slides(L, self.OUT + fname(L, "slides.pptx"), self.M, self.L[i + 1] if i < 9 else None)
        self.answer_key(); self.booklet(); self.printables(); self.support_pack(); self.teacher_guide(); self.equipment(); self.safety()
        self.rubric(); self.reflection(); self.certificate(); self.printing_checklist(); self.export()
        print(self.M.FOLDER, len(os.listdir(self.OUT)), "files")

if __name__ == "__main__":
    Builder(sys.argv[1]).build_all()
