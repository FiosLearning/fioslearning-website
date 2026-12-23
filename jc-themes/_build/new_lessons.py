"""Lessons that are not in the source documents: added to the unit, the week-by-week plan and the slides at build time.

A new lesson takes the next free number in its unit, so the lessons in the source documents keep their numbers
(and links, files and students' saved ticks still match), but it is listed where it should be taught.
"""
import copy, re

UNIT, AFTER, N, WEEK = 7, 6, 11, 6
TITLE = "Photosynthesis"
CHAPTER = "08-photosynthesis"

CARD = {
    "Learning intention": "Describe photosynthesis as a chemical and biological process and investigate how light affects its rate.",
    "Outcomes": "BW7, CW7, CW9, NOS4",
    "Success criteria": "• I can describe photosynthesis and write its word equation.\n• I can measure how light affects its rate.\n• I can compare photosynthesis with respiration.",
    "Key words": "photosynthesis, chlorophyll, chloroplast, stomata, glucose, light intensity",
    "Pacing": "1 period (58 min). Teach this lesson straight after Lesson 6 (Respiration). This week has another lesson, so set any write-up as homework if time runs short.",
    "Prepare beforehand": "Buy fresh spinach (not frozen or wilted) and leave it in bright light for an hour before class. Make the bicarbonate solution: 1 g (about a quarter of a teaspoon) of bicarbonate of soda in 500 ml of water, with one drop of washing-up liquid stirred in gently. Trial the method with your own lamp the day before: if discs in the bright light have not started to rise after about 6 minutes, use fresher leaves or move the lamp closer. Set out one tray for each group.",
    "Equipment / materials": "For each group: 3 or 4 spinach leaves, a plastic drinking straw or hole punch, a 10 ml syringe with no needle, 3 clear plastic cups, about 150 ml of bicarbonate solution, foil, an LED desk lamp, a ruler and a timer.\nAlso needed: a balance, washing-up liquid, paper towels, graph paper.",
    "Lesson flow": """Starter: (5 min) “A small seed grows into a tall tree. Where does most of the tree's dry mass come from: the soil, the water or the air?” Take a vote.
★ Active learning: Floating leaf discs (Practical (investigation))
1. (~8 min) Cut 30 leaf discs, avoiding the thick veins. Put them in the syringe with a little bicarbonate solution. Push out the air, cover the tip with a finger and pull the plunger back for 10 seconds, then let go. Repeat until the discs sink. Put 10 discs in each cup with 50 ml of solution.
2. (~18 min) Put cup A 10 cm from the lamp and cup B 30 cm from it. Wrap cup C in foil: this is the control. Switch on the lamp and count the floating discs in A and B every 2 minutes for 14 minutes. Unwrap cup C at the end and count.
3. (~8 min) Plot floating discs against time for A and B on the same axes. Use the graph to decide how light intensity affects the rate of photosynthesis, and say what cup C shows.
4. (~10 min) Write the word equation for photosynthesis and the balanced chemical equation. Put it beside the equation for respiration from Lesson 6 and note two differences.
Plenary: Why did the discs in the light rise, and why did the discs in the dark stay down?""",
    "Teacher note": "Photosynthesis is a biological process because it happens in living cells, in the chloroplasts. It is a chemical process because new substances are made: carbon dioxide + water → glucose + oxygen, in the presence of light and chlorophyll. Balanced: 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂. It takes in light energy, so it is endothermic; respiration is exothermic. The syringe pulls air out of the spaces in the leaf, so the discs sink. Bicarbonate supplies carbon dioxide. In the light the discs make oxygen faster than they use it, bubbles collect and the discs float. Common misconceptions: plants get their food from the soil (most of the dry mass comes from carbon dioxide in the air); plants only respire at night (they respire all the time, day and night). Do not use Elodea-type pondweed from a pond or aquarium shop: several of these plants are invasive in Ireland.",
    "Expected results / model answer": "The discs nearest the lamp rise first and fastest, the discs at 30 cm rise more slowly, and the discs in the dark stay down. Light is needed for photosynthesis, and a higher light intensity gives a faster rate up to a limit. The discs in the light rise because the oxygen they make collects in the leaf; without light no oxygen is made. Differences to look for: photosynthesis uses carbon dioxide and water and takes in energy; respiration uses glucose and oxygen and releases energy; photosynthesis needs light and chlorophyll, while respiration happens in all living cells all the time. Made-up sample results to use if a group's discs do not rise (number floating out of 10 at 0, 2, 4, 6, 8, 10, 12 and 14 minutes): A at 10 cm: 0, 0, 1, 3, 6, 8, 10, 10. B at 30 cm: 0, 0, 0, 1, 2, 3, 5, 6. C in the dark: 0 at 14 minutes.",
    "Safety / inclusion": "Wear goggles. Use only syringes with no needles. Keep water and wet hands away from the lamp, plug and socket. Use an LED lamp, which stays cool, and do not look straight into it. Do not eat the leaves. Wipe up spills. Give everyone a role: cutter, syringe, timer, recorder.",
    "Before use": "☐ Risk assessment checked   ☐ Equipment counted   ☐ Practical trialled",
    "Evidence of learning": "Results table, graph and the two equations with a comparison.",
    "Support / Stretch": "Support: Provide the results table, labelled axes and an equation with gaps to fill.\nStretch: Explain why the number of floating discs shows photosynthesis minus respiration, not photosynthesis alone.",
    "Homework (optional)": "Write the word equation for photosynthesis and name two things a grower could change in a greenhouse to help plants make more food.",
    # the student sheets draw this in place of the blank results table
    "Results table": [["Time (minutes)", "A: 10 cm from the lamp (discs floating)", "B: 30 cm from the lamp (discs floating)", "C: in the dark (discs floating)"]]
    + [[str(t), "", "", "0" if t == 0 else "" if t == 14 else "covered"] for t in range(0, 15, 2)],
}

