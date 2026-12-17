"""Chapter 1: The Nature of Science. Content follows the FIOS Chapter 1 revision notes."""
import numpy as np
from art import *

RES = ["FIOS Chapter 1 Revision Notes (PDF)", "FIOS Chapter 1 Keywords and Definitions (PDF)"]

def art():
    # scientific method cycle
    f, ax = blank(8, 6.4, (-0.7, 10.7), (0, 8))
    steps = ["Ask a\nquestion", "Observe and\nmeasure", "Hypothesis and\nprediction", "Experiment and\ncollect data", "Analyse and\nconclude", "Evaluate\nand share"]
    import math
    pts, patches = [], []
    for i, t in enumerate(steps):
        an = math.pi / 2 - i * 2 * math.pi / 6
        x, y = 5 + 3.6 * math.cos(an), 4 + 3.0 * math.sin(an); pts.append((x, y))
        p = FancyBboxPatch((x - 1.9, y - 0.68), 3.8, 1.36, boxstyle="round,pad=0,rounding_size=0.25", fc=["#FFF6DA", "#EEF3FA"][i % 2], ec=[GOLD, BLUE][i % 2], lw=2, zorder=3)
        ax.add_patch(p); patches.append(p)
        ax.text(x, y, t, ha="center", va="center", fontsize=16, fontweight="bold", color=INK, zorder=4)
    for i in range(6):
        ax.add_patch(FancyArrowPatch(pts[i], pts[(i + 1) % 6], patchA=patches[i], patchB=patches[(i + 1) % 6], arrowstyle="-|>", mutation_scale=22,
                                     color=MUTE, lw=2.4, connectionstyle="arc3,rad=-0.25", shrinkA=4, shrinkB=4, zorder=2))
    ax.text(5, 4, "The\nscientific\nmethod", ha="center", va="center", fontsize=21, color=NAVY, fontweight="bold")
    save(f, "ch01_method.png")

    # accuracy and precision targets
    rng = np.random.default_rng(4)
    f, axs = plt.subplots(1, 4, figsize=(14, 4.4), dpi=150); f.patch.set_alpha(0)
    cases = [("Accurate and\nprecise", (0, 0), .12), ("Precise, not\naccurate", (.9, .75), .12), ("Accurate, not\nprecise", (0, 0), .7), ("Neither", (.9, -.6), .7)]
    for ax, (t, c, s) in zip(axs, cases):
        for r, col in ((2, "#EEF3FA"), (1.5, "white"), (1, "#EEF3FA"), (.5, "white"), (.2, GOLD)):
            ax.add_patch(Circle((0, 0), r, fc=col, ec=BLUE, lw=1.5))
        pts = rng.normal(c, s, (7, 2))
        ax.plot(pts[:, 0], pts[:, 1], "o", color=RED, ms=9, mec="white", mew=1.2)
        ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(t, fontsize=16, color=INK, fontweight="bold")
    save(f, "ch01_targets.png")

    # parallax at a metre stick
    f, ax = blank(8, 4.6, (0, 10), (0, 5.6))
    ax.add_patch(Rectangle((1, 1.2), 8, 0.6, fc="#F3E3B5", ec=INK, lw=1.5))
    for k in range(0, 41):
        x = 1 + k * 0.2; ax.plot([x, x], [1.8, 1.8 - (0.35 if k % 5 == 0 else 0.18)], color=INK, lw=1)
    ax.add_patch(Rectangle((4.0, 2.05), 2.2, 0.35, fc=BLUE, ec=INK)); ax.text(5.1, 2.65, "object", ha="center", color=BLUE, fontsize=17)
    for (ex, col, lab) in ((6.2, GREEN, "eye directly above:\ncorrect reading"), (8.6, RED, "eye to one side:\nparallax error")):
        ax.add_patch(Circle((ex, 4.9), 0.28, fc="white", ec=col, lw=2)); ax.add_patch(Circle((ex, 4.9), 0.1, fc=col))
        ax.plot([ex, 6.2 if ex == 6.2 else 5.6], [4.6, 1.8], color=col, lw=2, ls="--")
        ax.text(ex + (0.45 if ex > 7 else -0.45), 4.85, lab, ha="left" if ex > 7 else "right", va="center", fontsize=16, color=col)
    save(f, "ch01_parallax.png")

