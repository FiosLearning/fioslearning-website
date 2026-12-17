"""Chapter 22: Resistance. Content follows the FIOS Chapter 22 revision notes and Experiments 18, 20, 21 and 22."""
import numpy as np
from circuits import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 22 Revision Notes (PDF)", "FIOS Chapter 22 Keywords and Definitions (PDF)"]
S3 = "Strand 3.3: Electric circuits"
X = {n: [s for s in [xspec(n)] if s] for n in (18, 20, 21, 22)}

def two(name, a, b):
    f, axs = plt.subplots(1, 2, figsize=(11, 4.4), dpi=150); f.patch.set_alpha(0)
    for ax, (xl, yl, fn, t) in zip(axs, (a, b)):
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
        ax.set_xlabel(xl, fontsize=14); ax.set_ylabel(yl, fontsize=14); ax.set_title(t, fontsize=15, color=INK, fontweight="bold")
        fn(ax)
    save(f, name)

def art():
    x = np.linspace(0, 1, 100)
    two("ch22_iv.png", ("I (A)", "V (V)", lambda ax: (ax.plot(x, x, color=BLUE, lw=3), ax.set_xlim(0, 1.05), ax.set_ylim(0, 1.05)), "Expected: resistor (Experiment 18)"),
        ("V (V)", "I (A)", lambda ax: (ax.plot(x, np.sqrt(x) * 0.9, color=RED, lw=3), ax.set_xlim(0, 1.05), ax.set_ylim(0, 1.05)), "Expected: filament bulb (Experiment 20)"))
    t = np.linspace(0, 100, 100)
    two("ch22_rtemp.png", ("θ (°C)", "R (Ω)", lambda ax: (ax.plot(t, 10 + 0.039 * t, color=BLUE, lw=3), ax.set_xlim(0, 105), ax.set_ylim(0, 15)), "Expected: metal (copper coil)"),
        ("θ (°C)", "R (Ω)", lambda ax: (ax.plot(t, 1600 * np.exp(-0.0576 * t), color=RED, lw=3), ax.set_xlim(0, 105), ax.set_ylim(0, 1700)), "Expected: NTC thermistor"))
    f, ax = blank(7, 4.0, (0, 10), (0, 5.2))
    wire(ax, [(1.5, 4.4), (8.5, 4.4), (8.5, 1.2), (1.5, 1.2), (1.5, 4.4)]); cell(ax, 5, 4.4, label=None); ax.text(5.6, 4.6, "12 V", fontsize=14)
    resistor(ax, 3.5, 1.2, label="R₁ = 4 Ω"); resistor(ax, 6.5, 1.2, label="R₂ = 2 Ω")
    ax.text(3.5, 0.45, "V₁ = 8.0 V", ha="center", fontsize=14, color=GREEN); ax.text(6.5, 0.45, "V₂ = 4.0 V", ha="center", fontsize=14, color=GREEN)
    ax.text(5, 3.0, "I = 12 ÷ (4 + 2) = 2.0 A", ha="center", fontsize=14, color=RED)
    save(f, "ch22_divider.png")

