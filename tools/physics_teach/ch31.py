"""Chapter 31: Particle Physics. Content follows the FIOS Chapter 31 revision notes.
No 2025 sub-strand heading matches particle physics directly (flagged in PROGRESS.md)."""
from art import *

RES = ["FIOS Chapter 31 Revision Notes (PDF)", "FIOS Chapter 31 Keywords and Definitions (PDF)"]
FLAG = "No 2025 sub-strand heading matches particle physics directly: check against your scheme"
S5 = "Strand 4.5: Mass energy equivalence"

def art():
    f, axs = plt.subplots(1, 2, figsize=(12, 4.2), dpi=150); f.patch.set_alpha(0)
    for ax in axs: ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.set_aspect("equal"); ax.axis("off")
    ax = axs[0]; ax.set_title("Pair production", fontsize=15, color=INK, fontweight="bold")
    xs = np.linspace(0.5, 4.6, 200); ax.plot(xs, 2.5 + 0.18 * np.sin((xs - 0.5) * 6), color=GOLD, lw=2.5); ax.text(2.3, 3.0, "γ photon", ha="center", fontsize=13, color=GOLD)
    ax.add_patch(Circle((5.0, 2.5), 0.32, fc=MUTE, ec=INK)); ax.text(5.0, 1.95, "nucleus", ha="center", va="top", fontsize=12, color=MUTE)
    ax.annotate("", xy=(8.8, 4.3), xytext=(5.4, 2.7), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.2, mutation_scale=16)); ax.text(9.0, 4.4, "e⁻", fontsize=16, color=BLUE)
    ax.annotate("", xy=(8.8, 0.7), xytext=(5.4, 2.3), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.2, mutation_scale=16)); ax.text(9.0, 0.4, "e⁺", fontsize=16, color=RED)
    ax = axs[1]; ax.set_title("Pair annihilation", fontsize=15, color=INK, fontweight="bold")
    ax.add_patch(Circle((3.6, 2.5), 0.3, fc=BLUE, ec="none")); ax.text(3.6, 2.5, "e⁻", ha="center", va="center", fontsize=12, color="white")
    ax.add_patch(Circle((6.4, 2.5), 0.3, fc=RED, ec="none")); ax.text(6.4, 2.5, "e⁺", ha="center", va="center", fontsize=12, color="white")
    for x0, x1 in ((4.6, 0.6), (5.4, 9.4)):
        xs = np.linspace(x0, x1, 200); ax.plot(xs, 4.2 + 0.15 * np.sin(xs * 6), color=GOLD, lw=2.5)
        ax.annotate("", xy=(x1, 4.2 + 0.15 * np.sin(x1 * 6)), xytext=(x1 + (0.3 if x1 < 5 else -0.3), 4.2 + 0.15 * np.sin((x1 + (0.3 if x1 < 5 else -0.3)) * 6)), arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2, mutation_scale=16))
    ax.text(5.0, 3.3, "two γ photons, opposite directions", ha="center", fontsize=12, color=GOLD)
    ax.text(5.0, 1.4, "slow e⁻ meets e⁺: both disappear", ha="center", fontsize=12, color=INK)
    save(f, "ch31_pairs.png")

import numpy as np

