"""Chapter 1 worked examples (The Nature of Science)."""
from wedraw import *

def art():
    f, ax = blank(7, 3.6, (0, 10), (0, 5))
    ax.add_patch(Rectangle((0.5, 2.6), 9.0, 0.7, fc="#E8D9B5", ec="#8A6A2F", lw=2)); lbl(ax, 5, 2.95, "bench", 15)
    dim(ax, 0.5, 4.0, 9.5, 4.0, "true length 95.25 cm", off=(0, 0.4)); dim(ax, 0.5, 1.6, 9.45, 1.6, "measured 95.22 cm", off=(0, -0.45))
    save(f, "we01_bench.png")
    f, ax = graph("reading number", "time for 20 swings (s)", 6.5, 4.4)
    t = [46.2, 45.6, 47.0, 46.0, 45.2]; ax.plot(range(1, 6), t, "o", ms=12, color=BLUE); ax.axhline(46.0, color=GREEN, lw=2.5, ls="--")
    ax.text(5.1, 46.08, "mean 46.0 s", color=GREEN, fontsize=15, va="bottom", ha="right"); ax.set_ylim(44.5, 47.5); ax.set_xticks(range(1, 6))
    save(f, "we01_mean.png")
    f, ax = blank(6.5, 4.6, (0, 10), (0, 7.5))
    rows = [("mega  M", "× 10⁶"), ("kilo  k", "× 10³"), ("(base unit)", "× 1"), ("milli  m", "× 10⁻³"), ("micro  μ", "× 10⁻⁶"), ("nano  n", "× 10⁻⁹")]
    for i, (a, b) in enumerate(rows):
        y = 6.4 - i * 1.1; box(ax, 1.0, y, 4.6, 0.85, a, fc=SOFT if i != 2 else "#FFF6DA", size=16, bold=True); lbl(ax, 7.6, y + 0.42, b, 18, NAVY, bold=True)
    save(f, "we01_prefix.png")
    f, ax = blank(6.5, 4.2, (0, 10), (0, 6.5))
    ax.add_patch(Circle((3.0, 3.3), 2.2, fc="white", ec=RED, lw=10)); lbl(ax, 3.0, 3.3, "90", 46, INK, bold=True); lbl(ax, 3.0, 0.5, "km/h", 18)
    lbl(ax, 7.4, 4.3, "1 km = 1000 m", 17, NAVY); lbl(ax, 7.4, 3.1, "1 h = 3600 s", 17, NAVY); lbl(ax, 7.4, 1.9, "÷ 3.6", 22, GREEN, bold=True)
    save(f, "we01_speed.png")
    f, ax = blank(6.5, 3.6, (0, 10), (0, 5))
    box(ax, 0.3, 2.8, 9.4, 1.2, "299 792 458 m s⁻¹", fc=SOFT, size=22, bold=True); arrow(ax, 5, 2.7, 5, 1.8, col=GREEN)
    box(ax, 1.8, 0.4, 6.4, 1.2, "3.00 × 10⁸ m s⁻¹", fc="#E3F1E8", ec=GREEN, size=22, bold=True)
    save(f, "we01_sci.png")
    f, ax = blank(6.5, 4.2, (0, 10), (0, 6.5))
    lbl(ax, 5, 5.7, "s  =  ut  +  ½at²", 24, NAVY, bold=True)
    for x, t in ((1.4, "m"), (4.5, "m s⁻¹ × s"), (7.9, "m s⁻² × s²")): box(ax, x - 1.25, 3.4, 2.5, 1.0, t, fc=SOFT, size=15)
    for x in (1.4, 4.5, 7.9): box(ax, x - 1.25, 1.2, 2.5, 1.0, "m", fc="#E3F1E8", ec=GREEN, size=20, bold=True); arrow(ax, x, 3.3, x, 2.3, col=GREEN)
    save(f, "we01_units.png")

