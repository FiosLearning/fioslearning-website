"""Chapter 25: Magnets and Magnetic Fields. Content follows the FIOS Chapter 25 revision notes."""
import numpy as np
from art import *

RES = ["FIOS Chapter 25 Revision Notes (PDF)", "FIOS Chapter 25 Keywords and Definitions (PDF)"]
S4 = "Strand 3.4: Magnetic fields around permanent and temporary magnets"

def art():
    f, ax = fig(9, 5.2); ax.set_xlim(-4, 4); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
    Y, X = np.mgrid[-2.6:2.6:400j, -4:4:560j]
    r1 = np.hypot(X - 1.0, Y) + 1e-9; r2 = np.hypot(X + 1.0, Y) + 1e-9
    psi = (X - 1.0) / r1 - (X + 1.0) / r2          # axisymmetric field-line function: N at x = +1, S at x = -1
    psi[(np.abs(X) < 1.25) & (np.abs(Y) < 0.42)] = np.nan
    cs = ax.contour(X, Y, psi, levels=[-1.5, -1.1, -0.7, -0.35], colors=[BLUE], linewidths=1.6, linestyles="solid")
    cs2 = ax.contour(X, -Y, psi, levels=[-1.5, -1.1, -0.7, -0.35], colors=[BLUE], linewidths=1.6, linestyles="solid")
    for c in (cs, cs2):
        for seg in c.allsegs:
            for p in seg:
                if len(p) < 20: continue
                k = np.argmax(np.abs(p[:, 1])); x, y = p[k]
                if abs(x) < 3.5 and 0.5 < abs(y) < 2.5:
                    ax.annotate("", xy=(x - 0.12, y), xytext=(x + 0.05, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=15))
    ax.plot([1.25, 3.9], [0, 0], color=BLUE, lw=1.6); ax.plot([-3.9, -1.25], [0, 0], color=BLUE, lw=1.6)
    ax.annotate("", xy=(2.9, 0), xytext=(2.6, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=15))
    ax.annotate("", xy=(-2.6, 0), xytext=(-2.9, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=15))
    ax.add_patch(Rectangle((-1.25, -0.42), 1.25, 0.84, fc="#e5edf7", ec=INK, lw=2)); ax.add_patch(Rectangle((0, -0.42), 1.25, 0.84, fc="#f4d5d0", ec=INK, lw=2))
    ax.text(-0.62, 0, "S", ha="center", va="center", fontsize=22, fontweight="bold", color=BLUE); ax.text(0.62, 0, "N", ha="center", va="center", fontsize=22, fontweight="bold", color=RED)
    save(f, "ch25_bar.png")
    f, ax = fig(5.5, 5.2); ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
    for r in (0.7, 1.3, 1.95):
        ax.add_patch(Circle((0, 0), r, fc="none", ec=BLUE, lw=1.8))
        ax.annotate("", xy=(-0.01, r), xytext=(0.15, r), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.8, mutation_scale=16))
    ax.add_patch(Circle((0, 0), 0.22, fc="white", ec=INK, lw=2)); ax.plot(0, 0, "o", color=INK, ms=5)
    ax.text(0, -2.45, "current out of the page: field anticlockwise", ha="center", fontsize=12, color=INK)
    save(f, "ch25_wire.png")
    f, ax = blank(8, 4.4, (0, 10), (0, 5.4))
    ax.add_patch(Rectangle((2.2, 2.2), 5.6, 1.0, fc="#C9CED6", ec=MUTE, lw=1.5))
    ax.text(5.0, 3.85, "coil wound on a soft iron core", ha="center", fontsize=12, color=INK)
    for x in np.linspace(2.4, 7.6, 12): ax.add_patch(Ellipse((x, 2.7), 0.32, 1.7, fc="none", ec="#B8741A", lw=2.2))
    ax.plot([2.4, 1.6, 1.6], [1.85, 1.85, 0.8], color="#B8741A", lw=2.2); ax.plot([7.6, 8.4, 8.4], [1.85, 1.85, 0.8], color="#B8741A", lw=2.2)
    ax.text(1.55, 0.45, "to supply", ha="center", fontsize=11, color="#B8741A"); ax.text(8.45, 0.45, "to supply", ha="center", fontsize=11, color="#B8741A")
    for y in (4.25, 1.15):
        ax.annotate("", xy=(2.6, y), xytext=(7.4, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.8, mutation_scale=15, connectionstyle="arc3,rad=%s" % ("0.35" if y > 3 else "-0.35")))
    ax.text(8.55, 2.7, "N", ha="center", va="center", fontsize=22, fontweight="bold", color=RED); ax.text(1.45, 2.7, "S", ha="center", va="center", fontsize=22, fontweight="bold", color=BLUE)
    ax.text(5.0, 5.15, "field outside runs from N to S, like a bar magnet", ha="center", fontsize=12, color=BLUE)
    save(f, "ch25_solenoid.png")

