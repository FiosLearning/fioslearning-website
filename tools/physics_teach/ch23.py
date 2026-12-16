"""Chapter 23: Heating Effect of an Electric Current. Content follows the FIOS Chapter 23 revision notes."""
import numpy as np
from art import *

RES = ["FIOS Chapter 23 Revision Notes (PDF)", "FIOS Chapter 23 Keywords and Definitions (PDF)"]
S3 = "Strand 3.3: Electric circuits"
SOC = "Unifying strand: Science in society"

def art():
    f, axs = plt.subplots(1, 3, figsize=(12, 4.2), dpi=150); f.patch.set_alpha(0)
    v = np.linspace(0, 1, 100)
    for ax, y, c, t in ((axs[0], v * 0.9, BLUE, "Ohmic conductor"), (axs[1], np.sqrt(v) * 0.9, RED, "Filament bulb"), (axs[2], v ** 2.2 * 0.95, GREEN, "Thermistor")):
        ax.plot(v, y, color=c, lw=3); ax.set_xlim(0, 1.05); ax.set_ylim(0, 1.05); ax.set_xticks([]); ax.set_yticks([])
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.set_xlabel("V", fontsize=15); ax.set_ylabel("I", fontsize=15, rotation=0, labelpad=12)
        ax.set_title(t, fontsize=15, color=INK, fontweight="bold")
    axs[0].text(0.5, 0.15, "R constant", ha="center", fontsize=13, color=MUTE); axs[1].text(0.55, 0.25, "R rises", ha="center", fontsize=13, color=MUTE)
    axs[2].text(0.4, 0.6, "R falls", ha="center", fontsize=13, color=MUTE)
    save(f, "ch23_iv.png")

L1 = dict(
    title="The heating effect: W = I²Rt",
    spec=[S3, SOC],
    intentions=["Give useful and unwanted examples of the heating effect", "Use W = I²Rt and P = I²R", "Explain the I–V graphs of an ohmic conductor, a filament bulb and a thermistor",
                "Explain why electricity is transmitted at high voltage"],
    prior="Chapter 22 (resistance, thermistors, filament bulb); Chapter 21 (P = VI).",
    starter=[("P = VI: 230 V, 2 A?", "460 W"), ("Thermistor heated: R?", "Falls"), ("Filament bulb heated: R?", "Rises"), ("2 minutes in seconds?", "120 s")],
    blocks=[
        dict(k="formula", t="Heat produced in a resistor", m=6, f="W = I²Rt    P = I²R", where=[("W", "heat energy", "J"), ("I", "current", "A"), ("R", "resistance", "Ω"), ("t", "time", "s")],
             pts=["W ∝ I² (R and t fixed); W ∝ R; W ∝ t"], note="Useful: heaters, cookers, kettles, hairdryers. Unwanted: wasted heat makes appliances less efficient. Extra in the FIOS notes: P = I²R = VI = V²/R.",
             plan="W = I²Rt and P = I²R; useful and unwanted heating."),
        dict(k="example", t="Heat in a resistor", m=5, q="2.0 A flows through a 10 Ω resistor for 30 s. Find the heat produced and the power.",
             steps=["W = I²Rt = 2.0² × 10 × 30", "P = I²R = 4.0 × 10"], ans="1200 J; 40 W", plan="Worked example."),
        dict(k="image", t="Heating and I–V graphs", img="ch23_iv.png", m=7, cap="Bulb: hotter filament, higher R, graph flattens. Thermistor: hotter, more charge carriers, lower R, graph steepens.",
             plan="I–V graphs explained by heating."),
        dict(k="concept", t="High-voltage transmission", m=7, pts=["Heat wasted in the cables: P = I²R, so a big current wastes a lot of energy",
                                                                  "For a given power P = VI: higher voltage means smaller current", "Transformers step the voltage up for transmission and down for homes",
                                                                  "Example: 10 MW through 5 Ω. At 10 kV, I = 1000 A and loss = 5 MW. At 100 kV, I = 100 A and loss = 50 kW"],
             plan="Why the grid uses high voltage."),
        dict(k="check", t="Practice", m=23, qs=[("3.0 A through 20 Ω for 2.0 minutes. Heat?", "9 × 20 × 120 = 21 600 J"), ("The current doubles. Heat produced?", "4 times bigger"),
                                                ("Which component's I–V graph gets steeper as V rises?", "Thermistor"), ("Why is electricity transmitted at high voltage?", "Smaller current, so less I²R heat loss"),
                                                ("5.0 A through 4.0 Ω. Power?", "100 W")],
             plan="Practice questions.")],
    exit=[("Write the heating formula.", "W = I²Rt"), ("Current trebled: heat?", "9 times bigger"), ("Why does a bulb's I–V graph flatten?", "The filament heats up and its resistance rises")],
    homework="Heating questions on the FIOS Chapter 23 Student Worksheet.",
    resources=RES + ["FIOS Chapter 23 Student Worksheet (PDF)"],
    support="Give a reminder card: square the current; time in seconds.",
    stretch="Show that P = I²R = V²/R using V = IR.",
    misconceptions=["Using time in minutes.", "Drawing the bulb graph curving upwards (that is the thermistor)."],
)

