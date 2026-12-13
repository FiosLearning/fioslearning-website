import os, sys, json, shutil
sys.path.insert(0, "/home/claude/tybuild")
from render_pdf import *
from m1_a import L1, L2, L3, L4, L5
from m1_b import L6, L7, L8, L9, L10
LESSONS = [L1, L2, L3, L4, L5, L6, L7, L8, L9, L10]
from m1_print import PRINT, SUPPORT_REF
OUT = "/home/claude/fioslearning-website/ty/csi/"
os.makedirs(OUT, exist_ok=True)
MODNAME = "Module 2: CSI Forensic Science"
CASE = "The Case of the Vanishing Trophy"

SUSPECTS = [
 ("A", "Pat Doyle", "School caretaker, 52", "164 cm", "Grey polyester fleece", "Has keys to every door. Complained to the principal about weeks of overtime because of the Science Fair.", "'I locked up at nine and went home.'"),
 ("B", "Rory Nolan", "Captain of Glenmoy College's science team, 16", "166 cm", "Blue cotton hoodie", "Glenmoy has lost the Gold Cup to Ballyfios three years running. He was heard saying 'that cup should be ours'.", "'I left on our minibus with the rest of my team.'"),
 ("C", "Dr Seán Fahy", "Visiting judge, retired science teacher from Glenmoy College, 58", "183 cm", "Navy wool scarf, dark coat", "Was given visitor badge 07 for the Fair. No known motive.", "'I left the school at around half past eight and went straight home.'"),
 ("D", "Niamh Walsh", "Canteen manager, 41", "158 cm", "White cotton apron, dusted with flour", "Argued with the principal about the Fair taking over her canteen.", "'I finished the sandwiches and left about twenty past nine.'"),
]
EVIDENCE = [
 ("1", "Fingerprint on cabinet handle", "Fingerprints (L2)", "Whorl", "Rules out A (loop) and B (arch)"),
 ("2", "Note in black marker", "Chromatography (L3)", "Matches pen C", "Points to C"),
 ("3", "Blue fibres on broken glass", "Microscope (L4)", "Navy wool", "Matches C's scarf; rules out B's cotton hoodie"),
 ("4", "Blood drops", "Spatter (L5) and DNA (L6)", "Trail to fire exit; DNA matches C", "Points strongly to C"),
 ("5", "Shoe print 28 cm", "Foot length and height (L7)", "Thief about 175 to 185 cm", "Only C (183 cm) fits"),
 ("6", "White powder", "Chemical tests (L8)", "Baking soda from the volcano display", "Does not link D (her powder is flour)"),
 ("—", "Door log and CCTV", "Digital evidence (L9)", "Badge 07 in at 21:38, out at 21:52", "Contradicts C's statement"),
]
EPILOGUE = ("On Monday, Gardaí searched Dr Fahy's silver car and found the Gold Cup in the boot, wrapped in a navy wool scarf. "
            "He admitted taking it. Glenmoy College, where he had taught for thirty years, had lost to Ballyfios three years in a row, "
            "and he hoped that without the trophy the Fair would be cancelled. The Gold Cup was back in time for the prize-giving, "
            "and Ballyfios's TY class were invited to present their evidence at the opening ceremony.")

def hdr(L): return "%s · Lesson %d" % (MODNAME, L["n"])
def fname(L, kind): return "L%02d-%s" % (L["n"], kind)

def kw_table(L, w):
    return tbl(["Key word", "Meaning"], [[k, d] for k, d in L["keywords"]], widths=[w*0.28, w*0.72], zebra=True)

def qblock(qs, start=1):
    out = []
    for i, (q, n, a) in enumerate(qs):
        out.append(KeepTogether([P("<b>%d.</b>&nbsp;&nbsp;%s" % (start + i, esc(q)), "q"), Lines(n)]))
    return out

