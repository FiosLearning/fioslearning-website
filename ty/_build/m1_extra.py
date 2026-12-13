import sys; sys.path.insert(0, "/home/claude/tybuild")
from build_m1 import *
from reportlab.pdfgen import canvas as rcanvas

def support_pack():
    def story(w):
        s = [callout("How to use this pack", "One page per lesson. Each page supports students who need more structure, as described in that lesson plan's Differentiation section. Print only the copies you need.", bg=SOFT, border=LINE)]
        # 1 card sort
        s += [Spacer(1, 4), P("Lesson 1: evidence card sort", "h2"), P("Cut out the cards. Match each piece of evidence to the best way to collect it and the test to use.", "body"), Spacer(1, 6)]
        ev = [e[1] for e in [("1","Fingerprint on the cabinet handle"),("2","Note in black marker"),("3","Blue fibres on broken glass"),("4","Drops of blood"),("5","Shoe print in white powder"),("6","Sample of white powder")]]
        tests = ["Compare the pattern with suspects' prints", "Ink chromatography", "Microscope comparison", "Spatter analysis and DNA profile", "Measure length to estimate height", "Chemical tests"]
        coll = ["Dust with powder, lift with tape", "Gloves, paper evidence bag", "Tweezers, small sealed bag", "Photograph, then swab a drop", "Photograph with a ruler", "Scoop into a sealed tube"]
        rows = [[P("<b>Evidence</b><br/>" + esc(a), "cell"), P("<b>Collect it</b><br/>" + esc(b), "cell"), P("<b>Test</b><br/>" + esc(c), "cell")] for a, b, c in zip(ev, coll[3:] + coll[:3], tests[2:] + tests[:2])]
        t = Table(rows, colWidths=[w/3]*3, rowHeights=[22*mm]*6); t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 1, MUTED), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
        s += [t, P("Cards are shuffled on purpose: cut along every line.", "small")]
        # 2 pattern key
        s += [PageBreak(), P("Lesson 2: fingerprint pattern key", "h2"), img("fp_patterns", w), Spacer(1, 6),
              tbl(["Pattern", "How to spot it", "About how common"], [["Arch", "Ridges go in one side, rise in the middle and out the other side. No loop, no circle.", "About 1 in 20"],
                  ["Loop", "Ridges go in one side, curve back round and leave on the SAME side.", "About 6 in 10"], ["Whorl", "Circles or a spiral around a centre point.", "About 3 in 10"]], widths=[w*.15, w*.6, w*.25], zebra=True)]
        # 3 Rf
        s += [PageBreak(), P("Lesson 3: calculating an Rf value", "h2"), img("chroma_setup", w*0.45), Spacer(1, 6),
              callout("Worked example", ["A blue dye moved 3.6 cm from the start line.", "The water (solvent) moved 9.0 cm from the start line.", "Rf = distance moved by dye ÷ distance moved by solvent", "Rf = 3.6 ÷ 9.0 = 0.4"], bg=SOFT, border=LINE),
              P("Your turn", "h2"), tbl(["Sample", "Dye distance (cm)", "Solvent distance (cm)", "Rf = dye ÷ solvent"], [["Example", "3.6", "9.0", "3.6 ÷ 9.0 = 0.4"], ["Pen A", "", "", "  ÷  ="], ["Pen B", "", "", "  ÷  ="], ["Pen C", "", "", "  ÷  ="], ["Pen D", "", "", "  ÷  ="], ["The note", "", "", "  ÷  ="]], widths=[w/4]*4, minh=11*mm)]
        # 4 fibres
        s += [PageBreak(), P("Lesson 4: fibre reference card", "h2"), img("fibres", w), Spacer(1, 6),
              tbl(["Fibre", "Comes from", "Under the microscope"], [["Wool", "Sheep (animal)", "Overlapping scales on the surface, like roof tiles"], ["Cotton", "Cotton plant", "Flat ribbon that twists along its length"], ["Polyester", "Made from oil (synthetic)", "Smooth, even rod with no texture"]], widths=[w*.18, w*.27, w*.55], zebra=True)]
        # 5 graph
        s += [PageBreak(), P("Lesson 5: graph with axes drawn", "h2"), P("Plot your average diameter for each height, then join the points with a smooth curve.", "body"), Spacer(1, 6), AxesGraph("Drop height (cm)", "Average diameter (mm)", 0, 160, 20, 0, 30, 5)]
        # 6 step card
        s += [PageBreak(), P("Lesson 6: DNA extraction step card", "h2")]
        steps = [("Mash", "Squash 2 to 3 strawberries in a sealed bag for 2 minutes.", "Breaks the cells open."), ("Add liquid", "Add 10 ml extraction liquid. Squash gently for 1 minute.", "Soap breaks the membranes; salt helps DNA clump."),
                 ("Filter", "Pour through a coffee filter into a cup.", "Removes the solid bits."), ("Fill the tube", "Fill a test tube one third full with the filtered liquid.", ""),
                 ("Alcohol", "Your teacher pours ice-cold alcohol gently down the side.", "DNA doesn't dissolve in cold alcohol."), ("Wait", "Wait 1 to 2 minutes. Look at the boundary.", "White cloudy strands are DNA."), ("Spool", "Twist a skewer to collect the DNA.", "")]
        rows = [[P("<font size=18><b>%d</b></font>" % (i + 1), "cell"), P("<b>%s</b><br/>%s" % (esc(a), esc(b)), "cell"), P("<i>%s</i>" % esc(c), "cell")] for i, (a, b, c) in enumerate(steps)]
        t = Table(rows, colWidths=[w*.08, w*.55, w*.37], rowHeights=[20*mm]*7); t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.8, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (0, -1), AMBER)])); s += [t]
        # 7 data
        s += [PageBreak(), P("Lesson 7: data table and graph", "h2"), tbl(["Person", "Foot length (cm)", "Height (cm)", "Foot ÷ height"], [r + [""] for r in L7["act"]["sample"]], widths=[w/4]*4, zebra=True),
              Spacer(1, 6), AxesGraph("Foot length (cm)", "Height (cm)", 20, 30, 1, 140, 200, 10, h=82*mm)]
        # 8 key
        s += [PageBreak(), P("Lesson 8: part-filled results key", "h2"), P("Two rows are done for you. Test the other two powders and complete the key, then use it to identify X and Y.", "body"), Spacer(1, 6),
              tbl(["Powder", "Water", "Vinegar", "Iodine", "Hand lens"], [["Baking soda", "Partly dissolves", "Fizzes", "Stays orange-brown", "Fine powder"], ["Cornflour", "Doesn't dissolve, cloudy", "No fizz", "Turns blue-black", "Very fine powder"], ["Salt", "", "", "", ""], ["Sugar", "", "", "", ""], ["X (scene)", "", "", "", ""], ["Y (apron)", "", "", "", ""]], widths=[w/5]*5, minh=12*mm),
              Spacer(1, 8), callout("Clues", ["Fizzing with vinegar means a carbonate, such as baking soda.", "Blue-black with iodine means starch, found in flour and cornflour."], bg=SOFT, border=LINE)]
        # 9 timeline
        ev = [r[0] for r in L9["act"]["doc"]["rows"]]
        s += [PageBreak(), P("Lesson 9: timeline with times marked", "h2"), P("Each time from the door log is marked on the line. Write what happened beside each one, then shade where each suspect was.", "body"), Spacer(1, 6),
              TimeLine(True, [(t, "") for t in ev]), Spacer(1, 6), tbl(["Time", "What happened"], [[t, ""] for t in ev], widths=[w*.15, w*.85], minh=10*mm)]
        # 10 frame
        s += [PageBreak(), P("Lesson 10: presentation frame", "h2"),
              tbl(["Part", "Sentence starter"], [["Opening", "On Friday night, the Gold Cup was stolen. We believe the thief was … because …"],
                  ["Evidence", "The [evidence] was tested using [test]. The result showed … This means …"], ["Evidence", "This is supported by … which was found using …"],
                  ["Ruling out", "We ruled out suspect … because …"], ["Strength", "The strongest evidence is … because it is individual evidence. The weakest is … because …"],
                  ["Conclusion", "Taking all the evidence together, we are [very / fairly] confident that … because …"]], widths=[w*.2, w*.8], minh=16*mm, zebra=True)]
        return s
    make_doc(OUT + "support-pack.pdf", "Support pack", "Support pack", "Differentiation sheets for each lesson, referred to in the lesson plans", story, MODNAME)

