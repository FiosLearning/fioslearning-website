"""Chapter 16 worked examples (Vibrations and Sound)."""
from wedraw import *
import numpy as np

def art():
    f, ax = blank(7, 3.2, (0, 10), (0, 4.4)); ax.add_patch(Rectangle((8.8, 0.6), 0.9, 3.4, fc="#C9B89A", ec=INK)); lbl(ax, 9.25, 0.3, "wall", 13)
    ax.add_patch(Circle((1.0, 2.4), 0.35, fc=BLUE)); ax.plot([1.0, 1.0], [0.7, 2.05], color=BLUE, lw=4); ray = lambda *a: arrow(ax, *a, col=RED)
    arrow(ax, 1.6, 2.8, 8.6, 2.8, col=RED); arrow(ax, 8.6, 2.0, 1.6, 2.0, col=RED, ls="--"); lbl(ax, 5, 3.4, "clap → echo after 0.50 s", 15, RED)
    save(f, "we16_echo.png")
    f, ax = blank(7, 3.6, (0, 10), (0, 5)); ax.plot([1.5, 2.2, 1.8, 2.6], [4.6, 3.6, 3.6, 2.4], color=GOLD, lw=4); lbl(ax, 2.0, 1.9, "flash: light\narrives at once", 13)
    lbl(ax, 7.0, 3.6, "thunder heard\n3.0 s later", 15, NAVY); arrow(ax, 3.2, 3.0, 5.6, 3.0, col=MUTE, ls="--"); ground(ax, 0.3, 9.7, 0.8)
    save(f, "we16_thunder.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((0.6, 2.0), 1.2, 1.4, fc="#888", ec=INK)); lbl(ax, 1.2, 1.5, "probe", 13)
    x = np.linspace(2, 9.5, 400); ax.plot(x, 2.7 + 0.6 * np.sin(2 * np.pi * (x - 2) / 0.6), color=GREEN, lw=1.8); lbl(ax, 5.8, 4.2, "2.0 MHz in body tissue", 15, NAVY)
    save(f, "we16_ultra.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.4))
    for xx, fq, lam in ((2.5, "20 Hz", "λ = 17 m"), (7.5, "20 000 Hz", "λ = 1.7 cm")): lbl(ax, xx, 4.2, fq, 18, NAVY, bold=True); lbl(ax, xx, 2.9, lam, 17, GREEN)
    lbl(ax, 5, 1.2, "range of human hearing", 15, MUTE)
    save(f, "we16_range.png")
    f, ax = blank(6.4, 4.6, (0, 10), (0, 7))
    for k, y in ((1, 5.6), (2, 3.6), (3, 1.6)):
        x = np.linspace(1, 9, 300)
        for s in (1, -1): ax.plot(x, y + s * 0.6 * np.sin(k * np.pi * (x - 1) / 8), color=BLUE, lw=2)
        lbl(ax, 9.6, y, "%d f₀" % k if k > 1 else "f₀", 14, NAVY, ha="left")
    lbl(ax, 5, 6.7, "f₀ = 256 Hz", 15, RED, bold=True)
    save(f, "we16_harm.png")
    f, ax = blank(7, 3.4, (0, 10), (0, 4.6)); ax.plot([0.5, 8.5], [2.8, 2.8], color=INK, lw=2.5)
    for x in (0.8, 7.8): ax.add_patch(Polygon([[x - 0.3, 1.8], [x + 0.3, 1.8], [x, 2.8]], fc=NAVY))
    ax.plot([8.5, 9.0, 9.0], [2.8, 2.8, 1.2], color=INK, lw=2); block(ax, 8.6, 0.4, 0.8, 0.8, "", fc="#FFF6DA", ec=GOLD); dim(ax, 0.8, 3.6, 7.8, 3.6, "l = 0.60 m", off=(0, 0.35)); lbl(ax, 9.0, 4.2, "T", 15, RED, bold=True)
    save(f, "we16_sono.png")

WE = [
    dict(L=1, rep="Echo", t="An echo", img="we16_echo.png",
         q="You clap and hear the echo from a wall 0.50 s later. How far away is the wall? (speed of sound = 340 m s⁻¹)",
         steps=["The sound travels to the wall and back", "Total distance = speed × time = 340 × 0.50 = 170 m", "Distance to wall = 170 ÷ 2"], ans="85 m",
         yt=("A ship's sonar pulse returns from the seabed 0.80 s after it is sent. Sound travels at 1500 m s⁻¹ in seawater. How deep is the sea?", "1500 × 0.80 ÷ 2 = 600 m")),
    dict(L=1, after="An echo", t="How far away is the storm?", img="we16_thunder.png",
         q="You see a lightning flash and hear the thunder 3.0 s later. How far away was the lightning? (speed of sound = 340 m s⁻¹)",
         steps=["Light arrives almost instantly (3 × 10⁸ m s⁻¹)", "So the delay is the time for the sound", "distance = 340 × 3.0"], ans="1020 m (about 1 km)",
         yt=("The thunder comes 5.0 s after the flash. How far away is the storm?", "340 × 5.0 = 1700 m")),
    dict(L=2, after="Limits of hearing and ultrasound", t="Wavelengths we can hear", img="we16_range.png",
         q="Humans hear from about 20 Hz to 20 000 Hz. Find the wavelengths of these sounds in air (speed 340 m s⁻¹).",
         steps=["λ = v ÷ f", "20 Hz: λ = 340 ÷ 20 = 17 m", "20 000 Hz: λ = 340 ÷ 20 000 = 0.017 m"], ans="17 m; 1.7 cm",
         yt=("Bats use ultrasound of 50 kHz. Find its wavelength in air.", "340 ÷ 50 000 = 6.8 × 10⁻³ m (6.8 mm)")),
    dict(L=2, after="Wavelengths we can hear", t="Ultrasound scanning", img="we16_ultra.png",
         q="An ultrasound scanner uses 2.0 MHz waves. Sound travels at 1500 m s⁻¹ in body tissue. Find the wavelength.",
         steps=["2.0 MHz = 2.0 × 10⁶ Hz", "λ = v ÷ f = 1500 ÷ 2.0 × 10⁶"], ans="7.5 × 10⁻⁴ m (0.75 mm)",
         yt=("Why is ultrasound safer than X-rays for scanning an unborn baby?", "It is not ionising radiation, so it does not damage cells in the same way")),
    dict(L=3, rep="String frequency", t="Fundamental frequency of a string", img="we16_sono.png", hl=True,
         q="A string 0.60 m long has a tension of 100 N and a mass per unit length of 1.0 × 10⁻³ kg m⁻¹. Find its fundamental frequency.",
         steps=["f = (1 ÷ 2l) × √(T ÷ μ)", "√(T ÷ μ) = √(100 ÷ 0.001) = √100 000 = 316 m s⁻¹", "f = (1 ÷ 1.2) × 316"], ans="263 Hz",
         yt=("The tension in that string is made four times bigger. What happens to the fundamental frequency?", "f ∝ √T, so f doubles to 527 Hz")),
    dict(L=3, after="Modes of a stretched string", t="Harmonics", img="we16_harm.png",
         q="A string has a fundamental frequency of 256 Hz. Find the frequencies of its 2nd and 3rd harmonics.",
         steps=["Harmonics are whole-number multiples of the fundamental", "2nd harmonic = 2 × 256 = 512 Hz", "3rd harmonic = 3 × 256 = 768 Hz"], ans="512 Hz; 768 Hz",
         yt=("A guitar string's 3rd harmonic is 330 Hz. Find its fundamental.", "330 ÷ 3 = 110 Hz")),
]
