"""Extra printable resources for JC Science by Theme.

  - support and stretch versions of every student sheet
  - a risk assessment for every practical that carries a red Care box on its lesson card
  - CBA planning templates and sample timelines (no marking material of any kind)

Called from build.py. Uses the same print stylesheet and PDF renderer as resources.py.
"""
import os, re
import resources
from resources import band, doc, e, steps, plenary, is_practical

# ---------------------------------------------------------------- support and stretch sheets
STARTERS = {
    "claim": "The answer to the question is …",
    "evidence": "My results show that … (give two numbers with units)",
    "reason": "This happens because …",
    "limit": "One thing that could have made our results less accurate was …",
    "improve": "Next time we could … so that …",
}


def simple_defs(words, chapters, unit=None):
    """Student-friendly meaning for each key word: FIOS 'simple' meaning first, then the full one, then DEFS."""
    g = {}
    for c in chapters.values():
        for k in c["kw"]:
            g.setdefault(k[0].lower().strip(), k[2] if len(k) > 2 and k[2] else k[1])
    out = []
    for w in words:
        lw = w.lower().strip()
        sense = resources.sense(unit, lw)
        if sense:
            out.append((w, sense[1]))
            continue
        d = next((g[x] for x in (lw, lw.rstrip("s"), lw + "s") if x in g), "") or resources.find_def({}, w)
        out.append((w, d))
    return out


def split_ss(card):
    sup, st = "", ""
    for x in card.get("Support / Stretch", "").split("\n"):
        x = x.strip()
        if x.lower().startswith("support:"):
            sup = x.split(":", 1)[1].strip()
        elif x.lower().startswith("stretch:"):
            st = x.split(":", 1)[1].strip()
    return sup, st


def extend_task(card):
    m = re.search(r"^Extend \(\d+ min\)\s*★?:\s*(.*)$", card.get("Period 2 plan", ""), re.M)
    return m.group(1).strip() if m else ""


def task_name(card):
    m = re.search(r"★ Active learning:\s*(.*?)\s*(\([^()]*(\([^()]*\))?[^()]*\))?\s*$", card.get("Lesson flow", ""), re.M)
    return m.group(1) if m else ""


def support_body(u, l, colour, clean, chapters):
    c = l["card"]
    sc = [re.sub(r"^I can\s*", "", x.strip().lstrip("•").strip()) for x in c.get("Success criteria", "").split("\n") if x.strip()]
    words = [w.strip() for w in c.get("Key words", "").split(",") if w.strip()]
    b = band(colour, "Unit %d · Lesson %d · Support version" % (u["n"], l["n"]), l["title"], "Student sheet<br>with extra help")
    b += '<p class="meta"><span>Name: ______________________________</span><span>Date: ____________</span></p>'
    b += '<div class="box soft big"><b>Today I am learning to:</b> %s</div>' % e(clean(c.get("Learning intention", "")))
    b += '<h2>Word bank</h2><table class="kwt big"><tbody>%s</tbody></table>' % "".join(
        "<tr><td>%s</td><td>%s</td></tr>" % (e(w), e(d) if d else "") for w, d in simple_defs(words, chapters, u["n"]))
    b += '<h2>★ %s</h2>' % e(task_name(c))
    st = steps(c)
    if st:
        b += '<p class="small">Tick each step when you finish it.</p>'
        b += "".join('<p class="big"><span class="tick"></span><b>Step %d.</b> %s</p>' % (i, e(clean(x))) for i, x in enumerate(st, 1))
    b += '<div class="box care big" style="background:#fff7f5"><b>Stay safe:</b> %s</div>' % e(clean(c.get("Safety / inclusion", "")))
    if is_practical(c):
        b += '<h3>Results</h3><table class="grid big"><thead><tr><th>What we changed or looked at</th><th>What we saw or measured (with unit)</th></tr></thead><tbody>%s</tbody></table>' % (
            "<tr><td></td><td></td></tr>" * 4)
        b += '<h3>What I found out</h3>'
        for k in ("claim", "evidence", "reason"):
            b += '<p class="big starter">%s</p><div class="lines"><div></div></div>' % e(STARTERS[k])
    else:
        b += '<h3>My notes or diagram</h3><div class="box" style="height:48mm"></div>'
        b += '<h3>What I learned</h3><p class="big starter">Today I learned that …</p><div class="lines"><div></div></div><p class="big starter">This is important because …</p><div class="lines"><div></div></div>'
    b += '<div class="box soft big"><h3>I can… (tick)</h3>%s</div>' % "".join('<p><span class="tick"></span>%s</p>' % e(x) for x in sc)
    q = plenary(c)
    if q:
        b += '<div class="box soft big"><b>Exit question:</b> %s<p class="starter">I think … because …</p><div class="lines"><div></div><div></div></div></div>' % e(clean(q))
    return b


