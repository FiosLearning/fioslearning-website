"""Chapter 20: Current and Charge. Content follows the FIOS Chapter 20 revision notes."""
from circuits import *

RES = ["FIOS Chapter 20 Revision Notes (PDF)", "FIOS Chapter 20 Keywords and Definitions (PDF)"]
S3 = "Strand 3.3: Electric circuits"

def art():
    f, ax = blank(9, 5, (0, 10), (0, 5))
    wire(ax, [(5, 4.2), (1, 4.2), (1, 2.3), (3, 2.3)]); wire(ax, [(3, 2.3), (3, 3.3), (7, 3.3), (7, 2.3)]); wire(ax, [(3, 2.3), (3, 1.0), (7, 1.0), (7, 2.3)])
    wire(ax, [(7, 2.3), (9, 2.3), (9, 4.2), (5, 4.2)])
    cell(ax, 5, 4.2); resistor(ax, 5, 3.3); resistor(ax, 5, 1.0); meter(ax, 2.0, 2.3, "A")
    dot(ax, 3, 2.3); dot(ax, 7, 2.3); ax.text(3.15, 2.45, "J", fontsize=13, fontweight="bold")
    arrow(ax, 3.4, 3.3, 4.3, 3.3, "1.5 A", off=(0, 0.2)); arrow(ax, 3.4, 1.0, 4.3, 1.0, "2.5 A", off=(0, 0.2)); arrow(ax, 7.7, 2.3, 8.6, 2.3, "4.0 A", off=(0, 0.2))
    ax.text(2.0, 1.55, "4.0 A", ha="center", fontsize=13, color=BLUE)
    ax.text(5, 0.15, "current in = current out at a junction", ha="center", fontsize=14, color=INK)
    save(f, "ch20_junction.png")

L1 = dict(
    title="Electric current and charge",
    spec=[S3, "Unifying strand: Unit analysis"],
    intentions=["Describe the heating, magnetic and chemical effects of a current", "Define current as the rate of flow of charge and use I = q ÷ t",
                "Convert mA and μA to amperes", "Distinguish conventional current from electron flow, and DC from AC"],
    prior="Chapter 18 (charge, the coulomb); Chapter 19 (current as a flow of charge).",
    starter=[("Unit of charge?", "Coulomb (C)"), ("Charge on an electron?", "1.6 × 10⁻¹⁹ C"), ("Which particles move in a metal wire?", "Free electrons"), ("1 mA = ? A", "10⁻³ A")],
    blocks=[
        dict(k="table", t="Three effects of a current", m=7, w=[2.6, 9.5], head=["Effect", "Evidence"],
             rows=[["Heating", "A bulb (and the wires) give out heat"], ["Magnetic", "A compass needle near the wire deflects"], ["Chemical", "Gas bubbles form when wires dip into acid"]],
             note="All three stop if the circuit is broken: charge is flowing round the circuit. Set up the three-effects circuit (bulb, compass, acid) if available.",
             plan="Three effects of a current; demonstration circuit."),
        dict(k="formula", t="Current", m=5, f="I = q ÷ t    q = It", where=[("I", "current", "A"), ("q", "charge", "C"), ("t", "time", "s")],
             pts=["1 ampere = 1 coulomb per second (1 A = 1 C s⁻¹)", "1 mA = 10⁻³ A; 1 μA = 10⁻⁶ A"], plan="Definition of current."),
        dict(k="example", t="Charge and electrons", m=6, q="(a) 2.5 A flows for 30 s. Find the charge. (b) How many electrons pass per second in a 1.0 A current?",
             steps=["(a) q = It = 2.5 × 30 = 75 C", "(b) 1.0 C per second ÷ 1.6 × 10⁻¹⁹ C per electron"], ans="75 C; 6.25 × 10¹⁸ electrons per second", plan="Worked examples."),
        dict(k="concept", t="Conventional current; DC and AC", m=6, pts=["Conventional current flows from + to −; electrons actually flow from − to +",
                                                                        "A current direction always means conventional current unless stated",
                                                                        "DC flows one way only; AC periodically reverses (mains)", "Ammeters measure current; milliammeters and microammeters (galvanometers) for small currents"],
             plan="Conventional current; DC and AC; ammeters."),
        dict(k="check", t="Practice", m=24, qs=[("250 mA flows for 2.0 minutes. Charge?", "0.25 × 120 = 30 C"), ("40 μA in amperes?", "4.0 × 10⁻⁵ A"),
                                                ("60 C passes in 15 s. Current?", "4.0 A"), ("Which way do electrons flow in a circuit?", "From − to +"),
                                                ("Is mains electricity AC or DC?", "AC")],
             plan="Practice questions.")],
    exit=[("Define the ampere in terms of charge.", "1 A = 1 C s⁻¹"), ("q = It: 3 A for 10 s?", "30 C"), ("Direction of conventional current?", "+ to −")],
    homework="Current questions on the FIOS Chapter 20 Student Worksheet.",
    resources=RES + ["Battery, bulb, compass, acid cell and leads (three effects)", "FIOS Chapter 20 Student Worksheet (PDF)"],
    support="Give a unit conversion ladder: A, mA, μA.",
    stretch="How long does it take 1.0 × 10²⁰ electrons to pass at 2.0 A? (8.0 s)",
    misconceptions=["Saying electrons flow from + to −.", "Not converting mA or μA."],
)

