"""Chapter 24: Semiconductors. Content follows the FIOS Chapter 24 revision notes and Experiment 19.
No 2025 sub-strand heading matches this chapter directly; Experiment 19 is tagged 3.3 in exps.json (flagged in PROGRESS.md)."""
import numpy as np
from circuits import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 24 Revision Notes (PDF)", "FIOS Chapter 24 Keywords and Definitions (PDF)"]
FLAG = "No 2025 sub-strand heading matches semiconductors directly: check against your scheme"
SOC = "Unifying strand: Science in society"
X19 = [s for s in [xspec(19)] if s]

def art():
    f, axs = plt.subplots(1, 2, figsize=(12, 3.0), dpi=150); f.patch.set_alpha(0)
    for ax, fwd in zip(axs, (True, False)):
        ax.set_xlim(0, 10); ax.set_ylim(1.1, 5.4); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title("Forward-biased: conducts" if fwd else "Reverse-biased: no current", fontsize=15, color=GREEN if fwd else RED, fontweight="bold")
        ax.add_patch(Rectangle((2.5, 2.0), 2.5, 1.6, fc="#f6d9d4", ec=INK, lw=2)); ax.add_patch(Rectangle((5.0, 2.0), 2.5, 1.6, fc="#d6e2f2", ec=INK, lw=2))
        dw = 0.35 if fwd else 1.1
        ax.add_patch(Rectangle((5 - dw / 2, 2.0), dw, 1.6, fc="#e8e8e8", ec="none", hatch="//", alpha=.9))
        ax.text(3.2, 2.8, "p", fontsize=22, ha="center", va="center", fontweight="bold", color=RED); ax.text(6.8, 2.8, "n", fontsize=22, ha="center", va="center", fontweight="bold", color=BLUE)
        ax.text(5, 1.6, "depletion layer", ha="center", fontsize=12, color=MUTE, va="top")
        wire(ax, [(2.5, 2.8), (1.0, 2.8), (1.0, 4.4), (4.2, 4.4)]); wire(ax, [(5.8, 4.4), (9.0, 4.4), (9.0, 2.8), (7.5, 2.8)])
        # cell: + plate on the left when forward (left side joined to p)
        ax.add_patch(Rectangle((4.4, 3.95), 1.2, 0.9, fc="white", ec="none", zorder=3))
        px, nx = (4.9, 5.1) if fwd else (5.1, 4.9)
        ax.plot([px, px], [4.0, 4.8], color=INK, lw=2, zorder=4); ax.plot([nx, nx], [4.2, 4.6], color=INK, lw=5, zorder=4)
        ax.text(px + (-0.3 if fwd else 0.3), 4.85, "+", fontsize=15, color=RED, ha="center", zorder=4)
    save(f, "ch24_bias.png")
    f, ax = graph("V (V)", "I (mA)", 7, 4.6)
    v = np.linspace(-1.0, 0.713, 300); i = np.where(v > 0, 1.6e-5 * (np.exp(v / 0.05) - 1), 0) ; i = np.clip(i, 0, 25)
    ax.plot(v, i, color=BLUE, lw=3); ax.axhline(0, color=INK, lw=1); ax.axvline(0, color=INK, lw=1)
    ax.set_xlim(-1.0, 0.85); ax.set_ylim(-2, 26); ax.set_title("Expected: silicon diode (Experiment 19)", fontsize=14, color=INK, fontweight="bold")
    ax.text(-0.5, 15, "conducts above\nabout 0.6–0.7 V", fontsize=12, color=GREEN, ha="center"); ax.text(-0.5, 2, "reverse: almost zero", fontsize=12, color=RED, ha="center")
    save(f, "ch24_diode.png")

