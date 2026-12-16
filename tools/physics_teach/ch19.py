"""Chapter 19: Potential Difference. Content follows the FIOS Chapter 19 revision notes."""
from art import *

RES = ["FIOS Chapter 19 Revision Notes (PDF)", "FIOS Chapter 19 Keywords and Definitions (PDF)"]
S2 = "Strand 3.2: Modelling electric fields"

def art():
    f, ax = blank(10, 4.2, (0, 10), (0, 4.2))
    ax.add_patch(Rectangle((0.6, 0.4), 0.25, 3.4, fc=RED, ec="none")); ax.add_patch(Rectangle((9.15, 0.4), 0.25, 3.4, fc=BLUE, ec="none"))
    ax.text(0.72, 4.0, "+", ha="center", fontsize=20, color=RED, fontweight="bold"); ax.text(9.27, 4.0, "−", ha="center", fontsize=20, color=BLUE, fontweight="bold")
    for y in (0.7, 1.3, 2.9, 3.4):
        ax.annotate("", xy=(9.0, y), xytext=(1.0, y), arrowprops=dict(arrowstyle="-|>", color=MUTE, lw=1.2, mutation_scale=12))
    ax.text(5.0, 3.6, "field E", ha="center", fontsize=13, color=MUTE)
    ax.plot(2.3, 2.0, "o", color=RED, ms=14); ax.text(2.3, 2.0, "+", ha="center", va="center", color="white", fontsize=12, fontweight="bold"); ax.text(2.3, 1.45, "A", ha="center", fontsize=15, fontweight="bold")
    ax.plot(7.7, 2.0, "o", color=MUTE, ms=14, alpha=.5); ax.text(7.7, 1.45, "B", ha="center", fontsize=15, fontweight="bold")
    ax.annotate("", xy=(7.4, 2.0), xytext=(2.6, 2.0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3, mutation_scale=20))
    ax.text(5.0, 2.35, "released: electrical PE → kinetic energy", ha="center", fontsize=14, color=GREEN)
    save(f, "ch19_pd.png")

L1 = dict(
    title="Potential difference",
    spec=[S2, "Unifying strand: Modelling in physics"],
    intentions=["Use the gravitational analogy to explain electrical potential energy", "Define potential difference as work per unit charge", "Use V = W ÷ q and W = Vq",
                "State that work done does not depend on the path"],
    prior="Chapter 7 (work, potential and kinetic energy); Chapter 18 (charge, electric fields).",
    starter=[("Unit of work?", "Joule (J)"), ("A ball rises. Which energy increases?", "Gravitational potential energy"), ("Unit of charge?", "Coulomb (C)"),
             ("Direction of an electric field line?", "Direction of the force on a positive charge")],
    blocks=[
        dict(k="concept", t="The gravitational analogy", m=6, pts=["A ball thrown up loses kinetic energy and gains gravitational potential energy; falling, the reverse",
                                                                  "A positive charge released in an electric field accelerates along the field: electrical potential energy → kinetic energy",
                                                                  "Pushing a positive charge against the field needs work done on it",
                                                                  "The work done between two points does not depend on the path taken"],
             plan="Gravitational and electrical potential energy compared."),
        dict(k="image", t="Charge in an electric field", img="ch19_pd.png", m=5, cap="The work to bring +1 C from one point to another is fixed: the potential difference.",
             plan="Diagram: charge moving in a field."),
        dict(k="formula", t="Potential difference", m=5, f="V = W ÷ q    W = Vq", where=[("V", "potential difference", "V"), ("W", "work done", "J"), ("q", "charge", "C")],
             pts=["1 volt = 1 joule per coulomb (1 V = 1 J C⁻¹)", "A scalar, also called voltage; named after Alessandro Volta"], plan="Definition and formula."),
        dict(k="example", t="Work and charge", m=4, q="How much work is needed to move 3.0 C through a potential difference of 12 V?", steps=["W = Vq = 12 × 3.0"], ans="36 J",
             plan="Worked example."),
        dict(k="concept", t="Measuring potential difference", m=4, pts=["With a voltmeter", "Approximately with an electroscope: the leaf divergence measures the p.d. between the cap and the earthed case"],
             plan="Measuring p.d."),
        dict(k="check", t="Practice", m=24, qs=[("A 9 V battery moves 2.0 C. Work done?", "18 J"), ("50 J of work moves 5.0 C between two points. p.d.?", "10 V"),
                                                ("How much charge passes if 240 J is transferred at 12 V?", "20 C"), ("Is potential difference a vector?", "No: a scalar"),
                                                ("Does the path matter for the work done?", "No: only the start and end points")],
             plan="Practice questions.")],
    exit=[("Define potential difference.", "The work done in bringing +1 C from one point to another"), ("1 V = ?", "1 J C⁻¹"), ("W = Vq: 6 V, 4 C?", "24 J")],
    homework="V = W ÷ q questions on the FIOS Chapter 19 Student Worksheet.",
    resources=RES + ["Voltmeter, battery, electroscope", "FIOS Chapter 19 Student Worksheet (PDF)"],
    support="Give a formula triangle for W = Vq.",
    stretch="Explain why the work done between two points does not depend on the path.",
    misconceptions=["Writing V = qW.", "Saying p.d. is a vector."],
)

