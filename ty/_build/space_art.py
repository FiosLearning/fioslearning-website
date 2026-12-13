import math, random, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, Polygon, FancyBboxPatch, Wedge
from matplotlib import font_manager as fm
FD = "/home/claude/tybuild/fonts/"
for f in ["SS3-Reg.ttf", "SS3-Bold.ttf", "SS3-Semi.ttf"]: fm.fontManager.addfont(FD + f)
fm.fontManager.addfont("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf")
plt.rcParams["font.family"] = "FiosSS Semi"
IMG = "/home/claude/tybuild/img/"; ART = "/home/claude/tybuild/art/"
INK = "#1d2a20"; MUTED = "#5c6a5f"
Y = "#FFD166"; R = "#EF476F"; T = "#06D6A0"; W = "#F4F6FF"; BG = "#05081A"; V = "#7B61FF"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)

def phase(ax, x, y, r, p, lit="#f3e9b5", dark="#3a3f55", ec=INK):
    """Draw the Moon as seen from the northern hemisphere. p: 0 new, 0.25 first quarter, 0.5 full, 0.75 last quarter."""
    ax.add_patch(Circle((x, y), r, fc=dark, ec=ec, lw=1.2))
    k = math.cos(2 * math.pi * p); t1 = np.linspace(math.pi / 2, -math.pi / 2, 60); t2 = t1[::-1]
    if p <= 0.5: pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in t1] + [(x + k * r * math.cos(t), y + r * math.sin(t)) for t in t2]
    else: pts = [(x - r * math.cos(t), y + r * math.sin(t)) for t in t1] + [(x - k * r * math.cos(t), y + r * math.sin(t)) for t in t2]
    if abs(k - 1) > 1e-6: ax.add_patch(Polygon(pts, fc=lit, ec="none"))
    ax.add_patch(Circle((x, y), r, fc="none", ec=ec, lw=1.2))

NAMES = ["New", "Waxing crescent", "First quarter", "Waxing gibbous", "Full", "Waning gibbous", "Last quarter", "Waning crescent"]

def solar_scale():
    f, ax = fig(10, 3.2, (-1.5, 32), (-3.2, 6.8))
    ax.plot([0, 30.5], [0, 0], color=MUTED, lw=2)
    for m in range(0, 31, 5): ax.plot([m, m], [-0.25, 0.25], color=MUTED, lw=1.5); ax.text(m, -0.9, "%d m" % m, ha="center", fontsize=10, color=MUTED)
    ax.add_patch(Circle((0, 0), 0.3, fc="#f4a52a", zorder=3)); ax.text(0, 1.0, "Sun", ha="center", fontsize=12, weight="bold")
    data = [("Mercury", 0.39, "#9aa3ad"), ("Venus", 0.72, "#e9c46a"), ("Earth", 1.0, "#2a9d8f"), ("Mars", 1.52, "#e76f51"), ("Jupiter", 5.2, "#d4a373"), ("Saturn", 9.58, "#e9c46a"), ("Uranus", 19.2, "#8ecae6"), ("Neptune", 30.1, "#457b9d")]
    for i, (n, d, c) in enumerate(data):
        ax.add_patch(Circle((d, 0), 0.22, fc=c, ec=INK, lw=0.8, zorder=4))
        if d < 2: yy = [2.0, 3.3, 4.6, 5.9][i]; ax.plot([d, 3.2], [0.25, yy], color=MUTED, lw=0.8); ax.text(3.4, yy, "%s %.2f m" % (n, d), fontsize=11, va="center")
        else: ax.text(d, 1.0, n, ha="center", fontsize=12, weight="bold"); ax.text(d, -1.9, "%.1f m" % d, ha="center", fontsize=10.5)
    ax.text(16, -2.9, "Scale: 1 AU = 1 metre (planet sizes NOT to scale: at this scale the Earth would be smaller than a grain of sand)", ha="center", fontsize=10.5, color=MUTED)
    save(f, "solar_scale")

