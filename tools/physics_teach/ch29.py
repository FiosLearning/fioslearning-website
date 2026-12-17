"""Chapter 29: The Atom, the Nucleus and Radioactivity. Content follows the FIOS Chapter 29 revision notes."""
import numpy as np
from art import *

RES = ["FIOS Chapter 29 Revision Notes (PDF)", "FIOS Chapter 29 Keywords and Definitions (PDF)"]
S3, S4 = "Strand 4.3: Early models of the atom", "Strand 4.4: Radioactivity"

def art():
    f, ax = blank(9, 4.6, (0, 10), (0, 5))
    ax.add_patch(Circle((6.0, 2.5), 0.18, fc=RED, ec="none")); ax.text(6.0, 2.05, "nucleus", ha="center", fontsize=12, color=RED, va="top")
    ax.plot([6.0, 6.0], [0.2, 4.8], color=GOLD, lw=10, alpha=.35); ax.text(6.0, 4.9, "gold foil", ha="center", fontsize=12, color=MUTE)
    for y in (0.6, 1.0, 4.0, 4.4): ax.annotate("", xy=(9.6, y), xytext=(0.5, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=14))
    for y0, sgn in ((1.6, -1), (3.4, 1)):
        xs = np.linspace(0.5, 9.4, 200); ys = y0 + sgn * 0.9 / (1 + np.exp(-(xs - 6.0) * 2.2))
        ax.plot(xs, ys, color=BLUE, lw=1.6); ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-8], ys[-8]), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=14))
    ax.plot([0.5, 5.75], [2.5, 2.5], color=GREEN, lw=2); ax.annotate("", xy=(0.6, 2.62), xytext=(5.7, 2.62), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2, mutation_scale=16))
    ax.text(2.8, 2.85, "head-on: bounces back", ha="center", fontsize=12, color=GREEN)
    ax.text(0.5, 4.6, "α particles", fontsize=13, color=BLUE)
    save(f, "ch29_rutherford.png")
    f, ax = blank(10, 3.8, (0, 10), (0, 3.8))
    for x, lab, c in ((3.4, "paper", "#e6dcc4"), (5.9, "few mm\naluminium", "#c9ced6"), (8.4, "thick lead\nor concrete", "#6b7380")):
        ax.add_patch(Rectangle((x - 0.18, 0.5), 0.36 if x < 8 else 0.7, 2.8, fc=c, ec=INK, lw=1)); ax.text(x + (0 if x < 8 else 0.17), 0.15, lab, ha="center", va="top", fontsize=12)
    for y, n, stop, c in ((2.8, "α", 3.2, RED), (1.9, "β", 5.7, BLUE), (1.0, "γ", 8.2, GREEN)):
        ax.annotate("", xy=(stop, y), xytext=(0.9, y), arrowprops=dict(arrowstyle="-|>", color=c, lw=2.5, mutation_scale=18)); ax.text(0.5, y, n, fontsize=20, color=c, va="center", fontweight="bold")
    ax.set_ylim(-0.6, 3.8)
    save(f, "ch29_penetration.png")
    f, ax = graph("time (half-lives)", "activity (Bq)", 8.5, 4.6)
    t = np.linspace(0, 5, 300); ax.plot(t, 640 * 0.5 ** t, color=BLUE, lw=3)
    for n in range(1, 5):
        ax.plot([n, n], [0, 640 / 2 ** n], color=MUTE, ls="--", lw=1); ax.plot([0, n], [640 / 2 ** n] * 2, color=MUTE, ls="--", lw=1)
    ax.set_xticks(range(6)); ax.set_yticks([640, 320, 160, 80]); ax.set_xlim(0, 5.2); ax.set_ylim(0, 680)
    save(f, "ch29_halflife.png")

