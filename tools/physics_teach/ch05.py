"""Chapter 5: Speed, Displacement and Velocity. Content follows the FIOS Chapter 5 revision notes and Experiment 1."""
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 5 Revision Notes (PDF)", "FIOS Chapter 5 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.1: Particle motion in a straight line"]

def art():
    f, ax = graph("time (s)", "displacement (m)", 8, 4.8)
    t = [0, 1, 2, 3, 4, 5, 6, 7]; s = [0, 3, 6, 9, 12, 15, 18, 21]
    ax.plot(t, s, "o-", color=BLUE, lw=3, ms=8); ax.set_xlim(0, 8.4); ax.set_ylim(0, 23)
    ax.annotate("", xy=(6, 6), xytext=(2, 6), arrowprops=dict(arrowstyle="-", color=RED, lw=2, ls="--"))
    ax.annotate("", xy=(6, 18), xytext=(6, 6), arrowprops=dict(arrowstyle="-", color=RED, lw=2, ls="--"))
    ax.text(4, 4.0, "run = 4 s", ha="center", color=RED, fontsize=15); ax.text(6.15, 11.5, "rise = 12 m", color=RED, fontsize=15)
    ax.text(0.3, 20, "slope = 12 ÷ 4 = 3 m s⁻¹", fontsize=16, color=INK, fontweight="bold")
    save(f, "ch05_st_line.png")
    # the A-G journey from the notes
    f, ax = graph("time (s)", "displacement (m)", 9, 5)
    T = [0, 5, 9, 12, 17, 23, 26]; S = [3, 3, 6, 6, -4, 0, 0]; lab = ["A", "B", "C", "D", "F", "G", ""]
    ax.plot(T, S, "-", color=BLUE, lw=3); ax.axhline(0, color=INK, lw=1.4)
    for x, y, l in zip(T, S, lab):
        ax.plot(x, y, "o", color=NAVY, ms=7); ax.text(x + (0.6 if x == 0 else 0), y + (0.7 if y >= 0 else -1.3), l, ha="center", fontsize=15, color=NAVY, fontweight="bold")
    ax.set_xlim(0, 27); ax.set_ylim(-6, 8.5)
    save(f, "ch05_journey.png")
    # curved graph and tangent
    import numpy as np
    f, ax = graph("time (s)", "displacement (m)", 8, 4.8)
    tt = np.linspace(0, 6, 100); ax.plot(tt, 0.5 * tt ** 2, color=BLUE, lw=3)
    t0 = 4; ax.plot([2, 6], [8 + 4 * (2 - 4), 8 + 4 * (6 - 4)], color=RED, lw=2.4, ls="--"); ax.plot(t0, 8, "o", color=RED, ms=8)
    ax.text(1.0, 14, "tangent at t = 4 s:\nslope = instantaneous velocity", fontsize=15, color=RED)
    ax.set_xlim(0, 6.3); ax.set_ylim(0, 18.5)
    save(f, "ch05_tangent.png")

