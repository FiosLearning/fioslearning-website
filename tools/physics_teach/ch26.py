"""Chapter 26: Current in a Magnetic Field. Content follows the FIOS Chapter 26 revision notes and Experiment 23."""
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 26 Revision Notes (PDF)", "FIOS Chapter 26 Keywords and Definitions (PDF)"]
S5 = "Strand 3.5: The force experienced by a current-carrying conductor in a magnetic field"
X23 = [s for s in [xspec(23)] if s]

def art():
    f, ax = blank(9, 4.6, (0, 10), (0, 5))
    ax.add_patch(Rectangle((1.0, 0.6), 1.2, 3.8, fc="#f4d5d0", ec=INK, lw=2)); ax.text(1.6, 2.5, "N", ha="center", va="center", fontsize=24, fontweight="bold", color=RED)
    ax.add_patch(Rectangle((7.8, 0.6), 1.2, 3.8, fc="#e5edf7", ec=INK, lw=2)); ax.text(8.4, 2.5, "S", ha="center", va="center", fontsize=24, fontweight="bold", color=BLUE)
    for y in (1.0, 1.6, 3.4, 4.0): ax.annotate("", xy=(7.7, y), xytext=(2.3, y), arrowprops=dict(arrowstyle="-|>", color=MUTE, lw=1.2, mutation_scale=12))
    ax.text(5, 4.45, "field B (N to S)", ha="center", fontsize=13, color=MUTE)
    ax.add_patch(Circle((5, 2.5), 0.4, fc="white", ec=INK, lw=2.5)); ax.plot([4.75, 5.25], [2.25, 2.75], color=INK, lw=2.5); ax.plot([4.75, 5.25], [2.75, 2.25], color=INK, lw=2.5)
    ax.text(5.6, 2.15, "current into page", fontsize=12, color=INK)
    ax.annotate("", xy=(5, 0.7), xytext=(5, 2.0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3.5, mutation_scale=22)); ax.text(4.75, 1.25, "force F", ha="right", fontsize=14, color=GREEN, fontweight="bold")
    save(f, "ch26_motor.png")

L1 = dict(
    title="The motor effect and Fleming's left-hand rule",
    spec=[S5],
    intentions=["Describe the motor effect", "Use Fleming's left-hand rule to find the direction of the force", "HL: define the tesla and use F = BIl"],
    prior="Chapter 25 (magnetic fields, grip rule).",
    starter=[("Which hand for the grip rule?", "Right"), ("Field lines outside a magnet run?", "N to S"), ("Who showed a current has a magnetic field?", "Oersted"),
             ("Direction of conventional current?", "+ to −")],
    blocks=[
        dict(k="concept", t="The motor effect", m=6, pts=["A current-carrying conductor has its own field; in another field the fields interact and a force acts",
                                                         "The force is zero if the conductor is parallel to the field", "The force is perpendicular to both the current and the field"],
             note="Demonstrate with a 'catapult' or loose wire between the poles of a U-magnet; reverse the current, then the magnet.", plan="Motor effect demonstration."),
        dict(k="image", t="Fleming's left-hand rule", img="ch26_motor.png", m=7, cap="Left hand: first finger = field, second finger = current, thumb = force.",
             plan="Fleming's left-hand rule applied to the diagram."),
        dict(k="define", t="HL: magnetic flux density", m=5, items=[("B", "A vector: the force on a 1 m conductor carrying 1 A at right angles to the field"),
                                                                    ("Tesla (T)", "B = 1 T if a 1 m conductor carrying 1 A at right angles to the field feels a force of 1 N"),
                                                                    ("Formula", "F = BIl (conductor at right angles to the field)")],
             plan="HL: magnetic flux density and the tesla."),
        dict(k="example", t="HL: force on a wire", m=4, q="A wire 0.30 m long carries 5.0 A at right angles to a field of 0.20 T. Find the force.", steps=["F = BIl = 0.20 × 5.0 × 0.30"], ans="0.30 N",
             plan="Worked example."),
        dict(k="check", t="Practice", m=26, qs=[("In Fleming's left-hand rule, what does the first finger show?", "The field direction"),
                                                ("What happens to the force if the current is reversed?", "It reverses"), ("HL: B = 0.40 T, I = 2.0 A, l = 0.10 m. F?", "0.080 N"),
                                                ("HL: F = 0.060 N, I = 3.0 A, l = 0.050 m. B?", "0.40 T"), ("A wire lies parallel to the field. Force?", "Zero")],
             plan="Practice questions.")],
    exit=[("Thumb in Fleming's rule?", "Force (motion)"), ("HL: write the force formula for a wire.", "F = BIl"), ("Unit of B?", "Tesla (T)")],
    homework="Motor effect questions on the FIOS Chapter 26 Student Worksheet.",
    resources=RES + ["U-magnet, loose wire or aluminium foil strip, low-voltage supply", "FIOS Chapter 26 Student Worksheet (PDF)"],
    support="Give a labelled left-hand picture card.",
    stretch="Explain why the force is zero when the wire is parallel to the field.",
    misconceptions=["Using the right hand for Fleming's rule.", "Using electron flow for the current finger."],
)