L2 = dict(
    title="Potential, fields and current",
    spec=[S2],
    intentions=["Relate potential difference to electric field strength", "Describe current as a flow of charge driven by a field in a wire", "Define potential at a point (Earth at zero)",
                "Explain why all points on a charged conductor are at the same potential"],
    prior="Lesson 1; Chapter 18.",
    starter=[("V = W ÷ q: 30 J, 3 C?", "10 V"), ("Unit of E?", "N C⁻¹"), ("Where does static charge sit on a conductor?", "On the outside surface"), ("Which particles move in a wire?", "Free electrons")],
    blocks=[
        dict(k="concept", t="Potential difference and field", m=6, pts=["A battery has excess negative charge at one terminal and positive at the other, so a field exists between them",
                                                                       "The higher the voltage, the stronger the field",
                                                                       "Extra: between parallel plates E = V ÷ d, which is why E can be measured in V m⁻¹ (600 V across 0.020 m: 3.0 × 10⁴ V m⁻¹)"],
             note="E = V ÷ d is marked 'extra' in the FIOS notes: check whether you want to teach it.", plan="Link between p.d. and field strength."),
        dict(k="concept", t="Electric current", m=5, pts=["Connect the terminals with a wire: there is a field in the wire",
                                                         "Free electrons move from the negative terminal, through the wire, to the positive terminal",
                                                         "An electric current is a flow of electric charge"],
             plan="Current as charge flow."),
        dict(k="define", t="Potential", m=6, items=[("Potential at a point", "The potential difference between that point and the Earth"), ("Earth", "Zero potential by definition"),
                                                    ("Charged conductor", "No field inside, so all points are at the same potential: the potential of the conductor")],
             plan="Potential at a point; equipotential conductors."),
        dict(k="check", t="Exam practice", m=31, qs=[("What is the potential of the Earth?", "Zero"), ("Why is there no field inside a conductor with static charge?", "The charges are not moving"),
                                                     ("Two points on a charged sphere: p.d. between them?", "Zero: all points are at the same potential"),
                                                     ("Moving 0.50 C from Earth to a point needs 1500 J. Potential at the point?", "3000 V"),
                                                     ("Electrons flow from which battery terminal?", "Negative"), ("Higher voltage between plates: field?", "Stronger")],
             plan="Exam-style questions; then FIOS Chapter 19 Chapter Test.")],
    exit=[("Define potential at a point.", "The p.d. between that point and the Earth"), ("What is an electric current?", "A flow of electric charge"),
          ("p.d. between two points on a charged conductor?", "Zero")],
    homework="FIOS Chapter 19 Chapter Test.",
    resources=RES + ["FIOS Chapter 19 Worked Examples (PDF)", "FIOS Chapter 19 Chapter Test (PDF)"],
    support="Give the gravitational analogy as a two-column table.",
    stretch="Calculate the field between plates 2.0 cm apart at 600 V and the force on a 1 μC charge (0.03 N).",
    misconceptions=["Thinking the Earth's potential is large.", "Saying there is a field inside a charged conductor."],
)

CH = dict(n=19, title="Potential Difference", spec=[S2, "Unifying strand: Modelling in physics"], lessons=[L1, L2])
