"""Chapter 2: Reflection of Light. Content follows the FIOS Chapter 2 revision notes."""
import optics as o

RES = ["FIOS Chapter 2 Revision Notes (PDF)", "FIOS Chapter 2 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.3: Wave behaviour caused by the interaction of waves with their environment", "Strand 2.4: Electromagnetic energy"]

def art():
    o.reflection_law("ch02_law.png"); o.plane_mirror_image("ch02_image.png"); o.diffuse_regular("ch02_diffuse.png")

L1 = dict(
    title="The nature of light and how we see",
    spec=SPEC[1:] + ["Unifying strand: Investigating in science"],
    intentions=["Describe light as a form of energy that travels at about 3 × 10⁸ m s⁻¹", "Give examples of light energy being converted to other forms and back",
                "Show by experiment that light travels in straight lines", "Describe diverging, converging and parallel beams",
                "Solve problems using speed = distance ÷ time for light", "Explain how we see luminous and non-luminous objects"],
    prior="Junior Cycle: light travels in straight lines; energy conversions. Speed = distance ÷ time.",
    starter=[("What is the unit of speed?", "metre per second, m s⁻¹"), ("Write 300 000 000 in scientific notation.", "3 × 10⁸"),
             ("Name one energy conversion in a mobile phone.", "Electrical energy to light (or sound) energy"),
             ("What is a systematic error?", "An error that makes readings always too high or always too low")],
    blocks=[
        dict(k="concept", t="Light is a form of energy", m=6, pts=[
            "Light travels away from its source at about 3 × 10⁸ m s⁻¹ in a vacuum",
            "A smartphone screen converts electrical energy into light energy",
            "A solar cell converts light energy into electrical energy",
            "Light usually travels in straight lines"],
             plan="Introduce light as energy; ask students for conversions to and from light energy."),
        dict(k="task", t="Demonstration: light travels in straight lines", kick="Demonstration", m=8, pts=[
            "Make a small hole in the centre of three cards. Stand them in a row between a lit bulb and your eye.",
            "Pass a thread through the three holes and pull it tight, so the holes are in a straight line.",
            "Remove the thread. Can you see the bulb? Now move one card slightly to the side. What happens?",
            "Conclusion: you only see the bulb when the holes are in a straight line, so light travels in straight lines."],
             note="This is Demonstration Experiment 2.1 in the notes. A ray box and a sheet of card with holes works well.",
             plan="Demonstration Experiment 2.1: three cards with holes and a thread show that light travels in straight lines."),
        dict(k="table", t="Rays and beams", m=4, w=[3.2, 4.8, 4.1], head=["Beam", "Rays", "Example"],
             rows=[["Diverging", "Spread out (wider)", "Light from a torch"], ["Converging", "Come together (narrower)", "Rays heading towards a point"],
                   ["Parallel", "Same width throughout", "A laser"]],
             plan="A light ray is a straight line with an arrow. Teach diverging, converging and parallel beams."),
        dict(k="formula", t="The speed of light", m=4, f="speed = distance ÷ time", where=[("c", "speed of light ≈ 3 × 10⁸", "m s⁻¹")],
             pts=["distance = speed × time;  time = distance ÷ speed", "Distance in metres, time in seconds"],
             plan="Recap the speed formula and its rearrangements using c = 3 × 10⁸ m s⁻¹."),
        dict(k="example", t="Light from the Sun", m=5, q="Sunlight travels 1.5 × 10¹¹ m to the Earth. How long does it take?",
             steps=["time = distance ÷ speed", "time = 1.5 × 10¹¹ ÷ 3 × 10⁸"], ans="500 s (about 8 minutes 20 seconds)",
             plan="Worked example: time for sunlight to reach Earth."),
        dict(k="concept", t="How we see", m=7, pts=[
            "Luminous objects give out their own light: the Sun, stars, fire, an LED bulb",
            "Non-luminous objects only reflect light: the Moon, planets, most everyday objects",
            "To see an object, light from it must enter the eye",
            "The brain assumes light travels in straight lines, so it sees each point where its light appears to come from",
            "The cornea and lens focus light onto the retina, which sends signals along the optic nerve to the brain"],
             plan="Luminous and non-luminous objects; how the eye and brain see an object."),
        dict(k="check", t="Practice", m=14, qs=[
            ("Is the Moon luminous or non-luminous?", "Non-luminous: it reflects light from the Sun"),
            ("Name the type of beam a laser gives.", "Parallel"),
            ("How far does light travel in 2 s?", "3 × 10⁸ × 2 = 6 × 10⁸ m"),
            ("Light takes 1.3 s to reach us from the Moon. How far away is the Moon?", "3 × 10⁸ × 1.3 = 3.9 × 10⁸ m"),
            ("Why can we not see in a completely dark room?", "No light enters the eye from the objects")],
             plan="Independent practice on beams, luminous objects and speed of light calculations.")],
    exit=[("Give the speed of light in a vacuum.", "About 3 × 10⁸ m s⁻¹"),
          ("Name a device that converts light energy into electrical energy.", "A solar cell"),
          ("How long does light take to travel 6 × 10⁸ m?", "6 × 10⁸ ÷ 3 × 10⁸ = 2 s")],
    homework="Speed of light questions on the FIOS Chapter 2 Student Worksheet.",
    resources=RES + ["Three cards with holes, thread and a bulb or ray box", "FIOS Chapter 2 Student Worksheet (PDF)"],
    support="Give a formula triangle for speed, distance and time.",
    stretch="How long does light take to cross the Atlantic (about 5000 km)? (about 0.017 s)",
    misconceptions=["Saying we see a non-luminous object because it gives out light: it reflects light.", "Forgetting to use metres and seconds."],
)

