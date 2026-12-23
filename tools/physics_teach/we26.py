"""Chapter 26 worked examples (Current in a Magnetic Field)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def field(ax, x0=1, x1=9, y0=0.8, y1=4.6, dots=False):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#EEF3FA", ec=BLUE, lw=1.5))
    for x in np.arange(x0 + 0.6, x1, 1.1):
        for y in np.arange(y0 + 0.5, y1, 0.9):
            if dots: ax.plot(x, y, "o", color=BLUE, ms=4)
            else: ax.plot(x, y, "x", color=BLUE, ms=7, mew=1.6)

def art():
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); field(ax); ax.plot([1.5, 8.5], [2.7, 2.7], color=ORANGE, lw=5); arrow(ax, 3, 2.7, 6, 2.7, col=RED, lw=3)
    lbl(ax, 5, 5.1, "B = 0.20 T into the page", 14, BLUE); lbl(ax, 5, 0.35, "l = 0.30 m, I = 5.0 A", 14, RED); save(f, "we26_wire.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(Rectangle((0.8, 1.4), 2.0, 2.6, fc=RED, ec=INK)); ax.add_patch(Rectangle((7.2, 1.4), 2.0, 2.6, fc=BLUE, ec=INK))
    lbl(ax, 1.8, 2.7, "N", 20, "white", bold=True); lbl(ax, 8.2, 2.7, "S", 20, "white", bold=True); ax.add_patch(Circle((5, 2.7), 0.45, fc="white", ec=INK, lw=2)); ax.plot(5, 2.7, "o", color=INK, ms=6)
    lbl(ax, 5, 4.6, "current out of the page", 14, RED); lbl(ax, 5, 0.7, "force: up or down?", 14, GREEN); save(f, "we26_fleming.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); field(ax); ax.plot(2.0, 2.7, "o", color=RED, ms=16); lbl(ax, 2.0, 2.7, "+", 13, "white", bold=True); arrow(ax, 2.6, 2.7, 5.2, 2.7, col=RED, lw=3)
    lbl(ax, 5, 5.1, "B = 0.40 T into the page", 14, BLUE); lbl(ax, 5, 0.35, "proton, v = 3.0 × 10⁵ m s⁻¹", 14, RED); save(f, "we26_proton.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); field(ax, dots=True); ax.add_patch(Arc((5, 2.0), 4.4, 4.4, theta1=0, theta2=180, color=RED, lw=3)); ax.plot(2.8, 2.0, "o", color=BLUE, ms=12)
    lbl(ax, 5, 5.1, "B = 0.50 T out of the page", 14, BLUE); lbl(ax, 5, 1.2, "r = ?", 16, RED, bold=True); save(f, "we26_circle.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(Rectangle((0.6, 1.0), 1.6, 3.4, fc=RED, ec=INK)); ax.add_patch(Rectangle((7.8, 1.0), 1.6, 3.4, fc=BLUE, ec=INK))
    lbl(ax, 1.4, 2.7, "N", 20, "white", bold=True); lbl(ax, 8.6, 2.7, "S", 20, "white", bold=True); ax.add_patch(Rectangle((3.3, 1.6), 3.4, 2.2, fc="none", ec=ORANGE, lw=4)); lbl(ax, 5, 0.6, "coil on an axle", 14)
    save(f, "we26_motor.png")

WE = [
    dict(L=1, after="Fleming's left-hand rule", t="Using Fleming's left-hand rule", img="we26_fleming.png",
         q="A wire between the poles of a magnet (N on the left, S on the right) carries current out of the page. Which way is the force on it?",
         steps=["First finger: field, from N to S (to the right)", "Second finger: current (out of the page)", "Thumb gives the motion"], ans="Upwards",
         yt=("The current and the field are both reversed. Which way is the force now?", "Still upwards (two reversals cancel)")),
    dict(L=1, rep="HL: force on a wire", t="Force on a wire", img="we26_wire.png", hl=True,
         q="A wire 0.30 m long carries 5.0 A at right angles to a field of 0.20 T. Find the force on it.", steps=["F = BIl", "F = 0.20 × 5.0 × 0.30"], ans="0.30 N",
         yt=("What current in a 0.20 m wire in a 0.15 T field gives a force of 0.060 N?", "I = F ÷ (Bl) = 0.060 ÷ (0.15 × 0.20) = 2.0 A")),
    dict(L=3, after="The simple DC motor", t="Making a motor turn faster", img="we26_motor.png",
         q="Give three ways to make a simple DC motor turn faster, and explain the job of the split-ring commutator.",
         steps=["Increase the current", "Use a stronger magnet", "Use more turns on the coil", "The commutator reverses the current every half-turn, so the coil keeps turning the same way"],
         ans="More current, stronger field, more turns; the commutator keeps the rotation going one way", yt=("What energy change happens in a motor?", "Electrical energy to kinetic energy")),
    dict(L=4, rep="HL: force on an electron", t="Force on an electron", img="we26_circle.png", hl=True,
         q="An electron moves at 2.0 × 10⁶ m s⁻¹ at right angles to a field of 0.50 T. Find the force on it.", steps=["F = Bqv", "F = 0.50 × 1.6 × 10⁻¹⁹ × 2.0 × 10⁶"], ans="1.6 × 10⁻¹³ N",
         yt=("Why does the force not change the electron's speed?", "It is always at right angles to the motion, so it does no work")),
    dict(L=4, rep="HL: radius of the path", t="Radius of the path", img="we26_circle.png", hl=True,
         q="Find the radius of the path of the same electron (m = 9.1 × 10⁻³¹ kg).", steps=["The magnetic force provides the centripetal force: Bqv = mv² ÷ r", "r = mv ÷ (Bq)", "r = 9.1 × 10⁻³¹ × 2.0 × 10⁶ ÷ (0.50 × 1.6 × 10⁻¹⁹)"],
         ans="2.3 × 10⁻⁵ m", yt=("What happens to the radius if the speed doubles?", "r ∝ v, so it doubles")),
    dict(L=4, after="HL: force on a moving charge", t="Force on a proton", img="we26_proton.png", hl=True,
         q="A proton moves at 3.0 × 10⁵ m s⁻¹ at right angles to a field of 0.40 T. Find the force on it. (e = 1.6 × 10⁻¹⁹ C)", steps=["F = Bqv", "F = 0.40 × 1.6 × 10⁻¹⁹ × 3.0 × 10⁵"],
         ans="1.9 × 10⁻¹⁴ N", yt=("Which way would an electron moving the same way be pushed, compared with the proton?", "The opposite way (opposite charge)")),
]
