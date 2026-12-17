"""Chapter 4: Lenses. Content follows the FIOS Chapter 4 revision notes and Experiment 15."""
import optics as o
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 4 Revision Notes (PDF)", "FIOS Chapter 4 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.3: Wave behaviour caused by the interaction of waves with their environment", "Unifying strand: Modelling in Physics"]

def art():
    o.lens_diagram("ch04_beyond2f.png", 6, 2.5)
    o.lens_diagram("ch04_f2f.png", 4, 2.5)
    o.lens_diagram("ch04_insidef.png", 1.5, 2.5, 1.0)
    o.lens_diagram("ch04_diverging.png", 4, -2.5)
    three_rays("ch04_rays_conv.png", True); three_rays("ch04_rays_div.png", False)


def three_rays(name, conv):
    F = 2.5
    f, ax = blank(8, 5.2, (-6.6, 6.6), (-3.8, 3.8))
    ax.plot([-6.6, 6.6], [0, 0], color=MUTE, lw=1.4)
    if conv: ax.add_patch(Ellipse((0, 0), 0.45, 6.4, fc="#D6E6F5", ec=NAVY, lw=2))
    else:
        ax.plot([0, 0], [-3.2, 3.2], color=NAVY, lw=2.5)
        for yy, d in ((3.2, 1), (-3.2, -1)): ax.plot([-0.3, 0, 0.3], [yy + 0.3 * d, yy, yy + 0.3 * d], color=NAVY, lw=2.5)
    for x in (-F, F): ax.plot([x, x], [-0.12, 0.12], color=INK, lw=2); ax.text(x, -0.6, "F", ha="center", fontsize=15, color=INK)
    c1, c2, c3 = BLUE, RED, GREEN
    o.ray(ax, -6, -2.4, 0, 0, c1); o.ray(ax, 0, 0, 6, 2.4, c1)
    if conv:
        o.ray(ax, -6, 2.2, 0, 2.2, c2); o.ray(ax, 0, 2.2, 6, 2.2 - 2.2 / F * 6, c2)
        o.ray(ax, -6, -1.4, 0, 1.0, c3); o.ray(ax, 0, 1.0, 6, 1.0, c3)
    else:
        o.ray(ax, -6, 1.0, 0, 1.0, c2); o.ray(ax, 0, 1.0, 6, 1.0 + 0.4 * 6, c2); ax.plot([0, -F], [1.0, 0], color=c2, ls="--", lw=1.8)
        o.ray(ax, -6, -3.4, 0, -1.0, c3); o.ray(ax, 0, -1.0, 6, -1.0, c3); ax.plot([0, F], [-1.0, 0], color=c3, ls="--", lw=1.8)
    for (x, y), c, t in (((-6.3, -2.4), c1, "1"), ((-6.3, 2.2 if conv else 1.0), c2, "2"), ((-6.3, -1.4 if conv else -3.4), c3, "3")):
        ax.add_patch(Circle((x, y), 0.28, fc=c, ec="none")); ax.text(x, y, t, ha="center", va="center", color="white", fontsize=13, fontweight="bold")
    save(f, name)

