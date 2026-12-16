"""Chapter 18: Static Electricity. Content follows the FIOS Chapter 18 revision notes."""
import numpy as np
from art import *

RES = ["FIOS Chapter 18 Revision Notes (PDF)", "FIOS Chapter 18 Keywords and Definitions (PDF)"]
S1, S2 = "Strand 3.1: Charge interactions", "Strand 3.2: Modelling electric fields"

def art():
    f, axs = plt.subplots(1, 3, figsize=(12, 4.2), dpi=150); f.patch.set_alpha(0)
    for ax, sign, t in ((axs[0], 1, "Positive charge"), (axs[1], -1, "Negative charge")):
        ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=15, color=INK, fontweight="bold")
        for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            c, s = np.cos(a), np.sin(a)
            st, en = (0.35, 1.85) if sign > 0 else (1.85, 0.35)
            ax.annotate("", xy=(en * c, en * s), xytext=(st * c, st * s), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=14))
        ax.add_patch(Circle((0, 0), 0.3, fc=RED if sign > 0 else BLUE, ec="none")); ax.text(0, 0, "+" if sign > 0 else "−", ha="center", va="center", color="white", fontsize=20, fontweight="bold")
    ax = axs[2]; ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Parallel plates", fontsize=15, color=INK, fontweight="bold")
    ax.add_patch(Rectangle((-1.6, 1.2), 3.2, 0.2, fc=RED, ec="none")); ax.add_patch(Rectangle((-1.6, -1.4), 3.2, 0.2, fc=BLUE, ec="none"))
    for i, x in enumerate(np.linspace(-1.4, 1.4, 6)):
        ax.text(x, 1.3, "+", ha="center", va="center", color="white", fontsize=12, fontweight="bold"); ax.text(x, -1.3, "−", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
        ax.annotate("", xy=(x, -1.15), xytext=(x, 1.15), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=14))
    ax.text(0, -1.85, "almost uniform field", ha="center", fontsize=13, color=MUTE)
    save(f, "ch18_fields.png")
    f, axs = plt.subplots(1, 3, figsize=(12, 4.4), dpi=150); f.patch.set_alpha(0)
    steps = ["1. Bring a − rod near", "2. Touch with finger", "3. Remove finger, then rod"]
    for k, (ax, t) in enumerate(zip(axs, steps)):
        ax.set_xlim(0, 4); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=14, color=INK, fontweight="bold")
        ax.add_patch(Circle((2.4, 2.2), 0.9, fc="#d9dee6", ec=INK, lw=1.5)); ax.plot([2.4, 2.4], [0.2, 1.3], color=MUTE, lw=4)
        if k < 2:
            ax.add_patch(Rectangle((0.1, 1.95), 0.9, 0.5, fc=GOLD, ec="none"))
            for x in (0.3, 0.55, 0.8): ax.text(x, 2.2, "−", ha="center", va="center", fontsize=14, fontweight="bold", color=INK)
        if k == 0:
            for y in (1.8, 2.2, 2.6): ax.text(1.75, y, "+", ha="center", va="center", fontsize=15, color=RED, fontweight="bold"); ax.text(3.05, y, "−", ha="center", va="center", fontsize=17, color=BLUE, fontweight="bold")
        elif k == 1:
            for y in (1.8, 2.2, 2.6): ax.text(1.75, y, "+", ha="center", va="center", fontsize=15, color=RED, fontweight="bold")
            ax.plot([2.4, 2.4], [3.1, 3.8], color="#c08a5a", lw=7, solid_capstyle="round"); ax.text(2.75, 3.6, "e⁻ to Earth", fontsize=12, color=BLUE)
        else:
            for a in np.linspace(0, 2 * np.pi, 8, endpoint=False): ax.text(2.4 + 0.65 * np.cos(a), 2.2 + 0.65 * np.sin(a), "+", ha="center", va="center", fontsize=14, color=RED, fontweight="bold")
            ax.text(3.0, 0.45, "left positive", ha="left", fontsize=13, color=RED)
    save(f, "ch18_induction.png")

