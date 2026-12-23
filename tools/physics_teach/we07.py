"""Chapter 7 worked examples (Vectors and Scalars)."""
from wedraw import *
import math

def tri(name, a, b, la, lb, lr, ang=None):
    f, ax = blank(6, 4.6, (-0.8, 9.5), (-0.8, 7))
    s = 6.5 / max(a, b); A, B = a * s, b * s
    arrow(ax, 0, 0, A, 0, col=BLUE, lw=3.5, ms=24); arrow(ax, A, 0, A, B, col=RED, lw=3.5, ms=24); arrow(ax, 0, 0, A, B, col=GREEN, lw=3.5, ms=24)
    lbl(ax, A / 2, -0.45, la, 16, BLUE, bold=True); lbl(ax, A + 0.25, B / 2, lb, 16, RED, bold=True, ha="left"); lbl(ax, A / 2 - 0.8, B / 2 + 0.5, lr, 16, GREEN, bold=True, ha="right")
    if ang: from optics import angle_arc; angle_arc(ax, 0, 0, 0, math.degrees(math.atan2(B, A)), 1.3, ang, col=INK, size=16, lr=1.5)
    return save(f, name)

def art():
    f, ax = blank(7, 3.2, (0, 10), (0, 4.4))
    ax.add_patch(Circle((5, 2.2), 0.4, fc=GOLD, ec=INK)); force(ax, 4.6, 2.2, 0.8, 2.2, "300 N", col=BLUE, side=(0, 0.45)); force(ax, 5.4, 2.2, 8.6, 2.2, "250 N", col=RED, side=(0, 0.45))
    lbl(ax, 5, 0.7, "tug of war: which way, and how big?", 15, INK)
    save(f, "we07_tug.png")
    f, ax = blank(7, 3.2, (0, 10), (0, 4.4)); ground(ax, 0.3, 9.7, 1.0); car(ax, 3.6, 1.0)
    force(ax, 6.1, 1.65, 9.4, 1.65, "driving 2000 N", col=GREEN, side=(0, 0.45)); force(ax, 3.5, 1.65, 1.6, 1.65, "drag 500 N", col=RED, side=(-0.1, 0.45))
    save(f, "we07_car.png")
    tri("we07_perp.png", 86.6, 50, "86.6 N", "50 N", "R = ?", "θ")
    f, ax = blank(6, 4.6, (-0.8, 9.5), (-0.8, 7))
    arrow(ax, 0, 0, 7.5 * math.cos(math.radians(30)), 7.5 * math.sin(math.radians(30)), col=GREEN, lw=3.5, ms=24)
    arrow(ax, 0, 0, 6.5, 0, col=BLUE, lw=3, ms=22, ls="--"); arrow(ax, 6.5, 0, 6.5, 3.75, col=RED, lw=3, ms=22, ls="--")
    lbl(ax, 2.6, 2.4, "100 N", 17, GREEN, bold=True); lbl(ax, 3.2, -0.5, "x = 100 cos 30°", 15, BLUE); lbl(ax, 6.7, 1.9, "y = 100 sin 30°", 15, RED, ha="left")
    from optics import angle_arc; angle_arc(ax, 0, 0, 0, 30, 1.6, "30°", size=15, lr=1.45)
    save(f, "we07_comp.png")
    f, ax = blank(6.4, 4.6, (0, 10), (0, 7)); a = math.radians(30)
    ax.add_patch(Polygon([[0.5, 0.8], [9.5, 0.8], [9.5, 0.8 + 9 * math.tan(a)]], fc="#E8E2D0", ec=INK, lw=2))
    cx, cy = 5.5, 0.8 + 5.0 * math.tan(a)
    ax.add_patch(Polygon([[cx - 0.7 * math.cos(a), cy - 0.7 * math.sin(a)], [cx + 0.7 * math.cos(a), cy + 0.7 * math.sin(a)],
                          [cx + 0.7 * math.cos(a) - 1.0 * math.sin(a), cy + 0.7 * math.sin(a) + 1.0 * math.cos(a)], [cx - 0.7 * math.cos(a) - 1.0 * math.sin(a), cy - 0.7 * math.sin(a) + 1.0 * math.cos(a)]], fc=SOFT, ec=BLUE, lw=2))
    mx, my = cx - 0.5 * math.sin(a), cy + 0.5 * math.cos(a)
    force(ax, mx, my, mx, my - 2.6, "mg = 98 N", side=(0.95, 0)); force(ax, mx, my, mx - 1.3 * math.cos(a), my - 1.3 * math.sin(a), None, col=BLUE)
    lbl(ax, mx - 2.6, my - 0.35, "along slope", 14, BLUE); from optics import angle_arc; angle_arc(ax, 9.5, 0.8, 180, 210, 1.4, "", size=1)
    lbl(ax, 8.0, 1.15, "30°", 15)
    save(f, "we07_slope.png")
    tri("we07_kick.png", 20 * math.cos(math.radians(40)), 20 * math.sin(math.radians(40)), "horizontal", "vertical", "20 m s⁻¹", "40°")

