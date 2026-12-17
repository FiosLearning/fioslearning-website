"""Chapter 3: Refraction of Light. Content follows the FIOS Chapter 3 revision notes and Experiment 14."""
from art import *
import optics as o
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 3 Revision Notes (PDF)", "FIOS Chapter 3 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.3: Wave behaviour caused by the interaction of waves with their environment"]

def art():
    o.refraction("ch03_towards.png"); o.refraction("ch03_away.png", True, 30); o.tir("ch03_tir.png"); o.fibre("ch03_fibre.png")
    prisms()


def prisms():
    f, axs = plt.subplots(1, 2, figsize=(9, 4.6), dpi=150); f.patch.set_alpha(0)
    for ax in axs: ax.set_aspect("equal"); ax.axis("off")
    ax = axs[0]; ax.set_xlim(-1.6, 4.6); ax.set_ylim(-1.8, 4.6); ax.set_title("Turned through 90°", fontsize=15, color=INK, fontweight="bold")
    ax.add_patch(Polygon([(0, 0), (4, 0), (0, 4)], fc="#DCE9F7", ec=BLUE, lw=2))
    o.ray(ax, -1.4, 1.5, 0, 1.5); o.ray(ax, 0, 1.5, 2.5, 1.5); o.ray(ax, 2.5, 1.5, 2.5, 0); o.ray(ax, 2.5, 0, 2.5, -1.5)
    ax.plot([1.6, 3.4], [0.6, 2.4], color=MUTE, lw=1.2, ls="--"); ax.text(3.05, 1.75, "45°", fontsize=13, color=INK)
    ax = axs[1]; ax.set_xlim(-0.8, 4.8); ax.set_ylim(-2.7, 2.8); ax.set_title("Turned through 180°", fontsize=15, color=INK, fontweight="bold")
    ax.add_patch(Polygon([(0, 0), (4, 0), (2, 2)], fc="#DCE9F7", ec=BLUE, lw=2))
    o.ray(ax, 1, -1.5, 1, 0); o.ray(ax, 1, 0, 1, 1); o.ray(ax, 1, 1, 3, 1); o.ray(ax, 3, 1, 3, 0); o.ray(ax, 3, 0, 3, -1.5)
    ax.text(2, -2.3, "two total internal\nreflections", ha="center", fontsize=12, color=MUTE)
    save(f, "ch03_prisms.png")

L1 = dict(
    title="What is refraction?",
    spec=SPEC,
    intentions=["Define refraction and a transparent medium", "Name the incident ray, refracted ray, emergent ray and the angles i and r",
                "Predict which way light bends going into a denser or a rarer medium", "Explain everyday effects of refraction, including real and apparent depth"],
    prior="Chapter 2: the normal and measuring angles from it.",
    starter=[("State the law i = r in words.", "The angle of incidence equals the angle of reflection"), ("From where do we measure angles in ray diagrams?", "The normal"),
             ("What is a virtual image?", "An image formed by the apparent intersection of rays"), ("What is the speed of light in a vacuum?", "About 3 × 10⁸ m s⁻¹")],
    blocks=[
        dict(k="define", t="Key definitions", m=5, items=[
            ("Transparent medium", "A substance through which light can travel and through which you can see clearly"),
            ("Refraction", "The bending of a ray of light when it goes from one medium to another")],
             plan="Define transparent medium and refraction. Demonstrate with a ray box and glass block."),
        dict(k="image", t="Air to glass: towards the normal", img="ch03_towards.png", m=6, cap="Rarer to denser: the ray bends towards the normal, r is smaller than i, and light slows down.",
             plan="Ray diagram for light going from air into glass."),
        dict(k="image", t="Glass to air: away from the normal", img="ch03_away.png", m=5, cap="Denser to rarer: the ray bends away from the normal, r is larger than i, and light speeds up.",
             plan="Ray diagram for light going from glass into air."),
        dict(k="table", t="Which way does light bend?", m=5, w=[2.8, 4.65, 4.65], head=["", "Rarer → denser (air → glass)", "Denser → rarer (glass → air)"],
             rows=[["Bends", "Towards the normal", "Away from the normal"], ["Angles", "r is smaller than i", "r is larger than i"], ["Speed of light", "Decreases", "Increases"]],
             pts=[], plan="Summary table; note that light entering along the normal is not bent."),
        dict(k="concept", t="Refraction in everyday life", m=8, pts=[
            "A straw looks bent in a glass of water", "A swimming pool looks shallower than it really is", "A mirage on a hot road or in a desert",
            "Real depth: how deep the object really is. Apparent depth: how deep it appears",
            "Light from the bottom bends away from the normal as it leaves the water, so it appears to come from a point nearer the surface"],
             note="Demonstrate with a coin in a beaker: move your head until the coin just disappears, then add water.",
             plan="Everyday refraction; explain real and apparent depth with a coin-in-a-beaker demonstration."),
        dict(k="check", t="Check your understanding", m=19, qs=[
            ("Light goes from water into air. Does it bend towards or away from the normal?", "Away from the normal"),
            ("Light goes from air into glass along the normal. What happens?", "It passes straight through without bending"),
            ("Which is larger when light goes from air into water: i or r?", "i"),
            ("Why does a swimming pool look shallower than it is?", "Light from the bottom bends away from the normal as it leaves the water, so it appears to come from a shallower point"),
            ("What is the emergent ray?", "The ray that leaves the glass block on the far side")],
             plan="Students answer, then draw the path of a ray through a rectangular glass block and label every ray and angle.")],
    exit=[("Define refraction.", "The bending of light when it goes from one medium to another"),
          ("Light slows down entering a medium. Which way does it bend?", "Towards the normal"),
          ("Give one everyday example of refraction.", "Any one: bent straw, shallow-looking pool, mirage")],
    homework="Draw and label the path of a ray through a glass block (incident, refracted and emergent rays, normals, i and r).",
    resources=RES + ["Ray box, rectangular glass block, beaker, coin, water"],
    support="Give a labelled diagram to copy before students draw their own.",
    stretch="Explain why the emergent ray from a rectangular block is parallel to the incident ray.",
    misconceptions=["Measuring angles from the surface instead of the normal.", "Mixing up towards (rarer → denser) and away (denser → rarer)."],
)

