"""Chapter 21: Potential Difference and Electromotive Force. Content follows the FIOS Chapter 21 revision notes."""
from circuits import *

RES = ["FIOS Chapter 21 Revision Notes (PDF)", "FIOS Chapter 21 Keywords and Definitions (PDF)"]
S3 = "Strand 3.3: Electric circuits"

def art():
    f, axs = plt.subplots(1, 2, figsize=(12, 4.6), dpi=150); f.patch.set_alpha(0)
    ax = axs[0]; ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Series: V = V₁ + V₂", fontsize=16, color=INK, fontweight="bold")
    wire(ax, [(1, 3.8), (9, 3.8), (9, 1.6), (1, 1.6), (1, 3.8)]); cell(ax, 5, 3.8)
    resistor(ax, 3, 1.6); resistor(ax, 7, 1.6)
    for x, l in ((3, "V₁"), (7, "V₂")):
        wire(ax, [(x - 1, 1.6), (x - 1, 0.6), (x + 1, 0.6), (x + 1, 1.6)]); meter(ax, x, 0.6, "V", color=GREEN); ax.text(x + 0.45, 0.9, l, fontsize=13, color=GREEN)
        dot(ax, x - 1, 1.6); dot(ax, x + 1, 1.6)
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Parallel: V₁ = V₂", fontsize=16, color=INK, fontweight="bold")
    wire(ax, [(1, 4.1), (9, 4.1), (9, 0.6), (1, 0.6), (1, 4.1)]); cell(ax, 5, 4.1)
    wire(ax, [(1, 2.4), (9, 2.4)]); resistor(ax, 3.5, 2.4); resistor(ax, 3.5, 0.6)
    for y, l in ((2.4, "V₁"), (0.6, "V₂")):
        wire(ax, [(2.5, y), (2.5, y + 0.85), (4.5, y + 0.85), (4.5, y)]); meter(ax, 3.5, y + 0.85, "V", color=GREEN); ax.text(4.0, y + 1.1, l, fontsize=13, color=GREEN)
        dot(ax, 2.5, y); dot(ax, 4.5, y)
    dot(ax, 1, 2.4); dot(ax, 9, 2.4)
    save(f, "ch21_voltage.png")

L1 = dict(
    title="Energy in circuits: p.d. and power",
    spec=[S3],
    intentions=["Describe the energy changes in a simple circuit", "Define p.d. in a circuit as energy lost per coulomb and use V = W ÷ q",
                "Derive and use P = VI"],
    prior="Chapter 19 (V = W ÷ q); Chapter 20 (I = q ÷ t).",
    starter=[("V = W ÷ q: 24 J, 6 C?", "4 V"), ("I = q ÷ t: 10 C in 5 s?", "2 A"), ("Unit of power?", "Watt (W)"), ("1 W = ?", "1 J s⁻¹")],
    blocks=[
        dict(k="concept", t="Energy changes in a circuit", m=6, pts=["In a battery, chemical energy becomes electrical potential energy of the charges",
                                                                    "Round the circuit electrons keep the same average speed, but lose potential energy",
                                                                    "The lost energy appears as heat (or light in a bulb, kinetic energy in a motor)"],
             plan="Energy changes in a simple circuit."),
        dict(k="concept", t="Potential difference in a circuit", m=6, pts=["p.d. between two points: the energy lost by one coulomb moving from one to the other",
                                                                          "V = W ÷ q. If V = 4 V, each coulomb gives out 4 J between the points",
                                                                          "Slice model: a 'slice' of 1 C (6.25 × 10¹⁸ electrons) loses V joules from A to B"],
             plan="p.d. in a circuit; the slice model."),
        dict(k="example", t="Energy and p.d.", m=4, q="9.0 C passes through a lamp and 36 J of energy is converted. Find the p.d. across the lamp.", steps=["V = W ÷ q = 36 ÷ 9.0"], ans="4.0 V",
             plan="Worked example."),
        dict(k="formula", t="Electrical power", m=6, f="P = VI", where=[("P", "power", "W"), ("V", "p.d.", "V"), ("I", "current", "A")],
             pts=["From W = Vq: divide by t, W/t = V × q/t, so P = VI", "Power: rate of converting energy; 1 W = 1 J s⁻¹"], plan="Derivation of P = VI."),
        dict(k="example", t="Power of a lamp", m=4, q="A lamp has 6.0 V across it and carries 0.50 A. Find its power, and the energy it converts in 2.0 minutes.",
             steps=["P = VI = 6.0 × 0.50 = 3.0 W", "Energy = Pt = 3.0 × 120"], ans="3.0 W; 360 J", plan="Worked example."),
        dict(k="check", t="Practice", m=22, qs=[("A kettle runs on 230 V and draws 10 A. Power?", "2300 W"), ("A 60 W lamp on 230 V. Current?", "0.26 A"),
                                                ("120 J is given out as 20 C passes. p.d.?", "6.0 V"), ("Do electrons slow down as they go round the circuit?", "No: they lose potential energy, not speed"),
                                                ("A 12 V, 2.0 A motor runs for 5.0 s. Energy?", "120 J")],
             plan="Practice questions.")],
    exit=[("Define p.d. in a circuit.", "Energy lost per coulomb moving between two points"), ("P = VI: 12 V, 3 A?", "36 W"), ("1 V = ?", "1 J C⁻¹")],
    homework="P = VI questions on the FIOS Chapter 21 Student Worksheet.",
    resources=RES + ["Lamp, power supply, ammeter, voltmeter", "FIOS Chapter 21 Student Worksheet (PDF)"],
    support="Give formula triangles for V = W ÷ q and P = VI.",
    stretch="Derive P = VI from V = W ÷ q and I = q ÷ t without notes.",
    misconceptions=["Writing P = V ÷ I.", "Saying electrons lose speed around the circuit."],
)

