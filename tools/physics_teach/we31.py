"""Chapter 31 worked examples (Particle Physics)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def p(ax, x, y, t, fc, r=0.45, size=13): ax.add_patch(Circle((x, y), r, fc=fc, ec=INK)); lbl(ax, x, y, t, size, INK, bold=True)

def art():
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); p(ax, 1.4, 2.5, "⁷Li", "#F2C6A0", 0.7); p(ax, 2.9, 3.4, "p", "#F6D2D2"); arrow(ax, 3.4, 3.3, 4.4, 2.8, col=RED); arrow(ax, 4.4, 2.5, 5.6, 2.5, col=INK, lw=2.4)
    p(ax, 7.0, 3.6, "⁴He", "#C9D7E8", 0.6); p(ax, 7.0, 1.4, "⁴He", "#C9D7E8", 0.6); arrow(ax, 7.6, 3.6, 9.2, 4.2, col=GREEN); arrow(ax, 7.6, 1.4, 9.2, 0.8, col=GREEN); save(f, "we31_cw.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); x = np.linspace(0.6, 4.2, 200); ax.plot(x, 2.5 + 0.3 * np.sin(x * 8), color="#6A3FB5", lw=2.4); lbl(ax, 2.4, 3.4, "γ photon", 14, "#6A3FB5")
    ax.plot(4.6, 2.5, "o", color=INK, ms=6); arrow(ax, 4.6, 2.5, 8.4, 4.0, col=BLUE, lw=2.4); arrow(ax, 4.6, 2.5, 8.4, 1.0, col=RED, lw=2.4); lbl(ax, 9.0, 4.3, "e⁻", 15, BLUE, bold=True); lbl(ax, 9.0, 0.7, "e⁺", 15, RED, bold=True)
    save(f, "we31_pair.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); p(ax, 3.6, 2.5, "e⁻", "#C9D7E8"); p(ax, 6.4, 2.5, "e⁺", "#F6D2D2"); x = np.linspace(6.6, 9.4, 150); ax.plot(x, 4.0 + 0.25 * np.sin(x * 9), color="#6A3FB5", lw=2.2)
    x = np.linspace(0.6, 3.4, 150); ax.plot(x, 1.0 + 0.25 * np.sin(x * 9), color="#6A3FB5", lw=2.2); lbl(ax, 8.0, 4.7, "γ", 16, "#6A3FB5"); lbl(ax, 2.0, 0.3, "γ", 16, "#6A3FB5"); save(f, "we31_annih.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Circle((2.6, 2.5), 1.6, fc="#F6E8D6", ec=INK, lw=2)); ax.add_patch(Circle((7.4, 2.5), 1.6, fc="#E2ECF6", ec=INK, lw=2))
    for (x, y, q, c) in ((2.0, 3.0, "u", RED), (3.2, 3.0, "u", RED), (2.6, 1.9, "d", BLUE), (6.8, 3.0, "u", RED), (8.0, 3.0, "d", BLUE), (7.4, 1.9, "d", BLUE)): p(ax, x, y, q, "white", 0.38)
    lbl(ax, 2.6, 0.45, "proton", 14); lbl(ax, 7.4, 0.45, "neutron", 14); save(f, "we31_quarks.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); p(ax, 1.6, 2.5, "n", "#DDD", 0.6); arrow(ax, 2.4, 2.5, 4.0, 2.5, col=INK, lw=2.4); p(ax, 5.4, 2.5, "p", "#F6D2D2", 0.6); p(ax, 7.6, 3.6, "e⁻", "#C9D7E8", 0.4); p(ax, 7.6, 1.4, "?", "white", 0.4)
    lbl(ax, 8.9, 1.4, "neutrino", 13, GREEN); save(f, "we31_beta.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((0.8, 1.0), 0.6, 3.0, fc=RED)); ax.add_patch(Rectangle((8.6, 1.0), 0.6, 3.0, fc=BLUE)); p(ax, 2.2, 2.5, "p", "#F6D2D2", 0.4)
    arrow(ax, 2.8, 2.5, 8.0, 2.5, col=RED, lw=2.4); lbl(ax, 5, 3.8, "1.0 MV", 16, NAVY, bold=True); save(f, "we31_acc.png")

WE = [
    dict(L=1, rep="Energy released", t="Splitting lithium", img="we31_cw.png", hl=True, m=6,
         q="Cockcroft and Walton: ⁷Li (7.016003 u) + ¹H (1.007825 u) → two ⁴He (total 8.005206 u). Find the energy released. (1 u = 1.66 × 10⁻²⁷ kg)",
         steps=["Mass before = 7.016003 + 1.007825 = 8.023828 u", "Δm = 8.023828 − 8.005206 = 0.018622 u = 3.09 × 10⁻²⁹ kg", "E = mc² = 3.09 × 10⁻²⁹ × 9.0 × 10¹⁶"], ans="2.78 × 10⁻¹² J (17.4 MeV)",
         yt=("Why did this experiment matter?", "First artificial splitting of a nucleus by accelerated particles; it confirmed E = mc²")),
    dict(L=1, after="The neutrino", t="Why we need the neutrino", img="we31_beta.png",
         q="In beta decay, a neutron becomes a proton and an electron. The electrons come out with a range of energies. Why did Pauli say a third particle must be emitted?",
         steps=["If only two particles came out, each electron would have the same energy", "Energy (and momentum) would not be conserved", "A third, neutral, almost massless particle carries the missing energy"], ans="To conserve energy and momentum: the (anti)neutrino",
         yt=("Why is the neutrino so hard to detect?", "It has no charge and almost no mass, so it hardly interacts with matter")),
    dict(L=2, rep="Minimum photon energy", t="Pair production", img="we31_pair.png", hl=True,
         q="Find the minimum photon energy for pair production, and the kinetic energy left over from a 2.40 × 10⁻¹³ J (1.50 MeV) photon. (mₑ = 9.11 × 10⁻³¹ kg)",
         steps=["Minimum: E = 2mc² = 2 × 9.11 × 10⁻³¹ × (3.0 × 10⁸)²", "= 1.64 × 10⁻¹³ J (about 1.02 MeV)", "KE left = 2.40 × 10⁻¹³ − 1.64 × 10⁻¹³"], ans="1.64 × 10⁻¹³ J; 7.6 × 10⁻¹⁴ J shared",
         yt=("Why can't a photon make just one electron?", "Charge would not be conserved; it must make an electron and a positron")),
    dict(L=2, rep="Annihilation photons", t="Annihilation", img="we31_annih.png", hl=True,
         q="A slow electron and positron annihilate, making two photons. Find the energy and frequency of each photon.",
         steps=["Each photon: E = mc² = 9.11 × 10⁻³¹ × 9.0 × 10¹⁶ = 8.2 × 10⁻¹⁴ J", "f = E ÷ h = 8.2 × 10⁻¹⁴ ÷ 6.63 × 10⁻³⁴"], ans="8.2 × 10⁻¹⁴ J; 1.2 × 10²⁰ Hz",
         yt=("Why are two photons made and not one?", "To conserve momentum: they go off in opposite directions")),
    dict(L=3, after="Particle accelerators", t="Energy from an accelerator", img="we31_acc.png",
         q="A proton is accelerated through a p.d. of 1.0 MV. Find the energy it gains in electronvolts and in joules.",
         steps=["Energy = charge × p.d.; the proton has charge e", "E = 1.0 × 10⁶ eV = 1.0 MeV", "In joules: 1.6 × 10⁻¹⁹ × 1.0 × 10⁶"], ans="1.0 MeV; 1.6 × 10⁻¹³ J",
         yt=("The LHC gives protons 6.5 TeV. Express this in joules.", "6.5 × 10¹² × 1.6 × 10⁻¹⁹ = 1.0 × 10⁻⁶ J")),
    dict(L=4, after="Quark make-up", t="Charges from quarks", img="we31_quarks.png",
         q="An up quark has charge +⅔e and a down quark −⅓e. Find the charges of the proton (uud) and the neutron (udd).",
         steps=["Proton: ⅔ + ⅔ − ⅓ = +1", "Neutron: ⅔ − ⅓ − ⅓ = 0"], ans="Proton +e; neutron 0",
         yt=("A π⁺ meson is an up quark and an anti-down quark. Find its charge.", "⅔ + ⅓ = +1 (the anti-down has +⅓)")),
]