ITEMS = [  # rows for "Items the lesson practicals also need"
    ["Needle-free syringes (10 ml), plastic straws, foil", "U7 L11", "Six syringes, shared with U2 L1; straws cut the leaf discs."],
    ["Fresh spinach leaves", "U7 L11", "Buy the day before: 3 or 4 leaves for each group."],
    ["Bicarbonate of soda and washing-up liquid", "U7 L11", "Use the bicarbonate in the chemicals list: 1 g in 500 ml of water."],
    ["LED desk lamps", "U7 L11", "One for each group, or set the cups around two or three bright lamps."],
]

SWAP = {  # Lesson 7 now shares its week with the new lesson
    "Pacing": "1 period (58 min). This week has another lesson, so set any write-up as homework if time runs short.",
}
PLAN_OLD = ["Week 6", "L7: Health and lifestyle"]
PLAN_NEW = ["Week 6", "L%d: %s" % (N, TITLE), "L7: Health and lifestyle",
            "★ Floating leaf discs (Practical (investigation))\n★ Data detective stations (Station activity (data))"]


def units(us):
    u = us[UNIT - 1]
    assert u["n"] == UNIT and all(l["n"] != N for l in u["lessons"])
    pos = next(i for i, l in enumerate(u["lessons"]) if l["n"] == AFTER)
    nxt = u["lessons"][pos + 1]
    assert nxt["n"] == 7 and nxt["week"] == WEEK and nxt["card"].pop("Period 2 plan")
    nxt["card"].update(SWAP)
    u["lessons"].insert(pos + 1, {"week": WEEK, "n": N, "title": TITLE, "card": dict(CARD)})
    row = next(i for i, r in enumerate(u["planner"]) if r[:2] == PLAN_OLD)
    u["planner"][row] = list(PLAN_NEW)
    u["paras"] = [p.replace("10 lessons", "11 lessons").replace("11 needed, 5 spare", "12 needed, 4 spare") for p in u["paras"]]
    u["outcomes"] = u["outcomes"] + [o for o in CARD["Outcomes"].split(", ") if o not in u["outcomes"]]
    return us


# ---------------------------------------------------------------- slides
def set_text(shape, text):
    q = shape.text_frame.paragraphs[0]
    q.runs[0].text = text
    for r in q.runs[1:]:
        r.text = ""


def new_slide(p, like, at):
    """Copy a slide (shapes and notes) and put the copy at position `at`."""
    s = p.slides.add_slide(like.slide_layout)
    for sh in list(s.shapes):
        sh._element.getparent().remove(sh._element)
    for el in like.shapes._spTree:
        if el.tag.rsplit("}", 1)[-1] in ("sp", "pic", "graphicFrame", "grpSp", "cxnSp"):
            s.shapes._spTree.append(copy.deepcopy(el))
    s.notes_slide.notes_text_frame.text = like.notes_slide.notes_text_frame.text if like.has_notes_slide else ""
    ids = p.slides._sldIdLst
    el = ids[-1]
    ids.remove(el)
    ids.insert(at, el)
    return s


def texts(s):
    return [(sh, sh.text_frame.text.strip()) for sh in s.shapes if sh.has_text_frame]