L1 = dict(
    title="Semiconductors and doping",
    spec=[FLAG],
    intentions=["Define a semiconductor and give examples", "Explain intrinsic conduction by electrons and holes", "Explain how thermistors and LDRs work",
                "Explain n-type and p-type doping, and majority and minority carriers"],
    prior="Chapter 22 (thermistors, resistivity).",
    starter=[("Thermistor heated: R?", "Falls"), ("Valence electrons in silicon?", "4"), ("What carries current in a metal?", "Free electrons"), ("Resistivity unit?", "Ω m")],
    blocks=[
        dict(k="concept", t="Semiconductors", m=5, pts=["Resistivity between a good conductor and a good insulator", "Resistivity decreases as temperature increases",
                                                       "Examples: silicon, germanium, gallium arsenide, cadmium sulphide"],
             plan="What a semiconductor is."),
        dict(k="concept", t="Intrinsic conduction", m=7, pts=["Near 0 K every valence electron is in a covalent bond: silicon is an insulator",
                                                             "At room temperature some electrons gain enough energy to break free, leaving positive holes",
                                                             "Electrons move to +; an equal number of holes move the other way", "Heating frees more electrons and holes, so conductivity rises"],
             plan="Electrons and holes; intrinsic conduction."),
        dict(k="concept", t="Thermistors and LDRs", m=5, pts=["Thermistor: resistance falls rapidly as temperature rises", "LDR (e.g. cadmium sulphide): light frees more electrons and holes",
                                                             "LDR resistance is low in bright light and high in the dark"],
             note="Show an LDR on a multimeter: cover it, then shine a torch on it.", plan="Thermistor and LDR demonstration."),
        dict(k="table", t="Doping", m=7, w=[2.8, 4.65, 4.65], head=["", "n-type", "p-type"],
             rows=[["Impurity", "Phosphorus (5 valence electrons)", "Boron (3 valence electrons)"], ["Effect", "Fifth electron is free", "A hole at each boron atom"],
                   ["Majority carriers", "Electrons", "Holes"], ["Minority carriers", "Holes", "Electrons"], ["Overall charge", "Neutral", "Neutral"]],
             note="Conduction due to impurities is extrinsic conduction.", plan="n-type and p-type doping."),
        dict(k="check", t="Practice", m=24, qs=[("Why does a semiconductor's resistance fall when heated?", "More electrons break free, so more charge carriers"),
                                                ("What is a hole?", "The gap left when an electron breaks free of a bond; it acts as a positive carrier"),
                                                ("Majority carriers in p-type?", "Holes"), ("Is n-type material negatively charged?", "No: it is neutral"),
                                                ("An LDR is covered. Its resistance?", "Increases")],
             plan="Practice questions.")],
    exit=[("Define a semiconductor.", "A material with resistivity between a conductor and an insulator that falls as temperature rises"),
          ("Impurity for n-type?", "Phosphorus (valency 5)"), ("Intrinsic or extrinsic: pure silicon?", "Intrinsic")],
    homework="Semiconductor questions on the FIOS Chapter 24 Student Worksheet.",
    resources=RES + ["LDR, thermistor, multimeter, torch", "FIOS Chapter 24 Student Worksheet (PDF)"],
    support="Give the doping table with gaps to fill.",
    stretch="Explain why doping only a tiny amount greatly increases conductivity.",
    misconceptions=["Saying n-type is negatively charged.", "Saying semiconductor resistance rises with temperature."],
)

