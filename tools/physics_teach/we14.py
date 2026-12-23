"""Chapter 14 worked examples (Heat Transfer and Temperature Change)."""
from wedraw import *

def art():
    bars("we14_q.png", [("water\n2.0 kg, 20 K", 167200, BLUE), ("copper\n0.50 kg, 40 K", 7800, GOLD)], "Heat energy needed (J)", unit="")
    f, ax = blank(6.4, 4.2, (0, 10), (0, 6.5))
    for x, c, t in ((1.0, "#E8A0A0", "0.20 kg\n80 °C"), (3.8, "#A0C4E8", "0.30 kg\n20 °C")): ax.add_patch(Rectangle((x, 1.0), 2.2, 2.6, fc=c, ec=INK)); lbl(ax, x + 1.1, 2.3, t, 14)
    arrow(ax, 6.2, 2.3, 7.0, 2.3, col=GREEN); ax.add_patch(Rectangle((7.2, 1.0), 2.4, 3.6, fc="#C7B4E0", ec=INK)); lbl(ax, 8.4, 2.8, "θ = ?", 18, NAVY, bold=True)
    save(f, "we14_mix.png")
    f, ax = blank(6.4, 4.4, (0, 10), (0, 7)); ax.add_patch(Rectangle((1.5, 0.8), 3.5, 4.0, fc="#A0C4E8", ec=INK)); ax.add_patch(Rectangle((3.0, 2.0), 0.4, 3.6, fc="#888", ec=INK)); lbl(ax, 3.2, 6.0, "heater", 13)
    lbl(ax, 3.3, 0.35, "0.50 kg water", 13); lbl(ax, 7.6, 5.2, "12 V, 4.0 A", 16, NAVY, bold=True); lbl(ax, 7.6, 4.0, "for 300 s", 16, NAVY); lbl(ax, 7.6, 2.6, "rise 6.9 K", 16, RED, bold=True)
    save(f, "we14_elec.png")
    f, ax = graph("time", "temperature (°C)", 6, 4.3); ax.plot([0, 2, 6, 7.5], [20, 100, 100, 108], color=BLUE, lw=3); ax.text(1.0, 70, "heating\nmcΔθ", fontsize=13, color=NAVY); ax.text(4, 103, "boiling: mL", fontsize=13, color=RED, ha="center"); ax.set_xticks([]); ax.set_ylim(0, 120)
    save(f, "we14_steam.png")
    f, ax = blank(6.4, 4.2, (0, 10), (0, 6.5)); ax.add_patch(Rectangle((3.5, 0.6), 1.2, 5.4, fc="#E2C9A6", ec=INK, hatch="//")); lbl(ax, 1.7, 5.2, "inside 20 °C", 15, RED); lbl(ax, 7.4, 5.2, "outside 5 °C", 15, BLUE)
    force(ax, 1.0, 3.0, 3.4, 3.0, None, col=RED); force(ax, 4.8, 3.0, 7.2, 3.0, None, col=RED); lbl(ax, 4.1, 0.25, "wall: 20 m², U = 0.30 W m⁻² K⁻¹", 13)
    save(f, "we14_u.png")
    f, ax = blank(6.4, 4, (0, 10), (0, 6)); ax.add_patch(Rectangle((1, 1), 3, 3, fc="#E8F4FF", ec=BLUE, lw=2)); lbl(ax, 2.5, 2.5, "0.050 kg\nice at 0 °C", 14)
    arrow(ax, 4.4, 2.5, 5.6, 2.5, col=GREEN); ax.add_patch(Rectangle((6, 1), 3, 3, fc="#A0C4E8", ec=BLUE, lw=2)); lbl(ax, 7.5, 2.5, "water\nat 0 °C", 14); lbl(ax, 5, 5.2, "L = 3.34 × 10⁵ J kg⁻¹", 15, NAVY)
    save(f, "we14_ice.png")

