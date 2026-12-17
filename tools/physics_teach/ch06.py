"""Chapter 6: Acceleration. Content follows the FIOS Chapter 6 revision notes and Experiments 2, 9 and 10."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 6 Revision Notes (PDF)", "FIOS Chapter 6 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.1: Particle motion in a straight line", "Strand 1.5: Forces acting in a gravitational field"]

def art():
    f, ax = graph("time (s)", "velocity (m s⁻¹)", 8, 4.8)
    ax.plot([0, 6], [4, 16], color=BLUE, lw=3)
    ax.fill_between([0, 6], 0, 4, color="#FFF0C2"); ax.fill_between([0, 6], [4, 4], [4, 16], color="#D6E6F5")
    ax.text(3, 2, "rectangle: 4 × 6 = 24 m", ha="center", fontsize=15); ax.text(4.0, 7.6, "triangle:\n½ × 6 × 12 = 36 m", ha="center", fontsize=15)
    ax.text(0.2, 15.5, "slope = (16 − 4) ÷ 6 = 2 m s⁻²", fontsize=15, color=RED, fontweight="bold")
    ax.set_xlim(0, 6.5); ax.set_ylim(0, 18)
    save(f, "ch06_vt_area.png")
    f, axs = plt.subplots(1, 4, figsize=(15, 3.8), dpi=150); f.patch.set_alpha(0)
    shapes = [("Constant velocity", [0, 6], [3, 3]), ("Constant acceleration\nfrom rest", [0, 6], [0, 5]),
              ("Constant deceleration", [0, 6], [5, 1]), ("Speeds up, steady,\nthen slows to rest", [0, 2, 4, 6], [0, 4, 4, 0])]
    for ax, (t, x, y) in zip(axs, shapes):
        ax.plot(x, y, color=BLUE, lw=3); ax.set_xlim(0, 6.3); ax.set_ylim(0, 6); ax.set_xticks([]); ax.set_yticks([])
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
        ax.set_xlabel("t", fontsize=15); ax.set_ylabel("v", fontsize=15, rotation=0, labelpad=10); ax.set_title(t, fontsize=15, color=INK, fontweight="bold")
    save(f, "ch06_vt_shapes.png")

L1 = dict(
    title="Acceleration",
    spec=SPEC[:1],
    intentions=["Define acceleration and give its unit", "Explain that speeding up, slowing down and changing direction are all acceleration",
                "Use a = (v − u) ÷ t, including negative acceleration (deceleration)", "Explain constant (uniform) acceleration"],
    prior="Chapter 5: velocity.",
    starter=[("Define velocity.", "Rate of change of displacement with respect to time"), ("Unit of velocity?", "m s⁻¹"),
             ("What does the slope of a displacement–time graph give?", "Velocity"), ("Is velocity a scalar or vector?", "Vector")],
    blocks=[
        dict(k="concept", t="What is acceleration?", m=6, pts=["An object accelerates if its velocity changes in any way: speeding up, slowing down, or changing direction",
                                                               "A car going round a bend at a steady speed is accelerating, because its direction changes"],
             plan="Introduce acceleration as any change in velocity."),
        dict(k="formula", t="Acceleration", m=5, f="a = (v − u) ÷ t",
             where=[("a", "acceleration", "m s⁻²"), ("v", "final velocity", "m s⁻¹"), ("u", "initial velocity", "m s⁻¹"), ("t", "time", "s")],
             pts=["Acceleration is the rate of change of velocity. It is a vector"], plan="Define acceleration; give the formula and unit."),
        dict(k="example", t="Speeding up", m=4, q="A car speeds up from 5 m s⁻¹ to 20 m s⁻¹ in 6 s. Find its acceleration.",
             steps=["a = (v − u) ÷ t = (20 − 5) ÷ 6"], ans="2.5 m s⁻²", plan="Worked example: speeding up."),
        dict(k="example", t="Slowing down", m=4, q="A cyclist slows from 12 m s⁻¹ to rest in 4 s. Find the acceleration.",
             steps=["a = (0 − 12) ÷ 4", "The negative sign means deceleration"], ans="−3 m s⁻²", plan="Worked example: deceleration."),
        dict(k="concept", t="Constant (uniform) acceleration", m=5, pts=["The velocity changes at the same steady rate",
                                                                          "The average acceleration between any two points is the same",
                                                                          "This chapter only deals with constant acceleration"],
             plan="Define constant acceleration."),
        dict(k="check", t="Practice", m=24, qs=[
            ("A train goes from rest to 30 m s⁻¹ in 60 s. Acceleration?", "0.5 m s⁻²"),
            ("A car at 25 m s⁻¹ brakes to rest in 5 s. Acceleration?", "−5 m s⁻²"),
            ("A ball accelerates at 2 m s⁻² from 3 m s⁻¹ for 4 s. Final velocity?", "3 + 2 × 4 = 11 m s⁻¹"),
            ("How long does it take to go from 10 to 40 m s⁻¹ at 3 m s⁻²?", "(40 − 10) ÷ 3 = 10 s"),
            ("Give the unit of acceleration.", "m s⁻²")],
             plan="Practice using a = (v − u) ÷ t and rearranging it.")],
    exit=[("Define acceleration.", "Rate of change of velocity with respect to time"), ("20 m s⁻¹ to 8 m s⁻¹ in 3 s: acceleration?", "−4 m s⁻²"),
          ("Is a car going round a roundabout at steady speed accelerating?", "Yes: its direction (so its velocity) is changing")],
    homework="Acceleration questions on the FIOS Chapter 6 Student Worksheet.",
    resources=RES + ["FIOS Chapter 6 Student Worksheet (PDF)"],
    support="Give a worked template: write u, v, t, then substitute.",
    stretch="Explain why a negative acceleration does not always mean slowing down (it depends on the direction of motion).",
    misconceptions=["Writing the unit as m s⁻¹.", "Forgetting that changing direction is acceleration."],
)

L2 = dict(
    title="The equations of motion",
    spec=SPEC[:1],
    intentions=["Use v = u + at, s = ut + ½at² and v² = u² + 2as", "Choose the right equation from the three known quantities", "(HL) Derive the three equations"],
    prior="Lesson 1: a = (v − u) ÷ t.",
    starter=[("Write the formula for acceleration.", "a = (v − u) ÷ t"), ("5 to 15 m s⁻¹ in 2 s: a?", "5 m s⁻²"), ("What does u stand for?", "Initial velocity"),
             ("6² = ?", "36")],
    blocks=[
        dict(k="formula", t="Equations of motion (constant acceleration)", m=6, f="v = u + at      s = ut + ½at²      v² = u² + 2as",
             where=[("u", "initial velocity", "m s⁻¹"), ("v", "final velocity", "m s⁻¹"), ("a", "acceleration", "m s⁻²"), ("t", "time", "s"), ("s", "displacement", "m")],
             plan="Give the three equations of motion and the symbols."),
        dict(k="concept", t="Choosing the right equation", m=5, pts=["List u, v, a, s, t", "Write the three values you know and the one you want",
                                                                    "Pick the equation that contains those four and leaves out the fifth",
                                                                    "Substitute, solve, and give the unit"],
             plan="Teach the 'suvat' method for choosing an equation."),
        dict(k="example", t="Using all three", m=7, q="u = 4 m s⁻¹, a = 2 m s⁻², t = 6 s. Find v and s, then check with v² = u² + 2as.",
             steps=["v = u + at = 4 + 2 × 6 = 16 m s⁻¹", "s = ut + ½at² = 4 × 6 + ½ × 2 × 36 = 24 + 36 = 60 m", "Check: v² = 16 + 2 × 2 × 60 = 256, so v = 16 m s⁻¹, as before"],
             ans="v = 16 m s⁻¹, s = 60 m", plan="Worked example using all three equations."),
        dict(k="concept", t="Deriving the equations (Higher Level)", kick="Higher Level", m=8, pts=[
            "v = u + at: from a = (v − u) ÷ t, so at = v − u",
            "s = ut + ½at²: s = average velocity × time = ((u + v) ÷ 2)t. Substitute v = u + at",
            "v² = u² + 2as: square v = u + at to get v² = u² + 2uat + a²t² = u² + 2a(ut + ½at²) = u² + 2as"],
             plan="HL derivations of the three equations."),
        dict(k="check", t="Practice", m=22, qs=[
            ("A car accelerates from rest at 3 m s⁻² for 5 s. How far does it travel?", "s = ½ × 3 × 25 = 37.5 m"),
            ("A bike at 8 m s⁻¹ accelerates at 1 m s⁻² over 30 m. Final velocity?", "v² = 64 + 60 = 124, v = 11.1 m s⁻¹"),
            ("A car at 20 m s⁻¹ stops in 40 m. Deceleration?", "0 = 400 + 2a(40), a = −5 m s⁻²"),
            ("How long does the car in Q3 take to stop?", "0 = 20 − 5t, t = 4 s"),
            ("A plane needs 60 m s⁻¹ to take off and accelerates from rest at 2 m s⁻². Minimum runway length?", "3600 = 4s, s = 900 m")],
             plan="Practice choosing and using the equations; HL students write out one derivation from memory.")],
    exit=[("Which equation has no t in it?", "v² = u² + 2as"), ("From rest, a = 4 m s⁻², t = 3 s. v?", "12 m s⁻¹"),
          ("From rest, a = 4 m s⁻², t = 3 s. s?", "½ × 4 × 9 = 18 m")],
    homework="Equations of motion questions in the FIOS Chapter 6 Worked Examples and Student Worksheet.",
    resources=RES + ["FIOS Chapter 6 Worked Examples (PDF)"],
    level="Higher and Ordinary (derivations are Higher Level)",
    support="Give a 'suvat' grid to fill in for each question.",
    stretch="Derive s = ((u + v) ÷ 2)t from the area under a velocity–time graph.",
    misconceptions=["Using an equation that needs a quantity you do not know.", "Forgetting to square t in s = ut + ½at²."],
)

L3 = dict(
    title="Velocity–time graphs and measuring acceleration",
    spec=SPEC[:1] + [s for s in [xspec(2)] if s],
    intentions=["Draw and interpret velocity–time graphs", "Find acceleration from the slope and distance from the area", "Carry out the experiment to measure constant acceleration"],
    prior="Lessons 1 and 2.",
    room="Lab",
    starter=[("Write v = u + at in words.", "Final velocity = initial velocity + acceleration × time"), ("What does the slope of a displacement–time graph give?", "Velocity"),
             ("Area of a triangle?", "½ × base × height"), ("From rest at 2 m s⁻² for 3 s: v?", "6 m s⁻¹")],
    blocks=[
        dict(k="image", t="Slope and area", img="ch06_vt_area.png", m=7, cap="Slope of a velocity–time graph = acceleration. Area under it = distance travelled (60 m here).",
             plan="Slope = acceleration, area = distance, using the u = 4, a = 2, t = 6 example."),
        dict(k="image", t="Reading the shape", img="ch06_vt_shapes.png", m=5, cap="Horizontal: constant velocity. Sloping up: speeding up. Sloping down: slowing down.",
             plan="Common velocity–time graph shapes."),
        labfrom(2, 24, plan="Experiment 2: groups measure u and v at two light gates and the time T between them, and calculate a = (v − u) ÷ T. (The notes also give a = (v² − u²) ÷ 2s using the gate separation.)"),
        dict(k="check", t="Check your understanding", m=12, qs=[
            ("A v–t graph goes from 0 to 20 m s⁻¹ in 5 s. Acceleration?", "4 m s⁻²"), ("Distance travelled in that time?", "½ × 5 × 20 = 50 m"),
            ("What does a horizontal line on a v–t graph mean?", "Constant velocity (zero acceleration)"),
            ("Light gates: u = 0.40 m s⁻¹, v = 0.80 m s⁻¹, s = 0.50 m. Find a.", "(0.64 − 0.16) ÷ 1.0 = 0.48 m s⁻²")],
             plan="Graph questions and an Experiment 2 calculation.")],
    exit=[("What does the area under a v–t graph give?", "Distance travelled (displacement)"), ("What does the slope give?", "Acceleration"),
          ("A line slopes down to the axis. Describe the motion.", "Constant deceleration to rest")],
    homework="Write up Experiment 2.",
    resources=RES + ["Runway, trolley with card, two light gates and timer, metre stick", "FIOS Experiment lab: Experiment 2 (physics/#lab-2)"],
    support="Give graph paper with axes drawn.",
    stretch="Explain why areas below the time axis count as displacement in the opposite direction.",
    misconceptions=["Mixing up slope (acceleration) and area (distance)."],
)

L4 = dict(
    title="Free fall and measuring g",
    spec=SPEC + [s for s in [xspec(9)] if s],
    intentions=["Explain that without air resistance all objects fall with the same acceleration g", "Use the equations of motion for falling objects and objects thrown upwards",
                "Carry out the experiment to measure g by free fall"],
    prior="Lessons 2 and 3.",
    room="Lab",
    starter=[("Write s = ut + ½at².", "Displacement = ut + ½at²"), ("Which equation has no s?", "v = u + at"),
             ("Area under a v–t graph?", "Distance travelled"), ("Do heavier objects fall faster in a vacuum?", "No")],
    blocks=[
        dict(k="concept", t="Acceleration due to gravity, g", m=6, pts=[
            "Without air resistance, all objects near the Earth's surface fall with the same acceleration, g ≈ 9.8 m s⁻²",
            "Coin and feather tube: with air the coin falls faster; with the air pumped out they fall together",
            "g varies slightly: 9.78 m s⁻² at the equator, 9.83 m s⁻² at the North Pole, 9.81 m s⁻² in Dublin",
            "Taking upwards as positive, a = −9.8 m s⁻², and a ball's velocity at the top is zero"],
             plan="Introduce g; show the coin and feather (or a video if no apparatus)."),
        dict(k="example", t="Dropped from 20 m", m=5, q="A ball is dropped from rest from a height of 20 m. How long does it take to land, and how fast is it going?",
             steps=["u = 0, a = 9.8 m s⁻², s = 20 m", "s = ½gt², so t = √(2s ÷ g) = √(40 ÷ 9.8) = 2.0 s", "v² = 2gs = 392, so v = 19.8 m s⁻¹"],
             ans="2.0 s; 19.8 m s⁻¹", plan="Worked example: object dropped from rest."),
        dict(k="example", t="Thrown upwards", m=5, q="A ball is thrown straight up at 20 m s⁻¹. How long to reach the top, and how high does it go?",
             steps=["Upwards positive: u = 20, v = 0 at the top, a = −9.8", "t = 20 ÷ 9.8 = 2.04 s", "s = u² ÷ 2g = 400 ÷ 19.6 = 20.4 m"],
             ans="2.04 s; 20.4 m", plan="Worked example: object thrown upwards."),
        labfrom(9, 22, plan="Experiment 9: groups measure t for at least six heights s and plot s against t²; g = 2 × slope."),
        dict(k="check", t="Practice", m=10, qs=[
            ("A stone falls from rest for 3 s. How fast is it going?", "9.8 × 3 = 29.4 m s⁻¹"),
            ("How far does it fall in that time?", "½ × 9.8 × 9 = 44.1 m"),
            ("Why do we plot s against t² in Experiment 9?", "s = ½gt² is a straight line through the origin; the slope is g ÷ 2")],
             plan="Free-fall calculations.")],
    exit=[("Value of g near the Earth's surface?", "About 9.8 m s⁻²"), ("Ball thrown up: velocity at the top?", "Zero"),
          ("Slope of the s against t² graph is 4.9 m s⁻². Find g.", "9.8 m s⁻²")],
    homework="Write up Experiment 9.",
    resources=RES + ["Free-fall apparatus with timer (or two light gates), steel ball, metre stick", "FIOS Experiment lab: Experiment 9"],
    support="Give the free-fall data table with t² column added.",
    stretch="Explain why the trapdoor method gives a slightly wrong time if the electromagnet releases the ball late.",
    misconceptions=["Saying heavier objects fall faster.", "Ignoring the sign of g when upwards is positive."],
)

L5 = dict(
    title="HL: measuring g with a simple pendulum",
    level="Higher Level",
    spec=["Strand 1.5: Forces acting in a gravitational field"] + [s for s in [xspec(10)] if s],
    intentions=["Describe a simple pendulum and define its period", "Use T = 2π√(l ÷ g) to find g", "Carry out Experiment 10 to measure g with a simple pendulum",
                "Find g from the slope of a graph of T² against l"],
    prior="Lesson 4 (g and Experiment 9).",
    starter=[("Value of g?", "About 9.8 m s⁻²"), ("In Experiment 9, what graph gives g?", "s against t²; g = 2 × slope"), ("√(1.00 ÷ 9.8) = ?", "0.32"), ("2.0² = ?", "4.0")],
    blocks=[
        dict(k="concept", t="The simple pendulum", m=6, pts=["A small heavy bob on a light string, swinging through a small angle (no more than about 10°)",
                                                            "The period T is the time for one complete oscillation", "The period depends on the length l, not on the mass of the bob",
                                                            "Time 20 oscillations and divide by 20 to reduce the timing error"],
             note="Swing a pendulum at the front: change the mass, then the length, and ask students what changes the period.", plan="Introduce the simple pendulum with a demonstration."),
        dict(k="formula", t="Period of a simple pendulum", m=5, f="T = 2π√(l ÷ g)", where=[("T", "period", "s"), ("l", "length to the centre of the bob", "m"), ("g", "acceleration due to gravity", "m s⁻²")],
             pts=["Squaring: T² = (4π² ÷ g) l, so a graph of T² against l is a straight line through the origin", "Slope = 4π² ÷ g, so g = 4π² ÷ slope"], plan="T = 2π√(l ÷ g) and the T² against l graph."),
        dict(k="example", t="g from one length", m=5, q="A pendulum of length 1.00 m makes 20 oscillations in 40.0 s. Find g.",
             steps=["T = 40.0 ÷ 20 = 2.00 s", "g = 4π²l ÷ T² = 4π² × 1.00 ÷ 2.00²"], ans="9.87 m s⁻²", plan="Worked example."),
        labfrom(10, 26, plan="Experiment 10: groups time 20 oscillations for six lengths from 1.00 m to 0.30 m and plot T² against l."),
        dict(k="check", t="Exam practice", m=6, qs=[("The slope of T² against l is 4.0 s² m⁻¹. Find g.", "4π² ÷ 4.0 = 9.87 m s⁻²"),
                                                    ("Why time 20 oscillations rather than one?", "To reduce the percentage error from reaction time"),
                                                    ("Where is l measured to?", "The centre of the bob")],
             plan="Exam-style questions; then FIOS Chapter 6 Chapter Test.")],
    exit=[("Write the formula for the period.", "T = 2π√(l ÷ g)"), ("What graph do you plot in Experiment 10?", "T² against l"), ("How is g found from the slope?", "g = 4π² ÷ slope")],
    homework="Write up Experiment 10 and complete the FIOS Chapter 6 Chapter Test. Optional: the FIOS Chapter 6 simulation, Pendulum Lab (PhET).",
    resources=RES + ["Pendulum bob, string, split cork, retort stand, stopwatch, metre stick", "FIOS Experiment lab: Experiment 10", "FIOS Chapter 6 Simulation: Pendulum Lab (PDF)", "FIOS Chapter 6 Chapter Test (PDF)"],
    support="Give a results table with columns for l, time for 20, T and T².",
    stretch="Predict the period of a 1.00 m pendulum on the Moon (g = 1.7 m s⁻²) and explain the change (about 4.8 s).",
    misconceptions=["Measuring l to the top or bottom of the bob.", "Timing one oscillation only.", "Using large angles."],
)

CH = dict(n=6, title="Acceleration", spec=SPEC + [s for s in [xspec(2), xspec(9), xspec(10)] if s], lessons=[L1, L2, L3, L4, L5])
