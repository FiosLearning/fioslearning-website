"""Chapter 18 worked examples (Static Electricity)."""
from wedraw import *

def art():
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(FancyBboxPatch((1, 2.2), 4.5, 0.9, boxstyle="round,pad=0,rounding_size=0.3", fc="#DDD", ec=INK)); lbl(ax, 3.25, 3.6, "polythene rod", 14)
    for x in (1.6, 2.4, 3.2, 4.0, 4.8): lbl(ax, x, 2.65, "−", 20, BLUE, bold=True)
    ax.add_patch(FancyBboxPatch((6.5, 1.8), 2.4, 1.6, boxstyle="round,pad=0,rounding_size=0.3", fc="#E2C9A6", ec=INK)); lbl(ax, 7.7, 2.6, "+  +  +", 18, RED, bold=True); lbl(ax, 7.7, 1.3, "wool", 14)
    arrow(ax, 6.3, 3.6, 5.2, 3.6, col=BLUE); lbl(ax, 5.9, 4.4, "electrons", 14, BLUE)
    save(f, "we18_rub.png")
    f, ax = blank(6.4, 3.4, (0, 10), (0, 4.8)); ax.add_patch(Circle((2, 2.4), 0.9, fc="#C9DDF2", ec=NAVY)); lbl(ax, 2, 2.4, "q₁ = 2.0 μC", 12); ax.add_patch(Circle((8, 2.4), 0.9, fc="#C9DDF2", ec=NAVY)); lbl(ax, 8, 2.4, "q₂ = 3.0 μC", 12)
    dim(ax, 2, 0.8, 8, 0.8, "d = 0.30 m", off=(0, -0.35)); force(ax, 1.1, 2.4, 0.2, 2.4, None); force(ax, 8.9, 2.4, 9.8, 2.4, None); lbl(ax, 5, 3.9, "like charges repel", 14, RED)
    save(f, "we18_coulomb.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.4))
    for y in (1.2, 2.2, 3.2, 4.2): arrow(ax, 0.8, y, 9.2, y, col=MUTE, lw=1.5)
    ax.add_patch(Circle((5, 2.7), 0.35, fc=RED, ec=INK)); lbl(ax, 5, 2.7, "+", 16, "white", bold=True); force(ax, 5.4, 2.7, 7.6, 2.7, "F = 0.020 N", side=(0, 0.45)); lbl(ax, 5, 0.4, "q = 4.0 μC", 14)
    save(f, "we18_field.png")
    f, ax = blank(6.4, 4.4, (0, 10), (0, 7)); ax.add_patch(Circle((3, 3.2), 1.2, fc="#DDE7F3", ec=NAVY, lw=2)); ax.plot([3, 3], [0.8, 2.0], color=INK, lw=3)
    for a in range(0, 360, 45):
        import math; ax.text(3 + 0.9 * math.cos(math.radians(a)), 3.2 + 0.9 * math.sin(math.radians(a)), "−", fontsize=18, color=BLUE, ha="center", va="center")
    ax.add_patch(FancyBboxPatch((6.2, 4.7), 3.0, 0.7, boxstyle="round,pad=0,rounding_size=0.2", fc="#E8D9B5", ec=INK)); lbl(ax, 7.7, 5.8, "+ charged rod", 13)
    lbl(ax, 3, 5.4, "sphere", 13); lbl(ax, 5.8, 1.2, "earth wire (step 2)", 13, GREEN); ax.plot([3.8, 5.2, 5.2], [1.4, 1.4, 0.6], color=GREEN, lw=2.5, ls="--")
    save(f, "we18_induct.png")
    f, ax = blank(5.6, 4.8, (0, 8), (0, 7.4)); ax.add_patch(Polygon([[3, 1], [5, 1], [5, 5], [4, 7], [3, 5]], fc="#DDD", ec=INK)); ax.plot([4, 4], [7, 7.2], color=INK)
    for xy in ((4, 6.6), (3.8, 6.0), (4.2, 6.0)): lbl(ax, *xy, "+", 16, RED, bold=True)
    lbl(ax, 4, 3.0, "+  +", 14, RED); lbl(ax, 6.6, 6.4, "charge crowds\nat the point", 13, NAVY)
    save(f, "we18_point.png")

WE = [
    dict(L=1, after="Charging by friction", t="Charging a rod by friction", img="we18_rub.png",
         q="A polythene rod is rubbed with a wool cloth. Explain how the rod becomes negatively charged, and what charge the cloth gets.",
         steps=["Rubbing moves electrons from one material to the other; charge is not created", "Electrons move from the wool to the polythene", "The polythene gains electrons: it becomes negative",
                "The wool loses the same number of electrons: it becomes equally positive"], ans="Electrons move to the rod (negative); the cloth is left positive",
         yt=("A rod gains 2.0 × 10¹⁰ electrons. What is its charge? (e = 1.6 × 10⁻¹⁹ C)", "2.0 × 10¹⁰ × 1.6 × 10⁻¹⁹ = 3.2 × 10⁻⁹ C, negative")),
    dict(L=1, after="Charge", t="How many electrons?", img="we18_rub.png",
         q="A balloon has a charge of −4.8 × 10⁻⁹ C after being rubbed on hair. How many extra electrons does it have? (e = 1.6 × 10⁻¹⁹ C)",
         steps=["Number of electrons = total charge ÷ charge of one electron", "n = 4.8 × 10⁻⁹ ÷ 1.6 × 10⁻¹⁹"], ans="3.0 × 10¹⁰ electrons",
         yt=("How many electrons make a charge of −1.0 C?", "1 ÷ 1.6 × 10⁻¹⁹ = 6.25 × 10¹⁸")),
    dict(L=2, after="Charging by induction", t="Charging a sphere by induction", img="we18_induct.png",
         q="Describe how to give a metal sphere on an insulating stand a negative charge using a positively charged rod, without touching the rod to the sphere.",
         steps=["1. Bring the + rod near: electrons in the sphere are attracted to the near side", "2. Earth the sphere (touch it with a finger): electrons flow up from earth",
                "3. Remove the earth connection while the rod is still near", "4. Remove the rod: the extra electrons spread over the sphere"], ans="The sphere is left negatively charged (opposite to the rod)",
         yt=("What charge would the sphere get if a negative rod were used?", "Positive: electrons are pushed to earth, leaving the sphere short of electrons")),
    dict(L=3, after="Point discharge", t="Why lightning conductors are pointed", img="we18_point.png",
         q="Explain how a pointed lightning conductor protects a tall building.",
         steps=["Charge on a conductor crowds together at sharp points", "The strong electric field at the point ionises the air around it (point discharge)",
                "Ions leak charge away and can cancel charge in the cloud", "If lightning does strike, the thick copper strip carries the charge safely to earth"],
         ans="Point discharge reduces the charge build-up, and the conductor gives a safe path to earth",
         yt=("Why do fuel tankers have a chain or strap touching the ground?", "To conduct static charge to earth so that no spark can ignite the fuel")),
    dict(L=4, rep="HL: force between two charges", t="Force between two charges", img="we18_coulomb.png", hl=True,
         q="Charges of 2.0 μC and 3.0 μC are 0.30 m apart in air. Find the force between them. (ε₀ = 8.9 × 10⁻¹² F m⁻¹)",
         steps=["F = q₁q₂ ÷ 4πε₀d²", "1 ÷ 4πε₀ = 1 ÷ (4π × 8.9 × 10⁻¹²) = 8.94 × 10⁹", "q₁q₂ ÷ d² = (2.0 × 10⁻⁶ × 3.0 × 10⁻⁶) ÷ 0.30² = 6.7 × 10⁻¹¹", "F = 8.94 × 10⁹ × 6.7 × 10⁻¹¹"],
         ans="0.60 N (repulsion: both positive)", yt=("The distance is halved to 0.15 m. Find the new force.", "Inverse square: 4 × 0.60 = 2.4 N")),
    dict(L=4, after="HL: electric field strength", t="Electric field strength", img="we18_field.png", hl=True,
         q="A charge of 4.0 μC in an electric field feels a force of 0.020 N. Find the electric field strength.",
         steps=["E = F ÷ q", "E = 0.020 ÷ 4.0 × 10⁻⁶"], ans="5.0 × 10³ N C⁻¹ in the direction of the force",
         yt=("What force acts on an electron (1.6 × 10⁻¹⁹ C) in a field of 5.0 × 10³ N C⁻¹?", "F = Eq = 8.0 × 10⁻¹⁶ N, opposite to the field direction")),
]