L1 = dict(
    title="Conservation laws, the neutrino and Cockcroft–Walton",
    spec=[FLAG, S5],
    intentions=["State the quantities conserved in nuclear reactions", "Explain why the neutrino was proposed", "Describe Cockcroft and Walton's experiment and calculate the energy released"],
    prior="Chapter 29 (β decay); Chapter 30 (E = mc², u to kg).",
    starter=[("β decay: a neutron becomes?", "A proton and an electron"), ("1 u in kg?", "1.66 × 10⁻²⁷ kg"), ("E = mc²: c² = ?", "9.0 × 10¹⁶ m² s⁻²"), ("Momentum = ?", "mv")],
    blocks=[
        dict(k="concept", t="Conservation in nuclear reactions", m=5, pts=["In all nuclear reactions mass-energy, momentum and electric charge are conserved",
                                                                          "The energy released in a radioactive decay is the disintegration energy Q"],
             plan="Conservation laws."),
        dict(k="concept", t="The neutrino", m=6, pts=["β particles did not always carry the expected energy", "Pauli (1931): a third particle carries away the missing energy and momentum",
                                                     "¹₀n → ¹₁p + ⁰₋₁e + electron anti-neutrino", "Uncharged, very tiny mass, hardly interacts: detected in 1956 (Cowan and Reines)"],
             plan="The neutrino."),
        dict(k="concept", t="Cockcroft and Walton (1932)", m=6, pts=["Protons accelerated in a linear accelerator (high DC voltage) bombard lithium", "⁷₃Li + ¹₁H → ⁴₂He + ⁴₂He + energy",
                                                                     "The two α particles move off in opposite directions with equal speed (momentum)", "First nuclear transformation by accelerated particles; Nobel Prize 1951"],
             plan="Cockcroft and Walton's experiment."),
        dict(k="example", t="Energy released", m=6, q="Li-7 7.016003 u + H-1 1.007825 u → two He-4 (8.005206 u). Find the energy released.",
             steps=["Δm = 8.023828 − 8.005206 = 0.018622 u = 3.09 × 10⁻²⁹ kg", "E = 3.09 × 10⁻²⁹ × 9.0 × 10¹⁶"], ans="2.78 × 10⁻¹² J (17.4 MeV)", plan="Worked example."),
        dict(k="check", t="Practice", m=25, qs=[("Name three quantities conserved in nuclear reactions.", "Mass-energy, momentum, charge"),
                                                ("Why did Pauli propose the neutrino?", "To account for missing energy and momentum in β decay"),
                                                ("Why do the two α particles move off in opposite directions?", "Conservation of momentum"),
                                                ("What did Cockcroft and Walton verify?", "E = mc²"), ("Why is the neutrino hard to detect?", "It is uncharged and interacts very weakly with matter")],
             plan="Practice questions.")],
    exit=[("Who proposed the neutrino?", "Pauli"), ("What did Cockcroft and Walton bombard?", "Lithium, with protons"), ("Energy released in their reaction?", "About 17.4 MeV")],
    homework="Particle questions on the FIOS Chapter 31 Student Worksheet.",
    resources=RES + ["FIOS Chapter 31 Student Worksheet (PDF)"],
    support="Give a conservation checklist for nuclear equations.",
    stretch="Explain why the incident proton's 1 MeV is small compared with the energy released.",
    misconceptions=["Using u directly in E = mc²."],
)