L1 = dict(
    title="Converging and diverging lenses",
    spec=SPEC[:1],
    intentions=["Describe converging (convex) and diverging (concave) lenses", "Define optic centre, principal axis, focus and focal length",
                "Use the three standard rays for a converging lens", "Use the three standard rays for a diverging lens"],
    prior="Chapter 3: refraction.",
    starter=[("Define refraction.", "The bending of light when it goes from one medium to another"), ("Air to glass: towards or away from the normal?", "Towards"),
             ("Write Snell's law.", "n = sin i ÷ sin r"), ("What is a virtual image?", "An image formed by the apparent intersection of rays")],
    blocks=[
        dict(k="table", t="Two types of lens", m=8, w=[3.4, 4.35, 4.35], head=["", "Convex lens", "Concave lens"],
             rows=[["Shape", "Thicker at the centre", "Thicker at the sides"], ["Other name", "Converging lens", "Diverging lens"],
                   ["Parallel beam becomes", "A converging beam", "A diverging beam"], ["Focus", "Real: rays meet there", "Rays appear to come from it"]],
             note="Shine a parallel beam from a ray box (three slits) through each lens.",
             plan="Demonstrate a parallel beam through convex and concave lenses; students copy the comparison table."),
        dict(k="define", t="Words to know", m=6, items=[
            ("Optic centre", "The centre of the lens"),
            ("Principal axis", "The straight line through the optic centre at right angles to the face of the lens"),
            ("Focus F", "Where rays parallel to the axis meet (converging) or appear to come from (diverging) after the lens"),
            ("Focal length f", "The distance from the optic centre to the focus. A lens has a focus on each side, the same distance away")],
             plan="Define optic centre, principal axis, focus and focal length."),
        dict(k="concept", t="Three rays for a converging lens", m=8, img="ch04_rays_conv.png", pts=[
            "Ray 1: A ray through the optic centre passes straight through",
            "Ray 2: A ray parallel to the axis passes through the focus on the other side",
            "Ray 3: A ray through the focus emerges parallel to the axis",
            "Any two of these rays are enough to find an image"],
             plan="Teach the three standard rays for a converging lens; draw each on the board."),
        dict(k="concept", t="Three rays for a diverging lens", m=6, img="ch04_rays_div.png", pts=[
            "Ray 1: A ray through the optic centre passes straight through",
            "Ray 2: A ray parallel to the axis is refracted as if it came from the near focus",
            "Ray 3: A ray heading for the far focus emerges parallel to the axis"],
             plan="Teach the three standard rays for a diverging lens."),
        dict(k="check", t="Check your understanding", m=20, qs=[
            ("Which lens is thicker in the middle?", "A convex (converging) lens"),
            ("Where does a ray parallel to the axis go after a converging lens?", "Through the focus on the other side"),
            ("What happens to a ray through the optic centre?", "It passes straight through"),
            ("What is the focal length?", "The distance from the optic centre to the focus"),
            ("A diverging lens spreads a parallel beam. Where do the rays appear to come from?", "The focus on the same side as the incoming light")],
             plan="Questions, then students draw the three rays for each lens type with a ruler and labels.")],
    exit=[("Another name for a concave lens?", "Diverging lens"), ("State the three rays for a converging lens.", "Through optic centre: straight on; parallel: through F; through F: emerges parallel"),
          ("Define the principal axis.", "The line through the optic centre at right angles to the lens")],
    homework="Learn the three rays for each lens. Draw both sets neatly with a ruler.",
    resources=RES + ["Ray box with three slits, convex and concave lenses"],
    support="Provide printed lens outlines with the axis and foci marked.",
    stretch="Explain, using refraction, why a convex lens makes a parallel beam converge.",
    misconceptions=["Drawing rays without a ruler or arrows.", "Mixing up converging (convex) and diverging (concave)."],
)

L2 = dict(
    title="Images formed by a converging lens",
    spec=SPEC[:1],
    intentions=["Draw ray diagrams to find the image for any object position", "Tell the difference between a real and a virtual image",
                "Describe the image for objects beyond 2F, at 2F, between F and 2F, at F and inside F", "Explain how a magnifying glass works"],
    prior="Lesson 1: the three rays.",
    starter=[("What is the optic centre?", "The centre of the lens"), ("Where does a ray parallel to the axis go after a converging lens?", "Through the focus"),
             ("Another name for a convex lens?", "Converging lens"), ("Can a virtual image be put on a screen?", "No")],
    blocks=[
        dict(k="define", t="Real and virtual images", m=5, items=[
            ("Real image", "Formed by the actual intersection of rays. It can be formed on a screen and is inverted."),
            ("Virtual image", "Formed by the apparent intersection of rays. It cannot be formed on a screen and is upright.")],
             plan="Define real and virtual images."),
        dict(k="image", t="Object beyond 2F", img="ch04_beyond2f.png", m=6, cap="Real, inverted, diminished; image between F and 2F on the other side.",
             plan="Draw the ray diagram for an object beyond 2F (this is how a camera works)."),
        dict(k="image", t="Object between F and 2F", img="ch04_f2f.png", m=6, cap="Real, inverted, magnified; the nearer the object is to F, the larger the image.",
             plan="Draw the ray diagram for an object between F and 2F (a projector)."),
        dict(k="image", t="Object inside F", img="ch04_insidef.png", m=6, cap="Virtual, upright, magnified, on the same side as the object: this is a magnifying glass.",
             plan="Draw the ray diagram for an object inside F; extend rays back with dashed lines."),
        dict(k="table", t="Summary: converging lens", m=6, w=[3.3, 4.4, 4.4], head=["Object position", "Image", "Notes"],
             rows=[["Beyond 2F", "Real, inverted, diminished", "Between F and 2F"], ["At 2F", "Real, inverted, same size", "At 2F"],
                   ["Between F and 2F", "Real, inverted, magnified", "Beyond 2F"], ["At F", "At infinity", "Rays emerge parallel"],
                   ["Inside F", "Virtual, upright, magnified", "Same side: magnifying glass"], ["Very far away", "Real, inverted, much smaller", "At the focus"]],
             plan="Students complete the summary table."),
        dict(k="task", t="Draw it", m=19, pts=[
            "Use a ruler and graph paper. Let 1 square = 1 cm.",
            "A converging lens has f = 4 cm. Draw ray diagrams for an object 2 cm tall at u = 12 cm, u = 8 cm, u = 6 cm and u = 2 cm.",
            "For each, describe the image: real or virtual, upright or inverted, magnified or diminished, and measure its distance from the lens.",
            "Check: u = 12 cm gives a real image 6 cm from the lens; u = 8 cm gives a real image 8 cm away, the same size."],
             plan="Students draw four ray diagrams to scale and describe each image.")],
    exit=[("Object between F and 2F: describe the image.", "Real, inverted, magnified, beyond 2F"),
          ("Where must the object be for a magnifying glass?", "Inside F (closer than the focal length)"),
          ("Give two differences between real and virtual images.", "Real: actual rays meet, on a screen, inverted. Virtual: apparent, not on a screen, upright")],
    homework="Finish the four ray diagrams. FIOS Chapter 4 Worked Examples, ray diagram section.",
    resources=RES + ["Graph paper, rulers", "FIOS Chapter 4 Worked Examples (PDF)", "FIOS lens simulation (Physics simulations)"],
    support="Give a template with the lens, axis, F and 2F already marked.",
    stretch="Explain why the image of a very distant object forms at the focus.",
    misconceptions=["Drawing virtual rays as solid lines.", "Confusing f and 2f."],
)

