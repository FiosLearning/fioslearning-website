"""Chapter 13 worked examples (Temperature and Thermometers)."""
from wedraw import *

def thermo(ax, x, lo, hi, val, lab):
    ax.add_patch(FancyBboxPatch((x - 0.25, 1.4), 0.5, 5.4, boxstyle="round,pad=0,rounding_size=0.25", fc="white", ec=INK, lw=2))
    ax.add_patch(Circle((x, 1.2), 0.5, fc=RED, ec=INK, lw=2)); ax.add_patch(Rectangle((x - 0.12, 1.3), 0.24, val, fc=RED, ec="none"))
    lbl(ax, x, 0.25, lab, 14)

def art():
    f, ax = blank(6.4, 4.6, (0, 10), (0, 7.4))
    for x, h, t in ((1.6, 0.7, "0 °C: 2.0 cm"), (5.0, 3.3, "? °C: 9.0 cm"), (8.4, 5.2, "100 °C: 22.0 cm")): thermo(ax, x, 0, 0, h, t)
    save(f, "we13_interp.png")
    f, ax = blank(6.4, 4, (0, 10), (0, 6))
    for i, (c, k) in enumerate((("−273 °C", "0 K"), ("0 °C", "273 K"), ("37 °C", "310 K"), ("100 °C", "373 K"))):
        y = 5.0 - i * 1.3; box(ax, 0.8, y - 0.45, 3.4, 0.9, c, fc=SOFT, size=16, bold=True); arrow(ax, 4.4, y, 5.6, y, col=GREEN); box(ax, 5.8, y - 0.45, 3.4, 0.9, k, fc="#E3F1E8", ec=GREEN, size=16, bold=True)
    save(f, "we13_kelvin.png")
    f, ax = graph("temperature (°C)", "resistance (Ω)", 6, 4.3); ax.plot([0, 100], [100, 138.5], color=BLUE, lw=3); ax.plot([0, 51.9, 51.9], [120, 120, 96], color=RED, ls="--", lw=2)
    ax.text(3, 121, "120 Ω", color=RED, fontsize=14); ax.set_xlim(0, 105); ax.set_ylim(96, 142)
    save(f, "we13_rtd.png")
    f, ax = graph("temperature (°C)", "reading (arbitrary units)", 6, 4.3); import numpy as np; t = np.linspace(0, 100, 50)
    ax.plot(t, t, color=BLUE, lw=3, label="thermometer A (linear)"); ax.plot(t, 100 * (t / 100) ** 1.4, color=RED, lw=3, label="thermometer B"); ax.legend(fontsize=12, loc="upper left")
    ax.text(55, 20, "agree only at\nthe fixed points", fontsize=13, color=INK)
    save(f, "we13_disagree.png")

WE = [
    dict(L=1, after="Converting", t="Celsius and kelvin", img="we13_kelvin.png",
         q="Convert (a) 37 °C (body temperature) to kelvin, (b) 77 K (liquid nitrogen) to °C. (c) Water warms from 15 °C to 40 °C: what is the temperature rise in kelvin?",
         steps=["T(K) = θ(°C) + 273", "(a) 37 + 273 = 310 K", "(b) 77 − 273 = −196 °C", "(c) A change of 1 °C equals a change of 1 K: 40 − 15 = 25 K"], ans="310 K; −196 °C; 25 K",
         yt=("Convert 300 K to °C, and −40 °C to K.", "27 °C; 233 K")),
    dict(L=1, after="Thermometric property", t="Using a thermometric property", img="we13_interp.png",
         q="A liquid column is 2.0 cm long at 0 °C and 22.0 cm at 100 °C. In warm water it is 9.0 cm. Assuming the length changes uniformly, find the temperature.",
         steps=["Length change from 0 °C to 100 °C = 22.0 − 2.0 = 20.0 cm", "Length change from 0 °C to the unknown = 9.0 − 2.0 = 7.0 cm", "θ = (7.0 ÷ 20.0) × 100"], ans="35 °C",
         yt=("The column is 17.0 cm long. Find the temperature.", "(15.0 ÷ 20.0) × 100 = 75 °C")),
    dict(L=0, t="A resistance thermometer", img="we13_rtd.png",
         q="A platinum resistance thermometer reads 100 Ω at 0 °C and 138.5 Ω at 100 °C. Its reading in a liquid is 120 Ω. Assuming a linear change, find the temperature.",
         steps=["Change from 0 °C to 100 °C = 38.5 Ω", "Change from 0 °C to the unknown = 120 − 100 = 20 Ω", "θ = (20 ÷ 38.5) × 100"], ans="51.9 °C (about 52 °C)",
         yt=("A thermocouple gives 0 mV at 0 °C and 4.1 mV at 100 °C. It reads 1.6 mV. Find the temperature (assume linear).", "(1.6 ÷ 4.1) × 100 = 39 °C")),
    dict(L=0, t="Why do two thermometers disagree?", img="we13_disagree.png",
         q="Two thermometers, using different thermometric properties, are both calibrated at 0 °C and 100 °C. At 50 °C they give different readings. Explain why.",
         steps=["Each is marked so that it reads correctly at the two fixed points", "Between them we assume each property changes uniformly (linearly) with temperature",
                "Different properties do not change in exactly the same way", "So away from the fixed points the readings differ"], ans="Their properties vary differently with temperature; they agree only at the calibration points",
         yt=("What is a thermometric property? Give two examples.", "A property that changes measurably with temperature, e.g. length of a liquid column, resistance, emf of a thermocouple")),
    dict(L=0, t="Kelvin and absolute zero", img="we13_kelvin.png",
         q="A gas is cooled from 27 °C. By how many kelvin can its temperature fall before it reaches absolute zero?",
         steps=["27 °C = 27 + 273 = 300 K", "Absolute zero is 0 K, the lowest possible temperature", "Possible fall = 300 − 0"], ans="300 K",
         yt=("The surface of the Sun is about 5800 K. Find this in °C.", "5800 − 273 = 5527 °C (about 5500 °C)")),
    dict(L=0, t="Calibrating a thermistor", img="we13_interp.png",
         q="A thermistor's resistance is measured at known temperatures and a calibration graph is drawn. In a beaker of water it reads 2.2 kΩ, which the graph shows is 40 °C. Why can't we use a straight line between 0 °C and 100 °C?",
         steps=["A thermistor's resistance does not change uniformly with temperature (it is not linear)", "So a straight line between two fixed points would give wrong readings in between",
                "We read the temperature from a calibration curve made against a standard thermometer"], ans="Its resistance changes non-linearly, so a calibration curve is needed",
         yt=("How does the resistance of a thermistor change as it warms up?", "It falls (the resistance decreases as temperature rises)")),
]