L2 = dict(
    title="Reflection and the laws of reflection",
    spec=SPEC[:1] + ["Unifying strand: Investigating in science"],
    intentions=["Explain the difference between diffuse and regular reflection", "Name the incident ray, reflected ray, normal and the angles of incidence and reflection",
                "State the two laws of reflection", "Carry out an experiment to demonstrate the laws of reflection", "Draw ray diagrams for reflection at a plane mirror"],
    prior="Lesson 1. Using a protractor.",
    starter=[("What is the speed of light?", "About 3 × 10⁸ m s⁻¹"), ("Give one luminous and one non-luminous object.", "For example: the Sun; the Moon"),
             ("What type of beam spreads out?", "Diverging"), ("What angle does a normal make with a surface?", "90°")],
    room="Lab (ray boxes)",
    blocks=[
        dict(k="image", t="Two types of reflection", img="ch02_diffuse.png", m=6,
             cap="Smooth surfaces reflect light in one direction. Rough surfaces scatter it in all directions.",
             plan="Compare regular reflection (smooth surface, clear image) with diffuse reflection (rough surface, light scattered)."),
        dict(k="table", t="Diffuse and regular reflection", m=4, w=[2.6, 4.75, 4.75], head=["", "Diffuse reflection", "Regular reflection"],
             rows=[["Surface", "Rough", "Smooth and polished"], ["What happens", "Light scattered in all directions", "Light reflected in one direction"],
                   ["Result", "Seen from many positions; no mirror image", "A clear, mirror-like image"], ["Examples", "Book, paper", "Plane mirror, still water"]],
             plan="Students copy the comparison table."),
        dict(k="image", t="Naming the parts", img="ch02_law.png", m=5,
             cap="Both angles are measured from the normal, not from the mirror.",
             plan="Label incident ray, reflected ray, normal, angle of incidence i and angle of reflection r."),
        dict(k="define", t="The laws of reflection", m=5, items=[
            ("Law 1", "The incident ray, the normal at the point of incidence and the reflected ray all lie in the same plane"),
            ("Law 2", "The angle of incidence is equal to the angle of reflection: i = r")],
             plan="State the two laws of reflection; students learn them word for word."),
        dict(k="task", t="Experiment: the laws of reflection", kick="Experiment", m=18, pts=[
            "Place a plane mirror upright on a sheet of paper and draw a line along its back edge.",
            "Shine a narrow ray from a ray box at the mirror. Mark the incident and reflected rays with pencil dots.",
            "Remove the mirror. Join the dots, draw the normal at 90° to the mirror line, and measure i and r with a protractor.",
            "Repeat for four more angles of incidence. Record i and r in a table.",
            "Conclusion: in every case i = r."],
             note="Demonstration Experiment 2.2 in the notes. A laser pointer can replace the ray box; remind students never to point it at eyes.",
             plan="Students carry out Demonstration Experiment 2.2 with ray box, plane mirror and protractor, recording i and r for five angles."),
        dict(k="check", t="Check your understanding", m=10, qs=[
            ("The angle of incidence is 35°. What is the angle of reflection?", "35°"),
            ("A ray hits a mirror at 60° to the mirror surface. What is the angle of incidence?", "30° (measured from the normal)"),
            ("Why can you see a book from anywhere in the room?", "Its rough surface reflects light diffusely, in all directions"),
            ("What is the normal?", "A line at 90° to the surface at the point of incidence")])],
    exit=[("State the second law of reflection.", "The angle of incidence equals the angle of reflection"),
          ("From where are angles measured in ray diagrams?", "From the normal"),
          ("Which type of reflection gives a clear image?", "Regular reflection")],
    homework="Learn the two laws of reflection. Draw two neat reflection ray diagrams with labels.",
    resources=RES + ["Ray boxes, plane mirrors, protractors, A4 paper", "FIOS Chapter 2 Worked Examples (PDF)"],
    safety="If lasers are used instead of ray boxes, never look into the beam or point it at anyone.",
    support="Provide a printed protractor template with the normal already drawn.",
    stretch="Two mirrors are at 90°. A ray hits the first at i = 30°. Draw the path and find the angle at which it leaves the second mirror.",
    misconceptions=["Measuring the angle from the mirror surface instead of the normal.", "Forgetting the arrows on rays."],
)

