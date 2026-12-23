"""Chapter 20 worked examples (Current and Charge)."""
from wedraw import *

def art():
    series("we20_charge.png", [("A", "2.5 A"), ("L", "")], cell_label="30 s")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.plot([1, 9], [2.8, 2.8], color=INK, lw=14, solid_capstyle="round"); ax.plot([1, 9], [2.8, 2.8], color="#E8B06A", lw=10, solid_capstyle="round")
    for x in range(2, 9): ax.add_patch(Circle((x, 2.8), 0.15, fc=BLUE))
    arrow(ax, 6.5, 4.0, 3.5, 4.0, col=BLUE); lbl(ax, 5, 4.6, "electrons", 14, BLUE); arrow(ax, 3.5, 1.5, 6.5, 1.5, col=RED); lbl(ax, 5, 0.9, "conventional current 1.0 A", 14, RED)
    save(f, "we20_electrons.png")
    f, ax = blank(6.4, 4.0, (0, 10), (0, 6)); ax.add_patch(Circle((5, 3), 0.15, fc=INK))
    for (x, y, t, inn) in ((1, 5, "3.0 A", 1), (1, 1, "2.0 A", 1), (9, 5, "1.5 A", 0), (9, 1, "?", 0)):
        ax.plot([x, 5], [y, 3], color=INK, lw=2.2); mx, my = (x + 5) / 2, (y + 3) / 2
        if inn: arrow(ax, x + (mx - x) * 0.5, y + (my - y) * 0.5, mx + (5 - mx) * 0.3, my + (3 - my) * 0.3, col=RED)
        else: arrow(ax, mx - (mx - 5) * 0.3, my - (my - 3) * 0.3, mx + (x - mx) * 0.5, my + (y - my) * 0.5, col=RED)
        lbl(ax, x, y + (0.4 if y > 3 else -0.4), t, 15, RED, bold=True)
    save(f, "we20_junction.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(FancyBboxPatch((3.2, 0.6), 3.6, 3.8, boxstyle="round,pad=0,rounding_size=0.4", fc=INK, ec=INK)); ax.add_patch(Rectangle((3.5, 1.0), 3.0, 3.0, fc="#7FB3E0"))
    lbl(ax, 5, 2.5, "2.0 A\nfor 1.5 h", 15, "white", bold=True)
    save(f, "we20_phone.png")
    series("we20_series.png", [("A", "A₁"), ("L", ""), ("A", "A₂"), ("L", "")], cell_label="0.30 A at A₁")
    parallel("we20_parallel.png", [("L", "0.50 A"), ("L", "?")], cell_label="1.2 A from the cell")

WE = [
    dict(L=1, rep="Charge and electrons", t="Charge and electrons", img="we20_electrons.png", m=6,
         q="(a) A current of 2.5 A flows for 30 s. Find the charge that passes. (b) How many electrons pass a point each second in a 1.0 A current? (e = 1.6 × 10⁻¹⁹ C)",
         steps=["(a) Q = It = 2.5 × 30 = 75 C", "(b) 1.0 A means 1.0 C passes each second", "Number = 1.0 ÷ 1.6 × 10⁻¹⁹"], ans="75 C; 6.25 × 10¹⁸ electrons per second",
         yt=("A current of 0.20 A flows for 2 minutes. Find the charge.", "Q = 0.20 × 120 = 24 C")),
    dict(L=1, after="Charge and electrons", t="How long will it take?", img="we20_charge.png",
         q="A current of 0.40 A flows in a lamp. How long does it take for 120 C of charge to pass?", steps=["Q = It, so t = Q ÷ I", "t = 120 ÷ 0.40"], ans="300 s (5 minutes)",
         yt=("How long does a 5.0 A current take to deliver 600 C?", "600 ÷ 5.0 = 120 s")),
    dict(L=1, after="How long will it take?", t="Charging a phone", img="we20_phone.png",
         q="A phone charger supplies 2.0 A for 1.5 hours. How much charge flows into the battery?", steps=["Convert time to seconds: 1.5 × 3600 = 5400 s", "Q = It = 2.0 × 5400"], ans="10 800 C (1.08 × 10⁴ C)",
         yt=("A battery stores 3600 C. For how long can it supply 0.25 A?", "3600 ÷ 0.25 = 14 400 s = 4 hours")),
    dict(L=2, after="Series circuits", t="Current in a series circuit", img="we20_series.png",
         q="Two lamps are in series with a cell. Ammeter A₁ reads 0.30 A. What does ammeter A₂, between the lamps, read? Explain.",
         steps=["In a series circuit there is only one path for the charge", "Charge is not used up, so the same current flows everywhere", "A₂ reads the same as A₁"], ans="0.30 A",
         yt=("A third lamp is added in series. What happens to the current?", "It gets smaller (more resistance), but it is still the same at every point")),
    dict(L=2, rep="Junction rule", t="Currents at a junction", img="we20_junction.png", m=6,
         q="Currents of 3.0 A and 2.0 A flow into a junction. 1.5 A flows out along one wire. Find the current in the other wire leaving the junction.",
         steps=["Total current in = total current out (charge is conserved)", "Total in = 3.0 + 2.0 = 5.0 A", "Other wire = 5.0 − 1.5"], ans="3.5 A",
         yt=("4.0 A flows into a junction and splits into three wires carrying 1.0 A, 1.8 A and I. Find I.", "4.0 − 1.0 − 1.8 = 1.2 A")),
    dict(L=2, after="Currents at a junction", t="Current in parallel branches", img="we20_parallel.png",
         q="Two lamps are in parallel. The cell supplies 1.2 A and one lamp carries 0.50 A. Find the current in the other lamp.",
         steps=["The current splits at the junction and joins again", "Current in other lamp = 1.2 − 0.50"], ans="0.70 A",
         yt=("Three identical lamps are in parallel and the cell supplies 0.90 A. Find the current in each.", "0.90 ÷ 3 = 0.30 A")),
]