L2 = dict(
    title="Domestic circuits and electrical safety",
    spec=[S3, SOC],
    intentions=["Describe the live, neutral and earth wires and plug colours", "Describe how electricity is distributed in a house (lights, ring circuit, separate circuits)",
                "Explain why switches and fuses go in the live wire", "Explain how earthing protects people"],
    prior="Lesson 1.",
    starter=[("W = I²Rt: 1 A, 10 Ω, 10 s?", "100 J"), ("Are house lights in series or parallel?", "Parallel"), ("Is the human body a conductor?", "Yes"),
             ("Unit of energy on a bill?", "kW h (a 'unit')")],
    blocks=[
        dict(k="concept", t="The mains supply", m=6, pts=["Neutral: at or very near 0 V (Earth potential)", "Live: varies between about +325 V and −325 V; contact can be fatal",
                                                         "Live passes a master switch and main fuse, then the meter, then the distribution box",
                                                         "Cookers, immersions and showers have their own circuit and fuse; lights share a fuse in parallel; sockets on a ring circuit"],
             plan="The mains supply and house circuits."),
        dict(k="table", t="Plug wiring", m=5, w=[3.0, 3.5, 5.6], head=["Wire", "Colour", "Notes"],
             rows=[["Live", "Brown", "Goes to the pin with the fuse"], ["Neutral", "Blue", "Near 0 V"], ["Earth", "Green/yellow", "Connected to exposed metal"]],
             note="Use a real (cut) plug as a prop; no live mains work in class.", plan="Plug wiring with a demonstration plug."),
        dict(k="concept", t="Switches, fuses and electrocution", m=6, pts=["Switches and fuses go in the live wire, so opening them disconnects the appliance from the live",
                                                                         "Current flows through a person who touches live and neutral, or live while standing on the ground",
                                                                         "A path across the chest (through the heart) greatly increases the risk of death"],
             plan="Switches and fuses in the live; danger of electrocution."),
        dict(k="concept", t="Earthing", m=6, pts=["Fault: live touches the metal case of a kettle", "Not earthed: the case is live and a person touching it carries the current to ground",
                                                 "Earthed: a large current flows to earth through the low-resistance path and blows the fuse",
                                                 "Metal pipes, taps and tanks are bonded to earth so they stay at zero potential"],
             plan="How earthing protects people."),
        dict(k="check", t="Practice", m=25, qs=[("Colour of the live wire?", "Brown"), ("Why must the switch be in the live wire?", "So the appliance is disconnected from the live when it is off"),
                                                ("Why are lights wired in parallel?", "If one fails the others still work, and each has its own switch"),
                                                ("What does the earth wire do when the case becomes live?", "Carries a large current to earth, which blows the fuse"),
                                                ("Why do electricians wear insulating gloves and shoes?", "To increase resistance and reduce current through the body")],
             plan="Practice questions.")],
    exit=[("Which wire has the fuse?", "Live"), ("Colour of the earth wire?", "Green/yellow"), ("Why are metal pipes bonded to earth?", "To keep them at zero potential")],
    homework="Domestic circuit questions on the FIOS Chapter 23 Student Worksheet.",
    resources=RES + ["A disconnected plug (prop)", "FIOS Chapter 23 Worked Examples (PDF)"],
    support="Give a labelled plug diagram.",
    stretch="Explain why a hand-to-same-side-foot shock may be less dangerous than hand to hand.",
    misconceptions=["Putting the fuse or switch in the neutral."],
    safety="Do not work with mains electricity in class; use a disconnected plug as a prop.",
)