L2 = dict(
    title="Antimatter: pair production and annihilation",
    spec=[FLAG, S5],
    intentions=["Describe the discovery of the positron and the properties of antiparticles", "Explain pair production and calculate the minimum photon energy",
                "Explain pair annihilation and calculate the photon energy"],
    prior="Lesson 1; Chapter 28 (E = hf).",
    starter=[("Electron mass?", "9.11 × 10⁻³¹ kg"), ("E = hf: what is h?", "Planck's constant"), ("Is momentum conserved in collisions?", "Yes"), ("mc² for 1.0 × 10⁻³⁰ kg?", "9.0 × 10⁻¹⁴ J")],
    blocks=[
        dict(k="concept", t="Antiparticles", m=6, pts=["Anderson (1932): cloud-chamber tracks like electrons but bent the opposite way: the positron",
                                                      "Every particle has an antiparticle with the same mass and, if charged, opposite charge", "Dirac predicted positrons in the late 1920s"],
             note="The FIOS notes say the slides date antihydrogen at CERN as 1955; that date needs checking before you quote it.", plan="Discovery of the positron; antiparticles."),
        dict(k="image", t="Pair production and annihilation", img="ch31_pairs.png", m=5, cap="Energy becomes matter (left); matter becomes energy (right).", plan="Diagram of both processes."),
        dict(k="formula", t="Pair production", m=5, f="hf = 2mc² + Ek₁ + Ek₂", where=[("hf", "photon energy", "J"), ("m", "electron mass", "kg"), ("Ek", "kinetic energies of the pair", "J")],
             pts=["Needs a nucleus nearby; impossible if hf < 2mc²"], plan="Pair production."),
        dict(k="example", t="Minimum photon energy", m=5, q="Find the minimum photon energy for pair production, and the kinetic energy left from a 2.40 × 10⁻¹³ J (1.50 MeV) photon.",
             steps=["2mc² = 2 × 9.11 × 10⁻³¹ × (3.0 × 10⁸)² = 1.64 × 10⁻¹³ J (about 1.02 MeV)", "KE = 2.40 × 10⁻¹³ − 1.64 × 10⁻¹³"], ans="1.64 × 10⁻¹³ J; 7.6 × 10⁻¹⁴ J shared",
             plan="Worked example."),
        dict(k="example", t="Annihilation photons", m=5, q="A slow electron and positron annihilate. Find the energy and frequency of each photon.",
             steps=["Each photon: E = mc² = 9.11 × 10⁻³¹ × 9.0 × 10¹⁶ = 8.2 × 10⁻¹⁴ J", "f = E ÷ h = 8.2 × 10⁻¹⁴ ÷ 6.63 × 10⁻³⁴"], ans="8.2 × 10⁻¹⁴ J; 1.2 × 10²⁰ Hz",
             plan="Worked example."),
        dict(k="check", t="Practice", m=22, qs=[("Why does pair production need a nucleus?", "To take up momentum so momentum and energy are both conserved"),
                                                ("Why are two photons produced in annihilation, not one?", "To conserve momentum (initial momentum is zero)"),
                                                ("Mass of a positron compared with an electron?", "The same"), ("Is charge conserved in pair production?", "Yes: γ has no charge; e⁻ + e⁺ has none"),
                                                ("Proton–antiproton pair needs more or less energy than an electron pair?", "More")],
             plan="Practice questions.")],
    exit=[("What is a positron?", "The antiparticle of the electron: same mass, positive charge"), ("Minimum energy for pair production?", "2mc² (about 1.02 MeV)"),
          ("Annihilation produces?", "Two gamma photons in opposite directions")],
    homework="Antimatter questions in the FIOS Chapter 31 Worked Examples.",
    resources=RES + ["Cloud chamber images or video", "FIOS Chapter 31 Worked Examples (PDF)"],
    support="Give a 'matter ↔ energy' comparison card.",
    stretch="Explain why the annihilation photons have equal energies.",
    misconceptions=["Saying pair production happens in empty space.", "Saying annihilation gives one photon."],
)

L3 = dict(
    title="Accelerators and the four fundamental forces",
    spec=[FLAG],
    intentions=["Describe what happens in a particle accelerator such as the LHC", "Compare the four fundamental forces and their carriers"],
    prior="Lessons 1 and 2; Chapter 18 (Coulomb's law); Chapter 10 (gravitation).",
    starter=[("Coulomb's law: F ∝ ?", "1/d²"), ("Gravitation: F ∝ ?", "1/d²"), ("Which is stronger between two protons: gravity or electric?", "Electric"), ("What holds the nucleus together?", "The strong force")],
    blocks=[
        dict(k="concept", t="Particle accelerators", m=6, pts=["At the Large Hadron Collider (CERN), beams of protons collide", "p + p + energy → p + p + additional particles",
                                                              "New particles are very unstable (half-lives 10⁻⁶ to 10⁻²³ s)", "Higher energy: a greater variety and mass of particles"],
             plan="Particle accelerators."),
        dict(k="table", t="The four fundamental forces", m=10, w=[2.6, 6.9, 2.6], head=["Force", "Properties", "Carrier"],
             rows=[["Strong", "Strongest; binds the nucleus; negligible beyond 10⁻¹⁵ m; not felt by leptons", "Gluons"],
                   ["Electromagnetic", "Attractive or repulsive; infinite range; ∝ 1/r²", "Photon"], ["Weak", "Much weaker than strong; range about 10⁻¹⁸ m; felt by all particles", "W and Z bosons"],
                   ["Gravitational", "Always attractive; very weak; infinite range; ∝ 1/r²", "(not in this course)"]],
             plan="The four forces."),
        dict(k="check", t="Practice", m=32, qs=[("Order the forces from strongest to weakest.", "Strong, electromagnetic, weak, gravitational"),
                                                ("Carrier of the electromagnetic force?", "The photon"), ("Which force is not felt by leptons?", "The strong force"),
                                                ("Why is gravity ignored between elementary particles?", "It is negligibly small"), ("Why does the LHC need very high energies?", "To produce more massive and more varied particles")],
             plan="Practice questions.")],
    exit=[("Strongest force?", "Strong nuclear"), ("Carrier of the weak force?", "W and Z bosons"), ("Range of the strong force?", "About 10⁻¹⁵ m")],
    homework="Forces questions on the FIOS Chapter 31 Student Worksheet.",
    resources=RES + ["CERN images or video (LHC)"],
    support="Give the four-forces table with gaps.",
    stretch="Explain why the strong force must be stronger than the electromagnetic force inside a nucleus.",
    misconceptions=["Saying gravity is the strongest force."],
)