PLOUGH = [(0.0, 1.4), (1.2, 2.0), (2.2, 2.2), (3.2, 2.3), (4.6, 3.1), (4.8, 1.8), (3.5, 1.3)]
CASS = [(0, 1.1), (1.0, 0), (2.0, 0.9), (3.0, 0), (4.1, 1.3)]
ORION = {"Betelgeuse": (0, 3.4), "Bellatrix": (2.2, 3.2), "b1": (0.75, 1.6), "b2": (1.15, 1.75), "b3": (1.55, 1.9), "Saiph": (0.4, 0), "Rigel": (2.4, 0.2)}

def star(ax, x, y, s=0.16, c=INK): ax.add_patch(Circle((x, y), s, fc=c, zorder=4))
def constellations():
    f, ax = fig(10, 4.4, (0, 30), (0, 13.2))
    for x0 in (0.3, 10.3, 20.3): ax.add_patch(Circle((x0 + 4.7, 6.2), 4.6, fc="none", ec=MUTED, lw=1, ls="--"))
    # Plough and the Pole Star
    ox, oy = 2.4, 2.2; P = [(ox + x, oy + y) for x, y in PLOUGH]
    ax.plot(*zip(*P[:4]), color="#457b9d", lw=1.5); ax.plot(*zip(*(P[3:] + [P[3]])), color="#457b9d", lw=1.5)
    for p in P: star(ax, *p)
    pol = (P[5][0] + 3.5 * (P[4][0] - P[5][0]), P[5][1] + 3.5 * (P[4][1] - P[5][1]))
    ax.plot([P[4][0], pol[0]], [P[4][1], pol[1]], color="#e63946", lw=1.3, ls=":"); star(ax, *pol, s=0.22, c="#e63946"); ax.text(pol[0] + 0.4, pol[1], "Polaris", fontsize=11, va="center", color="#e63946")
    ax.text(5.0, 0.3, "The Plough and the Pole Star", ha="center", fontsize=12, weight="bold")
    # Cassiopeia
    C = [(12.7 + x * 1.15, 5.3 + y * 1.2) for x, y in CASS]; ax.plot(*zip(*C), color="#457b9d", lw=1.5)
    for p in C: star(ax, *p)
    ax.text(15.0, 0.3, "Cassiopeia (the W)", ha="center", fontsize=12, weight="bold")
    # Orion
    O = {k: (22.6 + x * 1.7, 3.2 + y * 1.6) for k, (x, y) in ORION.items()}
    for a, b in [("Betelgeuse", "Bellatrix"), ("Betelgeuse", "b1"), ("Bellatrix", "b3"), ("b1", "b2"), ("b2", "b3"), ("b1", "Saiph"), ("b3", "Rigel")]: ax.plot(*zip(O[a], O[b]), color="#457b9d", lw=1.5)
    for k, p in O.items(): star(ax, *p, s=0.22 if k in ("Betelgeuse", "Rigel") else 0.16)
    ax.text(25.0, 0.3, "Orion (winter)", ha="center", fontsize=12, weight="bold")
    save(f, "constellations")

def moon_phases():
    f, ax = fig(8, 6.4, (-12.5, 13), (-10, 10))
    for yy in (-6, -3, 0, 3, 6): ax.annotate("", xy=(-10.2, yy), xytext=(-12.3, yy), arrowprops=dict(arrowstyle="->", lw=2, color="#e9a23b"))
    ax.text(-10.5, 8.4, "Sunlight", ha="center", fontsize=12, weight="bold", color="#b07a10")
    ax.add_patch(Circle((0, 0), 1.4, fc="#2a9d8f", ec=INK)); ax.text(0, 0, "Earth", ha="center", va="center", fontsize=10, color="white", weight="bold")
    ax.add_patch(Circle((0, 0), 5, fc="none", ec=MUTED, lw=1, ls="--"))
    for i in range(8):
        a = math.radians(180 + 45 * i); x, y = 5 * math.cos(a), 5 * math.sin(a)
        ax.add_patch(Circle((x, y), 0.7, fc="#3a3f55", ec=INK)); ax.add_patch(Wedge((x, y), 0.7, 90, 270, fc="#f3e9b5", ec=INK))
        ox, oy = 8.4 * math.cos(a), 8.4 * math.sin(a); phase(ax, ox, oy, 0.9, i / 8)
        ax.text(x * 0.62, y * 0.62, str(i + 1), ha="center", va="center", fontsize=10, weight="bold")
    ax.annotate("", xy=(4.6, 2.0), xytext=(4.0, 3.2), arrowprops=dict(arrowstyle="<-", lw=1.8, color=MUTED, connectionstyle="arc3,rad=-0.25"))
    ax.text(12.8, -9.6, "Inner ring: the Moon from above (always half lit).\nOuter ring: what we see from Ireland.", ha="right", fontsize=9.5, color=MUTED)
    save(f, "moon_phases")