def stretch_body(u, l, colour, clean):
    c = l["card"]
    _, st = split_ss(c)
    ext = extend_task(c)
    b = band(colour, "Unit %d · Lesson %d · Stretch version" % (u["n"], l["n"]), l["title"], "Student sheet<br>challenge")
    b += '<p class="meta"><span>Name: ______________________________</span><span>Class: __________</span><span>Date: ____________</span></p>'
    b += '<div class="box soft"><b>Learning intention:</b> %s<br><b>Key words:</b> %s</div>' % (e(clean(c.get("Learning intention", ""))), e(c.get("Key words", "")))
    b += '<p class="small">Do the main task (★ %s) with the class, then work through these challenges. Use the key words in every answer.</p>' % e(task_name(c))
    tasks = []
    if st:
        tasks.append(("Challenge 1", st))
    if ext and ext.lower().rstrip(".") != st.lower().rstrip("."):
        tasks.append(("Challenge %d" % (len(tasks) + 1), ext))
    q = plenary(c)
    if q:
        tasks.append(("Go deeper", "%s Answer fully, then explain how you could test your answer with evidence." % clean(q)))
    for t, x in tasks:
        b += '<div class="box"><h3>%s</h3><p>%s</p><div class="lines"><div></div><div></div><div></div><div></div></div></div>' % (e(t), e(clean(x)))
    if is_practical(c):
        b += '<div class="box"><h3>Evaluate the investigation</h3><ol><li>Which variable was hardest to control, and how much might it have changed the result?</li><li>Were the results repeatable? Use the spread of your repeats to decide.</li><li>Suggest a change to the method that would give more precise data, and say why.</li></ol><div class="lines"><div></div><div></div><div></div><div></div></div></div>'
        b += '<div class="box"><h3>Plan the next investigation</h3><p>Write a new question that this practical raises. Name the independent, dependent and two controlled variables.</p><div class="lines"><div></div><div></div><div></div></div></div>'
    else:
        b += '<div class="box"><h3>Connect it</h3><p>Link today\'s idea to another science topic or to a real situation in Ireland. Explain the link in three or four sentences.</p><div class="lines"><div></div><div></div><div></div><div></div></div></div>'
        b += '<div class="box"><h3>Ask a scientist\'s question</h3><p>Write one question about this topic that science could answer, and one it could not. Explain the difference.</p><div class="lines"><div></div><div></div><div></div></div></div>'
    return b