L1 = dict(
    title="Charging by friction; conductors and insulators",
    spec=[S1],
    intentions=["Explain charging by friction in terms of electron transfer", "State that only electrons move and that charge is conserved", "Use the coulomb and the charge on an electron",
                "Compare conductors and insulators, and explain earthing"],
    prior="Junior Cycle: atomic structure; static electricity.",
    starter=[("Charge on a proton?", "Positive"), ("Charge on an electron?", "Negative"), ("Where are electrons in an atom?", "Orbiting the nucleus"), ("Do like charges attract or repel?", "Repel")],
    blocks=[
        dict(k="concept", t="Static electricity", m=4, pts=["Known for thousands of years: rubbed amber attracts hair and dust", "Lightning is static charge discharging from clouds",
                                                           "Uses: photocopiers, laser printers, air purifiers, dust and smoke removal", "Danger: sparks can ignite flammable gases, vapours or dust"],
             plan="Introduce static electricity; quick demos with a balloon."),
        dict(k="concept", t="Charging by friction", m=7, pts=["Rubbing two different materials can charge them", "The material that holds its outer electrons less strongly loses electrons and becomes positive",
                                                             "The other gains electrons and becomes negative. Only electrons move", "Polythene rubbed with wool: negative. Cellulose acetate rubbed with wool: positive"],
             note="Rub polythene and acetate rods; hang one on a stirrup and show attraction and repulsion.", plan="Charging rods by friction; attraction and repulsion demo."),
        dict(k="define", t="Charge", m=5, items=[("Conservation of charge", "The total charge in a closed system stays constant; charge cannot be created or destroyed"),
                                                 ("Coulomb (C)", "The SI unit of charge: the charge on about 6.25 × 10¹⁸ electrons"), ("Electron charge", "1.6 × 10⁻¹⁹ C")],
             plan="Conservation of charge; the coulomb."),
        dict(k="table", t="Conductors and insulators", m=7, w=[2.6, 4.75, 4.75], head=["", "Insulator", "Conductor"],
             rows=[["Electrons", "All bound to their atoms", "Some free to move from atom to atom"], ["Charge", "Stays where it is put", "Can flow through it"],
                   ["Examples", "Glass, Perspex, most plastics", "Metals"]],
             note="To charge a conductor, hold it by an insulating handle. Earthing: connecting a charged conductor to Earth discharges it.", plan="Conductors, insulators and earthing."),
        dict(k="check", t="Practice", m=25, qs=[("A polythene rod rubbed with wool becomes negative. What happened to the wool?", "It lost electrons and became positive"),
                                                ("Why can a metal rod held in your hand not be charged by rubbing?", "The charge flows through you to Earth"),
                                                ("How many electrons make −1.0 μC?", "1.0 × 10⁻⁶ ÷ 1.6 × 10⁻¹⁹ = 6.25 × 10¹² electrons"),
                                                ("Do protons move when an object is charged?", "No: only electrons move"), ("What does earthing do?", "Lets charge flow to Earth, discharging the object")],
             plan="Practice questions.")],
    exit=[("Which particles move in charging?", "Electrons"), ("State the law of conservation of charge.", "The total charge in a closed system stays constant"),
          ("Give an example of an insulator.", "For example: Perspex, glass, polythene")],
    homework="Static questions on the FIOS Chapter 18 Student Worksheet.",
    resources=RES + ["Polythene and acetate rods, wool cloth, stirrup on thread", "Balloons", "FIOS Chapter 18 Student Worksheet (PDF)"],
    support="Give a 'lose electrons = positive' reminder card.",
    stretch="Explain why static demos work better on dry days.",
    misconceptions=["Saying protons move when objects are charged."],
)

L2 = dict(
    title="Charging by induction and the electroscope",
    spec=[S1],
    intentions=["Describe charging by induction in three steps", "Explain why a charged object attracts a neutral one", "Describe the gold leaf electroscope and its uses"],
    prior="Lesson 1.",
    starter=[("Which particles move in charging?", "Electrons"), ("Polythene rubbed with wool?", "Negative"), ("What does earthing do?", "Discharges the object"),
             ("Like charges ___ .", "Repel")],
    blocks=[
        dict(k="concept", t="Induced charges", m=5, pts=["Bring a negative rod near a metal conductor: free electrons are repelled to the far side",
                                                        "Equal and opposite charges appear on the two sides: induced charges", "Remove the rod and the electrons move back"],
             plan="Induced charges in a conductor."),
        dict(k="image", t="Charging by induction", img="ch18_induction.png", m=7, cap="Remove your finger before the rod, or the electrons flow back.",
             note="Demonstrate with an insulated metal sphere and a charged rod; check the result with an electroscope.", plan="Charging a conductor by induction; demonstration."),
        dict(k="concept", t="Why charged objects attract neutral ones", m=5, pts=["The rod induces charges on a neutral object: opposite charge near, same charge far",
                                                                                "The near charge is attracted more strongly than the far charge is repelled",
                                                                                "So there is an overall attraction: a charged comb picks up bits of paper"],
             plan="Attraction of neutral objects."),
        dict(k="concept", t="The gold leaf electroscope", m=7, pts=["A thin gold leaf on a metal rod, with a cap on top, in a metal case with a window",
                                                                   "Detects charge: a charged object near the cap makes the leaf diverge (like charges repel)",
                                                                   "Larger charge, larger divergence",
                                                                   "Conductor or insulator? Charge it, then touch the cap with the object in your hand: if the leaf collapses, the object is a conductor"],
             note="Use a real electroscope: charge it by induction and test different objects.", plan="The gold leaf electroscope: detecting charge; testing conductors."),
        dict(k="check", t="Practice", m=24, qs=[("In induction, why remove the finger before the rod?", "Otherwise electrons flow back from Earth and the conductor is left neutral"),
                                                ("A negative rod charges a sphere by induction. Sign of the sphere's final charge?", "Positive"),
                                                ("Why does the electroscope leaf diverge?", "Leaf and rod get the same charge and repel"),
                                                ("Touching the cap with a metal key held in your hand: what happens to the leaf?", "It collapses: the key is a conductor"),
                                                ("Why is the case fitted with a window?", "To stop draughts while letting you see the leaf")],
             plan="Practice questions.")],
    exit=[("List the three steps of charging by induction.", "Bring rod near; touch conductor; remove finger then rod"), ("What does an electroscope detect?", "Charge"),
          ("Why does a charged balloon stick to a wall?", "It induces opposite charge on the near surface and is attracted")],
    homework="Induction and electroscope questions on the FIOS Chapter 18 Student Worksheet.",
    resources=RES + ["Gold leaf electroscope", "Insulated metal sphere, charged rods"],
    support="Give the induction diagram to annotate.",
    stretch="Explain how to give an electroscope a negative charge by induction.",
    misconceptions=["Removing the rod before the finger."],
)