L3 = dict(
    title="Fuses, MCBs, RCDs and the kilowatt-hour",
    spec=[S3, SOC],
    intentions=["Explain how a fuse works and what it protects against", "Describe how an MCB trips for an overload and a short circuit", "Explain how an RCD protects people",
                "Use energy (kW h) = power (kW) × time (h)"],
    prior="Lessons 1 and 2.",
    starter=[("Which wire carries the fuse?", "Live"), ("Plug: brown wire?", "Live"), ("P = VI: 230 V, 10 A?", "2300 W"), ("1 kW = ? W", "1000 W")],
    blocks=[
        dict(k="table", t="Protective devices", m=10, w=[2.2, 5.3, 4.6], head=["Device", "How it works", "Protects against"],
             rows=[["Fuse", "A wire in the live that melts when the current is too big", "Overheating and fire (too slow for electrocution)"],
                   ["MCB", "Bimetallic strip bends on small overloads; an electromagnet trips it almost instantly on a short circuit. Reset with a switch", "Overloads and short circuits; faster than a fuse"],
                   ["RCD", "Trips when live and neutral currents differ by a set amount (usually 30 mA), usually in under 30 ms", "Electrocution (not if you touch live and neutral together)"]],
             note="If available, show a fuse, an MCB and an RCD from a demonstration board.", plan="Fuses, MCBs and RCDs."),
        dict(k="formula", t="The kilowatt-hour", m=5, f="energy (kW h) = power (kW) × time (h)", where=[],
             pts=["1 kW h: the energy used by a 1000 W appliance in 1 hour; the 'unit' on a bill", "Extra: 1 kW h = 3.6 × 10⁶ J"], plan="The kilowatt-hour."),
        dict(k="example", t="Units used", m=4, q="A 2.0 kW heater runs for 3.0 hours. How many units does it use?", steps=["Energy = 2.0 kW × 3.0 h"], ans="6.0 kW h", plan="Worked example."),
        dict(k="check", t="Exam practice", m=29, qs=[("A 100 W bulb is on 8 hours a day for 30 days. Units?", "0.1 × 240 = 24 kW h"),
                                                     ("A 2300 W kettle on 230 V. Current?", "10 A"), ("Why is an RCD better than a fuse for protecting people?", "It trips much faster at a much smaller current"),
                                                     ("How does an MCB respond to a short circuit?", "A strong field in a solenoid pulls an iron bar and trips the latch almost instantly"),
                                                     ("Is a fuse fast enough to stop electrocution?", "Not always: it protects against fire")],
             plan="Exam-style questions; then FIOS Chapter 23 Chapter Test.")],
    exit=[("What does an RCD detect?", "A difference between live and neutral currents"), ("Advantage of an MCB over a fuse?", "Faster and can be reset"),
          ("3 kW for 2 h: units?", "6 kW h")],
    homework="FIOS Chapter 23 Chapter Test.",
    resources=RES + ["Fuse, MCB and RCD samples (if available)", "FIOS Chapter 23 Chapter Test (PDF)"],
    support="Give a three-column organiser: device, how, protects against.",
    stretch="Explain why an RCD will not protect someone touching live and neutral at the same time.",
    misconceptions=["Saying a fuse protects people from electrocution.", "Forgetting W → kW in kW h calculations."],
)

CH = dict(n=23, title="Heating Effect of an Electric Current", spec=[S3, SOC], lessons=[L1, L2, L3])