# ---------------------------------------------------------------- risk assessments for Care practicals
# hazard rows: (hazard, who is at risk, risk before controls, controls, risk after controls)
RISK = {
    (2, 8): dict(
        hazards=[
            ("Iron filings get into eyes or skin", "Students", "Medium", "Keep filings in a lidded container; wrap the magnet in a plastic bag or cling film; goggles on; no blowing on filings.", "Low"),
            ("Hot evaporating dish, steam and spitting salt during evaporation", "Teacher, students nearby", "High", "Teacher only does the heating, with a proper stand, gauze and heat-proof mat; students stand back; stop heating before the dish is dry so the last water evaporates on its own; leave to cool before touching.", "Low"),
            ("Broken glass (beakers, funnels)", "Students", "Medium", "Check glassware for chips; use plastic funnels where possible; broken-glass procedure and dustpan ready.", "Low"),
            ("Spilled water and sand causing slips", "Everyone", "Low", "Trays for each group; wipe spills straight away.", "Low"),
        ],
        first_aid="Burns: cool under cool running water for at least 20 minutes and report. Particle in the eye: do not rub; irrigate with the eyewash for at least 20 minutes, keep rinsing while you wait, and get medical help.",
        disposal="Sand in the bin, never the sink. Collect filings with the covered magnet and keep for reuse. Salt solution can go down the sink with plenty of water.",
        alternative="Students do the magnet and filtering steps; show the evaporation as a teacher demonstration, a video, or supplied results.",
    ),
    (3, 2): dict(
        hazards=[
            ("Broken slides and coverslips (cuts)", "Students", "Medium", "Use prepared slides; carry microscopes with two hands; broken-glass container on the teacher bench.", "Low"),
            ("Electrical microscope lamps and trailing cables", "Students", "Low", "Check cables and plugs before the lesson; keep cables off the floor and away from water.", "Low"),
            ("Mirror microscopes pointed at direct sunlight (eye damage)", "Students", "Medium", "Never use direct sunlight with a mirror microscope; use a lamp.", "Low"),
            ("Body fluids (cheek cells)", "Students", "Medium", "Not used. Prepared animal-cell slides only.", "Removed"),
        ],
        first_aid="Small cuts: rinse, cover with a plaster and report. Any glass in a wound: do not remove; get first aid.",
        disposal="Return prepared slides to the box; broken glass in the broken-glass container only.",
        alternative="A set of photomicrographs with the same drawing and labelling task.",
    ),
    (3, 3): dict(
        hazards=[
            ("Iodine solution stains skin and clothes and irritates eyes; harmful if swallowed", "Students, teacher", "Medium", "Teacher adds the iodine with a dropper; goggles for anyone near; small labelled bottle; never taste anything.", "Low"),
            ("Knife or scalpel used to prepare onion", "Teacher", "Medium", "Teacher cuts the onion before the lesson; students use forceps to lift the epidermis.", "Low"),
            ("Broken slides and coverslips", "Students", "Medium", "Lower coverslips with a mounted needle; broken-glass container ready.", "Low"),
            ("Electrical microscope lamps", "Students", "Low", "Check cables and plugs; keep away from water.", "Low"),
        ],
        first_aid="Iodine in the eye: irrigate with the eyewash for at least 20 minutes, keep rinsing while you wait, and get medical help. On skin: wash with soap and water.",
        disposal="Used slides and coverslips into the slide-disposal container. Small amounts of dilute iodine: follow the school chemical procedure.",
        alternative="Prepared plant-cell slides (no stain needed), or photomicrographs.",
    ),
    (5, 7): dict(
        hazards=[
            ("Hot lamp bulb (burns) and lamp near cardboard (fire)", "Students", "Medium", "Use LED or low-wattage lamps where possible; fix the lamp at a set distance so it never touches the box; switch off when not reading.", "Low"),
            ("Electrical cables and plugs", "Students", "Low", "Check cables before use; no water on the bench; cables kept tidy.", "Low"),
            ("Glass thermometers breaking", "Students", "Medium", "Use spirit-filled or digital thermometers only, never mercury; rest thermometers so they cannot roll.", "Low"),
            ("Looking at bright light or concentrated sunlight", "Students", "Medium", "Do not look into the lamp; no lenses or mirrors to focus sunlight; never aim at skin.", "Low"),
            ("Foil edges and scissors", "Students", "Low", "Round-ended scissors; fold sharp foil edges.", "Low"),
        ],
        first_aid="Burns: cool under cool running water for at least 20 minutes and report. Cuts: clean and cover.",
        disposal="Recycle card and foil. Return thermometers to their case.",
        alternative="Supplied temperature data for a shiny and a dark box, or a teacher-run single model.",
    ),
    (6, 8): dict(
        hazards=[
            ("Reagent irritates eyes or skin, or is harmful if swallowed (depends on the reagent chosen)", "Students", "Medium", "Use only a reagent on the school's approved list; read its safety data sheet first; teacher dispenses small amounts; goggles on; never taste.", "Low"),
            ("Temperature changes making the cup hot or very cold", "Students", "Low", "Small amounts (50 ml water per trial); hold cups by the rim; use insulated cups on a tray.", "Low"),
            ("Glass thermometers breaking", "Students", "Medium", "Spirit or digital thermometers only; do not stir with the thermometer.", "Low"),
            ("Spills", "Everyone", "Low", "Trays; wipe up spills straight away; wash hands after.", "Low"),
        ],
        first_aid="Chemical in the eye: irrigate with the eyewash for at least 20 minutes, keep rinsing while you wait, and get medical help; bring the safety data sheet. On skin: rinse with plenty of water.",
        disposal="Follow the safety data sheet and school procedure. Most dilute solutions used here can go down the sink with plenty of water, but check first.",
        alternative="Use the temperature data in the supplied table: the energy-change idea is not lost if the practical is omitted.",
    ),
    (7, 2): dict(
        hazards=[
            ("Enzyme powder can cause allergy or asthma if breathed in", "Teacher, technician", "Medium", "Teacher or technician makes up the amylase solution before the lesson, avoiding dust; students only use the dilute solution.", "Low"),
            ("Iodine solution stains and irritates eyes; harmful if swallowed", "Students", "Medium", "Small dropper bottles; goggles on; never taste or ingest any sample.", "Low"),
            ("Splashes in the eye from droppers", "Students", "Low", "Goggles on throughout; droppers pointed down at the tile.", "Low"),
            ("Saliva", "Students", "Medium", "Not used. Commercial amylase only.", "Removed"),
        ],
        first_aid="Solution in the eye: irrigate with the eyewash for at least 20 minutes, keep rinsing while you wait, and get medical help. Wheezing or breathing difficulty: get first aid straight away and follow the student's care plan.",
        disposal="Rinse spotting tiles; dilute solutions can go down the sink with plenty of water unless the school procedure says otherwise.",
        alternative="Teacher demonstration, prepared results or a simulation, with the same results table and CER task.",
    ),
    (7, 6): dict(
        hazards=[
            ("Mould growing on seeds (spores can trigger allergy)", "Students, teacher", "Medium", "Set up no more than 24 to 48 hours ahead; rinse seeds before use; do not open jars that show mould; check for known allergies.", "Low"),
            ("Pressure building if a jar or flask is sealed", "Students", "Medium", "Plug flasks or jars loosely with cotton wool so gas can escape; never seal them; teacher handles any glass respirometer.", "Low"),
            ("Glass jars and thermometers", "Students", "Medium", "Teacher sets up and moves the jars; spirit or digital thermometers; jars on a tray.", "Low"),
            ("Ingesting seeds or yeast mixtures", "Students", "Low", "Never taste; wash hands after the lesson.", "Low"),
        ],
        first_aid="Cuts from glass: clean and cover, report. Allergic reaction: follow the student's care plan and get first aid.",
        disposal="Seal used seeds in a bag and put in the general bin. Wash jars with hot soapy water.",
        alternative="Supplied results table, or a yeast, sugar and balloon set-up in a flexible bottle.",
    ),
    (7, 8): dict(
        hazards=[
            ("Ultraviolet light damaging eyes and skin", "Students, teacher", "Medium", "Use a low-power UVA (black light) lamp made for classroom use; never look into it; short exposure only; point it down at hands.", "Low"),
            ("Skin reaction to the fluorescent lotion", "Students", "Low", "Check for known skin allergies; small amount; wash off afterwards.", "Low"),
            ("Growing microbes from hands or surfaces", "Everyone", "High", "Not done. No culturing of microbes from hands or surfaces in class.", "Removed"),
            ("Wet floor near sinks", "Everyone", "Low", "Paper towels and a bin at each sink; mop spills.", "Low"),
        ],
        first_aid="Skin reaction: wash with soap and water and report. Eye discomfort after UV: report and get first aid.",
        disposal="Paper towels in the general bin.",
        alternative="Soap-and-water observation with glitter, or the HSE handwashing guide with supplied images.",
    ),
    (8, 2): dict(
        hazards=[
            ("Slips, trips and uneven ground outdoors", "Students", "Medium", "Walk the site beforehand; agree boundaries; suitable footwear; no running.", "Low"),
            ("Soil and plants: cuts, stings, animal waste, infection", "Students", "Medium", "Gloves for soil sampling; cover cuts; avoid nettles and animal waste; wash hands with soap after.", "Low"),
            ("Stings and allergies (bees, wasps, plants)", "Students", "Medium", "Check medical needs and bring any prescribed medication; know who carries it.", "Low"),
            ("Water, traffic or leaving the site", "Students", "Medium", "Use only checked areas within the school grounds; head counts; teacher can see every group.", "Low"),
            ("Soil pH kit chemicals", "Students", "Low", "Use as the kit directs; goggles if using indicator solution; never taste.", "Low"),
            ("Weather (cold, wet, sun)", "Everyone", "Low", "Check the forecast; have an indoor data option ready.", "Low"),
        ],
        first_aid="Cuts: clean with water and cover. Stings: follow first-aid procedure and any care plan. Bring the first-aid kit and a phone.",
        disposal="Return soil samples to where they came from. Used pH paper in the bin.",
        alternative="A 1–5 scored comparison for 'how damp' and 'how shaded', or the supplied data set.",
    ),
    (9, 4): dict(
        hazards=[
            ("Trolleys or cars rolling off the bench or ramp", "Students", "Medium", "Stopper or catch box at the end of the track; run on the floor where possible.", "Low"),
            ("Ramps falling or steep ramps sending objects too fast", "Students", "Medium", "Low angle only; support the ramp firmly with books or a clamp.", "Low"),
            ("Trip hazards from tracks, tape and bags on the floor", "Everyone", "Medium", "Clear the floor area; bags away; mark the track area.", "Low"),
            ("Phones used for video timing", "Students", "Low", "Follow the school phone policy; teacher device if needed.", "Low"),
        ],
        first_aid="Knocks or trapped fingers: cold compress and report.",
        disposal="None. Return equipment to its tray.",
        alternative="Stopwatch timing over marked 20 cm sections, or supplied video frames or data.",
    ),
}