L1 = dict(
    title="Magnets and magnetic fields",
    spec=[S4],
    intentions=["State the basic properties of magnets", "Define a magnetic field and its direction", "Draw field lines for a bar magnet", "Use a plotting compass to map a field"],
    prior="Junior Cycle: magnets and compasses.",
    starter=[("Like poles ___ .", "Repel"), ("Name a magnetic metal.", "Iron (also nickel, cobalt)"), ("Which way does a compass point?", "North"), ("Can you have a north pole on its own?", "No: poles come in pairs")],
    blocks=[
        dict(k="concept", t="Properties of magnets", m=6, pts=["The Greeks knew lodestone (magnetite) attracted iron over 2400 years ago", "A freely suspended magnet turns until one end points north",
                                                              "North-seeking (N) and south-seeking (S) poles; poles always occur in pairs", "Like poles repel; unlike poles attract"],
             note="Suspend a bar magnet on a thread and let it settle; then show attraction and repulsion between two magnets.", plan="Properties of magnets; demonstrations."),
        dict(k="define", t="Magnetic fields", m=5, items=[("Magnetic field", "The space around a magnet where it exerts a force on other magnets or ferromagnetic materials"),
                                                          ("Direction", "The direction of the force on a north pole placed there"), ("Field line", "A line showing that direction; plotting compasses line up along it")],
             plan="Define a magnetic field and its direction."),
        dict(k="image", t="Field of a bar magnet", img="ch25_bar.png", m=6, cap="Lines run from N to S outside the magnet, are closest where the field is strongest, and never cross.",
             plan="Field-line pattern of a bar magnet."),
        dict(k="task", t="Mapping a field", m=15, pts=["Place a bar magnet on paper and draw round it", "Put a plotting compass near the N pole and mark where the needle points",
                                                     "Move the compass to that mark and repeat; join the dots into a line with an arrow", "Repeat from other starting points; compare with iron filings"],
             note="Iron filings on a sheet over the magnet give a quick overall pattern.", plan="Class activity: mapping the field with plotting compasses and iron filings."),
        dict(k="check", t="Practice", m=16, qs=[("Which direction do field lines point outside a magnet?", "From north to south"), ("Where is the field strongest?", "Near the poles, where lines are closest"),
                                                ("Why can field lines never cross?", "The field can only have one direction at any point"),
                                                ("Why does a compass point north?", "It lines up with the Earth's magnetic field")],
             plan="Practice questions.")],
    exit=[("Define the direction of a magnetic field.", "The direction of the force on a north pole"), ("Field lines outside a magnet run from?", "N to S"),
          ("How can you map a field?", "With plotting compasses or iron filings")],
    homework="Magnet questions on the FIOS Chapter 25 Student Worksheet.",
    resources=RES + ["Bar magnets, thread, plotting compasses, iron filings, paper", "FIOS Chapter 25 Student Worksheet (PDF)"],
    support="Give a bar magnet outline to draw field lines on.",
    stretch="Sketch the field between two north poles facing each other.",
    misconceptions=["Drawing field lines that cross or have no arrows.", "Drawing lines from S to N outside the magnet."],
    safety="Keep magnets away from phones and computers. Iron filings: avoid contact with eyes; wash hands.",
)