L3 = dict(
    title="The lens formula",
    spec=SPEC[:1] + [s for s in [xspec(15)] if s],
    intentions=["Use 1/u + 1/v = 1/f for a converging lens", "Use the sign convention for virtual images", "Carry out the experiment to verify the lens formula"],
    prior="Lesson 2: ray diagrams. Adding fractions on a calculator.",
    room="Lab (darkened if possible)",
    starter=[("Object at 2F: describe the image.", "Real, inverted, same size, at 2F"), ("1/10 − 1/30 = ?", "2/30 = 1/15"),
             ("What does a magnifying glass do?", "Forms a virtual, upright, magnified image of an object inside F"), ("Can a real image go on a screen?", "Yes")],
    blocks=[
        dict(k="formula", t="The lens formula", m=6, f="1/u + 1/v = 1/f",
             where=[("u", "distance from object to optic centre", ""), ("v", "distance from image to optic centre", ""), ("f", "focal length", "")],
             pts=["Sign convention: u is always positive; v is positive for a real image, negative for a virtual image",
                  "f is positive for a converging lens and negative for a diverging lens"],
             plan="Introduce the lens formula and the sign convention."),
        dict(k="example", t="Real image", m=4, q="A converging lens has f = 10 cm. An object is 30 cm from the lens. Find the image distance.",
             steps=["1/v = 1/f − 1/u = 1/10 − 1/30 = 2/30", "v = 15 cm, positive, so the image is real (on the other side)"], ans="v = 15 cm, real",
             plan="Worked example: real image."),
        dict(k="example", t="Virtual image", m=4, q="The same lens (f = 10 cm) with the object 5 cm away. Find the image distance.",
             steps=["1/v = 1/10 − 1/5 = −1/10", "v = −10 cm. Negative, so the image is virtual (same side as the object)"], ans="v = −10 cm, virtual",
             plan="Worked example: virtual image and the negative sign."),
        labfrom(15, 26, plan="Experiment 15: students find u and v for a sharp image at several positions and calculate f each time; the values should agree."),
        dict(k="check", t="Practice", m=8, qs=[
            ("f = 15 cm, u = 20 cm. Find v.", "1/v = 1/15 − 1/20 = 1/60, v = 60 cm (real)"),
            ("f = 12 cm, u = 6 cm. Find v.", "1/v = 1/12 − 1/6 = −1/12, v = −12 cm (virtual)"),
            ("u = 30 cm, v = 20 cm. Find f.", "1/f = 1/30 + 1/20 = 5/60, f = 12 cm")],
             plan="Practice using the lens formula; compare class results for f.")],
    exit=[("Write the lens formula.", "1/u + 1/v = 1/f"), ("What does a negative v mean?", "The image is virtual"),
          ("u = 40 cm, v = 40 cm. Find f.", "1/f = 2/40, f = 20 cm")],
    homework="Write up Experiment 15 and calculate the average focal length.",
    resources=RES + ["Ray box or lamp with cross-threads, converging lens in holder, screen, metre stick", "FIOS Experiment lab: Experiment 15 (physics/#lab-15)"],
    support="Give a step-by-step calculator method for 1/v = 1/f − 1/u.",
    stretch="Explain how you could find an approximate focal length quickly using a distant object such as a window.",
    misconceptions=["Using the wrong sign for a virtual image.", "Mixing cm and m in one calculation."],
)

