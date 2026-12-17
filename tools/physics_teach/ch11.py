"""Chapter 11: Circular Motion (HL). Content follows the FIOS Chapter 11 revision notes and Experiment 26."""
import math
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 11 Revision Notes (PDF)", "FIOS Chapter 11 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.6: Uniform circular motion", "Strand 1.5: Forces acting in a gravitational field"]

def art():
    f, ax = blank(7, 6, (-4.2, 4.2), (-3.6, 3.6))
    ax.add_patch(Circle((0, 0), 2.6, fc="none", ec=MUTE, lw=2, ls="--")); ax.plot(0, 0, "o", color=INK, ms=6); ax.text(0.15, -0.35, "centre", fontsize=14, color=INK)
    for a in (math.radians(40), math.radians(160), math.radians(270)):
        x, y = 2.6 * math.cos(a), 2.6 * math.sin(a); ax.add_patch(Circle((x, y), 0.2, fc=BLUE, ec=NAVY, zorder=4))
        tx, ty = -math.sin(a), math.cos(a)
        ax.add_patch(FancyArrowPatch((x, y), (x + 1.4 * tx, y + 1.4 * ty), arrowstyle="-|>", mutation_scale=22, color=GREEN, lw=3, zorder=3))
        ax.add_patch(FancyArrowPatch((x, y), (x * 0.45, y * 0.45), arrowstyle="-|>", mutation_scale=22, color=RED, lw=3, zorder=3))
    ax.text(-4.1, 3.2, "velocity v (along the tangent)", color=GREEN, fontsize=15, fontweight="bold")
    ax.text(-4.1, 2.75, "centripetal force (towards the centre)", color=RED, fontsize=15, fontweight="bold")
    save(f, "ch11_circle.png")

LVL = "Higher Level (the whole chapter is Higher Level)"

L1 = dict(
    title="Moving in a circle and centripetal force",
    spec=SPEC[:1], level=LVL,
    intentions=["Explain why an object moving in a circle at constant speed is accelerating", "Describe linear speed and angular velocity",
                "Use F = mv² ÷ r and a = v² ÷ r", "Identify the real force that provides the centripetal force"],
    prior="Chapter 6: acceleration; Chapter 8: F = ma.",
    starter=[("Define acceleration.", "Rate of change of velocity"), ("Is velocity a vector?", "Yes"), ("F = ma: what is F?", "The net force"),
             ("A car goes round a roundabout at a steady 20 km/h. Is it accelerating?", "Yes: its direction is changing")],
    blocks=[
        dict(k="image", t="Velocity and force in circular motion", img="ch11_circle.png", m=8,
             cap="The speed is constant but the direction changes, so the velocity changes: the object accelerates towards the centre.",
             note="Whirl a bung on a string, then let go: it flies off along the tangent.",
             plan="Demonstrate with a bung on a string; velocity along the tangent, force towards the centre."),
        dict(k="concept", t="Linear speed and angular velocity", m=6, pts=["Linear (tangential) speed: v = s ÷ t, with s measured along the circle",
                                                                            "Angular velocity: the rate of change of the angle swept out",
                                                                            "All points on a spinning wheel have the same angular velocity; the outer points have the greatest linear speed",
                                                                            "Angular velocity is usually measured in rad s⁻¹ (ω = θ ÷ t, v = rω)"],
             note="The notes flag the radian formulae as an extra not on the course slides: check your textbook before teaching them.",
             plan="Linear speed and angular velocity, using a spinning wheel."),
        dict(k="formula", t="Centripetal force and acceleration", m=6, f="F = mv² ÷ r      a = v² ÷ r",
             pts=["Centripetal force acts towards the centre, at right angles to the motion", "Bigger mass or speed, or smaller radius: bigger force (F ∝ v²)"],
             plan="Centripetal force and acceleration formulae; factors affecting the force."),
        dict(k="table", t="What provides the centripetal force?", m=5, w=[6.05, 6.05], head=["Situation", "Real force providing it"],
             rows=[["Car going round a bend", "Friction between the tyres and the road"], ["Satellite orbiting a planet", "Gravity"], ["Object whirled on a string", "Tension in the string"]],
             plan="Centripetal force is not an extra force; identify the real force."),
        dict(k="example", t="Whirling and cornering", m=6, q="(a) 0.50 kg is whirled at 4.0 m s⁻¹ on a 0.80 m string. (b) A 1000 kg car takes a 50 m bend at 15 m s⁻¹. Find the centripetal force in each.",
             steps=["(a) F = 0.50 × 4.0² ÷ 0.80 = 10 N (tension)", "(b) F = 1000 × 15² ÷ 50 = 4500 N (friction)"], ans="10 N; 4500 N", plan="Worked examples."),
        dict(k="check", t="Practice", m=17, qs=[("Which way does centripetal force act?", "Towards the centre of the circle"),
                                                ("Speed doubles: what happens to the centripetal force?", "It becomes four times bigger"),
                                                ("A 2 kg mass moves at 3 m s⁻¹ in a circle of radius 1.5 m. Centripetal acceleration?", "9 ÷ 1.5 = 6 m s⁻²"),
                                                ("Why can a car skid off a bend on an icy road?", "Friction is too small to provide the centripetal force needed")],
             plan="Practice questions.")],
    exit=[("Write the formula for centripetal force.", "F = mv² ÷ r"), ("What provides the centripetal force for the Moon?", "The Earth's gravity"),
          ("Radius halved, same speed: force?", "Doubled")],
    homework="Centripetal force questions on the FIOS Chapter 11 Student Worksheet.",
    resources=RES + ["Rubber bung on a string through a glass tube (optional demonstration)", "FIOS Chapter 11 Student Worksheet (PDF)"],
    support="Give a diagram to label: velocity, centripetal force, radius.",
    stretch="Explain why passengers feel pushed outwards on a fast bend, even though the force on them acts inwards.",
    misconceptions=["Drawing the centripetal force outwards.", "Treating centripetal force as an extra force."],
)