L1 = dict(
    title="How science works",
    spec=["Unifying strand: Scientific knowledge", "Unifying strand: Science in society", "Unifying strand: Modelling in Physics"],
    intentions=["Describe the steps of the scientific method", "Explain what a hypothesis and a model are",
                "Explain why scientists need clear communication, international conventions and peer review",
                "Tell the difference between repeatable and reproducible results", "Give benefits of science and ethical issues it raises"],
    prior="Junior Cycle Science: planning a fair test, variables, and writing a conclusion.",
    starter=[("Name the variable you change on purpose in an experiment.", "The independent variable"),
             ("Name the variable you measure.", "The dependent variable"),
             ("Why do we keep other variables the same?", "To make it a fair test, so only the independent variable affects the result"),
             ("What is a prediction?", "A statement of what you expect to happen, before you test it")],
    blocks=[
        dict(k="image", t="The scientific method", img="ch01_method.png", m=8, cap="It is a cycle: evaluating results often leads to a new question.",
             note="Walk round the cycle with an everyday example, such as: does the length of a pendulum affect how long it takes to swing?",
             plan="Talk through the scientific method cycle using a familiar example (pendulum length and swing time)."),
        dict(k="concept", t="Hypothesis, prediction and model", m=8,
             pts=["A hypothesis is a possible explanation that can be tested by experiment",
                  "A prediction says what should happen if the hypothesis is right",
                  "A model is a simplified (idealised) representation, such as a ray of light drawn as a straight line",
                  "Models are based on assumptions, can be improved with new data, and are used to predict behaviour"],
             note="Ask: what model of light do we use when we draw ray diagrams? What does it leave out?",
             plan="Define hypothesis, prediction and model. Discuss the ray model of light as an example of a simplified model."),
        dict(k="define", t="What scientists need to do", m=10, items=[
            ("Clear communication", "Share findings so scientists around the world can understand and use them"),
            ("International conventions", "Everyone uses the same systems, such as SI units, so results can be compared"),
            ("Peer review", "Other scientists in the same area check the research before it is published"),
            ("Repeatability", "The same person, using the same method, gets the same results"),
            ("Reproducibility", "Different scientists in different labs follow the same method and get the same results")],
             plan="Teach the five requirements for practising scientists. Students copy the definitions of repeatability and reproducibility."),
        dict(k="check", t="Repeatable or reproducible?", m=6, qs=[
            ("A student measures the boiling point of water three times and gets 99 °C each time.", "Repeatable"),
            ("A lab in Japan gets the same result as a lab in Cork using the same method.", "Reproducible"),
            ("Why do journals use peer review?", "So mistakes and false claims are caught before results are published"),
            ("Why do all countries use SI units?", "So results from different countries can be compared")]),
        dict(k="task", t="Science and society: think, pair, share", m=12, pts=[
            "Benefits: list three ways physics has improved medicine (for example X-rays, MRI, ultrasound, radiation therapy).",
            "Ethical issues: choose one of sustainability, privacy and surveillance, or the accuracy of scientific results.",
            "With a partner, write one example of where that issue arises, and one question a scientist should ask before going ahead.",
            "Be ready to share your example with the class."],
             note="Take two or three examples from pairs. Steer towards real technologies: phone tracking, CCTV, energy use of data centres.",
             plan="Pairs list benefits of physics in medicine and discuss one ethical issue (sustainability, privacy and surveillance, accuracy of results); share back."),
        dict(k="concept", t="Summary", kick="Pull it together", m=4, pts=[
            "Science follows a cycle: question, observe, hypothesis, experiment, analyse, evaluate and share",
            "Models simplify reality and are improved when new data appears",
            "Communication, conventions and peer review let scientists trust and build on each other's work",
            "Repeatable: same person, same results. Reproducible: different labs, same results"],
             plan="Recap the key points of the lesson.")],
    exit=[("Put these in order: analyse data, form a hypothesis, ask a question, carry out an experiment.", "Ask a question, form a hypothesis, carry out an experiment, analyse data"),
          ("What is peer review?", "Other scientists in the same field check research before it is published"),
          ("Give one ethical issue raised by science.", "Any one: sustainability; privacy and surveillance; accuracy of scientific results")],
    homework="Read section 1.1 of the FIOS Chapter 1 Revision Notes and learn the definitions of repeatability and reproducibility.",
    resources=RES + ["Mini-whiteboards (optional)"],
    support="Give students a list of the six method steps on cards to put in order before the diagram is shown.",
    stretch="Ask students to explain why a result that is repeatable might still not be reproducible.",
    misconceptions=["Thinking a hypothesis is just a guess: it must be testable.", "Mixing up repeatable (same person) and reproducible (different labs)."],
)

