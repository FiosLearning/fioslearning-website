"""Chapter 9 worked examples (Density, Pressure and Gravity)."""
from wedraw import *

def planet(ax, x, y, r, col="#3F7FBF", t=None):
    ax.add_patch(Circle((x, y), r, fc=col, ec=NAVY, lw=2))
    if t: lbl(ax, x, y, t, 15, "white", bold=True)

def art():
    f, ax = blank(6.5, 4.4, (0, 10), (0, 6.5)); ground(ax, 0.5, 9.5, 0.8)
    ax.add_patch(Rectangle((1.0, 0.8), 3.2, 0.5, fc="#DDD", ec=INK)); lbl(ax, 2.6, 1.05, "balance", 12)
    ax.add_patch(Polygon([[1.6, 1.3], [3.6, 1.3], [3.8, 4.2], [1.4, 4.2]], fc="none", ec=INK, lw=2)); ax.add_patch(Polygon([[1.62, 1.35], [3.58, 1.35], [3.7, 3.2], [1.5, 3.2]], fc="#B9D4EE", ec="none"))
    lbl(ax, 2.6, 4.7, "beaker 33 g", 14); lbl(ax, 7.0, 4.0, "+ 100 cm³ of liquid", 15, BLUE); lbl(ax, 7.0, 2.8, "total 113 g", 16, NAVY, bold=True)
    save(f, "we09_density.png")
    f, ax = blank(6.5, 4, (0, 10), (0, 6)); ground(ax, 0.5, 9.5, 1.0)
    block(ax, 3.0, 1.0, 4.0, 1.6, "", fc="#FFF6DA", ec=GOLD); force(ax, 5, 4.8, 5, 2.7, "F = 500 N", side=(1.4, 0)); dim(ax, 3.0, 0.45, 7.0, 0.45, "A = 0.25 m²", off=(0, -0.35))
    save(f, "we09_pressure.png")
    f, ax = blank(5.6, 5.2, (0, 8), (0, 8.5)); ax.add_patch(Rectangle((0.5, 0.5), 7, 6.6, fc="#B9D4EE", ec=BLUE)); lbl(ax, 4, 7.6, "air: 1.0 × 10⁵ Pa", 15, INK)
    ax.add_patch(Circle((5, 1.8), 0.5, fc=GOLD, ec=INK)); lbl(ax, 5, 1.0, "diver", 14); dim(ax, 2.0, 7.1, 2.0, 1.8, "h = 10 m", off=(-0.75, 0))
    lbl(ax, 5.3, 4.5, "ρ = 1000 kg m⁻³", 15, NAVY)
    save(f, "we09_depth.png")
    f, ax = blank(6.5, 4.6, (0, 10), (0, 7)); ax.plot([4, 4], [6.8, 4.5], color=INK, lw=1.5); ax.add_patch(Rectangle((2.5, 4.3), 3, 0.25, fc="#DDD", ec=INK)); lbl(ax, 4, 6.4, "newton balance", 12)
    ax.add_patch(Rectangle((0.8, 0.5), 6.4, 2.8, fc="#B9D4EE", ec=BLUE)); ax.plot([4, 4], [4.3, 2.4], color=INK, lw=1.5); ax.add_patch(Polygon([[3.5, 1.4], [4.6, 1.5], [4.4, 2.4], [3.6, 2.4]], fc="#9C8F7A", ec=INK))
    lbl(ax, 8.6, 5.0, "in air:\n4.9 N", 15, NAVY); lbl(ax, 8.6, 2.3, "in water:\n3.0 N", 15, BLUE); force(ax, 4.05, 0.3, 4.05, 1.4, None, col=GREEN); lbl(ax, 5.4, 0.85, "upthrust", 14, GREEN)
    save(f, "we09_upthrust.png")
    f, ax = blank(7, 3, (0, 10), (0, 4)); planet(ax, 2, 2, 0.8, "#9DB7D8", "10 kg"); planet(ax, 8, 2, 0.8, "#9DB7D8", "10 kg"); dim(ax, 2, 0.6, 8, 0.6, "d = 0.5 m", off=(0, -0.35))
    force(ax, 2.9, 2, 4.0, 2, "F", side=(0, 0.4)); force(ax, 7.1, 2, 6.0, 2, "F", side=(0, 0.4))
    save(f, "we09_masses.png")
    f, ax = blank(6.5, 4.4, (0, 10), (0, 6.6)); planet(ax, 3, 3.3, 1.5, t="Earth"); ax.add_patch(Circle((3, 3.3), 3.0, fc="none", ec=MUTE, ls="--", lw=1.5))
    dim(ax, 3, 3.3, 4.5, 3.3, "", off=(0, 0)); lbl(ax, 3.75, 3.75, "R", 16, "white", bold=True); lbl(ax, 7.8, 5.4, "at 2R:\ng is ¼ as big", 15, RED)
    save(f, "we09_g.png")
    f, ax = blank(6.5, 4.4, (0, 10), (0, 6.6)); planet(ax, 3, 2.5, 1.5, t="Earth"); force(ax, 3, 4.1, 6.5, 6.2, "v = ?", col=GREEN, side=(-0.3, 0.45)); lbl(ax, 7.6, 2.0, "escape:\nnever falls back", 15, NAVY)
    save(f, "we09_escape.png")
    f, ax = blank(6.5, 4.0, (0, 10), (0, 6)); planet(ax, 2.6, 3, 1.0, "#BBBBBB", "Moon"); dim(ax, 2.6, 3, 3.6, 3, "", off=(0, 0)); lbl(ax, 6.8, 4.2, "M = 7.35 × 10²² kg", 15, NAVY); lbl(ax, 6.8, 3.0, "R = 1.74 × 10⁶ m", 15, NAVY); lbl(ax, 6.8, 1.8, "g = ?", 17, RED, bold=True)
    save(f, "we09_moon.png")