L4 = dict(
    title="Diverging lenses, the eye and models of light",
    spec=SPEC + ["Cross-cutting theme: Health"],
    intentions=["Describe the image formed by a diverging lens and use the formula with f negative", "Explain how the eye forms an image",
                "Explain how short and long sight are corrected", "Describe uses of lenses", "Explain what a model is, using the ray model of light"],
    prior="Lesson 3: the lens formula.",
    starter=[("Write the lens formula.", "1/u + 1/v = 1/f"), ("Is f positive or negative for a diverging lens?", "Negative"),
             ("f = 10 cm, u = 30 cm. Find v.", "15 cm"), ("What type of lens is a magnifying glass?", "Converging")],
    blocks=[
        dict(k="image", t="Image in a diverging lens", img="ch04_diverging.png", m=5, cap="Always virtual, upright and diminished. The nearer the object, the bigger the image.",
             plan="Ray diagram for a diverging lens."),
        dict(k="example", t="Diverging lens", m=5, q="A diverging lens has f = −10 cm. An object is 20 cm away. Find the image distance.",
             steps=["1/v = 1/f − 1/u = −1/10 − 1/20 = −3/20", "v = −6.7 cm. Negative, so the image is virtual"], ans="v = −6.7 cm, virtual",
             plan="Worked example with a diverging lens."),
        dict(k="table", t="The eye and correcting vision", m=10, w=[2.6, 4.75, 4.75], head=["", "Short-sighted", "Long-sighted"],
             rows=[["Problem", "Can see near objects clearly but not distant ones", "Can see distant objects clearly but not near ones"],
                   ["Image falls", "In front of the retina", "Behind the retina"], ["Correction", "Diverging lens (distance glasses)", "Converging lens (reading glasses)"]],
             note="The cornea and lens act together as a converging system to form a real image on the retina; the optic nerve carries signals to the brain.",
             plan="Explain how the eye forms an image on the retina, then short and long sight and their correction."),
        dict(k="concept", t="Other uses of lenses", m=4, pts=["Magnifying glass", "Camera: a convex lens forms a real, inverted image on the sensor",
                                                             "Microscope and astronomical telescope", "Spectacles and contact lenses"],
             plan="Uses of lenses in technology."),
        dict(k="concept", t="The ray model of light", kick="Models in physics", m=8, pts=[
            "A model is a simplified representation based on assumptions. It is used to explain and predict",
            "Assumptions of the ray model: light travels in straight lines and obeys the laws of reflection and refraction",
            "It explains mirrors, periscopes, apparent depth, optical fibres, lenses and cameras",
            "Limitations: shadows are not perfectly sharp, and near very small gaps (under about 0.01 mm) light does not travel in straight lines",
            "These effects need the wave model of light (Chapter 17)"],
             plan="Discuss the ray model as a scientific model: assumptions, uses and limitations."),
        dict(k="check", t="Exam practice", m=16, qs=[
            ("Describe the image in a diverging lens.", "Virtual, upright, diminished"),
            ("f = −20 cm, u = 30 cm. Find v.", "1/v = −1/20 − 1/30 = −5/60, v = −12 cm (virtual)"),
            ("Which lens corrects short sight?", "A diverging (concave) lens"),
            ("Give one limitation of the ray model of light.", "It cannot explain effects at very small gaps, or why shadows are not perfectly sharp"),
            ("What forms the image on the retina?", "The cornea and lens acting as a converging system")],
             plan="Exam-style questions; then start the FIOS Chapter 4 Examination Questions.")],
    exit=[("Long sight is corrected with which lens?", "A converging (convex) lens"),
          ("Can a diverging lens form a real image?", "No: it always forms a virtual image"),
          ("What is a model in physics?", "A simplified representation, based on assumptions, used to explain and predict")],
    homework="FIOS Chapter 4 Chapter Test.",
    resources=RES + ["Diverging lens, ray box", "FIOS Chapter 4 Examination Questions (PDF)", "FIOS Chapter 4 Chapter Test (PDF)"],
    support="Give the eye table partly completed.",
    stretch="Explain why a camera must move its lens to focus on near and far objects.",
    misconceptions=["Saying a diverging lens can give a real image.", "Swapping the corrections for short and long sight."],
)

CH = dict(n=4, title="Lenses", spec=SPEC + [s for s in [xspec(15)] if s] + ["Cross-cutting theme: Health"], lessons=[L1, L2, L3, L4])