def lesson_of(s):
    for _, t in texts(s):
        m = re.match(r"Lesson (\d+)(?::| ·)", t)
        if m:
            return int(m.group(1))


def number(p):
    """Refresh the stored slide numbers (PowerPoint updates them itself; other viewers may not)."""
    for i, s in enumerate(p.slides, 1):
        for el in s.shapes._spTree.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}fld"):
            if el.get("type") == "slidenum":
                el.find("{http://schemas.openxmlformats.org/drawingml/2006/main}t").text = str(i)


def flow(card):
    out = {}
    for line in card["Lesson flow"].split("\n"):
        m = re.match(r"(\d)\. \((~\d+ min)\) (.*)", line)
        if m:
            out[int(m.group(1))] = (m.group(2), m.group(3))
        elif line.startswith("★"):
            m = re.match(r"★ Active learning: (.*?) \((.*)\)$", line)
            out["task"], out["kind"] = m.group(1), re.sub(r" \(.*", "", m.group(2))
        else:
            k, v = line.split(": ", 1)
            out[k] = re.sub(r"^\(\d+ min\) ", "", v)
    return out


def lesson_slides(p, un):
    if un != UNIT:
        return
    c, f = CARD, flow(CARD)
    src = [(i, s) for i, s in enumerate(p.slides) if lesson_of(s) == AFTER]
    assert len(src) == 6, len(src)
    end = src[-1][0] + 1
    made = [new_slide(p, s, end + k) for k, (_, s) in enumerate(src)]
    title, ican, starter, act1, act2, plen = made
    old = "Lesson %d · " % AFTER
    for s in made[1:]:
        set_text(next(sh for sh, t in texts(s) if t.startswith(old)), "Lesson %d · %s" % (N, TITLE))

    def by(s, start):
        return next(sh for sh, t in texts(s) if t.startswith(start))

    def notes(s, t):
        s.notes_slide.notes_text_frame.text = t
    set_text(by(title, "Lesson %d:" % AFTER), "Lesson %d: %s" % (N, TITLE))
    set_text(by(title, "Learning intention"), "Learning intention: " + c["Learning intention"])
    set_text(by(title, "Week"), "Week %d" % WEEK)
    notes(title, "PREPARE: %s\n\nEQUIPMENT: %s\n\nPACING: %s" % (c["Prepare beforehand"], c["Equipment / materials"], c["Pacing"]))

    sc = [re.sub(r"^• I can ", "", x) for x in c["Success criteria"].split("\n")]
    cards = [sh for sh, t in texts(ican) if sh.width == 2956560]
    assert len(cards) == 3
    for sh, t in zip(cards, sc):
        set_text(sh, t)
    chips = [sh for sh in ican.shapes if sh.top == 4983480]
    words, x = c["Key words"].split(", "), chips[0].left
    shape, label = chips[0]._element, chips[1]._element
    pairs = [(copy.deepcopy(shape), copy.deepcopy(label)) for _ in words]
    for sh in chips:
        sh._element.getparent().remove(sh._element)
    for w, (a, b) in zip(words, pairs):
        ican.shapes._spTree.extend([a, b])
        wd = max(1097280, 457200 + 105156 * len(w))
        for sh in list(ican.shapes)[-2:]:
            sh.left, sh.width = x, wd
        set_text(list(ican.shapes)[-1], w)
        x += wd + 137160
    assert x < 11750000
    notes(ican, "Outcomes: %s\n\nSuccess criteria: share at the start and check at the end." % c["Outcomes"])

    set_text(by(starter, "“"), f["Starter"])

    for s, (a, b) in ((act1, (1, 2)), (act2, (3, 4))):
        set_text(by(s, "★"), "★ " + f["task"] + (" (continued)" if s is act2 else ""))
        steps = [sh for sh, t in texts(s) if sh.width == 8412480]
        mins = [sh for sh, t in texts(s) if re.fullmatch(r"~\d+ min", t)]
        assert len(steps) == len(mins) == 2
        for sh, m, k in zip(steps, mins, (a, b)):
            set_text(sh, f[k][1])
            set_text(m, f[k][0])
    set_text(by(act1, "Safety"), "Safety: Goggles on. No needles. Keep water and wet hands away from the lamp and plug. Do not look into the lamp. Do not eat the leaves.")
    notes(act1, "TEACHER NOTE: %s\n\nSAFETY / INCLUSION: %s" % (c["Teacher note"], c["Safety / inclusion"]))

    q, hw = [sh for sh, t in texts(plen) if sh.height == 3383280]
    set_text(q, f["Plenary"])
    set_text(hw, c["Homework (optional)"])
    notes(plen, "EXPECTED ANSWER: %s\n\nEVIDENCE: %s\n\n%s" % (c["Expected results / model answer"], c["Evidence of learning"], c["Support / Stretch"].replace("\n", " ")))

    for s in p.slides:  # Lesson 7 now has one period
        if lesson_of(s) == 7 and any(t.startswith("Lesson 7:") for _, t in texts(s)):
            tf = s.notes_slide.notes_text_frame
            assert "PACING: Period 1" in tf.text
            tf.text = re.sub(r"PACING: .*", "PACING: " + SWAP["Pacing"], tf.text)
    first = p.slides[0]
    sh = next(sh for sh, t in texts(first) if "10 lessons" in t)
    set_text(sh, sh.text_frame.text.replace("10 lessons", "11 lessons"))