def risk_body(u, l, colour, clean):
    c = l["card"]
    r = RISK[(u["n"], l["n"])]
    b = band(colour, "Unit %d · Lesson %d · %s" % (u["n"], l["n"], u["year"]), "Risk assessment: " + re.sub(r"\s*\(risk-assessed\)", "", task_name(c)), "Practical<br>risk assessment")
    b += '<p class="meta"><span><b>Lesson:</b> %s</span><span><b>Class:</b> __________</span><span><b>Date:</b> ____________</span><span><b>Room:</b> ________</span><span><b>Students:</b> ____</span></p>' % e(l["title"])
    b += '<div class="box care"><b>Why this practical needs extra care:</b> %s</div>' % e(clean(c.get("Care", "")))
    b += '<div class="two"><div class="box"><h3>Equipment and materials</h3><p>%s</p></div><div class="box"><h3>Preparation</h3><p>%s</p></div></div>' % (
        "<br>".join(e(clean(x)) for x in c.get("Equipment / materials", "").split("\n")), e(clean(c.get("Prepare beforehand", ""))))
    b += "<h2>Hazards and controls</h2><table><thead><tr><th>Hazard</th><th>Who is at risk</th><th>Risk before</th><th>Control measures</th><th>Risk after</th></tr></thead><tbody>"
    for h, who, before, ctl, after in r["hazards"]:
        b += '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (e(h), e(who), e(before), e(ctl), e(after))
    b += "</tbody></table>"
    b += '<p class="small">Risk ratings are a starting point (Low, Medium, High) for a class of up to 24 with one teacher. Change them for your room, your class and your equipment.</p>'
    b += '<div class="two"><div class="box"><h3>Emergency and first aid</h3><p>%s</p><p class="small">Know where the eyewash, first-aid kit, fire blanket and isolation switches are before the lesson.</p></div><div class="box"><h3>Clean-up and disposal</h3><p>%s</p></div></div>' % (e(r["first_aid"]), e(r["disposal"]))
    b += '<div class="box soft"><h3>If you cannot run it safely</h3><p>%s</p></div>' % e(r["alternative"])
    b += '<div class="box"><h3>Students with additional needs in this class</h3><div class="lines"><div></div><div></div></div></div>'
    b += '<div class="box"><h3>Checks before the lesson</h3><p><span class="tick"></span>Checked against the school safety statement and chemical procedures &nbsp; <span class="tick"></span>Safety data sheets read (if any chemicals) &nbsp; <span class="tick"></span>Equipment counted and checked &nbsp; <span class="tick"></span>Practical trialled</p>'
    b += '<p style="margin-top:8px">Assessed by: ______________________ &nbsp; Signed: ______________________ &nbsp; Date: __________ &nbsp; Review by: __________</p></div>'
    b += '<p class="small">A template to adapt, not a finished assessment. It does not replace your school\'s safety statement, chemical procedures or the Health and Safety Authority guidance for schools.</p>'
    return b