L2 = dict(
    title="Snell's law and refractive index",
    spec=SPEC + [s for s in [xspec(14)] if s],
    intentions=["State the laws of refraction", "Define refractive index", "Use n = sin i ÷ sin r to find n or an angle",
                "Carry out the experiment to verify Snell's law and find the refractive index of glass"],
    prior="Lesson 1. Using sin and sin⁻¹ on a calculator in degree mode.",
    room="Lab (ray boxes)",
    starter=[("Air to glass: towards or away from the normal?", "Towards"), ("What is apparent depth?", "How deep an object appears to be"),
             ("sin 30° = ?", "0.5"), ("If sin x = 0.5, what is x?", "30°")],
    blocks=[
        dict(k="define", t="The laws of refraction", m=6, items=[
            ("First law", "The incident ray, the normal at the point of incidence and the refracted ray all lie in the same plane"),
            ("Snell's law", "The ratio sin i ÷ sin r is a constant for two given media"),
            ("Refractive index n", "The ratio sin i ÷ sin r when light travels from a vacuum (or air) into the medium")],
             plan="State the laws of refraction and define refractive index."),
        dict(k="formula", t="Snell's law", m=4, f="n = sin i ÷ sin r", where=[("i", "angle in air (or vacuum)", ""), ("r", "angle in the medium", "")],
             pts=["To find an angle: sin r = sin i ÷ n, then use sin⁻¹", "Check the calculator is in degree mode", "Water 1.33; crown glass 1.5; diamond 2.42"],
             plan="Give the formula and typical values of n."),
        dict(k="example", t="Finding n", m=4, q="Light goes from air into glass with i = 50° and r = 31°. Find the refractive index of the glass.",
             steps=["n = sin i ÷ sin r = sin 50° ÷ sin 31°", "= 0.766 ÷ 0.515"], ans="n = 1.49 (about 1.5)", plan="Worked example: finding n."),
        labfrom(14, 26, plan="Experiment 14: students measure i and r for five angles, calculate sin i and sin r, and plot sin i against sin r. The slope is n."),
        dict(k="check", t="Practice", m=8, qs=[
            ("i = 40°, r = 25°. Find n.", "sin 40° ÷ sin 25° = 0.643 ÷ 0.423 = 1.52"),
            ("Light enters water (n = 1.33) at i = 45°. Find r.", "sin r = sin 45° ÷ 1.33 = 0.532, r = 32°"),
            ("What does the graph of sin i against sin r look like?", "A straight line through the origin; its slope is n")],
             plan="Practice calculations; collect results from groups to compare values of n.")],
    exit=[("State Snell's law.", "sin i ÷ sin r is a constant for two given media"),
          ("i = 60°, r = 35°. Find n.", "0.866 ÷ 0.574 = 1.51"),
          ("Why does the graph of sin i against sin r go through the origin?", "Because sin i is proportional to sin r (when i = 0, r = 0)")],
    homework="Write up Experiment 14 (graph, slope and value of n) in the FIOS Experiment lab or your lab book.",
    resources=RES + ["Ray box, rectangular glass block, protractor, A4 paper, graph paper", "FIOS Experiment lab: Experiment 14 (physics/#lab-14)"],
    support="Give a results table with sin i and sin r columns already set up.",
    stretch="Why is it better to find n from the slope of a graph than from one pair of angles?",
    misconceptions=["Writing n = sin r ÷ sin i.", "Calculator in radian mode."],
)