def keyword_slides(p, u, chapters):
    """After each lesson's “I can…” slide: its key words with a scientific definition and a simple English meaning."""
    from pptx.util import Emu, Pt
    from pptx.enum.dml import MSO_THEME_COLOR as T
    from pptx.enum.text import MSO_ANCHOR
    import keywords
    cards = {l["n"]: l["card"] for l in u["lessons"]}
    done = set()
    for i, s in reversed(list(enumerate(p.slides))):
        if not any(t == "I can…" for _, t in texts(s)):
            continue
        ln = lesson_of(s)
        rows = keywords.entries(keywords.split(cards[ln]["Key words"]), u["n"], chapters)
        k = new_slide(p, s, i + 1)
        for sh in list(k.shapes):
            t = sh.text_frame.text.strip() if sh.has_text_frame else ""
            if not (t == "I can…" or t.startswith("Lesson ") or "Slide Number" in sh.name):
                sh._element.getparent().remove(sh._element)
            elif t == "I can…":
                set_text(sh, "Key words")
        widths = (2240280, 5303520, 3520440)
        # largest type that fits: count the lines each row needs at that size
        for size in (18, 17, 16, 15, 14, 13, 12, 11):
            per = [w / 12700 / size / (0.55 if j == 0 else 0.47) - 2 for j, w in enumerate(widths)]
            lines = [max(-(-len(x) // max(per[j], 1)) for j, x in enumerate(r)) for r in rows]
            heights = [int((n * size * 1.22 + 9) * 12700) for n in lines]
            head = int((size * 1.22 + 9) * 12700)
            if head + sum(heights) <= 4754880:
                break
        else:
            raise SystemExit("Key words do not fit on one slide: Unit %d Lesson %d" % (u["n"], ln))
        gf = k.shapes.add_table(len(rows) + 1, 3, Emu(548640), Emu(1527048), Emu(sum(widths)), Emu(head + sum(heights)))
        gf.name = "Key words table"
        tb = gf.table
        for j, w in enumerate(widths):
            tb.columns[j].width = Emu(w)
        for r, vals in enumerate([("Key word", "Scientific definition", "Simple English")] + rows):
            tb.rows[r].height = Emu(head if r == 0 else heights[r - 1])
            for j, v in enumerate(vals):
                cell = tb.cell(r, j)
                cell.margin_top = cell.margin_bottom = Pt(3)
                cell.margin_left = cell.margin_right = Pt(7)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.fill.solid()
                cell.fill.fore_color.theme_color = T.ACCENT_1 if r == 0 else T.BACKGROUND_2 if r % 2 else T.BACKGROUND_1
                run = cell.text_frame.paragraphs[0].add_run()
                run.text = v
                run.font.size = Pt(size)
                run.font.bold = r == 0 or j == 0
                run.font.color.theme_color = T.BACKGROUND_1 if r == 0 else T.TEXT_1
        k.notes_slide.notes_text_frame.text = "Read each word aloud and have the class repeat it. Use the simple English meaning first, then build up to the scientific definition."
        done.add(ln)
    assert done == set(cards), (u["n"], set(cards) - done)
    # slides are dropped last: python-pptx names a new slide after the slide count, so an earlier gap would clash
    ids = p.slides._sldIdLst
    for i, s in reversed(list(enumerate(p.slides))):
        ln = lesson_of(s)
        if ln and "Period 2 plan" not in cards[ln] and any(t == "Period 2 plan" for _, t in texts(s)):
            p.part.drop_rel(ids[i].rId)
            ids.remove(ids[i])
    number(p)