L2 = dict(
    title="Voltages in series and parallel; emf",
    spec=[S3],
    intentions=["Use V = V₁ + V₂ for series and V₁ = V₂ for parallel", "Connect a voltmeter correctly", "Define emf and describe sources of emf", "Add cell voltages in series"],
    prior="Lesson 1; Chapter 20 (series and parallel current).",
    starter=[("P = VI: 6 V, 2 A?", "12 W"), ("Current in series?", "The same everywhere"), ("Junction rule?", "Current in = current out"), ("How is an ammeter connected?", "In series")],
    blocks=[
        dict(k="image", t="Voltages in series and parallel", img="ch21_voltage.png", m=7, cap="A voltmeter is always connected in parallel with the part being measured.",
             note="Series: energy lost per coulomb adds up along the path. Parallel: the change in potential energy between two points does not depend on the path.",
             plan="Series and parallel voltages; voltmeter connection; class practical."),
        dict(k="define", t="Electromotive force", m=6, items=[("emf (E)", "A voltage applied to a circuit; unit the volt"),
                                                              ("emf of a source", "The electrical potential energy it gives to each coulomb passing through it"),
                                                              ("Sources", "Cells, batteries, generators, solar panels"),
                                                              ("Cell and battery", "A cell: two different metals separated by chemicals. A battery: several connected cells")],
             plan="Electromotive force and sources of emf."),
        dict(k="example", t="Cells in series", m=4, q="A torch has three 1.5 V cells in series. Find the total voltage.", steps=["Total = 1.5 + 1.5 + 1.5"], ans="4.5 V",
             plan="Worked example."),
        dict(k="check", t="Exam practice", m=31, qs=[("Two lamps in series on 12 V. One has 5 V across it. The other?", "7 V"),
                                                     ("Two lamps in parallel on a 6 V supply. Voltage across each?", "6 V"),
                                                     ("Why is a voltmeter connected in parallel?", "It measures the p.d. between two points without breaking the circuit"),
                                                     ("Four 1.5 V cells in series?", "6.0 V"), ("Define the emf of a source.", "The electrical energy it gives to each coulomb passing through it")],
             plan="Exam-style questions; then FIOS Chapter 21 Chapter Test.")],
    exit=[("Series voltages?", "Add: V = V₁ + V₂"), ("Parallel voltages?", "Equal"), ("Give two sources of emf.", "For example: cell, generator, solar panel")],
    homework="FIOS Chapter 21 Chapter Test.",
    resources=RES + ["Cells, lamps, voltmeters, leads", "FIOS Chapter 21 Worked Examples (PDF)", "FIOS Chapter 21 Chapter Test (PDF)"],
    support="Give a 'series adds, parallel equal' card for voltage.",
    stretch="Explain why the voltage across parallel branches is equal using energy per coulomb.",
    misconceptions=["Connecting a voltmeter in series.", "Adding voltages in parallel."],
)

CH = dict(n=21, title="Potential Difference and Electromotive Force", spec=[S3], lessons=[L1, L2])