L2 = dict(
    title="Satellites and Kepler's third law",
    spec=SPEC + [s for s in [xspec(26)] if s], level=LVL,
    intentions=["Derive v² = GM ÷ R for a circular orbit", "Use T = 2πR ÷ v and T² = 4π²R³ ÷ GM", "State Kepler's third law",
                "Use orbital data to show T² ∝ R³ and find a planet's mass"],
    prior="Lesson 1; Chapter 9: F = Gm₁m₂ ÷ d².",
    starter=[("F = mv² ÷ r: what is r?", "The radius of the circle"), ("Newton's law of gravitation formula?", "F = Gm₁m₂ ÷ d²"), ("Circumference of a circle?", "2πr"),
             ("What provides the centripetal force on a satellite?", "Gravity")],
    blocks=[
        dict(k="concept", t="Deriving the orbital speed", m=7, pts=["Centripetal force = force of gravity: mv² ÷ R = GMm ÷ R²", "So v² = GM ÷ R",
                                                                    "The speed does not depend on the satellite's mass", "R is measured from the centre of the planet, not its surface"],
             plan="Derive v² = GM ÷ R."),
        dict(k="formula", t="Period and Kepler's third law", m=6, f="T = 2πR ÷ v      T² = 4π²R³ ÷ GM",
             pts=["Kepler's third law: the square of the period is proportional to the cube of the radius, T² ∝ R³", "It also holds for elliptical orbits"],
             plan="Period of an orbit; derive T² = 4π²R³ ÷ GM; Kepler's third law."),
        dict(k="example", t="A satellite", m=6, q="A satellite orbits the Earth (M = 6.0 × 10²⁴ kg) at R = 7.2 × 10⁶ m. Find its speed and period.",
             steps=["v = √(6.7 × 10⁻¹¹ × 6.0 × 10²⁴ ÷ 7.2 × 10⁶) = 7.5 × 10³ m s⁻¹", "T = 2π × 7.2 × 10⁶ ÷ 7473 = 6.1 × 10³ s"],
             ans="7.5 × 10³ m s⁻¹; about 100 minutes", plan="Worked example."),
        labfrom(26, 22, plan="Experiment 26 (data analysis): students plot T² against R³ for Jupiter's moons; the slope gives 4π² ÷ GM, so the mass of Jupiter."),
        dict(k="check", t="Practice", m=7, qs=[("Does a heavier satellite need to go faster in the same orbit?", "No: v depends only on M and R"),
                                               ("A satellite is 300 km above the Earth (radius 6.4 × 10⁶ m). What is R?", "6.7 × 10⁶ m"),
                                               ("R is quadrupled. What happens to T?", "T² ∝ R³, so T increases by √(4³) = 8 times")],
             plan="Short practice questions.")],
    exit=[("State Kepler's third law.", "T² is proportional to R³"), ("Write v² for a circular orbit.", "v² = GM ÷ R"), ("Unit of T in these formulae?", "Seconds")],
    homework="Finish the Experiment 26 graph and calculation of Jupiter's mass.",
    resources=RES + ["Graph paper or spreadsheet", "FIOS Experiment lab: Experiment 26 (physics/#lab-26)"],
    support="Give the three orbit equations on a card with a 'what do I know' grid.",
    stretch="Show that T ∝ 1 ÷ √M for orbits of the same radius around different planets.",
    misconceptions=["Using the height above the surface as R.", "Thinking a satellite's speed depends on its own mass."],
)