G = "6.7 × 10⁻¹¹ N m² kg⁻²"
WE = [
    dict(L=1, rep="Density of a liquid", t="Density of a liquid", img="we09_density.png",
         q="An empty beaker has a mass of 33 g. After 100 cm³ of a liquid is added the mass is 113 g. Find the density of the liquid in g cm⁻³ and in kg m⁻³.",
         steps=["Mass of liquid = 113 − 33 = 80 g", "ρ = m ÷ V = 80 ÷ 100 = 0.80 g cm⁻³", "1 g cm⁻³ = 1000 kg m⁻³, so ρ = 0.80 × 1000"], ans="0.80 g cm⁻³ = 800 kg m⁻³",
         yt=("A block of aluminium has a mass of 540 g and a volume of 200 cm³. Find its density in kg m⁻³.", "540 ÷ 200 = 2.7 g cm⁻³ = 2700 kg m⁻³")),
    dict(L=2, rep="Pressure", t="Pressure", img="we09_pressure.png",
         q="A force of 500 N acts on an area of 0.25 m². Find the pressure.", steps=["P = F ÷ A", "P = 500 ÷ 0.25"], ans="2000 Pa",
         yt=("A 60 kg person stands on one foot of area 0.015 m². Find the pressure on the floor.", "F = 60 × 9.8 = 588 N; P = 588 ÷ 0.015 = 3.9 × 10⁴ Pa")),
    dict(L=2, rep="Ten metres down", t="Ten metres down", img="we09_depth.png",
         q="Find the pressure due to the water, and the total (absolute) pressure, 10 m deep in water. (Atmospheric pressure = 1.0 × 10⁵ Pa)",
         steps=["Pressure due to the water: P = hρg", "= 10 × 1000 × 9.8 = 9.8 × 10⁴ Pa", "Absolute pressure = atmospheric + water", "= 1.0 × 10⁵ + 9.8 × 10⁴"], ans="9.8 × 10⁴ Pa; 1.98 × 10⁵ Pa",
         yt=("Find the pressure due to the water at the bottom of a 2.0 m deep swimming pool.", "2.0 × 1000 × 9.8 = 1.96 × 10⁴ Pa")),
    dict(L=3, after="Buoyancy force (upthrust)", t="Upthrust on a stone", img="we09_upthrust.png",
         q="A stone weighs 4.9 N in air. Hanging in water from a newton balance, it reads 3.0 N. Find the upthrust. Why does the reading drop?",
         steps=["Upthrust = weight in air − apparent weight in water", "= 4.9 − 3.0 = 1.9 N", "The water pushes up on the stone, so the balance has less to hold up"], ans="1.9 N upwards",
         yt=("A block weighs 12 N in air and 7 N in water. Find the upthrust.", "12 − 7 = 5 N")),
    dict(L=3, rep="Two 10 kg masses", t="Gravity between two masses", img="we09_masses.png",
         q="Find the gravitational force between two 10 kg masses 0.5 m apart. (G = %s)" % G,
         steps=["F = Gm₁m₂ ÷ d²", "F = 6.7 × 10⁻¹¹ × 10 × 10 ÷ 0.5²", "= 6.7 × 10⁻⁹ ÷ 0.25"], ans="2.7 × 10⁻⁸ N: far too small to notice",
         yt=("What happens to the force if the distance is doubled to 1.0 m?", "It becomes a quarter: 6.7 × 10⁻⁹ N (inverse square law)")),
    dict(L=4, rep="g at the Earth's surface", t="g at the Earth's surface", img="we09_g.png",
         q="The Earth has mass 6.0 × 10²⁴ kg and radius 6.4 × 10⁶ m. Find g at the surface and at a distance 2R from the centre.",
         steps=["g = GM ÷ R²", "= 6.7 × 10⁻¹¹ × 6.0 × 10²⁴ ÷ (6.4 × 10⁶)²", "= 4.02 × 10¹⁴ ÷ 4.10 × 10¹³ = 9.8 m s⁻²", "At 2R the distance doubles, so g is ¼: 9.8 ÷ 4 = 2.5 m s⁻²"],
         ans="9.8 m s⁻²; about 2.5 m s⁻²", yt=("Find g at a distance 3R from the Earth's centre.", "9.8 ÷ 9 = 1.1 m s⁻²")),
    dict(L=4, rep="Escaping the Earth (HL)", t="Escape velocity", img="we09_escape.png", hl=True,
         q="Find the escape velocity from the Earth's surface. (M = 6.0 × 10²⁴ kg, R = 6.4 × 10⁶ m)",
         steps=["v = √(2GM ÷ R)", "2GM = 2 × 6.7 × 10⁻¹¹ × 6.0 × 10²⁴ = 8.04 × 10¹⁴", "v = √(8.04 × 10¹⁴ ÷ 6.4 × 10⁶) = √(1.26 × 10⁸)"], ans="1.1 × 10⁴ m s⁻¹ (about 11 km s⁻¹)",
         yt=("Find the escape velocity from the Moon (M = 7.35 × 10²² kg, R = 1.74 × 10⁶ m).", "√(2 × 6.7 × 10⁻¹¹ × 7.35 × 10²² ÷ 1.74 × 10⁶) = 2.4 × 10³ m s⁻¹")),
    dict(L=4, after="g at the Earth's surface", t="Gravity on the Moon", img="we09_moon.png",
         q="The Moon has mass 7.35 × 10²² kg and radius 1.74 × 10⁶ m. Find g on the Moon's surface.",
         steps=["g = GM ÷ R²", "= 6.7 × 10⁻¹¹ × 7.35 × 10²² ÷ (1.74 × 10⁶)²", "= 4.92 × 10¹² ÷ 3.03 × 10¹²"], ans="1.6 m s⁻² (about one sixth of the Earth's)",
         yt=("Mars has mass 6.4 × 10²³ kg and radius 3.4 × 10⁶ m. Find g on Mars.", "6.7 × 10⁻¹¹ × 6.4 × 10²³ ÷ (3.4 × 10⁶)² = 3.7 m s⁻²")),
]
