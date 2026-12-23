"""Chapter 3 worked examples (Refraction of Light)."""
from wedraw import *
import math

def art():
    refr("we03_n.png", 50, 1.0, 1.49, rlab="31°")
    f, ax = blank(7, 3.6, (0, 10), (0, 5))
    ax.add_patch(Rectangle((3.5, 0.6), 3.0, 3.6, fc="#D6E6F5", ec=NAVY, lw=2)); lbl(ax, 5, 3.7, "glass, n = 1.5", 15, NAVY)
    arrow(ax, 0.4, 2.4, 3.3, 2.4, col=RED); lbl(ax, 1.85, 2.95, "3.0 × 10⁸ m s⁻¹", 14, RED)
    arrow(ax, 3.7, 1.6, 6.3, 1.6, col=RED, lw=2); lbl(ax, 5, 2.15, "v = ?", 16, RED, bold=True)
    save(f, "we03_speed.png")
    refr("we03_water.png", 40, 1.0, 1.33, top="air", bot="water")
    refr("we03_crit.png", math.degrees(math.asin(1 / 1.5)), 1.5, 1.0, top="glass", bot="air", ilab="C", rlab="90°", show_r=False)
    refr("we03_escape.png", 60, 1.5, 1.0, top="glass core", bot="air")
    refr("we03_diamond.png", 24.4, 2.42, 1.0, top="diamond", bot="air", ilab="C", show_r=False)

WE = [
    dict(L=2, rep="Finding n", t="Finding the refractive index", img="we03_n.png",
         q="Light goes from air into glass. The angle of incidence is 50° and the angle of refraction is 31°. Find the refractive index of the glass.",
         steps=["Snell's law: n = sin i ÷ sin r", "n = sin 50° ÷ sin 31°", "= 0.766 ÷ 0.515"], ans="n = 1.49 (about 1.5)",
         yt=("Light enters water from air with i = 45° and r = 32°. Find the refractive index of water.", "n = sin 45° ÷ sin 32° = 0.707 ÷ 0.530 = 1.33")),
    dict(L=3, rep="Speed of light in glass", t="Speed of light in glass", img="we03_speed.png",
         q="Glass has a refractive index of 1.5. Find the speed of light in the glass. (c = 3.0 × 10⁸ m s⁻¹)",
         steps=["n = speed in air ÷ speed in the medium", "speed in glass = speed in air ÷ n", "= 3.0 × 10⁸ ÷ 1.5"], ans="2.0 × 10⁸ m s⁻¹",
         yt=("Light travels at 2.25 × 10⁸ m s⁻¹ in water. Find the refractive index of water.", "n = 3.0 × 10⁸ ÷ 2.25 × 10⁸ = 1.33")),
    dict(L=3, after="Speed of light in glass", t="Angle of refraction in water", img="we03_water.png",
         q="A ray goes from air into water (n = 1.33) with an angle of incidence of 40°. Find the angle of refraction.",
         steps=["n = sin i ÷ sin r, so sin r = sin i ÷ n", "sin r = sin 40° ÷ 1.33 = 0.643 ÷ 1.33 = 0.483", "r = sin⁻¹(0.483)", "r is smaller than i: the ray bends towards the normal"],
         ans="r = 28.9° (about 29°)",
         yt=("A ray enters glass (n = 1.5) from air at 60°. Find the angle of refraction.", "sin r = 0.866 ÷ 1.5 = 0.577; r = 35.3°")),
    dict(L=3, rep="Critical angle of glass (HL)", t="Critical angle of glass", img="we03_crit.png", hl=True,
         q="Find the critical angle for glass of refractive index 1.5.",
         steps=["At the critical angle the angle of refraction in air is 90°", "sin C = 1 ÷ n = 1 ÷ 1.5 = 0.667", "C = sin⁻¹(0.667)"], ans="C = 41.8°",
         yt=("Find the critical angle for water (n = 1.33).", "sin C = 1 ÷ 1.33 = 0.752; C = 48.8°")),
    dict(L=4, after="Why fibres have a cladding", t="Will the light escape?", img="we03_escape.png", hl=True,
         q="Light inside a glass fibre (n = 1.5) strikes the surface at 60° to the normal. Will it escape or be totally internally reflected?",
         steps=["Critical angle: sin C = 1 ÷ 1.5, so C = 41.8°", "Compare: the angle of incidence (60°) is greater than C", "So the light cannot refract out"],
         ans="It is totally internally reflected",
         yt=("Light in water (C = 48.8°) meets the surface at 35°. Is it totally internally reflected?", "No: 35° is less than C, so it refracts out into the air")),
    dict(L=4, after="Will the light escape?", t="Why diamonds sparkle", img="we03_diamond.png", hl=True,
         q="Diamond has a refractive index of 2.42. Find its critical angle and explain why diamonds sparkle.",
         steps=["sin C = 1 ÷ 2.42 = 0.413", "C = sin⁻¹(0.413) = 24.4°", "This is a small critical angle, so most light inside meets a surface at more than 24.4°",
                "The light is totally internally reflected many times before it leaves through the top"], ans="C = 24.4°; light is trapped and reflected many times, so it sparkles",
         yt=("A plastic has a critical angle of 42°. Find its refractive index.", "n = 1 ÷ sin 42° = 1 ÷ 0.669 = 1.49")),
]