L1 = dict(
    title="Models of the atom: Thomson and Rutherford",
    spec=[S3, "Unifying strand: Scientific knowledge"],
    intentions=["Describe Thomson's plum pudding model", "Describe Rutherford's gold foil experiment and explain its results", "Compare the size of the nucleus and the atom"],
    prior="Chapter 28 (the electron; J.J. Thomson).",
    starter=[("Who discovered the electron?", "J.J. Thomson"), ("Charge on an electron?", "Negative"), ("Like charges ___ .", "Repel"), ("How many known elements are there?", "118")],
    blocks=[
        dict(k="concept", t="Atoms and the plum pudding model", m=5, pts=["118 known kinds of atom (94 occur naturally)", "An element is made of atoms of the same kind",
                                                                         "Thomson (1897): a sphere of positive charge with electrons spread through it"],
             plan="Atoms; Thomson's model."),
        dict(k="image", t="Rutherford's experiment (1911)", img="ch29_rutherford.png", m=6, cap="α particles fired at thin gold foil; flashes on a fluorescent screen show where they go.",
             plan="Rutherford's gold foil experiment."),
        dict(k="table", t="Observations and explanations", m=8, w=[5.5, 6.6], head=["Observation", "Explanation"],
             rows=[["Most α particles pass straight through", "Most of the atom is empty space; the nucleus is tiny"], ["Some are deflected through small angles", "They pass near the positive nucleus"],
                   ["A very few are deflected by more than 90°", "They hit the nucleus almost head on: all the positive charge is concentrated there"]],
             note="Nucleus radius about 10⁻¹⁵ m; atom about 10⁻¹⁰ m. Analogy: a marble in a stadium.", plan="Interpreting Rutherford's results."),
        dict(k="check", t="Practice", m=29, qs=[("Why did most α particles go straight through?", "Most of the atom is empty space"),
                                                ("What does back-scattering show?", "The positive charge and most of the mass are concentrated in a tiny nucleus"),
                                                ("How many times bigger is an atom than its nucleus?", "About 10⁵ times"),
                                                ("Why was the gold foil very thin?", "So the α particles pass through only a few atoms"),
                                                ("Describe the plum pudding model.", "Electrons spread through a sphere of positive charge")],
             plan="Practice questions.")],
    exit=[("What was fired at the gold foil?", "Alpha particles"), ("Conclusion of Rutherford's experiment?", "A tiny, dense, positive nucleus with electrons orbiting"),
          ("Size of the nucleus?", "About 10⁻¹⁵ m")],
    homework="Atomic model questions on the FIOS Chapter 29 Student Worksheet.",
    resources=RES + ["Rutherford scattering simulation or video", "FIOS Chapter 29 Student Worksheet (PDF)"],
    support="Give the observation table with explanations to match.",
    stretch="Explain why Thomson's model predicted no large deflections.",
    misconceptions=["Thinking the nucleus fills most of the atom."],
)

