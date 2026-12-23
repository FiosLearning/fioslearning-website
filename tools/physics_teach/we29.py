"""Chapter 29 worked examples (The Atom, the Nucleus and Radioactivity)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def art():
    f, ax = blank(6.0, 4.4, (0, 10), (0, 7)); levels = [(-13.6, "n = 1"), (-3.40, "n = 2"), (-1.51, "n = 3"), (-0.85, "n = 4")]
    ys = {-13.6: 0.8, -3.40: 3.8, -1.51: 5.2, -0.85: 6.0}
    for e, n in levels: ax.plot([2, 7], [ys[e], ys[e]], color=NAVY, lw=2.4); lbl(ax, 1.2, ys[e], n, 13); lbl(ax, 8.3, ys[e], f"{e} eV", 13)
    arrow(ax, 4.5, 5.2, 4.5, 3.85, col=RED, lw=3); x = np.linspace(5.0, 6.6, 100); ax.plot(x, 4.5 + 0.2 * np.sin((x - 5) * 12), color=RED, lw=2); save(f, "we29_bohr.png")
    f, ax = blank(6.4, 3.4, (0, 10), (0, 4.6)); ax.add_patch(Circle((2.2, 2.3), 1.0, fc="#F2C6A0", ec=INK)); lbl(ax, 2.2, 2.3, "²¹⁰₈₄Po", 15, INK, bold=True); arrow(ax, 3.4, 2.3, 5.2, 2.3, col=INK, lw=2.4)
    ax.add_patch(Circle((6.6, 2.3), 0.9, fc="#C9D7E8", ec=INK)); lbl(ax, 6.6, 2.3, "?", 18, RED, bold=True); ax.add_patch(Circle((8.8, 3.2), 0.4, fc=RED, ec=INK)); lbl(ax, 8.8, 3.9, "α = ⁴₂He", 13, RED); save(f, "we29_alpha.png")
    f, ax = blank(6.4, 3.4, (0, 10), (0, 4.6)); ax.add_patch(Circle((2.2, 2.3), 1.0, fc="#F2C6A0", ec=INK)); lbl(ax, 2.2, 2.3, "¹⁴₆C", 16, INK, bold=True); arrow(ax, 3.4, 2.3, 5.2, 2.3, col=INK, lw=2.4)
    ax.add_patch(Circle((6.6, 2.3), 0.9, fc="#C9D7E8", ec=INK)); lbl(ax, 6.6, 2.3, "?", 18, RED, bold=True); ax.add_patch(Circle((8.8, 3.2), 0.25, fc=BLUE, ec=INK)); lbl(ax, 8.8, 3.9, "β = ⁰₋₁e", 13, BLUE); save(f, "we29_beta.png")
    f, ax = graph("time (days)", "mass left (g)", 6, 4.2); t = np.linspace(0, 20, 200); ax.plot(t, 80 * 0.5 ** (t / 5), color=BLUE, lw=3)
    for d, m in ((5, 40), (10, 20), (15, 10)): ax.plot([d, d, 0], [0, m, m], "--", color=RED, lw=1.4)
    ax.set_xlim(0, 20); ax.set_ylim(0, 85); save(f, "we29_half.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(Circle((6, 2.8), 0.25, fc=RED)); [ax.plot(np.linspace(0.6, 5.0, 2), [y, y], color=GOLD, lw=1.5) for y in (1.4, 2.0, 3.6, 4.2)]
    ax.plot([0.6, 5.9], [2.8, 2.8], color=GOLD, lw=1.5); arrow(ax, 5.9, 2.8, 1.2, 2.95, col=GOLD, lw=1.5); arrow(ax, 4.6, 3.6, 8.6, 5.0, col=GOLD, lw=1.5); arrow(ax, 4.6, 2.0, 8.6, 0.6, col=GOLD, lw=1.5)
    lbl(ax, 3, 5.0, "alpha particles", 14, GOLD); lbl(ax, 7.4, 2.8, "nucleus", 13, RED); save(f, "we29_ruth.png")

WE = [
    dict(L=1, after="Observations and explanations", t="Explaining Rutherford's results", img="we29_ruth.png",
         q="In Rutherford's experiment most alpha particles went straight through gold foil, a few were deflected, and about 1 in 8000 bounced back. What did each result show?",
         steps=["Most went straight through: the atom is mostly empty space", "Some were deflected: the nucleus is positively charged", "A few bounced back: the nucleus is tiny and contains almost all the mass"], ans="A tiny, dense, positive nucleus with mostly empty space around it",
         yt=("Why was the plum pudding model rejected?", "It could not explain alpha particles bouncing back")),
    dict(L=2, rep="HL: a hydrogen line", t="A line in the hydrogen spectrum", img="we29_bohr.png", hl=True, m=6,
         q="An electron falls from −1.51 eV (n = 3) to −3.40 eV (n = 2). Find the frequency and wavelength of the photon emitted.",
         steps=["ΔE = 3.40 − 1.51 = 1.89 eV = 1.89 × 1.6 × 10⁻¹⁹ = 3.02 × 10⁻¹⁹ J", "f = ΔE ÷ h = 3.02 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴ = 4.56 × 10¹⁴ Hz", "λ = c ÷ f = 3.0 × 10⁸ ÷ 4.56 × 10¹⁴"],
         ans="4.56 × 10¹⁴ Hz; 6.58 × 10⁻⁷ m (red light)", yt=("Why does each element have its own line spectrum?", "Each element has its own set of energy levels")),
    dict(L=4, rep="Completing a decay equation", t="An alpha decay equation", img="we29_alpha.png",
         q="²¹⁰₈₄Po emits an alpha particle. Find the mass number and atomic number of the daughter nucleus.", steps=["An α particle is ⁴₂He", "Mass number: 210 − 4 = 206", "Atomic number: 84 − 2 = 82"],
         ans="²⁰⁶₈₂Pb (Z = 82 is lead)", yt=("²²⁶₈₈Ra emits an α particle. Find the daughter.", "²²²₈₆Rn (radon)")),
    dict(L=4, after="An alpha decay equation", t="A beta decay equation", img="we29_beta.png",
         q="Carbon-14 (¹⁴₆C) decays by beta emission. Find the daughter nucleus.",
         steps=["A β particle is an electron, ⁰₋₁e", "A neutron turns into a proton: mass number stays 14", "Atomic number: 6 + 1 = 7"], ans="¹⁴₇N (nitrogen)",
         yt=("What happens to the mass and atomic numbers in gamma emission?", "Neither changes")),
    dict(L=5, after="Half-life", t="Using the half-life", img="we29_half.png",
         q="A sample contains 80 g of a radioisotope with a half-life of 5 days. How much is left after 15 days?",
         steps=["Number of half-lives = 15 ÷ 5 = 3", "80 → 40 → 20 → 10"], ans="10 g",
         yt=("The activity of a source falls from 800 Bq to 100 Bq in 12 hours. Find the half-life.", "800 → 400 → 200 → 100 is 3 half-lives, so 4 hours")),
    dict(L=5, after="HL: law of radioactive decay", t="Decay constant and activity", img="we29_half.png", hl=True,
         q="Carbon-14 has a half-life of 5730 years (1.81 × 10¹¹ s). Find its decay constant, and the activity of a sample containing 6.0 × 10¹⁴ carbon-14 nuclei.",
         steps=["λ = ln 2 ÷ T½ = 0.693 ÷ 1.81 × 10¹¹", "λ = 3.83 × 10⁻¹² s⁻¹", "A = λN = 3.83 × 10⁻¹² × 6.0 × 10¹⁴"], ans="3.83 × 10⁻¹² s⁻¹; 2.3 × 10³ Bq",
         yt=("A source has λ = 0.0231 s⁻¹. Find its half-life.", "0.693 ÷ 0.0231 = 30 s")),
]
