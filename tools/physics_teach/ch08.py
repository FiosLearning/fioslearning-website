"""Chapter 8: Force, Mass and Momentum. Content follows the FIOS Chapter 8 revision notes and Experiments 4 and 6."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 8 Revision Notes (PDF)", "FIOS Chapter 8 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.2: Forces acting on a particle"]

def art():
    # skydiver free-body diagrams
    f, axs = plt.subplots(1, 3, figsize=(13, 5), dpi=150); f.patch.set_alpha(0)
    for ax, (up, t) in zip(axs, ((0.6, "Just after jumping:\nW > air resistance"), (1.6, "Speeding up:\nair resistance grows"), (2.6, "Terminal velocity:\nforces equal, a = 0"))):
        ax.set_xlim(-2, 2); ax.set_ylim(-3.4, 3.4); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Circle((0, 0), 0.45, fc=BLUE, ec=NAVY))
        ax.add_patch(FancyArrowPatch((0, -0.45), (0, -3.05), arrowstyle="-|>", mutation_scale=24, color=RED, lw=3))
        ax.text(0.2, -2.2, "W", fontsize=18, color=RED, fontweight="bold")
        ax.add_patch(FancyArrowPatch((0, 0.45), (0, 0.45 + up * 0.97), arrowstyle="-|>", mutation_scale=24, color=GREEN, lw=3))
        ax.text(0.2, 0.55 + up * 0.5, "air\nresistance", fontsize=14, color=GREEN)
        ax.set_title(t, fontsize=15, color=INK, fontweight="bold")
    save(f, "ch08_skydiver.png")
    # projectile from the notes example
    f, ax = graph("horizontal distance (m)", "height (m)", 8.5, 4.8)
    t = np.linspace(0, 6.39, 60); x = 40 * t; y = 200 - 4.9 * t ** 2
    ax.plot(x, y, color=BLUE, lw=3); ax.set_xlim(0, 280); ax.set_ylim(0, 215)
    for tt in (0, 2, 4, 6):
        xx, yy = 40 * tt, 200 - 4.9 * tt ** 2; ax.plot(xx, yy, "o", color=NAVY, ms=7)
        ax.annotate("", xy=(xx + 30, yy), xytext=(xx, yy), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2))
        if tt: ax.annotate("", xy=(xx, yy - 9.8 * tt * 1.4), xytext=(xx, yy), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2))
    ax.text(150, 185, "horizontal velocity: constant (green)\nvertical velocity: grows (red)", fontsize=14, color=INK)
    save(f, "ch08_projectile.png")

L1 = dict(
    title="Force, mass and F = ma",
    spec=SPEC + ["Strand 1.5: Forces acting in a gravitational field"],
    intentions=["Describe what a force does and name common types of force", "Define mass and explain that it is a scalar with a fixed value",
                "Derive and use F = ma, and define the newton", "Use W = mg and explain the difference between mass and weight"],
    prior="Chapter 6: acceleration; Chapter 7: resultant (net) force.",
    starter=[("Define acceleration.", "Rate of change of velocity"), ("Value of g?", "9.8 m s⁻²"), ("Is force a scalar or a vector?", "A vector"),
             ("5 N left and 12 N right: net force?", "7 N right")],
    blocks=[
        dict(k="concept", t="Force and mass", m=6, pts=["A force changes an object's velocity: it speeds it up, slows it down or changes its direction",
                                                        "Force is a vector, unit the newton (N)", "Mass is the amount of matter in a body and a measure of how hard it is to accelerate",
                                                        "Mass is a scalar, unit the kilogram (kg); it has a fixed value",
                                                        "For a given body a ∝ F; for a given force a ∝ 1/m"],
             plan="Introduce force and mass; how each affects acceleration."),
        dict(k="formula", t="F = ma", m=6, f="F = ma", where=[("F", "net (resultant) force", "N"), ("m", "mass", "kg"), ("a", "acceleration", "m s⁻²")],
             pts=["From a ∝ F/m: F = kma. The newton is chosen so that k = 1", "1 N is the force that gives 1 kg an acceleration of 1 m s⁻²: 1 N = 1 kg m s⁻²"],
             plan="Derive F = ma and define the newton."),
        dict(k="example", t="Accelerating a car", m=3, q="A 1200 kg car accelerates at 2.5 m s⁻². What net force acts on it?", steps=["F = ma = 1200 × 2.5"], ans="3000 N",
             plan="Worked example."),
        dict(k="table", t="Types of force", m=7, w=[3.8, 8.3], head=["Force", "Description"],
             rows=[["Weight W", "Pull of the Earth's gravity on an object, acting downwards"], ["Normal reaction N", "Push of a surface on an object, at 90° to the surface"],
                   ["Tension T", "Pull in a stretched rope, string or cable"], ["Friction", "Opposes surfaces sliding over each other"],
                   ["Air resistance", "Opposes motion through air; increases with speed and area, and depends on shape"]],
             plan="Types of force; students draw a free-body diagram for a book on a table."),
        dict(k="formula", t="Weight", m=5, f="W = mg", pts=["Weight is the force of gravity on an object. Unit: newton (N)", "Weight changes with the gravitational field; mass does not",
                                                           "Centre of gravity: the point through which all the weight acts"],
             plan="W = mg; mass versus weight; centre of gravity."),
        dict(k="check", t="Practice", m=21, qs=[
            ("Find the weight of a 70 kg person.", "70 × 9.8 = 686 N"),
            ("A 2 kg trolley has a net force of 10 N. Acceleration?", "5 m s⁻²"),
            ("A 900 kg car brakes with a net force of 4500 N. Deceleration?", "5 m s⁻²"),
            ("A 50 kg crate is pushed with 200 N against 50 N of friction. Acceleration?", "Net force 150 N, a = 3 m s⁻²"),
            ("An astronaut's mass is 80 kg on Earth. What is it on the Moon?", "80 kg: mass does not change")],
             plan="Practice with F = ma and W = mg, including net force.")],
    exit=[("Define the newton.", "The force that gives a mass of 1 kg an acceleration of 1 m s⁻²"), ("Difference between mass and weight?", "Mass: amount of matter, kg, fixed. Weight: force of gravity, N, depends on g"),
          ("m = 4 kg, a = 3 m s⁻². F?", "12 N")],
    homework="F = ma and weight questions on the FIOS Chapter 8 Student Worksheet.",
    resources=RES + ["FIOS Chapter 8 Student Worksheet (PDF)", "Newton balance and masses for a quick demonstration"],
    support="Give a formula sheet with units.",
    stretch="Why does a 1 kg mass weigh slightly more at the North Pole than at the equator?",
    misconceptions=["Using one force in F = ma instead of the net force.", "Mixing up mass (kg) and weight (N)."],
)

L2 = dict(
    title="Newton's laws and momentum",
    spec=SPEC + [s for s in [xspec(4)] if s],
    intentions=["Define momentum and use p = mv", "State Newton's three laws of motion", "Show that F = ma is a special case of Newton's second law",
                "Explain terminal velocity", "Carry out the experiment to verify Newton's second law"],
    prior="Lesson 1: F = ma.",
    room="Lab",
    starter=[("F = ma: what is F?", "The net (resultant) force"), ("Weight of a 10 kg bag?", "98 N"), ("Unit of mass?", "kilogram"),
             ("Define velocity.", "Rate of change of displacement")],
    blocks=[
        dict(k="formula", t="Momentum", m=4, f="p = mv", where=[("p", "momentum", "kg m s⁻¹"), ("m", "mass", "kg"), ("v", "velocity", "m s⁻¹")],
             pts=["Momentum is a vector in the direction of the velocity", "A 1500 kg car at 20 m s⁻¹ has p = 30 000 kg m s⁻¹"], plan="Define momentum."),
        dict(k="define", t="Newton's laws of motion", m=6, items=[
            ("First law", "A body stays at rest or at constant velocity unless a net external force acts on it"),
            ("Second law", "The rate of change of a body's momentum is directly proportional to the net force and in the direction of the force"),
            ("Third law", "If body A exerts a force on body B, then B exerts an equal but opposite force on A")],
             note="Second law: F ∝ (mv − mu) ÷ t = m(v − u) ÷ t = ma, so F = ma is a special case (with k = 1).",
             plan="State Newton's three laws."),
        dict(k="formula", t="F = ma from the second law", m=4, f="F ∝ (mv − mu) ÷ t = m(v − u) ÷ t = ma",
             pts=["Force ∝ rate of change of momentum", "Choosing the newton makes the constant k = 1, so F = ma",
                  "F = ma is a special case: it applies when the mass stays constant"],
             plan="Show that F = ma is a special case of the second law."),
        dict(k="concept", t="Action and reaction", m=4, pts=["Forces always come in pairs", "The pair act on different bodies, so they never cancel each other",
                                                             "A rocket pushes gas backwards; the gas pushes the rocket forwards"],
             plan="Third law examples: rocket, walking, recoil."),
        dict(k="image", t="Terminal velocity", img="ch08_skydiver.png", m=5, cap="When weight and air resistance are equal, the resultant force is zero and the velocity is constant.",
             plan="Explain terminal velocity with free-body diagrams of a skydiver."),
        labfrom(4, 22, plan="Experiment 4: groups change F (moving masses from trolley to pan, keeping total mass constant) and measure a; plot a against F."),
        dict(k="check", t="Check your understanding", m=3, qs=[
            ("Find the momentum of a 0.15 kg ball at 30 m s⁻¹.", "4.5 kg m s⁻¹"), ("Why do action and reaction not cancel?", "They act on different bodies"),
            ("What is the resultant force at terminal velocity?", "Zero")], plan="Quick check questions.")],
    exit=[("State Newton's first law.", "A body stays at rest or at constant velocity unless a net external force acts on it"),
          ("Unit of momentum?", "kg m s⁻¹"), ("What shape is the a against F graph in Experiment 4?", "A straight line through the origin")],
    homework="Write up Experiment 4. Learn Newton's three laws word for word.",
    resources=RES + ["Trolley, runway, pulley, scale pan and masses, motion sensor or light gates", "FIOS Experiment lab: Experiment 4 (physics/#lab-4)"],
    support="Give the three laws as a cloze (gap-fill) exercise.",
    stretch="Explain why a skydiver who opens a parachute slows down to a new, lower terminal velocity.",
    misconceptions=["Saying action and reaction cancel.", "Saying there is no force at terminal velocity: the resultant force is zero."],
)

L3 = dict(
    title="Conservation of momentum",
    spec=SPEC + [s for s in [xspec(6)] if s],
    intentions=["State the principle of conservation of momentum", "Use m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂ with correct signs",
                "Explain recoil and rocket propulsion", "Carry out the experiment to investigate conservation of momentum"],
    prior="Lesson 2: momentum and Newton's third law.",
    room="Lab",
    starter=[("p = ?", "mv"), ("State Newton's third law.", "If A exerts a force on B, B exerts an equal and opposite force on A"),
             ("Momentum of 2 kg at 3 m s⁻¹?", "6 kg m s⁻¹"), ("Is momentum a scalar or a vector?", "A vector")],
    blocks=[
        dict(k="formula", t="The principle of conservation of momentum", m=6, f="m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂",
             pts=["If two or more bodies interact, their total momentum before equals their total momentum after, provided no external force acts",
                  "Momentum is a vector: give one direction + and the other −"],
             plan="State the principle and the equation."),
        dict(k="example", t="Trolleys that stick together", m=5, q="A 2 kg trolley at 3 m s⁻¹ hits a stationary 1 kg trolley and they stick. Find their common velocity.",
             steps=["Before: 2 × 3 + 1 × 0 = 6 kg m s⁻¹", "After: (2 + 1)v = 3v", "6 = 3v"], ans="2 m s⁻¹", plan="Worked example: collision."),
        dict(k="example", t="Opposite directions", m=5, q="3 kg at 4 m s⁻¹ east hits 1 kg at 2 m s⁻¹ west and they stick. Find their velocity.",
             steps=["East positive: 3 × 4 + 1 × (−2) = 12 − 2 = 10", "After: 4v = 10"], ans="2.5 m s⁻¹ east", plan="Worked example with signs."),
        dict(k="concept", t="Recoil and rockets", m=4, pts=["Before firing, a gun and bullet have zero momentum; after, the bullet's momentum forwards equals the gun's backwards",
                                                            "A rocket expels hot gas backwards; the gas gains momentum and the rocket gains an equal momentum forwards"],
             plan="Explosions: recoil and rocket propulsion."),
        labfrom(6, 20, plan="Experiment 6: groups measure masses and velocities before and after a collision in which trolleys stick; compare total momentum."),
        dict(k="check", t="Practice", m=8, qs=[
            ("A 60 kg skater pushes a 40 kg skater; the 40 kg skater moves off at 3 m s⁻¹. Velocity of the 60 kg skater?", "0 = 40 × 3 + 60v, v = −2 m s⁻¹ (2 m s⁻¹ the other way)"),
            ("A 0.02 kg bullet leaves a 4 kg gun at 400 m s⁻¹. Recoil velocity?", "0 = 0.02 × 400 + 4v, v = −2 m s⁻¹"),
            ("When does momentum not stay constant?", "When an external force acts")], plan="Explosion and recoil problems.")],
    exit=[("State the principle of conservation of momentum.", "Total momentum before an interaction equals total momentum after, if no external force acts"),
          ("1 kg at 6 m s⁻¹ hits 2 kg at rest; they stick. Velocity?", "2 m s⁻¹"), ("Why must you use signs?", "Momentum is a vector")],
    homework="Write up Experiment 6. Momentum questions in the FIOS Chapter 8 Worked Examples.",
    resources=RES + ["Two trolleys with pin and cork (or Velcro), runway, light gates or motion sensor", "FIOS Experiment lab: Experiment 6 (physics/#lab-6)"],
    support="Give a before-and-after table to fill in for each problem.",
    stretch="Show that conservation of momentum follows from Newton's second and third laws.",
    misconceptions=["Forgetting signs for opposite directions."],
)

L4 = dict(
    title="Projectiles and collisions in two dimensions",
    spec=SPEC + ["Strand 1.5: Forces acting in a gravitational field"],
    level="Higher and Ordinary (two-dimensional collisions are Higher Level)",
    intentions=["Treat horizontal and vertical motion of a projectile separately", "Solve problems on objects projected horizontally",
                "(HL) Use components of momentum to solve collisions in two dimensions"],
    prior="Chapter 6: equations of motion. Chapter 7: components.",
    starter=[("s = ut + ½at²: what is a for a falling object?", "g = 9.8 m s⁻²"), ("State the principle of conservation of momentum.", "Total momentum before = total after, if no external force"),
             ("x-component of v at θ?", "v cos θ"), ("A ball is dropped. Initial vertical velocity?", "0")],
    blocks=[
        dict(k="image", t="Projectiles", img="ch08_projectile.png", m=7, cap="Ignoring air resistance: horizontal velocity stays the same; vertical velocity increases at g. Use the same time t for both.",
             plan="Explain projectile motion: independent horizontal and vertical motion."),
        dict(k="example", t="Thrown from a cliff", m=8, q="A stone is thrown horizontally at 40 m s⁻¹ from a 200 m cliff. Find the time to land, the horizontal distance and the final vertical velocity.",
             steps=["Vertical: u = 0, s = 200 m, a = 9.8. t = √(2 × 200 ÷ 9.8) = 6.39 s", "Horizontal: distance = 40 × 6.39 = 256 m", "Vertical velocity: v = gt = 9.8 × 6.39 = 62.6 m s⁻¹"],
             ans="6.39 s; 256 m; 62.6 m s⁻¹", plan="Worked example: horizontal projection."),
        dict(k="concept", t="Collisions in two dimensions (HL)", kick="Higher Level", m=5, pts=["Pick two perpendicular directions x and y",
                                                                                                "Resolve each momentum into x and y components, before and after",
                                                                                                "Total x-momentum before = total x-momentum after; the same for y",
                                                                                                "Solve, then combine the components with Pythagoras and tan"],
             plan="HL method for two-dimensional momentum problems."),
        dict(k="example", t="A spacecraft (HL)", note="This follows the FIOS notes (Worked Example 24). It treats the gas as having no momentum in the original direction after ejection, so all the x-momentum stays with the 380 kg craft. Students may ask about this.", m=8, q="A 400 kg spacecraft at 1000 m s⁻¹ ejects 20 kg of gas at 2000 m s⁻¹ at right angles to its motion. Find its new velocity.",
             steps=["x: 400 × 1000 = 380 v(x), so v(x) = 1053 m s⁻¹", "y: 0 = 20 × 2000 + 380 v(y), so v(y) = −105 m s⁻¹", "Speed = √(1053² + 105²) = 1058 m s⁻¹ at tan⁻¹(105 ÷ 1053) = 5.7°"],
             ans="1058 m s⁻¹ at 5.7° to the original direction, away from the ejected gas", plan="HL worked example."),
        dict(k="check", t="Exam practice", m=20, qs=[
            ("A ball rolls off a 1.25 m table at 3 m s⁻¹. How long to land?", "t = √(2 × 1.25 ÷ 9.8) = 0.51 s"),
            ("How far from the table does it land?", "3 × 0.51 = 1.5 m"),
            ("Does a heavier ball rolled off at the same speed land further away?", "No: the motion does not depend on mass (ignoring air resistance)"),
            ("Why do we use the same t for horizontal and vertical motion?", "Both motions happen at the same time")],
             plan="Exam-style projectile questions; then FIOS Chapter 8 Examination Questions.")],
    exit=[("What happens to horizontal velocity of a projectile (no air resistance)?", "It stays constant"), ("What is the vertical acceleration?", "g, 9.8 m s⁻² downwards"),
          ("Dropped from 4.9 m: time to fall?", "1.0 s")],
    homework="FIOS Chapter 8 Chapter Test.",
    resources=RES + ["FIOS Chapter 8 Examination Questions (PDF)", "FIOS Chapter 8 Chapter Test (PDF)", "FIOS projectile simulation (Physics simulations)"],
    support="Give a two-column grid: horizontal | vertical, with u, a, s, t, v rows.",
    stretch="A ball is kicked at 20 m s⁻¹ at 30° above the horizontal. Find its maximum height (5.1 m).",
    misconceptions=["Using the vertical velocity to find horizontal distance.", "Thinking the horizontal velocity changes during flight."],
)

CH = dict(n=8, title="Force, Mass and Momentum", spec=SPEC + ["Strand 1.5: Forces acting in a gravitational field"] + [s for s in [xspec(4), xspec(6)] if s], lessons=[L1, L2, L3, L4])