WE = [
    dict(L=2, rep="Percentage error", t="Percentage error", img="we01_bench.png",
         q="The true length of a bench is 95.25 cm. A student measures it as 95.22 cm. Find the error and the percentage error.",
         steps=["Error = true value − measured value", "Error = 95.25 − 95.22 = 0.03 cm", "% error = (error ÷ true value) × 100", "= (0.03 ÷ 95.25) × 100 = 0.031%"],
         ans="0.03 cm; 0.03%",
         yt=("The accepted value of g is 9.81 m s⁻². A class measures 9.60 m s⁻². Find the percentage error.", "Error = 0.21 m s⁻²; (0.21 ÷ 9.81) × 100 = 2.1%")),
    dict(L=2, after="Percentage error", t="Averaging repeated readings", img="we01_mean.png",
         q="A student times 20 swings of a pendulum five times: 46.2 s, 45.6 s, 47.0 s, 46.0 s and 45.2 s. Find the mean time and the time for one swing. Why repeat?",
         steps=["Add the readings: 46.2 + 45.6 + 47.0 + 46.0 + 45.2 = 230.0 s", "Mean = 230.0 ÷ 5 = 46.0 s", "One swing: 46.0 ÷ 20 = 2.30 s",
                "Repeating and averaging reduces random error"], ans="46.0 s; 2.30 s",
         yt=("Four readings of a length are 12.4 cm, 12.6 cm, 12.5 cm and 12.7 cm. Find the mean.", "(12.4 + 12.6 + 12.5 + 12.7) ÷ 4 = 50.2 ÷ 4 = 12.55 cm (12.6 cm to 3 s.f.)"),
         note="Ask which reading is furthest from the mean. Averaging does not remove a systematic error such as a stopwatch that runs slow."),
    dict(L=3, rep="Converting to SI units", t="Converting to SI units", img="we01_prefix.png",
         q="Convert to SI units: (a) 12 mm  (b) 400 mJ  (c) 7 MW  (d) 250 g",
         steps=["(a) milli = 10⁻³: 12 mm = 12 × 10⁻³ m = 0.012 m", "(b) 400 mJ = 400 × 10⁻³ J = 0.4 J", "(c) mega = 10⁶: 7 MW = 7 × 10⁶ W",
                "(d) The SI unit of mass is the kg: 250 g = 250 ÷ 1000 = 0.25 kg"], ans="0.012 m; 0.4 J; 7 × 10⁶ W; 0.25 kg",
         yt=("Convert to SI units: (a) 3.5 km  (b) 20 μs  (c) 650 nm", "(a) 3500 m  (b) 2 × 10⁻⁵ s  (c) 6.5 × 10⁻⁷ m")),
    dict(L=3, after="Converting to SI units", t="Speed limit in m s⁻¹", img="we01_speed.png",
         q="The speed limit on many Irish roads is 90 km/h. Convert this to m s⁻¹.",
         steps=["90 km = 90 × 1000 = 90 000 m", "1 hour = 60 × 60 = 3600 s", "Speed = 90 000 ÷ 3600", "Shortcut: km/h ÷ 3.6 = m s⁻¹"], ans="25 m s⁻¹",
         yt=("Convert 120 km/h (the motorway limit) to m s⁻¹.", "120 ÷ 3.6 = 33.3 m s⁻¹")),
    dict(L=4, after="Significant figures", t="Scientific notation and significant figures", img="we01_sci.png",
         q="The speed of light is 299 792 458 m s⁻¹. Write it in scientific notation to 3 significant figures.",
         steps=["Scientific notation: one non-zero digit before the decimal point", "299 792 458 = 2.997 924 58 × 10⁸", "3 s.f.: 2.99|79… rounds up to 3.00",
                "Keep the zeros: they are significant"], ans="3.00 × 10⁸ m s⁻¹",
         yt=("Write 0.000 045 6 m in scientific notation to 2 significant figures.", "4.6 × 10⁻⁵ m")),
    dict(L=4, after="Unit analysis", t="Checking an equation with units", img="we01_units.png",
         q="Use units to check that the equation s = ut + ½at² could be correct (s in m, u in m s⁻¹, t in s, a in m s⁻²).",
         steps=["Left side: s has units m", "First term: ut has units m s⁻¹ × s = m", "Second term: at² has units m s⁻² × s² = m (½ has no units)",
                "Every term has units of metres, so the equation is homogeneous"], ans="The units match on both sides, so the equation could be correct",
         yt=("Show that v² = u² + 2as has the same units on both sides.", "v² and u²: (m s⁻¹)² = m² s⁻²; as: m s⁻² × m = m² s⁻². All terms m² s⁻²"),
         note="Remind students that matching units show an equation could be right; they do not prove the numbers (like ½) are right."),
]