L2 = dict(
    title="The p-n junction, LEDs and rectification",
    spec=[FLAG] + X19,
    intentions=["Explain how the depletion layer and junction voltage form", "Compare forward and reverse bias", "Explain how an LED works and why it needs a protective resistor",
                "Explain rectification"],
    prior="Lesson 1.",
    starter=[("Majority carriers in n-type?", "Electrons"), ("Majority carriers in p-type?", "Holes"), ("What does AC do?", "Reverses direction periodically"), ("Is p-type positively charged?", "No: neutral")],
    blocks=[
        dict(k="concept", t="Forming a p-n junction", m=6, pts=["Electrons move from n to p and holes from p to n; they cancel at the junction",
                                                               "The n-side becomes positive and the p-side negative: a junction voltage",
                                                               "The region with no free carriers is the depletion layer: an insulator", "Symbol: the arrowhead is the p side, the bar the n side"],
             plan="Formation of the depletion layer."),
        dict(k="image", t="Forward and reverse bias", img="ch24_bias.png", m=7, cap="Forward: + to p, depletion layer narrows, it conducts. Reverse: + to n, layer widens, only a tiny leakage current.",
             note="Show a diode and bulb in series; reverse the battery.", plan="Forward and reverse bias; diode and bulb demonstration."),
        dict(k="concept", t="LEDs", m=5, pts=["An LED is a p-n diode that gives out light when forward-biased", "Electrons and holes recombine; electrons drop to a lower energy band and emit light",
                                             "The colour depends on the material", "A protective resistor in series limits the current"],
             plan="How an LED works."),
        dict(k="concept", t="Rectification", m=5, pts=["With an AC supply, a diode conducts only when forward-biased", "Current in the resistor flows one way only: pulsating DC",
                                                      "Converting AC to DC with a diode is rectification"],
             plan="Rectification."),
        dict(k="check", t="Practice", m=25, qs=[("Forward bias: which side goes to +?", "The p side"), ("What happens to the depletion layer in reverse bias?", "It widens"),
                                                ("Why does an LED need a resistor in series?", "To limit the current and protect it"),
                                                ("What is rectification?", "Converting AC to DC using a diode"), ("Reverse-biased: how big is the current?", "Tiny leakage (1 μA or less)")],
             plan="Practice questions.")],
    exit=[("What is the depletion layer?", "A region with no free charge carriers at the junction"), ("Forward bias connection?", "+ to p, − to n"),
          ("Give a use of a diode.", "Rectification (AC to DC); LED lighting")],
    homework="Diode questions on the FIOS Chapter 24 Student Worksheet.",
    resources=RES + ["Diode, LED, protective resistor, bulb, battery", "FIOS Chapter 24 Worked Examples (PDF)"],
    support="Give the bias table to fill in.",
    stretch="Sketch the output of a half-wave rectifier from an AC input.",
    misconceptions=["Mixing up forward and reverse bias.", "Forgetting the protective resistor."],
)

L3 = dict(
    title="Experiment 19: the I–V characteristic of a diode",
    spec=X19 or [FLAG],
    intentions=["Measure the current–voltage characteristic of a diode in forward and reverse bias", "Describe and explain the shape of the graph"],
    prior="Lesson 2.",
    starter=[("Forward bias: + to?", "p side"), ("Why a protective resistor?", "To limit the current"), ("1 mA in A?", "10⁻³ A"), ("What is the junction voltage for silicon (approx.)?", "About 0.6–0.7 V")],
    blocks=[
        dict(k="image", t="What to expect", img="ch24_diode.png", m=4, cap="Almost no current until about 0.6 to 0.7 V, then a rapid rise. Almost zero in reverse.", plan="Expected graph."),
        labfrom(19, 38, plan="Experiment 19: groups measure I for increasing V in forward bias, then reverse the diode."),
        dict(k="check", t="Discussion", m=6, qs=[("Why is there almost no current below 0.6 V?", "The voltage has not overcome the junction voltage"),
                                                 ("Why check polarity before switching on?", "To make sure the diode is biased the way you intend"),
                                                 ("Is a diode ohmic?", "No: its I–V graph is not a straight line through the origin")],
             plan="Discussion of results.")],
    exit=[("Describe the forward-bias graph.", "Almost no current, then a rapid rise above about 0.6–0.7 V"), ("Reverse-bias current?", "Almost zero"),
          ("Which meter range for the current?", "mA")],
    homework="Write up Experiment 19.",
    resources=RES + ["Silicon diode, protective resistor (about 100 Ω), variable supply, milliammeter, voltmeter, leads", "FIOS Experiment lab: Experiment 19"],
    support="Give a results table with V and I (mA) columns for both directions.",
    stretch="Use the graph to estimate the diode's resistance at 0.70 V.",
    misconceptions=["Removing the protective resistor."],
    safety="Keep the protective resistor in series at all times.",
)

