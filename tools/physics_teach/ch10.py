"""Chapter 10: Work, Energy and Power. Content follows the FIOS Chapter 10 revision notes and Experiment 8."""
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 10 Revision Notes (PDF)", "FIOS Chapter 10 Keywords and Definitions (PDF)"]
SPEC = ["Strand 1.4: A work-energy model for analysing particle motion", "Cross-cutting theme: Sustainability"]

def art():
    f, ax = graph("height above ground (m)", "energy (J)", 7.5, 4.6)
    import numpy as np
    h = np.linspace(0, 5, 40); ax.plot(h, 0.5 * 9.8 * h, color=BLUE, lw=3, label="potential energy mgh")
    ax.plot(h, 24.5 - 0.5 * 9.8 * h, color=RED, lw=3, label="kinetic energy ½mv²"); ax.plot(h, 24.5 + 0 * h, color=GREEN, lw=3, ls="--", label="total")
    ax.legend(fontsize=13, loc="center left", bbox_to_anchor=(0.02, 0.5), framealpha=0.95); ax.set_xlim(0, 5.2); ax.set_ylim(0, 27)
    ax.set_title("0.50 kg ball dropped from 5.0 m (no air resistance)", fontsize=14, color=INK)
    save(f, "ch10_energy.png")

L1 = dict(
    title="Work and forms of energy",
    spec=SPEC[:1],
    intentions=["Define work and the joule", "Use W = Fs", "Define energy and name its forms", "State the principle of conservation of energy and give examples of energy conversions"],
    prior="Chapter 8: force and the newton.",
    starter=[("Unit of force?", "newton"), ("F = ma: 3 kg at 2 m s⁻²?", "6 N"), ("Is displacement a scalar or vector?", "Vector"), ("Name three forms of energy.", "For example: kinetic, heat, light")],
    blocks=[
        dict(k="formula", t="Work", m=6, f="W = Fs", where=[("W", "work done", "J"), ("F", "force", "N"), ("s", "displacement in the direction of the force", "m")],
             pts=["Work is a scalar. 1 joule is the work done when a force of 1 N moves 1 m in its direction", "1 J = 1 N m = 1 kg m² s⁻²"], plan="Define work and the joule."),
        dict(k="example", t="Pushing a box", m=3, q="A 20 N force moves a box 5.0 m in the direction of the force. How much work is done?", steps=["W = Fs = 20 × 5.0"], ans="100 J", plan="Worked example."),
        dict(k="table", t="Forms of energy", m=9, w=[3.4, 8.7], head=["Form", "Description"],
             rows=[["Kinetic", "Energy due to motion"], ["Potential", "Energy due to position in a force field (gravitational, elastic, electric)"],
                   ["Electromagnetic", "Carried by electromagnetic waves at the speed of light"], ["Internal (heat)", "Motion of particles; higher temperature means more kinetic energy"],
                   ["Sound", "Vibrations passed from molecule to molecule"], ["Chemical", "Given out or taken in by reactions, e.g. burning"],
                   ["Electrical", "Energy of charges moving in a circuit"], ["Nuclear", "Given out by nuclei in fission or fusion"]],
             plan="Energy is the ability to do work; the forms of energy."),
        dict(k="define", t="Conservation of energy", m=5, items=[("Principle", "Energy cannot be created or destroyed, but can only be converted from one form to another"),
                                                                 ("Whenever work is done", "Energy is transferred")], plan="State the principle of conservation of energy."),
        dict(k="check", t="Name the conversion", m=25, qs=[("Electric motor", "Electrical → kinetic"), ("Generator", "Kinetic → electrical"), ("Rubbing your hands together", "Kinetic → heat (friction)"),
                                                            ("A ball thrown upwards, as it rises", "Kinetic → gravitational potential"), ("Crookes radiometer", "Light → kinetic"),
                                                            ("A man lifts a 30 N bag 1.5 m. Work done?", "45 J")],
             plan="Students name the energy conversions, then a work calculation.")],
    exit=[("Define work.", "Force × displacement in the direction of the force"), ("State the principle of conservation of energy.", "Energy cannot be created or destroyed, only converted"),
          ("50 N moves an object 4 m. Work?", "200 J")],
    homework="Work and energy questions on the FIOS Chapter 10 Student Worksheet.",
    resources=RES + ["FIOS Chapter 10 Student Worksheet (PDF)"],
    support="Give a list of devices and energy forms to match.",
    stretch="A 100 N force acts at 60° to the direction of motion over 10 m. Find the work done (500 J, using the component F cos 60°).",
    misconceptions=["Saying energy is 'used up'.", "Using a force not in the direction of the displacement."],
)