L1 = dict(
    title="Resistance and Ohm's law",
    spec=[S3],
    intentions=["Define resistance and the ohm", "Use R = V ÷ I", "Describe fixed and variable resistors and how to measure resistance", "State Ohm's law and define an ohmic conductor"],
    prior="Chapters 20 and 21: current, p.d., ammeters and voltmeters.",
    starter=[("How is a voltmeter connected?", "In parallel"), ("How is an ammeter connected?", "In series"), ("P = VI: 12 V, 2 A?", "24 W"), ("500 mA in A?", "0.5 A")],
    blocks=[
        dict(k="define", t="Resistance", m=6, items=[("Resistance", "Opposition to the flow of charge. A scalar; unit the ohm (Ω)"),
                                                     ("The ohm", "A conductor has resistance 1 Ω if 1 V across it drives a current of 1 A"), ("Formula", "R = V ÷ I")],
             plan="Define resistance and the ohm."),
        dict(k="example", t="Resistance", m=4, q="12 V across a conductor drives a current of 0.50 A. Find its resistance.", steps=["R = V ÷ I = 12 ÷ 0.50"], ans="24 Ω", plan="Worked example."),
        dict(k="concept", t="Measuring and varying resistance", m=7, pts=["Ammeter and voltmeter: measure V and I, then R = V ÷ I", "An ohmmeter (on a multimeter) reads resistance directly",
                                                                         "A rheostat has a sliding contact: more wire in the circuit, more resistance, less current, dimmer bulb"],
             note="Show a rheostat dimming a bulb, then measure a resistor with a multimeter.", plan="Measuring resistance; rheostat demonstration."),
        dict(k="concept", t="Ohm's law", m=6, pts=["For metals at constant temperature, current is directly proportional to p.d.: V ∝ I", "So V ÷ I is constant: the resistance",
                                                  "Conductors that obey this are ohmic conductors (Ohm, 1827)"],
             plan="Ohm's law and ohmic conductors."),
        dict(k="check", t="Practice", m=25, qs=[("A lamp draws 0.50 A on 230 V. Resistance?", "460 Ω"), ("What current flows through 20 Ω with 6.0 V across it?", "0.30 A"),
                                                ("What p.d. drives 2.0 A through 15 Ω?", "30 V"), ("What does moving the rheostat to add more wire do to the current?", "Decreases it"),
                                                ("State Ohm's law.", "For a metal at constant temperature, the current is directly proportional to the p.d.")],
             plan="Practice questions.")],
    exit=[("R = V ÷ I: 9 V, 3 A?", "3 Ω"), ("Unit of resistance?", "Ohm (Ω)"), ("Condition for Ohm's law?", "Constant temperature")],
    homework="Resistance questions on the FIOS Chapter 22 Student Worksheet.",
    resources=RES + ["Rheostat, bulb, power supply, multimeter, resistors", "FIOS Chapter 22 Student Worksheet (PDF)"],
    support="Give a formula triangle for V = IR.",
    stretch="Explain why a filament bulb is not an ohmic conductor.",
    misconceptions=["Forgetting the constant temperature condition."],
)

L2 = dict(
    title="Experiments 18 and 20: Ohm's law and a filament bulb",
    spec=[S3] + X[18] + X[20],
    intentions=["Verify Ohm's law for a metallic conductor", "Find the current–voltage characteristic of a filament bulb", "Explain the shape of each graph"],
    prior="Lesson 1.",
    starter=[("State Ohm's law.", "V ∝ I at constant temperature"), ("R = V ÷ I: 6 V, 0.06 A?", "100 Ω"), ("What does a straight line through the origin show?", "Direct proportion"),
             ("What is the slope of V against I?", "The resistance")],
    blocks=[
        dict(k="image", t="What to expect", img="ch22_iv.png", m=4, cap="Resistor: straight line through the origin. Bulb: a curve that flattens as the filament heats and R rises.",
             plan="Expected graph shapes."),
        labfrom(18, 20, plan="Experiment 18: groups vary the p.d. across a resistor, record V and I, and plot V against I."),
        labfrom(20, 18, plan="Experiment 20: groups swap the resistor for a filament bulb and plot I against V."),
        dict(k="check", t="Discussion", m=6, qs=[("Why is the bulb graph curved?", "The filament heats up, so its resistance increases"),
                                                 ("Why start from the lowest current?", "To limit heating of the resistor"),
                                                 ("A 12 V, 24 W bulb draws 2.0 A at 12 V. Hot resistance?", "6 Ω")],
             plan="Compare graphs; discussion.")],
    exit=[("What graph verifies Ohm's law?", "V against I: a straight line through the origin"), ("Is a filament bulb ohmic?", "No: its resistance rises as it heats"),
          ("What is the slope of the V–I graph?", "R")],
    homework="Write up Experiments 18 and 20.",
    resources=RES + ["Variable power supply, resistor of about 100 Ω, 12 V filament lamp, ammeter, voltmeter, leads", "FIOS Experiment lab: Experiments 18 and 20"],
    support="Give a results table with V, I and V ÷ I columns.",
    stretch="Find the resistance of the bulb at three voltages and describe the trend.",
    misconceptions=["Plotting the axes the wrong way round for each experiment's instructions."],
    safety="Do not exceed the lamp rating; the bulb gets hot.",
)

