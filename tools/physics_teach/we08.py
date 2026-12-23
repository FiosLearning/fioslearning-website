"""Chapter 8 worked examples (Force, Mass and Momentum)."""
from wedraw import *

def trolleys(name, m1, v1, m2, v2, after=None):
    f, ax = blank(7, 3.4, (0, 10), (0, 4.6)); ground(ax, 0.3, 9.7, 1.0)
    for x, m, v, c in ((1.2, m1, v1, BLUE), (6.0, m2, v2, GOLD)):
        block(ax, x, 1.25, 2.0, 1.0, m, fc=SOFT if c == BLUE else "#FFF6DA", ec=c, size=16)
        for dx in (0.4, 1.6): ax.add_patch(Circle((x + dx, 1.12), 0.13, fc=INK))
        if v: 
            if v.startswith("←"): force(ax, x + 1.7, 3.0, x + 0.3, 3.0, v[1:], col=GREEN, side=(0, 0.4))
            else: force(ax, x + 0.3, 3.0, x + 1.7, 3.0, v, col=GREEN, side=(0, 0.4))
    if after: lbl(ax, 5, 0.45, after, 14, MUTE)
    return save(f, name)

def art():
    f, ax = blank(7, 3, (0, 10), (0, 4)); ground(ax, 0.3, 9.7, 1.0); car(ax, 2.5, 1.0); force(ax, 5.2, 1.65, 8.0, 1.65, "a = 2.5 m s⁻²", col=GREEN, side=(0, 0.45)); lbl(ax, 3.7, 3.4, "1200 kg", 16, NAVY, bold=True)
    save(f, "we08_car.png")
    f, ax = blank(7, 4.2, (0, 10), (0, 6))
    for x, g, t in ((2.5, 9.8, "Earth"), (7.5, 1.6, "Moon")):
        ax.add_patch(Circle((x, 3.9), 0.35, fc="#3F7FBF" if t == "Earth" else "#BBBBBB", ec=INK)); ax.plot([x, x], [1.6, 3.5], color=NAVY, lw=6)
        force(ax, x + 0.7, 3.0, x + 0.7, 3.0 - g * 0.22, "W = ?", side=(0.85, 0)); lbl(ax, x, 0.9, "%s: g = %s m s⁻²" % (t, g), 14)
    lbl(ax, 5, 5.5, "m = 70 kg in both places", 15, NAVY, bold=True)
    save(f, "we08_moon.png")
    f, ax = blank(7, 3, (0, 10), (0, 4)); ground(ax, 0.3, 9.7, 1.0); car(ax, 3.6, 1.0)
    force(ax, 6.1, 1.65, 9.4, 1.65, "3000 N", col=GREEN, side=(0, 0.45)); force(ax, 3.5, 1.65, 1.4, 1.65, "600 N", side=(0, 0.45)); lbl(ax, 4.8, 3.4, "1000 kg", 16, NAVY, bold=True)
    save(f, "we08_net.png")
    trolleys("we08_stick.png", "2 kg", "3 m s⁻¹", "1 kg", None, "they stick together")
    trolleys("we08_opp.png", "3 kg", "4 m s⁻¹", "1 kg", "←2 m s⁻¹", "east is positive →")
    f, ax = blank(7, 4.6, (0, 12), (0, 8)); ax.add_patch(Rectangle((0, 0.6), 2.0, 6.4, fc="#C9B89A", ec=INK)); ground(ax, 0, 12, 0.6)
    import numpy as np; t = np.linspace(0, 1, 40); ax.plot(2 + 9 * t, 7.0 - 6.4 * t ** 2, color=RED, lw=2.5, ls="--"); ball(ax, 2.2, 7.0, r=0.25)
    force(ax, 2.5, 7.35, 4.4, 7.35, "40 m s⁻¹", col=GREEN, side=(0, 0.4)); dim(ax, 0.6, 0.6, 0.6, 7.0, "", off=(0, 0)); lbl(ax, 1.0, 3.8, "200 m", 15, INK, ha="left"); dim(ax, 2.0, 0.25, 11.0, 0.25, "range = ?", off=(0, 0.4))
    save(f, "we08_cliff.png")
    f, ax = blank(7, 4.0, (0, 10), (0, 6)); ax.add_patch(Polygon([[1, 2.5], [4.2, 2.5], [5.2, 3.0], [4.2, 3.5], [1, 3.5]], fc="#9DB7D8", ec=NAVY, lw=2))
    force(ax, 5.4, 3.0, 8.6, 3.0, "1000 m s⁻¹", col=GREEN, side=(0, 0.4)); force(ax, 3.0, 2.4, 3.0, 0.4, "gas 2000 m s⁻¹", side=(1.6, 0)); lbl(ax, 2.7, 4.2, "400 kg (20 kg of it is gas)", 14, NAVY)
    save(f, "we08_space.png")