def phase_cards():
    f, ax = fig(8, 4.4, (0, 20), (0, 11)); order = [3, 6, 0, 5, 1, 7, 2, 4]
    for j, i in enumerate(order):
        x, y = 0.4 + (j % 4) * 4.9, 5.8 if j < 4 else 0.4
        ax.add_patch(Rectangle((x, y), 4.6, 4.8, fc="white", ec=MUTED, lw=1, ls="--")); phase(ax, x + 2.3, y + 2.6, 1.6, i / 8)
        ax.text(x + 0.3, y + 0.3, chr(65 + j), fontsize=11, weight="bold", color=MUTED)
    save(f, "phase_cards")

def telescope():
    f, ax = fig(9, 3.6, (0, 25), (0, 10))
    ax.add_patch(Ellipse((3, 5), 0.7, 6, fc="#bde0fe", ec=INK, lw=1.5)); ax.add_patch(Ellipse((19, 5), 0.45, 3, fc="#bde0fe", ec=INK, lw=1.5))
    for y in (3, 5, 7):
        e = 5 - (y - 5) * 3 / 13
        ax.plot([0.2, 3], [y, y], color="#e63946", lw=1.6); ax.plot([3, 16], [y, 5], color="#e63946", lw=1.6)
        ax.plot([16, 19], [5, e], color="#e63946", lw=1.6); ax.plot([19, 22], [e, e], color="#e63946", lw=1.6)
    ax.add_patch(Ellipse((23, 5), 1.4, 1.0, fc="white", ec=INK)); ax.add_patch(Circle((22.8, 5), 0.3, fc=INK))
    ax.annotate("", xy=(16, 1.6), xytext=(3, 1.6), arrowprops=dict(arrowstyle="<->", color=MUTED)); ax.text(9.5, 0.6, "focal length of objective", ha="center", fontsize=11)
    ax.annotate("", xy=(19, 1.6), xytext=(16, 1.6), arrowprops=dict(arrowstyle="<->", color=MUTED)); ax.text(17.5, 0.6, "eyepiece f", ha="center", fontsize=11)
    ax.plot([16, 16], [1.4, 8.4], color=MUTED, ls=":", lw=1); ax.text(16, 8.8, "image forms here", ha="center", fontsize=10.5, color=MUTED)
    ax.text(3.8, 8.6, "Objective lens (long focus)", ha="left", fontsize=11.5, weight="bold"); ax.text(20.2, 7.6, "Eyepiece\n(short focus)", ha="center", fontsize=11.5, weight="bold")
    ax.text(0.1, 1.2, "light from a\ndistant object", fontsize=10.5)
    save(f, "telescope")

def rainbow(ax, x, y, w, h, alpha=1.0):
    img = plt.cm.turbo(np.linspace(0.97, 0.08, 400))[None, :, :]; ax.imshow(img, extent=(x, x + w, y, y + h), aspect="auto", alpha=alpha, zorder=1)