L2 = dict(
    title="Magnetic effect of a current; electromagnets",
    spec=[S4],
    intentions=["Describe Oersted's discovery", "Use the right-hand grip rule for a straight wire, a loop and a solenoid", "Explain how to strengthen a solenoid and make an electromagnet",
                "Describe uses of permanent and temporary magnets"],
    prior="Lesson 1.",
    starter=[("Field lines run from ___ to ___ outside a magnet.", "N to S"), ("Direction of conventional current?", "+ to −"), ("Define field direction.", "Force on a north pole"),
             ("Can field lines cross?", "No")],
    blocks=[
        dict(k="concept", t="Oersted's discovery", m=5, pts=["A current-carrying conductor has a magnetic field around it while the current flows", "When the current stops, the field disappears",
                                                            "Show it: a compass under a wire deflects when the current is switched on"],
             note="The FIOS notes say the slides give 1819 on one slide and 1820 on another for Oersted's discovery; check before quoting a date.", plan="Oersted's discovery; compass demonstration."),
        dict(k="image", t="Field around a straight wire", img="ch25_wire.png", m=5, cap="Right-hand grip rule: thumb along the conventional current, fingers curl in the direction of the field.",
             plan="The right-hand grip rule."),
        dict(k="concept", t="Loops, coils and solenoids", m=7, pts=["Loop: field lines come out of the N side and go in at the S side", "A coil of several loops gives the same shape but a stronger field",
                                                                   "Solenoid: a long coil with a bar-magnet field. Looking at one end: anticlockwise current is N, clockwise is S",
                                                                   "Stronger solenoid: more turns, more current, or a ferrous (soft iron) core"],
             plan="Fields of loops, coils and solenoids."),
        dict(k="concept", t="Electromagnets", m=4, img="ch25_solenoid.png", pts=["A soft iron core inside a solenoid: an electromagnet", "It is magnetised only while current flows: a temporary magnet"],
             note="Wind wire on a nail and pick up paper clips; switch off to drop them.", plan="Electromagnet demonstration."),
        dict(k="table", t="Uses of magnets", m=6, w=[3.0, 9.1], head=["Area", "Example"],
             rows=[["Electrical devices", "Motors, generators, loudspeakers, headphones"], ["Recycling", "Electromagnets separate iron and steel from other materials"],
                   ["Scrap yards", "Electromagnets lift and release scrap"], ["Medicine", "MRI uses an extremely strong field to image the body"],
                   ["Trains", "Maglev: electromagnets lift the train to reduce friction"], ["Navigation", "The magnetic compass"]],
             plan="Uses of permanent and temporary magnets."),
        dict(k="check", t="Exam practice", m=21, qs=[("Which hand is used for the grip rule?", "Right hand"), ("Give two ways to strengthen a solenoid.", "More turns; more current; a soft iron core"),
                                                     ("Why use soft iron for an electromagnet's core?", "It loses its magnetism when the current is switched off"),
                                                     ("Looking at a solenoid end, the current is clockwise. Which pole?", "South"), ("Why is an electromagnet used in a scrap yard?", "It can be switched on and off to lift and release scrap")],
             plan="Exam-style questions; then FIOS Chapter 25 Chapter Test.")],
    exit=[("Who discovered the magnetic effect of a current?", "Oersted"), ("Grip rule: what does the thumb show?", "Conventional current"), ("What is an electromagnet?", "A solenoid with a soft iron core")],
    homework="FIOS Chapter 25 Chapter Test.",
    resources=RES + ["Compass, straight wire, low-voltage supply, solenoid, iron nail, paper clips", "FIOS Chapter 25 Chapter Test (PDF)"],
    support="Give a picture card of the right-hand grip rule.",
    stretch="Explain why an electromagnet is better than a permanent magnet for a recycling plant.",
    misconceptions=["Using the left hand for the grip rule.", "Thumb along electron flow."],
    safety="Wires carrying current get hot: keep currents small and switch off between readings.",
)

CH = dict(n=25, title="Magnets and Magnetic Fields", spec=[S4], lessons=[L1, L2])