L2 = dict(
    title="Errors, accuracy and precision",
    spec=["Unifying strand: Investigating in science"],
    intentions=["Explain the difference between systematic and random error", "Give examples of each type of error",
                "Explain how each type of error can be reduced", "Tell the difference between accuracy and precision",
                "Calculate error and percentage error"],
    prior="Lesson 1 (the scientific method). Reading scales on a metre stick and a balance.",
    starter=[("What are the steps of the scientific method?", "Question, observe, hypothesis, experiment, analyse, evaluate and share"),
             ("What is a model?", "A simplified representation of something real"),
             ("What does reproducible mean?", "Different scientists in different labs get the same results using the same method"),
             ("What is the smallest division on a metre stick?", "1 mm")],
    blocks=[
        dict(k="concept", t="Every measurement has some error", m=5, pts=[
            "Error can come from the instrument, the person using it, or the design of the experiment",
            "We cannot remove all error, but we can reduce it",
            "There are two types: systematic error and random error"],
             plan="Introduce sources of error: instrument, person, design."),
        dict(k="table", t="Systematic and random error", m=10, w=[2.6, 4.75, 4.75],
             head=["", "Systematic error", "Random error"],
             rows=[["What it does", "Always too high or always too low", "Varies both ways around the true value"],
                   ["Affects", "Accuracy", "Precision"],
                   ["Fixed by repeating?", "No", "Yes: repeat and average"],
                   ["Example", "A balance reads 0.05 g when empty", "Reaction time starting and stopping a stopwatch"],
                   ["Reduce it by", "Calibrating instruments; correct procedure", "Several readings and averaging; using a graph"]],
             note="Emphasise the most common exam mistake: repeating readings does NOT remove a systematic error.",
             plan="Teach systematic and random error using the comparison table; students copy it."),
        dict(k="image", t="Parallax error", img="ch01_parallax.png", m=4, cap="Read a scale with your eye directly above the mark. Always reading from the same wrong angle gives a systematic error.",
             plan="Demonstrate parallax with a metre stick at the front of the room."),
        dict(k="image", t="Accuracy and precision", img="ch01_targets.png", m=6,
             cap="Accuracy: how close to the true value. Precision: how close repeated readings are to each other.",
             note="Ask students which target matches a balance that always reads 0.05 g too high (precise, not accurate).",
             plan="Use the four targets to define accuracy and precision; link back to the two types of error."),
        dict(k="formula", t="Error and percentage error", m=4, f="% error = (error ÷ true value) × 100",
             where=[("error", "true value − estimate", "")],
             pts=["If the true value is not known: % error = (estimated error ÷ measured value) × 100",
                  "Estimated error is usually half the smallest division: 0.5 mm on a metre stick"],
             plan="Give the error and percentage error formulae, including the version used when the true value is unknown."),
        dict(k="example", t="Percentage error", m=5, q="The true length of a bench is 95.25 cm. A student measures 95.22 cm. Find the error and the percentage error.",
             steps=["Error = true value − estimate = 95.25 − 95.22 = 0.03 cm", "% error = (0.03 ÷ 95.25) × 100"], ans="0.03 cm; 0.03%",
             plan="Model the worked example on the board."),
        dict(k="check", t="Random or systematic?", m=14, qs=[
            ("An ammeter reads 0.1 A when no current flows.", "Systematic (zero error)"),
            ("A student starts the stopwatch a little early some times and a little late other times.", "Random"),
            ("Heat escapes to the room in a specific heat capacity experiment, so the answer is always too big.", "Systematic (design)"),
            ("A balance reading changes because of air currents.", "Random"),
            ("A ruler is 100.0 cm long. A student reads 99.5 cm. What is the percentage error?", "0.5 ÷ 100.0 × 100 = 0.5%")],
             plan="Students classify errors and calculate a percentage error, then go through the answers. If time allows, start the FIOS Student Worksheet.")],
    exit=[("Which type of error is reduced by taking an average?", "Random error"),
          ("A set of readings is close together but far from the true value. Accurate, precise, or both?", "Precise but not accurate"),
          ("True value 20.0 s, measured 19.0 s. Percentage error?", "1.0 ÷ 20.0 × 100 = 5%")],
    homework="Complete the error questions on the FIOS Chapter 1 Student Worksheet.",
    resources=RES + ["FIOS Chapter 1 Student Worksheet (PDF)", "Metre stick for the parallax demonstration"],
    support="Give a partly filled-in error table and a sentence starter: 'This is systematic because the reading is always…'.",
    stretch="Explain why a set of readings could be precise but not accurate, using the idea of a zero error.",
    misconceptions=["Saying that repeating readings removes a systematic error.", "Mixing up accuracy and precision.",
                    "Putting the measured value on the bottom of the percentage error when the true value is known."],
)