def spectra():
    f, ax = fig(8, 4.2, (0, 20), (0, 10.5))
    ax.text(0.2, 9.7, "Continuous (hot filament, the Sun's glowing surface)", fontsize=11.5, weight="bold"); rainbow(ax, 0.2, 7.6, 19.6, 1.6)
    ax.text(0.2, 6.3, "Line spectrum (glowing gas, e.g. in a fluorescent lamp)", fontsize=11.5, weight="bold"); ax.add_patch(Rectangle((0.2, 4.2), 19.6, 1.6, fc="black"))
    cm = plt.cm.turbo
    for p in (0.16, 0.42, 0.55, 0.78): x = 0.2 + p * 19.6; ax.add_patch(Rectangle((x, 4.2), 0.25, 1.6, fc=cm(0.97 - p * 0.89), zorder=3))
    ax.text(0.2, 2.9, "Starlight: rainbow with dark lines (the elements in the star)", fontsize=11.5, weight="bold"); rainbow(ax, 0.2, 0.8, 19.6, 1.6)
    for p in (0.16, 0.42, 0.55, 0.78, 0.3): x = 0.2 + p * 19.6; ax.add_patch(Rectangle((x, 0.8), 0.18, 1.6, fc="black", zorder=3))
    ax.text(0.2, 0.15, "red", fontsize=10, color=MUTED); ax.text(19.8, 0.15, "violet", fontsize=10, color=MUTED, ha="right")
    ax.set_ylim(0, 10.5); save(f, "spectra")

def spectrum_strips():
    f, ax = fig(8, 8.6, (0, 20), (0, 21.5))
    for i, lab in enumerate(["LED torch", "Filament bulb", "Fluorescent lamp", "Coloured LED", "Mystery lamp"]):
        y = 17.6 - i * 4.2; ax.text(0.2, y + 2.4, lab, fontsize=12, weight="bold"); ax.add_patch(Rectangle((0.2, y), 19.6, 1.8, fc="none", ec=INK, lw=1.2)); rainbow(ax, 0.2, y, 19.6, 0.35, 0.6)
        for j, c in enumerate(["red", "orange", "yellow", "green", "blue", "violet"]): ax.text(0.2 + 1.6 + j * 3.3, y - 0.7, c, ha="center", fontsize=9.5, color=MUTED)
    save(f, "spectrum_strips")

def rocket_forces():
    f, ax = fig(5, 6, (0, 10), (0, 12))
    ax.add_patch(Polygon([[5, 10.4], [4, 8.4], [6, 8.4]], fc=R)); ax.add_patch(Rectangle((4, 4.2), 2, 4.2, fc="#e5e5e5", ec=INK)); ax.add_patch(Circle((5, 7.1), 0.45, fc="#8ecae6", ec=INK))
    ax.add_patch(Polygon([[4, 4.2], [3, 3.4], [4, 5.4]], fc=R)); ax.add_patch(Polygon([[6, 4.2], [7, 3.4], [6, 5.4]], fc=R))
    ax.add_patch(Polygon([[4.3, 4.2], [5.7, 4.2], [5, 2.2]], fc="#f4a261")); ax.add_patch(Polygon([[4.6, 4.2], [5.4, 4.2], [5, 2.9]], fc=Y))
    ax.annotate("", xy=(2.2, 10.6), xytext=(2.2, 6.0), arrowprops=dict(arrowstyle="-|>", lw=4, color=T, mutation_scale=22)); ax.text(1.9, 11.0, "THRUST", fontsize=12, weight="bold", color="#0a8f6c")
    ax.annotate("", xy=(7.8, 2.6), xytext=(7.8, 6.0), arrowprops=dict(arrowstyle="-|>", lw=3, color="#457b9d", mutation_scale=20)); ax.text(7.0, 2.0, "WEIGHT", fontsize=12, weight="bold", color="#457b9d")
    ax.annotate("", xy=(5, 0.3), xytext=(5, 2.0), arrowprops=dict(arrowstyle="-|>", lw=3, color="#e76f51", mutation_scale=18)); ax.text(5.5, 0.6, "gas pushed down", fontsize=10.5, color="#c45a3e")
    ax.text(6.4, 9.4, "rocket pushed up", fontsize=10.5)
    save(f, "rocket_forces")