L2 = dict(
    title="Current in series and parallel circuits",
    spec=[S3],
    intentions=["Explain why the current is the same at every point in a series circuit", "Connect an ammeter correctly", "Use the junction rule: current in = current out",
                "Find currents in parallel branches"],
    prior="Lesson 1.",
    starter=[("I = q ÷ t: 20 C in 4 s?", "5 A"), ("500 mA in A?", "0.5 A"), ("Unit of current?", "Ampere (A)"), ("Is charge conserved?", "Yes")],
    blocks=[
        dict(k="concept", t="Series circuits", m=6, pts=["Components end to end in a single path", "Charge does not appear or disappear, so the current is the same at every point",
                                                        "An ammeter must be connected in series", "Current is not used up around a circuit"],
             note="Students put ammeters at different points in a series circuit and compare readings.", plan="Series circuit current; class practical with ammeters."),
        dict(k="image", t="Current at a junction", img="ch20_junction.png", m=6, cap="The sum of currents flowing into a junction equals the sum flowing out.",
             plan="The junction rule."),
        dict(k="example", t="Junction rule", m=6, q="3.0 A and 2.0 A flow into a junction. 1.5 A flows out along one wire. Find the current in the other wire leaving the junction.",
             steps=["Total in = 3.0 + 2.0 = 5.0 A", "Other wire = 5.0 − 1.5"], ans="3.5 A", plan="Worked example."),
        dict(k="check", t="Exam practice", m=30, qs=[("4.0 A splits into two branches. One carries 1.5 A. The other?", "2.5 A"),
                                                     ("Two identical lamps in parallel draw 1.2 A in total. Current in each?", "0.6 A"),
                                                     ("Why must an ammeter be in series?", "All the current must pass through it"),
                                                     ("Ammeters before and after a lamp in series read? (before = 0.3 A)", "Both 0.3 A: current is not used up"),
                                                     ("Into a junction: 2 A, 0.5 A. Out: 1.2 A and I. Find I.", "1.3 A")],
             plan="Exam-style questions; then FIOS Chapter 20 Chapter Test.")],
    exit=[("Current in series?", "The same everywhere"), ("State the junction rule.", "Current in = current out"), ("How is an ammeter connected?", "In series")],
    homework="FIOS Chapter 20 Chapter Test.",
    resources=RES + ["Cells, lamps, ammeters, leads", "FIOS Chapter 20 Worked Examples (PDF)", "FIOS Chapter 20 Chapter Test (PDF)"],
    support="Give circuit diagrams with ammeter positions marked.",
    stretch="Explain the junction rule using conservation of charge.",
    misconceptions=["Saying current is used up.", "Connecting an ammeter in parallel."],
)

CH = dict(n=20, title="Current and Charge", spec=[S3, "Unifying strand: Unit analysis"], lessons=[L1, L2])
