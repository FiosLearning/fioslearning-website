"""Chapter 6 worked examples (Acceleration)."""
from wedraw import *

def art():
    vt("we06_speed.png", [0, 6], [5, 20], ann=[(3, 21, "a = slope", RED)])
    vt("we06_slow.png", [0, 4], [12, 0], ann=[(2.6, 9, "slope negative", RED)])
    f, ax = blank(7, 3, (0, 10), (0, 4)); ground(ax, 0.3, 9.7, 1.0); car(ax, 0.6, 1.0); force(ax, 3.3, 1.7, 5.0, 1.7, "u = 4", col=GREEN, side=(0, 0.45))
    car(ax, 6.5, 1.0, col="#7FA7D9"); force(ax, 9.0, 1.7, 9.9, 1.7, "v = ?", col=GREEN, side=(0, 0.45)); dim(ax, 0.6, 3.4, 6.5, 3.4, "a = 2 m s⁻², t = 6 s", off=(0, 0.35))
    save(f, "we06_three.png")
    f, ax = blank(7, 3, (0, 10), (0, 4)); ground(ax, 0.3, 9.7, 1.0); car(ax, 0.4, 1.0); force(ax, 3.1, 1.7, 4.6, 1.7, "20 m s⁻¹", col=GREEN, side=(0, 0.45))
    force(ax, 9.3, 2.9, 7.6, 2.9, "a = −5.0 m s⁻²", side=(0, 0.4)); dim(ax, 0.4, 0.45, 9.3, 0.45, "s = ?", off=(0, -0.3)); ax.add_patch(Rectangle((9.3, 1.0), 0.15, 1.6, fc=RED))
    save(f, "we06_brake.png")
    vt("we06_area.png", [0, 4, 10], [0, 12, 12], shade=True, ann=[(2.7, 3, "½ × 4 × 12", NAVY), (7, 5, "6 × 12", NAVY)])
    f, ax = blank(5.2, 5.2, (0, 8), (0, 8)); ground(ax, 0.5, 7.5); ball(ax, 3.5, 7.0, t="u = 0"); arrow(ax, 3.5, 6.4, 3.5, 1.8, col=MUTE, ls="--")
    dim(ax, 1.6, 1.0, 1.6, 7.0, "20 m", off=(-0.6, 0)); lbl(ax, 5.5, 4.0, "g = 9.8 m s⁻²", 16, RED)
    save(f, "we06_drop.png")
    f, ax = blank(5.2, 5.2, (0, 8), (0, 8)); ground(ax, 0.5, 7.5); ball(ax, 3.5, 1.6); arrow(ax, 4.4, 1.6, 4.4, 6.6, col=GREEN); lbl(ax, 5.6, 4.0, "u = 20 m s⁻¹", 15, GREEN)
    ball(ax, 3.5, 7.0, col="#F3D27A", t="v = 0 at the top"); dim(ax, 1.6, 1.6, 1.6, 7.0, "s = ?", off=(-0.6, 0))
    save(f, "we06_up.png")
    f, ax = blank(5, 5.2, (0, 8), (0, 8.5)); ax.plot([1, 7], [8, 8], color=INK, lw=4); ax.plot([4, 5.6], [8, 2.6], color=INK, lw=1.8); ball(ax, 5.7, 2.3, r=0.4)
    ax.plot([4, 4], [8, 2.0], color=MUTE, ls="--"); dim(ax, 3.3, 8, 4.9, 2.6, "l = 1.00 m", off=(-1.2, 0)); lbl(ax, 4.2, 0.9, "20 swings in 40.0 s", 15, BLUE)
    save(f, "we06_pend.png")