def risk_lessons(units):
    return [(u, l) for u in units for l in u["lessons"] if l["card"].get("Care") and (u["n"], l["n"]) in RISK]


# ---------------------------------------------------------------- CBA templates (planning only, no marking)
def lines(n):
    return '<div class="lines">%s</div>' % ("<div></div>" * n)


def eei_plan():
    b = band("#1f6f5c", "Classroom-Based Assessment 1 · 2nd Year", "Extended Experimental Investigation: my plan", "Student<br>planning template")
    b += '<p class="meta"><span>Name: ______________________________</span><span>Class: __________</span><span>Start date: ____________</span></p>'
    b += '<p class="small">Use this to plan and keep track of your own investigation. Your teacher can explain what the task needs and keep you on time, but the question, the plan and the work must be yours.</p>'
    for t, n, hint in [
        ("1. My question", 2, "What do I want to find out? It must be something I can test with an experiment in school."),
        ("2. Science behind it", 3, "What do I already know? What did I find out from research? List two sources."),
        ("3. My hypothesis", 2, "What do I think will happen, and why?"),
    ]:
        b += '<div class="box"><h3>%s</h3><p class="small">%s</p>%s</div>' % (e(t), e(hint), lines(n))
    b += '<div class="box"><h3>4. Variables</h3><table class="grid"><thead><tr><th style="width:32%">Type</th><th>My variable</th><th>How I will change, measure or keep it the same</th></tr></thead><tbody><tr><td>Independent (I change)</td><td></td><td></td></tr><tr><td>Dependent (I measure, with unit)</td><td></td><td></td></tr><tr><td>Controlled 1</td><td></td><td></td></tr><tr><td>Controlled 2</td><td></td><td></td></tr><tr><td>Controlled 3</td><td></td><td></td></tr></tbody></table></div>'
    b += '<div class="box"><h3>5. Equipment</h3>%s</div>' % lines(2)
    b += '<div class="box"><h3>6. Method (numbered steps)</h3><p class="small">Range of values, how many repeats, and how I will make the results reliable.</p>%s</div>' % lines(6)
    b += '<div class="box care" style="background:#fff7f5"><h3>7. Risks and how I will control them</h3><p class="small">Show this to your teacher before you start.</p>%s</div>' % lines(3)
    b += '<div class="box"><h3>8. How I will record and show my data</h3><p class="small">Draw the headings of your results table and name the graph you will draw.</p><div style="height:30mm"></div></div>'
    b += '<div class="pb"></div><h2>My progress log</h2><table class="grid"><thead><tr><th style="width:18%">Date</th><th>What I did today</th><th>What I will do next</th><th>Problems and how I solved them</th></tr></thead><tbody>' + "<tr><td></td><td></td><td></td><td></td></tr>" * 10 + "</tbody></table>"
    b += '<h2>Checklist before I hand up</h2>' + "".join('<p><span class="tick"></span>%s</p>' % e(x) for x in [
        "My question and hypothesis are clear.", "I explained the science behind my investigation and named my sources.", "I identified my variables and controlled them.",
        "My results table has headings and units.", "I drew a suitable graph.", "My conclusion uses my data as evidence.", "I evaluated my method and suggested improvements.",
        "I reflected on what I learned (use resource sheet R16).", "I chose a format for my report and checked it is complete."])
    return b


