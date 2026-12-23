"""Chapter 5 worked examples (Speed, Displacement and Velocity)."""
from wedraw import *

def art():
    f, ax = blank(7, 3.2, (0, 10), (0, 4.4))
    ground(ax, 0.3, 9.7, 1.0); ax.add_patch(Circle((1.4, 1.5), 0.45, fc="none", ec=INK, lw=2.5)); ax.add_patch(Circle((2.6, 1.5), 0.45, fc="none", ec=INK, lw=2.5))
    ax.plot([1.4, 2.0, 2.6, 2.1, 1.4], [1.5, 2.3, 1.5, 1.5, 1.5], color=BLUE, lw=3); ax.add_patch(Circle((2.0, 2.8), 0.22, fc=GOLD))
    dim(ax, 1.4, 3.6, 9.4, 3.6, "600 m in 40 s", off=(0, 0.4)); arrow(ax, 3.3, 1.8, 5.0, 1.8, col=GREEN)
    save(f, "we05_cyclist.png")
    f, ax = blank(7, 3.6, (-1, 11), (0, 5))
    ax.plot([-0.5, 10.5], [1.2, 1.2], color=INK, lw=1.5)
    for x in range(0, 11, 2): ax.plot([x, x], [1.05, 1.35], color=INK); lbl(ax, x, 0.65, "%d" % (x * 10), 13)
    lbl(ax, 10.6, 0.65, "m", 13); arrow(ax, 0, 3.6, 5, 3.6, col=BLUE); lbl(ax, 2.5, 4.1, "50 m east", 15, BLUE)
    arrow(ax, 5, 2.6, 3, 2.6, col=RED); lbl(ax, 4.0, 2.1, "20 m west", 15, RED); arrow(ax, 0, 1.75, 3, 1.75, col=GREEN, lw=3); lbl(ax, 1.5, 2.15, "displacement", 13, GREEN)
    save(f, "we05_disp.png")
    f, ax = blank(7, 3.6, (0, 10), (0, 5))
    ax.plot([1, 3, 5, 7.5, 9], [1.4, 2.4, 1.8, 3.2, 3.0], color=MUTE, lw=4, ls="-"); ax.plot([1, 9], [1.4, 3.0], "o", color=NAVY, ms=12)
    lbl(ax, 1.0, 0.8, "Dublin", 16, NAVY, bold=True); lbl(ax, 9.0, 3.6, "Galway", 16, NAVY, bold=True); lbl(ax, 5, 4.4, "210 km in 2.5 h", 17, BLUE, bold=True)
    save(f, "we05_trip.png")
    f, ax = blank(7, 3, (0, 10), (0, 4))
    ground(ax, 0.3, 9.7, 1.0); car(ax, 1.0, 1.0); force(ax, 3.7, 1.6, 6.0, 1.6, "25 m s⁻¹", col=GREEN, side=(0, 0.45)); dim(ax, 1.0, 3.4, 9.5, 3.4, "1.0 km", off=(0, 0.35))
    save(f, "we05_car.png")
    f, ax = graph("time (s)", "displacement (m)", 6.2, 4.4)
    ax.plot([0, 8], [0, 40], color=BLUE, lw=3); ax.plot([2, 6, 6], [10, 10, 30], color=RED, lw=2, ls="--")
    ax.text(4, 7.5, "run = 4 s", fontsize=15, color=RED, ha="center"); ax.text(6.2, 20, "rise = 20 m", fontsize=15, color=RED); ax.set_xlim(0, 8.5); ax.set_ylim(0, 45)
    save(f, "we05_slope.png")
    vt("we05_journey.png", [0, 10, 25, 35], [0, 50, 50, 0], yl="displacement (m)", ann=[(5, 33, "A", BLUE), (17.5, 54, "B", BLUE), (30, 33, "C", BLUE)])