L3 = dict(
    title="Refractive index, speed and total internal reflection",
    spec=SPEC,
    intentions=["Calculate refractive index from the speeds of light", "Define critical angle", "Explain total internal reflection and its two conditions",
                "(HL) Use n = 1 ÷ sin C"],
    prior="Lesson 2: Snell's law.",
    starter=[("Write Snell's law as a formula.", "n = sin i ÷ sin r"), ("What is the refractive index of crown glass?", "About 1.5"),
             ("Glass to air: towards or away from the normal?", "Away from the normal"), ("i = 30°, n = 1.5. Find r for air to glass.", "sin r = 0.5 ÷ 1.5 = 0.333, r = 19.5°")],
    blocks=[
        dict(k="formula", t="Refractive index and speed", m=6, f="n = speed of light in air ÷ speed of light in the medium",
             pts=["Light changes speed when it changes medium, which is why it changes direction", "Rearranged: speed in medium = c ÷ n",
                  "The greater n is, the more light slows down", "If two media have the same n, light has the same speed in both, so there is no refraction"],
             plan="Explain refraction in terms of change of speed; give n = c(air) ÷ c(medium)."),
        dict(k="example", t="Speed of light in glass", m=4, q="Glass has refractive index 1.5. Find the speed of light in the glass.",
             steps=["speed in glass = 3 × 10⁸ ÷ 1.5"], ans="2 × 10⁸ m s⁻¹", plan="Worked example: speed of light in glass."),
        dict(k="image", t="Critical angle and total internal reflection", img="ch03_tir.png", m=10,
             cap="Going from denser to rarer: as i increases, r increases until r = 90° at the critical angle C.",
             note="Demonstrate with a semicircular glass block and a ray box (HL experiment 3.2 in the notes).",
             plan="Demonstrate with a semicircular block: refraction, critical angle, total internal reflection."),
        dict(k="define", t="Definitions", m=6, items=[
            ("Critical angle C", "The angle of incidence in the denser medium for which the angle of refraction is 90°"),
            ("Total internal reflection", "When i is greater than C, all the light is reflected back into the denser medium"),
            ("Two conditions", "Light goes from a denser to a rarer medium, and the angle of incidence is greater than the critical angle")],
             plan="Students copy the definitions and the two conditions for TIR."),
        dict(k="formula", t="Critical angle (Higher Level)", kick="Higher Level", m=4, f="n = 1 ÷ sin C", pts=["C is the critical angle going from the medium into air"],
             plan="HL: n = 1 ÷ sin C."),
        dict(k="example", t="Critical angle of glass (HL)", m=4, q="Find the critical angle for glass of refractive index 1.5.",
             steps=["sin C = 1 ÷ n = 1 ÷ 1.5 = 0.667", "C = sin⁻¹(0.667)"], ans="C = 41.8°", plan="HL worked example."),
        dict(k="check", t="Practice", m=14, qs=[
            ("Light travels at 2.25 × 10⁸ m s⁻¹ in water. Find n for water.", "3 × 10⁸ ÷ 2.25 × 10⁸ = 1.33"),
            ("Can total internal reflection happen when light goes from air into glass?", "No: it only happens going from denser to rarer"),
            ("Is the critical angle an angle of incidence or of refraction?", "An angle of incidence"),
            ("(HL) Diamond has n = 2.42. Find its critical angle.", "sin C = 1 ÷ 2.42 = 0.413, C = 24.4°")],
             plan="Practice questions including HL critical angle calculations.")],
    exit=[("Give the two conditions for total internal reflection.", "Denser to rarer, and angle of incidence greater than the critical angle"),
          ("n = 1.6. Speed of light in the medium?", "3 × 10⁸ ÷ 1.6 = 1.875 × 10⁸ m s⁻¹"),
          ("(HL) C = 48.8° for water. Find n.", "1 ÷ sin 48.8° = 1.33")],
    homework="Critical angle and speed questions on the FIOS Chapter 3 Student Worksheet.",
    resources=RES + ["Semicircular glass block and ray box", "FIOS Chapter 3 Student Worksheet (PDF)"],
    level="Higher and Ordinary (n = 1 ÷ sin C is Higher Level)",
    support="Give the two conditions for TIR as a checklist to tick for each question.",
    stretch="Explain why diamonds sparkle, using their small critical angle.",
    misconceptions=["Saying TIR can happen from rarer to denser.", "Calling the critical angle an angle of refraction.", "Saying light is 'absorbed' at the boundary in TIR."],
)