def ssi_plan():
    b = band("#4a3c8c", "Classroom-Based Assessment 2 · 3rd Year", "Science in Society Investigation: my plan", "Student<br>planning template")
    b += '<p class="meta"><span>Name: ______________________________</span><span>Class: __________</span><span>Start date: ____________</span></p>'
    b += '<p class="small">Use this to plan and keep track of your own research. Your teacher can explain what the task needs and keep you on time, but the topic, the research and the conclusions must be yours.</p>'
    for t, n, hint in [
        ("1. The issue I am investigating", 2, "A science-related issue that matters to society. Why did I choose it?"),
        ("2. My research questions", 3, "Two or three questions I will answer. At least one should be about the science, and one about the impact on people or the environment."),
        ("3. The science behind the issue", 3, "The key scientific ideas I need to understand."),
    ]:
        b += '<div class="box"><h3>%s</h3><p class="small">%s</p>%s</div>' % (e(t), e(hint), lines(n))
    b += '<div class="box"><h3>4. My sources</h3><p class="small">Check each one with the source-evaluation grid (resource sheet R7).</p><table class="grid"><thead><tr><th>Source (title, author or organisation, date, link)</th><th>Type</th><th>Fact or opinion?</th><th>How reliable? Why?</th></tr></thead><tbody>' + "<tr><td></td><td></td><td></td><td></td></tr>" * 6 + "</tbody></table></div>"
    b += '<div class="box"><h3>5. Different points of view</h3><table class="grid"><thead><tr><th>Who? (group or person)</th><th>What they claim</th><th>Evidence they give</th></tr></thead><tbody>' + "<tr><td></td><td></td><td></td></tr>" * 3 + "</tbody></table></div>"
    b += '<div class="pb"></div><div class="box"><h3>6. What the evidence shows</h3><p class="small">Separate scientific evidence from opinion. Where do reliable sources agree? Where do they disagree?</p>%s</div>' % lines(5)
    b += '<div class="box"><h3>7. My conclusion</h3><p class="small">Answer my research questions, using the evidence. What do I recommend, and why?</p>%s</div>' % lines(4)
    b += '<div class="box"><h3>8. How I will present it</h3><p>' + " &nbsp; ".join('<span class="tick"></span>%s' % x for x in ["Report", "Multimodal presentation", "Webpage", "Model with explanation", "Podcast", "Other: ________"]) + '</p><p class="small">Audience and why this format suits my findings:</p>%s</div>' % lines(2)
    b += '<h2>My progress log</h2><table class="grid"><thead><tr><th style="width:18%">Date</th><th>What I did today</th><th>What I will do next</th></tr></thead><tbody>' + "<tr><td></td><td></td><td></td></tr>" * 8 + "</tbody></table>"
    b += '<p class="small">After the CBA, complete the reflection in resource sheet R16.</p>'
    return b