WE = [
    dict(L=1, rep="Speeding up", t="Speeding up", img="we06_speed.png",
         q="A car speeds up from 5 m s⁻¹ to 20 m s⁻¹ in 6 s. Find its acceleration.", steps=["a = (v − u) ÷ t", "a = (20 − 5) ÷ 6 = 15 ÷ 6"], ans="2.5 m s⁻²",
         yt=("A sprinter goes from rest to 9.0 m s⁻¹ in 3.0 s. Find the acceleration.", "a = (9.0 − 0) ÷ 3.0 = 3.0 m s⁻²")),
    dict(L=1, rep="Slowing down", t="Slowing down", img="we06_slow.png",
         q="A cyclist slows from 12 m s⁻¹ to rest in 4 s. Find the acceleration.", steps=["a = (v − u) ÷ t = (0 − 12) ÷ 4", "= −3 m s⁻²", "The negative sign means it is slowing down (deceleration)"],
         ans="−3 m s⁻²", yt=("A train slows from 30 m s⁻¹ to 10 m s⁻¹ in 40 s. Find its acceleration.", "(10 − 30) ÷ 40 = −0.50 m s⁻²")),
    dict(L=2, rep="Using all three", t="Using the equations of motion", img="we06_three.png", m=7,
         q="An object has u = 4 m s⁻¹ and a = 2 m s⁻² for t = 6 s. Find v and s, then check v with v² = u² + 2as.",
         steps=["v = u + at = 4 + 2 × 6 = 16 m s⁻¹", "s = ut + ½at² = 4 × 6 + ½ × 2 × 36 = 24 + 36 = 60 m", "Check: v² = 4² + 2 × 2 × 60 = 16 + 240 = 256", "v = √256 = 16 m s⁻¹, as before"],
         ans="v = 16 m s⁻¹, s = 60 m", yt=("A car starts from rest with a = 3.0 m s⁻² for 5.0 s. Find v and s.", "v = 0 + 3.0 × 5.0 = 15 m s⁻¹; s = ½ × 3.0 × 25 = 37.5 m")),
    dict(L=2, after="Using the equations of motion", t="Braking distance", img="we06_brake.png",
         q="A car at 20 m s⁻¹ brakes with a deceleration of 5.0 m s⁻². How far does it travel before it stops?",
         steps=["List: u = 20, v = 0, a = −5.0, s = ?", "No time is given, so use v² = u² + 2as", "0 = 20² + 2(−5.0)s, so 10s = 400", "s = 40 m"], ans="40 m",
         yt=("A car at 30 m s⁻¹ brakes at 6.0 m s⁻². Find the braking distance.", "0 = 900 − 12s, so s = 75 m")),
    dict(L=3, after="Slope and area", t="Distance from the area", img="we06_area.png",
         q="A cyclist accelerates from rest to 12 m s⁻¹ in 4 s, then keeps that speed for 6 s. Use the velocity–time graph to find the distance travelled in 10 s.",
         steps=["Distance = area under the velocity–time graph", "Triangle (0–4 s): ½ × 4 × 12 = 24 m", "Rectangle (4–10 s): 6 × 12 = 72 m", "Total = 24 + 72"], ans="96 m",
         yt=("A car goes from 10 m s⁻¹ to 20 m s⁻¹ steadily in 5 s. Find the distance from the area.", "Trapezium: ½ × (10 + 20) × 5 = 75 m")),
    dict(L=4, rep="Dropped from 20 m", t="Dropped from 20 m", img="we06_drop.png",
         q="A ball is dropped from rest from a height of 20 m. How long does it take to land, and how fast is it going? (g = 9.8 m s⁻²)",
         steps=["u = 0, a = 9.8 m s⁻², s = 20 m", "s = ut + ½at², so 20 = ½ × 9.8 × t²", "t² = 40 ÷ 9.8 = 4.08, so t = 2.0 s", "v² = u² + 2as = 2 × 9.8 × 20 = 392, so v = 19.8 m s⁻¹"],
         ans="2.0 s; 19.8 m s⁻¹", yt=("A stone falls from rest for 3.0 s. How far does it fall?", "s = ½ × 9.8 × 3.0² = 44.1 m")),
    dict(L=4, rep="Thrown upwards", t="Thrown upwards", img="we06_up.png",
         q="A ball is thrown straight up at 20 m s⁻¹. How long does it take to reach the top, and how high does it go?",
         steps=["Take up as positive: u = 20, v = 0 at the top, a = −9.8", "v = u + at: 0 = 20 − 9.8t, so t = 2.04 s", "v² = u² + 2as: 0 = 400 − 19.6s", "s = 400 ÷ 19.6 = 20.4 m"],
         ans="2.04 s; 20.4 m", yt=("A ball is thrown up at 15 m s⁻¹. Find its maximum height.", "s = 15² ÷ (2 × 9.8) = 11.5 m")),
    dict(L=5, rep="g from one length", t="g from a pendulum", img="we06_pend.png", hl=True,
         q="A pendulum of length 1.00 m makes 20 oscillations in 40.0 s. Find g.",
         steps=["Period T = 40.0 ÷ 20 = 2.00 s", "T = 2π√(l ÷ g), so g = 4π²l ÷ T²", "g = 4π² × 1.00 ÷ 2.00² = 39.48 ÷ 4.00"], ans="g = 9.87 m s⁻²",
         yt=("A 0.80 m pendulum has a period of 1.80 s. Find g.", "g = 4π² × 0.80 ÷ 1.80² = 31.6 ÷ 3.24 = 9.75 m s⁻²")),
]