WE = [
    dict(L=1, rep="A cyclist", t="Average speed of a cyclist", img="we05_cyclist.png",
         q="A cyclist travels 600 m in 40 s. Find her average speed.", steps=["Average speed = distance ÷ time", "v = 600 ÷ 40"], ans="15 m s⁻¹",
         yt=("A runner covers 400 m in 50 s. Find the average speed.", "400 ÷ 50 = 8.0 m s⁻¹")),
    dict(L=1, after="Average speed of a cyclist", t="Distance or displacement?", img="we05_disp.png",
         q="A student walks 50 m east and then 20 m west, taking 35 s in all. Find the distance travelled, the displacement, the average speed and the average velocity.",
         steps=["Distance = 50 + 20 = 70 m (a scalar: no direction)", "Displacement = 50 − 20 = 30 m east (a vector)", "Average speed = 70 ÷ 35 = 2.0 m s⁻¹",
                "Average velocity = 30 ÷ 35 = 0.86 m s⁻¹ east"], ans="70 m; 30 m east; 2.0 m s⁻¹; 0.86 m s⁻¹ east",
         yt=("A swimmer swims one length of a 50 m pool and back in 80 s. Find the average speed and average velocity.", "Speed = 100 ÷ 80 = 1.25 m s⁻¹; displacement 0, so average velocity = 0")),
    dict(L=1, after="Distance or displacement?", t="Dublin to Galway", img="we05_trip.png",
         q="A bus travels 210 km from Dublin to Galway in 2.5 hours. Find its average speed in km/h and in m s⁻¹.",
         steps=["Average speed = 210 ÷ 2.5 = 84 km/h", "In SI units: 210 000 m ÷ (2.5 × 3600 s)", "= 210 000 ÷ 9000 = 23.3 m s⁻¹"], ans="84 km/h; 23 m s⁻¹",
         yt=("A train travels 260 km from Dublin to Cork in 2 h 30 min. Find its average speed in m s⁻¹.", "260 000 ÷ 9000 = 28.9 m s⁻¹ (104 km/h)")),
    dict(L=1, after="Dublin to Galway", t="How long will it take?", img="we05_car.png", m=4,
         q="A car moves at a constant 25 m s⁻¹. How long does it take to travel 1.0 km?", steps=["v = s ÷ t, so t = s ÷ v", "s = 1.0 km = 1000 m", "t = 1000 ÷ 25"], ans="40 s",
         yt=("How far does a car at 30 m s⁻¹ travel during a driver's reaction time of 0.70 s?", "s = vt = 30 × 0.70 = 21 m")),
    dict(L=3, after="Slope = velocity", t="Velocity from the slope", img="we05_slope.png",
         q="Use the displacement–time graph to find the velocity of the object.",
         steps=["Velocity = slope of the displacement–time graph", "Pick two points far apart and draw a triangle", "rise = 30 − 10 = 20 m; run = 6 − 2 = 4 s", "slope = 20 ÷ 4"], ans="5.0 m s⁻¹",
         yt=("A displacement–time graph is a straight line through (0 s, 0 m) and (10 s, 80 m). Find the velocity.", "80 ÷ 10 = 8.0 m s⁻¹")),
    dict(L=3, after="Describe the journey", t="Reading a journey graph", img="we05_journey.png",
         q="The graph shows a walk. Find the velocity in each stage, A, B and C, and describe the motion.",
         steps=["A: slope = 50 ÷ 10 = +5.0 m s⁻¹: moving away at constant velocity", "B: flat line, slope 0: at rest for 15 s", "C: slope = (0 − 50) ÷ 10 = −5.0 m s⁻¹: returning to the start"],
         ans="+5.0 m s⁻¹; 0; −5.0 m s⁻¹",
         yt=("On a displacement–time graph the line goes from 20 m at 4 s to 80 m at 16 s. Find the velocity.", "(80 − 20) ÷ (16 − 4) = 60 ÷ 12 = 5.0 m s⁻¹")),
]