TIMELINE_EEI = [
    ("Before", "Lead-in lessons", "Investigation skills from 1st and 2nd Year units (fair testing, variables, results tables, CER). Model an investigation from start to finish with the class."),
    ("Week 1", "Lessons 1–2", "Explain the task and what the Features of Quality look for, using NCCA annotated examples. Students choose a question and research the science behind it."),
    ("Week 1", "Lessons 3–4", "Students write a hypothesis, identify variables and plan the method and risk assessment. Teacher checks every plan for safety before practical work starts."),
    ("Week 2", "Lessons 5–8", "Students carry out the investigation, record raw data and repeat measurements. Teacher gives instructions at set points to keep students on time."),
    ("Week 3", "Lessons 9–10", "Students process data, draw graphs and write a conclusion using evidence, then evaluate the method."),
    ("Week 3", "Lessons 11–12", "Students complete the report in their chosen format and the reflection (R16)."),
    ("After", "Department", "Teachers judge the work against the descriptors and hold the SLAR meeting. Feedback to students."),
]
TIMELINE_SSI = [
    ("Before", "Lead-in lessons", "Source and research skills from 2nd Year Units 5 and 8, and 3rd Year Units 9–10, with Unit 10 Lesson 9 as direct preparation. Practise the source-evaluation grid (R7)."),
    ("Week 1", "Lessons 1–2", "Explain the task and what the Features of Quality look for, using NCCA annotated examples. Students choose an issue and write research questions."),
    ("Week 1", "Lessons 3–4", "Students research the science and record sources with a reliability check."),
    ("Week 2", "Lessons 5–8", "Students gather evidence and points of view, separate fact from opinion, and analyse secondary data."),
    ("Week 3", "Lessons 9–10", "Students reach evidence-based conclusions and recommendations."),
    ("Week 3", "Lessons 11–12", "Students prepare their presentation (report, multimodal, webpage, model or podcast) and complete the reflection (R16)."),
    ("After", "Department", "Teachers judge the work against the descriptors and hold the SLAR meeting. Feedback to students."),
]


def timeline_table(rows):
    return "<table><thead><tr><th>When</th><th>Lessons</th><th>What happens</th></tr></thead><tbody>%s</tbody></table>" % "".join(
        '<tr><td class="t">%s</td><td class="t">%s</td><td>%s</td></tr>' % (e(a), e(b_), e(c)) for a, b_, c in rows)


