"""Chapter 10 worked examples (Work, Energy and Power)."""
from wedraw import *

def art():
    f, ax = blank(7, 4.2, (0, 10), (0, 6))
    ground(ax, 0.5, 9.5); block(ax, 2.0, 1.0, 1.8, 1.4, "box"); force(ax, 3.9, 1.7, 6.0, 1.7, "F = 20 N", side=(0.1, 0.5))
    block(ax, 6.6, 1.0, 1.8, 1.4, "", fc="none", ec=MUTE); dim(ax, 2.9, 3.0, 7.5, 3.0, "s = 5.0 m", off=(0, 0.35))
    save(f, "we10_box.png")
    f, ax = blank(7, 4.6, (0, 10), (0, 7))
    ground(ax, 0.5, 9.5); 
    for i in range(5): ax.add_patch(Rectangle((2 + i * 1.2, 1.0), 1.2 + (4 - i) * 0, 0.3 * (i + 1) * 1.0, fc="none", ec="none"))
    xs = [2, 3.2, 4.4, 5.6, 6.8]
    for i, x in enumerate(xs): ax.add_patch(Rectangle((x, 1.0), 1.2 * (5 - i), 0.6, fc=SOFT, ec=BLUE, lw=1.5)) if False else None
    for i in range(5): ax.add_patch(Rectangle((2 + i * 1.2, 1.0), 1.2, 0.6 * (i + 1), fc=SOFT, ec=BLUE, lw=1.5))
    block(ax, 7.4, 4.0, 0.8, 0.7, "bag", fc="#FFF6DA", ec=GOLD, size=12); force(ax, 7.8, 4.7, 7.8, 6.2, "lift", col=GREEN, side=(0.7, 0))
    force(ax, 7.8, 4.0, 7.8, 2.8, "W = mg", side=(1.0, 0))
    dim(ax, 1.2, 1.0, 1.2, 4.0, "h = 3.0 m", off=(-0.2, 0)); ax.texts[-1].set_ha("right")
    save(f, "we10_stairs.png")
    f, ax = blank(7, 3.6, (0, 10), (0, 5))
    ground(ax, 0.3, 9.7)
    ax.add_patch(FancyBboxPatch((2.0, 1.25), 4.0, 1.1, boxstyle="round,pad=0,rounding_size=0.3", fc=BLUE, ec=NAVY, lw=2))
    ax.add_patch(FancyBboxPatch((2.8, 2.35), 2.2, 0.8, boxstyle="round,pad=0,rounding_size=0.3", fc="#7FA7D9", ec=NAVY, lw=2))
    for x in (2.8, 5.2): ax.add_patch(Circle((x, 1.25), 0.4, fc=INK, ec=INK))
    force(ax, 6.2, 2.0, 8.4, 2.0, "v = 25 m s⁻¹", col=GREEN, side=(0, 0.45)); lbl(ax, 4.0, 4.2, "m = 1200 kg", 15, NAVY, bold=True)
    save(f, "we10_car.png")
    f, ax = blank(6, 5.2, (0, 8), (0, 7))
    ground(ax, 0.5, 7.5); ball(ax, 3.0, 6.0, t="m = 0.50 kg, at rest"); ball(ax, 3.0, 1.4, col="#F3D27A")
    arrow(ax, 3.0, 5.4, 3.0, 2.0, col=MUTE, lw=2, ls="--"); dim(ax, 1.4, 1.0, 1.4, 6.0, "h = 5.0 m", off=(-0.55, 0))
    lbl(ax, 5.5, 4.4, "PE → KE", 16, BLUE, bold=True); lbl(ax, 4.9, 1.45, "v = ?", 16, RED, bold=True)
    save(f, "we10_drop.png")
    f, ax = blank(6.5, 5, (0, 9), (0, 7))
    ground(ax, 0.5, 8.5); ax.plot([2, 2, 6.5], [1, 6.2, 6.2], color=NAVY, lw=5); ax.plot([2, 3.5], [5.2, 6.2], color=NAVY, lw=3)
    ax.plot([6.0, 6.0], [6.2, 3.2], color=INK, lw=1.5); block(ax, 5.5, 2.4, 1.0, 0.8, "load", fc="#FFF6DA", ec=GOLD, size=12)
    force(ax, 7.2, 2.4, 7.2, 5.4, "raised 12 m in 20 s", col=GREEN, side=(0.2, 0)); ax.texts[-1].set_ha("left"); ax.texts[-1].set_x(7.4)
    lbl(ax, 6.0, 1.6, "m = 400 kg", 14, NAVY)
    save(f, "we10_crane.png")
    bars("we10_motor.png", [("electrical\nenergy in", 500, BLUE), ("useful\nPE gained", 350, GREEN), ("wasted\n(heat, sound)", 150, RED)], "Energy each second")
    f, ax = blank(7, 4.8, (0, 10), (0, 7))
    ax.add_patch(Polygon([[0.3, 1], [0.3, 6], [3.2, 6], [5.5, 1.0]], fc="#DDE7D5", ec="none"))
    ax.add_patch(Rectangle((0.5, 5.0), 2.0, 0.9, fc="#7FB3E0", ec=BLUE)); lbl(ax, 1.5, 5.45, "upper lake", 12, NAVY)
    ax.plot([2.5, 4.3, 6.6], [5.2, 2.0, 1.6], color=BLUE, lw=4); ax.add_patch(Circle((6.9, 1.6), 0.4, fc=GOLD, ec=INK)); lbl(ax, 6.9, 2.4, "turbine", 12)
    ax.add_patch(Rectangle((7.4, 1.0), 2.3, 0.8, fc="#7FB3E0", ec=BLUE)); lbl(ax, 8.55, 1.4, "lower lake", 12, NAVY)
    dim(ax, 0.2 + 9.4, 1.0, 9.6, 5.5, "h = 280 m", off=(-0.95, 0)); ground(ax, 0.3, 9.9, 1.0)
    lbl(ax, 4.6, 4.3, "1000 kg of water\nevery second", 13, BLUE)
    save(f, "we10_pumped.png")