L1 = dict(
    title="Distance, displacement and speed",
    spec=SPEC + ["Unifying strand: Unit analysis"],
    intentions=["Use the SI units of time and distance and convert to them", "Explain the difference between distance (scalar) and displacement (vector)",
                "Define speed, average speed, constant speed and instantaneous speed", "Solve problems using v = s ÷ t"],
    prior="Chapter 1: SI units, prefixes and scalar quantities.",
    starter=[("What is the SI unit of time?", "The second (s)"), ("Convert 2.5 km to metres.", "2500 m"), ("How many seconds in 1 hour?", "3600 s"),
             ("Convert 15 ms to seconds.", "0.015 s")],
    blocks=[
        dict(k="concept", t="Time and distance", m=5, pts=[
            "Time: SI unit the second (s), a scalar, symbol t", "Distance: SI unit the metre (m), a scalar, symbol s or d",
            "Always convert to seconds and metres before calculating", "Distance can be measured with a tape measure, metre stick or vernier callipers (to 0.01 cm)"],
             plan="Recap units of time and distance; practise conversions."),
        dict(k="table", t="Distance and displacement", m=9, w=[3.2, 4.45, 4.45], head=["", "Distance (scalar)", "Displacement (vector)"],
             rows=[["Direction?", "No", "Yes"], ["Depends on the path?", "Yes: total length of the path", "No: only start and end points"],
                   ["Example", "The man walked 90 m", "The man is 40 m north-east of A"], ["Can it be zero?", "Only if the object did not move", "Yes, if the object returns to the start"]],
             note="Walk across the room and back. Ask: what distance did I walk? What is my displacement?",
             plan="Demonstrate distance and displacement by walking across the room and back; students copy the table."),
        dict(k="formula", t="Speed", m=5, f="speed = distance ÷ time      v = s ÷ t",
             pts=["Speed is the rate of change of distance with respect to time", "Unit: metre per second (m s⁻¹)", "Rearranged: s = v × t and t = s ÷ v"],
             plan="Define speed; give the formula and its rearrangements."),
        dict(k="define", t="Kinds of speed", m=6, items=[
            ("Average speed", "Total distance ÷ total time"), ("Constant speed", "The speed does not change, so the average speed is always the same"),
            ("Instantaneous speed", "The speed at a particular moment, as shown on a car's speedometer"),
            ("Very short times", "Average speed over a very short time is the instantaneous speed to a high degree of accuracy")],
             plan="Average, constant and instantaneous speed."),
        dict(k="example", t="A cyclist", m=4, q="A cyclist travels 600 m in 40 s. Find her average speed.", steps=["v = s ÷ t = 600 ÷ 40"], ans="15 m s⁻¹",
             plan="Worked example."),
        dict(k="check", t="Practice", m=19, qs=[
            ("A runner covers 400 m in 50 s. Average speed?", "8 m s⁻¹"),
            ("A car travels at 25 m s⁻¹ for 2 minutes. How far does it go?", "25 × 120 = 3000 m"),
            ("Convert 90 km/h to m s⁻¹.", "90 000 ÷ 3600 = 25 m s⁻¹"),
            ("A student walks 30 m east then 30 m west. Distance? Displacement?", "Distance 60 m; displacement 0 m"),
            ("Is distance a scalar or a vector?", "A scalar")],
             plan="Practice questions including unit conversions.")],
    exit=[("What is the difference between distance and displacement?", "Displacement has a direction and depends only on start and end points"),
          ("How long does it take to travel 1.2 km at 4 m s⁻¹?", "1200 ÷ 4 = 300 s"),
          ("What does a speedometer show?", "Instantaneous speed")],
    homework="Speed questions on the FIOS Chapter 5 Student Worksheet.",
    resources=RES + ["FIOS Chapter 5 Student Worksheet (PDF)"],
    support="Give a formula triangle and a units conversion table.",
    stretch="A car does 60 km at 60 km/h, then 60 km at 120 km/h. Find the average speed for the whole journey (80 km/h).",
    misconceptions=["Using distance and displacement as if they were the same.", "Forgetting to convert km, cm, minutes or hours."],
)

L2 = dict(
    title="Velocity and measuring it in the lab",
    spec=SPEC + [s for s in [xspec(1)] if s],
    intentions=["Define velocity, average velocity, constant velocity and instantaneous velocity", "Explain how an object can have constant speed but changing velocity",
                "Describe three ways to measure velocity in the lab", "Carry out the experiment to measure velocity and show it is constant"],
    prior="Lesson 1: speed and displacement.",
    room="Lab",
    starter=[("Define speed.", "Rate of change of distance with respect to time"), ("Unit of speed?", "m s⁻¹"),
             ("Distance or displacement: which is a vector?", "Displacement"), ("50 m in 4 s: speed?", "12.5 m s⁻¹")],
    blocks=[
        dict(k="define", t="Velocity", m=6, items=[
            ("Velocity", "The rate of change of displacement with respect to time. A vector, unit m s⁻¹"),
            ("Average velocity", "Displacement ÷ time taken"),
            ("Constant velocity", "Moving in a straight line without speeding up, slowing down or changing direction"),
            ("Instantaneous velocity", "The velocity at a particular moment")],
             note="Ask: a car goes round a roundabout at a steady 30 km/h. Is its velocity constant? (No: its direction changes.)",
             plan="Define velocity; discuss constant speed with changing direction."),
        dict(k="table", t="Measuring velocity in the lab", m=8, w=[3.6, 8.5], head=["Method", "How it works"],
             rows=[["Ticker timer", "Makes a dot on tape every 0.02 s (50 Hz). Distance between dots ÷ time gives velocity"],
                   ["Light gate and timer", "A card of length l cuts the beam in time t: v = l ÷ t. A thinner card gives a value closer to instantaneous velocity"],
                   ["Motion sensor and data logger", "Software plots a distance–time graph; the slope gives the velocity"]],
             plan="Explain three ways to measure velocity."),
        labfrom(1, 26, plan="Experiment 1: groups measure v1 and v2 at two light gates for several separations and plot s against T."),
        dict(k="check", t="Check your understanding", m=8, qs=[
            ("A card 0.10 m long takes 0.04 s to pass a light gate. Velocity?", "0.10 ÷ 0.04 = 2.5 m s⁻¹"),
            ("How long is the gap between dots on ticker tape (50 Hz)?", "0.02 s"),
            ("Why compensate for friction in Experiment 1?", "So the trolley keeps a constant velocity")],
             plan="Short questions on the experiment; groups compare v1 and v2.")],
    exit=[("Can an object have constant speed but changing velocity? Give an example.", "Yes: moving in a circle at steady speed"),
          ("What shape is the s–T graph in Experiment 1?", "A straight line through the origin"), ("What does its slope give?", "The velocity")],
    homework="Write up Experiment 1 with the graph and its slope.",
    resources=RES + ["Runway, trolley, card, two light gates and timer (or ticker timer), metre stick", "FIOS Experiment lab: Experiment 1 (physics/#lab-1)"],
    support="Give a results table with headings and units filled in.",
    stretch="Why does a shorter card give a better estimate of instantaneous velocity?",
    misconceptions=["Writing a velocity without a direction or sign."],
)

