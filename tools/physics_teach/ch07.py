"""Chapter 7: Vectors and Scalars. Content follows the FIOS Chapter 7 revision notes and Experiment 3."""
import math
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 7 Revision Notes (PDF)", "FIOS Chapter 7 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.2: Forces acting on a particle", "Unifying strand: Modelling in Physics"]

def vec(ax, x1, y1, x2, y2, col, lab=None, off=(0, 0), ls="-", lw=3.2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=26, color=col, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, zorder=3))
    if lab: ax.text((x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1], lab, fontsize=18, color=col, fontweight="bold", ha="center", va="center")

def art():
    f, axs = plt.subplots(1, 2, figsize=(13, 5), dpi=150); f.patch.set_alpha(0)
    A = (4.0, 0.0); B = (1.6, 2.6)
    for ax, t in zip(axs, ("Parallelogram law: tail to tail", "Triangle law: tail to head")):
        ax.set_xlim(-0.6, 6.6); ax.set_ylim(-0.8, 3.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=17, color=INK, fontweight="bold")
    ax = axs[0]
    vec(ax, 0, 0, *A, BLUE, "A", (0, -0.35)); vec(ax, 0, 0, *B, GREEN, "B", (-0.35, 0.1))
    ax.plot([A[0], A[0] + B[0]], [A[1], A[1] + B[1]], color=MUTE, ls="--", lw=1.8); ax.plot([B[0], A[0] + B[0]], [B[1], A[1] + B[1]], color=MUTE, ls="--", lw=1.8)
    vec(ax, 0, 0, A[0] + B[0], A[1] + B[1], RED, "R", (0.1, 0.45))
    ax = axs[1]
    vec(ax, 0, 0, *A, BLUE, "A", (0, -0.35)); vec(ax, A[0], A[1], A[0] + B[0], A[1] + B[1], GREEN, "B", (0.4, 0))
    vec(ax, 0, 0, A[0] + B[0], A[1] + B[1], RED, "R", (-0.35, 0.4))
    save(f, "ch07_laws.png")
    f, ax = blank(8, 5.2, (-0.8, 8.2), (-0.9, 5.3))
    v, th = 8.0, math.radians(30); x, y = v * math.cos(th), v * math.sin(th)
    ax.plot([0, x, x], [0, 0, y], color=MUTE, ls="--", lw=1.6)
    vec(ax, 0, 0, x, 0, BLUE, "x = v cos θ", (0, -0.45)); vec(ax, 0, 0, 0, y, GREEN, None)
    ax.text(-0.25, y / 2, "y = v sin θ", rotation=90, ha="right", va="center", fontsize=18, color=GREEN, fontweight="bold")
    vec(ax, 0, 0, x, y, RED, "v", (-0.3, 0.45))
    ax.plot([0, x], [y, y], color=MUTE, ls="--", lw=1.6)
    ax.add_patch(Arc((0, 0), 2.4, 2.4, theta1=0, theta2=30, color=INK, lw=1.8)); ax.text(1.55, 0.38, "θ", fontsize=19)
    save(f, "ch07_components.png")

