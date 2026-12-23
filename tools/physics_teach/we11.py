"""Chapter 11 worked examples (Circular Motion)."""
from wedraw import *

def art():
    f, ax = blank(6, 4.6, (0, 9), (0, 7)); ax.add_patch(Circle((4.5, 3.5), 2.6, fc="none", ec=MUTE, ls="--", lw=1.5)); ax.plot([4.5, 4.5 + 2.6], [3.5, 3.5], color=INK, lw=2)
    ball(ax, 7.1, 3.5, r=0.35); force(ax, 7.1, 3.9, 7.1, 6.2, "v", col=GREEN, side=(0.4, 0)); force(ax, 6.6, 3.5, 5.3, 3.5, "F", side=(0, 0.4)); lbl(ax, 5.6, 2.9, "r = 0.80 m", 14)
    save(f, "we11_whirl.png")
    f, ax = blank(6, 4.6, (0, 9), (0, 7)); ax.add_patch(Circle((4.5, 3.5), 2.4, fc="none", ec=INK, lw=6)); ax.plot([4.5, 4.5 + 2.4], [3.5, 3.5], color=INK, lw=2); lbl(ax, 5.7, 3.0, "r = 0.30 m", 14)
    from optics import angle_arc; angle_arc(ax, 4.5, 3.5, 0, 120, 1.0, "θ", size=16); lbl(ax, 4.5, 0.5, "2 revolutions per second", 15, BLUE)
    save(f, "we11_wheel.png")
    f, ax = blank(6.4, 4.6, (0, 10), (0, 7)); ax.add_patch(Circle((3.5, 3.5), 1.4, fc="#3F7FBF", ec=NAVY)); ax.add_patch(Circle((3.5, 3.5), 3.0, fc="none", ec=MUTE, ls="--"))
    ax.add_patch(Rectangle((6.3, 3.3), 0.4, 0.4, fc=GOLD, ec=INK)); dim(ax, 3.5, 3.5, 6.4, 3.5, "", off=(0, 0)); lbl(ax, 5.0, 3.95, "R", 16, INK, bold=True); force(ax, 6.5, 3.8, 6.5, 5.8, "v = ?", col=GREEN, side=(0.6, 0))
    save(f, "we11_sat.png")
    f, ax = blank(6.4, 4.6, (0, 10), (0, 7)); ax.add_patch(Circle((3, 3.5), 0.8, fc="#3F7FBF", ec=NAVY)); ax.add_patch(Circle((3, 3.5), 3.2, fc="none", ec=MUTE, ls="--"))
    ax.add_patch(Rectangle((6.05, 3.3), 0.4, 0.4, fc=GOLD, ec=INK)); lbl(ax, 8.2, 5.4, "T = 24 h", 16, NAVY, bold=True); lbl(ax, 8.2, 1.8, "R = ?", 16, RED, bold=True)
    save(f, "we11_geo.png")
    f, ax = blank(6.4, 4.6, (0, 10), (0, 7)); ax.add_patch(Circle((3.5, 3.5), 2.3, fc="#3F7FBF", ec=NAVY)); ax.add_patch(Circle((3.5, 3.5), 2.6, fc="none", ec=MUTE, ls="--"))
    ax.add_patch(Rectangle((5.95, 3.3), 0.5, 0.4, fc=GOLD, ec=INK)); lbl(ax, 8.0, 4.6, "ISS: about\n400 km up", 15, NAVY)
    save(f, "we11_iss.png")
    f, ax = blank(6.4, 4.2, (0, 10), (0, 6.5)); ax.add_patch(Arc((5, 0.5), 9, 9, theta1=40, theta2=140, color=INK, lw=8)); car(ax, 3.9, 4.6, s=0.9); force(ax, 5, 4.5, 5, 2.4, "friction → centre", side=(0, -0.5))
    lbl(ax, 5, 0.9, "r = 50 m", 15)
    save(f, "we11_bend.png")

