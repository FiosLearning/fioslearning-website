"""Chapter 27 worked examples (Electromagnetic Induction)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def coil(ax, x, y, n=7, w=0.45, h=1.8, col=ORANGE):
    for i in range(n): ax.add_patch(Arc((x + i * w, y), 0.4, h, theta1=-90, theta2=90, color=col, lw=2.2))

def art():
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); coil(ax, 4.6, 2.7); ax.add_patch(Rectangle((0.6, 2.3), 1.4, 0.8, fc=RED, ec=INK)); ax.add_patch(Rectangle((2.0, 2.3), 1.4, 0.8, fc=BLUE, ec=INK))
    lbl(ax, 3.1, 2.7, "N", 15, "white", bold=True); lbl(ax, 1.3, 2.7, "S", 15, "white", bold=True); arrow(ax, 1.4, 3.8, 3.6, 3.8, col=GREEN, lw=3); lbl(ax, 2.5, 4.4, "pushed in", 13, GREEN)
    lbl(ax, 6.0, 4.4, "200 turns", 14, NAVY); lbl(ax, 5.8, 0.9, "left end: N or S?", 14, RED); save(f, "we27_lenz.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(Rectangle((3, 1.2), 4, 3, fc="none", ec=ORANGE, lw=4))
    for x in np.arange(2.2, 8, 0.9):
        for y in np.arange(0.7, 5, 0.85): ax.plot(x, y, "x", color=BLUE, ms=7, mew=1.6)
    lbl(ax, 5, 5.25, "B = 0.40 T at right angles to the coil", 13, BLUE); lbl(ax, 5, 2.7, "A = 0.050 m²", 15, NAVY, bold=True, bg="white"); save(f, "we27_flux.png")
    f, ax = graph("time (ms)", "voltage (V)", 6, 4.0); t = np.linspace(0, 40, 300); ax.plot(t, 325 * np.sin(2 * np.pi * t / 20), color=BLUE, lw=2.6); ax.axhline(0, color=GREY, lw=1)
    ax.axhline(325, color=RED, ls="--", lw=1.4); ax.axhline(230, color=GREEN, ls="--", lw=1.4); ax.text(41, 325, "V₀", color=RED, fontsize=14, va="center"); ax.text(41, 230, "Vrms", color=GREEN, fontsize=14, va="center")
    save(f, "we27_ac.png")
    for name, p, s, vp in (("we27_down.png", "1000 turns", "50 turns", "230 V"), ("we27_up.png", "50 turns", "1000 turns", "12 V AC")):
        f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(Rectangle((3.3, 0.8), 3.4, 4.0, fc="none", ec="#7A8794", lw=14)); coil(ax, 2.95, 2.8, n=5, w=0.12, h=2.0, col=RED); coil(ax, 6.45, 2.8, n=5, w=0.12, h=2.0, col=BLUE)
        lbl(ax, 1.5, 3.6, "primary\n" + p, 13, RED); lbl(ax, 1.5, 1.8, vp, 14, RED, bold=True); lbl(ax, 8.6, 3.6, "secondary\n" + s, 13, BLUE); lbl(ax, 8.6, 1.8, "V = ?", 14, BLUE, bold=True); save(f, name)
    f, ax = blank(6.6, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((0.4, 1.2), 1.4, 2.4, fc="#888", ec=INK)); ax.plot([1.8, 8.2], [3.2, 3.2], color=INK, lw=2); ax.plot([1.8, 8.2], [1.6, 1.6], color=INK, lw=2)
    ax.add_patch(Polygon([[8.2, 1.0], [9.6, 1.0], [9.6, 3.0], [8.9, 3.8], [8.2, 3.0]], fc="#DDE7F3", ec=NAVY)); lbl(ax, 5, 3.8, "10 MW sent; wires 5.0 Ω", 14, NAVY); lbl(ax, 5, 0.8, "200 kV or 20 kV?", 14, RED)
    save(f, "we27_grid.png")

WE = [
    dict(L=2, after="HL: magnetic flux", t="Magnetic flux through a coil", img="we27_flux.png", hl=True,
         q="A coil of area 0.050 m² is at right angles to a field of 0.40 T. Find the flux through it.", steps=["Φ = BA", "Φ = 0.40 × 0.050"], ans="0.020 Wb",
         yt=("The field is switched off in 0.10 s. The coil has 50 turns. Find the average emf.", "E = NΔΦ ÷ Δt = 50 × 0.020 ÷ 0.10 = 10 V")),
    dict(L=2, rep="HL: induced emf", t="Size of an induced emf", img="we27_lenz.png", hl=True,
         q="A 200-turn coil: the flux through it changes from 0 to 4.0 × 10⁻³ Wb in 0.020 s. Find the size of the induced emf.", steps=["E = N ΔΦ ÷ Δt", "E = 200 × 4.0 × 10⁻³ ÷ 0.020"], ans="40 V",
         yt=("The magnet is moved twice as fast. What is the emf?", "80 V (half the time, double the rate of change)")),
    dict(L=2, after="HL: Lenz's law", t="Using Lenz's law", img="we27_lenz.png", hl=True,
         q="The N pole of a magnet is pushed into the left end of a coil. Is that end of the coil a N or a S pole while the magnet moves? Explain.",
         steps=["Lenz's law: the induced current opposes the change causing it", "The change is the N pole coming closer", "To oppose it, the coil repels the magnet"], ans="A N pole",
         yt=("Which pole is the left end when the magnet is pulled out?", "S: it attracts the magnet, opposing it leaving")),
    dict(L=3, rep="HL: mains and power", t="Peak and rms values", img="we27_ac.png", hl=True,
         q="(a) Mains is 230 V rms. Find the peak voltage. (b) An rms current of 3.0 A flows in 6.0 Ω. Find the average power.",
         steps=["(a) V₀ = Vrms × √2 = 230 × 1.414", "= 325 V", "(b) P = Irms² R = 3.0² × 6.0"], ans="325 V; 54 W",
         yt=("An AC supply has a peak current of 5.0 A. Find the rms current.", "5.0 ÷ √2 = 3.5 A")),
    dict(L=4, rep="Step-down transformer", t="A step-down transformer", img="we27_down.png", m=6,
         q="A transformer has 1000 primary and 50 secondary turns, with 230 V on the primary. Find Vs. If Is = 2.0 A, find Ip (ideal).",
         steps=["Vs ÷ Vp = Ns ÷ Np", "Vs = 230 × 50 ÷ 1000 = 11.5 V", "Ideal: power in = power out, so Vp Ip = Vs Is", "Ip = 11.5 × 2.0 ÷ 230"], ans="11.5 V; 0.10 A",
         yt=("Why does a transformer not work on DC?", "DC gives no changing flux, so no emf is induced in the secondary")),
    dict(L=4, after="A step-down transformer", t="A step-up transformer", img="we27_up.png",
         q="A transformer has 50 turns on the primary and 1000 on the secondary. 12 V AC is put across the primary. Find the secondary voltage.",
         steps=["Vs ÷ Vp = Ns ÷ Np", "Vs = 12 × 1000 ÷ 50"], ans="240 V",
         yt=("How many secondary turns are needed to get 6.0 V from 230 V with 920 primary turns?", "Ns = 920 × 6.0 ÷ 230 = 24 turns")),
    dict(L=5, rep="Why high voltage?", t="Why high voltage?", img="we27_grid.png",
         q="10 MW is sent through wires of total resistance 5.0 Ω. Compare the losses at 200 kV and at 20 kV.",
         steps=["200 kV: I = P ÷ V = 10 × 10⁶ ÷ 200 × 10³ = 50 A", "Loss = I²R = 50² × 5.0 = 12.5 kW", "20 kV: I = 500 A; loss = 500² × 5.0 = 1.25 MW", "1.25 MW ÷ 12.5 kW = 100"],
         ans="The loss at 20 kV is 100 times bigger", yt=("What fraction of the 10 MW is lost at 20 kV?", "1.25 ÷ 10 = 12.5 %")),
]