L4 = dict(
    title="The transistor as a switch",
    spec=[FLAG, SOC],
    intentions=["Describe an npn transistor", "Use Ie = Ic + Ib", "Explain how a small base current switches a larger collector current",
                "Explain temperature- and light-controlled switches", "Describe applications of semiconductors"],
    prior="Lessons 1–3; Chapter 22 (potential divider).",
    starter=[("LDR in the dark: R?", "High"), ("Thermistor warmed: R?", "Low"), ("In a potential divider, the bigger resistor gets?", "The bigger voltage"), ("Forward bias: + to?", "p side")],
    blocks=[
        dict(k="concept", t="The npn transistor", m=5, pts=["A thin, lightly doped p-type base between two thicker, heavily doped n-type pieces: the collector and the emitter",
                                                           "A base–emitter voltage of about 0.6 V is needed for base current to flow",
                                                           "A small base current turns on and controls a much larger collector current (10 to 100 times bigger)"],
             plan="Structure of an npn transistor."),
        dict(k="formula", t="Transistor currents", m=4, f="Ie = Ic + Ib", where=[("Ie", "emitter current", "A"), ("Ic", "collector current", "A"), ("Ib", "base current", "A")],
             pts=["Example: Ib = 0.05 mA, Ic = 4.0 mA: Ie = 4.05 mA; Ic ÷ Ib = 80"], plan="Ie = Ic + Ib."),
        dict(k="concept", t="Sensor switches", m=8, pts=["Temperature switch: thermistor and resistor form a potential divider. As it warms, the thermistor's R falls, the voltage across R rises until base current flows and the bulb lights",
                                                        "Swap them to detect cold (frost alarm)",
                                                        "Light switch: replace the thermistor with an LDR. In the dark the LDR's R rises, its voltage rises, base current flows and the light comes on"],
             plan="Temperature- and light-controlled switches."),
        dict(k="concept", t="Applications", m=4, pts=["Diodes and LEDs: rectifiers, screens, indicator lights, LED lighting", "Transistors in integrated circuits: logic, memory chips, microprocessors",
                                                     "Every smartphone, laptop and phone charger contains semiconductors"],
             plan="Real-world applications."),
        dict(k="check", t="Exam practice", m=27, qs=[("Ib = 0.1 mA, Ic = 6.0 mA. Ie?", "6.1 mA"), ("Ic ÷ Ib for that transistor?", "60"),
                                                     ("Why does the light switch turn on in the dark?", "LDR resistance rises, its voltage rises, base current flows"),
                                                     ("What base–emitter voltage is needed?", "About 0.6 V"), ("Is the base current large?", "No: small; it controls the larger collector current")],
             plan="Exam-style questions; then FIOS Chapter 24 Chapter Test.")],
    exit=[("Write the transistor current equation.", "Ie = Ic + Ib"), ("What does a small base current control?", "A larger collector current"),
          ("Which sensor turns a light on in the dark?", "An LDR")],
    homework="FIOS Chapter 24 Chapter Test.",
    resources=RES + ["Transistor switch kit with LDR and thermistor (if available)", "FIOS Chapter 24 Chapter Test (PDF)"],
    support="Give a flow chart: sensor R changes → voltage changes → base current → collector current.",
    stretch="Explain how to change the temperature at which the switch turns on.",
    misconceptions=["Writing Ie = Ic − Ib.", "Thinking the base current is large."],
)

CH = dict(n=24, title="Semiconductors", spec=[FLAG, SOC] + X19, lessons=[L1, L2, L3, L4])
