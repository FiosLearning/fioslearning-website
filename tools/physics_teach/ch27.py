"""Chapter 27: Electromagnetic Induction. Content follows the FIOS Chapter 27 revision notes and Experiment 24."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 27 Revision Notes (PDF)", "FIOS Chapter 27 Keywords and Definitions (PDF)"]
S6 = "Strand 3.6: Induced potential difference and the generator effect"
SOC = "Unifying strand: Science in society"
X24 = [s for s in [xspec(24)] if s]

def art():
    f, ax = graph("time", "voltage", 9, 4.4)
    t = np.linspace(0, 2, 400); ax.plot(t, np.sin(2 * np.pi * t), color=BLUE, lw=3); ax.axhline(0, color=INK, lw=1)
    ax.plot([0, 2.0], [1, 1], color=RED, lw=1.5, ls="--"); ax.text(2.02, 1, "V₀ (peak)", color=RED, fontsize=14, va="center")
    ax.plot([0, 2.0], [0.707, 0.707], color=GREEN, lw=1.5, ls="--"); ax.text(2.02, 0.707, "Vrms = V₀ ÷ √2", color=GREEN, fontsize=14, va="center")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(0, 2.6); ax.set_ylim(-1.2, 1.25)
    save(f, "ch27_ac.png")
    f, ax = blank(9, 4.6, (0, 10), (0, 5))
    ax.add_patch(Rectangle((2.5, 0.6), 5.0, 3.8, fc="none", ec=MUTE, lw=14))
    for x0, n, lab, c in ((2.5, 5, "primary\nNp turns", BLUE), (7.5, 9, "secondary\nNs turns", RED)):
        ys = np.linspace(1.2, 3.8, n)
        for y in ys: ax.add_patch(Ellipse((x0, y), 1.3, 0.28, fc="none", ec=c, lw=2.2))
        side = -1 if x0 < 5 else 1
        ax.plot([x0 + side * 0.65, x0 + side * 1.6], [ys[0], ys[0]], color=c, lw=2.2); ax.plot([x0 + side * 0.65, x0 + side * 1.6], [ys[-1], ys[-1]], color=c, lw=2.2)
        ax.text(x0 + side * 1.75, 2.5, lab, ha="left" if side > 0 else "right", va="center", fontsize=13, color=c)
    ax.text(5, 4.75, "soft iron core (laminated)", ha="center", fontsize=13, color=MUTE)
    ax.text(5, 2.5, "Vs ÷ Vp = Ns ÷ Np", ha="center", va="center", fontsize=16, color=INK, fontweight="bold")
    save(f, "ch27_transformer.png")

L1 = dict(
    title="Electromagnetic induction: the generator effect",
    spec=[S6] + X24,
    intentions=["Describe electromagnetic induction", "Investigate the factors affecting the size and direction of an induced emf"],
    prior="Chapters 25 and 26 (magnetic fields, motor effect).",
    starter=[("A current produces a ___ .", "Magnetic field"), ("Fleming's left-hand rule gives?", "The direction of the force"), ("Unit of B?", "Tesla"),
             ("What does a voltmeter measure?", "Potential difference")],
    blocks=[
        dict(k="concept", t="Electromagnetic induction", m=6, pts=["A current causes a magnetic field; a changing magnetic field causes an emf",
                                                                  "Whenever the magnetic field through a coil changes, an emf is induced in the coil: the generator effect",
                                                                  "A steady field, however strong, induces nothing"],
             note="Push a magnet into a coil connected to a galvanometer; hold it still; pull it out.", plan="Demonstration: magnet and coil with a galvanometer."),
        labfrom(24, 36, plan="Experiment 24: groups vary the speed of the magnet, the number of turns and the direction of motion, and record the emf."),
        dict(k="check", t="Discussion", m=6, qs=[("What happens when the magnet is held still inside the coil?", "No emf: the flux is not changing"),
                                                 ("How does the number of turns affect the emf?", "More turns, larger emf"), ("What reverses the deflection?", "Reversing the direction of motion (or the magnet's pole)")],
             plan="Discussion of results.")],
    exit=[("What is needed for an emf to be induced?", "A changing magnetic field through the coil"), ("Give two ways to increase the emf.", "Move faster; more turns; stronger magnet"),
          ("Magnet still in the coil: emf?", "Zero")],
    homework="Write up Experiment 24.",
    resources=RES + ["Bar magnets, coils (250, 500, 1000 turns), sensitive voltmeter or galvanometer, leads, retort stand", "FIOS Experiment lab: Experiment 24"],
    support="Give a results table: action, deflection size, direction.",
    stretch="Predict and test what happens when the coil moves and the magnet stays still.",
    misconceptions=["Saying a steady field induces an emf."],
    safety="Keep strong magnets away from electronics and from each other.",
)

L2 = dict(
    title="HL: flux, Faraday's law and Lenz's law",
    spec=[S6],
    intentions=["HL: define magnetic flux and the weber; use Φ = BA", "HL: state and use Faraday's law E = −N ΔΦ ÷ Δt", "HL: state Lenz's law and explain it from conservation of energy"],
    prior="Lesson 1.",
    starter=[("Faster magnet: emf?", "Bigger"), ("More turns: emf?", "Bigger"), ("Unit of B?", "Tesla"), ("State the law of conservation of energy.", "Energy cannot be created or destroyed")],
    blocks=[
        dict(k="formula", t="HL: magnetic flux", m=5, f="Φ = BA", where=[("Φ", "magnetic flux", "Wb"), ("B", "flux density (perpendicular to A)", "T"), ("A", "area", "m²")],
             pts=["1 weber = 1 T m²", "Example: 0.40 T through 0.050 m²: Φ = 0.020 Wb"], plan="Magnetic flux."),
        dict(k="formula", t="HL: Faraday's law", m=5, f="E = −N ΔΦ ÷ Δt", where=[("E", "induced emf", "V"), ("N", "number of turns", ""), ("ΔΦ ÷ Δt", "rate of change of flux", "Wb s⁻¹")],
             pts=["The induced emf is proportional to the rate of change of flux; the minus sign gives the direction"], plan="Faraday's law."),
        dict(k="example", t="HL: induced emf", m=5, q="A 200-turn coil: the flux through it changes from 0 to 4.0 × 10⁻³ Wb in 0.020 s. Find the size of the induced emf.",
             steps=["E = N ΔΦ ÷ Δt = 200 × 4.0 × 10⁻³ ÷ 0.020"], ans="40 V", plan="Worked example."),
        dict(k="concept", t="HL: Lenz's law", m=7, pts=["The induced current always opposes the change producing it", "A north pole approaching a coil makes the near end a north pole, which repels it",
                                                       "Pulling it away makes a south pole, which attracts it", "Why: if the coil attracted the magnet, it would speed up and gain energy from nowhere. Lenz's law follows from conservation of energy"],
             note="Drop a strong magnet down a copper or aluminium tube; it falls slowly.", plan="Lenz's law; magnet-in-tube demonstration."),
        dict(k="check", t="Practice", m=26, qs=[("HL: a coil of area 0.010 m² in a field of 0.50 T at right angles. Flux?", "5.0 × 10⁻³ Wb"),
                                                ("HL: 500 turns; flux falls from 6.0 × 10⁻³ Wb to 0 in 0.10 s. emf?", "30 V"),
                                                ("A north pole is pushed into a coil. Pole at the near end of the coil?", "North"),
                                                ("Why does a magnet fall slowly through a copper tube?", "Induced currents oppose its motion (Lenz's law)"),
                                                ("Which law gives the direction of the induced current?", "Lenz's law")],
             plan="Practice questions.")],
    exit=[("Unit of flux?", "Weber (Wb)"), ("State Faraday's law.", "The induced emf is proportional to the rate of change of flux"), ("Lenz's law follows from?", "Conservation of energy")],
    homework="Faraday and Lenz questions on the FIOS Chapter 27 Student Worksheet.",
    resources=RES + ["Strong magnet and copper or aluminium tube", "FIOS Chapter 27 Student Worksheet (PDF)"],
    support="Give a reminder card: Faraday = how big; Lenz = which way.",
    stretch="Explain why it is harder to turn a generator when it is supplying a current.",
    misconceptions=["Forgetting that Lenz's law gives the direction."],
)

L3 = dict(
    title="Generators and alternating current",
    spec=[S6],
    intentions=["Describe AC and DC generators", "Explain when the emf from a rotating coil is greatest and zero", "HL: define rms values and use Irms = I₀ ÷ √2, Vrms = V₀ ÷ √2",
                "HL: use P = Irms Vrms = Irms² R"],
    prior="Lessons 1 and 2; Chapter 26 (DC motor, commutator).",
    starter=[("Faraday's law: emf ∝ ?", "Rate of change of flux"), ("What does a commutator do in a motor?", "Reverses the current every half turn"), ("√2 ≈ ?", "1.41"),
             ("P = I²R: 2 A, 5 Ω?", "20 W")],
    blocks=[
        dict(k="table", t="AC and DC generators", m=7, w=[3.0, 4.55, 4.55], head=["", "AC generator", "DC generator"],
             rows=[["Connection", "Two slip rings that spin with the coil", "A split-ring commutator"], ["Brushes", "Carbon, touch the slip rings", "Carbon, touch the two halves of the ring"],
                   ["Output", "Alternating current", "Direct current (one direction, not steady)"]],
             note="A turbine (steam, wind or water) turns the coil. A car alternator charges the battery.", plan="AC and DC generators."),
        dict(k="concept", t="Output of a rotating coil", m=5, pts=["A coil turning in a uniform field gives a sinusoidal alternating emf",
                                                                  "emf greatest when the coil is parallel to the field (flux changing fastest)", "emf zero when the coil is perpendicular to the field (flux momentarily not changing)"],
             note="Show the output of a hand-turned generator on an oscilloscope if available.", plan="Sinusoidal output; oscilloscope demonstration."),
        dict(k="image", t="HL: peak and rms values", img="ch27_ac.png", m=5, cap="rms: the steady DC value with the same heating effect. Irms = I₀ ÷ √2.", plan="Peak and rms values."),
        dict(k="example", t="HL: mains and power", m=5, q="(a) Mains is 230 V rms. Find the peak voltage. (b) An rms current of 3.0 A flows in 6.0 Ω. Find the average power.",
             steps=["(a) V₀ = Vrms × √2 = 230 × 1.414", "(b) P = Irms² R = 3.0² × 6.0"], ans="325 V; 54 W", plan="Worked examples."),
        dict(k="check", t="Practice", m=26, qs=[("Which generator uses slip rings?", "AC"), ("When is the emf of a rotating coil zero?", "When the coil is perpendicular to the field"),
                                                ("HL: peak current 4.24 A. rms?", "3.0 A"), ("HL: peak voltage 12 V. rms?", "8.5 V"), ("HL: Irms = 2.0 A in 10 Ω. Average power?", "40 W")],
             plan="Practice questions.")],
    exit=[("AC generator: slip rings or split ring?", "Slip rings"), ("HL: define rms current.", "The steady DC current with the same heating effect"), ("HL: peak of 230 V mains?", "325 V")],
    homework="Generator and rms questions in the FIOS Chapter 27 Worked Examples.",
    resources=RES + ["Hand generator, oscilloscope (if available)", "FIOS Chapter 27 Worked Examples (PDF)"],
    support="Give a 'peak ÷ √2 = rms' card.",
    stretch="Explain why a DC generator's output is not steady.",
    misconceptions=["Using the peak value in P = I²R."],
)

L4 = dict(
    title="Mutual induction and transformers",
    spec=[S6],
    intentions=["Describe mutual induction", "Explain how a transformer works", "Use Vs ÷ Vp = Ns ÷ Np and IpVp = IsVs", "Explain energy losses in transformers"],
    prior="Lessons 1–3.",
    starter=[("Does a steady current induce an emf?", "No"), ("Mains is AC or DC?", "AC"), ("Power formula?", "P = VI"), ("Efficiency = ?", "Useful output ÷ input × 100%")],
    blocks=[
        dict(k="concept", t="Mutual induction", m=5, pts=["A changing current in one coil induces an emf in a nearby coil", "Bigger emf: coils closer, on the same soft iron core, more turns"],
             note="Two coils on a C-core with a lamp on the secondary; switch DC on and off, then use AC.", plan="Mutual induction demonstration."),
        dict(k="image", t="The transformer", img="ch27_transformer.png", m=6, cap="AC in the primary makes an alternating flux in the core, which induces an alternating emf in the secondary.",
             plan="How a transformer works."),
        dict(k="example", t="Step-down transformer", m=6, q="A transformer has 1000 primary and 50 secondary turns, with 230 V on the primary. Find Vs. If Is = 2.0 A, find Ip (ideal).",
             steps=["Vs = 230 × 50 ÷ 1000 = 11.5 V", "Ip = Vs Is ÷ Vp = 11.5 × 2.0 ÷ 230"], ans="11.5 V; 0.10 A", plan="Worked example."),
        dict(k="table", t="Why transformers lose energy", m=6, w=[3.6, 8.5], head=["Loss", "Notes"],
             rows=[["I²R heating in coils", "Reduced by using thick wire"], ["Eddy currents in the core", "Reduced by a laminated core (thin iron layers insulated from each other)"],
                   ["Hysteresis", "Heat from repeatedly magnetising the core"], ["Flux leakage", "Some flux misses the secondary"]],
             note="A well-designed transformer can be 90% efficient or better.", plan="Energy losses in transformers."),
        dict(k="check", t="Practice", m=25, qs=[("100 primary turns, 2000 secondary, 12 V in. Vs?", "240 V"), ("Step-up or step-down if Ns < Np?", "Step-down"),
                                                ("Turns ratio Np : Ns to go from 230 V to 11.5 V?", "20 : 1"), ("Input 115 W, output 96 W. Efficiency?", "83%"),
                                                ("Why does a transformer not work on DC?", "DC gives a steady flux, so no emf is induced")],
             plan="Practice questions.")],
    exit=[("Write the turns ratio equation.", "Vs ÷ Vp = Ns ÷ Np"), ("Why is the core laminated?", "To reduce eddy currents"), ("Ideal transformer: power in = ?", "Power out")],
    homework="Transformer questions on the FIOS Chapter 27 Student Worksheet.",
    resources=RES + ["Demountable transformer or two coils on a C-core, lamp, low-voltage AC supply"],
    support="Give a transformer calculation frame.",
    stretch="Find the current in the secondary of an ideal transformer delivering 60 W at 12 V, and the primary current at 230 V.",
    misconceptions=["Using the turns ratio upside down.", "Saying transformers work with DC."],
    safety="Use low-voltage supplies only; demountable transformers must not be connected to the mains.",
)

L5 = dict(
    title="The National Grid and generating electricity",
    spec=[S6, SOC],
    intentions=["Explain why electricity is transmitted at high voltage", "Describe applications of induced emfs", "Discuss issues in generating electricity"],
    prior="Lessons 1–4; Chapter 23 (transmission losses).",
    starter=[("P = I²R: 50 A, 5 Ω?", "12.5 kW"), ("Vs ÷ Vp = ?", "Ns ÷ Np"), ("Name a renewable source.", "For example: wind, solar, hydro"), ("I = P ÷ V: 10 MW at 200 kV?", "50 A")],
    blocks=[
        dict(k="concept", t="The National Grid", m=6, pts=["Power stations generate at 20–30 kV", "Stepped up to 220 kV or 400 kV for the grid: smaller current, smaller I²R losses",
                                                         "Stepped down to 230 V at substations"],
             plan="The National Grid."),
        dict(k="example", t="Why high voltage?", m=5, q="10 MW is sent through wires of total resistance 5.0 Ω. Compare the losses at 200 kV and at 20 kV.",
             steps=["200 kV: I = 10 × 10⁶ ÷ 200 × 10³ = 50 A; loss = 50² × 5.0 = 12.5 kW", "20 kV: I = 500 A; loss = 500² × 5.0 = 1.25 MW"], ans="100 times more loss at 20 kV",
             plan="Worked example."),
        dict(k="concept", t="Applications of induced emfs", m=5, pts=["Generators, alternators, transformers, motors", "Credit card strips, wireless chargers, guitar pickups",
                                                                     "Induction hobs and induction welding, metal detectors, current clamps"],
             plan="Applications."),
        dict(k="task", t="Discussion: generating electricity", m=12, pts=["Renewable (wind, solar, hydro) or non-renewable (coal, gas, nuclear fuel)?",
                                                                         "Steam stations: heat → steam → turbine → generator. Wind and hydro drive the turbine directly. Solar PV gives DC directly",
                                                                         "Issues: CO₂ and climate, rising demand, reliability and storage, interconnectors, security",
                                                                         "Grid issues: long-distance losses, ageing equipment, weather, fluctuating renewables"],
             note="Groups take one issue each and report back in one minute.", plan="Group discussion on issues in generating electricity."),
        dict(k="check", t="Exam practice", m=20, qs=[("Why is electricity transmitted at high voltage?", "Lower current, so smaller I²R losses"),
                                                     ("At what voltage is electricity supplied to homes?", "230 V"), ("Give two applications of electromagnetic induction.", "For example: induction hob, wireless charger"),
                                                     ("Which source gives DC directly?", "Solar PV cells")],
             plan="Exam-style questions; then FIOS Chapter 27 Chapter Test.")],
    exit=[("Grid voltages in Ireland?", "220 kV or 400 kV"), ("Why step down at substations?", "For safe use in homes"), ("One issue with renewable supply?", "It fluctuates with the weather")],
    homework="FIOS Chapter 27 Chapter Test.",
    resources=RES + ["FIOS Chapter 27 Chapter Test (PDF)"],
    support="Give a grid flow diagram to label.",
    stretch="Calculate the loss in the example at 400 kV.",
    misconceptions=["Thinking high voltage increases transmission losses."],
)

CH = dict(n=27, title="Electromagnetic Induction", spec=[S6, SOC] + X24, lessons=[L1, L2, L3, L4, L5])