L3 = dict(
    title="SI units and prefixes",
    spec=["Unifying strand: Unit analysis"],
    intentions=["Define a physical quantity and a unit", "Name the seven SI base quantities and their units",
                "Write derived units in terms of base units", "Use prefixes from tera to atto to convert to SI units"],
    prior="Lesson 2. Powers of ten from maths.",
    starter=[("Which type of error is reduced by averaging?", "Random error"),
             ("What is the difference between accuracy and precision?", "Accuracy: close to the true value. Precision: readings close to each other"),
             ("What is 10³?", "1000"),
             ("What is 10⁻²?", "0.01")],
    blocks=[
        dict(k="concept", t="Physical quantities and units", m=5, pts=[
            "A physical quantity is any property of matter that can be measured, such as temperature, time or current",
            "To measure it, we compare it with a standard amount of the same quantity, called a unit",
            "Magnitude: the number multiplied by the unit, for example 5 m",
            "In 1960 scientists agreed to use the International System of Units (SI)"],
             plan="Define physical quantity, unit and magnitude; introduce SI."),
        dict(k="table", t="The seven SI base units", m=8, w=[4.2, 2.0, 3.7, 2.2],
             head=["Base quantity", "Symbol", "SI base unit", "Unit symbol"],
             rows=[["length", "l", "metre", "m"], ["time", "t", "second", "s"], ["mass", "m", "kilogram", "kg"],
                   ["electric current", "I", "ampere", "A"], ["temperature", "T", "kelvin", "K"],
                   ["amount of substance", "n", "mole", "mol"], ["luminous intensity", "Iv", "candela", "cd"]],
             plan="Students copy the seven base quantities and units."),
        dict(k="concept", t="Derived units", m=7, pts=[
            "Derived units are products or quotients of base units",
            "speed = distance ÷ time, so its unit is m ÷ s = m s⁻¹",
            "force: newton, N = kg m s⁻²;  energy: joule, J = kg m² s⁻²",
            "Units named after scientists: the symbol has a capital (N, J, W) but the name does not (newton, joule, watt)",
            "Leave a space between number and unit (5 m) and between units (kg m⁻³)"],
             plan="Explain derived units with speed, force and energy; stress the conventions for writing units."),
        dict(k="table", t="Prefixes", m=6, w=[2.0, 1.4, 2.65, 2.0, 1.4, 2.65],
             head=["Prefix", "Symbol", "Factor", "Prefix", "Symbol", "Factor"],
             rows=[["tera", "T", "10¹²", "centi", "c", "10⁻²"], ["giga", "G", "10⁹", "milli", "m", "10⁻³"],
                   ["mega", "M", "10⁶", "micro", "μ", "10⁻⁶"], ["kilo", "k", "10³", "nano", "n", "10⁻⁹"],
                   ["", "", "", "pico", "p", "10⁻¹²"], ["", "", "", "femto", "f", "10⁻¹⁵"], ["", "", "", "atto", "a", "10⁻¹⁸"]],
             plan="Go through the prefix table. Point out case matters: M (mega) and m (milli)."),
        dict(k="example", t="Converting to SI units", m=5, q="Convert to SI units: (a) 12 mm  (b) 400 mJ  (c) 7 MW  (d) 1 cm³",
             steps=["12 mm = 12 × 10⁻³ m = 0.012 m", "400 mJ = 400 × 10⁻³ J = 0.4 J", "7 MW = 7 × 10⁶ W",
                    "1 m³ = 100 × 100 × 100 cm³ = 10⁶ cm³, so 1 cm³ = 10⁻⁶ m³"], ans="0.012 m; 0.4 J; 7 × 10⁶ W; 10⁻⁶ m³",
             plan="Model the conversions, taking extra care with the cm³ to m³ conversion."),
        dict(k="check", t="Convert these", m=17, qs=[
            ("250 g in kg", "0.25 kg"), ("3.5 km in m", "3500 m (3.5 × 10³ m)"), ("20 kW in W", "20 000 W (2 × 10⁴ W)"),
            ("450 nm in m", "4.5 × 10⁻⁷ m"), ("8 μC in C", "8 × 10⁻⁶ C"), ("50 cm³ in m³", "5 × 10⁻⁵ m³")],
             plan="Independent practice converting to SI units; self-mark using the answer slide.")],
    exit=[("Name four of the seven SI base units.", "Any four: metre, second, kilogram, ampere, kelvin, mole, candela"),
          ("Write the unit of speed in base units.", "m s⁻¹"),
          ("Convert 5 mA to amperes.", "5 × 10⁻³ A = 0.005 A")],
    homework="Learn the seven base units and the prefix table. Complete the units questions on the FIOS Chapter 1 Student Worksheet.",
    resources=RES + ["FIOS Chapter 1 Student Worksheet (PDF)", "FIOS Chapter 1 Flashcards (print and cut)"],
    support="Give students a printed prefix table to use during the practice questions.",
    stretch="Write the pascal and the watt in base units (Pa = kg m⁻¹ s⁻², W = kg m² s⁻³).",
    misconceptions=["Writing capital letters for unit names (Newton instead of newton).", "Confusing M (mega) with m (milli).",
                    "Converting cm³ to m³ by dividing by 100 instead of 10⁶."],
)