WE = [
    dict(L=1, rep="Heating and cooling", t="Heating and cooling", img="we14_q.png",
         q="(a) Find the heat needed to warm 2.0 kg of water by 20 K. (b) Find the heat given out when 0.50 kg of copper cools by 40 K. (c(water) = 4180, c(copper) = 390 J kg⁻¹ K⁻¹)",
         steps=["Q = mcΔθ", "(a) Q = 2.0 × 4180 × 20 = 1.67 × 10⁵ J (gained)", "(b) Q = 0.50 × 390 × 40 = 7800 J (lost)"], ans="1.67 × 10⁵ J; 7800 J",
         yt=("How much heat is needed to warm 0.25 kg of aluminium from 20 °C to 60 °C? (c = 910 J kg⁻¹ K⁻¹)", "0.25 × 910 × 40 = 9100 J")),
    dict(L=1, after="Heating and cooling", t="Mixing hot and cold water", img="we14_mix.png",
         q="0.20 kg of water at 80 °C is mixed with 0.30 kg of water at 20 °C. Ignoring heat losses, find the final temperature.",
         steps=["Heat lost by hot water = heat gained by cold water", "0.20 × 4180 × (80 − θ) = 0.30 × 4180 × (θ − 20)", "c cancels: 16 − 0.20θ = 0.30θ − 6", "22 = 0.50θ"], ans="θ = 44 °C",
         yt=("1.0 kg of water at 60 °C is mixed with 1.0 kg at 20 °C. Find the final temperature.", "Equal masses: halfway, 40 °C")),
    dict(L=2, after="The idea", t="c of water by the electrical method", img="we14_elec.png",
         q="A 12 V heater carrying 4.0 A heats 0.50 kg of water for 300 s. The temperature rises by 6.9 K. Find the specific heat capacity of water.",
         steps=["Electrical energy supplied = VIt = 12 × 4.0 × 300 = 14 400 J", "This heats the water: 14 400 = mcΔθ = 0.50 × c × 6.9", "c = 14 400 ÷ 3.45"], ans="c = 4.2 × 10³ J kg⁻¹ K⁻¹ (4174)",
         yt=("Why is the measured value often a little too high?", "Some heat is lost to the surroundings and the container, so more energy seems to be needed than the water alone took")),
    dict(L=3, rep="Water to steam (HL)", t="Water to steam", img="we14_steam.png", hl=True, m=6,
         q="Find the heat needed to turn 0.20 kg of water at 20 °C into steam at 100 °C. (c = 4180 J kg⁻¹ K⁻¹, L(vaporisation) = 2.3 × 10⁶ J kg⁻¹)",
         steps=["Heat to warm to 100 °C: mcΔθ = 0.20 × 4180 × 80 = 66 880 J", "Heat to boil at 100 °C: mL = 0.20 × 2.3 × 10⁶ = 4.6 × 10⁵ J", "Total = 66 880 + 460 000 = 526 880 J"],
         ans="5.3 × 10⁵ J", yt=("How much heat is needed to boil away 0.050 kg of water already at 100 °C?", "0.050 × 2.3 × 10⁶ = 1.15 × 10⁵ J")),
    dict(L=0, t="Melting ice", img="we14_ice.png", hl=True,
         q="How much heat is needed to melt 0.050 kg of ice at 0 °C? (Specific latent heat of fusion of ice = 3.34 × 10⁵ J kg⁻¹)",
         steps=["At the melting point the temperature does not change, so use Q = mL", "Q = 0.050 × 3.34 × 10⁵"], ans="1.67 × 10⁴ J",
         yt=("A 2.0 kW kettle element is used to melt ice. How much ice at 0 °C could it melt in 60 s?", "Energy = 2000 × 60 = 1.2 × 10⁵ J; m = 1.2 × 10⁵ ÷ 3.34 × 10⁵ = 0.36 kg")),
    dict(L=4, after="U-value", t="Heat lost through a wall", img="we14_u.png",
         q="A wall has an area of 20 m² and a U-value of 0.30 W m⁻² K⁻¹. Inside is 20 °C and outside is 5 °C. Find the rate of heat loss through the wall.",
         steps=["Heat flow rate = U-value × area × temperature difference", "Temperature difference = 20 − 5 = 15 K", "Rate = 0.30 × 20 × 15"], ans="90 W (90 J every second)",
         yt=("A single-glazed window (U = 5.0) of area 2.0 m² has the same temperatures. Find the heat loss rate.", "5.0 × 2.0 × 15 = 150 W: much more than the whole wall")),
]