L2 = dict(
    title="Spectra and the Bohr model",
    spec=[S3, "Strand 4.2: Photoelectric emission and X-Ray production"],
    intentions=["Compare continuous and line spectra", "Describe the Bohr model of the atom", "HL: use E₂ − E₁ = hf", "Describe uses of spectroscopy"],
    prior="Lesson 1; Chapter 17 (diffraction grating); Chapter 28 (E = hf).",
    starter=[("E = hf: what is h?", "Planck's constant"), ("1 eV in J?", "1.6 × 10⁻¹⁹ J"), ("c = fλ: f = 5 × 10¹⁴ Hz. λ?", "6 × 10⁻⁷ m"), ("What splits light into colours?", "A prism or diffraction grating")],
    blocks=[
        dict(k="table", t="Emission spectra", m=6, w=[2.6, 4.75, 4.75], head=["", "Continuous", "Line"],
             rows=[["Source", "Hot solid or liquid (filament lamp)", "Gas atoms given energy (discharge tube)"], ["Appearance", "Unbroken red to violet", "Bright lines on a dark background"],
                   ["Depends on material?", "No", "Yes: characteristic of the element"]],
             note="Look at discharge tubes and a filament lamp through hand spectroscopes or diffraction gratings.", plan="Viewing spectra with spectroscopes."),
        dict(k="concept", t="The Bohr model (1913)", m=7, pts=["Rutherford could not explain why electrons do not spiral into the nucleus, or line spectra",
                                                              "Electrons move only in certain orbits with definite energy levels, without radiating",
                                                              "An electron absorbs energy and jumps to a higher level, then falls back, emitting a photon",
                                                              "Photon energy = difference between the levels; definite levels give definite lines"],
             plan="The Bohr model."),
        dict(k="example", t="HL: a hydrogen line", m=6, q="An electron falls from −1.51 eV (n = 3) to −3.40 eV (n = 2). Find the frequency and wavelength of the photon.",
             steps=["ΔE = 1.89 eV = 3.02 × 10⁻¹⁹ J", "f = ΔE ÷ h = 3.02 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴ = 4.56 × 10¹⁴ Hz", "λ = c ÷ f"], ans="6.6 × 10⁻⁷ m (red light)", plan="Worked example."),
        dict(k="concept", t="Spectroscopy", m=4, pts=["Elements are identified by their line spectra", "Astronomers find the composition, temperature, motion and distance of stars and galaxies (red shift)"],
             plan="Uses of spectroscopy."),
        dict(k="check", t="Practice", m=25, qs=[("Why does each element have its own line spectrum?", "Its energy levels are different, so photon energies are different"),
                                                ("What type of spectrum does a filament lamp give?", "Continuous"), ("HL: a 2.0 eV drop. Photon frequency?", "3.2 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴ = 4.8 × 10¹⁴ Hz"),
                                                ("What is an excited state?", "An electron in a higher energy level than normal"), ("What did Bohr's model fail to explain?", "The spectra of atoms other than hydrogen")],
             plan="Practice questions.")],
    exit=[("HL: equation for the emitted photon?", "E₂ − E₁ = hf"), ("Line spectrum: what does it identify?", "The element"), ("Which spectrum has bright lines on a dark background?", "Line spectrum")],
    homework="Spectra and Bohr questions in the FIOS Chapter 29 Worked Examples.",
    resources=RES + ["Discharge tubes (hydrogen, sodium), filament lamp, hand spectroscopes or gratings", "FIOS Chapter 29 Worked Examples (PDF)"],
    support="Give an energy-level ladder to draw jumps on.",
    stretch="Explain why larger energy drops give bluer light.",
    misconceptions=["Thinking electrons radiate continuously in an orbit."],
    safety="Discharge tubes use high voltage: teacher demonstration only.",
)

L3 = dict(
    title="The nucleus and radioactivity",
    spec=[S4],
    intentions=["Use nuclear notation, Z and A, and define isotopes", "Describe radioactivity and its discovery", "Compare α, β and γ radiation"],
    prior="Lessons 1 and 2.",
    starter=[("Particles in the nucleus?", "Protons and neutrons"), ("Charge on a proton?", "+1"), ("What is ionisation?", "Removing or adding electrons to an atom"),
             ("Most penetrating EM radiation?", "Gamma")],
    blocks=[
        dict(k="define", t="Nuclear notation", m=6, items=[("Atomic number Z", "Number of protons"), ("Mass number A", "Protons + neutrons (nucleons)"), ("Neutrons", "A − Z"),
                                                           ("Isotopes", "Same Z, different numbers of neutrons. ²³⁵₉₂U has 143 neutrons")],
             plan="Z, A and isotopes."),
        dict(k="concept", t="Radioactivity", m=5, pts=["Unstable nuclei have excess energy and become stable by radioactive decay (Becquerel, 1896)", "Three types: alpha (α), beta (β), gamma (γ)",
                                                      "In a field: α deflects like a positive particle, β like a negative one, γ is undeflected"],
             plan="Radioactivity and its discovery."),
        dict(k="table", t="Alpha, beta and gamma", m=8, w=[2.6, 3.15, 3.15, 3.2], head=["", "α", "β", "γ"],
             rows=[["Nature", "Helium nucleus", "Electron", "EM radiation"], ["Ionising", "Greatest", "Less than α", "Least"], ["Stopped by", "Paper", "A few mm of aluminium", "Thick lead or concrete"],
                   ["Charge", "+2", "−1", "0"]],
             plan="Properties of α, β and γ."),
        dict(k="image", t="Penetrating power", img="ch29_penetration.png", m=4, cap="Most ionising is least penetrating: α > β > γ for ionising; γ > β > α for penetrating.", plan="Penetration diagram."),
        dict(k="check", t="Practice", m=25, qs=[("Protons and neutrons in ²³⁸₉₂U?", "92 protons, 146 neutrons"), ("What are isotopes?", "Atoms with the same Z but different numbers of neutrons"),
                                                ("Which radiation is stopped by paper?", "Alpha"), ("Which is the most ionising?", "Alpha"), ("Why is γ not deflected by a magnetic field?", "It has no charge")],
             plan="Practice questions.")],
    exit=[("Define mass number.", "Number of protons plus neutrons"), ("Most penetrating radiation?", "Gamma"), ("What is an α particle?", "A helium nucleus")],
    homework="Radiation questions on the FIOS Chapter 29 Student Worksheet.",
    resources=RES + ["Video of absorption tests (school sources only under your school's rules)"],
    support="Give the α/β/γ table with gaps.",
    stretch="Explain why the most ionising radiation is the least penetrating.",
    misconceptions=["Mixing up A and Z.", "Saying gamma is the most ionising."],
)