L4 = dict(
    title="Scientific notation, significant figures and unit analysis",
    spec=["Unifying strand: Unit analysis", "Unifying strand: Modelling in Physics"],
    intentions=["Write numbers in scientific notation", "Count significant figures and round to a given number of them",
                "Apply the rules for rounding when adding, subtracting, multiplying and dividing",
                "Use units to check whether an equation or answer makes sense"],
    prior="Lesson 3: SI units and prefixes.",
    starter=[("Convert 3 km to metres.", "3000 m"), ("What does the prefix μ mean?", "micro, × 10⁻⁶"),
             ("Name the SI unit of temperature.", "kelvin (K)"), ("Write the newton in base units.", "kg m s⁻²")],
    blocks=[
        dict(k="concept", t="Scientific notation", m=6, pts=[
            "Write a number as a × 10ⁿ, where a is between 1 and 10 and n is a whole number",
            "Mass of the Sun = 1.989 × 10³⁰ kg",
            "Diameter of a proton = 1 × 10⁻¹⁵ m",
            "The order of magnitude is the power of ten, n"],
             plan="Teach scientific notation and order of magnitude."),
        dict(k="concept", t="Significant figures", m=8, pts=[
            "Count from the first non-zero digit: 0.02959 has 4 significant figures",
            "The last digit of a measurement is an estimate but still counts: 16.72 cm has 4",
            "23 kg = 2.3 × 10⁴ g (2 s.f.), but 23.0 kg = 2.30 × 10⁴ g (3 s.f.)",
            "Rounding 9548: to 1 s.f. 10 000; to 2 s.f. 9500; to 3 s.f. 9550"],
             plan="Teach counting and rounding significant figures."),
        dict(k="concept", t="Rules for calculations", m=6, pts=[
            "Add or subtract: round to the same place value as the least precise number. 16.4 m + 2.25 m = 18.65 m ≈ 18.7 m",
            "Multiply or divide: round to the fewest significant figures in the data. 5.62 × 0.40 = 2.248 ≈ 2.2",
            "67.6 × 4.9 = 331.24 ≈ 330"],
             plan="Teach the two rounding rules with the examples."),
        dict(k="concept", t="Unit analysis", m=8, pts=[
            "You can only add or subtract quantities with the same units",
            "Every term in an equation must have the same units",
            "Example: in v = u + at, the units of at are m s⁻² × s = m s⁻¹, the same as v and u",
            "Dimensionless quantities have no unit, because they are a ratio of two quantities with the same unit: refractive index, number of turns"],
             note="Show the v = u + at check step by step. Students will meet this equation in Chapter 6.",
             plan="Teach unit analysis, using v = u + at as a worked check."),
        dict(k="check", t="Practice", m=20, qs=[
            ("Write 0.000 52 m in scientific notation.", "5.2 × 10⁻⁴ m"),
            ("How many significant figures in 0.0405?", "3"),
            ("Round 0.01946 to 2 significant figures.", "0.019"),
            ("12.11 m + 0.3 m = ?", "12.4 m (one decimal place)"),
            ("3.2 × 4.567 = ?", "15 (2 s.f.)"),
            ("Show that F = ma has the same units on both sides.", "kg × m s⁻² = kg m s⁻² = N")],
             plan="Practice questions; self-mark. Fast finishers start the FIOS Chapter 1 Chapter Test.")],
    exit=[("Write 45 000 000 in scientific notation.", "4.5 × 10⁷"),
          ("Round 2.4682 to 3 significant figures.", "2.47"),
          ("Can you add 5 m to 3 s? Why?", "No: you can only add quantities with the same units")],
    homework="Complete the FIOS Chapter 1 Chapter Test to finish the chapter.",
    resources=RES + ["FIOS Chapter 1 Worked Examples (PDF)", "FIOS Chapter 1 Chapter Test (PDF)"],
    support="Give a place-value grid for counting significant figures.",
    stretch="Use unit analysis to find the units of k in F = kx (N m⁻¹).",
    misconceptions=["Counting leading zeros as significant.", "Rounding a multiplication answer to decimal places instead of significant figures."],
)

CH = dict(n=1, title="The Nature of Science",
          spec=["Unifying strand: Scientific knowledge", "Unifying strand: Investigating in science", "Unifying strand: Science in society",
                "Unifying strand: Modelling in Physics", "Unifying strand: Unit analysis"],
          lessons=[L1, L2, L3, L4])
