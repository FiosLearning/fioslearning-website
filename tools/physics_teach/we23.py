"""Chapter 23 worked examples (Heating Effect of an Electric Current)."""
from wedraw import *

def art():
    series("we23_heat.png", [("A", "2.0 A"), ("R", "10 Ω")], cell_label="30 s")
    f, ax = blank(6.6, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((0.4, 1.2), 1.4, 2.4, fc="#888", ec=INK)); lbl(ax, 1.1, 0.7, "power\nstation", 12)
    ax.plot([1.8, 8.2], [3.2, 3.2], color=INK, lw=2); ax.plot([1.8, 8.2], [1.6, 1.6], color=INK, lw=2); ax.add_patch(Polygon([[8.2, 1.0], [9.6, 1.0], [9.6, 3.0], [8.9, 3.8], [8.2, 3.0]], fc="#DDE7F3", ec=NAVY))
    lbl(ax, 5, 3.8, "500 kW sent; cables 4 Ω", 14, NAVY); lbl(ax, 5, 0.8, "10 kV or 100 kV?", 14, RED)
    save(f, "we23_lines.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((1, 1), 3.2, 2.8, fc="#E8A0A0", ec=INK)); lbl(ax, 2.6, 2.4, "heater\n2.0 kW", 15, NAVY, bold=True)
    lbl(ax, 7.0, 3.4, "3.0 hours", 16, NAVY); lbl(ax, 7.0, 2.2, "35 c per kW h", 16, GREEN)
    save(f, "we23_units.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(FancyBboxPatch((1.0, 1.0), 3.6, 2.8, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=INK, lw=2))
    for x, c in ((1.7, "#8B5A2B"), (2.8, "#3F7FBF"), (3.9, "#3C9A3C")): ax.add_patch(Rectangle((x - 0.2, 1.6), 0.4, 1.4, fc=c))
    ax.add_patch(FancyBboxPatch((5.6, 1.9), 3.0, 1.0, boxstyle="round,pad=0,rounding_size=0.4", fc="#E9E1C9", ec=INK)); lbl(ax, 7.1, 2.4, "fuse: 3 A or 13 A?", 13); lbl(ax, 7.1, 3.8, "kettle: 2.3 kW, 230 V", 14, NAVY)
    save(f, "we23_fuse.png")
    series("we23_r.png", [("R", "element")], cell_label="230 V, 2.0 kW")

WE = [
    dict(L=1, rep="Heat in a resistor", t="Heat produced in a resistor", img="we23_heat.png",
         q="A current of 2.0 A flows through a 10 Ω resistor for 30 s. Find the heat produced and the power.",
         steps=["W = I²Rt = 2.0² × 10 × 30", "= 4.0 × 10 × 30 = 1200 J", "P = I²R = 4.0 × 10 = 40 W (check: 1200 J ÷ 30 s = 40 W)"], ans="1200 J; 40 W",
         yt=("A 5.0 A current flows in a 4.0 Ω coil for 1 minute. Find the heat produced.", "5.0² × 4.0 × 60 = 6000 J")),
    dict(L=1, after="High-voltage transmission", t="Why transmit at high voltage?", img="we23_lines.png", hl=True,
         q="500 kW is sent along cables of total resistance 4.0 Ω. Find the power lost as heat if it is sent at (a) 10 kV, (b) 100 kV.",
         steps=["P = VI, so I = P ÷ V", "(a) I = 500 000 ÷ 10 000 = 50 A; loss = I²R = 50² × 4.0 = 10 000 W", "(b) I = 500 000 ÷ 100 000 = 5.0 A; loss = 5.0² × 4.0 = 100 W",
                "Ten times the voltage gives one tenth of the current and one hundredth of the loss"], ans="10 kW; 100 W",
         yt=("If the current in a cable is halved, what happens to the heat loss?", "It falls to a quarter (I² )")),
    dict(L=1, after="Heat produced in a resistor", t="Resistance of a heater element", img="we23_r.png",
         q="A heater is rated 2.0 kW on 230 V. Find the current and the resistance of its element.",
         steps=["I = P ÷ V = 2000 ÷ 230 = 8.7 A", "R = V ÷ I = 230 ÷ 8.7", "(or R = V² ÷ P = 230² ÷ 2000)"], ans="8.7 A; 26 Ω",
         yt=("A 60 W bulb runs on 230 V. Find its current.", "60 ÷ 230 = 0.26 A")),
    dict(L=2, after="Switches, fuses and electrocution", t="Choosing a fuse", img="we23_fuse.png",
         q="A kettle is rated 2.3 kW, 230 V. Should its plug have a 3 A or a 13 A fuse?",
         steps=["Normal current: I = P ÷ V = 2300 ÷ 230 = 10 A", "The fuse must be a little above the normal current", "A 3 A fuse would blow at once"], ans="13 A",
         yt=("A 460 W television runs on 230 V. Which fuse: 3 A or 13 A?", "I = 2 A, so a 3 A fuse")),
    dict(L=3, rep="Units used", t="Units of electricity", img="we23_units.png",
         q="A 2.0 kW heater runs for 3.0 hours. How many units (kW h) does it use, and what does it cost at 35 c per unit?",
         steps=["Energy in kW h = power in kW × time in hours", "= 2.0 × 3.0 = 6.0 kW h", "Cost = 6.0 × 35 c = 210 c"], ans="6.0 kW h; €2.10",
         yt=("A 100 W TV is on for 5 hours a day for 30 days. Find the units used.", "0.1 × 5 × 30 = 15 kW h")),
    dict(L=3, after="Units of electricity", t="The kilowatt-hour in joules", img="we23_units.png",
         q="Show that 1 kW h = 3.6 × 10⁶ J.", steps=["1 kW = 1000 W = 1000 J every second", "1 hour = 3600 s", "1 kW h = 1000 × 3600 J"], ans="3.6 × 10⁶ J",
         yt=("A meter reading goes from 45 210 to 45 250 units. How many joules is that?", "40 kW h × 3.6 × 10⁶ = 1.44 × 10⁸ J")),
]