def checkbox_panel(items):
    inner=[P("<b>Check yourself:</b> tick each one you can do.", "body")]
    for x in items:
        inner.append(Table([[Box("",11), P(esc(x),"body")]], colWidths=[16, None], style=[("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),0),("TOPPADDING",(0,0),(-1,-1),3)]))
    t=Table([[inner]], colWidths=["100%"])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),SOFT),("BOX",(0,0),(-1,-1),1,LINE),("LEFTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
    return t

# ---------------- worksheet ----------------
def worksheet(L):
    def story(w):
        s = [name_line(), Spacer(1, 8), P("<b>Learning intentions</b>", "body")] + bullets(L["intentions"]) + [Spacer(1, 4)]
        n = 1
        for sec in L["ws"]:
            s.append(P(esc(sec["h"]), "h2"))
            if sec.get("type") == "keywords": s.append(kw_table(L, w))
            elif sec.get("evtable"):
                s.append(tbl(["Marker", "Evidence", "Test used", "Result", "Who it points to or rules out", "Strength (1 to 5)"],
                             [[e[0], e[1], "", "", "", ""] for e in EVIDENCE], widths=[w*.08, w*.2, w*.16, w*.18, w*.24, w*.14], minh=13*mm))
            else:
                s += qblock(sec["qs"], n); n += len(sec["qs"])
        s += [Spacer(1, 10), checkbox_panel(L["success"])]
        return s
    make_doc(OUT + fname(L, "worksheet.pdf"), "Worksheet", "Lesson %d: %s" % (L["n"], L["title"]), L["hook"], story, hdr(L))

def act_time(L):
    prac = sum(m for m, p, _ in L["plan"] if p.startswith("Activity") or p in ("Prepare", "Court"))
    extra = [(m, p) for m, p, _ in L["plan"] if p == "Case update" or p == "Careers"]
    if extra:
        m, p = extra[0]
        return "%d minutes (%d for the practical, %d for the %s)" % (prac + m, prac, m, "case questions" if p == "Case update" else "careers task")
    return "%d minutes" % prac

# ---------------- activity ----------------
def activity(L):
    A = L["act"]
    def story(w):
        s = [name_line(), Spacer(1, 6), callout("Aim", A["aim"], bg=SOFT, border=LINE), Spacer(1, 4),
             P("<b>Time:</b> %s &nbsp;&nbsp; <b>Work in:</b> %s" % (esc(act_time(L)), esc(A["groups"])), "body"),
             P("You will need", "h2")] + bullets(L["equipment"])
        if L["safety"] and L["safety"] != ["None beyond normal classroom rules."]:
            s += [Spacer(1, 6), callout("Stay safe", L["safety"], bg=colors.HexColor("#fdecea"), border=RED)]
        s += [P("Method", "h2")] + [P("<b>%d.</b>&nbsp;&nbsp;%s" % (i + 1, esc(m)), "q") for i, m in enumerate(A["method"])]
        if A.get("doc"):
            d = A["doc"]; s += [P(esc(d["title"]), "h2"), tbl(["Time", "Record"], d["rows"], widths=[w*.12, w*.88], zebra=True),
                                P("Statements given to Gardaí", "h2"), tbl(["Suspect", "Statement"], A["statements"], widths=[w*.25, w*.75], zebra=True),
                                P("Timeline: 20:30 to 22:30", "h2"), TimeLine(False)]
        for lab, n in A.get("boxes", []): s += [Spacer(1, 8), Box(lab, n*14*mm)]
        if A.get("circles"): s += [CondPageBreak(75*mm), KeepTogether([P("Drawings", "h2"), Circles(A["circles"])])]
        if A.get("table"):
            t = A["table"]; nc = len(t["cols"])
            s += [P("Results", "h2"), tbl(t["cols"], t["rows"], widths=[w/nc]*nc, minh=10*mm)]
        if A.get("table2"):
            t = A["table2"]; nc = len(t["cols"]); s += [Spacer(1, 8), tbl(t["cols"], t["rows"], widths=[w/nc]*nc, minh=10*mm)]
        if A.get("sample"):
            s += [P("Sample data (use this if you prefer not to measure)", "h2"),
                  tbl(["Person", "Foot length (cm)", "Height (cm)"], A["sample"], widths=[w/3]*3, zebra=True)]
        if A.get("graph"): s += [CondPageBreak(95*mm), P("Graph", "h2"), P(esc(A["graph"]), "small"), Spacer(1, 4), Grid(66*mm)]
        if A.get("career"):
            s += [P("Career profile", "h2"), tbl(["Question", "Your answer"], [[c, ""] for c in A["career"]], widths=[w*.32, w*.68], minh=15*mm),
                  P("Useful websites: careersportal.ie and qualifax.ie (search 'forensic').", "small")]
        if A.get("plan_frame"):
            s += [P("Case plan", "h2"), tbl(["Part of the case", "What we will say"], [[c, ""] for c in A["plan_frame"]], widths=[w*.32, w*.68], minh=17*mm),
                  P("Roles: lead speaker ________  evidence expert ________  question answerer ________  timekeeper ________", "small")]
        if A.get("feedback"):
            s += [PageBreak(), P("Peer feedback slips: cut out one for each team", "h2")]
            slip = [[P("<b>Team:</b> ____________________", "cell")], [P("One thing that was strong, and why:", "cell")], [Lines(2)],
                    [P("One thing to improve:", "cell")], [Lines(2)], [P("Overall (circle): &nbsp; Getting there &nbsp;·&nbsp; Good &nbsp;·&nbsp; Very good &nbsp;·&nbsp; Excellent", "cell")]]
            for _ in range(3):
                t = Table([[Table(slip, colWidths=[w/2 - 14]), Table(slip, colWidths=[w/2 - 14])]], colWidths=[w/2, w/2])
                t.setStyle(TableStyle([("BOX", (0, 0), (0, 0), 0.8, LINE), ("BOX", (1, 0), (1, 0), 0.8, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
                s += [t, Spacer(1, 8)]
        if A.get("qs"): s += [P("Questions", "h2")] + qblock(A["qs"])
        return s
    make_doc(OUT + fname(L, "activity.pdf"), "Activity", "Lesson %d: %s" % (L["n"], A["title"]), A["aim"], story, hdr(L))

# ---------------- lesson plan ----------------
def lesson_plan(L):
    def story(w):
        info = [["Lesson", "%d of 10 (one hour)" % L["n"]], ["Module", "%s: %s" % (MODNAME, CASE)],
                ["TY Student Dimension", L["dimension"]], ["Key competencies", ", ".join(L["competencies"])]]
        s = [tbl(["", ""], info, widths=[w*.28, w*.72], zebra=True)]
        s[0]._cellvalues[0] = [P("<b>At a glance</b>", "cellh"), P("", "cellh")]
        s += [P("Learning intentions", "h2")] + bullets(L["intentions"]) + [P("Success criteria", "h2")] + bullets(L["success"])
        s += [P("Key words", "h2"), P(", ".join(esc(k) for k, _ in L["keywords"]), "body")]
        s += [P("Print before the lesson", "h2"), tbl(["What to print", "Copies (class of 24)", "Notes"], [list(r) for r in PRINT[L["n"]]], widths=[w*.45, w*.17, w*.38], zebra=True, head=colors.HexColor("#8a5a00"))]
        s += [P("Equipment", "h2")] + bullets(L["equipment"]) + [P("Before the lesson", "h2")] + bullets(L["prep"])
        s += [Spacer(1, 6), callout("Safety", L["safety"] + ["Check against your school's safety statement and risk assessment."], bg=colors.HexColor("#fdecea"), border=RED)]
        t0 = 0; rows = []
        for mins, phase, what in L["plan"]:
            rows.append(["%d to %d min" % (t0, t0 + mins), phase, what]); t0 += mins
        s += [CondPageBreak(70*mm), P("Lesson outline (%d minutes)" % t0, "h2"), tbl(["Time", "Phase", "What happens"], rows, widths=[w*.15, w*.17, w*.68], zebra=True)]
        s += [P("Differentiation", "h2"), P("<b>Support:</b> " + esc(L["support"]) + " <i>(" + SUPPORT_REF[L["n"]] + ")</i>"), Spacer(1, 3), P("<b>Stretch:</b> " + esc(L["stretch"]))]
        exit_slide = L["slides"][-1]
        s += [P("Assessment", "h2"), P("<b>During the lesson:</b> questioning, and checking the Activity sheet against the success criteria."),
              P("<b>Exit ticket:</b> " + esc(" / ".join(exit_slide["b"]))),
              P("<b>Homework or portfolio:</b> " + esc(L["homework"]))]
        s += [P("Resources for this lesson", "h2")] + bullets([fname(L, "slides.pptx") + " (PowerPoint)", fname(L, "worksheet.pdf"), fname(L, "activity.pdf"),
                                                              "Case File (students keep it all module)", "Support pack, page %d" % L["n"], "Answer key (teacher)", "Printing checklist (all lessons)"])
        return s
    make_doc(OUT + fname(L, "lesson-plan.pdf"), "Lesson plan", "Lesson %d: %s" % (L["n"], L["title"]), L["hook"], story, hdr(L))

# ---------------- answer key ----------------
def answer_key():
    def story(w):
        s = [callout("For teachers", "Model answers for every worksheet and activity, and the solution to the case. Accept any answer that shows the same understanding.", bg=SOFT, border=LINE),
             P("The solution", "h2"), P("<b>The thief is suspect C, Dr Seán Fahy.</b> Suspects A, B and D are each ruled out by at least one piece of evidence."),
             tbl(["Marker", "Evidence", "Test", "Result", "Meaning"], [list(e) for e in EVIDENCE], widths=[w*.11, w*.19, w*.19, w*.24, w*.27], zebra=True),
             P("Epilogue (read aloud after the verdict in Lesson 10)", "h2"), P(esc(EPILOGUE))]
        for L in LESSONS:
            s += [PageBreak() if L["n"] in (1,) else CondPageBreak(60*mm), P("Lesson %d: %s" % (L["n"], esc(L["title"])), "h2")]
            n = 1
            for sec in L["ws"]:
                for q, _, a in sec.get("qs", []):
                    s.append(P("<b>W%d.</b> %s<br/><font color='#2e7d32'>%s</font>" % (n, esc(q), esc(a)), "q")); n += 1
            A = L["act"]
            if A.get("table_answers"):
                t = A["table"]; nc = len(t["cols"])
                s += [Spacer(1, 4), P("Activity table: expected results", "h3"), tbl(t["cols"], A["table_answers"], widths=[w/nc]*nc, zebra=True)]
            for i, (q, _, a) in enumerate(A.get("qs", [])):
                s.append(P("<b>A%d.</b> %s<br/><font color='#2e7d32'>%s</font>" % (i + 1, esc(q), esc(a)), "q"))
        return s
    make_doc(OUT + "answer-key.pdf", "Answer key", "Answer key and case solution", CASE + ". Teachers only: this gives away the ending.", story, MODNAME)

# ---------------- case file (students) ----------------
def case_file():
    def story(w):
        s = [name_line(), Spacer(1, 6), callout("Your mission",
             "Keep this Case File for the whole module. Each lesson you will test one piece of evidence and record the result in the evidence log at the back. In Lesson 10 you will present your case to the court.", bg=SOFT, border=LINE),
             P("What happened", "h2"),
             P("On the Friday night before the County Science Fair, the Gold Cup was stolen from the trophy cabinet in the hall of Ballyfios Community School. "
               "The caretaker locked the main building at 21:00. When he returned at 22:15 to check the hall, the glass of the cabinet had been smashed and the cup was gone. "
               "A note on the floor said: <i>'Better luck next year, Ballyfios.'</i> Gardaí think the theft happened between 21:30 and 22:15."),
             P("The scene", "h2"), img("scene_map", w*0.74), P("Evidence found", "h2"),
             tbl(["Marker", "Evidence"], [["1", "A fingerprint on the cabinet door handle"], ["2", "A note written in black marker"], ["3", "Blue fibres caught on the broken glass"],
                                          ["4", "Drops of blood leading away from the cabinet. The thief seems to have been cut by the glass."],
                                          ["5", "A shoe print, 28 cm long, in white powder"], ["6", "A sample of the white powder"]], widths=[w*.12, w*.88], zebra=True, fs="cell"),
             PageBreak(), P("The suspects", "h2")]
        for code, name, role, h, clothes, note, stmt in SUSPECTS:
            card = [[P("<font size=14><b>%s: %s</b></font>" % (code, esc(name)), "cell")], [P(esc(role), "cell")],
                    [P("<b>Height:</b> %s &nbsp;&nbsp; <b>Wearing:</b> %s" % (h, esc(clothes)), "cell")], [P(esc(note), "cell")], [P("<b>Statement:</b> <i>%s</i>" % esc(stmt), "cell")],
                    [P("<b>My notes:</b>", "cell")], [Lines(2)]]
            t = Table(card, colWidths=[w - 16]); t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 1, LINE), ("BACKGROUND", (0, 0), (-1, 0), SOFT), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
            s += [t, Spacer(1, 8)]
        s += [PageBreak(), P("Evidence cards", "h2"), P("Fingerprints (Lesson 2): right index finger of each suspect, and the print lifted from the cabinet handle.", "small"), img("fp_suspects", w), Spacer(1, 8),
              P("The blood trail (Lesson 5): drops on the floor between the cabinet and the fire exit.", "small"), img("trail", w*0.9), Spacer(1, 8),
              P("DNA profiles (Lesson 6): blood from the scene and a cheek swab from each suspect.", "small"), img("dna_profile", w*0.75),
              PageBreak(), P("Evidence log", "h2"), P("Fill in one row after each lesson.", "small"),
              tbl(["Lesson", "Evidence", "Test used", "Result", "Rules out", "Points to"], [[str(i), e, "", "", "", ""] for i, e in
                  [(2, "1 Fingerprint"), (3, "2 Note"), (4, "3 Fibres"), (5, "4 Blood trail"), (6, "4 Blood DNA"), (7, "5 Shoe print"), (8, "6 Powder"), (9, "Door log and CCTV")]],
                  widths=[w*.09, w*.17, w*.17, w*.21, w*.18, w*.18], minh=17*mm),
              Spacer(1, 10), P("My verdict", "h2"), P("I think the thief is ______________________ because:"), Lines(5),
              P("The strongest piece of evidence is ______________________ because:"), Lines(3)]
        return s
    make_doc(OUT + "case-file.pdf", "Case File", CASE, "Ballyfios Community School · Gold Cup theft · Investigation file", story, MODNAME)

# ---------------- teacher guide ----------------
def teacher_guide():
    M = [m for m in json.load(open("/home/claude/fioslearning-website/ty/modules.json"))["modules"] if m["id"] == "forensics"][0]
    def story(w):
        s = [P("About this module", "h2"),
             P(esc(M["blurb"]) + " Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Students keep a Case File for the whole module, so each practical adds a real piece of evidence to the investigation."),
             Spacer(1, 4), callout("Big idea", M["big_idea"], bg=SOFT, border=LINE),
             P("How it fits the TY Programme Statement", "h2"),
             P("The NCCA's TY Programme Statement (introduced in all schools from September 2025) asks schools to design TY modules around four Student Dimensions. "
               "It also says TY should not be used to start Leaving Certificate courses early. This module is a standalone TY experience: it uses science from several subjects, but it is not a Leaving Certificate course."),
             tbl(["Student Dimension", "Where it appears in this module"],
                 [["Being a Learner", "Ten practical investigations; an extended case; self-assessment against success criteria in every lesson; peer assessment in Lesson 10."],
                  ["Civic and Community Engagement", "Lesson 9: justice, the presumption of innocence, bias and wrongful convictions. Fair treatment of suspects throughout."],
                  ["Career Exploration", "Lesson 9: careers in Forensic Science Ireland, the Garda Technical Bureau, the Office of the State Pathologist and digital forensics, with a career profile task."],
                  ["Personal Growth", "Teamwork in every lesson; presenting to the court in Lesson 10; a portfolio reflection to finish."]], widths=[w*.3, w*.7], zebra=True),
             P("The key competencies of senior cycle used most often are thinking and solving problems, working with others, communicating, and literacies and numeracy. Each lesson plan names the ones it develops.", "small"),
             P("The case in brief (spoiler)", "h2"),
             P("The thief is <b>suspect C, Dr Seán Fahy</b>. The evidence is designed so that no single test names him: each lesson rules suspects in or out, and only the full set of evidence makes a convincing case. "
               "Suspects B and D look suspicious early on (blue clothing, white powder) and are cleared by the fibre and powder tests, which teaches students not to jump to conclusions."),
             tbl(["Marker", "Evidence", "Test", "Result", "Meaning"], [list(e) for e in EVIDENCE], widths=[w*.11, w*.19, w*.19, w*.24, w*.27], zebra=True),
             CondPageBreak(120*mm), P("Scheme of work", "h2"),
             tbl(["Lesson", "Title", "Main activity", "Case result"], [[str(L["n"]), L["title"], L["act"]["title"], e] for L, e in zip(LESSONS,
                 ["Meet the suspects; plan the investigation", "Scene print is a whorl: A and B ruled out", "Note written with pen C", "Fibres are navy wool: match C's scarf",
                  "Trail leads to the fire exit; drops fell from hand height", "Blood DNA matches C", "Thief about 175 to 185 cm: only C fits", "Powder is baking soda: D cleared",
                  "Badge 07 contradicts C's statement", "Teams present; verdict; epilogue"])], widths=[w*.09, w*.24, w*.27, w*.4], zebra=True),
             P("Running the case", "h2")] + bullets([
             "Print a Case File for every student in Lesson 1. Collect them at the end of each lesson if they are likely to go missing.",
             "Lesson 3 needs set-up: test four brands of black water-based marker, and write the 'note' strips with marker C.",
             "Lesson 4 needs thread samples labelled for the scene and each suspect; Lesson 8 needs unknown powders X (baking soda) and Y (flour).",
             "The DNA profiles, fingerprints and blood trail are printed in the Case File. Ask students not to look ahead; or print those pages separately and hand them out in the right lesson.",
             "Lesson 10 works well with a visiting 'judge': another teacher, the principal or a parent.",
             "Read the epilogue after the verdict. Students enjoy hearing that the evidence was right."]) + [
             P("Assessment", "h2")] + bullets([
             "Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.",
             "Summative: the Lesson 10 court presentation, assessed with the rubric (teacher) and feedback slips (peers).",
             "Portfolio: the reflection sheet and the completed Case File are both suitable for the TY portfolio."]) + [
             P("Resources", "h2"), tbl(["File", "Use"], [["L01 to L10 slides (.pptx)", "Editable PowerPoint for each lesson, with speaker notes"], ["L01 to L10 lesson plans", "Timed one-hour plans"],
                ["L01 to L10 worksheets", "Key words and questions"], ["L01 to L10 activity sheets", "Practical instructions and results tables"], ["Case File", "Student booklet for the whole module"],
                ["Equipment and preparation", "Lesson-by-lesson list and a shopping list for a class of 24"], ["Safety notes", "Hazards and control measures for each lesson"],
                ["Answer key", "Model answers and the case solution"], ["Rubric and feedback", "For the Lesson 10 court"], ["Portfolio reflection", "End-of-module reflection for the TY portfolio"],
                ["Certificate", "Forensic Investigator certificate"]], widths=[w*.36, w*.64], zebra=True),
             Spacer(1, 8), callout("Please check", ["Safety notes are general guidance: check every practical against your school's safety statement and risk assessments.",
                                                   "Figures such as fingerprint pattern percentages and the 15% foot-to-height rule are rough guides, and the lessons present them that way.",
                                                   "Ballyfios, Glenmoy College and every person in the case are fictional."], bg=SOFT, border=LINE)]
        return s
    make_doc(OUT + "teacher-guide.pdf", "Teacher guide", "%s: teacher guide" % MODNAME, CASE + " · ten one-hour lessons", story, MODNAME)

# ---------------- equipment ----------------
SHOP = [("Hand lenses", "12"), ("Soft pencils (2B or softer)", "24"), ("Clear sticky tape", "6 rolls"), ("White card or index cards", "1 pack"),
        ("Cocoa powder", "1 small tub"), ("Soft make-up brushes", "6"), ("Black water-based markers, four different brands", "6 of each brand"),
        ("Filter paper or coffee filters", "1 pack of 100"), ("Clear plastic cups or beakers", "40"), ("Microscopes (or one USB microscope)", "6 to 12"),
        ("Slides and cover slips", "30 of each"), ("Thread: navy wool, grey polyester, blue cotton, white cotton", "Small amount of each"), ("Tweezers", "12"),
        ("Golden syrup", "1 tin"), ("Red food colouring", "1 bottle"), ("Droppers or pipettes", "12"), ("Lining paper or newspaper", "1 roll"),
        ("Metre sticks", "6"), ("Protractors", "6"), ("Aprons", "24"), ("Strawberries", "2 punnets"), ("Zip-lock bags", "15"), ("Washing-up liquid", "1 bottle"),
        ("Table salt", "1 small bag"), ("Isopropyl alcohol 70% or higher (or ethanol)", "500 ml"), ("Test tubes or narrow clear cups", "12"), ("Wooden skewers", "12"),
        ("Tape measures", "6"), ("Rulers (30 cm)", "24"), ("Graph paper", "1 pack"), ("Calculators", "12"), ("Baking soda, cornflour, salt, sugar, plain flour", "1 small bag each"),
        ("Vinegar", "500 ml"), ("Dilute iodine solution", "100 ml"), ("Spotting tiles or egg cartons", "6"), ("Safety glasses", "24"), ("Disposable gloves", "1 box"),
        ("Highlighters (four colours)", "6 sets"), ("Paper towels", "2 rolls"), ("Wet wipes", "1 pack"),
        ("Smooth clean surfaces for latent prints (CD cases, glass or plastic tiles)", "6"), ("Paper clips", "1 box"),
        ("Clipboards or boards that can be propped at an angle", "6"), ("Dropper bottles (for vinegar, water, iodine)", "18"),
        ("Spatulas or lolly sticks", "12"), ("Small pots with lids (for powders)", "36"), ("Envelopes (for fibre samples)", "30"),
        ("Funnels (optional, for filtering)", "12"), ("Optional mock scene: tape, numbered cards (see labels-and-markers.pdf)", "1 set")]

def equipment():
    def story(w):
        s = [P("For a class of 24 working in six teams of four (or twelve pairs). Most items are cheap household goods; check what your science department already has.", "body"),
             P("Shopping list for the module", "h2"), tbl(["Item", "Quantity"], SHOP, widths=[w*.72, w*.28], zebra=True), PageBreak(), P("Lesson by lesson", "h2")]
        for L in LESSONS:
            s += [KeepTogether([P("Lesson %d: %s" % (L["n"], esc(L["title"])), "h3")] + bullets(L["equipment"]) + [P("<b>Before the lesson:</b> " + esc(" ".join(L["prep"])), "small"), Spacer(1, 6)])]
        return s
    make_doc(OUT + "equipment-and-preparation.pdf", "Equipment and preparation", "Equipment and preparation", MODNAME, story, MODNAME)

def safety():
    def story(w):
        rows = [[str(L["n"]), L["title"], " ".join(L["safety"])] for L in LESSONS]
        s = [callout("Important", "These notes are general guidance written for a typical school science room. Before each practical, check it against your school's safety statement and risk assessment procedures, and against the safety data sheet for any chemical you use.", bg=colors.HexColor("#fdecea"), border=RED),
             P("Lesson by lesson", "h2"), tbl(["Lesson", "Title", "Hazards and control measures"], rows, widths=[w*.09, w*.21, w*.7], zebra=True),
             P("General points", "h2")] + bullets([
             "Never let students taste anything used in a practical, including food items such as strawberries, sugar or syrup.",
             "Check for food allergies before Lessons 5, 6 and 8 (golden syrup, strawberries, flour and other powders).",
             "Isopropyl alcohol and ethanol are flammable: keep them away from any flame or heat source, and have the teacher dispense them.",
             "Iodine solution stains and is harmful if swallowed: gloves and safety glasses.",
             "Measuring height in Lesson 7 is optional for every student; sample data is provided.",
             "Students with asthma should not do the powder dusting in Lesson 2.",
             "Dispose of strawberry and food waste in general waste; small amounts of dilute solutions can go down the sink with plenty of water, unless school procedures say otherwise."])
        return s
    make_doc(OUT + "safety-notes.pdf", "Safety notes", "Safety notes", MODNAME, story, MODNAME)

def rubric():
    def story(w):
        crit = [["Use of evidence", "Uses one or two pieces", "Uses three or four pieces correctly", "Uses five or more pieces correctly", "Uses all the evidence and links pieces together (corroboration)"],
                ["Scientific explanation", "Names the tests", "Explains how one or two tests work", "Explains how most tests work, using key words", "Clear, accurate explanations of every test, using key words"],
                ["Strength of evidence", "Treats every piece as proof", "Says some evidence is stronger", "Explains class vs individual evidence", "Weighs every piece, including limits and possible challenges"],
                ["Communication", "Hard to follow", "Mostly clear; reads from notes", "Clear, well organised, good eye contact", "Confident, persuasive and within time"],
                ["Teamwork", "One person does most of it", "Most members take part", "Everyone has a clear role", "Roles shared well; team answers questions together"]]
        s = [P("Lesson 10 court presentations. Use this for teacher assessment; students use the peer feedback slips on the Lesson 10 activity sheet.", "body"), Spacer(1, 6),
             tbl(["Criterion", "Getting there (1)", "Good (2)", "Very good (3)", "Excellent (4)"], crit, widths=[w*.18] + [w*.205]*4, zebra=True),
             Spacer(1, 6), P("Team: ________________________ &nbsp;&nbsp; Total: ______ / 20 &nbsp;&nbsp; Comment:", "body"), Lines(2),
             P("Success criteria to share with students", "h2")] + bullets(L10["success"])
        return s
    make_doc(OUT + "rubric-and-feedback.pdf", "Rubric and feedback", "Court presentation rubric", MODNAME, story, MODNAME, landscape_page=True)

def reflection():
    def story(w):
        qs = [("Being a Learner", ["Which investigation did you enjoy most, and why?", "What is one scientific skill you got better at during this module?", "What did you find difficult, and what did you do about it?"]),
              ("Personal Growth", ["How did you feel presenting to the court? What would you do differently next time?", "Describe one way you helped your team."]),
              ("Civic and Community Engagement", ["Why is it important that evidence is tested fairly before someone is found guilty?"]),
              ("Career Exploration", ["Would you consider a career in forensic science or a related area? Why or why not?"]),
              ("Looking ahead", ["Set one goal for your next TY module."])]
        s = [name_line(), Spacer(1, 6), P("Add this sheet to your TY portfolio. Answer honestly: there are no wrong answers.", "body")]
        for h, items in qs:
            s.append(P(h, "h2"))
            for q in items: s += [KeepTogether([P(esc(q), "body"), Lines(3)])]
        s += [P("Rate yourself", "h2"), tbl(["", "Not yet", "Sometimes", "Usually", "Always"], [[x, "", "", "", ""] for x in ["I worked well with my team", "I kept an open mind about the suspects", "I explained science clearly", "I recorded results carefully"]], widths=[w*.4] + [w*.15]*4)]
        return s
    make_doc(OUT + "portfolio-reflection.pdf", "Portfolio reflection", "Portfolio reflection", MODNAME + ": " + CASE, story, MODNAME)

def certificate():
    from reportlab.pdfgen import canvas
    W, H = landscape(A4); c = canvas.Canvas(OUT + "certificate.pdf", pagesize=(W, H)); c.setTitle("Certificate: Forensic Investigator")
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(GREEN); c.setLineWidth(10); c.rect(14*mm, 14*mm, W - 28*mm, H - 28*mm)
    c.setStrokeColor(GOLD); c.setLineWidth(2); c.rect(20*mm, 20*mm, W - 40*mm, H - 40*mm)
    c.setFillColor(GREEN); c.setFont("SS-Bold", 14); c.drawCentredString(W/2, H - 42*mm, "FIOS LEARNING · TY SCIENCE")
    c.setFont("SS-Black", 40); c.drawCentredString(W/2, H - 64*mm, "Forensic Investigator")
    c.setFillColor(INK); c.setFont("SS", 15); c.drawCentredString(W/2, H - 80*mm, "This certifies that")
    c.setStrokeColor(MUTED); c.setLineWidth(1); c.line(W/2 - 80*mm, H - 100*mm, W/2 + 80*mm, H - 100*mm)
    c.setFont("SS", 15); c.drawCentredString(W/2, H - 114*mm, "investigated The Case of the Vanishing Trophy, using fingerprints, chromatography,")
    c.drawCentredString(W/2, H - 122*mm, "microscopy, blood spatter, DNA, measurement and chemical tests, and presented the evidence to the court.")
    for x, lab in [(W/2 - 70*mm, "Teacher"), (W/2 + 70*mm, "Date")]:
        c.line(x - 40*mm, 48*mm, x + 40*mm, 48*mm); c.setFont("SS-Semi", 12); c.drawCentredString(x, 41*mm, lab)
    c.setFillColor(GOLD); c.circle(W - 52*mm, 62*mm, 15*mm, stroke=0, fill=1); c.setFillColor(GREEN); c.setFont("SS-Black", 12); c.drawCentredString(W - 52*mm, 64*mm, "CASE"); c.drawCentredString(W - 52*mm, 58*mm, "CLOSED")
    c.showPage(); c.save()

if __name__ == "__main__":
    from build_pptx2 import slides
    for i, L in enumerate(LESSONS):
        worksheet(L); activity(L); lesson_plan(L)
        slides(L, OUT + fname(L, "slides.pptx"), MODNAME, LESSONS[i + 1] if i < 9 else None)
    answer_key(); case_file(); teacher_guide(); equipment(); safety(); rubric(); reflection(); certificate()
    print(len(os.listdir(OUT)), "files")

def export_json():
    out = {"lessons": [], "extras": [
        ["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run the case"],
        ["case-file.pdf", "Case File (students)", "Student booklet used in every lesson: the scene, suspects, evidence cards and evidence log"],
        ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
        ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each lesson"],
        ["answer-key.pdf", "Answer key", "Model answers for every sheet. Includes the case solution"],
        ["rubric-and-feedback.pdf", "Rubric", "Court presentation rubric for Lesson 10"],
        ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection for the TY portfolio"],
        ["certificate.pdf", "Certificate", "Forensic Investigator certificate"],
        ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
        ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"],
        ["labels-and-markers.pdf", "Labels and evidence markers", "Evidence markers, pen, fibre and powder labels"]]}
    for L in LESSONS:
        out["lessons"].append({"n": L["n"], "title": L["title"], "hook": L["hook"], "intentions": L["intentions"], "success": L["success"],
            "keywords": L["keywords"], "equipment": L["equipment"], "safety": L["safety"], "activity": L["act"]["title"], "aim": L["act"]["aim"],
            "dimension": L["dimension"], "print": [list(r) for r in PRINT[L["n"]]], "files": {k: fname(L, v) for k, v in [("slides", "slides.pptx"), ("plan", "lesson-plan.pdf"), ("worksheet", "worksheet.pdf"), ("activity", "activity.pdf")]}})
    for e in out["extras"]: assert os.path.exists(OUT + e[0]), e
    json.dump(out, open(OUT + "lessons.json", "w"), ensure_ascii=False, separators=(",", ":"))
    print("lessons.json", os.path.getsize(OUT + "lessons.json"))
if __name__ == "__main__": export_json()