WE = [
    dict(L=1, rep="Whirling and cornering", t="Whirling a ball", img="we11_whirl.png", m=6,
         q="A 0.50 kg ball on a string is whirled in a horizontal circle of radius 0.80 m at 4.0 m s⁻¹. Find the centripetal force. What provides it?",
         steps=["F = mv² ÷ r", "F = 0.50 × 4.0² ÷ 0.80 = 0.50 × 16 ÷ 0.80", "= 10 N", "The tension in the string provides the force"], ans="10 N, provided by the tension",
         yt=("A 0.20 kg conker is swung at 3.0 m s⁻¹ on a 0.40 m string. Find the tension needed.", "F = 0.20 × 9 ÷ 0.40 = 4.5 N")),
    dict(L=1, after="Whirling a ball", t="A car on a bend", img="we11_bend.png",
         q="A 1000 kg car goes round a bend of radius 50 m at 15 m s⁻¹. Find the centripetal force. What provides it?",
         steps=["F = mv² ÷ r = 1000 × 15² ÷ 50", "= 1000 × 225 ÷ 50 = 4500 N", "Friction between the tyres and the road provides it", "On ice there is little friction, so the car slides off at a tangent"],
         ans="4500 N, from friction", yt=("What force is needed if the same car takes the bend at 30 m s⁻¹?", "1000 × 900 ÷ 50 = 18 000 N: four times bigger")),
    dict(L=1, after="Linear speed and angular velocity", t="Angular velocity of a wheel", img="we11_wheel.png",
         q="A wheel of radius 0.30 m turns at 2 revolutions per second. Find its angular velocity and the speed of a point on its rim.",
         steps=["One revolution = 2π radians", "ω = 2 × 2π = 4π = 12.6 rad s⁻¹", "v = rω = 0.30 × 12.6"], ans="12.6 rad s⁻¹; 3.8 m s⁻¹",
         yt=("A turntable turns at 45 revolutions per minute. Find ω.", "45 ÷ 60 = 0.75 rev s⁻¹; ω = 0.75 × 2π = 4.7 rad s⁻¹")),
    dict(L=2, rep="A satellite", t="Speed and period of a satellite", img="we11_sat.png", hl=True, m=6,
         q="A satellite orbits the Earth (M = 6.0 × 10²⁴ kg) at R = 7.2 × 10⁶ m from the centre. Find its speed and its period.",
         steps=["Gravity provides the centripetal force: GMm ÷ R² = mv² ÷ R, so v = √(GM ÷ R)", "v = √(6.7 × 10⁻¹¹ × 6.0 × 10²⁴ ÷ 7.2 × 10⁶) = 7.5 × 10³ m s⁻¹",
                "T = 2πR ÷ v = 2π × 7.2 × 10⁶ ÷ 7473", "= 6.1 × 10³ s"], ans="7.5 × 10³ m s⁻¹; about 6.1 × 10³ s (1.7 hours)",
         yt=("Find the speed of a satellite at R = 1.0 × 10⁷ m.", "√(4.02 × 10¹⁴ ÷ 1.0 × 10⁷) = 6.3 × 10³ m s⁻¹")),
    dict(L=3, after="Geostationary orbit", t="Height of a geostationary orbit", img="we11_geo.png", hl=True,
         q="A geostationary satellite has a period of 24 hours. Find its orbit radius. (GM for the Earth = 4.02 × 10¹⁴ m³ s⁻²)",
         steps=["Kepler: T² = 4π²R³ ÷ GM, so R³ = GMT² ÷ 4π²", "T = 24 × 3600 = 86 400 s", "R³ = 4.02 × 10¹⁴ × 86 400² ÷ 39.5 = 7.6 × 10²²", "R = ∛(7.6 × 10²²)"],
         ans="R = 4.2 × 10⁷ m from the centre (about 36 000 km above the equator)",
         yt=("The Moon orbits at R = 3.84 × 10⁸ m. Find its period in days.", "T = 2π√(R³ ÷ GM) = 2.4 × 10⁶ s = 27 days")),
    dict(L=3, after="Weightlessness", t="Speed of the ISS", img="we11_iss.png", hl=True,
         q="The International Space Station orbits at about R = 6.8 × 10⁶ m from the Earth's centre. Find its speed. Why do the astronauts feel weightless?",
         steps=["v = √(GM ÷ R) = √(4.02 × 10¹⁴ ÷ 6.8 × 10⁶)", "= √(5.9 × 10⁷) = 7.7 × 10³ m s⁻¹", "The station and the astronauts are both in free fall towards the Earth", "Nothing pushes up on them, so they feel weightless"],
         ans="7.7 × 10³ m s⁻¹ (about 28 000 km/h); they are in free fall",
         yt=("How long does the ISS take for one orbit?", "T = 2π × 6.8 × 10⁶ ÷ 7700 = 5.5 × 10³ s (about 92 minutes)")),
]
