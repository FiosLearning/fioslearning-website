"""Chapter 9: Density, Pressure and Gravity. Content follows the FIOS Chapter 9 revision notes and Experiments 5 and 25."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 9 Revision Notes (PDF)", "FIOS Chapter 9 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.2: Forces acting on a particle", "Strand 1.5: Forces acting in a gravitational field"]

def buoyancy():
    f, ax = blank(6, 5, (0, 10), (0, 8.4))
    ax.add_patch(Rectangle((0.4, 0.3), 9.2, 6.6, fc="#D6E9F7", ec="none")); ax.plot([0.4, 9.6], [6.9, 6.9], color=BLUE, lw=2.5)
    ax.text(0.6, 7.1, "water surface", fontsize=12, color=BLUE)
    ax.add_patch(Rectangle((3.5, 2.4), 3.0, 2.4, fc="#C9A66B", ec=INK, lw=2))
    for x in (4.0, 5.0, 6.0):
        ax.annotate("", xy=(x, 4.85), xytext=(x, 5.75), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2, mutation_scale=14))
        ax.annotate("", xy=(x, 2.35), xytext=(x, 0.75), arrowprops=dict(arrowstyle="-|>", color=RED, lw=3, mutation_scale=18))
    for y in (3.0, 4.2):
        ax.annotate("", xy=(3.45, y), xytext=(2.4, y), arrowprops=dict(arrowstyle="-|>", color=MUTE, lw=1.8, mutation_scale=13))
        ax.annotate("", xy=(6.55, y), xytext=(7.6, y), arrowprops=dict(arrowstyle="-|>", color=MUTE, lw=1.8, mutation_scale=13))
    ax.text(8.0, 5.3, "smaller push\non top", fontsize=12, color=RED); ax.text(7.2, 1.2, "bigger push\nunderneath", fontsize=12, color=RED)
    ax.text(5.0, 3.6, "object", ha="center", va="center", fontsize=13, color=INK, fontweight="bold")
    ax.text(5.0, 7.7, "net upward force = buoyancy force", ha="center", fontsize=14, color=GREEN, fontweight="bold")
    save(f, "ch09_buoyancy.png")


def art():
    buoyancy()
    f, ax = graph("depth h (m)", "gauge pressure (Pa)", 7.5, 4.6)
    h = np.linspace(0, 0.25, 50); ax.plot(h, h * 1000 * 9.8, color=BLUE, lw=3)
    ax.set_xlim(0, 0.27); ax.set_ylim(0, 2700); ax.text(0.01, 2200, "Expected: P = hρg, a straight\nline through the origin (water)", fontsize=15, color=INK)
    save(f, "ch09_depth.png")
    f, ax = blank(7.5, 6, (-5, 5), (-4.2, 4.2))
    ax.add_patch(Circle((0, 0), 1.6, fc=BLUE, ec=NAVY, lw=2)); ax.text(0, 0, "Earth", ha="center", va="center", color="white", fontsize=17, fontweight="bold")
    for a in np.linspace(0, 2 * np.pi, 16, endpoint=False):
        x1, y1 = 4.0 * np.cos(a), 4.0 * np.sin(a); x2, y2 = 1.75 * np.cos(a), 1.75 * np.sin(a)
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=18, color=RED, lw=1.8))
    ax.text(0, 3.9, "field lines point towards the centre", ha="center", fontsize=14, color=INK, bbox=dict(fc="white", ec="none"))
    save(f, "ch09_field.png")

L1 = dict(
    title="Density",
    spec=SPEC[:1] + [s for s in [xspec(5)] if s],
    intentions=["Define density and use ρ = m ÷ V", "Convert between g cm⁻³ and kg m⁻³", "Explain floating and sinking using density",
                "Carry out the experiment to investigate density"],
    prior="Chapter 1: units and conversions (1 m³ = 10⁶ cm³).",
    room="Lab",
    starter=[("How many cm³ in 1 m³?", "10⁶ (one million)"), ("How many g in 1 kg?", "1000"), ("Define mass.", "The amount of matter in a body"),
             ("Is mass a scalar or a vector?", "A scalar")],
    blocks=[
        dict(k="formula", t="Density", m=5, f="ρ = m ÷ V", where=[("ρ", "density (rho)", "kg m⁻³"), ("m", "mass", "kg"), ("V", "volume", "m³")],
             pts=["Density is mass per unit volume. It is a scalar", "1 g cm⁻³ = 1000 kg m⁻³"], plan="Define density; give the formula, unit and conversion."),
        dict(k="example", t="Density of a liquid", m=5, q="A beaker has mass 33 g. After adding 100 cm³ of liquid the mass is 113 g. Find the density of the liquid.",
             steps=["Mass of liquid = 113 − 33 = 80 g", "ρ = 80 ÷ 100 = 0.8 g cm⁻³", "= 0.8 × 1000 kg m⁻³"], ans="800 kg m⁻³", plan="Worked example: density of a liquid."),
        dict(k="concept", t="Floating and sinking", m=4, pts=["A fluid is a substance that can flow: a liquid or a gas", "An object less dense than a fluid floats in it; one more dense sinks",
                                                              "A helium balloon floats in air because helium is less dense than air"],
             plan="Floating and sinking in terms of density."),
        labfrom(5, 24, plan="Experiment 5: groups find the density of a regular solid, an irregular solid (displacement can) and a liquid."),
        dict(k="check", t="Practice", m=10, qs=[
            ("A block has mass 540 g and volume 200 cm³. Density in kg m⁻³?", "2.7 g cm⁻³ = 2700 kg m⁻³"),
            ("Find the mass of 0.5 m³ of water (ρ = 1000 kg m⁻³).", "500 kg"),
            ("Ice has density 920 kg m⁻³. Does it float in water?", "Yes: it is less dense than water (1000 kg m⁻³)"),
            ("How do you find the volume of an irregular stone?", "Lower it into a displacement can (or measuring cylinder) and measure the volume of water displaced")],
             plan="Density calculations and conversions.")],
    exit=[("Define density.", "Mass per unit volume"), ("Convert 1.5 g cm⁻³ to kg m⁻³.", "1500 kg m⁻³"), ("Why does oil float on water?", "Oil is less dense than water")],
    homework="Write up Experiment 5. Density questions on the FIOS Chapter 9 Student Worksheet.",
    resources=RES + ["Balance, ruler or vernier callipers, displacement can, graduated cylinder, regular and irregular solids", "FIOS Experiment lab: Experiment 5 (physics/#lab-5)"],
    support="Give a conversion strip: g cm⁻³ × 1000 = kg m⁻³.",
    stretch="A 2.0 kg object has density 8000 kg m⁻³. Find its volume in cm³ (250 cm³).",
    misconceptions=["Using g and cm³ in a kg m⁻³ answer without converting."],
)

L2 = dict(
    title="Pressure and pressure in liquids",
    spec=SPEC[:1] + [s for s in [xspec(25)] if s],
    intentions=["Define pressure and the pascal", "Use P = F ÷ A", "Use P = hρg and P(abs) = P(atm) + hρg",
                "Describe how pressure in a liquid acts", "Investigate how pressure changes with depth"],
    prior="Lesson 1: density.",
    room="Lab",
    starter=[("ρ = ?", "m ÷ V"), ("Density of water?", "1000 kg m⁻³"), ("Area of a 0.5 m × 0.2 m rectangle?", "0.1 m²"), ("Weight of a 60 kg person?", "588 N")],
    blocks=[
        dict(k="formula", t="Pressure", m=5, f="P = F ÷ A", where=[("P", "pressure", "Pa"), ("F", "force", "N"), ("A", "area", "m²")],
             pts=["1 pascal = 1 N m⁻²", "Same force, smaller area: bigger pressure. A thumbtack goes into wood; snowshoes stop you sinking"],
             plan="Define pressure; discuss area examples."),
        dict(k="example", t="Pressure", m=3, q="A force of 500 N acts on an area of 0.25 m². Find the pressure.", steps=["P = 500 ÷ 0.25"], ans="2000 Pa", plan="Worked example."),
        dict(k="formula", t="Pressure in a liquid", m=6, f="P = hρg      P(abs) = P(atm) + hρg",
             pts=["h = depth, ρ = density of the liquid", "Atmospheric pressure P(atm) ≈ 1 × 10⁵ Pa", "Pressure acts at right angles to surfaces, increases with depth, and is the same in all directions at a point"],
             plan="Pressure in a liquid and absolute pressure; properties of liquid pressure."),
        dict(k="example", t="Ten metres down", m=4, q="Find the pressure due to the water, and the absolute pressure, 10 m deep in water.",
             steps=["hρg = 10 × 1000 × 9.8 = 9.8 × 10⁴ Pa", "P(abs) = 1.0 × 10⁵ + 9.8 × 10⁴"], ans="9.8 × 10⁴ Pa; 1.98 × 10⁵ Pa", plan="Worked example."),
        labfrom(25, 20, img="ch09_depth.png", plan="Experiment 25: groups measure pressure at increasing depths and plot pressure against depth."),
        dict(k="check", t="Practice", m=10, qs=[
            ("A 600 N person stands on 0.04 m². Pressure?", "15 000 Pa"), ("Pressure due to sea water (1030 kg m⁻³) at 5 m?", "5 × 1030 × 9.8 = 50 470 Pa ≈ 5.0 × 10⁴ Pa"),
            ("Why are dam walls thicker at the bottom?", "Pressure increases with depth"), ("What is absolute pressure?", "Atmospheric pressure plus the pressure due to the liquid")],
             plan="Pressure calculations.")],
    exit=[("Define the pascal.", "1 N m⁻²"), ("Pressure due to water at 2 m?", "19 600 Pa"), ("Does pressure at a point in a liquid depend on direction?", "No: it is the same in all directions")],
    homework="Pressure questions in the FIOS Chapter 9 Worked Examples.",
    resources=RES + ["Pressure sensor or manometer, tall container of water, metre stick", "FIOS Experiment lab: Experiment 25 (physics/#lab-25)"],
    support="Give a P = F ÷ A triangle and an area conversion guide (cm² to m²).",
    stretch="Why does a diver's ears hurt more at 4 m than at 2 m?",
    misconceptions=["Forgetting to add atmospheric pressure for absolute pressure.", "Area not in m²."],
)

L3 = dict(
    title="Buoyancy, air pressure and the law of gravitation",
    spec=SPEC,
    intentions=["Explain the buoyancy force and flotation", "Explain atmospheric pressure", "State Newton's law of universal gravitation",
                "Use F = Gm₁m₂ ÷ d² and the inverse square law"],
    prior="Lesson 2: pressure in liquids.",
    starter=[("P = hρg: what is h?", "Depth"), ("Atmospheric pressure at sea level?", "About 1 × 10⁵ Pa"), ("Does pressure increase or decrease with depth?", "Increase"),
             ("2² = ? and 3² = ?", "4 and 9")],
    blocks=[
        dict(k="concept", t="Buoyancy force (upthrust)", m=6, img="ch09_buoyancy.png", pts=["The overall upward force on an object in a fluid", "Caused by the greater pressure on the deeper parts of the object",
                                                                   "A floating ship: buoyancy force = weight, so the resultant force is zero"],
             plan="Buoyancy as a consequence of pressure increasing with depth."),
        dict(k="concept", t="Pressure in gases and the atmosphere", m=5, pts=["Gas pressure behaves like liquid pressure, but gas density is very small",
                                                                              "Atmospheric pressure is caused by the weight of the air above us: about 1 × 10⁵ Pa at sea level",
                                                                              "It decreases with height, varies with the weather, and is measured with a barometer"],
             plan="Atmospheric pressure and barometers."),
        dict(k="formula", t="Newton's law of universal gravitation", m=6, f="F = G m₁m₂ ÷ d²",
             pts=["Any two point masses attract each other with a force proportional to the product of their masses and inversely proportional to the square of their distance apart",
                  "G = 6.7 × 10⁻¹¹ N m² kg⁻²", "Gravity is always attractive; both masses feel the same size force"],
             plan="State the law of gravitation and the formula."),
        dict(k="example", t="Two 10 kg masses", m=4, q="Find the gravitational force between two 10 kg masses 0.5 m apart.",
             steps=["F = 6.7 × 10⁻¹¹ × 10 × 10 ÷ 0.5²"], ans="2.7 × 10⁻⁸ N (tiny)", plan="Worked example."),
        dict(k="concept", t="The inverse square law", m=5, pts=["F ∝ 1 ÷ d²", "Double the distance: the force becomes one quarter", "Treble the distance: one ninth",
                                                                "Distances are measured between the centres of spheres such as planets"],
             plan="Inverse square law reasoning."),
        dict(k="check", t="Practice", m=22, qs=[
            ("The distance between two masses is halved. What happens to the force?", "It becomes four times bigger"),
            ("Why does the Moon have no atmosphere?", "Its gravity is too weak to hold gas molecules"),
            ("A boat floats. Compare the buoyancy force and its weight.", "Equal and opposite"),
            ("Find the force between 50 kg and 60 kg students 1 m apart.", "6.7 × 10⁻¹¹ × 3000 = 2.0 × 10⁻⁷ N"),
            ("Is the force of the Earth on you bigger than your force on the Earth?", "No: they are equal (Newton's third law)")],
             plan="Mixed practice on buoyancy and gravitation.")],
    exit=[("State Newton's law of gravitation.", "Two point masses attract with a force proportional to the product of the masses and inversely proportional to the square of the distance"),
          ("Distance trebled: force?", "One ninth"), ("Cause of buoyancy?", "Greater pressure on the deeper parts of the object")],
    homework="Gravitation questions on the FIOS Chapter 9 Student Worksheet.",
    resources=RES + ["FIOS Chapter 9 Student Worksheet (PDF)"],
    support="Give an inverse square table: d, 2d, 3d, 4d and F, F/4, F/9, F/16.",
    stretch="Explain why we feel the Earth's gravity but not the pull of the person beside us.",
    misconceptions=["Forgetting to square the distance.", "Saying a floating object has no forces on it."],
)

L4 = dict(
    title="Gravitational field strength and escape velocity",
    spec=SPEC[1:],
    level="Higher and Ordinary (escape velocity is Higher Level)",
    intentions=["Derive and use g = GM ÷ R²", "Explain how g changes with distance from the Earth", "Define gravitational field strength", "(HL) Use the escape velocity formula"],
    prior="Lesson 3: F = Gm₁m₂ ÷ d².",
    starter=[("Value of G?", "6.7 × 10⁻¹¹ N m² kg⁻²"), ("Distance doubled: force?", "A quarter"), ("W = ?", "mg"), ("Unit of weight?", "newton")],
    blocks=[
        dict(k="formula", t="g from the law of gravitation", m=6, f="g = GM ÷ R²      g(d) = GM ÷ d²",
             pts=["From mg = GMm ÷ R², the mass m cancels", "g and weight decrease as you move away from the Earth"], plan="Derive g = GM ÷ R²."),
        dict(k="example", t="g at the Earth's surface", m=5, q="M = 6.0 × 10²⁴ kg and R = 6.4 × 10⁶ m. Find g at the surface and at d = 2R.",
             steps=["g = 6.7 × 10⁻¹¹ × 6.0 × 10²⁴ ÷ (6.4 × 10⁶)² = 9.8 m s⁻²", "At 2R the distance doubles, so g is a quarter"], ans="9.8 m s⁻²; about 2.5 m s⁻²", plan="Worked example."),
        dict(k="image", t="Gravitational field strength", img="ch09_field.png", m=6, cap="Field strength g = F ÷ m, unit N kg⁻¹ (the same as m s⁻²). Closer lines mean a stronger field.",
             plan="Define gravitational field strength; field lines around the Earth."),
        dict(k="formula", t="Escape velocity (HL)", kick="Higher Level", m=5, f="v(e) = √(2GM ÷ r)",
             pts=["r is the distance from the centre of the body; M is its mass", "The mass of the escaping object does not matter"], plan="HL: escape velocity."),
        dict(k="example", t="Escaping the Earth (HL)", m=4, q="Find the escape velocity from the Earth's surface.", steps=["v = √(2 × 6.7 × 10⁻¹¹ × 6.0 × 10²⁴ ÷ 6.4 × 10⁶)"],
             ans="1.1 × 10⁴ m s⁻¹", plan="HL worked example."),
        dict(k="check", t="Exam practice", m=22, qs=[
            ("Unit of gravitational field strength?", "N kg⁻¹"), ("g at 3R from the Earth's centre?", "9.8 ÷ 9 = 1.1 m s⁻²"),
            ("The Moon: M = 7.4 × 10²² kg, R = 1.7 × 10⁶ m. Find g.", "6.7 × 10⁻¹¹ × 7.4 × 10²² ÷ (1.7 × 10⁶)² = 1.7 m s⁻²"),
            ("A 70 kg astronaut on the Moon: weight?", "70 × 1.7 = 119 N"),
            ("(HL) Does a heavier rocket need a higher escape velocity?", "No: escape velocity does not depend on the mass of the object")],
             plan="Exam-style questions; then FIOS Chapter 9 Examination Questions.")],
    exit=[("Define gravitational field strength.", "Force per unit mass at a point"), ("What happens to g as you move away from the Earth?", "It decreases (inverse square)"),
          ("In g = GM ÷ R², what is R?", "The radius of the Earth (distance from its centre)")],
    homework="FIOS Chapter 9 Chapter Test.",
    resources=RES + ["FIOS Chapter 9 Examination Questions (PDF)", "FIOS Chapter 9 Chapter Test (PDF)"],
    support="Give a calculator method card for powers of ten.",
    stretch="Find the height above the Earth's surface at which g is half its surface value (about 2.65 × 10⁶ m).",
    misconceptions=["Using the distance from the surface instead of the centre.", "Mixing up G and g."],
)

CH = dict(n=9, title="Density, Pressure and Gravity", spec=SPEC + [s for s in [xspec(5), xspec(25)] if s], lessons=[L1, L2, L3, L4])