WE = [
    dict(L=1, after="Vectors in a straight line", t="Tug of war", img="we07_tug.png",
         q="In a tug of war one team pulls with 300 N to the left and the other with 250 N to the right. Find the resultant force.",
         steps=["Forces in a straight line: choose a positive direction (left)", "Resultant = 300 − 250 = 50 N", "Its direction is that of the bigger force"], ans="50 N to the left",
         yt=("Two forces of 40 N and 15 N act on a box in the same direction. What is the resultant? What if they act in opposite directions?", "Same direction: 55 N; opposite: 25 N in the direction of the 40 N force")),
    dict(L=1, after="Tug of war", t="Forces on a car", img="we07_car.png",
         q="A car's engine gives a driving force of 2000 N forwards. Air resistance and friction total 500 N backwards. Find the resultant force.",
         steps=["Forwards positive: resultant = 2000 − 500", "= 1500 N", "The resultant is not zero, so the car accelerates forwards"], ans="1500 N forwards",
         yt=("A parachutist weighs 800 N. Air resistance on her is 800 N. Find the resultant force and describe her motion.", "0 N: she falls at a constant (terminal) velocity")),
    dict(L=2, rep="Perpendicular forces", t="Resultant of two perpendicular forces", img="we07_perp.png", hl=True, m=6,
         q="A cart is pulled by a force of 50.0 N upwards and a force of 86.6 N to the right. Find the size and direction of the resultant.",
         steps=["The forces are at 90°, so use Pythagoras", "R = √(86.6² + 50.0²) = √(7500 + 2500) = √10 000 = 100 N", "tan θ = 50.0 ÷ 86.6 = 0.577", "θ = 30°"],
         ans="100 N at 30° above the horizontal", yt=("Find the resultant of 6.0 N east and 8.0 N north.", "√(36 + 64) = 10 N; tan θ = 8 ÷ 6, θ = 53° north of east")),
    dict(L=3, rep="Pulling a cart", t="Resolving a force", img="we07_comp.png", hl=True, m=6,
         q="A force of 100 N pulls a cart at 30° above the horizontal. Find the horizontal and vertical components.",
         steps=["Horizontal component = F cos θ = 100 cos 30°", "= 100 × 0.866 = 86.6 N", "Vertical component = F sin θ = 100 sin 30°", "= 100 × 0.5 = 50.0 N"],
         ans="86.6 N horizontally; 50.0 N vertically", yt=("A 200 N force acts at 60° above the horizontal. Find its components.", "200 cos 60° = 100 N; 200 sin 60° = 173 N")),
    dict(L=3, after="Resolving a force", t="Weight on a slope", img="we07_slope.png", hl=True,
         q="A 10 kg box rests on a ramp at 30° to the horizontal. Find the components of its weight along the slope and at right angles to the slope.",
         steps=["Weight = mg = 10 × 9.8 = 98 N", "Along the slope: mg sin 30° = 98 × 0.5 = 49 N", "At right angles to the slope: mg cos 30° = 98 × 0.866 = 84.9 N"],
         ans="49 N down the slope; 84.9 N into the slope", yt=("A 5.0 kg trolley is on a slope at 20°. Find the component of its weight along the slope.", "49 sin 20° = 49 × 0.342 = 16.8 N")),
    dict(L=3, after="Weight on a slope", t="A ball kicked at an angle", img="we07_kick.png", hl=True,
         q="A football is kicked at 20 m s⁻¹ at 40° above the horizontal. Find the horizontal and vertical components of its velocity.",
         steps=["Horizontal: 20 cos 40° = 20 × 0.766", "= 15.3 m s⁻¹", "Vertical: 20 sin 40° = 20 × 0.643", "= 12.9 m s⁻¹"], ans="15.3 m s⁻¹ horizontally; 12.9 m s⁻¹ vertically",
         yt=("A sliotar is struck at 30 m s⁻¹ at 25° above the horizontal. Find the vertical component.", "30 sin 25° = 12.7 m s⁻¹")),
]
