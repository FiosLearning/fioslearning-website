"""Chapter 12 worked examples (Elasticity and Hooke's Law)."""
from wedraw import *

def spring(ax, x, y1, y2, n=10, w=0.4):
    import numpy as np; ys = np.linspace(y1, y2, 2 * n + 1); xs = [x + (w if i % 2 else -w) if 0 < i < 2 * n else x for i in range(2 * n + 1)]; ax.plot(xs, ys, color=INK, lw=2)

def art():
    f, ax = blank(5.6, 5, (0, 8), (0, 8)); ax.plot([1, 7], [7.5, 7.5], color=INK, lw=4)
    spring(ax, 2.5, 7.5, 4.5); spring(ax, 5.5, 7.5, 3.5); block(ax, 4.9, 2.4, 1.2, 1.1, "0.50 kg", fc="#FFF6DA", ec=GOLD, size=11)
    ax.plot([1.5, 6.8], [4.5, 4.5], color=MUTE, ls="--"); dim(ax, 7.0, 4.5, 7.0, 3.5, "0.10 m", off=(0.2, 0)); ax.texts[-1].set_ha("left")
    save(f, "we12_k.png")
    f, ax = graph("extension (m)", "force (N)", 6, 4.3); ax.plot([0, 0.05], [0, 10], color=BLUE, lw=3); ax.fill_between([0, 0.05], [0, 10], color="#BFD3EA")
    ax.text(0.033, 3, "energy = area\n= ½Fs", fontsize=14, color=NAVY, ha="center"); ax.set_xlim(0, 0.06); ax.set_ylim(0, 12)
    save(f, "we12_energy.png")
    f, ax = blank(7, 3, (0, 10), (0, 4)); ground(ax, 0.3, 9.7, 1.0); ax.plot([0.5, 0.5], [1, 3], color=INK, lw=4)
    import numpy as np; xs = np.linspace(0.5, 4.6, 21); ax.plot(xs, [1.6 + (0.3 if i % 2 else -0.3) * (0 < i < 20) for i in range(21)], color=INK, lw=2)
    block(ax, 4.6, 1.0, 1.3, 1.2, "0.50 kg", fc="#FFF6DA", ec=GOLD, size=11); ax.plot([4.1, 4.1], [0.6, 2.8], color=MUTE, ls="--"); lbl(ax, 4.1, 3.2, "O", 15)
    dim(ax, 4.1, 0.5, 4.6, 0.5, "", off=(0, 0)); lbl(ax, 6.8, 0.55, "pulled 0.050 m", 14); force(ax, 6.2, 1.6, 7.6, 1.6, None, col=MUTE)
    save(f, "we12_osc.png")
    f, ax = graph("extension (cm)", "force (N)", 6, 4.3); xs = [0, 2, 4, 6, 8]; ys = [0, 1, 2, 3, 4]; ax.plot(xs, ys, "o-", color=BLUE, lw=2.5, ms=8); ax.set_xlim(0, 9); ax.set_ylim(0, 4.6)
    save(f, "we12_graph.png")
    f, ax = blank(5.6, 5, (0, 8), (0, 8)); ax.plot([2, 6], [7.5, 7.5], color=INK, lw=4); spring(ax, 4, 7.5, 3.5, n=12); ax.add_patch(Circle((4, 2.9), 0.6, fc=RED, ec=INK)); lbl(ax, 4, 1.6, "bungee: k = 80 N m⁻¹", 14)
    save(f, "we12_bungee.png")

WE = [
    dict(L=1, rep="Finding k", t="Finding the spring constant", img="we12_k.png",
         q="Hanging a 0.50 kg mass on a spring stretches it by 0.10 m. Find the spring constant k. What force would stretch a 200 N m⁻¹ spring by 0.050 m?",
         steps=["Force = weight = mg = 0.50 × 9.8 = 4.9 N", "Hooke's law: F = ks, so k = F ÷ s = 4.9 ÷ 0.10 = 49 N m⁻¹", "Second spring: F = ks = 200 × 0.050"], ans="k = 49 N m⁻¹; 10 N",
         yt=("A 6.0 N force stretches a spring by 0.040 m. Find k, and the extension for a 9.0 N force.", "k = 6.0 ÷ 0.040 = 150 N m⁻¹; s = 9.0 ÷ 150 = 0.060 m")),
    dict(L=0, t="k from a graph", img="we12_graph.png",
         q="A student's results give a straight-line graph of force against extension through (0 cm, 0 N) and (8.0 cm, 4.0 N). Find k in N m⁻¹.",
         steps=["k = slope = force ÷ extension", "Convert to metres: 8.0 cm = 0.080 m", "k = 4.0 ÷ 0.080"], ans="k = 50 N m⁻¹",
         yt=("A force–extension graph passes through (0.15 m, 6.0 N). Find k.", "k = 6.0 ÷ 0.15 = 40 N m⁻¹")),
    dict(L=2, rep="Energy stored", t="Energy stored in a spring", img="we12_energy.png", hl=True,
         q="A spring with k = 200 N m⁻¹ is stretched by 0.050 m. How much energy does it store?",
         steps=["Elastic potential energy = ½ks²", "= ½ × 200 × 0.050²", "= 100 × 0.0025"], ans="0.25 J",
         yt=("A spring with k = 500 N m⁻¹ is compressed by 0.040 m. Find the energy stored.", "½ × 500 × 0.040² = 0.40 J")),
    dict(L=2, rep="Maximum speed", t="Maximum speed of an oscillating mass", img="we12_osc.png", hl=True,
         q="A 0.50 kg mass on a spring (k = 200 N m⁻¹) is pulled 0.050 m from O and released on a frictionless surface. Find its maximum speed.",
         steps=["Energy stored = ½ × 200 × 0.050² = 0.25 J", "At O the spring is unstretched: all the energy is kinetic", "½ × 0.50 × v² = 0.25, so v² = 1.0"], ans="v = 1.0 m s⁻¹",
         yt=("A 2.0 kg mass on a spring stores 1.0 J at full stretch. Find its maximum speed.", "½ × 2.0 × v² = 1.0; v = 1.0 m s⁻¹")),
    dict(L=0, t="A bungee cord", img="we12_bungee.png", hl=True,
         q="A model bungee cord (k = 80 N m⁻¹) stretches by 0.50 m at the lowest point of a toy's fall. Find the force in the cord and the energy it stores there.",
         steps=["F = ks = 80 × 0.50 = 40 N", "Energy = ½ks² = ½ × 80 × 0.50²", "= 40 × 0.25 = 10 J"], ans="40 N; 10 J",
         yt=("The cord stretches only 0.25 m for a lighter toy. Find the energy stored.", "½ × 80 × 0.25² = 2.5 J (half the stretch, a quarter of the energy)")),
    dict(L=0, t="Will it obey Hooke's law?", img="we12_graph.png",
         q="A spring of k = 50 N m⁻¹ has an elastic limit at 6.0 N. A student hangs 4.0 N, then 8.0 N, on it. Predict the extension each time.",
         steps=["4.0 N is below the elastic limit: s = F ÷ k = 4.0 ÷ 50 = 0.080 m", "8.0 N is above the elastic limit, so Hooke's law no longer applies", "The extension will be more than 0.16 m and the spring will not return to its original length"],
         ans="0.080 m; above the limit we cannot use F = ks, and the spring is permanently stretched",
         yt=("Define the elastic limit.", "The largest force a material can take and still return to its original shape when the force is removed")),
]