L4 = dict(
    title="Leptons, hadrons and the standard model",
    spec=[FLAG],
    intentions=["Distinguish leptons and hadrons", "Use quark charges to find the charge of baryons and mesons", "Describe the standard model and its limitations"],
    prior="Lessons 1–3.",
    starter=[("⅔ + ⅔ − ⅓ = ?", "1"), ("⅔ − ⅓ − ⅓ = ?", "0"), ("Which force do leptons not feel?", "Strong"), ("Antiparticle of the electron?", "Positron")],
    blocks=[
        dict(k="define", t="Leptons and hadrons", m=6, items=[("Lepton", "Elementary; does not feel the strong force: electron, muon, tau and their neutrinos"),
                                                              ("Hadron", "Feels the strong force; made of quarks"), ("Baryon", "Three quarks"), ("Meson", "One quark and one antiquark")],
             plan="Leptons and hadrons."),
        dict(k="table", t="Quark make-up", m=7, w=[2.4, 2.2, 5.0, 2.5], head=["Particle", "Quarks", "Charge", "Type"],
             rows=[["Proton", "uud", "+⅔ + ⅔ − ⅓ = +1", "Baryon"], ["Neutron", "udd", "+⅔ − ⅓ − ⅓ = 0", "Baryon"], ["Pion π⁺", "u d̄", "+⅔ + ⅓ = +1", "Meson"]],
             note="Quark charges: up +⅔e, down −⅓e; antiquarks have the opposite signs.", plan="Quark make-up of hadrons."),
        dict(k="concept", t="The standard model", m=7, pts=["Fermions: 6 quarks and 6 leptons in three generations. Ordinary matter: up, down quarks and electrons",
                                                           "Bosons: gauge bosons (photon, W, Z, gluons) and the Higgs boson (mass of elementary particles)",
                                                           "Forces act by exchanging gauge bosons (like two people throwing a heavy ball)",
                                                           "Limitations: no reason for three generations; does not predict masses or force strengths; leaves out gravity"],
             plan="The standard model and its limitations."),
        dict(k="check", t="Exam practice", m=28, qs=[("Charge of a particle with quarks uuu?", "+2"), ("Charge of an antiproton (ū ū d̄)?", "−1"),
                                                     ("π⁻ is d ū. Charge?", "−⅓ − ⅔ = −1"), ("Is a muon a lepton or hadron?", "Lepton"),
                                                     ("Give one limitation of the standard model.", "For example: it does not include gravity")],
             plan="Exam-style questions; then FIOS Chapter 31 Chapter Test.")],
    exit=[("Quarks in a proton?", "uud"), ("Baryon or meson: quark + antiquark?", "Meson"), ("What is the Higgs boson responsible for?", "The mass of elementary particles")],
    homework="FIOS Chapter 31 Chapter Test.",
    resources=RES + ["FIOS Chapter 31 Chapter Test (PDF)"],
    support="Give a quark charge card: u = +⅔, d = −⅓.",
    stretch="Show that no combination of three u and d quarks can have charge +3.",
    misconceptions=["Confusing baryons and mesons.", "Confusing leptons and hadrons."],
)

CH = dict(n=31, title="Particle Physics", spec=[FLAG, S5], lessons=[L1, L2, L3, L4])