L2 = dict(
    title="Experiment 23: force on a conductor in a magnetic field",
    spec=[S5] + X23,
    intentions=["Investigate how the force on a conductor depends on the current", "Use a top-pan balance to measure the force", "Plot F against I and interpret the slope"],
    prior="Lesson 1.",
    starter=[("F = BIl: B = 0.2 T, I = 1 A, l = 0.05 m?", "0.010 N"), ("1 g weighs about?", "0.0098 N (about 0.01 N)"), ("A straight line through the origin shows?", "Direct proportion"),
             ("Which finger is the current?", "Second finger")],
    blocks=[
        labfrom(23, 42, plan="Experiment 23: groups vary the current through a wire in the field of a magnet on a balance and record the change in reading."),
        dict(k="check", t="Discussion", m=6, qs=[("Why does the balance reading change?", "The magnet feels an equal and opposite force to the wire (Newton's third law)"),
                                                 ("Why keep the current on only briefly?", "So the wire does not overheat"), ("What is the slope of F against I?", "Bl")],
             plan="Discussion of results.")],
    exit=[("What graph do you plot?", "F against I"), ("Expected shape?", "Straight line through the origin"), ("How is F found from the balance?", "Change in mass × g")],
    homework="Write up Experiment 23.",
    resources=RES + ["Magnets on an iron yoke, rigid wire frame, top-pan balance (0.01 g), variable DC supply, ammeter, leads", "FIOS Experiment lab: Experiment 23"],
    support="Give a results table with I, Δm, F = Δm × g columns.",
    stretch="Use the slope and the wire length in the field to estimate B.",
    misconceptions=["Forgetting to convert grams to kilograms before multiplying by g."],
    safety="Keep the current small and brief so the wire does not overheat. Keep magnets away from electronic devices.",
)

L3 = dict(
    title="Coils, the DC motor and parallel wires",
    spec=[S5],
    intentions=["Explain why a current-carrying coil rotates in a field", "Describe how a split-ring commutator keeps a DC motor turning", "Explain the forces between parallel current-carrying wires"],
    prior="Lessons 1 and 2.",
    starter=[("Fleming: first finger?", "Field"), ("Force on a wire parallel to the field?", "Zero"), ("F = BIl: 0.5 T, 2 A, 0.1 m?", "0.1 N"), ("Unit of B?", "Tesla")],
    blocks=[
        dict(k="concept", t="A coil in a field", m=7, pts=["The two sides of the coil carry current in opposite directions, so the forces are opposite: the coil turns",
                                                          "At the vertical position the forces no longer turn it; it swings past, is pulled back and settles",
                                                          "Reverse the current each time the coil passes vertical and it keeps turning: a DC motor"],
             plan="Force on a coil."),
        dict(k="concept", t="The simple DC motor", m=7, pts=["Split-ring commutator: reverses the current in the coil every half turn", "Carbon brushes press on the ring and carry current in and out",
                                                            "The turning effect is greatest when the coil is horizontal"],
             note="Build or show a simple motor kit; point out commutator and brushes.", plan="DC motor model."),
        dict(k="concept", t="Parallel wires", m=6, pts=["Each wire's field acts on the other", "Currents in opposite directions: the wires repel", "Currents in the same direction: the wires attract"],
             note="Demonstrate with two strips of aluminium foil carrying currents (low voltage, brief).", plan="Forces between parallel wires."),
        dict(k="check", t="Exam practice", m=28, qs=[("What does the split-ring commutator do?", "Reverses the current every half turn so the coil keeps turning one way"),
                                                     ("What are the brushes made of?", "Carbon"), ("Where is the turning effect greatest?", "With the coil horizontal"),
                                                     ("Two wires carry current in the same direction. Force?", "Attraction"), ("Give two ways to make a motor turn faster.", "More current; stronger magnet; more turns")],
             plan="Exam-style questions.")],
    exit=[("Purpose of the commutator?", "Reverse the current every half turn"), ("Opposite currents in parallel wires?", "Repel"), ("Why does a coil turn?", "Opposite forces on its two sides")],
    homework="Motor questions on the FIOS Chapter 26 Student Worksheet.",
    resources=RES + ["Simple motor kit, magnets", "Aluminium foil strips, low-voltage supply"],
    support="Give a labelled motor diagram to annotate.",
    stretch="Explain what would happen to a motor without a commutator.",
    misconceptions=["Thinking the commutator changes the field direction."],
)