L3 = dict(
    title="Displacement–time graphs",
    spec=SPEC,
    intentions=["Draw a displacement–time graph from data", "Find velocity from the slope of a displacement–time graph",
                "Describe motion from the shape of a displacement–time graph", "Find instantaneous velocity from a tangent to a curve"],
    prior="Lessons 1 and 2. Plotting graphs in maths.",
    starter=[("Define velocity.", "Rate of change of displacement with respect to time"), ("Slope of a line = ?", "rise ÷ run"),
             ("Card 0.05 m, time 0.025 s. Velocity?", "2 m s⁻¹"), ("Is velocity a scalar or a vector?", "A vector")],
    blocks=[
        dict(k="image", t="Slope = velocity", img="ch05_st_line.png", m=7, cap="A straight line through the origin: constant velocity of 3 m s⁻¹.",
             plan="Plot the car data (0, 3, 6 … 21 m at 0 to 7 s) and find the slope."),
        dict(k="table", t="Reading a displacement–time graph", m=7, w=[4.4, 7.7], head=["Slope", "Meaning"],
             rows=[["Zero (horizontal)", "Object is stopped"], ["Positive", "Moving in the positive direction"], ["Negative", "Moving in the opposite direction"],
                   ["Getting steeper", "Speeding up"], ["Getting less steep", "Slowing down"]],
             plan="How to read the slope of a displacement–time graph."),
        dict(k="image", t="Describe the journey", img="ch05_journey.png", m=10, cap="A to B stopped · B to C right at 0.75 m s⁻¹ · C to D stopped · D to F back past the origin at −2.0 m s⁻¹ · F to G back to the origin at about +0.67 m s⁻¹",
             note="Take each section in turn and ask students to describe it before revealing the caption.",
             plan="Interpret a multi-stage displacement–time graph section by section."),
        dict(k="image", t="Curved graphs: use a tangent", img="ch05_tangent.png", m=6, cap="On a curve the slope changes. The slope of the tangent at a point is the instantaneous velocity.",
             plan="Instantaneous velocity from a tangent."),
        dict(k="check", t="Exam practice", m=18, qs=[
            ("What does a horizontal line on a displacement–time graph mean?", "The object is stopped"),
            ("A line slopes down. Is the object slowing down?", "Not necessarily: it is moving in the opposite (negative) direction"),
            ("A line goes from (0 s, 0 m) to (5 s, 20 m). Velocity?", "20 ÷ 5 = 4 m s⁻¹"),
            ("The tangent at a point rises 12 m over 3 s. Instantaneous velocity?", "4 m s⁻¹"),
            ("What does a curve getting steeper show?", "The object is speeding up")],
             plan="Exam-style graph questions; then FIOS Chapter 5 Examination Questions.")],
    exit=[("What does the slope of a displacement–time graph give?", "Velocity"), ("What does a negative slope mean?", "Moving in the opposite direction"),
          ("How do you find instantaneous velocity from a curve?", "Draw a tangent at the point and find its slope")],
    homework="FIOS Chapter 5 Chapter Test.",
    resources=RES + ["Graph paper", "FIOS Chapter 5 Examination Questions (PDF)", "FIOS Chapter 5 Chapter Test (PDF)"],
    support="Give pre-drawn axes with scales.",
    stretch="Sketch the velocity–time graph for the A to G journey.",
    misconceptions=["Saying a horizontal line means constant velocity: it means stopped.", "Reading a negative slope as slowing down."],
)

CH = dict(n=5, title="Speed, Displacement and Velocity", spec=SPEC + [s for s in [xspec(1)] if s], lessons=[L1, L2, L3])