L4 = dict(
    title="Uses of total internal reflection",
    spec=SPEC + ["Cross-cutting theme: Technology", "Cross-cutting theme: Health"],
    intentions=["Explain how a 45°–90°–45° prism turns light through 90° or 180°", "Describe how an optical fibre carries light",
                "Explain why fibres have a cladding of lower refractive index", "Describe uses of TIR in medicine, communications and road safety"],
    prior="Lesson 3: critical angle and TIR.",
    starter=[("Define critical angle.", "The angle of incidence in the denser medium for which the angle of refraction is 90°"),
             ("Critical angle of glass?", "About 42° (41.8°)"), ("n = 1.33. Speed of light?", "About 2.26 × 10⁸ m s⁻¹"),
             ("Give the conditions for TIR.", "Denser to rarer; i greater than C")],
    blocks=[
        dict(k="concept", t="Prisms", m=8, img="ch03_prisms.png", pts=[
            "In a 45°–90°–45° prism, a ray entering a short face hits the long face at 45°",
            "45° is greater than the critical angle of glass (about 42°), so the ray is totally internally reflected",
            "One reflection turns the ray through 90° (periscopes); two reflections turn it through 180° (binoculars)",
            "Prisms reflect almost all the light, so the image is brighter than with mirrors"],
             note="Show a right-angled prism with a ray box turning a ray through 90° and then 180°.",
             plan="Demonstrate a right-angled prism turning a ray through 90° and 180°."),
        dict(k="image", t="Optical fibres", img="ch03_fibre.png", m=8,
             cap="Light strikes the wall at more than the critical angle and is totally internally reflected again and again along the fibre.",
             plan="Explain how light travels along an optical fibre by repeated TIR."),
        dict(k="concept", t="Why fibres have a cladding", m=5, pts=[
            "If a fibre is bent too sharply, i drops below C and light escapes",
            "If two bare fibres touch, light can pass from one to the other",
            "So each fibre is coated with a cladding of lower refractive index, keeping the light inside"],
             plan="Explain why fibres are clad and why they cannot be bent too sharply."),
        dict(k="concept", t="Uses of total internal reflection", m=7, pts=[
            "Medicine: endoscopes and laparoscopic (keyhole) surgery use optical fibres to see inside the body",
            "Communications: optical fibres carry internet and phone signals as pulses of light",
            "Road safety: cat's-eye road studs and bicycle reflectors send light back towards its source",
            "Snell's window: a diver looking up sees the outside world through a circle of light at the surface"],
             plan="Applications of TIR in medicine, communications and road safety."),
        dict(k="check", t="Exam practice", m=20, qs=[
            ("Draw a ray entering a short face of a 45°–90°–45° prism at 90°. What happens at the long face, and why?", "It is totally internally reflected, because the angle of incidence (45°) is greater than the critical angle (about 42°)"),
            ("Give one medical use of optical fibres.", "Endoscope or keyhole (laparoscopic) surgery"),
            ("Why is an optical fibre coated with a material of lower refractive index?", "So light stays in the fibre by TIR and cannot pass into a touching fibre"),
            ("What happens if a fibre is bent too sharply?", "The angle of incidence becomes less than C and light escapes"),
            ("Name a road safety device that uses TIR.", "Cat's-eye road studs or bicycle reflectors")],
             plan="Exam-style questions; then begin the FIOS Chapter 3 Examination Questions.")],
    exit=[("Explain how an optical fibre carries light.", "Light strikes the inside wall at more than the critical angle and is totally internally reflected along the fibre"),
          ("Through what angle does one TIR in a right-angled prism turn a ray?", "90°"),
          ("Give a use of TIR in communications.", "Optical fibres for broadband and phone signals")],
    homework="FIOS Chapter 3 Chapter Test.",
    resources=RES + ["Right-angled prism, ray box; an optical fibre or fibre-optic lamp if available", "FIOS Chapter 3 Examination Questions (PDF)", "FIOS Chapter 3 Chapter Test (PDF)"],
    support="Give a diagram of a prism with the normal drawn on the long face.",
    stretch="Explain why a diver sees the outside world through a circle (Snell's window).",
    misconceptions=["Saying light 'bounces off' the cladding without mentioning the critical angle."],
)

CH = dict(n=3, title="Refraction of Light", spec=SPEC + [s for s in [xspec(14)] if s] + ["Cross-cutting theme: Technology", "Cross-cutting theme: Health"], lessons=[L1, L2, L3, L4])
