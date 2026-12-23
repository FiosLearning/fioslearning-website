"""Chapter 17 worked examples (The Wave Nature of Light)."""
from wedraw import *
import numpy as np

def art():
    f, ax = blank(6.4, 4.2, (0, 10), (0, 6.6)); ax.plot([1, 1], [0.5, 2.9], color=INK, lw=4); ax.plot([1, 1], [3.1, 3.5], color=INK, lw=4); ax.plot([1, 1], [3.7, 6.1], color=INK, lw=4)
    ax.plot([9, 9], [0.5, 6.1], color=INK, lw=3); lbl(ax, 9.4, 3.3, "screen", 13, INK, ha="left")
    ax.plot([1, 9], [3.3, 3.3], color=MUTE, ls="--"); ax.plot([1, 9], [3.3, 4.6], color=RED, lw=2); dim(ax, 1, 0.3, 9, 0.3, "D = 2.0 m", off=(0, 0.35)); dim(ax, 8.6, 3.3, 8.6, 4.6, "", off=(0, 0)); lbl(ax, 8.4, 3.95, "4.8 mm", 13, INK, ha="right")
    lbl(ax, 0.6, 3.3, "d", 15, NAVY, ha="right")
    save(f, "we17_young.png")
    f, ax = blank(6.4, 4.4, (0, 10), (0, 7)); ax.plot([2, 2], [0.5, 6.5], color=INK, lw=4); lbl(ax, 2, 0.1, "grating", 13)
    arrow(ax, 0.2, 3.5, 1.9, 3.5, col=RED); 
    for th, lab in ((0, "n = 0"), (17.5, "n = 1"), (36.9, "n = 2"), (-17.5, ""), (-36.9, "")):
        t = np.radians(th); ax.plot([2, 2 + 7 * np.cos(t)], [3.5, 3.5 + 7 * np.sin(t)], color=RED if th == 0 else GREEN, lw=2); 
        if lab: lbl(ax, 2 + 7.4 * np.cos(t), 3.5 + 7.4 * np.sin(t), lab, 13, NAVY)
    from optics import angle_arc; angle_arc(ax, 2, 3.5, 0, 17.5, 2.5, "θ₁", size=14, lr=1.2)
    save(f, "we17_grating.png")
    f, ax = blank(6.4, 3.0, (0, 10), (0, 4)); import matplotlib.cm as cm
    for i in range(100): ax.add_patch(Rectangle((1 + i * 0.08, 1.4), 0.08, 1.4, fc=cm.nipy_spectral(0.1 + 0.75 * i / 100), ec="none"))
    lbl(ax, 1.0, 0.9, "400 nm", 13); lbl(ax, 9.0, 0.9, "700 nm", 13); lbl(ax, 5, 3.4, "visible light", 15, NAVY)
    save(f, "we17_colour.png")
    f, ax = blank(6.8, 3.2, (0, 10), (0, 4.4))
    regs = [("radio", "#7FA7D9"), ("micro", "#8FC1A9"), ("IR", "#E8A0A0"), ("vis", "#F3D27A"), ("UV", "#C7B4E0"), ("X-ray", "#A0C4E8"), ("gamma", "#C9B89A")]
    for i, (t, c) in enumerate(regs): box(ax, 0.3 + i * 1.35, 1.6, 1.3, 1.2, t, fc=c, ec=INK, size=12)
    arrow(ax, 0.5, 3.4, 9.6, 3.4, col=INK); lbl(ax, 5, 3.9, "increasing frequency →", 14); lbl(ax, 5, 0.8, "f = 1.0 × 10¹⁸ Hz: which region?", 14, RED)
    save(f, "we17_em.png")