def iss_orbit():
    f, ax = fig(6, 5, (0, 12), (-0.6, 10))
    ax.add_patch(Circle((5, 4), 3.0, fc="#2a9d8f", ec=INK)); ax.text(5, 4, "Earth", ha="center", va="center", color="white", fontsize=13, weight="bold")
    ax.add_patch(Circle((5, 4), 4.4, fc="none", ec=MUTED, ls="--", lw=1.2))
    x, y = 5, 8.4; ax.add_patch(Rectangle((x - 0.5, y - 0.15), 1.0, 0.3, fc="#e5e5e5", ec=INK)); ax.add_patch(Rectangle((x - 1.1, y - 0.35), 0.5, 0.7, fc="#457b9d")); ax.add_patch(Rectangle((x + 0.6, y - 0.35), 0.5, 0.7, fc="#457b9d"))
    ax.annotate("", xy=(8.6, 8.4), xytext=(6.0, 8.4), arrowprops=dict(arrowstyle="-|>", lw=3, color=T, mutation_scale=18)); ax.text(7.4, 9.0, "moving sideways fast", fontsize=11, ha="center")
    ax.annotate("", xy=(5, 6.6), xytext=(5, 7.9), arrowprops=dict(arrowstyle="-|>", lw=3, color=R, mutation_scale=18)); ax.text(5.4, 7.0, "gravity pulls down", fontsize=11)
    ax.text(9.6, 1.6, "Result: it keeps\nfalling around\nthe Earth", fontsize=11.5, weight="bold", ha="center")
    save(f, "iss_orbit")

def mars_earth():
    f, ax = fig(9, 4, (0, 22.5), (0, 10))
    ax.add_patch(Circle((2.5, 6.0), 2.3, fc="#2a9d8f", ec=INK)); ax.text(2.5, 3.0, "Earth", ha="center", fontsize=13, weight="bold")
    ax.add_patch(Circle((6.8, 6.0), 1.22, fc="#e76f51", ec=INK)); ax.text(6.8, 3.0, "Mars", ha="center", fontsize=13, weight="bold")
    ax.text(4.6, 1.6, "(sizes to scale: Mars is about half as wide)", ha="center", fontsize=10, color=MUTED)
    rows = [("", "Earth", "Mars"), ("Gravity", "100%", "about 38%"), ("Average temp.", "about 15 °C", "about −60 °C"), ("Air", "nitrogen and oxygen", "thin, mostly CO₂"), ("Day", "24 h", "about 24 h 40 min"), ("Year", "365 days", "687 Earth days")]
    for i, (a, b, c) in enumerate(rows):
        yy = 9.2 - i * 1.4; wt = "bold" if i == 0 else "normal"
        ax.text(9.6, yy, a, fontsize=11.5, weight="bold"); ax.text(12.9, yy, b, fontsize=11.5, weight=wt); ax.text(17.6, yy, c, fontsize=11.5, weight=wt)
    save(f, "mars_earth")

def transit():
    f, ax = fig(8, 5, (0, 20), (0, 12.5))
    ax.add_patch(Circle((10, 9.2), 2.8, fc="#f4c542", ec="#d39a10", lw=2))
    for x, a in [(6.0, 0.35), (10, 1.0), (14.0, 0.35)]: ax.add_patch(Circle((x, 9.0), 0.55, fc=INK, alpha=a))
    ax.annotate("", xy=(14.8, 5.9), xytext=(5.2, 5.9), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.5)); ax.text(10, 5.15, "planet moves across the star", ha="center", fontsize=11, color=MUTED)
    ax.plot([2, 2], [0.8, 4.8], color=INK, lw=1.5); ax.plot([2, 18], [0.8, 0.8], color=INK, lw=1.5)
    xs = np.linspace(2.2, 17.8, 300); d = np.abs(xs - 10); ys = np.clip(2.4 + 1.8 * (d - 3.4) / 0.8, 2.4, 4.2); ax.plot(xs, ys, color="#e63946", lw=2.5)
    ax.text(1.5, 3.0, "brightness", rotation=90, ha="center", fontsize=11); ax.text(10, 0.1, "time", ha="center", fontsize=11); ax.text(10, 1.6, "dip", ha="center", fontsize=11, weight="bold", color="#e63946")
    save(f, "transit")

