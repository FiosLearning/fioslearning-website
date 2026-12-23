"""Chapter 15 worked examples (Waves and Wave Motion)."""
from wedraw import *
import numpy as np

def art():
    f, ax = graph("distance (m)", "displacement (m)", 6.4, 4.0); x = np.linspace(0, 8, 300); ax.plot(x, 0.3 * np.sin(2 * np.pi * x / 4), color=BLUE, lw=3); ax.axhline(0, color=INK, lw=1)
    ax.annotate("", xy=(5, 0.42), xytext=(1, 0.42), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=2)); ax.text(3, 0.46, "λ", color=RED, fontsize=18, ha="center")
    ax.annotate("", xy=(1, 0.3), xytext=(1, 0), arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=2)); ax.text(1.15, 0.12, "A", color=GREEN, fontsize=18); ax.set_ylim(-0.4, 0.55)
    save(f, "we15_wave.png")
    f, ax = graph("time (s)", "displacement", 6.4, 3.6); t = np.linspace(0, 0.06, 300); ax.plot(t, np.sin(2 * np.pi * 50 * t), color=BLUE, lw=3); ax.axhline(0, color=INK, lw=1)
    ax.annotate("", xy=(0.025, 1.15), xytext=(0.005, 1.15), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=2)); ax.text(0.015, 1.22, "T", color=RED, fontsize=18, ha="center"); ax.set_ylim(-1.3, 1.5); ax.set_yticks([])
    save(f, "we15_period.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); x = np.linspace(0.5, 9.5, 400)
    for k in (1, -1): ax.plot(x, 2.5 + k * 1.2 * np.sin(np.pi * (x - 0.5) / 3), color=BLUE, lw=2.5)
    for xn in (0.5, 3.5, 6.5, 9.5): ax.plot(xn, 2.5, "o", color=RED, ms=9)
    dim(ax, 0.5, 0.6, 3.5, 0.6, "0.50 m", off=(0, -0.35)); lbl(ax, 2.0, 4.4, "N", 15, RED); lbl(ax, 5.0, 4.4, "N", 15, RED)
    save(f, "we15_nodes.png")
    f, ax = blank(6.4, 3.4, (0, 10), (0, 4.8)); ax.add_patch(Rectangle((0.6, 1.0), 0.8, 3.0, fc="#888", ec=INK)); lbl(ax, 1.0, 0.5, "mast", 13)
    x = np.linspace(1.5, 9.5, 300); ax.plot(x, 2.5 + 0.6 * np.sin(2 * np.pi * (x - 1.5) / 1.3), color=GREEN, lw=2.5); lbl(ax, 5.5, 4.2, "1.8 GHz", 16, NAVY, bold=True)
    save(f, "we15_phone.png")
    f, ax = blank(6.4, 4.2, (0, 10), (0, 6.4))
    for i, r in enumerate((0.8, 1.7, 2.6, 3.5)):
        cx = 5.0 - 0.45 * (3 - i) + 0.45 * 3 - 1.35; ax.add_patch(Circle((3.0 + 0.5 * i, 3.2), r, fc="none", ec=BLUE, lw=2))
    ax.add_patch(Circle((4.5, 3.2), 0.25, fc=RED)); force(ax, 4.8, 3.2, 6.0, 3.2, None, col=RED); lbl(ax, 8.9, 3.2, "higher f", 15, GREEN); lbl(ax, 0.9, 3.2, "lower f", 15, MUTE)
    save(f, "we15_doppler.png")

WE = [
    dict(L=1, after="Describing a wave", t="Reading a wave graph", img="we15_wave.png",
         q="The graph shows a wave at one instant. Its frequency is 2.0 Hz. Find the amplitude, the wavelength and the speed of the wave.",
         steps=["Amplitude = greatest displacement from the rest position = 0.3 m", "Wavelength = length of one full wave = 4.0 m", "v = fλ = 2.0 × 4.0"], ans="0.3 m; 4.0 m; 8.0 m s⁻¹",
         yt=("A wave has wavelength 0.50 m and frequency 12 Hz. Find its speed.", "v = 12 × 0.50 = 6.0 m s⁻¹")),
    dict(L=1, after="Frequency, period and energy", t="Period and frequency", img="we15_period.png",
         q="The mains supply in Ireland has a frequency of 50 Hz. Find its period. A wave has a period of 0.25 s: find its frequency.",
         steps=["T = 1 ÷ f", "T = 1 ÷ 50 = 0.02 s", "f = 1 ÷ T = 1 ÷ 0.25"], ans="0.02 s; 4 Hz",
         yt=("A buoy bobs up and down 15 times in 60 s. Find the frequency and the period of the waves.", "f = 15 ÷ 60 = 0.25 Hz; T = 4.0 s")),
    dict(L=2, rep="Sound and radio", t="The wave equation", img="we15_phone.png",
         q="(a) A 500 Hz sound has a wavelength of 0.68 m. Find its speed. (b) Find the wavelength of a 100 MHz radio wave (c = 3.0 × 10⁸ m s⁻¹).",
         steps=["v = fλ", "(a) v = 500 × 0.68 = 340 m s⁻¹", "(b) λ = c ÷ f = 3.0 × 10⁸ ÷ 1.0 × 10⁸"], ans="340 m s⁻¹; 3.0 m",
         yt=("A mobile phone signal has a frequency of 1.8 GHz. Find its wavelength.", "λ = 3.0 × 10⁸ ÷ 1.8 × 10⁹ = 0.17 m")),
    dict(L=3, rep="From nodes to speed", t="From nodes to wave speed", img="we15_nodes.png",
         q="Nodes on a vibrating string are 0.50 m apart. The frequency is 60 Hz. Find the speed of the travelling waves that make the stationary wave.",
         steps=["The distance from node to node is half a wavelength", "λ = 2 × 0.50 = 1.0 m", "v = fλ = 60 × 1.0"], ans="60 m s⁻¹",
         yt=("Nodes are 0.20 m apart on a string vibrating at 250 Hz. Find the wave speed.", "λ = 0.40 m; v = 250 × 0.40 = 100 m s⁻¹")),
    dict(L=4, rep="A moving source", t="The Doppler effect", img="we15_doppler.png",
         q="A 500 Hz source moves at 30 m s⁻¹ (speed of sound 340 m s⁻¹). Find the frequency heard as it approaches and as it moves away.",
         steps=["f′ = f c ÷ (c ∓ u): minus when approaching, plus when moving away", "Approaching: f′ = 500 × 340 ÷ (340 − 30) = 548 Hz", "Moving away: f′ = 500 × 340 ÷ (340 + 30) = 459 Hz"],
         ans="548 Hz; 459 Hz", yt=("An ambulance siren of 800 Hz approaches at 20 m s⁻¹ (c = 340 m s⁻¹). What frequency is heard?", "800 × 340 ÷ 320 = 850 Hz")),
    dict(L=0, t="Light from a distant galaxy", img="we15_doppler.png",
         q="A line in the spectrum of a galaxy has a longer wavelength than the same line measured in a laboratory. What does this tell us?",
         steps=["A longer wavelength means a lower frequency: the light is shifted towards the red end (red shift)", "By the Doppler effect, the source must be moving away from us",
                "The bigger the shift, the faster it is moving away"], ans="The galaxy is moving away from us (red shift)",
         yt=("Give one other use of the Doppler effect.", "e.g. speed cameras/radar guns, measuring blood flow, weather radar")),
]