L2 = dict(
    title="Kinetic and potential energy",
    spec=SPEC[:1] + [s for s in [xspec(8)] if s],
    intentions=["Use Eₖ = ½mv² and Eₚ = mgh", "Explain elastic potential energy", "Use conservation of energy for falling objects",
                "Explain why kinetic energy is not usually conserved in collisions", "Carry out the experiment to investigate conservation of energy"],
    prior="Lesson 1. Chapter 8: momentum.",
    room="Lab",
    starter=[("W = ?", "Fs"), ("Unit of energy?", "joule"), ("W = mg for 5 kg?", "49 N"), ("3² = ?", "9")],
    blocks=[
        dict(k="formula", t="Kinetic and gravitational potential energy", m=6, f="Eₖ = ½mv²      Eₚ = mgh",
             pts=["Eₖ: m in kg, v in m s⁻¹", "Eₚ: h is the height difference in m", "Elastic potential energy is stored when something is stretched or compressed, like a drawn bow"],
             plan="Formulae for kinetic and gravitational potential energy; elastic potential energy."),
        dict(k="example", t="Two quick ones", m=4, q="Find the kinetic energy of a 2.0 kg ball at 3.0 m s⁻¹, and the potential energy gained lifting 5.0 kg by 2.0 m.",
             steps=["Eₖ = ½ × 2.0 × 3.0² = 9.0 J", "Eₚ = 5.0 × 9.8 × 2.0 = 98 J"], ans="9.0 J; 98 J", plan="Worked examples."),
        dict(k="image", t="Energy of a falling ball", img="ch10_energy.png", m=5, cap="Potential energy lost = kinetic energy gained. The total stays the same.",
             plan="Energy changes for a falling object."),
        dict(k="example", t="Speed at the bottom", m=4, q="A 0.50 kg ball is dropped from 5.0 m. Find its speed just before it lands.",
             steps=["PE lost = mgh = 0.50 × 9.8 × 5.0 = 24.5 J", "This becomes KE: ½ × 0.50 × v² = 24.5", "v² = 98"], ans="9.9 m s⁻¹", plan="Worked example using conservation of energy."),
        labfrom(8, 20, plan="Experiment 8: groups compare the potential energy lost (mgh) with the kinetic energy gained (½mv²) for a falling object or trolley."),
        dict(k="check", t="Check your understanding", m=9, qs=[("Is kinetic energy conserved when two trolleys collide and stick?", "No: some becomes heat and sound. Momentum is conserved"),
                                                               ("Speed doubles. What happens to kinetic energy?", "It becomes four times bigger"),
                                                               ("A 2 kg book falls 1.5 m. Kinetic energy just before landing?", "2 × 9.8 × 1.5 = 29.4 J")],
             plan="Short questions on energy and collisions.")],
    exit=[("Eₖ of 4 kg at 5 m s⁻¹?", "50 J"), ("Eₚ of 3 kg raised 10 m?", "294 J"), ("Which is always conserved in a collision: momentum or kinetic energy?", "Momentum")],
    homework="Write up Experiment 8.",
    resources=RES + ["Trolley or ball, light gate and timer, metre stick, balance", "FIOS Experiment lab: Experiment 8 (physics/#lab-8)"],
    support="Give energy bar charts (PE and KE) to fill in at top, middle and bottom.",
    stretch="Explain why the kinetic energy gained in Experiment 8 is slightly less than the potential energy lost.",
    misconceptions=["Forgetting to square the speed.", "Saying kinetic energy is conserved in all collisions."],
)

