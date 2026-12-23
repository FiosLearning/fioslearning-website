"""Chapter 19 worked examples (Potential Difference)."""
from wedraw import *

def plates(name, top, bot, extra=None):
    f, ax = blank(6.4, 4.0, (0, 10), (0, 6.2)); ax.add_patch(Rectangle((1, 5.0), 8, 0.35, fc=RED, ec=INK)); ax.add_patch(Rectangle((1, 0.8), 8, 0.35, fc=BLUE, ec=INK))
    lbl(ax, 9.5, 5.2, top, 15, RED, ha="left"); lbl(ax, 9.5, 1.0, bot, 15, BLUE, ha="left")
    if extra: extra(ax)
    return save(f, name)

def art():
    plates("we19_work.png", "+12 V", "0 V", lambda ax: (ball(ax, 5, 1.6, r=0.3), lbl(ax, 5, 1.6, "+", 14, INK, bold=True), arrow(ax, 5, 2.0, 5, 4.6, col=GREEN), lbl(ax, 6.6, 3.3, "3.0 C moved\nagainst the field", 13, GREEN)))
    plates("we19_electron.png", "+12 V", "0 V", lambda ax: (ball(ax, 5, 1.6, r=0.25, col=BLUE), lbl(ax, 6.2, 1.6, "electron", 13, BLUE), arrow(ax, 5, 1.9, 5, 4.7, col=GREEN), lbl(ax, 6.8, 3.4, "gains energy", 13, GREEN)))
    series("we19_battery.png", [("L", "lamp")], cell_label="9.0 V battery")
    plates("we19_points.png", "A: +10 V", "B: +4 V", lambda ax: (dim(ax, 5, 1.2, 5, 4.9, "p.d. = ?", off=(1.0, 0))))
    plates("we19_gun.png", "anode", "cathode", lambda ax: (arrow(ax, 5, 1.3, 5, 4.8, col=BLUE), lbl(ax, 6.7, 3.0, "2000 V", 16, NAVY, bold=True)))

WE = [
    dict(L=1, rep="Work and charge", t="Work to move a charge", img="we19_work.png",
         q="How much work is needed to move a charge of 3.0 C through a potential difference of 12 V?", steps=["V = W ÷ q, so W = Vq", "W = 12 × 3.0"], ans="36 J",
         yt=("5.0 C is moved through a p.d. of 230 V. Find the work done.", "W = 230 × 5.0 = 1150 J")),
    dict(L=1, after="Work to move a charge", t="Finding a potential difference", img="we19_work.png",
         q="54 J of work is done moving 4.5 C between two points. Find the potential difference between them.", steps=["V = W ÷ q", "V = 54 ÷ 4.5"], ans="12 V",
         yt=("A 1.5 V cell gives each coulomb how much energy?", "1.5 J per coulomb (1 V = 1 J C⁻¹)")),
    dict(L=1, after="Charge in an electric field", t="Energy of one electron", img="we19_electron.png",
         q="An electron (charge 1.6 × 10⁻¹⁹ C) moves through a p.d. of 12 V. How much energy does it gain?", steps=["W = Vq", "W = 12 × 1.6 × 10⁻¹⁹"], ans="1.9 × 10⁻¹⁸ J",
         yt=("How much energy does an electron gain moving through 1.0 V? (This amount is called one electronvolt.)", "1.6 × 10⁻¹⁹ J")),
    dict(L=2, after="Potential", t="Potential at two points", img="we19_points.png",
         q="Point A is at a potential of +10 V and point B is at +4 V. Find the p.d. between A and B, and the work done moving 2.0 C from B to A.",
         steps=["p.d. = difference in potential = 10 − 4 = 6 V", "W = Vq = 6 × 2.0"], ans="6 V; 12 J",
         yt=("The earth is taken as 0 V. A point is at −5 V. What is the p.d. between it and earth?", "5 V")),
    dict(L=2, after="Potential at two points", t="Energy from a battery", img="we19_battery.png",
         q="A 9.0 V battery drives 2000 C of charge around a circuit before it runs down. How much energy does it give out?", steps=["W = Vq", "W = 9.0 × 2000"], ans="18 000 J (1.8 × 10⁴ J)",
         yt=("A 12 V car battery delivers 1.8 × 10⁵ C. Find the energy.", "12 × 1.8 × 10⁵ = 2.2 × 10⁶ J")),
    dict(L=0, t="An electron gun", img="we19_gun.png", hl=True,
         q="Electrons are accelerated from rest through a p.d. of 2000 V. Find the kinetic energy each gains and its speed. (e = 1.6 × 10⁻¹⁹ C, m = 9.1 × 10⁻³¹ kg)",
         steps=["Energy gained = eV = 1.6 × 10⁻¹⁹ × 2000 = 3.2 × 10⁻¹⁶ J", "This becomes kinetic energy: ½mv² = 3.2 × 10⁻¹⁶", "v² = 2 × 3.2 × 10⁻¹⁶ ÷ 9.1 × 10⁻³¹ = 7.0 × 10¹⁴"],
         ans="3.2 × 10⁻¹⁶ J; 2.7 × 10⁷ m s⁻¹", yt=("Through what p.d. must an electron be accelerated to gain 8.0 × 10⁻¹⁷ J?", "V = 8.0 × 10⁻¹⁷ ÷ 1.6 × 10⁻¹⁹ = 500 V")),
]