L3 = dict(
    title="Images in a plane mirror",
    spec=SPEC[:1],
    intentions=["Draw a ray diagram to show how a plane mirror forms an image", "Explain what a virtual image is",
                "List the properties of the image in a plane mirror", "Describe uses of plane mirrors, including the periscope", "Solve problems on reflection at a plane mirror"],
    prior="Lesson 2: the laws of reflection.",
    starter=[("State the first law of reflection.", "Incident ray, normal and reflected ray lie in the same plane"),
             ("i = 25°. What is r?", "25°"), ("What is diffuse reflection?", "Reflection from a rough surface that scatters light in all directions"),
             ("What does lateral mean?", "Sideways (left and right)")],
    blocks=[
        dict(k="image", t="How a plane mirror forms an image", img="ch02_image.png", m=10,
             cap="The reflected rays appear to come from Q behind the mirror. No light actually passes through Q.",
             note="Draw this live: two rays from P, each obeying i = r, then extend the reflected rays backwards with dashed lines.",
             plan="Build up the ray diagram for a point object: two rays obeying i = r, extended backwards with dashed lines to locate the image."),
        dict(k="define", t="Virtual image", m=4, items=[("Virtual image", "An image formed by the apparent intersection of rays. It cannot be shown on a screen.")],
             plan="Define a virtual image."),
        dict(k="concept", t="Properties of the image in a plane mirror", m=6, pts=[
            "Virtual: it cannot be shown on a screen", "Upright", "The same size as the object",
            "As far behind the mirror as the object is in front", "Laterally inverted: left and right are swapped"],
             note="Ask why AMBULANCE is written backwards on the front of ambulances (so drivers read it correctly in their mirror).",
             plan="List the five properties of the image; discuss lateral inversion with the AMBULANCE example."),
        dict(k="concept", t="Uses of mirrors", m=5, pts=[
            "Looking at yourself: a bathroom mirror", "Periscope: two plane mirrors let you see over or around obstacles",
            "Vehicle mirrors", "Solar furnace: mirrors direct sunlight onto one spot to produce heat"],
             plan="Uses of plane mirrors, including the periscope; mirrors in technology."),
        dict(k="task", t="Draw it: the exam method", m=10, pts=[
            "1. Draw the mirror as a straight line and the normal at 90° as a dashed line.",
            "2. Draw the incident ray to the point of incidence, with an arrow pointing towards the mirror.",
            "3. Measure i from the normal. Draw the reflected ray at the same angle on the other side, arrow pointing away.",
            "4. To find a virtual image, extend the reflected rays backwards with dashed lines. The image is where they meet.",
            "Now draw the image of a point object 4 cm in front of a mirror, using two rays."],
             plan="Students follow the exam method to draw a full ray diagram for a point object."),
        dict(k="check", t="Practice", m=13, qs=[
            ("A girl stands 2 m in front of a plane mirror. How far is she from her image?", "4 m"),
            ("She walks 0.5 m towards the mirror. How far is she from her image now?", "3 m"),
            ("Can the image in a plane mirror be caught on a screen? Why?", "No: it is virtual; no light passes through it"),
            ("Is the image in a plane mirror upside down?", "No: it is upright but laterally inverted"),
            ("How many mirrors are in a simple periscope?", "Two")],
             plan="Practice questions on image distance and properties; self-mark.")],
    exit=[("List three properties of an image in a plane mirror.", "Any three: virtual, upright, same size, same distance behind, laterally inverted"),
          ("What is a virtual image?", "An image formed by the apparent intersection of rays; cannot be shown on a screen"),
          ("An object is 30 cm in front of a mirror. Where is the image?", "30 cm behind the mirror")],
    homework="Complete the FIOS Chapter 2 Student Worksheet, then try the Chapter 2 Chapter Test.",
    resources=RES + ["Rulers, protractors", "FIOS Chapter 2 Chapter Test (PDF)", "FIOS Chapter 2 Examination Questions (PDF)"],
    support="Give a partly drawn ray diagram with the mirror and normals in place.",
    stretch="Explain why you only need a mirror half your height to see your whole body.",
    misconceptions=["Saying light rays pass through a virtual image.", "Using solid lines behind the mirror instead of dashed lines.",
                    "Calling the image upside down: it is upright but laterally inverted."],
)

CH = dict(n=2, title="Reflection of Light", spec=SPEC + ["Unifying strand: Investigating in science"], lessons=[L1, L2, L3])