L3 = dict(
    title="Charge distribution, point discharge and lightning",
    spec=[S1, S2],
    intentions=["Explain that static charge sits on the outside surface of a conductor", "Explain why charge builds up at points", "Describe point discharge",
                "Explain how lightning conductors and aircraft discharge wicks work"],
    prior="Lessons 1 and 2.",
    starter=[("Step 2 of induction?", "Touch the conductor"), ("What makes an electroscope leaf diverge?", "Like charges repel"), ("Conductor: are electrons free?", "Yes"),
             ("What is an ion?", "An atom or molecule that has lost or gained electrons")],
    blocks=[
        dict(k="concept", t="Charge on a conductor", m=6, pts=["Like charges repel and spread to the outside surface", "All static charge resides on the outside surface of a conductor",
                                                              "On a sphere the charge is spread evenly; on a pear shape it builds up at the pointed end",
                                                              "Charge accumulates where the conductor is most pointed"],
             note="A Van de Graaff generator and a proof plane with an electroscope can show this if available.", plan="Charge distribution on conductors."),
        dict(k="concept", t="Point discharge", m=8, pts=["At a sharp point the charge density is very high, so the field there is very strong",
                                                        "Ions of opposite charge are attracted to the point and neutralise its charge",
                                                        "Ions of the same charge are repelled: an 'electric wind'", "This continuous movement of ions removes charge from the point"],
             note="Van de Graaff with a pointed object near a candle flame: the flame is blown away from the point. The dome is smooth so charge does not leak.",
             plan="Point discharge; Van de Graaff and candle flame demonstration."),
        dict(k="table", t="Everyday static", m=8, w=[3.0, 9.1], head=["Situation", "What happens"],
             rows=[["Synthetic clothes", "Crackling (tiny sparks) and clinging"], ["Fuel, flour, gases", "Sparks can ignite vapours and powders"],
                   ["Aircraft", "Charge leaks away through static discharge wicks (point discharge); conducting tyres on landing"],
                   ["Lightning", "A huge flow of electrons from cloud to cloud or cloud to ground"],
                   ["Lightning conductor", "A pointed rod joined by thick copper strip to a buried copper plate: the charge flows safely to ground"]],
             plan="Everyday static and lightning protection."),
        dict(k="check", t="Practice", m=26, qs=[("Where does static charge sit on a conductor?", "On the outside surface"),
                                                ("Why is the Van de Graaff dome smooth?", "So the charge stays on it and does not leak away by point discharge"),
                                                ("Explain how a static wick on an aircraft works.", "It is a thin pointed rod; charge leaks away from it by point discharge"),
                                                ("Why are fuel tankers earthed before unloading?", "To stop charge building up and causing a spark"),
                                                ("Name two ways ions form in air.", "For example: UV from the Sun, cosmic rays, radiation from rocks, lightning")],
             plan="Practice questions.")],
    exit=[("Where does charge build up on a pear-shaped conductor?", "At the pointed end"), ("What is point discharge?", "Loss of charge from a sharp point by ions in the air"),
          ("How does a lightning conductor protect a building?", "The strike hits the rod and the charge flows safely to ground")],
    homework="Point discharge and lightning questions on the FIOS Chapter 18 Student Worksheet.",
    resources=RES + ["Van de Graaff generator, candle (if available)", "FIOS Chapter 18 Worked Examples (PDF)"],
    support="Give a numbered point-discharge flow chart.",
    stretch="Explain why charge inside a hollow conductor is zero.",
    misconceptions=["Saying charge sits inside a conductor."],
    safety="Van de Graaff: students with heart conditions or pacemakers must not touch it. Discharge the dome after use. Keep the candle away from loose clothing and hair.",
)