L3 = dict(
    title="Power, efficiency and energy resources",
    spec=SPEC,
    intentions=["Define power and the watt", "Use P = W ÷ t and P = E ÷ t", "Calculate percentage efficiency", "Classify energy sources as renewable or non-renewable",
                "Describe ways to use energy efficiently in the home"],
    prior="Lessons 1 and 2.",
    starter=[("Eₖ = ?", "½mv²"), ("Eₚ = ?", "mgh"), ("Unit of work?", "joule"), ("How many seconds in 2 minutes?", "120")],
    blocks=[
        dict(k="formula", t="Power", m=6, f="P = W ÷ t      P = E ÷ t", where=[("P", "power", "W"), ("W or E", "work or energy", "J"), ("t", "time", "s")],
             pts=["Power is the rate at which work is done, or energy is converted", "1 watt = 1 J s⁻¹ = 1 kg m² s⁻³", "A 110 kW boat engine delivers 110 000 J every second"],
             plan="Define power and the watt."),
        dict(k="example", t="Power", m=3, q="1500 J of work is done in 30 s. Find the power.", steps=["P = 1500 ÷ 30"], ans="50 W", plan="Worked example."),
        dict(k="formula", t="Efficiency", m=5, f="% efficiency = (useful power output ÷ power input) × 100",
             pts=["Useful output is always less than input; the rest is wasted, usually as heat", "Input 200 W, useful output 60 W: efficiency 30%"], plan="Efficiency."),
        dict(k="table", t="Energy sources", m=6, w=[6.05, 6.05], head=["Renewable (not used up)", "Non-renewable (used up)"],
             rows=[["Solar, wind, hydroelectric", "Oil, coal"], ["Geothermal, biomass, tidal", "Natural gas, peat"]],
             plan="Renewable and non-renewable sources."),
        dict(k="concept", t="Using energy efficiently at home", m=5, pts=["Insulate walls, attics and floors", "Double or triple glazing", "Draught-proofing",
                                                                          "Energy-efficient LED bulbs", "This cuts costs and slows the use of non-renewable sources"],
             plan="Energy efficiency in the home (sustainability)."),
        dict(k="check", t="Exam practice", m=23, qs=[("A 60 kg student runs up 3 m of stairs in 4 s. Power?", "mgh ÷ t = 60 × 9.8 × 3 ÷ 4 = 441 W"),
                                                     ("A 2 kW kettle runs for 3 minutes. Energy used?", "2000 × 180 = 360 000 J"),
                                                     ("A motor uses 500 J and lifts a load giving it 350 J of potential energy. Efficiency?", "70%"),
                                                     ("Why can efficiency never be more than 100%?", "Energy cannot be created; useful output is always less than input"),
                                                     ("Is peat renewable?", "No: it is non-renewable")],
             plan="Exam-style questions; then FIOS Chapter 10 Examination Questions.")],
    exit=[("Define power.", "Rate at which work is done (energy converted)"), ("Unit of power?", "watt (J s⁻¹)"), ("Input 400 J, useful output 100 J: efficiency?", "25%")],
    homework="FIOS Chapter 10 Chapter Test.",
    resources=RES + ["Stopwatch, metre stick and stairs for a student power activity (optional)", "FIOS Chapter 10 Examination Questions (PDF)", "FIOS Chapter 10 Chapter Test (PDF)"],
    support="Give a power formula triangle.",
    stretch="Compare the energy used by a 60 W filament bulb and a 9 W LED bulb in 1000 hours (2.16 × 10⁸ J and 3.24 × 10⁷ J).",
    misconceptions=["Mixing up work (J), power (W) and energy (J).", "Efficiency above 100%."],
)

CH = dict(n=10, title="Work, Energy and Power", spec=SPEC + [s for s in [xspec(8)] if s], lessons=[L1, L2, L3])