L3 = dict(
    title="Geostationary orbits and weightlessness",
    spec=SPEC + ["Cross-cutting theme: Technology"], level=LVL,
    intentions=["Describe a geostationary orbit and explain why it has only one possible radius", "Compare low-Earth, mid-Earth and geostationary orbits",
                "Explain weightlessness", "Solve exam-style orbit problems"],
    prior="Lesson 2.",
    starter=[("T² ∝ ?", "R³"), ("v² = ?", "GM ÷ R"), ("How long does the Earth take to rotate once?", "24 hours"), ("Is R measured from the surface?", "No: from the centre")],
    blocks=[
        dict(k="define", t="Geostationary orbit", m=6, items=[("Geostationary orbit", "In the equatorial plane, with a period of 24 hours, moving in the same direction as the Earth rotates, so it stays above one point on the equator"),
                                                              ("Only one radius", "T is fixed at 24 h, so T² = 4π²R³ ÷ GM gives one value of R: about 4.2 × 10⁷ m from the centre, about 36 000 km above the equator")],
             plan="Geostationary orbits."),
        dict(k="table", t="Types of orbit", m=10, note="The FIOS notes give the geostationary height as about 37 000 km. The calculation (T = 24 h) gives R ≈ 4.2 × 10⁷ m from the centre, which is about 36 000 km above the surface, so the slides use 36 000 km.", w=[2.6, 3.9, 2.8, 2.8], head=["Orbit", "Height and uses", "Advantage", "Disadvantage"],
             rows=[["Low-Earth", "160–2000 km: Earth observation, ISS, Hubble", "High-detail photos; strong signals", "Many satellites needed"],
                   ["Mid-Earth", "2000 km up to geostationary height: navigation (GPS, Galileo)", "Fewer satellites needed", "Still many for global coverage"],
                   ["Geostationary", "About 36 000 km: weather, TV, telecoms", "Fixed position; aerials point one way", "Long distance delays signals"]],
             plan="Compare orbits."),
        dict(k="concept", t="Weightlessness", m=6, pts=["Astronauts in orbit are in free fall along with their spacecraft", "They have the same acceleration as the craft, so there is no force between them",
                                                        "They feel weightless, but gravity is still acting: it provides the centripetal force"],
             plan="Explain weightlessness."),
        dict(k="check", t="Exam practice", m=26, qs=[("Give three properties of a geostationary orbit.", "Equatorial plane; period 24 h; same direction as the Earth's rotation"),
                                                     ("Why do satellite TV dishes not need to move?", "The satellite is geostationary: it stays above the same point"),
                                                     ("Why are astronauts on the ISS weightless?", "They are in free fall with the station"),
                                                     ("Give one advantage of low-Earth orbit.", "High-detail images or strong signals"),
                                                     ("Find the speed of a satellite with T = 6000 s and R = 7.0 × 10⁶ m.", "v = 2πR ÷ T = 7.3 × 10³ m s⁻¹")],
             plan="Exam-style questions; then FIOS Chapter 11 Examination Questions.")],
    exit=[("Period of a geostationary satellite?", "24 hours"), ("Is there gravity on the ISS?", "Yes: it provides the centripetal force"),
          ("Which orbit do GPS satellites use?", "Mid-Earth orbit")],
    homework="FIOS Chapter 11 Chapter Test.",
    resources=RES + ["FIOS Chapter 11 Examination Questions (PDF)", "FIOS Chapter 11 Chapter Test (PDF)"],
    support="Give the orbit table with some cells blank.",
    stretch="Use T² = 4π²R³ ÷ GM with T = 86 400 s to find the geostationary radius (about 4.2 × 10⁷ m from the centre).",
    misconceptions=["Saying astronauts are weightless because there is no gravity."],
)

CH = dict(n=11, title="Circular Motion", spec=SPEC + [s for s in [xspec(26)] if s] + ["This chapter is Higher Level"], lessons=[L1, L2, L3])