L4 = dict(
    title="HL: force on moving charges",
    spec=[S5, "Strand 1.6: Uniform circular motion"],
    intentions=["Explain that a beam of moving charges is deflected by a magnetic field", "HL: use F = Bqv", "HL: explain circular motion of a charge in a field and use r = mv ÷ (Bq)"],
    prior="Lessons 1–3; Chapter 11 (centripetal force).",
    starter=[("Centripetal force formula?", "mv² ÷ r"), ("Charge on an electron?", "1.6 × 10⁻¹⁹ C"), ("F = BIl: 0.2 T, 1 A, 1 m?", "0.2 N"), ("Unit of B?", "Tesla")],
    blocks=[
        dict(k="concept", t="Beams of charge", m=5, pts=["A stream of moving charges is a current, with its own magnetic field", "A magnet deflects an electron beam in a cathode ray tube",
                                                        "For a negative charge, point the second finger opposite to its motion"],
             plan="Deflection of an electron beam (video or CRT)."),
        dict(k="formula", t="HL: force on a moving charge", m=5, f="F = Bqv", where=[("B", "flux density", "T"), ("q", "charge", "C"), ("v", "speed (at right angles to B)", "m s⁻¹")],
             pts=["Zero if the charge moves parallel to the field"], plan="F = Bqv."),
        dict(k="example", t="HL: force on an electron", m=4, q="An electron moves at 2.0 × 10⁶ m s⁻¹ at right angles to a field of 0.50 T. Find the force on it.",
             steps=["F = Bqv = 0.50 × 1.6 × 10⁻¹⁹ × 2.0 × 10⁶"], ans="1.6 × 10⁻¹³ N", plan="Worked example."),
        dict(k="concept", t="HL: circular motion in a field", m=6, pts=["The force is always at right angles to the velocity and constant in size: the charge moves in a circle",
                                                                       "The speed does not change; only the direction does", "Centripetal force = magnetic force: mv² ÷ r = Bqv, so r = mv ÷ (Bq)"],
             plan="Circular path of a charge in a field."),
        dict(k="example", t="HL: radius of the path", m=5, q="Find the radius for the same electron (m = 9.1 × 10⁻³¹ kg).", steps=["r = mv ÷ (Bq) = 9.1 × 10⁻³¹ × 2.0 × 10⁶ ÷ (0.50 × 1.6 × 10⁻¹⁹)"],
             ans="2.3 × 10⁻⁵ m", plan="Worked example."),
        dict(k="check", t="Exam practice", m=23, qs=[("HL: an electron at 3.0 × 10⁶ m s⁻¹ crosses a 0.20 T field at right angles. F?", "9.6 × 10⁻¹⁴ N"),
                                                     ("Does the magnetic force change the speed of a charge?", "No: only its direction"),
                                                     ("What happens to r if the field is doubled?", "It halves"), ("Force on a charge moving parallel to B?", "Zero")],
             plan="Exam-style questions; then FIOS Chapter 26 Chapter Test.")],
    exit=[("Write the force on a moving charge.", "F = Bqv"), ("Why is the path a circle?", "The force is always perpendicular to the velocity"), ("r = ?", "mv ÷ (Bq)")],
    homework="FIOS Chapter 26 Chapter Test.",
    resources=RES + ["Video of an electron beam deflected by a magnet", "FIOS Chapter 26 Worked Examples (PDF)", "FIOS Chapter 26 Chapter Test (PDF)"],
    support="Give a 'which formula?' card: wire → F = BIl; single charge → F = Bqv.",
    stretch="Derive r = mv ÷ (Bq) and explain why faster particles move in bigger circles.",
    misconceptions=["Saying the magnetic force speeds up the charge.", "Mixing up F = BIl and F = Bqv."],
)

CH = dict(n=26, title="Current in a Magnetic Field", spec=[S5] + X23, lessons=[L1, L2, L3, L4])
