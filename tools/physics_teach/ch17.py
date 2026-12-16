"""Chapter 17: The Wave Nature of Light. Content follows the FIOS Chapter 17 revision notes and Experiment 17."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 17 Revision Notes (PDF)", "FIOS Chapter 17 Keywords and Definitions (PDF)"]
S4, S6, S7 = "Strand 2.4: Electromagnetic Energy", "Strand 2.6: Principle of superposition of waves", "Strand 2.7: Wave effects"
X17 = [s for s in [xspec(17)] if s]

def art():
    f, ax = blank(10, 5, (0, 10), (0, 5))
    ax.add_patch(Rectangle((2.9, 0.2), 0.15, 4.6, fc=INK, ec="none"))
    for y in (2.1, 2.9): ax.add_patch(Rectangle((2.9, y - 0.08), 0.15, 0.16, fc="white", ec="none"))
    ax.add_patch(Rectangle((9.0, 0.2), 0.12, 4.6, fc=MUTE, ec="none"))
    for y in (2.1, 2.9): ax.plot([0.4, 2.9], [y, y], color=RED, lw=2)
    ax.text(0.4, 3.25, "laser light", fontsize=13, color=RED)
    P = (9.0, 4.0)
    for y in (2.1, 2.9): ax.plot([3.05, P[0]], [y, P[1]], color=BLUE, lw=1.8)
    ax.plot([3.05, 9.0], [2.5, 2.5], color=MUTE, lw=1, ls="--"); ax.plot([3.05, P[0]], [2.5, P[1]], color=GOLD, lw=1.4, ls="--")
    ax.plot(*P, "o", color=GOLD, ms=9); ax.text(9.25, 4.0, "P (nth bright\nfringe)", va="center", fontsize=14)
    ax.text(9.25, 2.5, "centre", va="center", fontsize=14)
    ax.annotate("", xy=(8.7, 4.0), xytext=(8.7, 2.5), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.6)); ax.text(8.45, 3.2, "x", fontsize=15, color=GREEN, ha="right")
    ax.annotate("", xy=(9.0, 0.6), xytext=(3.05, 0.6), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4)); ax.text(6.0, 0.75, "D", fontsize=15, ha="center")
    ax.annotate("", xy=(2.6, 2.9), xytext=(2.6, 2.1), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4)); ax.text(2.35, 2.5, "d", fontsize=15, ha="right", va="center")
    ax.add_patch(Arc((3.05, 2.5), 2.4, 2.4, theta1=0, theta2=np.degrees(np.arctan(1.5 / 5.95)), color=GOLD, lw=2)); ax.text(4.45, 2.62, "θ", fontsize=15, color=GOLD)
    ax.text(3.0, 4.95, "double slit", ha="center", fontsize=14, va="top"); ax.text(9.06, 4.95, "screen", ha="center", fontsize=14, va="top")
    save(f, "ch17_young.png")
    f, ax = blank(11, 3.6, (0, 11), (0, 3.6))
    regs = [("Radio", "#7a8fb0"), ("Micro-\nwave", "#6d93c4"), ("Infra-\nred", "#b5542f"), ("Visible", None), ("UV", "#8a62b8"), ("X-ray", "#5f6f86"), ("Gamma", "#2d3a4f")]
    x0 = 0.3
    for i, (n, c) in enumerate(regs):
        if c is None:
            for j, cc in enumerate(["#d62728", "#ff7f0e", "#f2c200", "#2ca02c", "#1f77b4", "#4b0082", "#8b00ff"]): ax.add_patch(Rectangle((x0 + j * 1.4 / 7, 1.5), 1.4 / 7, 1.1, fc=cc, ec="none"))
        else: ax.add_patch(Rectangle((x0, 1.5), 1.4, 1.1, fc=c, ec="white", lw=2))
        ax.text(x0 + 0.7, 2.05, n, ha="center", va="center", fontsize=14, color="white" if c else INK, fontweight="bold") if c else ax.text(x0 + 0.7, 2.85, n, ha="center", fontsize=14, color=INK, fontweight="bold")
        x0 += 1.5
    ax.annotate("", xy=(10.6, 1.05), xytext=(0.3, 1.05), arrowprops=dict(arrowstyle="->", color=INK, lw=2)); ax.text(5.45, 0.55, "increasing frequency, decreasing wavelength", ha="center", fontsize=14)
    ax.text(5.45, 3.35, "all travel at 3 × 10⁸ m s⁻¹ in a vacuum", ha="center", fontsize=13, color=MUTE)
    save(f, "ch17_em.png")

L1 = dict(
    title="Light is a wave: Young's experiment",
    spec=[S6, S7],
    intentions=["Explain how Young's double-slit experiment shows light is a wave", "Explain coherent sources and path difference",
                "Describe the visible spectrum and monochromatic light", "HL: use nλ = d sin θ and tan θ = x ÷ D for double slits"],
    prior="Chapter 15: interference, diffraction, coherent sources.",
    starter=[("What is diffraction?", "Spreading of waves after a gap or round an obstacle"), ("When is diffraction greatest?", "When the gap is about the size of the wavelength"),
             ("What do we call sources with the same frequency and in phase?", "Coherent"), ("1 nm in metres?", "10⁻⁹ m")],
    blocks=[
        dict(k="concept", t="Young's experiment", m=6, pts=["Huygens proposed light is a wave; others thought it was a stream of particles",
                                                           "Young: light diffracted through two slits overlaps and forms bright and dark fringes",
                                                           "Interference is a wave property, so light is a wave", "The slits are coherent because the light comes from the same source"],
             note="Shine a laser through a double slit onto the far wall. Laser safety: never look into the beam or at reflections.", plan="Laser double-slit demonstration."),
        dict(k="image", t="Double slit geometry", img="ch17_young.png", m=6, cap="Bright fringe where the path difference is a whole number of wavelengths, nλ.",
             plan="Path difference and bright fringes."),
        dict(k="formula", t="HL: Young's slits", m=4, f="nλ = d sin θ    tan θ = x ÷ D",
             where=[("d", "slit separation (centre to centre)", "m"), ("D", "slits to screen", "m"), ("x", "centre to nth bright fringe", "m"), ("n", "order (whole number)", "")],
             plan="HL: the double-slit formulae."),
        dict(k="example", t="HL: wavelength from fringes", m=6, q="d = 0.25 mm, D = 2.0 m, first bright fringe 4.8 mm from the centre. Find λ.",
             steps=["tan θ = 4.8 × 10⁻³ ÷ 2.0 = 2.4 × 10⁻³, so sin θ ≈ 2.4 × 10⁻³ (θ is tiny)", "λ = d sin θ ÷ n = 2.5 × 10⁻⁴ × 2.4 × 10⁻³ ÷ 1"], ans="6.0 × 10⁻⁷ m (600 nm)",
             plan="Worked example."),
        dict(k="concept", t="Wavelength and colour", m=6, pts=["Visible light: about 3.8 × 10⁻⁷ m (violet) to 7 × 10⁻⁷ m (red)", "White light is a mixture; red has the longest wavelength, violet the shortest",
                                                              "Monochromatic light has a single wavelength; laser light is monochromatic, coherent and collimated",
                                                              "Soap bubbles and petrol films: colours from interference of light reflected at two surfaces"],
             plan="Visible spectrum, monochromatic light, thin-film colours."),
        dict(k="check", t="Practice", m=20, qs=[("What does the interference pattern prove about light?", "Light is a wave"),
                                                ("Why must the slits be coherent?", "So the phase difference is constant and a steady pattern forms"),
                                                ("HL: d = 0.50 mm, D = 1.5 m, x = 1.8 mm (n = 1). λ?", "sin θ ≈ 1.2 × 10⁻³; λ = 6.0 × 10⁻⁷ m"),
                                                ("Which colour has the longest wavelength?", "Red"), ("Why do soap bubbles show colours?", "Interference of light reflected from the two surfaces of the film")],
             plan="Practice questions.")],
    exit=[("What did Young's experiment show?", "Light undergoes interference, so it is a wave"), ("Give two properties of laser light.", "Monochromatic and coherent (and collimated)"),
          ("Path difference for a bright fringe?", "A whole number of wavelengths, nλ")],
    homework="Young's slits questions on the FIOS Chapter 17 Student Worksheet.",
    resources=RES + ["Class 2 laser, double slit, screen", "FIOS Chapter 17 Student Worksheet (PDF)"],
    support="Give a labelled double-slit diagram.",
    stretch="Explain why the fringes get further apart if the slits are moved closer together.",
    misconceptions=["Using mm for d without converting to metres."],
    safety="Laser: class 2 or less. Never look into the beam or at reflections from shiny surfaces.",
)

L2 = dict(
    title="The diffraction grating (HL formula)",
    spec=[S6, S7],
    intentions=["Describe a diffraction grating and the zero, first and second order images", "Calculate the grating constant d from lines per mm",
                "HL: use nλ = d sin θ", "HL: find the maximum number of images"],
    prior="Lesson 1.",
    starter=[("1 ÷ 500 =", "0.002"), ("0.002 mm in metres?", "2 × 10⁻⁶ m"), ("sin⁻¹(0.5)?", "30°"), ("Visible wavelength range?", "About 380 nm to 700 nm")],
    blocks=[
        dict(k="concept", t="The diffraction grating", m=6, pts=["Hundreds of slits per millimetre give a much clearer pattern than two slits",
                                                                "Straight through: the zero order image (n = 0)", "Either side, at equal distances: first order (n = 1), second order (n = 2) and so on"],
             note="Shine the laser through a grating onto the wall; compare with the double slit.", plan="Laser through a grating; orders of images."),
        dict(k="define", t="Grating constant", m=4, items=[("Grating constant d", "The distance between adjacent slits"), ("Calculation", "d (mm) = 1 ÷ lines per mm; then convert to metres"),
                                                           ("Example", "500 lines per mm → d = 2.0 × 10⁻³ mm = 2.0 × 10⁻⁶ m")],
             plan="Grating constant."),
        dict(k="example", t="HL: angles of the images", m=6, q="Light of 600 nm falls on a grating with 500 lines per mm. Find the angles of the first and second order images.",
             steps=["d = 2.0 × 10⁻⁶ m", "sin θ₁ = 6.0 × 10⁻⁷ ÷ 2.0 × 10⁻⁶ = 0.30 → θ₁ = 17.5°", "sin θ₂ = 0.60 → θ₂ = 36.9°"], ans="17.5° and 36.9°",
             plan="Worked example."),
        dict(k="example", t="HL: number of images", m=6, q="For the same grating and light, how many images are formed in total?",
             steps=["sin θ ≤ 1, so n ≤ d ÷ λ = 2.0 × 10⁻⁶ ÷ 6.0 × 10⁻⁷ = 3.33", "Take the whole number below: n(max) = 3 on each side", "Total = 2 × 3 + 1 (zero order)"],
             ans="7 images", plan="Worked example: maximum number of images."),
        dict(k="check", t="Practice", m=26, qs=[("A grating has 300 lines per mm. d?", "3.33 × 10⁻⁶ m"),
                                                ("HL: with that grating, the first order for 589 nm light?", "sin θ = 0.177 → θ = 10.2°"),
                                                ("HL: highest order visible for 589 nm with that grating?", "d ÷ λ = 5.66, so n = 5"),
                                                ("HL: first order at 20.0° with d = 1.67 × 10⁻⁶ m. λ?", "λ = 1.67 × 10⁻⁶ × sin 20° = 5.7 × 10⁻⁷ m"),
                                                ("Is the zero order image counted as a first order image?", "No")],
             plan="Practice questions.")],
    exit=[("d for 400 lines per mm?", "2.5 × 10⁻⁶ m"), ("HL: write the grating formula.", "nλ = d sin θ"), ("Why is the largest sin θ equal to 1?", "θ cannot exceed 90°")],
    homework="Grating questions in the FIOS Chapter 17 Worked Examples.",
    resources=RES + ["Class 2 laser, diffraction grating, screen", "FIOS Chapter 17 Worked Examples (PDF)"],
    support="Give a step card: lines per mm → d in mm → d in m.",
    stretch="Explain why a grating with more lines per mm gives fewer images.",
    misconceptions=["Using lines per mm as d.", "Rounding d ÷ λ up instead of down."],
    safety="Laser: class 2 or less. Never look into the beam or at reflections.",
)

L3 = dict(
    title="Experiment 17: wavelength with a diffraction grating",
    spec=[S7] + X17,
    intentions=["Measure the wavelength of monochromatic light with a diffraction grating", "Find θ from measured distances", "Average results from several orders"],
    prior="Lessons 1 and 2.",
    starter=[("d for 300 lines per mm?", "3.33 × 10⁻⁶ m"), ("tan θ = 0.20. θ?", "11.3°"), ("nλ = d sin θ: make λ the subject.", "λ = d sin θ ÷ n"), ("Laser class for school use?", "Class 2 or less")],
    blocks=[
        labfrom(17, 42, plan="Experiment 17: groups measure the distances to the first and second order images either side and calculate λ."),
        dict(k="check", t="Exam practice", m=6, qs=[("Why measure to the images on both sides?", "To reduce error: take the average or half the distance between them"),
                                                    ("Why use a large distance from grating to screen?", "Larger distances give a smaller percentage error"),
                                                    ("Name a safety precaution.", "Never look into the laser beam")],
             plan="Exam-style questions.")],
    exit=[("How is θ found from the screen?", "tan θ = distance on screen ÷ distance to grating"), ("Why repeat for n = 2?", "To get a second value and average"),
          ("How can you check your answer?", "Compare it with the wavelength printed on the laser's label")],
    homework="Write up Experiment 17.",
    resources=RES + ["Class 2 laser, diffraction grating of known lines per mm, screen, metre stick", "FIOS Experiment lab: Experiment 17 (physics/#lab-17)"],
    support="Give a results table with columns for x, D, tan θ, θ, sin θ, λ.",
    stretch="Estimate the percentage uncertainty in λ from a 1 mm error in x.",
    misconceptions=["Using the distance between left and right images as x without halving."],
)

L4 = dict(
    title="Polarisation, dispersion and the electromagnetic spectrum",
    spec=[S4, S7],
    intentions=["Explain polarisation and how it shows light is transverse", "Compare dispersion by a prism and by a grating",
                "List the electromagnetic spectrum in order and give uses", "Use c = fλ", "Define solar irradiance and describe UVA, UVB and UVC"],
    prior="Lessons 1–3; Chapter 15 polarisation.",
    starter=[("c = ?", "3 × 10⁸ m s⁻¹"), ("Can sound be polarised?", "No: it is longitudinal"), ("Colour with shortest wavelength?", "Violet"), ("What is dispersion?", "Separating white light into colours")],
    blocks=[
        dict(k="concept", t="Polarisation of light", m=6, pts=["Polarised light vibrates in one plane only. Only transverse waves can be polarised, so light is transverse",
                                                              "Two polarising filters: light gets through when their axes are parallel; almost none when one is rotated 90°",
                                                              "Light reflected from water or glass is partly polarised; polaroid sunglasses cut the glare"],
             note="Pass out polaroid filters; look at reflections through them and rotate.", plan="Polarisation with polaroid filters."),
        dict(k="table", t="Dispersion: prism and grating", m=6, w=[3.0, 4.55, 4.55], head=["", "Prism", "Diffraction grating"],
             rows=[["Cause", "Refractive index differs with wavelength", "Different wavelengths diffract by different angles"],
                   ["Most deviated", "Violet", "Red"], ["Least deviated", "Red", "Violet"]],
             note="Rainbows: refraction and internal reflection in raindrops disperse sunlight.", plan="Dispersion by prism and grating."),
        dict(k="image", t="The electromagnetic spectrum", img="ch17_em.png", m=6, cap="Radio, microwave, infra-red, visible, UV, X-ray, gamma: increasing frequency.",
             plan="Order of the EM spectrum."),
        dict(k="table", t="Uses of electromagnetic waves", m=6, w=[2.6, 9.5], head=["Region", "Uses"],
             rows=[["Radio", "Radio and television broadcasting"], ["Microwaves", "Cooking, Wi-Fi, radar, satellite communication"], ["Infra-red", "Night vision, thermal imaging"],
                   ["Ultraviolet", "Detecting forged notes, killing microbes, vitamin D"], ["X-rays", "Medical imaging, CT scans, airport security"], ["Gamma", "Killing bacteria, treating some cancers"]],
             plan="Uses of each region."),
        dict(k="concept", t="Solar irradiance and UV", m=4, pts=["Solar irradiance: the Sun's energy per second falling on 1 m² perpendicular to the rays (W m⁻²)",
                                                                "UVC: most energetic and most dangerous, but none reaches the surface", "UVB: mostly absorbed by ozone; what gets through damages DNA in skin",
                                                                "UVA: less dangerous but still damages skin"],
             plan="Solar irradiance; UVA, UVB, UVC."),
        dict(k="check", t="Exam practice", m=20, qs=[("Why does polarisation show light is transverse?", "Only transverse waves can be polarised"),
                                                     ("Which colour does a prism deviate most?", "Violet"), ("Frequency of 500 nm green light?", "6.0 × 10¹⁴ Hz"),
                                                     ("Which EM waves are used for thermal imaging?", "Infra-red"), ("Which UV does not reach the Earth's surface?", "UVC")],
             plan="Exam-style questions; then FIOS Chapter 17 Chapter Test.")],
    exit=[("EM spectrum, lowest to highest frequency?", "Radio, microwave, infra-red, visible, UV, X-ray, gamma"), ("Grating: most deviated colour?", "Red"),
          ("Unit of solar irradiance?", "W m⁻²")],
    homework="FIOS Chapter 17 Chapter Test.",
    resources=RES + ["Polaroid filters, prism, ray box", "FIOS Chapter 17 Chapter Test (PDF)"],
    support="Give a mnemonic card for the EM spectrum order.",
    stretch="Explain why the prism and grating give colours in opposite orders.",
    misconceptions=["Mixing up prism and grating order.", "Saying UVC reaches the surface."],
)

CH = dict(n=17, title="The Wave Nature of Light", spec=[S4, S6, S7] + X17, lessons=[L1, L2, L3, L4])
