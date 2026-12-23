"""Chapter 21 worked examples (Potential Difference and Electromotive Force)."""
from wedraw import *

def art():
    series("we21_lamp.png", [("V", "V = ?"), ("L", "")], cell_label="9.0 C, 36 J")
    series("we21_power.png", [("L", "6.0 V, 0.50 A")], cell_label="2.0 minutes")
    f, ax = blank(6.4, 3.4, (0, 10), (0, 4.8))
    for x in (2.5, 5, 7.5): cc.cell(ax, x, 2.4)
    cc.wire(ax, [(0.8, 2.4), (9.2, 2.4)]); [lbl(ax, x, 1.4, "1.5 V", 14) for x in (2.5, 5, 7.5)]; lbl(ax, 5, 4.0, "total = ?", 16, RED, bold=True)
    save(f, "we21_cells.png")
    series("we21_split.png", [("L", "7.5 V"), ("R", "? V")], cell_label="12 V")
    parallel("we21_par.png", [("L", "? V"), ("L", "? V")], cell_label="6.0 V")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.4)); ax.add_patch(Polygon([[3, 0.8], [7, 0.8], [6.6, 4.0], [3.4, 4.0]], fc="#DDE7F3", ec=NAVY, lw=2)); ax.add_patch(Rectangle((4.4, 4.0), 1.2, 0.4, fc=INK))
    lbl(ax, 5, 2.4, "kettle\n230 V, 10 A", 15, NAVY, bold=True)
    save(f, "we21_kettle.png")

WE = [
    dict(L=1, rep="Energy and p.d.", t="P.d. across a lamp", img="we21_lamp.png",
         q="9.0 C of charge passes through a lamp and 36 J of electrical energy is converted. Find the p.d. across the lamp.", steps=["V = W ÷ q", "V = 36 ÷ 9.0"], ans="4.0 V",
         yt=("A heater converts 2300 J when 10 C passes through it. Find the p.d.", "230 V")),
    dict(L=1, rep="Power of a lamp", t="Power of a lamp", img="we21_power.png",
         q="A lamp has 6.0 V across it and carries 0.50 A. Find its power, and the energy it converts in 2.0 minutes.",
         steps=["P = VI = 6.0 × 0.50 = 3.0 W", "Energy = Pt, with t = 2.0 × 60 = 120 s", "Energy = 3.0 × 120"], ans="3.0 W; 360 J",
         yt=("A 12 V motor draws 2.5 A. Find its power.", "P = 12 × 2.5 = 30 W")),
    dict(L=1, after="Power of a lamp", t="Power of a kettle", img="we21_kettle.png",
         q="A kettle on the 230 V mains draws a current of 10 A. Find its power and the energy it uses in 3.0 minutes.",
         steps=["P = VI = 230 × 10 = 2300 W", "t = 3.0 × 60 = 180 s", "Energy = Pt = 2300 × 180"], ans="2300 W; 4.1 × 10⁵ J",
         yt=("A 1.15 kW toaster runs on 230 V. Find the current.", "I = P ÷ V = 1150 ÷ 230 = 5.0 A")),
    dict(L=2, rep="Cells in series", t="Cells in series", img="we21_cells.png",
         q="A torch has three 1.5 V cells in series, all facing the same way. Find the total voltage.", steps=["For cells in series facing the same way, the emfs add", "Total = 1.5 + 1.5 + 1.5"], ans="4.5 V",
         yt=("One of the cells is put in backwards. What is the total now?", "1.5 + 1.5 − 1.5 = 1.5 V")),
    dict(L=2, after="Voltages in series and parallel", t="Voltages in a series circuit", img="we21_split.png",
         q="A lamp and a resistor are in series with a 12 V supply. The p.d. across the lamp is 7.5 V. Find the p.d. across the resistor.",
         steps=["In series, the p.d.s across the parts add up to the supply voltage", "12 = 7.5 + V", "V = 12 − 7.5"], ans="4.5 V",
         yt=("Three identical lamps in series share a 9.0 V supply. Find the p.d. across each.", "9.0 ÷ 3 = 3.0 V")),
    dict(L=2, after="Voltages in a series circuit", t="Voltages in parallel", img="we21_par.png",
         q="Two lamps are in parallel across a 6.0 V supply. Find the p.d. across each lamp.", steps=["Each branch is connected directly across the supply", "So each lamp has the full supply voltage"],
         ans="6.0 V across each lamp", yt=("Why are house lights wired in parallel?", "Each gets the full 230 V and can be switched on or off without affecting the others")),
]