L4 = dict(
    title="Decay equations and detecting radiation",
    spec=[S4],
    intentions=["Write equations for α, β and γ decay", "Balance mass and atomic numbers", "Describe the Geiger–Müller tube and solid-state detector", "Describe artificial radioactivity"],
    prior="Lesson 3.",
    starter=[("α particle symbol?", "⁴₂He"), ("β particle symbol?", "⁰₋₁e"), ("Neutrons in ²²⁶₈₈Ra?", "138"), ("What is a depletion layer?", "A region with no free charge carriers")],
    blocks=[
        dict(k="table", t="Decay rules", m=6, w=[2.2, 5.0, 4.9], head=["Decay", "Change", "Example"],
             rows=[["α", "A − 4, Z − 2", "²²⁶₈₈Ra → ²²²₈₆Rn + ⁴₂He"], ["β", "A same, Z + 1 (a neutron becomes a proton and an electron)", "²²⁸₈₈Ra → ²²⁸₈₉Ac + ⁰₋₁e"],
                   ["γ", "No change in A or Z; the nucleus loses energy", "Usually follows α or β"]],
             note="The sums of mass numbers and of atomic numbers are the same on both sides.", plan="Decay equations."),
        dict(k="example", t="Completing a decay equation", m=5, q="²¹⁰₈₄Po emits an α particle. Find the mass number and atomic number of the daughter nucleus.",
             steps=["A: 210 − 4 = 206", "Z: 84 − 2 = 82"], ans="²⁰⁶₈₂ (Z = 82 is lead, Pb)", plan="Worked example."),
        dict(k="concept", t="Detecting radiation", m=7, pts=["Geiger–Müller tube: radiation enters a thin mica window and ionises argon; electrons accelerate to the wire anode, cause more ionisation, and a pulse is counted",
                                                            "Solid-state detector: radiation makes electron–hole pairs in the depletion layer of a reverse-biased p-n junction; the pulse is amplified and counted",
                                                            "Artificial radioactivity: stable isotopes bombarded with neutrons in a reactor"],
             plan="GM tube and solid-state detector."),
        dict(k="check", t="Practice", m=30, qs=[("²³⁸₉₂U emits an α particle. Daughter?", "²³⁴₉₀Th (thorium)"), ("¹⁴₆C emits a β particle. Daughter?", "¹⁴₇N"),
                                                ("In β decay, what happens inside the nucleus?", "A neutron becomes a proton and an electron"),
                                                ("What gas is in a GM tube?", "Argon at low pressure"), ("Why is the GM window made of thin mica?", "So α and β particles can get in")],
             plan="Practice questions.")],
    exit=[("α decay changes A and Z how?", "A − 4, Z − 2"), ("β decay?", "A same, Z + 1"), ("Name a radiation detector.", "Geiger–Müller tube")],
    homework="Decay equation questions on the FIOS Chapter 29 Student Worksheet.",
    resources=RES + ["Periodic table", "GM tube and counter (to show)"],
    support="Give a decay template with boxes for A and Z.",
    stretch="A nucleus emits an α then two β particles. Show that the result is an isotope of the original element.",
    misconceptions=["Changing A in beta decay."],
)