L3 = dict(
    title="Resistors in series and parallel",
    spec=[S3] + X[22],
    intentions=["Use R = R₁ + R₂ + … for series", "Use 1/R = 1/R₁ + 1/R₂ + … for parallel", "HL: derive both formulae", "Verify them by experiment"],
    prior="Lesson 1; Chapters 20 and 21 (series and parallel current and voltage).",
    starter=[("Current in series?", "The same everywhere"), ("Voltage in parallel?", "The same across each branch"), ("1/6 + 1/3 = ?", "1/2"), ("R = V ÷ I: 12 V, 4 A?", "3 Ω")],
    blocks=[
        dict(k="table", t="Combining resistors", m=5, w=[2.4, 4.85, 4.85], head=["", "Series", "Parallel"],
             rows=[["Formula", "R = R₁ + R₂ + R₃", "1/R = 1/R₁ + 1/R₂ + 1/R₃"], ["Same for each", "Current I", "Voltage V"],
                   ["Example", "4 Ω + 6 Ω + 10 Ω = 20 Ω", "6 Ω and 3 Ω: 1/R = 1/2, so R = 2.0 Ω"]],
             note="Parallel total is always smaller than the smallest resistor. Two identical resistors in parallel: half of one.", plan="Series and parallel formulae."),
        dict(k="concept", t="HL: derivations", m=5, pts=["Series: V = V₁ + V₂ + V₃ = IR₁ + IR₂ + IR₃ = I(R₁ + R₂ + R₃); compare with V = IR",
                                                        "Parallel: I = I₁ + I₂ + I₃ = V/R₁ + V/R₂ + V/R₃; compare with I = V/R"],
             plan="HL derivations."),
        labfrom(22, 26, plan="Experiment 22: groups measure single resistors and series and parallel combinations with a multimeter and compare with calculated values."),
        dict(k="check", t="Practice", m=12, qs=[("12 Ω and 4 Ω in parallel?", "3 Ω"), ("Three 6 Ω resistors in parallel?", "2 Ω"),
                                                ("4 Ω in series with (6 Ω and 3 Ω in parallel)?", "6 Ω"), ("Most common mistake with parallel?", "Forgetting to invert 1/R")],
             plan="Practice questions.")],
    exit=[("10 Ω and 10 Ω in parallel?", "5 Ω"), ("2 Ω, 3 Ω, 5 Ω in series?", "10 Ω"), ("Parallel total compared with smallest resistor?", "Smaller")],
    homework="Combination questions in the FIOS Chapter 22 Worked Examples; write up Experiment 22.",
    resources=RES + ["Resistors (e.g. 100 Ω, 200 Ω, 300 Ω), multimeter, leads", "FIOS Experiment lab: Experiment 22", "FIOS Chapter 22 Worked Examples (PDF)"],
    support="Give a step frame for parallel: 1/R₁ + 1/R₂ → add → invert.",
    stretch="Find all the resistances you can make with three 100 Ω resistors.",
    misconceptions=["Adding resistances in parallel.", "Forgetting to take 1/R back to R."],
)

L4 = dict(
    title="Resistance and temperature",
    spec=[S3] + X[21],
    intentions=["Explain why the resistance of a metal rises with temperature", "Explain why the resistance of a semiconductor (thermistor) falls with temperature",
                "Investigate the variation of resistance with temperature"],
    prior="Lessons 1–3.",
    starter=[("Is a filament bulb ohmic?", "No"), ("6 Ω and 3 Ω in parallel?", "2 Ω"), ("What carries current in a metal?", "Free electrons"),
             ("What is a semiconductor?", "A material with a few free electrons")],
    blocks=[
        dict(k="concept", t="Why temperature matters", m=6, pts=["Metal: free electrons collide with vibrating atoms; hotter atoms vibrate more, more collisions, more resistance",
                                                                "For changes under 100 °C, R rises linearly, but the graph does not pass through the origin",
                                                                "Insulators and semiconductors: heating frees more electrons, so more charge carriers and less resistance",
                                                                "Thermistor: a semiconductor whose resistance falls rapidly with temperature (e.g. 800 Ω at 10 °C, 80 Ω at 50 °C)"],
             plan="Explaining resistance changes with temperature."),
        dict(k="image", t="What to expect", img="ch22_rtemp.png", m=3, cap="Metal: R rises almost linearly. NTC thermistor: R falls along a curve.", plan="Expected graphs."),
        labfrom(21, 33, plan="Experiment 21: groups heat a copper coil and a thermistor in water and record R at intervals of temperature."),
        dict(k="check", t="Discussion", m=6, qs=[("Why does the metal graph not go through the origin?", "The metal still has resistance at 0 °C"),
                                                 ("Give a use of a thermistor.", "For example: temperature sensor, fire alarm"),
                                                 ("Why stir the water?", "So the whole coil and thermometer are at the same temperature")],
             plan="Discussion of results.")],
    exit=[("Metal heated: resistance?", "Increases"), ("Thermistor heated: resistance?", "Decreases"), ("Why does R fall for a thermistor?", "More electrons are freed to carry charge")],
    homework="Write up Experiment 21.",
    resources=RES + ["Copper coil, thermistor, multimeter, beaker of water, thermometer, hot plate or kettle, stirrer", "FIOS Experiment lab: Experiment 21"],
    support="Give a results table with θ, R(copper), R(thermistor).",
    stretch="Explain why the extra atomic vibration in a thermistor does not raise its resistance.",
    misconceptions=["Saying every material's resistance rises with temperature."],
    safety="Hot water and a hot plate: take care, keep the meter leads out of the water.",
)