L1 = dict(
    title="Scalars, vectors and resultants",
    spec=SPEC[:1],
    intentions=["Define scalar and vector quantities and give examples of each", "Represent a vector as an arrow",
                "Define the resultant of two vectors", "Find the resultant of vectors in a straight line, using + and − for direction"],
    prior="Chapter 5: distance and displacement; speed and velocity.",
    starter=[("Is distance a scalar or a vector?", "Scalar"), ("Is velocity a scalar or a vector?", "Vector"), ("Unit of force?", "newton (N)"),
             ("What is magnitude?", "The size of a quantity: the number and its unit")],
    blocks=[
        dict(k="table", t="Scalars and vectors", m=10, w=[3.0, 4.55, 4.55], head=["", "Scalar", "Vector"],
             rows=[["Has", "Magnitude only", "Magnitude and direction"],
                   ["Examples", "mass, length, time, speed, temperature, power, frequency, charge, pressure, volume", "force, displacement, velocity, acceleration, momentum, field strength"],
                   ["Resultant", "Add the magnitudes", "Take direction into account"]],
             plan="Define scalar and vector; sort a list of quantities into the two groups."),
        dict(k="concept", t="Drawing vectors", m=5, pts=["A vector is drawn as an arrow", "The length of the arrow represents the magnitude (to scale)",
                                                         "The direction of the arrow shows the direction of the vector"],
             plan="Represent vectors as scaled arrows."),
        dict(k="define", t="Resultant", m=4, items=[("Resultant", "The single vector that, acting alone, has the same effect as two or more vectors acting together"),
                                                    ("Net force", "The resultant of all the forces acting on an object")],
             plan="Define resultant and net force."),
        dict(k="concept", t="Vectors in a straight line", m=7, pts=["Same direction: add the magnitudes. 10 m east + 5 m east = 15 m east",
                                                                     "Opposite directions: make one direction positive and the other negative",
                                                                     "5 m s⁻¹ + (−3 m s⁻¹) = 2 m s⁻¹",
                                                                     "10 N + (−6 N) = 4 N, in the direction of the larger force"],
             plan="Resultants of vectors in one dimension using signs."),
        dict(k="check", t="Practice", m=22, qs=[
            ("Sort into scalar or vector: mass, force, speed, momentum.", "Scalar: mass, speed. Vector: force, momentum"),
            ("Forces of 8 N and 5 N act in the same direction. Resultant?", "13 N in that direction"),
            ("Forces of 8 N east and 5 N west. Resultant?", "3 N east"),
            ("A boat moves at 6 m s⁻¹ upstream in a river flowing at 2 m s⁻¹. Resultant velocity?", "4 m s⁻¹ upstream"),
            ("Three forces: 4 N left, 10 N right, 2 N left. Net force?", "4 N right")],
             plan="Practice sorting quantities and finding one-dimensional resultants.")],
    exit=[("Define a vector quantity.", "A quantity with magnitude and direction"), ("Give two scalars.", "Any two: mass, time, speed, temperature, energy …"),
          ("12 N up and 20 N down. Resultant?", "8 N down")],
    homework="Scalar and vector questions on the FIOS Chapter 7 Student Worksheet.",
    resources=RES + ["FIOS Chapter 7 Student Worksheet (PDF)", "FIOS Chapter 7 Card Sort and Dominoes (Games PDF)"],
    support="Give cards with each quantity to sort physically.",
    stretch="Is it possible for two vectors of 3 N and 4 N to have a resultant of 0? Of 7 N? Of 1 N?",
    misconceptions=["Treating speed and velocity as the same.", "Forgetting + and − for opposite directions."],
)

L2 = dict(
    title="Adding vectors in two dimensions (HL)",
    spec=SPEC[:1] + [s for s in [xspec(3)] if s],
    level="Higher Level",
    intentions=["Use the parallelogram law and the triangle law to find a resultant", "Calculate the resultant of two perpendicular vectors",
                "Carry out the experiment to verify the law of addition of vectors"],
    prior="Lesson 1. Pythagoras and tan from maths.",
    room="Lab",
    starter=[("Define resultant.", "The single vector with the same effect as the vectors acting together"), ("6 N right and 9 N left: resultant?", "3 N left"),
             ("3² + 4² = ?", "25"), ("tan⁻¹(1) = ?", "45°")],
    blocks=[
        dict(k="image", t="The law of addition of vectors", img="ch07_laws.png", m=8, cap="Both laws always give the same resultant R. They work for any type of vector.",
             plan="Parallelogram (tail to tail) and triangle (tail to head) laws; draw both on the board."),
        dict(k="example", t="Perpendicular forces", m=6, q="A cart is pulled by 50 N upwards and 86.6 N to the right. Find the resultant.",
             steps=["Resultant = √(50.0² + 86.6²) = √(2500 + 7500) = 100 N", "Angle = tan⁻¹(50.0 ÷ 86.6) = 30° above the horizontal"], ans="100 N at 30° above the horizontal",
             plan="Worked example: resultant of perpendicular vectors by Pythagoras and tan."),
        dict(k="concept", t="Finding a resultant by experiment", m=4, pts=["If three forces keep a particle at rest, the resultant of any two is equal and opposite to the third",
                                                                            "So to find the resultant of X and Y, find the force Z that balances them",
                                                                            "The resultant has the same size as Z and the opposite direction"],
             plan="Explain the principle behind Experiment 3."),
        labfrom(3, 22, plan="Experiment 3: groups balance three forces with newton balances, draw the vectors to scale and compare the parallelogram resultant with the third force."),
        dict(k="check", t="Practice", m=8, qs=[
            ("Forces of 6 N east and 8 N north. Find the resultant.", "10 N at tan⁻¹(8 ÷ 6) = 53° north of east"),
            ("Which law draws vectors tail to head?", "The triangle law"),
            ("Can you add perpendicular vectors by adding their sizes?", "No: use √(a² + b²)")],
             plan="Practice questions on perpendicular resultants.")],
    exit=[("5 m s⁻¹ north and 12 m s⁻¹ east: size of resultant?", "13 m s⁻¹"), ("Name the two laws of vector addition.", "Parallelogram law and triangle law"),
          ("Three forces balance. How is the resultant of two related to the third?", "Equal in size and opposite in direction")],
    homework="Write up Experiment 3 with the scale diagram.",
    resources=RES + ["Three newton balances (or pulleys and weights), string, ring, protractor, ruler", "FIOS Experiment lab: Experiment 3 (physics/#lab-3)"],
    support="Give a scale (1 cm = 1 N) and squared paper.",
    stretch="Find the resultant of 20 N east and 15 N at 60° north of east by scale drawing.",
    misconceptions=["Adding perpendicular vectors by adding magnitudes.", "Mixing up tail-to-tail and tail-to-head."],
)