L4 = dict(
    title="Coulomb's law and electric fields (HL formulae)",
    spec=[S1, S2],
    intentions=["Describe the factors affecting the force between charges", "HL: use Coulomb's law F = (1/4πε)(q₁q₂/d²)", "Apply the inverse square law",
                "Describe electric fields and draw field lines", "HL: use E = F ÷ q"],
    prior="Lessons 1–3; Chapter 10 (Newton's law of gravitation).",
    starter=[("1 μC in C?", "10⁻⁶ C"), ("0.30² =", "0.09"), ("Gravitation: F ∝ ?", "1/d²"), ("Where does charge collect on a conductor?", "At points")],
    blocks=[
        dict(k="formula", t="HL: Coulomb's law", m=5, f="F = (1 ÷ 4πε) × (q₁q₂ ÷ d²)",
             where=[("F", "force", "N"), ("q", "charges", "C"), ("d", "distance between them", "m"), ("ε", "permittivity: ε₀ = 8.9 × 10⁻¹² F m⁻¹ in air", "F m⁻¹")],
             pts=["The force is greatest in a vacuum"], plan="Coulomb's law."),
        dict(k="example", t="HL: force between two charges", m=5, q="Charges of 2.0 μC and 3.0 μC are 0.30 m apart in air. Find the force between them.",
             steps=["1 ÷ (4π × 8.9 × 10⁻¹²) = 8.94 × 10⁹", "q₁q₂ ÷ d² = (2.0 × 10⁻⁶ × 3.0 × 10⁻⁶) ÷ 0.30² = 6.7 × 10⁻¹¹", "F = 8.94 × 10⁹ × 6.7 × 10⁻¹¹"],
             ans="0.60 N (repulsive)", plan="Worked example."),
        dict(k="concept", t="Features of the force", m=5, pts=["Inverse square: double the distance, force 4 times smaller; halve it, 4 times bigger",
                                                              "The force on each charge is the same size (Newton's third law)", "Attractive for unlike charges, repulsive for like charges",
                                                              "Like gravitation, an inverse square law; but gravity only attracts and is far weaker"],
             plan="Inverse square law and comparison with gravitation."),
        dict(k="image", t="Electric field lines", img="ch18_fields.png", m=5, cap="Field lines show the direction of the force on a positive charge. Closer lines: stronger field.",
             plan="Electric fields and field-line patterns."),
        dict(k="formula", t="HL: electric field strength", m=4, f="E = F ÷ q", where=[("E", "field strength", "N C⁻¹ (= V m⁻¹)"), ("F", "force", "N"), ("q", "charge", "C")],
             pts=["E is a vector: its direction is the force on a +1 C charge", "A +4 C charge feels 80 000 N: E = 20 000 N C⁻¹"], plan="Electric field strength."),
        dict(k="check", t="Exam practice", m=24, qs=[("Distance between two charges is tripled. Force?", "9 times smaller"),
                                                     ("HL: two 1.0 μC charges 0.10 m apart in air. Force?", "8.94 × 10⁹ × 10⁻¹² ÷ 0.01 ≈ 0.89 N"),
                                                     ("A 2.0 μC charge in a field of 5000 N C⁻¹. Force?", "0.010 N"),
                                                     ("Which way do field lines point near a negative charge?", "Towards it"),
                                                     ("Is the force bigger on the bigger charge?", "No: equal and opposite")],
             plan="Exam-style questions; then FIOS Chapter 18 Chapter Test.")],
    exit=[("Write Coulomb's law.", "F = (1/4πε)(q₁q₂/d²)"), ("Unit of E?", "N C⁻¹ (or V m⁻¹)"), ("Distance halved: force?", "4 times bigger")],
    homework="FIOS Chapter 18 Chapter Test.",
    resources=RES + ["FIOS Chapter 18 Worked Examples (PDF)", "FIOS Chapter 18 Chapter Test (PDF)"],
    support="Give a calculation frame: convert μC → C, cm → m, square d.",
    stretch="Find the resultant force on a charge between two others (vector sum).",
    misconceptions=["Forgetting to square d.", "Using cm instead of m."],
)

CH = dict(n=18, title="Static Electricity", spec=[S1, S2], lessons=[L1, L2, L3, L4])