WE = [
    dict(L=1, rep="HL: wavelength from fringes", t="Wavelength from Young's fringes", img="we17_young.png", hl=True, m=6,
         q="In Young's experiment d = 0.25 mm and D = 2.0 m. The first bright fringe is 4.8 mm from the centre. Find the wavelength.",
         steps=["tan θ = 4.8 × 10⁻³ ÷ 2.0 = 2.4 × 10⁻³; θ is tiny, so sin θ ≈ 2.4 × 10⁻³", "nλ = d sin θ with n = 1", "λ = 2.5 × 10⁻⁴ × 2.4 × 10⁻³"], ans="6.0 × 10⁻⁷ m (600 nm)",
         yt=("With d = 0.50 mm and D = 1.5 m, the first bright fringe is 1.8 mm from the centre. Find λ.", "sin θ ≈ 1.8 × 10⁻³ ÷ 1.5 = 1.2 × 10⁻³; λ = 5.0 × 10⁻⁴ × 1.2 × 10⁻³ = 6.0 × 10⁻⁷ m")),
    dict(L=1, after="Wavelength and colour", t="Frequency of red light", img="we17_colour.png",
         q="Red light has a wavelength of 700 nm. Find its frequency. (c = 3.0 × 10⁸ m s⁻¹)", steps=["700 nm = 700 × 10⁻⁹ = 7.0 × 10⁻⁷ m", "f = c ÷ λ = 3.0 × 10⁸ ÷ 7.0 × 10⁻⁷"],
         ans="4.3 × 10¹⁴ Hz", yt=("Violet light has a frequency of 7.5 × 10¹⁴ Hz. Find its wavelength.", "3.0 × 10⁸ ÷ 7.5 × 10¹⁴ = 4.0 × 10⁻⁷ m (400 nm)")),
    dict(L=2, rep="HL: angles of the images", t="Angles of the images", img="we17_grating.png", hl=True, m=6,
         q="Light of wavelength 600 nm falls on a grating with 500 lines per mm. Find the angles of the first and second order images.",
         steps=["d = 1 ÷ 500 000 lines per metre = 2.0 × 10⁻⁶ m", "n = 1: sin θ₁ = λ ÷ d = 6.0 × 10⁻⁷ ÷ 2.0 × 10⁻⁶ = 0.30, so θ₁ = 17.5°", "n = 2: sin θ₂ = 2λ ÷ d = 0.60, so θ₂ = 36.9°"],
         ans="17.5° and 36.9°", yt=("A grating has 300 lines per mm. Light of 500 nm is used. Find the first order angle.", "d = 3.33 × 10⁻⁶ m; sin θ = 0.15; θ = 8.6°")),
    dict(L=2, rep="HL: number of images", t="How many images?", img="we17_grating.png", hl=True, m=6,
         q="For the same grating (d = 2.0 × 10⁻⁶ m) and light (600 nm), how many images are formed in total?",
         steps=["sin θ cannot be more than 1, so n ≤ d ÷ λ", "d ÷ λ = 2.0 × 10⁻⁶ ÷ 6.0 × 10⁻⁷ = 3.33", "Take the whole number below: up to n = 3 on each side", "Total = 3 + 3 + 1 (the centre, n = 0)"],
         ans="7 images", yt=("A grating with d = 2.5 × 10⁻⁶ m is used with 500 nm light. What is the highest order?", "d ÷ λ = 5.0, but n = 5 would need θ = 90°, so the highest visible order is 4")),
    dict(L=4, after="The electromagnetic spectrum", t="Which part of the spectrum?", img="we17_em.png",
         q="An electromagnetic wave has a frequency of 1.0 × 10¹⁸ Hz. Find its wavelength and name the region of the spectrum.",
         steps=["All electromagnetic waves travel at c = 3.0 × 10⁸ m s⁻¹ in a vacuum", "λ = c ÷ f = 3.0 × 10⁸ ÷ 1.0 × 10¹⁸ = 3.0 × 10⁻¹⁰ m", "This is far shorter than visible light (about 10⁻⁷ m)"],
         ans="3.0 × 10⁻¹⁰ m: X-rays", yt=("A microwave oven uses 2.45 GHz. Find the wavelength.", "3.0 × 10⁸ ÷ 2.45 × 10⁹ = 0.12 m")),
    dict(L=0, t="Experiment 17: a sample result", img="we17_grating.png", hl=True,
         q="In Experiment 17 a grating with 300 lines per mm gives first order images at 10.4° each side of the centre. Find the wavelength of the laser light.",
         steps=["d = 1 ÷ 300 000 = 3.33 × 10⁻⁶ m", "nλ = d sin θ with n = 1", "λ = 3.33 × 10⁻⁶ × sin 10.4° = 3.33 × 10⁻⁶ × 0.181"], ans="6.0 × 10⁻⁷ m",
         yt=("Why measure the angle between the two first order images and halve it?", "It gives a more accurate angle and cancels any error from the grating not being exactly at 90° to the beam")),
]