L3 = dict(
    title="Resolving vectors into components (HL)",
    spec=SPEC,
    level="Higher Level",
    intentions=["Explain what resolving a vector means", "Resolve a vector into perpendicular components using x = v cos θ and y = v sin θ",
                "Use components to solve problems"],
    prior="Lesson 2. sin, cos and tan from maths.",
    starter=[("6 N and 8 N at right angles: resultant?", "10 N"), ("cos 60° = ?", "0.5"), ("sin 30° = ?", "0.5"),
             ("Name the law that draws vectors tail to tail.", "The parallelogram law")],
    blocks=[
        dict(k="define", t="Resolving a vector", m=5, items=[("Resolving", "Expressing a vector as two perpendicular vectors whose resultant is the original vector"),
                                                             ("Components", "The two perpendicular vectors. Each one is the complete effect of the vector in its direction")],
             plan="Define resolving and components."),
        dict(k="image", t="Components", img="ch07_components.png", m=6, cap="θ is the angle between the vector and the x-direction.",
             plan="Draw the rectangle with the vector as the diagonal; derive x = v cos θ and y = v sin θ."),
        dict(k="concept", t="How to resolve a vector", m=5, pts=["At the tail of the vector, draw the two perpendicular directions",
                                                                 "Complete the rectangle with the vector as the diagonal",
                                                                 "Find the angle θ between one component and the vector",
                                                                 "Calculate x = v cos θ and y = v sin θ"],
             plan="Step-by-step method for resolving."),
        dict(k="example", t="Pulling a cart", m=6, q="A 100 N force pulls a cart at 30° above the horizontal. Find the horizontal and vertical components.",
             steps=["Horizontal: x = 100 cos 30° = 86.6 N", "Vertical: y = 100 sin 30° = 50.0 N",
                    "If the cart weighs less than 50.0 N it lifts off the ground; a force of 86.6 N to the left is needed to keep it from moving horizontally"],
             ans="86.6 N horizontal; 50.0 N vertical", plan="Worked example: components of a pulling force."),
        dict(k="check", t="Practice", m=26, qs=[
            ("Resolve 20 N at 40° above the horizontal.", "x = 15.3 N, y = 12.9 N"),
            ("A velocity of 30 m s⁻¹ at 60° to the horizontal. Horizontal component?", "30 cos 60° = 15 m s⁻¹"),
            ("A 50 N force acts at 25° to the vertical. Vertical component?", "50 cos 25° = 45.3 N"),
            ("Components of 12 N and 5 N. What was the original vector?", "13 N at tan⁻¹(5 ÷ 12) = 22.6° to the 12 N component"),
            ("Why must the calculator be in degree mode?", "The angles are given in degrees")],
             plan="Practice resolving; finish with FIOS Chapter 7 Examination Questions.")],
    exit=[("Write the formulae for the components of v at angle θ to the x-axis.", "x = v cos θ, y = v sin θ"),
          ("Resolve 10 N at 30° to the horizontal.", "8.66 N horizontal, 5.0 N vertical"), ("What does each component represent?", "The complete effect of the vector in that direction")],
    homework="FIOS Chapter 7 Chapter Test.",
    resources=RES + ["FIOS Chapter 7 Examination Questions (PDF)", "FIOS Chapter 7 Chapter Test (PDF)"],
    support="Give a labelled rectangle template to fill in.",
    stretch="A box on a 30° slope weighs 100 N. Find the components of its weight along and at right angles to the slope (50 N and 86.6 N).",
    misconceptions=["Mixing up cos and sin: x = v cos θ only when θ is measured from the x-direction.", "Calculator in radian mode."],
)

CH = dict(n=7, title="Vectors and Scalars", spec=SPEC + [s for s in [xspec(3)] if s], lessons=[L1, L2, L3])
