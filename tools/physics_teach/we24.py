"""Chapter 24 worked examples (Semiconductors)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def art():
    f, ax = graph("temperature (°C)", "resistance (kΩ)", 6, 4.2); import numpy as np; t = np.linspace(0, 100, 50); ax.plot(t, 12 * np.exp(-t / 35), color=BLUE, lw=3)
    ax.plot([50, 50, 0], [0, 12 * np.exp(-50 / 35), 12 * np.exp(-50 / 35)], "--", color=RED, lw=1.8); ax.set_xlim(0, 100); ax.set_ylim(0, 13)
    save(f, "we24_therm.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.4)); cc.wire(ax, [(1, 4.2), (9, 4.2), (9, 1.2), (1, 1.2), (1, 4.2)]); cc.cell(ax, 1, 2.7, vertical=True); lbl(ax, 0.3, 2.7, "9.0 V", 14)
    cc.resistor(ax, 5, 4.2, label="R = ?"); ax.add_patch(Polygon([[8.6, 3.1], [9.4, 3.1], [9.0, 2.4]], fc="white", ec=INK, lw=2, zorder=4)); ax.plot([8.6, 9.4], [2.35, 2.35], color=INK, lw=2.4, zorder=4)
    lbl(ax, 7.6, 2.7, "LED\n2.0 V\n20 mA", 13, RED); save(f, "we24_led.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); import numpy as np; x = np.linspace(0.5, 9.5, 300); y = np.sin((x - 0.5) * 2 * np.pi / 3)
    ax.plot(x, 4.2 + 0.9 * y, color=BLUE, lw=2.4); lbl(ax, 5, 5.4, "input (AC)", 14, BLUE); ax.plot(x, 1.2 + 0.9 * np.clip(y, 0, None), color=RED, lw=2.4); lbl(ax, 5, 2.6, "output after one diode", 14, RED)
    ax.plot([0.5, 9.5], [1.2, 1.2], color=GREY, lw=1); ax.plot([0.5, 9.5], [4.2, 4.2], color=GREY, lw=1); save(f, "we24_rect.png")
    f, ax = blank(6.0, 4.2, (0, 8), (0, 6.6)); ax.add_patch(Circle((4, 3.3), 1.3, fc="none", ec=INK, lw=2)); ax.plot([3.4, 3.4], [2.6, 4.0], color=INK, lw=4)
    ax.plot([1.0, 3.4], [3.3, 3.3], color=INK, lw=2); ax.plot([3.4, 4.6, 4.6], [3.6, 4.4, 6.2], color=INK, lw=2); ax.plot([3.4, 4.6, 4.6], [3.0, 2.2, 0.4], color=INK, lw=2)
    arrow(ax, 4.0, 2.55, 4.5, 2.25, col=INK); lbl(ax, 1.6, 3.8, "base\n0.050 mA", 13, BLUE); lbl(ax, 6.2, 5.6, "collector\n5.0 mA", 13, BLUE); lbl(ax, 6.2, 1.0, "emitter\nI = ?", 13, RED)
    save(f, "we24_trans.png")
    f, ax = blank(5.6, 4.6, (0, 8), (0, 7.4)); cc.wire(ax, [(2, 0.8), (2, 6.6)]); cc.resistor(ax, 2, 5.2, vertical=True, label="10 kΩ"); ax.add_patch(Rectangle((1.75, 1.6), 0.5, 1.4, fc="white", ec=INK, lw=2, zorder=4))
    ax.add_patch(Circle((2, 2.3), 0.55, fc="none", ec=INK, lw=1.5, zorder=5)); lbl(ax, 0.9, 2.3, "LDR", 14); cc.wire(ax, [(2, 3.8), (5.2, 3.8)]); lbl(ax, 6.2, 3.8, "to transistor\nbase", 13, RED)
    lbl(ax, 2, 7.0, "+6 V", 14); lbl(ax, 2, 0.4, "0 V", 14); save(f, "we24_ldr.png")
    f, ax = blank(6.4, 3.4, (0, 10), (0, 4.6)); ax.add_patch(Rectangle((1, 1.2), 4, 2.2, fc="#F6D2D2", ec=INK, lw=2)); ax.add_patch(Rectangle((5, 1.2), 4, 2.2, fc="#D3E2F4", ec=INK, lw=2))
    lbl(ax, 3, 2.3, "p-type", 16, RED, bold=True); lbl(ax, 7, 2.3, "n-type", 16, BLUE, bold=True); lbl(ax, 1, 3.9, "+", 22, RED, bold=True); lbl(ax, 9, 3.9, "−", 22, BLUE, bold=True); lbl(ax, 5, 0.6, "which way is it biased?", 14)
    save(f, "we24_bias.png")

WE = [
    dict(L=1, after="Thermistors and LDRs", t="Reading a thermistor graph", img="we24_therm.png",
         q="The graph shows how a thermistor's resistance changes with temperature. Find its resistance at 50 °C, and say what happens to the current through it as it warms up (fixed p.d.).",
         steps=["Go up from 50 °C to the curve, then across to the resistance axis", "R ≈ 2.9 kΩ", "As temperature rises the resistance falls (more free charge carriers)", "So I = V ÷ R gets bigger"],
         ans="About 2.9 kΩ; the current increases", yt=("What happens to the resistance of an LDR as light gets brighter?", "It falls")),
    dict(L=2, after="Forward and reverse bias", t="Forward or reverse bias?", img="we24_bias.png",
         q="The p-side of a p-n junction is joined to the positive terminal of a battery. Is the junction forward or reverse biased, and does it conduct? Explain.",
         steps=["p to positive is forward bias", "Holes and electrons are pushed towards the junction", "The depletion layer gets thinner", "Above about 0.6 V (silicon) the junction conducts"], ans="Forward biased; it conducts",
         yt=("What happens when the battery is reversed?", "Reverse bias: the depletion layer widens and almost no current flows")),
    dict(L=2, after="LEDs", t="Series resistor for an LED", img="we24_led.png",
         q="An LED needs 2.0 V and 20 mA. It is run from a 9.0 V battery. Find the resistance of the series resistor.",
         steps=["p.d. across the resistor = 9.0 − 2.0 = 7.0 V", "Current is the same in series: 20 mA = 0.020 A", "R = V ÷ I = 7.0 ÷ 0.020"], ans="350 Ω",
         yt=("Why does an LED need a series resistor?", "To limit the current; too much current would destroy the LED")),
    dict(L=2, after="Rectification", t="Half-wave rectification", img="we24_rect.png",
         q="An AC supply is connected to a resistor through a single diode. Describe and explain the output.",
         steps=["The diode conducts only when it is forward biased", "Positive half-cycles pass through", "Negative half-cycles are blocked (reverse bias)"], ans="Only the positive half-cycles appear: pulses of DC",
         yt=("What is this process called?", "Rectification (half-wave)")),
    dict(L=4, after="Transistor currents", t="Transistor currents", img="we24_trans.png",
         q="A base current of 0.050 mA gives a collector current of 5.0 mA. Find the emitter current and the current gain.",
         steps=["Emitter current = base current + collector current", "Ie = 0.050 + 5.0 = 5.05 mA", "Current gain = Ic ÷ Ib = 5.0 ÷ 0.050"], ans="5.05 mA; gain = 100",
         yt=("With the same gain, what collector current does a base current of 0.020 mA give?", "100 × 0.020 = 2.0 mA")),
    dict(L=4, after="Sensor switches", t="A light-operated switch", img="we24_ldr.png",
         q="An LDR and a 10 kΩ resistor form a potential divider feeding a transistor's base, as shown. Explain why the transistor switches on when it gets dark.",
         steps=["In the dark the LDR's resistance rises", "The LDR then takes a bigger share of the 6 V", "The base voltage rises above about 0.6 V", "Base current flows, so the transistor switches on"], ans="Dark: LDR resistance up, base voltage up, transistor on",
         yt=("How would you make it switch on when it gets hot?", "Replace the LDR with a thermistor and swap it with the fixed resistor")),
]