L5 = dict(
    title="Resistivity and the potential divider",
    spec=[S3],
    intentions=["State how R depends on length and area", "Use R = ρl ÷ A and define resistivity", "Explain how a potential divider shares a voltage", "Calculate voltages in a potential divider"],
    prior="Lessons 1–4.",
    starter=[("1 mm² in m²?", "10⁻⁶ m²"), ("Two identical wires in series: R?", "Doubles"), ("Two identical wires in parallel: R?", "Halves"), ("V = IR: 2 A, 4 Ω?", "8 V")],
    blocks=[
        dict(k="formula", t="Resistivity", m=6, f="R = ρl ÷ A", where=[("ρ", "resistivity", "Ω m"), ("l", "length", "m"), ("A", "cross-sectional area", "m²")],
             pts=["R ∝ l and R ∝ 1/A", "Resistivity: the resistance of 1 m of the material with cross-sectional area 1 m²", "Copper 1.7 × 10⁻⁸ Ω m; nichrome 1.12 × 10⁻⁶ Ω m"],
             note="R ∝ l (double the length, double R) and R ∝ 1/A (double the area, half R). Good conductors have a small resistivity.",
             plan="Resistivity."),
        dict(k="example", t="Resistance of a wire", m=5, q="Nichrome wire (ρ = 1.12 × 10⁻⁶ Ω m) is 5.0 m long with cross-sectional area 2.0 × 10⁻⁷ m². Find its resistance.",
             steps=["R = ρl ÷ A = 1.12 × 10⁻⁶ × 5.0 ÷ 2.0 × 10⁻⁷"], ans="28 Ω", plan="Worked example."),
        dict(k="image", t="The potential divider", img="ch22_divider.png", m=6, cap="Resistors in series share the supply voltage in proportion to their resistances.",
             note="Extra in the FIOS notes: V₂ = V × R₂ ÷ (R₁ + R₂). A variable potential divider (sliding contact) gives any voltage from 0 V to the supply.",
             plan="The potential divider; variable potential divider."),
        dict(k="check", t="Exam practice", m=31, qs=[("Copper wire 10 m long, area 1.0 mm². R?", "1.7 × 10⁻⁸ × 10 ÷ 10⁻⁶ = 0.17 Ω"),
                                                     ("A wire's length doubles. Resistance?", "Doubles"), ("A wire's area is 4 times smaller. Resistance?", "4 times bigger"),
                                                     ("R = 5.0 Ω, l = 2.0 m, A = 2.0 × 10⁻⁷ m². ρ?", "5.0 × 10⁻⁷ Ω m"),
                                                     ("9 V across 1 kΩ and 2 kΩ in series. Voltage across 2 kΩ?", "6 V")],
             plan="Exam-style questions; then FIOS Chapter 22 Chapter Test.")],
    exit=[("Unit of resistivity?", "Ω m"), ("Write the resistivity formula.", "R = ρl ÷ A"), ("In a potential divider, the bigger resistor gets?", "The bigger voltage")],
    homework="FIOS Chapter 22 Chapter Test.",
    resources=RES + ["Resistance wire, metre stick, micrometer (to show)", "FIOS Chapter 22 Chapter Test (PDF)"],
    support="Give an area conversion card: mm² → m² (× 10⁻⁶).",
    stretch="A thermistor in a potential divider: explain what happens to its voltage as it warms.",
    misconceptions=["Using mm² without converting.", "Mixing up ρ and R."],
)

CH = dict(n=22, title="Resistance", spec=[S3] + X[18] + X[20] + X[21] + X[22], lessons=[L1, L2, L3, L4, L5])