def labels():
    W, H = A4; c = rcanvas.Canvas(OUT + "labels-and-markers.pdf", pagesize=A4); c.setTitle("Labels and evidence markers")
    def head(t, sub):
        c.setFillColor(GREEN); c.rect(0, H - 17*mm, W, 17*mm, stroke=0, fill=1); c.setFillColor(CREAM); c.setFont("SS-Bold", 13); c.drawString(15*mm, H - 11*mm, t)
        c.setFillColor(MUTED); c.setFont("SS", 9.5); c.drawString(15*mm, H - 23*mm, sub)
    # page 1 markers
    head("Evidence markers 1 to 6 (optional, Lesson 1)", "Cut out each card, fold on the dashed line and stand it beside the evidence in your mock scene.")
    for i in range(6):
        col, row = i % 2, i // 2; x = 15*mm + col * 92*mm; y = H - 30*mm - (row + 1) * 82*mm
        c.setStrokeColor(MUTED); c.setDash(); c.rect(x, y, 86*mm, 76*mm)
        c.setDash(3, 3); c.line(x, y + 38*mm, x + 86*mm, y + 38*mm); c.setDash()
        for yy, flip in ((y + 2*mm, False), (y + 40*mm, True)):
            c.saveState()
            if flip: c.translate(x + 86*mm, yy + 34*mm); c.rotate(180); bx, by = 0, 0
            else: c.translate(x, yy); bx, by = 0, 0
            c.setFillColor(GOLD); p = c.beginPath(); p.moveTo(28*mm, 3*mm); p.lineTo(58*mm, 3*mm); p.lineTo(43*mm, 31*mm); p.close(); c.drawPath(p, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont("SS-Black", 30); c.drawCentredString(43*mm, 7*mm, str(i + 1)); c.restoreState()
    c.showPage()
    # page 2 pens + fibres
    head("Labels for Lessons 3 and 4", "Cut out. One set per team (six sets fit on this page).")
    labs = ["Pen A", "Pen B", "Pen C", "Pen D", "Evidence 2: the note", "Evidence 3: fibres from glass", "Suspect A: fleece", "Suspect B: hoodie", "Suspect C: scarf", "Suspect D: apron"]
    def grid(items, top):
        ncol = 4 if len(items) > 6 else 3
        cw, ch = (180*mm) / ncol, 9.5*mm; y = top
        for r in range(6):
            for j, t in enumerate(items):
                col = j % ncol; row = j // ncol
                x = 15*mm + col * cw; yy = y - row * ch
                c.setStrokeColor(LINE); c.rect(x, yy, cw - 2*mm, ch - 2*mm); c.setFillColor(INK); c.setFont("SS-Bold", 9.5 if ncol == 4 else 10.5); c.drawCentredString(x + (cw - 2*mm)/2, yy + 2.8*mm, t)
            y -= ((len(items) + ncol - 1) // ncol) * ch + 5*mm
    grid(labs, H - 38*mm); c.showPage()
    head("Labels for Lesson 8", "Cut out and stick on the powder pots. One set per team. Keep the answer to yourself: X is baking soda, Y is plain flour.")
    grid(["Baking soda", "Cornflour", "Salt", "Sugar", "Unknown X: from the scene", "Unknown Y: from D's apron"], H - 38*mm); c.showPage(); c.save()

def printing_checklist():
    def story(w):
        s = [P("Everything to print for the module, lesson by lesson. Copies are for a class of 24 working in six teams of four. Files are on the module page of the FIOS TY Science site.", "body"),
             Spacer(1, 4), callout("Print once at the start", ["Case File: 24 copies (students keep it for all ten lessons).", "Labels and markers: one copy of each page (pages 2 and 3 have six sets each).", "Support pack: only the pages you need, when you need them."], bg=SOFT, border=LINE)]
        for i in range(1, 11):
            L = LESSONS[i - 1]
            s += [KeepTogether([P("Lesson %d: %s" % (i, esc(L["title"])), "h2"), tbl(["☐", "What to print", "Copies", "Notes"], [["", a, b, c] for a, b, c in PRINT[i]], widths=[w*.05, w*.43, w*.14, w*.38], zebra=True, head=colors.HexColor("#8a5a00"))])]
        s += [P("Not printed: teacher resources", "h2")] + bullets(["Lesson plans, slides (.pptx), teacher guide, answer key, equipment list and safety notes are for the teacher; print them only if you prefer paper."])
        return s
    make_doc(OUT + "printing-checklist.pdf", "Printing checklist", "Printing checklist", MODNAME + " · what to print for each lesson", story, MODNAME)

if __name__ == "__main__":
    from build_pptx2 import slides
    for i, L in enumerate(LESSONS):
        worksheet(L); activity(L); lesson_plan(L); slides(L, OUT + fname(L, "slides.pptx"), MODNAME, LESSONS[i + 1] if i < 9 else None)
    answer_key(); case_file(); teacher_guide(); equipment(); safety(); rubric(); reflection(); certificate()
    support_pack(); labels(); printing_checklist(); export_json()
    print(len(os.listdir(OUT)), "files")