WE = [
    dict(L=1, rep="Pushing a box", t="Pushing a box", img="we10_box.png",
         q="A force of 20 N pushes a box 5.0 m across the floor, in the direction of the force. How much work is done?",
         steps=["Write the formula: W = Fs", "Substitute: W = 20 × 5.0", "Units: newtons × metres = joules"], ans="W = 100 J",
         yt=("A 35 N force pulls a sledge 8.0 m along level snow, in the direction of the pull. Find the work done.", "W = Fs = 35 × 8.0 = 280 J")),
    dict(L=1, after="Pushing a box", t="Carrying a bag upstairs", img="we10_stairs.png",
         q="A student carries a 4.0 kg bag up stairs to a height of 3.0 m. How much work is done against gravity? (g = 9.8 m s⁻²)",
         steps=["The force needed is the bag's weight: F = mg = 4.0 × 9.8 = 39.2 N", "The displacement in the direction of that force is the height: s = 3.0 m",
                "W = Fs = 39.2 × 3.0"], ans="W = 118 J (about 120 J)",
         yt=("A 60 kg climber goes up a 15 m climbing wall. How much work is done against gravity?", "F = mg = 588 N; W = 588 × 15 = 8820 J (8.8 × 10³ J)"),
         note="Point out that walking along a level corridor does no work against gravity: there is no displacement in the direction of the weight."),
    dict(L=2, rep="Two quick ones", t="Kinetic energy of a car", img="we10_car.png", m=5,
         q="A 1200 kg car travels at 25 m s⁻¹. Find its kinetic energy. What is its kinetic energy if its speed halves?",
         steps=["Eₖ = ½mv²", "Eₖ = ½ × 1200 × 25² = ½ × 1200 × 625", "= 375 000 J = 3.75 × 10⁵ J",
                "Halving v divides v² by 4, so Eₖ = 375 000 ÷ 4 = 93 750 J"], ans="3.75 × 10⁵ J; 9.4 × 10⁴ J",
         yt=("A 0.15 kg hurley ball (sliotar) is struck at 40 m s⁻¹. Find its kinetic energy.", "Eₖ = ½ × 0.15 × 40² = 120 J")),
    dict(L=2, rep="Speed at the bottom", t="Speed at the bottom", img="we10_drop.png", m=5,
         q="A 0.50 kg ball is dropped from rest from a height of 5.0 m. Ignoring air resistance, find its speed just before it lands.",
         steps=["PE lost = mgh = 0.50 × 9.8 × 5.0 = 24.5 J", "Conservation of energy: KE gained = PE lost", "½ × 0.50 × v² = 24.5, so v² = 98",
                "v = √98"], ans="v = 9.9 m s⁻¹",
         yt=("A stone falls from rest from a bridge 20 m above a river. Find its speed as it hits the water (ignore air resistance).", "v² = 2gh = 2 × 9.8 × 20 = 392; v = 19.8 m s⁻¹"),
         note="Ask: does the mass matter? It cancels (mgh = ½mv²), so every object dropped from 5.0 m lands at the same speed if air resistance is ignored."),
    dict(L=3, rep="Power", t="Power of a crane", img="we10_crane.png",
         q="A crane lifts a 400 kg load through a height of 12 m in 20 s at a steady speed. Find the power of the crane.",
         steps=["Work done = potential energy gained = mgh", "W = 400 × 9.8 × 12 = 47 040 J", "P = W ÷ t = 47 040 ÷ 20"], ans="P = 2352 W (about 2.4 kW)",
         yt=("A lift raises 800 kg through 30 m in 40 s. Find the power output of the lift motor.", "W = 800 × 9.8 × 30 = 235 200 J; P = 235 200 ÷ 40 = 5880 W (5.9 kW)")),
    dict(L=3, after="Efficiency", t="Efficiency of a motor", img="we10_motor.png",
         q="Each second, an electric motor takes in 500 J of electrical energy and gives a load 350 J of potential energy. Find its efficiency. Where does the rest go?",
         steps=["% efficiency = (useful output ÷ input) × 100", "= (350 ÷ 500) × 100", "The other 150 J each second is wasted, mostly as heat (and some sound)"],
         ans="70%",
         yt=("A 60 W bulb gives out 6 W of light. Find its efficiency.", "(6 ÷ 60) × 100 = 10%; the other 54 W becomes heat")),
    dict(L=3, after="Energy sources", t="Turlough Hill: power from falling water", img="we10_pumped.png",
         q="At a pumped-storage station like Turlough Hill, Co. Wicklow, suppose 1000 kg of water falls 280 m every second. What is the maximum power it could give? (These figures are for this question.)",
         steps=["Energy lost by the water each second = mgh", "= 1000 × 9.8 × 280 = 2 744 000 J every second", "P = E ÷ t = 2 744 000 ÷ 1"],
         ans="2.7 × 10⁶ W (2.7 MW), less in practice because no turbine is 100% efficient",
         yt=("If the turbines in that example are 80% efficient, what power do they produce?", "0.80 × 2.744 MW = 2.2 MW (2.2 × 10⁶ W)"),
         note="Turlough Hill is a real ESB station; the mass flow and height here are values set for the question, not ESB's figures."),
]