def timelines_doc():
    b = band("#173a24", "Classroom-Based Assessments · for teachers", "Sample three-week timelines", "Teacher<br>planning")
    b += '<p class="small">Each CBA runs over about three weeks of class time. These timelines assume four class periods a week. Adjust them to your timetable and to the dates in your school calendar.</p>'
    b += "<h2>CBA 1: Extended Experimental Investigation (2nd Year)</h2>" + timeline_table(TIMELINE_EEI)
    b += "<h2>CBA 2: Science in Society Investigation (3rd Year)</h2>" + timeline_table(TIMELINE_SSI)
    b += '<div class="box soft"><h3>Reasonable support</h3><ul><li>Clarify what the task requires.</li><li>Use the NCCA annotated examples to explain the Features of Quality.</li><li>Give instructions at set points to keep students on time.</li><li>Provide supports for students with special educational needs.</li></ul><p><b>Do not</b> give students the question, edit their drafts, or give so much guidance that the work is no longer theirs.</p></div>'
    return b


def tracker_doc():
    b = band("#173a24", "Classroom-Based Assessments · for teachers", "Class progress tracker", "Teacher<br>planning")
    b += '<p class="meta"><span>Class: __________</span><span>CBA: &nbsp;<span class="tick"></span>EEI &nbsp;<span class="tick"></span>SSI</span><span>Start: ____________</span><span>SLAR date: ____________</span></p>'
    b += '<p class="small">Tick each stage when the student reaches it. This is a progress record only: it is not for judging the work.</p>'
    heads = ["Student", "Question / issue chosen", "Plan or research questions", "Safety checked / sources logged", "Data or evidence gathered", "Conclusion written", "Presented", "Reflection (R16)"]
    b += '<table class="grid"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % ("".join("<th>%s</th>" % e(h) for h in heads), ("<tr>" + "<td></td>" * len(heads) + "</tr>") * 24)
    return b


CBA_DOCS = [
    ("eei-planning-template.pdf", "EEI student planning template", "🔬", "Question, hypothesis, variables, method, risks, progress log and checklist", eei_plan),
    ("ssi-planning-template.pdf", "SSI student planning template", "🌍", "Issue, research questions, sources, points of view, conclusion and format", ssi_plan),
    ("cba-timelines.pdf", "Sample three-week timelines", "🗓️", "Lesson-by-lesson plan for each CBA, with reasonable support", timelines_doc),
    ("cba-class-tracker.pdf", "Class progress tracker", "✅", "One sheet per class to track each stage (progress only)", tracker_doc),
]


# ---------------------------------------------------------------- build everything here
def make(units, metas, clean):
    """Draw all extra PDFs. Returns ({(unit, lesson): {...paths}}, [cba docs], jobs drawn)."""
    chapters = resources.load_jc()
    jobs, info = [], {}
    for u in units:
        colour = metas[u["n"]][1]
        d = os.path.join(resources.OUT, "files", "unit-%02d" % u["n"])
        os.makedirs(d, exist_ok=True)
        for l in u["lessons"]:
            sp = os.path.join(d, "L%02d-student-sheet-support.pdf" % l["n"])
            xp = os.path.join(d, "L%02d-student-sheet-stretch.pdf" % l["n"])
            jobs.append((doc("Support sheet: %s" % l["title"], colour, support_body(u, l, colour, clean, chapters), "Unit %d · Lesson %d · Support sheet" % (u["n"], l["n"])), sp))
            jobs.append((doc("Stretch sheet: %s" % l["title"], colour, stretch_body(u, l, colour, clean), "Unit %d · Lesson %d · Stretch sheet" % (u["n"], l["n"])), xp))
            info[(u["n"], l["n"])] = {"support": sp, "stretch": xp}
    for u, l in risk_lessons(units):
        colour = metas[u["n"]][1]
        rp = os.path.join(resources.OUT, "files", "unit-%02d" % u["n"], "L%02d-risk-assessment.pdf" % l["n"])
        jobs.append((doc("Risk assessment: %s" % l["title"], colour, risk_body(u, l, colour, clean), "Unit %d · Lesson %d · Risk assessment" % (u["n"], l["n"])), rp))
        info[(u["n"], l["n"])]["risk"] = rp
    cd = os.path.join(resources.OUT, "files", "cba")
    os.makedirs(cd, exist_ok=True)
    cba = []
    for fn, t, ic, sub, f in CBA_DOCS:
        p = os.path.join(cd, fn)
        jobs.append((doc(t, "#173a24", f(), "CBA · " + t), p))
        cba.append((p, t, ic, sub))
    n = resources.render(jobs)
    return info, cba, n
