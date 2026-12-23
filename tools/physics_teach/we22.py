"""Chapter 22 worked examples (Resistance)."""
from wedraw import *

def art():
    series("we22_ohm.png", [("A", "0.50 A"), ("R", "R = ?")], cell_label="12 V")
    series("we22_i.png", [("A", "I = ?"), ("R", "18 Ω")], cell_label="9.0 V")
    f, ax = blank(6.4, 4.2, (0, 10), (0, 6.6))
    cc.wire(ax, [(0.6, 5.2), (2.0, 5.2)]); cc.resistor(ax, 3.0, 5.2, label="4 Ω"); cc.wire(ax, [(3.5, 5.2), (5.0, 5.2)]); cc.resistor(ax, 6.0, 5.2, label="12 Ω"); cc.wire(ax, [(6.5, 5.2), (9.4, 5.2)])
    lbl(ax, 5, 6.3, "series", 15, NAVY, bold=True)
    cc.wire(ax, [(0.6, 2.2), (3.0, 2.2), (3.0, 3.2), (7.0, 3.2), (7.0, 1.2), (3.0, 1.2), (3.0, 2.2)]); cc.wire(ax, [(7.0, 2.2), (9.4, 2.2)])
    cc.resistor(ax, 5.0, 3.2, label="4 Ω"); cc.resistor(ax, 5.0, 1.2, label="12 Ω"); lbl(ax, 5, 0.25, "parallel", 15, NAVY, bold=True)
    save(f, "we22_comb.png")
    f, ax = blank(6.4, 3.2, (0, 10), (0, 4.6)); ax.add_patch(Rectangle((0.8, 1.8), 8.4, 0.5, fc="#C9A06A", ec=INK)); dim(ax, 0.8, 3.0, 9.2, 3.0, "l = 5.0 m", off=(0, 0.35)); lbl(ax, 5, 1.1, "A = 2.0 × 10⁻⁷ m², nichrome", 14)
    save(f, "we22_wire.png")
    f, ax = blank(5.6, 4.6, (0, 8), (0, 7.4)); cc.wire(ax, [(1.5, 0.8), (1.5, 6.6), (4.5, 6.6), (4.5, 6.0)]); cc.wire(ax, [(4.5, 1.4), (4.5, 0.8), (1.5, 0.8)])
    cc.cell(ax, 1.5, 3.7, label=None); lbl(ax, 0.6, 3.7, "12 V", 14); cc.resistor(ax, 4.5, 5.0, vertical=True, label="2 kΩ"); cc.wire(ax, [(4.5, 5.5), (4.5, 6.0)]); cc.wire(ax, [(4.5, 4.5), (4.5, 3.4)])
    cc.resistor(ax, 4.5, 2.4, vertical=True, label="4 kΩ"); cc.wire(ax, [(4.5, 1.9), (4.5, 1.4)]); cc.wire(ax, [(4.5, 3.4), (6.6, 3.4)]); cc.wire(ax, [(4.5, 1.1), (6.6, 1.1)]); lbl(ax, 7.1, 2.25, "V_out = ?", 14, RED)
    save(f, "we22_div.png")
    f, ax = graph("length l (m)", "resistance R (Ω)", 6, 4.2); ax.plot([0, 1.0], [0, 6.2], color=BLUE, lw=3); ax.plot([0.2, 0.4, 0.6, 0.8, 1.0], [1.2, 2.5, 3.7, 5.0, 6.2], "o", color=BLUE, ms=8); ax.set_xlim(0, 1.1); ax.set_ylim(0, 7)
    save(f, "we22_rho.png")

WE = [
    dict(L=1, rep="Resistance", t="Finding resistance", img="we22_ohm.png",
         q="A p.d. of 12 V across a conductor drives a current of 0.50 A. Find its resistance.", steps=["R = V ÷ I", "R = 12 ÷ 0.50"], ans="24 Ω",
         yt=("A 230 V heater draws 5.0 A. Find its resistance.", "230 ÷ 5.0 = 46 Ω")),
    dict(L=1, after="Ohm's law", t="Finding the current", img="we22_i.png",
         q="A 9.0 V battery is connected across an 18 Ω resistor. Find the current.", steps=["V = IR, so I = V ÷ R", "I = 9.0 ÷ 18"], ans="0.50 A",
         yt=("What p.d. drives 0.20 A through a 220 Ω resistor?", "V = 0.20 × 220 = 44 V")),
    dict(L=3, after="Combining resistors", t="Resistors in series and parallel", img="we22_comb.png",
         q="Find the total resistance of a 4 Ω and a 12 Ω resistor (a) in series, (b) in parallel.",
         steps=["(a) Series: R = R₁ + R₂ = 4 + 12 = 16 Ω", "(b) Parallel: 1/R = 1/R₁ + 1/R₂ = 1/4 + 1/12", "= 3/12 + 1/12 = 4/12", "R = 12 ÷ 4 = 3 Ω (less than either resistor)"],
         ans="16 Ω; 3 Ω", yt=("Find the total resistance of two 10 Ω resistors in parallel.", "1/R = 1/10 + 1/10 = 2/10; R = 5 Ω")),
    dict(L=5, rep="Resistance of a wire", t="Resistance of a wire", img="we22_wire.png", hl=True,
         q="Nichrome wire (ρ = 1.12 × 10⁻⁶ Ω m) is 5.0 m long with a cross-sectional area of 2.0 × 10⁻⁷ m². Find its resistance.",
         steps=["R = ρl ÷ A", "R = 1.12 × 10⁻⁶ × 5.0 ÷ 2.0 × 10⁻⁷", "= 5.6 × 10⁻⁶ ÷ 2.0 × 10⁻⁷"], ans="28 Ω",
         yt=("What is the resistance of the same wire if it is 2.5 m long?", "R ∝ l, so 14 Ω")),
    dict(L=5, after="The potential divider", t="A potential divider", img="we22_div.png",
         q="A 2 kΩ and a 4 kΩ resistor are in series across a 12 V supply. Find the p.d. across the 4 kΩ resistor.",
         steps=["Total resistance = 2 + 4 = 6 kΩ", "Current = 12 ÷ 6000 = 0.002 A", "V = IR = 0.002 × 4000 = 8 V", "Shortcut: the p.d. divides in the ratio of the resistances, 4/6 × 12"], ans="8 V",
         yt=("Find the p.d. across the 2 kΩ resistor.", "12 − 8 = 4 V (or 2/6 × 12)")),
    dict(L=5, after="Resistance of a wire", t="Resistivity from a graph", img="we22_rho.png", hl=True,
         q="A graph of R against length for a wire is a straight line with slope 6.2 Ω m⁻¹. The wire's cross-sectional area is 1.8 × 10⁻⁷ m². Find its resistivity.",
         steps=["R = ρl ÷ A, so slope of R against l = ρ ÷ A", "ρ = slope × A", "ρ = 6.2 × 1.8 × 10⁻⁷"], ans="1.1 × 10⁻⁶ Ω m (about right for nichrome)",
         yt=("Wire diameter is 0.48 mm. Find its cross-sectional area.", "A = πr² = π × (0.24 × 10⁻³)² = 1.8 × 10⁻⁷ m²")),
]