L5 = dict(
    title="Half-life and radiation safety",
    spec=[S4, "Unifying strand: Science in society"],
    intentions=["Define activity and the becquerel; explain that decay is random", "Define half-life and use it in calculations", "HL: use A = λN and T½ = ln 2 ÷ λ",
                "Describe the hazards of radiation, precautions, and sources of background radiation"],
    prior="Lessons 3 and 4.",
    starter=[("½ × ½ × ½ = ?", "⅛"), ("ln 2 ≈ ?", "0.693"), ("6 hours in seconds?", "21 600 s"), ("Most ionising radiation?", "Alpha")],
    blocks=[
        dict(k="define", t="Activity and half-life", m=5, items=[("Activity A", "Number of nuclei decaying per second; unit the becquerel (Bq)"), ("Random", "You cannot predict which nucleus will decay next, or when"),
                                                                 ("Half-life T½", "The time for half the undecayed nuclei to decay (and the activity to halve)")],
             plan="Activity, randomness and half-life."),
        dict(k="image", t="Half-life", img="ch29_halflife.png", m=4, cap="After n half-lives, 1/2ⁿ remains.", plan="Decay curve."),
        dict(k="formula", t="HL: law of radioactive decay", m=5, f="A = λN    T½ = ln 2 ÷ λ", where=[("λ", "decay constant", "s⁻¹"), ("N", "undecayed nuclei", ""), ("A", "activity", "Bq")],
             pts=["Example: T½ = 6.0 h = 21 600 s, so λ = 3.2 × 10⁻⁵ s⁻¹; N = 5.0 × 10¹²: A = 1.6 × 10⁸ Bq"], plan="A = λN and T½ = ln 2 ÷ λ."),
        dict(k="concept", t="Safety and background radiation", m=6, pts=["Damage depends on the type of radiation, activity, exposure time and tissue: burns, cataracts, cancers, genetic defects",
                                                                        "Precautions: minimise time, keep your distance, shield, use tongs, never ingest, store in lead",
                                                                        "Background in Ireland: mostly radon (59.2%); medical 10.4%, cosmic 8.9%, thoron 8.4%, food 7.1%"],
             plan="Hazards, precautions and background radiation."),
        dict(k="check", t="Exam practice", m=28, qs=[("640 Bq, T½ = 2.0 h. Activity after 10 h?", "20 Bq"), ("Fraction left after 4 half-lives?", "1/16"),
                                                     ("HL: T½ = 8.0 days. λ?", "0.693 ÷ (8 × 86 400) = 1.0 × 10⁻⁶ s⁻¹"), ("HL: λ = 2.0 × 10⁻⁴ s⁻¹. T½?", "3.5 × 10³ s"),
                                                     ("Largest source of background radiation in Ireland?", "Radon")],
             plan="Exam-style questions; then FIOS Chapter 29 Chapter Test.")],
    exit=[("Unit of activity?", "Becquerel (Bq)"), ("Define half-life.", "The time for half the nuclei to decay"), ("Name two safety precautions.", "For example: shielding, distance, tongs, minimise time")],
    homework="FIOS Chapter 29 Chapter Test.",
    resources=RES + ["Dice or coins for a decay simulation", "FIOS Chapter 29 Chapter Test (PDF)"],
    support="Give a halving table: time, half-lives, activity.",
    stretch="Use A = λN to explain why a sample's activity halves when the number of undecayed nuclei halves.",
    misconceptions=["'Half the activity after half the time'.", "Using log₁₀ instead of ln."],
)

CH = dict(n=29, title="The Atom, the Nucleus and Radioactivity", spec=[S3, S4], lessons=[L1, L2, L3, L4, L5])
