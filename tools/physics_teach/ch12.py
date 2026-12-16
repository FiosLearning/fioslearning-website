"""Chapter 12: Elasticity and Hooke's Law. Content follows the FIOS Chapter 12 revision notes and Experiments 7 and 27."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 12 Revision Notes (PDF)", "FIOS Chapter 12 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.3: Stretching and compressing objects", "Strand 1.4: A work-energy model for analysing particle motion"]

def art():
    f, ax = graph("extension s (m)", "force F (N)", 7.5, 4.6)
    s = np.linspace(0, 0.10, 20); ax.plot(s, 49 * s, color=BLUE, lw=3)
    s2 = np.linspace(0.10, 0.14, 20); ax.plot(s2, 4.9 + 49 * (s2 - 0.10) * (1 - (s2 - 0.10) * 12), color=RED, lw=3)
    ax.plot(0.10, 4.9, "o", color=INK, ms=7); ax.text(0.101, 4.3, "elastic limit", fontsize=14)
    ax.text(0.005, 6.2, "straight line through the origin:\nslope = k", fontsize=15, color=BLUE)
    ax.fill_between(s, 0, 49 * s, color="#D6E6F5", alpha=.7); ax.text(0.055, 0.8, "area = work done = ½ks²", fontsize=14, color=NAVY)
    ax.set_xlim(0, 0.145); ax.set_ylim(0, 7.5)
    save(f, "ch12_hooke.png")
    f, ax = graph("displacement from O", "energy", 7.5, 4.6)
    x = np.linspace(-1, 1, 100); ax.plot(x, x ** 2, color=BLUE, lw=3, label="elastic PE"); ax.plot(x, 1 - x ** 2, color=RED, lw=3, label="kinetic energy")
    ax.plot(x, 1 + 0 * x, color=GREEN, lw=3, ls="--", label="total"); ax.set_xticks([-1, 0, 1]); ax.set_xticklabels(["B", "O", "A"]); ax.set_yticks([])
    ax.legend(fontsize=13, loc="lower center"); ax.set_ylim(0, 1.2)
    save(f, "ch12_energy.png")

L1 = dict(
    title="Elasticity and Hooke's law",
    spec=SPEC[:1] + [s for s in [xspec(7)] if s],
    intentions=["Define elastic and elastic limit", "State Hooke's law and use F = −ks", "Find k from a force–extension graph", "Carry out the experiment to verify Hooke's law"],
    prior="Chapter 8: weight W = mg.",
    room="Lab",
    starter=[("Weight of 0.5 kg?", "4.9 N"), ("Convert 5 cm to metres.", "0.05 m"), ("Slope of a graph = ?", "rise ÷ run"), ("What does 'directly proportional' mean on a graph?", "A straight line through the origin")],
    blocks=[
        dict(k="define", t="Elasticity", m=5, items=[("Elastic", "An object returns to its original shape when the force is removed"),
                                                     ("Elastic limit", "Beyond it, the object does not return to its original shape: it is permanently strained"),
                                                     ("Extension", "New length − natural (unstretched) length")],
             plan="Define elastic, elastic limit and extension."),
        dict(k="formula", t="Hooke's law", m=6, f="F = −ks",
             where=[("F", "restoring force", "N"), ("k", "elastic constant", "N m⁻¹"), ("s", "displacement (extension or compression)", "m")],
             pts=["The restoring force is directly proportional to the displacement, provided the elastic limit is not exceeded",
                  "The minus sign means the force and displacement are in opposite directions"],
             plan="State Hooke's law; explain the minus sign."),
        dict(k="image", t="Force–extension graph", img="ch12_hooke.png", m=5, cap="Within the elastic limit: a straight line through the origin with slope k. Beyond it the line curves.",
             plan="Interpret the force–extension graph."),
        dict(k="example", t="Finding k", m=4, q="A 0.50 kg mass stretches a spring by 0.10 m. Find k. Then find the force needed to stretch a spring with k = 200 N m⁻¹ by 0.050 m.",
             steps=["F = mg = 0.50 × 9.8 = 4.9 N; k = F ÷ s = 4.9 ÷ 0.10 = 49 N m⁻¹", "F = ks = 200 × 0.050 = 10 N"], ans="49 N m⁻¹; 10 N", plan="Worked examples."),
        labfrom(7, 22, plan="Experiment 7: groups add weights, measure extensions and plot force against extension; the slope is k."),
        dict(k="check", t="Practice", m=6, qs=[("A spring's natural length is 12 cm; with a load it is 15 cm. Extension in m?", "0.03 m"),
                                               ("k = 40 N m⁻¹. Force to stretch it 0.25 m?", "10 N"), ("What happens beyond the elastic limit?", "The object is permanently stretched; Hooke's law no longer applies")],
             plan="Short questions.")],
    exit=[("State Hooke's law.", "Restoring force is proportional to displacement, provided the elastic limit is not exceeded"), ("Unit of k?", "N m⁻¹"),
          ("What does the slope of a force–extension graph give?", "The elastic constant k")],
    homework="Write up Experiment 7.",
    resources=RES + ["Spring, retort stand, metre stick, slotted masses, pointer", "FIOS Experiment lab: Experiment 7 (physics/#lab-7)", "FIOS Hooke's law simulation (Physics simulations)"],
    safety="Wear eye protection when stretching springs; do not overload them.",
    support="Give a results table with an extension column.",
    stretch="Two identical springs (k each) hang side by side and share a load. What is the combined k? (2k)",
    misconceptions=["Using the total length instead of the extension.", "Forgetting to convert cm to m."],
)

L2 = dict(
    title="Elastic potential energy and oscillations (HL)",
    spec=SPEC + [s for s in [xspec(27)] if s],
    level="Higher Level",
    intentions=["Derive and use Eₚ = ½ks²", "Describe the energy changes in a mass oscillating on a spring", "Use energy conservation to find the maximum speed of an oscillating mass"],
    prior="Lesson 1; Chapter 10: kinetic energy and conservation of energy.",
    room="Lab",
    starter=[("F = −ks: what is k?", "The elastic constant"), ("Eₖ = ?", "½mv²"), ("Area of a triangle?", "½ × base × height"),
             ("State the principle of conservation of energy.", "Energy cannot be created or destroyed, only converted")],
    blocks=[
        dict(k="formula", t="Elastic potential energy", m=7, f="Eₚ = ½ks²",
             pts=["The force rises steadily from 0 to ks, so the average force is ½ks", "Work done = average force × distance = ½ks², the area under the force–extension graph",
                  "Holds for compression as well as stretching"],
             plan="Derive Eₚ = ½ks² from the area under the graph."),
        dict(k="example", t="Energy stored", m=3, q="A spring with k = 200 N m⁻¹ is stretched 0.050 m. How much energy does it store?", steps=["Eₚ = ½ × 200 × 0.050²"], ans="0.25 J",
             plan="Worked example."),
        dict(k="image", t="Energy in an oscillating mass", img="ch12_energy.png", m=7,
             cap="At O: kinetic energy maximum, elastic PE zero. At A and B: elastic PE maximum, kinetic energy zero. The total stays constant.",
             plan="Energy changes as a mass oscillates on a frictionless surface."),
        dict(k="example", t="Maximum speed", m=5, q="A 0.50 kg mass on a spring (k = 200 N m⁻¹) is pulled 0.050 m and released on a frictionless surface. Find its maximum speed.",
             steps=["Total energy = ½ × 200 × 0.050² = 0.25 J", "At O it is all kinetic: ½ × 0.50 × v² = 0.25"], ans="v = 1.0 m s⁻¹", plan="Worked example."),
        labfrom(27, 20, plan="Experiment 27: groups find k, then measure the maximum speed of an oscillating mass with a motion sensor and compare ½mv² with ½kA²."),
        dict(k="check", t="Practice", m=6, qs=[("Where is the speed of an oscillating mass greatest?", "At the equilibrium position O"),
                                               ("Extension doubles: what happens to the stored energy?", "It becomes four times bigger"),
                                               ("For a vertical spring, what extra energy must be included?", "Gravitational potential energy")],
             plan="Short questions.")],
    exit=[("Write the formula for elastic potential energy.", "Eₚ = ½ks²"), ("Where is kinetic energy zero?", "At the ends A and B"),
          ("k = 100 N m⁻¹, s = 0.2 m. Eₚ?", "2 J")],
    homework="FIOS Chapter 12 Chapter Test.",
    resources=RES + ["Spring, trolley or mass, motion sensor and data logger", "FIOS Experiment lab: Experiment 27 (physics/#lab-27)", "FIOS Chapter 12 Chapter Test (PDF)"],
    support="Give a table of positions (A, between, O) to fill in with 'max', 'zero', 'increasing', 'decreasing'.",
    stretch="Explain why the measured ½mv² is a little less than ½kA² in Experiment 27.",
    misconceptions=["Writing Eₚ = ½ks instead of ½ks².", "Saying kinetic energy is maximum at the ends."],
)

CH = dict(n=12, title="Elasticity and Hooke’s Law", spec=SPEC + [s for s in [xspec(7), xspec(27)] if s], lessons=[L1, L2])