def mirror_star():
    f, ax = fig(6, 6, (-10, 10), (-10, 10))
    def pts(R1, R2): return [((R1 if k % 2 == 0 else R2) * math.cos(math.pi / 2 + k * math.pi / 5), (R1 if k % 2 == 0 else R2) * math.sin(math.pi / 2 + k * math.pi / 5)) for k in range(10)]
    ax.add_patch(Polygon(pts(9.2, 4.0), fc="none", ec=INK, lw=2)); ax.add_patch(Polygon(pts(7.6, 3.1), fc="none", ec=INK, lw=2))
    ax.add_patch(Circle((0, 8.15), 0.25, fc=R)); ax.text(1.3, 8.15, "start", fontsize=11, va="center", color=R)
    save(f, "mirror_star")

def letter_chart():
    f = plt.figure(figsize=(7, 8.6)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 10); ax.set_ylim(0, 12.3); ax.axis("off")
    y = 10.6
    for row, size in [("E", 150), ("T  O", 100), ("L  P  E  D", 70), ("F  E  C  O  T  Z", 46), ("D  E  F  P  O  T  E  C", 30), ("L  E  F  O  D  P  C  T  Z  E", 20)]:
        ax.text(5, y, row, ha="center", va="center", fontsize=size, fontfamily="DejaVu Sans", weight="bold", color="black"); y -= size / 72 * 1.15 + 0.5
    save(f, "letter_chart")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=Y)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("MISSION CONTROL", "•", "3 · 2 · 1 · LIFT-OFF", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else (3.3 if t.startswith("M") else 3.9)
    save(f, "space_banner", ART, True)
def starbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for _ in range(110):
        x, y, s = random.uniform(0, 10), random.uniform(0, 10), random.uniform(0.02, 0.1); ax.add_patch(Circle((x, y), s, fc=W, alpha=min(1, a * 5)))
    for k in range(4): ax.add_patch(Ellipse((5, 5), 3 + k * 2.2, 1.4 + k * 1.0, angle=-18, fc="none", ec=col, lw=2, alpha=a))
    ax.add_patch(Circle((5, 5), 0.7, fc=col, alpha=a * 2))
    save(f, name, ART, True)
def motif(n, draw): f, ax = fig(5, 5); draw(ax); save(f, "space_L%02d" % n, ART, True)
def m1(ax):
    ax.add_patch(Circle((1.4, 5), 1.2, fc=Y))
    for x, r, c in [(3.4, 0.25, W), (4.3, 0.35, T), (5.6, 0.75, "#d4a373"), (7.3, 0.6, Y), (8.7, 0.45, "#8ecae6")]: ax.add_patch(Circle((x, 5), r, fc=c))
    ax.add_patch(Ellipse((7.3, 5), 2.0, 0.4, fc="none", ec=W, lw=2)); ax.plot([0.5, 9.5], [3.2, 3.2], color=R, lw=3, ls="--")
def m2(ax):
    P = [(1 + x * 1.5, 2 + y * 1.5) for x, y in PLOUGH]; ax.plot(*zip(*P[:4]), color=T, lw=3); ax.plot(*zip(*(P[3:] + [P[3]])), color=T, lw=3)
    for p in P: ax.add_patch(Circle(p, 0.25, fc=W))
    ax.plot([P[4][0], 7.2], [P[4][1], 9.0], color=Y, lw=2, ls=":"); ax.add_patch(Circle((7.2, 9.0), 0.4, fc=Y))
def m3(ax): phase(ax, 5, 5, 4, 0.12, lit=Y, dark="#1c2450", ec="none"); ax.add_patch(Circle((8.8, 8.6), 0.3, fc=W)); ax.add_patch(Circle((1.4, 1.6), 0.2, fc=W))
def m4(ax):
    ax.add_patch(Polygon([[1.4, 3.6], [8.6, 7.4], [9.0, 6.4], [1.8, 2.8]], fc=W)); ax.add_patch(Polygon([[8.2, 7.2], [9.4, 7.9], [9.9, 6.6], [8.7, 6.1]], fc=T))
    ax.plot([4.4, 3.2], [4.6, 0.6], color=Y, lw=5); ax.plot([4.4, 5.8], [4.6, 0.6], color=Y, lw=5); ax.add_patch(Circle((8.2, 9.0), 0.4, fc=Y))
def m5(ax):
    ax.add_patch(Polygon([[1, 2], [4.4, 8.2], [5.6, 2]], fc="none", ec=W, lw=5)); ax.plot([0, 3.1], [6.2, 4.6], color=W, lw=4)
    for i, c in enumerate(["#ff4d4d", "#ff9f1c", Y, T, "#3a86ff", V]): ax.add_patch(Polygon([[4.9, 4.6], [9.9, 7.6 - i * 0.9], [9.9, 6.8 - i * 0.9]], fc=c))
def m6(ax):
    ax.add_patch(Polygon([[5, 9.6], [3.8, 7.4], [6.2, 7.4]], fc=R)); ax.add_patch(Rectangle((3.8, 3.4), 2.4, 4.0, fc=W)); ax.add_patch(Circle((5, 6.0), 0.6, fc=T))
    ax.add_patch(Polygon([[3.8, 3.4], [2.6, 2.4], [3.8, 5.0]], fc=R)); ax.add_patch(Polygon([[6.2, 3.4], [7.4, 2.4], [6.2, 5.0]], fc=R))
    ax.add_patch(Polygon([[4.0, 3.4], [6.0, 3.4], [5, 0.6]], fc="#ff9f1c")); ax.add_patch(Polygon([[4.5, 3.4], [5.5, 3.4], [5, 1.6]], fc=Y))
def m7(ax):
    ax.add_patch(Rectangle((4.2, 4.4), 1.6, 1.2, fc=W))
    for x in (0.6, 2.5, 6.0, 7.9): ax.add_patch(Rectangle((x, 3.6), 1.5, 2.8, fc="#3a86ff", ec=W, lw=1.5))
    ax.plot([2.1, 7.9], [5, 5], color=W, lw=3); ax.add_patch(Circle((5, 8.4), 0.35, fc=Y)); ax.add_patch(Circle((5, -6), 8.4, fc=T, alpha=0.5))
def m8(ax):
    ax.add_patch(Circle((5, 4.2), 3.6, fc=R))
    for x, y, r in [(3.6, 3.2, 0.6), (6.2, 5.4, 0.45), (6.0, 2.4, 0.35), (3.9, 5.6, 0.3)]: ax.add_patch(Circle((x, y), r, fc="#c2334f"))
    ax.add_patch(Wedge((5, 7.75), 1.3, 0, 180, fc="#8ecae6", ec=W, lw=3)); ax.add_patch(Circle((8.8, 9.0), 0.3, fc=Y)); ax.add_patch(Circle((1.2, 8.6), 0.18, fc=W))
def m9(ax):
    ax.add_patch(Circle((5, 6.6), 2.8, fc=Y)); ax.add_patch(Circle((5.6, 6.2), 0.6, fc=BG))
    xs = np.linspace(0.8, 9.2, 100); ys = np.where(np.abs(xs - 5) < 1.4, 1.1, 2.2); ax.plot(xs, ys, color=T, lw=4)
def m10(ax):
    ax.add_patch(Circle((5, 5), 4.2, fc="none", ec=Y, lw=7)); ax.add_patch(Circle((5, 5), 3.4, fc="#1c2450"))
    ax.add_patch(Polygon([[5, 8.0], [4.3, 6.6], [5.7, 6.6]], fc=R)); ax.add_patch(Rectangle((4.3, 4.2), 1.4, 2.4, fc=W)); ax.add_patch(Polygon([[4.4, 4.2], [5.6, 4.2], [5, 2.6]], fc="#ff9f1c"))
    for k in range(5): a = math.pi / 2 + (k - 2) * 0.42; ax.add_patch(Circle((5 + 3.8 * math.cos(a + math.pi), 5 + 3.8 * math.sin(a + math.pi)), 0.28, fc=W))

if __name__ == "__main__":
    solar_scale(); constellations(); moon_phases(); phase_cards(); telescope(); spectra(); spectrum_strips(); rocket_forces(); iss_orbit(); mars_earth(); transit(); mirror_star(); letter_chart()
    banner(); starbg("space_bg", Y, 0.08, 5); starbg("space_bg2", V, 0.12, 6)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
