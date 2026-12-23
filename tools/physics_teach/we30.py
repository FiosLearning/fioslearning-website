"""Chapter 30 worked examples (Fission, Fusion and Nuclear Energy)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def nuc(ax, x, y, r, t, fc="#F2C6A0", size=14): ax.add_patch(Circle((x, y), r, fc=fc, ec=INK)); lbl(ax, x, y, t, size, INK, bold=True)

def art():
    f, ax = blank(6.6, 3.6, (0, 11), (0, 5)); ax.plot(0.6, 2.5, "o", color=BLUE, ms=10); arrow(ax, 0.9, 2.5, 2.2, 2.5, col=BLUE); nuc(ax, 3.2, 2.5, 0.95, "²³⁵U")
    arrow(ax, 4.3, 2.9, 6.2, 3.7, col=INK); arrow(ax, 4.3, 2.1, 6.2, 1.3, col=INK); nuc(ax, 7.0, 3.9, 0.75, "¹⁴¹Ba", size=12); nuc(ax, 7.0, 1.1, 0.7, "⁹²Kr", size=12)
    for y in (2.0, 2.6, 3.2): ax.plot(9.4, y, "o", color=BLUE, ms=9); arrow(ax, 8.0, 2.6, 9.0, 2.6, col=BLUE)
    lbl(ax, 10.2, 2.6, "3 n", 13, BLUE); save(f, "we30_fission.png")
    f, ax = blank(6.6, 3.6, (0, 11), (0, 5)); ax.plot(0.6, 2.5, "o", color=BLUE, ms=10); arrow(ax, 0.9, 2.5, 2.2, 2.5, col=BLUE); nuc(ax, 3.2, 2.5, 0.95, "²³⁵₉₂U", size=12)
    arrow(ax, 4.3, 2.9, 6.2, 3.7, col=INK); arrow(ax, 4.3, 2.1, 6.2, 1.3, col=INK); nuc(ax, 7.0, 3.9, 0.75, "⁹⁰₃₈Sr", size=12); nuc(ax, 7.0, 1.1, 0.75, "?", size=16)
    for y in (2.3, 2.9): ax.plot(9.4, y, "o", color=BLUE, ms=9)
    lbl(ax, 10.2, 2.6, "2 n", 13, BLUE); save(f, "we30_missing.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); nuc(ax, 1.4, 3.0, 0.5, "D", fc="#C9D7E8"); nuc(ax, 2.6, 2.0, 0.6, "T", fc="#C9D7E8"); arrow(ax, 3.5, 2.5, 5.0, 2.5, col=INK, lw=2.4)
    nuc(ax, 6.4, 2.5, 0.8, "⁴He", fc="#F6D2D2"); ax.plot(8.6, 3.6, "o", color=BLUE, ms=10); lbl(ax, 8.6, 4.2, "n", 13, BLUE); lbl(ax, 5, 0.6, "mass lost becomes energy", 14, RED); save(f, "we30_fusion.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Circle((2.0, 2.5), 0.9, fc="#C0C6CC", ec=INK, lw=2)); lbl(ax, 2.0, 2.5, "1.0 g", 15, INK, bold=True)
    arrow(ax, 3.2, 2.5, 5.6, 2.5, col=RED, lw=3); lbl(ax, 4.4, 3.2, "E = mc²", 16, RED, bold=True)
    for a in np.linspace(0, 2 * np.pi, 12, endpoint=False): ax.plot([7.6 + 0.4 * np.cos(a), 7.6 + 1.3 * np.cos(a)], [2.5 + 0.4 * np.sin(a), 2.5 + 1.3 * np.sin(a)], color=GOLD, lw=3)
    lbl(ax, 7.6, 2.5, "?", 18, RED, bold=True); save(f, "we30_mass.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.plot(2.2, 2.7, "o", color=RED, ms=26); ax.plot(3.2, 2.7, "o", color=GREY, ms=26); lbl(ax, 2.2, 1.6, "p", 15, RED); lbl(ax, 3.2, 1.6, "n", 15, GREY)
    arrow(ax, 4.2, 2.7, 5.6, 2.7, col=INK, lw=2.4); ax.plot(6.9, 2.7, "o", color=RED, ms=26); ax.plot(7.6, 2.7, "o", color=GREY, ms=26); lbl(ax, 7.25, 1.6, "deuteron", 15)
    lbl(ax, 5, 4.4, "mass of parts > mass of nucleus", 14, NAVY); save(f, "we30_bind.png")
    f, ax = blank(6.6, 3.8, (0, 10), (0, 5.6)); ax.add_patch(Rectangle((1, 0.6), 8, 4.4, fc="#EEF3FA", ec=INK, lw=2))
    for x in (2.2, 4.4, 6.6): ax.add_patch(Rectangle((x, 1.0), 0.5, 3.4, fc="#F2C6A0", ec=INK))
    for x in (3.4, 5.6): ax.add_patch(Rectangle((x, 2.4), 0.35, 2.6, fc=INK))
    lbl(ax, 2.45, 0.35, "fuel rods", 12); lbl(ax, 5.0, 5.3, "control rods (boron)", 12); lbl(ax, 8.0, 2.7, "moderator\n(water)", 12, BLUE); save(f, "we30_reactor.png")

WE = [
    dict(L=1, rep="Balancing a fission equation", t="Checking a fission equation", img="we30_fission.png",
         q="Check that this equation balances: ²³⁵₉₂U + ¹₀n → ¹⁴¹₅₆Ba + ⁹²₃₆Kr + 3 ¹₀n", steps=["Mass numbers: 235 + 1 = 236; 141 + 92 + 3 = 236", "Atomic numbers: 92 + 0 = 92; 56 + 36 + 0 = 92"], ans="Both balance",
         yt=("Why are the 3 neutrons important?", "They can cause more fissions: a chain reaction")),
    dict(L=1, after="Checking a fission equation", t="Finding a missing nucleus", img="we30_missing.png",
         q="Complete: ²³⁵₉₂U + ¹₀n → ⁹⁰₃₈Sr + ? + 2 ¹₀n", steps=["Mass numbers: 236 = 90 + A + 2, so A = 144", "Atomic numbers: 92 = 38 + Z + 0, so Z = 54", "Z = 54 is xenon"], ans="¹⁴⁴₅₄Xe",
         yt=("Complete: ²³⁵₉₂U + ¹₀n → ¹³⁷₅₅Cs + ⁹⁶₃₇Rb + ? ¹₀n", "236 − 137 − 96 = 3 neutrons")),
    dict(L=2, after="The thermal nuclear reactor", t="Parts of a reactor", img="we30_reactor.png",
         q="State the job of (a) the moderator, (b) the control rods, (c) the coolant, in a nuclear reactor.",
         steps=["(a) Moderator (e.g. water): slows down neutrons so they cause more fission", "(b) Control rods (boron or cadmium): absorb neutrons to control the rate", "(c) Coolant: carries heat away to make steam"],
         ans="Slow neutrons; absorb neutrons; remove heat", yt=("What happens if the control rods are pushed fully in?", "Most neutrons are absorbed and the chain reaction stops")),
    dict(L=3, rep="Energy from mass", t="Energy from mass", img="we30_mass.png",
         q="1.0 g of matter is converted completely to energy. How much energy is released? (c = 3.0 × 10⁸ m s⁻¹)", steps=["Convert mass: 1.0 g = 1.0 × 10⁻³ kg", "E = mc² = 1.0 × 10⁻³ × (3.0 × 10⁸)²"], ans="9.0 × 10¹³ J",
         yt=("What mass is converted to give 4.5 × 10¹⁶ J?", "m = E ÷ c² = 4.5 × 10¹⁶ ÷ 9.0 × 10¹⁶ = 0.50 kg")),
    dict(L=3, rep="Energy from a fusion reaction", t="Energy from a fusion reaction", img="we30_fusion.png", m=6,
         q="D + T → He + n. Total mass of reactants 5.030151 u; products 5.011268 u. Find the energy released. (1 u = 1.66 × 10⁻²⁷ kg)",
         steps=["Δm = 5.030151 − 5.011268 = 0.018883 u", "Δm = 0.018883 × 1.66 × 10⁻²⁷ = 3.13 × 10⁻²⁹ kg", "E = mc² = 3.13 × 10⁻²⁹ × 9.0 × 10¹⁶"], ans="2.82 × 10⁻¹² J",
         yt=("Why is fusion hard to achieve on earth?", "Nuclei repel; very high temperature and pressure are needed to bring them close")),
    dict(L=4, rep="Binding energy of a deuteron", t="Binding energy of a deuteron", img="we30_bind.png", hl=True, m=6,
         q="Proton 1.007276 u, neutron 1.008665 u, deuteron 2.013553 u. Find the binding energy and the binding energy per nucleon.",
         steps=["Mass of parts = 1.007276 + 1.008665 = 2.015941 u", "Mass defect = 2.015941 − 2.013553 = 0.002388 u = 3.96 × 10⁻³⁰ kg", "E = 3.96 × 10⁻³⁰ × 9.0 × 10¹⁶ = 3.57 × 10⁻¹³ J (2.23 MeV)", "Per nucleon: 2.23 ÷ 2"],
         ans="3.57 × 10⁻¹³ J; 1.1 MeV per nucleon", yt=("Which nuclei have the highest binding energy per nucleon?", "Those near iron (about 8.8 MeV per nucleon): the most stable")),
]
