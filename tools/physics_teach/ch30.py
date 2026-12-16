"""Chapter 30: Fission, Fusion and Nuclear Energy. Content follows the FIOS Chapter 30 revision notes."""
import numpy as np
from art import *

RES = ["FIOS Chapter 30 Revision Notes (PDF)", "FIOS Chapter 30 Keywords and Definitions (PDF)"]
S5, S6 = "Strand 4.5: Mass energy equivalence", "Strand 4.6: Harnessing energy from nuclear processes"
SOC = "Unifying strand: Science in society"

def art():
    f, ax = blank(10, 4.8, (0, 10), (0, 5))
    def nuc(x, y, r, c, t=None):
        ax.add_patch(Circle((x, y), r, fc=c, ec=INK, lw=1.2))
        if t: ax.text(x, y, t, ha="center", va="center", fontsize=10, color="white", fontweight="bold")
    def n(x0, y0, x1, y1):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4, mutation_scale=12)); ax.plot(x0, y0, "o", color=BLUE, ms=5)
    n(0.3, 2.5, 1.1, 2.5); nuc(1.5, 2.5, 0.35, RED, "U")
    targets = [(4.3, 4.1), (4.3, 2.5), (4.3, 0.9)]
    for tx, ty in targets:
        n(1.9, 2.5 + (ty - 2.5) * 0.15, tx - 0.4, ty); nuc(tx, ty, 0.35, RED, "U")
        for dy in (0.55, 0, -0.55):
            n(tx + 0.4, ty + dy * 0.3, 7.0, ty + dy); nuc(7.35, ty + dy, 0.2, RED)
    ax.text(1.5, 1.85, "neutron\nhits ²³⁵U", ha="center", va="top", fontsize=11); ax.text(4.3, 4.7, "each fission releases more neutrons", ha="center", fontsize=12, color=INK)
    ax.text(8.7, 2.5, "chain\nreaction", ha="center", va="center", fontsize=14, color=GREEN, fontweight="bold")
    save(f, "ch30_chain.png")
    f, ax = graph("mass number A", "binding energy per nucleon", 8.5, 4.6)
    A = np.linspace(2, 240, 400); be = 8.8 * (1 - np.exp(-A / 9)) - 0.0075 * np.clip(A - 56, 0, None)
    ax.plot(A, be, color=BLUE, lw=3); ax.set_xticks([56]); ax.set_xticklabels(["56 (iron)"]); ax.set_yticks([]); ax.set_ylim(0, 10); ax.set_xlim(0, 245)
    ax.annotate("fusion: small nuclei join", xy=(15, 6.0), xytext=(40, 3.0), fontsize=13, color=GREEN, arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.6))
    ax.annotate("fission: large nuclei split", xy=(200, 7.6), xytext=(120, 4.5), fontsize=13, color=RED, arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
    ax.set_title("Schematic: most stable near A = 56", fontsize=13, color=MUTE)
    save(f, "ch30_binding.png")

L1 = dict(
    title="Nuclear fission and chain reactions",
    spec=[S6],
    intentions=["Describe nuclear fission", "Balance a fission equation", "Explain a chain reaction and critical size", "Describe the fission bomb"],
    prior="Chapter 29 (nuclear notation, decay equations).",
    starter=[("Neutrons in ²³⁵₉₂U?", "143"), ("1 MeV in J?", "1.6 × 10⁻¹³ J"), ("What must balance in a nuclear equation?", "Mass numbers and atomic numbers"), ("Symbol for a neutron?", "¹₀n")],
    blocks=[
        dict(k="concept", t="Nuclear fission", m=6, pts=["Splitting a large nucleus into two smaller nuclei of similar size, releasing energy and neutrons (discovered 1939)",
                                                        "About 200 MeV per nucleus, mostly as kinetic energy of the fragments",
                                                        "Natural uranium: ²³⁵U (0.7%) and ²³⁸U (99.3%). ²³⁵U splits most readily with slow (thermal) neutrons",
                                                        "²³⁵U and ²³⁹Pu are fissile"],
             plan="What fission is."),
        dict(k="example", t="Balancing a fission equation", m=5, q="Check: ²³⁵₉₂U + ¹₀n → ¹⁴¹₅₆Ba + ⁹²₃₆Kr + 3 ¹₀n",
             steps=["Mass numbers: 235 + 1 = 236; 141 + 92 + 3 = 236", "Atomic numbers: 92 + 0 = 92; 56 + 36 = 92"], ans="Both balance", plan="Worked example."),
        dict(k="image", t="Chain reaction", img="ch30_chain.png", m=6, cap="Self-sustaining if at least one neutron from each fission causes another fission.", plan="Chain reaction diagram."),
        dict(k="concept", t="Critical size and the bomb", m=5, pts=["In a small sample many neutrons escape; the critical size is the size at which a chain reaction can occur",
                                                                   "Fission bomb: two subcritical pieces of ²³⁹Pu or ²³⁵U brought suddenly together: an uncontrolled chain reaction"],
             plan="Critical size; uncontrolled fission."),
        dict(k="check", t="Practice", m=26, qs=[("Define nuclear fission.", "Splitting of a large nucleus into two smaller ones with release of energy and neutrons"),
                                                ("²³⁵₉₂U + ¹₀n → ¹⁴⁴₅₆Ba + ⁸⁹₃₆Kr + x ¹₀n. Find x.", "3"), ("What is a chain reaction?", "Neutrons from one fission cause further fissions"),
                                                ("Why does a small piece of uranium not explode?", "Too many neutrons escape: it is below critical size"), ("Which uranium isotope is fissile?", "²³⁵U")],
             plan="Practice questions.")],
    exit=[("Energy per fission?", "About 200 MeV"), ("What is critical size?", "The size at which a chain reaction can occur"), ("Name two fissile nuclei.", "²³⁵U and ²³⁹Pu")],
    homework="Fission questions on the FIOS Chapter 30 Student Worksheet.",
    resources=RES + ["Chain reaction simulation (dominoes or mousetraps optional)", "FIOS Chapter 30 Student Worksheet (PDF)"],
    support="Give a fission equation with boxes to fill.",
    stretch="Explain why the fission fragments are usually radioactive.",
    misconceptions=["Forgetting to count the neutrons when balancing."],
)

L2 = dict(
    title="Nuclear reactors and their impact",
    spec=[S6, SOC],
    intentions=["Describe the parts of a thermal nuclear reactor and their functions", "Explain why the core must be cooled after shutdown", "Discuss the environmental impact of fission reactors"],
    prior="Lesson 1; Chapter 27 (generators).",
    starter=[("What causes ²³⁵U to split?", "A slow neutron"), ("What is a chain reaction?", "Neutrons from one fission cause more fissions"), ("What drives a generator in a power station?", "A turbine"),
             ("Most abundant uranium isotope?", "²³⁸U")],
    blocks=[
        dict(k="table", t="The thermal nuclear reactor", m=10, w=[2.6, 9.5], head=["Part", "Function"],
             rows=[["Fuel", "Natural uranium or uranium slightly enriched with ²³⁵U"], ["Moderator", "Graphite or heavy water: slows neutrons so they cause fission in ²³⁵U"],
                   ["Control rods", "Steel with cadmium or boron: absorb neutrons. In = slower; out = faster"], ["Shielding", "Stops radiation escaping"],
                   ["Coolant", "Carries heat to the heat exchanger, where steam drives a turbine and generator"]],
             note="The core keeps producing heat after shutdown because the fission fragments keep decaying, so cooling must continue.", plan="Parts of a reactor."),
        dict(k="task", t="Discussion: fission and the environment", m=12, pts=["Mining uranium releases radon and leaves radioactive material", "Accidents: Three Mile Island 1979, Chernobyl 1986, Fukushima 2011",
                                                                               "Spent fuel and radioactive waste must be stored securely for a very long time", "Low carbon: no CO₂ once built"],
             note="Groups argue for or against nuclear power for Ireland, using only these facts; then vote.", plan="Structured discussion of environmental impact."),
        dict(k="check", t="Exam practice", m=26, qs=[("Function of the moderator?", "Slows neutrons down"), ("Function of the control rods?", "Absorb neutrons to control the rate"),
                                                     ("Why must cooling continue after shutdown?", "Radioactive fission fragments keep producing heat"),
                                                     ("Give one disadvantage of fission power.", "For example: long-lived radioactive waste"), ("Give one advantage.", "No CO₂ emissions once built")],
             plan="Exam-style questions.")],
    exit=[("Control rods are made with?", "Cadmium or boron"), ("Moderator examples?", "Graphite or heavy water"), ("What does the coolant do?", "Carries heat to the heat exchanger")],
    homework="Reactor questions on the FIOS Chapter 30 Student Worksheet.",
    resources=RES + ["Reactor diagram handout"],
    support="Give a reactor diagram to label.",
    stretch="Explain why the moderator makes a chain reaction possible in natural uranium.",
    misconceptions=["Saying control rods slow neutrons down.", "Saying the core is cool after shutdown."],
)

L3 = dict(
    title="Fusion and E = mc²",
    spec=[S5, S6],
    intentions=["Describe nuclear fusion and its conditions", "Compare fusion with fission", "Use E = mc², converting u to kg"],
    prior="Lessons 1 and 2.",
    starter=[("c = ?", "3.0 × 10⁸ m s⁻¹"), ("c² = ?", "9.0 × 10¹⁶ m² s⁻²"), ("1 g in kg?", "10⁻³ kg"), ("Like charges ___ .", "Repel")],
    blocks=[
        dict(k="concept", t="Nuclear fusion", m=7, pts=["Joining two small nuclei to form a larger one, releasing energy", "²₁H + ³₁H → ⁴₂He + ¹₀n (deuterium + tritium)",
                                                       "Nuclei must overcome their repulsion: temperatures above 10⁸ K", "Examples: the Sun; the hydrogen bomb. No sustained controlled fusion yet",
                                                       "Advantages over fission: less radioactive waste, no runaway reaction, deuterium from the oceans"],
             plan="Fusion and its advantages."),
        dict(k="formula", t="Mass–energy equivalence", m=5, f="E = mc²", where=[("E", "energy", "J"), ("m", "change in mass", "kg"), ("c", "speed of light", "m s⁻¹")],
             pts=["1 u = 1.66 × 10⁻²⁷ kg: convert before using E = mc²"], plan="E = mc²."),
        dict(k="example", t="Energy from mass", m=4, q="1.0 g of matter is converted to energy. How much energy is released?", steps=["E = 1.0 × 10⁻³ × (3.0 × 10⁸)²"], ans="9.0 × 10¹³ J",
             plan="Worked example."),
        dict(k="example", t="Energy from a fusion reaction", m=6, q="D + T → He + n. Reactants 5.030151 u; products 5.011268 u. Find the energy released.",
             steps=["Δm = 0.018883 u = 0.018883 × 1.66 × 10⁻²⁷ = 3.13 × 10⁻²⁹ kg", "E = 3.13 × 10⁻²⁹ × 9.0 × 10¹⁶"], ans="2.82 × 10⁻¹² J (17.6 MeV)", plan="Worked example."),
        dict(k="check", t="Practice", m=26, qs=[("Energy from 1.0 kg of mass?", "9.0 × 10¹⁶ J"), ("A reaction loses 2.0 × 10⁻²⁸ kg. Energy?", "1.8 × 10⁻¹¹ J"),
                                                ("Mass equivalent of 200 MeV?", "3.2 × 10⁻¹¹ J ÷ 9.0 × 10¹⁶ = 3.6 × 10⁻²⁸ kg"), ("Why does fusion need such high temperatures?", "To overcome the repulsion between the nuclei"),
                                                ("When is energy given out in a reaction?", "When the reactants have more mass than the products")],
             plan="Practice questions.")],
    exit=[("Define fusion.", "Joining two small nuclei to form a larger one, releasing energy"), ("Write Einstein's equation.", "E = mc²"), ("1 u in kg?", "1.66 × 10⁻²⁷ kg")],
    homework="E = mc² questions in the FIOS Chapter 30 Worked Examples.",
    resources=RES + ["FIOS Chapter 30 Worked Examples (PDF)"],
    support="Give a calculation frame: Δm in u → kg → × c².",
    stretch="Find the energy released in MeV for a mass loss of 0.0100 u.",
    misconceptions=["Using u directly in E = mc².", "Confusing fission and fusion."],
)

L4 = dict(
    title="Mass defect and binding energy",
    spec=[S5],
    intentions=["Define mass defect and binding energy", "Calculate binding energy from masses", "Use the binding energy per nucleon curve to explain why fission and fusion release energy",
                "Describe Cockcroft and Walton's verification of E = mc²"],
    prior="Lesson 3.",
    starter=[("E = mc²: m = 1.0 × 10⁻³⁰ kg?", "9.0 × 10⁻¹⁴ J"), ("1 MeV in J?", "1.6 × 10⁻¹³ J"), ("Proton + neutron = ?", "Deuteron (²₁H nucleus)"), ("Most stable nucleus?", "Iron (A = 56)")],
    blocks=[
        dict(k="define", t="Mass defect and binding energy", m=5, items=[("Mass defect", "The mass of a nucleus is less than the sum of the masses of its protons and neutrons; the difference"),
                                                                         ("Binding energy", "The minimum energy needed to break a nucleus into separate protons and neutrons"), ("Link", "Binding energy = mass defect × c²")],
             plan="Mass defect and binding energy."),
        dict(k="example", t="Binding energy of a deuteron", m=6, q="Proton 1.007276 u, neutron 1.008665 u, deuteron 2.013553 u. Find the binding energy.",
             steps=["Mass defect = 2.015941 − 2.013553 = 0.002388 u = 3.96 × 10⁻³⁰ kg", "E = 3.96 × 10⁻³⁰ × 9.0 × 10¹⁶"], ans="3.57 × 10⁻¹³ J (2.23 MeV)", plan="Worked example."),
        dict(k="image", t="Binding energy per nucleon", img="ch30_binding.png", m=6, cap="Fusion and fission both move nuclei towards A = 56, so both release energy.", plan="The binding energy curve."),
        dict(k="concept", t="Cockcroft and Walton (1932)", m=4, pts=["Bombarded lithium with artificially accelerated protons", "Two helium nuclei came out with far more energy than the proton brought in",
                                                                    "The gain matched the loss of mass: the first experimental verification of E = mc²"],
             plan="Cockcroft and Walton."),
        dict(k="check", t="Exam practice", m=27, qs=[("Define binding energy.", "The minimum energy needed to separate a nucleus into its nucleons"),
                                                     ("A nucleus has mass defect 0.0300 u. Binding energy in J?", "0.0300 × 1.66 × 10⁻²⁷ × 9.0 × 10¹⁶ = 4.5 × 10⁻¹² J"),
                                                     ("Why do both fission and fusion release energy?", "The products have more binding energy per nucleon (are more stable)"),
                                                     ("Which nucleus is most stable?", "Iron-56"), ("What did Cockcroft and Walton verify?", "E = mc²")],
             plan="Exam-style questions; then FIOS Chapter 30 Chapter Test.")],
    exit=[("Define mass defect.", "Sum of nucleon masses minus the nucleus mass"), ("Binding energy = ?", "Mass defect × c²"), ("Where is the peak of the curve?", "Around A = 56 (iron)")],
    homework="FIOS Chapter 30 Chapter Test.",
    resources=RES + ["FIOS Chapter 30 Chapter Test (PDF)"],
    support="Give the deuteron example as a fill-in template.",
    stretch="Explain why very heavy nuclei can release energy by splitting but iron cannot.",
    misconceptions=["Thinking a nucleus weighs more than its separate nucleons."],
)

CH = dict(n=30, title="Fission, Fusion and Nuclear Energy", spec=[S5, S6, SOC], lessons=[L1, L2, L3, L4])