WE = [
    dict(L=1, rep="Accelerating a car", t="F = ma", img="we08_car.png",
         q="A 1200 kg car accelerates at 2.5 m s⁻². What resultant force acts on it?", steps=["F = ma", "F = 1200 × 2.5"], ans="3000 N",
         yt=("A resultant force of 450 N acts on a 90 kg cyclist and bike. Find the acceleration.", "a = F ÷ m = 450 ÷ 90 = 5.0 m s⁻²")),
    dict(L=1, after="Weight", t="Weight on the Earth and the Moon", img="we08_moon.png",
         q="An astronaut has a mass of 70 kg. Find her weight on the Earth (g = 9.8 m s⁻²) and on the Moon (g = 1.6 m s⁻²). What is her mass on the Moon?",
         steps=["Weight W = mg", "Earth: W = 70 × 9.8 = 686 N", "Moon: W = 70 × 1.6 = 112 N", "Mass is the amount of matter, so it does not change"], ans="686 N; 112 N; still 70 kg",
         yt=("A rover weighs 1470 N on the Earth. Find its mass and its weight on Mars (g = 3.7 m s⁻²).", "m = 1470 ÷ 9.8 = 150 kg; W = 150 × 3.7 = 555 N")),
    dict(L=1, after="Weight on the Earth and the Moon", t="When friction acts", img="we08_net.png",
         q="A 1000 kg car has a driving force of 3000 N. Friction and air resistance total 600 N. Find its acceleration.",
         steps=["Find the resultant force first: 3000 − 600 = 2400 N", "F = ma, so a = F ÷ m", "a = 2400 ÷ 1000"], ans="2.4 m s⁻²",
         yt=("A 50 kg box is pushed with 200 N against 80 N of friction. Find its acceleration.", "Resultant 120 N; a = 120 ÷ 50 = 2.4 m s⁻²")),
    dict(L=3, rep="Trolleys that stick together", t="Trolleys that stick together", img="we08_stick.png",
         q="A 2 kg trolley moving at 3 m s⁻¹ hits a stationary 1 kg trolley and they stick together. Find their common velocity.",
         steps=["Momentum before = 2 × 3 + 1 × 0 = 6 kg m s⁻¹", "Momentum after = (2 + 1) × v = 3v", "Conservation of momentum: 3v = 6"], ans="2 m s⁻¹",
         yt=("A 1500 kg car at 10 m s⁻¹ hits a stationary 1000 kg car and they lock together. Find their velocity.", "15 000 = 2500v; v = 6.0 m s⁻¹")),
    dict(L=3, rep="Opposite directions", t="Moving in opposite directions", img="we08_opp.png",
         q="A 3 kg trolley at 4 m s⁻¹ east hits a 1 kg trolley moving at 2 m s⁻¹ west. They stick together. Find their velocity.",
         steps=["East is positive, so the 1 kg trolley has velocity −2 m s⁻¹", "Momentum before = 3 × 4 + 1 × (−2) = 12 − 2 = 10 kg m s⁻¹", "Momentum after = 4v", "4v = 10, so v = 2.5 m s⁻¹"],
         ans="2.5 m s⁻¹ east", yt=("A 60 kg skater at 3 m s⁻¹ catches a 40 kg skater moving towards her at 2 m s⁻¹. Find their common velocity.", "180 − 80 = 100v; v = 1.0 m s⁻¹ in the first skater's direction")),
    dict(L=4, rep="Thrown from a cliff", t="Thrown from a cliff", img="we08_cliff.png", m=8,
         q="A stone is thrown horizontally at 40 m s⁻¹ from the top of a 200 m cliff. Find the time to land, the horizontal distance and the final vertical velocity.",
         steps=["Vertical: u = 0, s = 200 m, a = 9.8. s = ½gt², so t = √(2 × 200 ÷ 9.8) = 6.39 s", "Horizontal velocity stays 40 m s⁻¹: distance = 40 × 6.39 = 256 m",
                "Vertical velocity: v = u + at = 0 + 9.8 × 6.39 = 62.6 m s⁻¹"], ans="6.39 s; 256 m; 62.6 m s⁻¹ downwards",
         yt=("A ball rolls off a 1.25 m high table at 3.0 m s⁻¹. How far from the table does it land?", "t = √(2 × 1.25 ÷ 9.8) = 0.505 s; 3.0 × 0.505 = 1.5 m")),
    dict(L=4, rep="A spacecraft (HL)", t="A spacecraft fires its thruster", img="we08_space.png", hl=True, m=8,
         q="A 400 kg spacecraft moves at 1000 m s⁻¹. It ejects 20 kg of gas at 2000 m s⁻¹ at right angles to its motion. Find its new velocity.",
         steps=["Original direction (x): 400 × 1000 = 380 vₓ, so vₓ = 1053 m s⁻¹", "At right angles (y): 0 = 20 × 2000 + 380 vᵧ, so vᵧ = −105 m s⁻¹",
                "Speed = √(1053² + 105²) = 1058 m s⁻¹", "Angle: tan θ = 105 ÷ 1053, θ = 5.7° away from the side the gas went"], ans="1058 m s⁻¹ at 5.7° to the original direction",
         yt=("An astronaut of total mass 100 kg drifts at 2.0 m s⁻¹. She throws a 5 kg tool at 10 m s⁻¹ at right angles to her motion. Find her new speed.", "Along: 100 × 2.0 = 95vₓ, vₓ = 2.11 m s⁻¹; across: 0 = 50 + 95vᵧ, vᵧ = −0.53 m s⁻¹; speed = √(2.11² + 0.53²) = 2.17 m s⁻¹")),
]
