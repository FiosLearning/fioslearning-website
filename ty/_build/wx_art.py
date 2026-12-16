import math, random, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, Polygon, FancyBboxPatch, Wedge, Arc
from matplotlib import font_manager as fm
FD = "/home/claude/tybuild/fonts/"
for f in ["SS3-Reg.ttf", "SS3-Bold.ttf", "SS3-Semi.ttf"]: fm.fontManager.addfont(FD + f)
fm.fontManager.addfont("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf")
plt.rcParams["font.family"] = "FiosSS Semi"
IMG = "/home/claude/tybuild/img/"; ART = "/home/claude/tybuild/art/"
INK = "#1d2a20"; MUTED = "#5c6a5f"; RED = "#e63946"; BLUE = "#457b9d"; GREEN = "#2a9d8f"; SEA = "#cfe8f6"; LAND = "#e9f0d8"
Y = "#FFD60A"; O = "#FB8500"; R = "#E63946"; T = "#8ECAE6"; W = "#E0E1DD"; BG = "#0D1B2A"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)
def arrow(ax, a, b, c=INK, lw=2.2, ms=16): ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=lw, color=c, mutation_scale=ms))
def cloud(ax, x, y, s, fc="#cfd8dc", ec=INK):
    for dx, dy, r in [(-1.0, 0, 0.8), (0, 0.35, 1.0), (1.0, 0, 0.8), (-0.5, -0.3, 0.7), (0.5, -0.3, 0.7)]: ax.add_patch(Circle((x + dx * s, y + dy * s), r * s, fc=fc, ec="none"))

def warnings():
    f, ax = fig(8, 2.6, (0, 24), (0, 7.8))
    for i, (c, t, s, tc) in enumerate([("#FFD60A", "YELLOW", "Be aware", INK), ("#FB8500", "ORANGE", "Be prepared", "white"), ("#E63946", "RED", "Take action", "white")]):
        x = 0.5 + i * 8; ax.add_patch(FancyBboxPatch((x, 1.0), 7, 5.6, boxstyle="round,pad=0,rounding_size=0.6", fc=c, ec=INK, lw=1.2))
        ax.text(x + 3.5, 4.6, t, ha="center", fontsize=24, fontfamily="Anton", color=tc); ax.text(x + 3.5, 2.4, s, ha="center", fontsize=15, weight="bold", color=tc)
    save(f, "warnings")

def isobars():
    f, ax = fig(7, 4.4, (0, 14), (0, 8.8)); ax.add_patch(Rectangle((0, 0), 14, 8.8, fc="#f4f8fb"))
    for k in range(5): ax.add_patch(Ellipse((4.0, 4.4), 1.4 + k * 1.3, 1.1 + k * 1.1, fc="none", ec=BLUE, lw=1.5))
    for k in range(3): ax.add_patch(Ellipse((11.4, 4.6), 1.6 + k * 2.2, 1.4 + k * 2.0, fc="none", ec=BLUE, lw=1.5))
    ax.text(4.0, 4.4, "L", ha="center", va="center", fontsize=26, weight="bold", color=RED); ax.text(11.4, 4.6, "H", ha="center", va="center", fontsize=26, weight="bold", color=BLUE)
    ax.text(4.0, 0.4, "Low: isobars close together,\nstrong wind, rain", ha="center", fontsize=11); ax.text(11.4, 0.4, "High: isobars far apart,\nlight wind, settled", ha="center", fontsize=11)
    arrow(ax, (9.0, 7.6), (6.6, 6.6), c=MUTED); ax.text(9.2, 7.9, "wind: high → low", fontsize=10.5, color=MUTED)
    ax.text(4.9, 7.0, "976", fontsize=9, color=BLUE); ax.text(5.6, 5.9, "980", fontsize=9, color=BLUE)
    save(f, "isobars")

def barometer():
    f, ax = fig(5, 4.4, (0, 10), (0, 8.8))
    ax.add_patch(FancyBboxPatch((1.0, 0.6), 4.2, 5.0, boxstyle="round,pad=0,rounding_size=0.4", fc="#e8f4fb", ec=INK, lw=2))
    ax.add_patch(Arc((3.1, 5.6), 4.2, 0.8, theta1=0, theta2=180, color=RED, lw=3)); ax.plot([0.9, 5.3], [5.4, 5.4], color=INK, lw=3)
    ax.plot([3.1, 8.2], [5.9, 6.6], color="#b5651d", lw=3); ax.add_patch(Rectangle((8.4, 3.6), 0.6, 4.6, fc="white", ec=INK))
    for k in range(9): ax.plot([8.4, 8.75], [3.9 + k * 0.5, 3.9 + k * 0.5], color=INK, lw=1)
    ax.text(3.1, 3.0, "air trapped\nin the jar", ha="center", fontsize=10.5); ax.text(3.1, 6.6, "balloon", ha="center", fontsize=10.5, color=RED)
    ax.text(6.0, 7.2, "straw pointer", fontsize=10.5, color="#8a4a12"); ax.text(8.7, 3.2, "scale", ha="center", fontsize=10.5)
    ax.text(5, 0.05, "Pressure falls → pointer moves down", ha="center", fontsize=10.5, weight="bold")
    save(f, "barometer")

def tornado():
    f, ax = fig(6, 5, (0, 12), (0, 10))
    cloud(ax, 6, 8.4, 2.0, fc="#90a4ae"); ax.add_patch(Polygon([[4.6, 7.2], [7.4, 7.2], [6.4, 1.0], [5.9, 1.0]], fc="#b0bec5", ec=INK, lw=1))
    for y in (6.2, 4.8, 3.4, 2.2): w = 0.5 + (y - 1) * 0.28; ax.add_patch(Arc((6.15, y), 2 * w, 0.5, theta1=180, theta2=360, color=INK, lw=1.5))
    ax.add_patch(Rectangle((0, 0), 12, 1.0, fc="#a5c46b"))
    arrow(ax, (1.0, 1.6), (4.2, 4.8), c=RED); ax.text(0.4, 2.4, "warm, moist\nair rises", fontsize=10.5, color=RED)
    arrow(ax, (10.8, 7.6), (8.6, 7.0), c=BLUE); arrow(ax, (10.8, 5.6), (9.2, 5.8), c=BLUE); ax.text(9.6, 4.6, "winds change\nwith height", fontsize=10.5, color=BLUE)
    ax.text(6.2, 0.35, "rotating funnel", ha="center", fontsize=11, weight="bold")
    save(f, "tornado")

def runoff():
    f, ax = fig(7, 3.8, (0, 14), (0, 7.6))
    ax.add_patch(Polygon([[0, 0], [0, 4.6], [7, 2.0], [14, 1.4], [14, 0]], fc="#c8a97e"))
    ax.add_patch(Polygon([[0, 4.6], [3.5, 3.3], [3.5, 3.0], [0, 4.3]], fc="#7cb342"))
    ax.add_patch(Polygon([[7, 2.0], [14, 1.4], [14, 1.2], [7, 1.8]], fc="#9e9e9e")); ax.text(10.5, 0.6, "concrete: water runs off", ha="center", fontsize=10.5)
    ax.text(1.8, 0.6, "grass and soil: water soaks in", ha="center", fontsize=10.5)
    cloud(ax, 3.2, 6.6, 0.8); cloud(ax, 10.4, 6.4, 0.8)
    for x in np.arange(1.8, 5, 0.6): ax.plot([x, x - 0.15], [5.6, 4.9], color=BLUE, lw=1.4)
    for x in np.arange(9.0, 12, 0.6): ax.plot([x, x - 0.15], [5.4, 4.7], color=BLUE, lw=1.4)
    for x in (1.2, 2.2, 3.0): arrow(ax, (x, 4.0), (x, 2.8), c=BLUE, lw=1.6, ms=12)
    arrow(ax, (8.6, 2.2), (13.2, 1.75), c=BLUE, lw=2.4); ax.add_patch(Rectangle((13.2, 1.2), 0.8, 0.4, fc=BLUE)); ax.text(12.4, 2.6, "to drains\nand rivers", fontsize=10, color=BLUE)
    save(f, "runoff")

def lightning():
    f, ax = fig(5, 4.8, (0, 10), (0, 9.6))
    cloud(ax, 5, 7.6, 2.0, fc="#90a4ae")
    for x in (3.4, 5.0, 6.6): ax.text(x, 8.6, "+", ha="center", fontsize=16, weight="bold", color=RED)
    for x in (3.0, 4.2, 5.8, 7.0): ax.text(x, 6.4, "−", ha="center", fontsize=16, weight="bold", color=BLUE)
    ax.add_patch(Polygon([[5.2, 6.0], [4.4, 3.8], [5.2, 3.9], [4.2, 1.0], [6.0, 4.4], [5.2, 4.3], [6.0, 6.0]], fc=Y, ec=INK, lw=1))
    ax.add_patch(Rectangle((0, 0), 10, 1.0, fc="#a5c46b"))
    for x in (2.0, 3.6, 6.6, 8.2): ax.text(x, 0.3, "+", ha="center", fontsize=14, weight="bold", color=RED)
    ax.text(8.4, 3.2, "thunder:\nair expands\nviolently", ha="center", fontsize=10)
    save(f, "lightning")

def fault():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    ax.add_patch(Polygon([[0.5, 1.0], [7.0, 1.0], [6.0, 5.6], [0.5, 5.6]], fc="#d7b98e", ec=INK, lw=1.5)); ax.add_patch(Polygon([[7.0, 1.0], [13.5, 1.0], [13.5, 6.2], [6.0, 6.2]], fc="#c9a46e", ec=INK, lw=1.5))
    ax.plot([7.0, 6.0], [1.0, 6.2], color=RED, lw=3); ax.text(5.6, 6.6, "fault", fontsize=12, color=RED, weight="bold")
    arrow(ax, (3.0, 3.2), (4.8, 3.2), c=INK, lw=3); arrow(ax, (11.0, 3.6), (9.2, 3.6), c=INK, lw=3)
    ax.add_patch(Circle((6.5, 3.4), 0.25, fc=RED)); ax.text(6.5, 2.6, "focus", ha="center", fontsize=10, color=RED)
    for r in (0.8, 1.4, 2.0): ax.add_patch(Arc((6.5, 3.4), 2 * r, 2 * r, theta1=20, theta2=160, color=BLUE, lw=1.5, ls="--"))
    ax.text(7, 0.3, "rocks stick, then suddenly slip: seismic waves spread out", ha="center", fontsize=10.5)
    save(f, "fault")

def volcano():
    f, ax = fig(6, 5, (0, 12), (0, 10))
    ax.add_patch(Polygon([[0.5, 1.0], [5.2, 6.4], [6.8, 6.4], [11.5, 1.0]], fc="#8d6e63", ec=INK)); ax.add_patch(Rectangle((0, 0), 12, 1.0, fc="#6d4c41"))
    ax.add_patch(Ellipse((6, 0.9), 4.0, 1.4, fc=O, ec=INK)); ax.add_patch(Rectangle((5.75, 1.2), 0.5, 5.2, fc=O)); ax.text(6, 0.3, "magma chamber", ha="center", fontsize=10, color="white")
    for k in range(9): cloud(ax, 6 + random.uniform(-1.4, 1.4), 7.4 + k * 0.25, 0.4 + k * 0.05, fc="#9e9e9e")
    ax.text(9.6, 8.8, "ash cloud", fontsize=11); ax.text(7.2, 4.0, "vent", fontsize=10.5); ax.plot([6.3, 7.1], [4.0, 4.1], color=INK, lw=1)
    save(f, "volcano")

def wave_parts():
    f, ax = fig(7, 3.4, (0, 14), (0, 6.8))
    xs = np.linspace(0.5, 13.5, 400); ax.plot(xs, 3.4 + 1.6 * np.sin((xs - 0.5) / 6.0 * 2 * math.pi), color=BLUE, lw=3); ax.plot([0.5, 13.5], [3.4, 3.4], color=MUTED, ls="--", lw=1)
    ax.text(2.0, 5.4, "crest", ha="center", fontsize=11.5, weight="bold"); ax.text(5.0, 1.2, "trough", ha="center", fontsize=11.5, weight="bold")
    ax.annotate("", xy=(8.0, 5.9), xytext=(2.0, 5.9), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.6)); ax.text(5.0, 6.15, "wavelength", ha="center", fontsize=11, color=RED)
    ax.annotate("", xy=(8.0, 5.0), xytext=(8.0, 3.4), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.6)); ax.text(8.3, 4.2, "amplitude", fontsize=11, color=GREEN)
    ax.text(12.0, 2.6, "rest position", fontsize=9.5, color=MUTED, ha="center")
    save(f, "wave_parts")

def tsunami():
    f, ax = fig(8, 3.2, (0, 24), (0, 9.6))
    ax.add_patch(Polygon([[0, 0], [14, 0], [21, 4.4], [24, 5.4], [24, 0]], fc="#c8a97e")); ax.add_patch(Polygon([[0, 0], [0, 6.0], [21.4, 6.0], [21, 4.4], [14, 0]], fc=SEA))
    xs = np.linspace(0, 8, 200); ax.plot(xs, 6.0 + 0.35 * np.exp(-((xs - 4) / 1.6) ** 2), color=BLUE, lw=2.5)
    xs2 = np.linspace(16.5, 21.0, 200); ax.plot(xs2, 6.0 + 2.6 * np.exp(-((xs2 - 19.4) / 0.8) ** 2), color=BLUE, lw=2.5)
    ax.text(4, 7.6, "deep ocean: fast, low", ha="center", fontsize=11); ax.text(18.4, 9.0, "shallow: slows, grows tall", ha="center", fontsize=11)
    arrow(ax, (8.5, 7.0), (14.5, 7.0), c=MUTED); ax.text(6, 2.0, "deep water", fontsize=10.5, color=BLUE)
    save(f, "tsunami")

def instruments():
    f, ax = fig(8, 3.2, (0, 24), (0, 9.6))
    ax.add_patch(Rectangle((1.5, 1.4), 3.0, 5.2, fc="#e8f4fb", ec=INK, lw=1.5)); ax.add_patch(Polygon([[1.0, 6.6], [5.0, 6.6], [3.3, 5.2], [2.7, 5.2]], fc="#cfe8f6", ec=INK))
    ax.add_patch(Rectangle((1.5, 1.4), 3.0, 1.6, fc="#7fb3d5")); ax.text(3.0, 0.5, "rain gauge", ha="center", fontsize=12, weight="bold")
    ax.plot([12, 12], [1.4, 6.0], color=INK, lw=2.5); ax.add_patch(Polygon([[9.6, 6.0], [10.4, 6.6], [10.4, 6.2], [13.4, 6.2], [13.4, 5.8], [10.4, 5.8], [10.4, 5.4]], fc=RED, ec=INK)); ax.add_patch(Polygon([[13.2, 6.0], [14.6, 6.9], [14.6, 5.1]], fc=RED, ec=INK))
    ax.text(12, 0.5, "wind vane", ha="center", fontsize=12, weight="bold")
    ax.plot([20, 20], [1.4, 5.6], color=INK, lw=2.5); ax.plot([17.6, 22.4], [5.6, 5.6], color=INK, lw=2); ax.plot([20, 20], [5.6, 5.6], color=INK)
    for x, fl in [(17.6, False), (22.4, True)]: ax.add_patch(Wedge((x, 5.6), 0.7, 90 if not fl else 270, 270 if not fl else 450, fc="#ffd166", ec=INK))
    ax.add_patch(Ellipse((20, 6.6), 1.0, 0.7, fc="#ffd166", ec=INK)); ax.plot([20, 20], [5.6, 6.3], color=INK, lw=2)
    ax.text(20, 0.5, "anemometer", ha="center", fontsize=12, weight="bold")
    save(f, "instruments")

def towers():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    pts = [(1.5, 0.8), (5.5, 0.8), (4.5, 4.2), (2.5, 4.2), (3.5, 7.2)]
    for a, b in [(0, 1), (0, 2), (1, 3), (0, 3), (1, 2), (2, 3), (2, 4), (3, 4)]: ax.plot(*zip(pts[a], pts[b]), color="#d4a373", lw=3)
    for p in pts: ax.add_patch(Circle(p, 0.25, fc="white", ec=INK))
    ax.text(3.5, 0.0, "STRONG: wide base, triangles", ha="center", fontsize=11, weight="bold", color=GREEN)
    q = [(9.8, 0.8), (11.2, 0.8), (9.8, 3.9), (11.2, 3.9), (9.8, 7.0), (11.2, 7.0)]
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5)]: ax.plot(*zip(q[a], q[b]), color="#d4a373", lw=3)
    for p in q: ax.add_patch(Circle(p, 0.25, fc="white", ec=INK))
    ax.text(10.5, 0.0, "WEAK: narrow, square frames", ha="center", fontsize=11, weight="bold", color=RED)
    save(f, "towers")

IRL = [(-7.37, 55.38), (-6.95, 55.24), (-6.15, 55.22), (-5.75, 54.8), (-5.55, 54.4), (-6.1, 53.95), (-6.25, 53.6), (-6.1, 53.35), (-6.0, 52.98), (-6.2, 52.5), (-6.36, 52.17), (-7.1, 52.15), (-7.6, 52.0), (-8.3, 51.8),
       (-9.0, 51.55), (-9.8, 51.45), (-10.2, 51.75), (-10.4, 52.1), (-9.9, 52.56), (-9.5, 52.75), (-9.05, 53.27), (-9.6, 53.25), (-10.2, 53.4), (-9.9, 53.8), (-10.1, 53.95), (-10.0, 54.25), (-9.2, 54.3), (-8.5, 54.3), (-8.6, 54.65), (-8.3, 55.15), (-7.37, 55.38)]
def forecast_chart():
    c = math.cos(math.radians(54))
    f, ax = fig(6.4, 6.4, (-15.5, -4.0), (50.4, 57.2)); ax.set_aspect(1 / c); ax.add_patch(Rectangle((-15.5, 50.4), 11.5, 6.8, fc=SEA))
    ax.add_patch(Polygon(IRL, fc=LAND, ec=INK, lw=1.2, zorder=2))
    lx, ly = -13.2, 54.6
    for k, p in enumerate(range(964, 1000, 4)):
        r = 0.55 + k * 0.5; ax.add_patch(Ellipse((lx, ly), 2 * r / c, 2 * r, fc="none", ec=BLUE, lw=1.3, zorder=3))
        ax.text(lx + r / c * 0.71, ly - r * 0.71, str(p), fontsize=7.5, color=BLUE, zorder=4)
    ax.text(lx, ly, "L\n960", ha="center", va="center", fontsize=14, weight="bold", color=RED, zorder=4)
    ax.add_patch(Circle((-9.6, 53.6), 0.13, fc=RED, zorder=5)); ax.text(-9.3, 53.62, "Carraig Bay", fontsize=10, weight="bold", zorder=5)
    for (x, y) in [(-10.6, 51.6), (-8.6, 52.6), (-7.4, 55.6)]: arrow(ax, (x, y), (x + 0.9, y + 0.6), c=INK, lw=2, ms=13)
    ax.add_patch(FancyBboxPatch((-7.7, 50.6), 3.5, 1.9, boxstyle="round,pad=0,rounding_size=0.2", fc="white", ec=O, lw=2, zorder=5))
    ax.text(-5.95, 52.15, "SATURDAY", ha="center", fontsize=10.5, weight="bold", color=O, zorder=6); ax.text(-5.95, 51.3, "Orange wind warning\nGusts up to 100 km/h\nHeavy rain", ha="center", va="center", fontsize=8.5, zorder=6)
    ax.text(-15.3, 57.0, "Forecast chart (invented example)", fontsize=9, color=MUTED, va="top")
    save(f, "forecast_chart")

def floor_plan():
    f, ax = fig(8, 4.6, (0, 24), (0, 13.8))
    ax.add_patch(Rectangle((0.5, 0.5), 23, 12.4, fc="white", ec=INK, lw=3))
    rooms = [((0.5, 8.6, 5.5, 4.3), "Classroom 1"), ((6.0, 8.6, 5.5, 4.3), "Classroom 2"), ((11.5, 8.6, 5.0, 4.3), "Classroom 3"),
             ((0.5, 0.5, 5.5, 4.3), "Classroom 4"), ((6.0, 0.5, 5.5, 4.3), "Classroom 5"), ((11.5, 0.5, 5.0, 4.3), "Stairs to\nupstairs labs")]
    for (x, y, w, h), lab in rooms: ax.add_patch(Rectangle((x, y), w, h, fc="#f7f7f7", ec=INK, lw=1.5)); ax.text(x + w / 2, y + h / 2, lab, ha="center", va="center", fontsize=10.5)
    ax.add_patch(Rectangle((0.5, 4.8), 16.0, 3.8, fc="#fff3c4", ec=INK, lw=1.5)); ax.text(3.5, 6.7, "Corridor", ha="center", va="center", fontsize=11, weight="bold")
    ax.add_patch(Rectangle((7.0, 5.3), 3.6, 2.8, fc="#e0e0e0", ec=INK)); ax.text(8.8, 6.7, "Toilets", ha="center", va="center", fontsize=10)
    ax.add_patch(Rectangle((11.2, 5.3), 3.8, 2.8, fc="#e0e0e0", ec=INK)); ax.text(13.1, 6.7, "Store room\n(no windows)", ha="center", va="center", fontsize=9.5)
    ax.add_patch(Rectangle((16.5, 0.5), 7.0, 12.4, fc="#eef6ff", ec=INK, lw=1.5)); ax.text(20.0, 6.7, "Sports hall\n(high roof)", ha="center", va="center", fontsize=11)
    for (x0, y0, x1, y1) in [(1.2, 12.9, 4.8, 12.9), (6.8, 12.9, 10.6, 12.9), (12.2, 12.9, 15.8, 12.9), (1.2, 0.5, 4.8, 0.5), (6.8, 0.5, 10.6, 0.5), (17.2, 12.9, 22.8, 12.9), (17.2, 0.5, 22.8, 0.5), (23.5, 2.0, 23.5, 11.4)]:
        ax.plot([x0, x1], [y0, y1], color="#3a86ff", lw=5)
    ax.plot([0.5, 0.5], [5.4, 8.0], color="#8d6e63", lw=6); ax.text(0.9, 4.95, "main door", fontsize=8.5)
    ax.text(12, 13.45, "Ground floor plan  ·  blue = windows", ha="center", fontsize=10, color=MUTED)
    save(f, "floor_plan")

def town_map():
    f, ax = fig(8, 6.6, (0, 20), (0, 16.5))
    ax.add_patch(Rectangle((0, 0), 20, 16.5, fc=LAND))
    ax.add_patch(Polygon([[0, 0], [9, 0], [7.5, 2.2], [4.5, 3.0], [0, 3.4]], fc=SEA)); ax.text(2.5, 1.2, "Carraig Bay", fontsize=12, style="italic", color=BLUE)
    for k in range(4): ax.add_patch(Ellipse((16.2, 13.0), 2.5 + k * 1.9, 1.8 + k * 1.5, fc="none", ec="#a1887f", lw=1, ls="--"))
    ax.text(16.2, 13.0, "hills", ha="center", fontsize=10, color="#795548")
    ax.add_patch(Ellipse((14.0, 5.6), 3.8, 2.4, fc="none", ec="#a1887f", lw=1, ls="--")); ax.add_patch(Ellipse((14.0, 5.6), 2.2, 1.3, fc="none", ec="#a1887f", lw=1, ls="--"))
    rx = [17.5, 15.8, 13.8, 12.2, 10.6, 9.4, 8.2, 7.0, 6.2]; ry = [16.5, 14.4, 12.6, 11.4, 9.6, 7.6, 5.6, 3.8, 2.6]
    ax.add_patch(Polygon([(0, 3.4), (2.2, 5.6), (5.6, 7.4), (8.6, 9.6), (11.2, 10.0), (12.0, 8.8), (10.4, 6.6), (9.2, 4.0), (7.5, 2.2), (4.5, 3.0)], fc="#dbeffa", ec="#9cc9e3", lw=1))
    ax.plot(rx, ry, color=BLUE, lw=5); ax.text(11.9, 9.7, "River Carr", fontsize=11, color=BLUE, weight="bold")
    zones = [("A", "riverside houses", 7.0, 6.0), ("B", "caravan park", 4.0, 4.3), ("C", "town car park", 10.6, 7.6), ("D", "school (on a hill)", 14.0, 5.6), ("E", "hospital (high ground)", 4.0, 11.6), ("F", "wetland", 15.2, 11.2)]
    for z, lab, x, y in zones:
        ax.add_patch(Circle((x, y), 0.62, fc="white", ec=RED, lw=2)); ax.text(x, y, z, ha="center", va="center", fontsize=13, weight="bold", color=RED)
        if z == "A": ax.text(x - 0.85, y - 0.05, lab, fontsize=9.5, va="center", ha="right")
        else: ax.text(x + 0.85, y - 0.05, lab, fontsize=9.5, va="center")
    ax.add_patch(Rectangle((1.6, 7.8), 2.6, 1.6, fc="#a5d6a7", ec=INK)); ax.text(2.9, 8.6, "GAA pitch", ha="center", va="center", fontsize=8.5)
    ax.text(0.3, 16.1, "Carraig Bay (an invented town)  ·  dashed lines = hills  ·  pale blue = flood plain", fontsize=9, color=MUTED, va="top")
    save(f, "town_map")

def barometer_scale():
    f, ax = fig(4, 8, (0, 8), (0, 16))
    ax.add_patch(Rectangle((1.5, 1.0), 5, 14, fc="white", ec=INK, lw=1.5)); ax.plot([1.5, 6.5], [1.0, 1.0], color=MUTED, ls="--")
    for k in range(11):
        y = 2.9 + k * 0.97; ax.plot([1.5, 2.8 if k % 5 else 3.6], [y, y], color=INK, lw=1.5); ax.text(4.0, y, str(k), va="center", fontsize=12)
    ax.text(4.0, 14.6, "HIGHER pressure\n(settled)", ha="center", va="top", fontsize=11, weight="bold", color=BLUE)
    ax.text(4.0, 2.4, "LOWER pressure\n(stormy)", ha="center", va="top", fontsize=11, weight="bold", color=RED)
    ax.text(4.0, 0.4, "fold here to make a stand", ha="center", fontsize=9, color=MUTED)
    save(f, "barometer_scale")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    for i in range(0, 32): ax.add_patch(Polygon([[i * 0.5, 0], [i * 0.5 + 0.25, 0], [i * 0.5 + 0.55, 1], [i * 0.5 + 0.3, 1]], fc=[Y, BG][i % 2]))
    ax.add_patch(Rectangle((0, 0.2), 16, 0.6, fc=Y))
    x = 0.2
    while x < 16:
        for t in ("RED ALERT", "•", "EXTREME WEATHER", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=28, va="center", color=BG); x += 0.55 if t == "•" else (1.85 if t.startswith("R") else 3.3)
    save(f, "wx_banner", ART, True)
def patbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for k in range(6): ax.add_patch(Ellipse((3, 6), 1.5 + k * 1.6, 1.2 + k * 1.3, fc="none", ec=col, lw=1.6, alpha=a))
    for _ in range(40): x, y = random.uniform(0, 10), random.uniform(0, 10); ax.plot([x, x - 0.2], [y, y - 0.7], color=col, lw=1.4, alpha=a)
    save(f, name, ART, True)
def motif(n, draw): f, ax = fig(5, 5); draw(ax); save(f, "wx_L%02d" % n, ART, True)
def m1(ax):
    ax.add_patch(Polygon([[5, 9.2], [9.4, 1.2], [0.6, 1.2]], fc=Y, ec=BG, lw=0)); ax.add_patch(Polygon([[5, 7.8], [8.1, 2.1], [1.9, 2.1]], fc=BG))
    ax.add_patch(Rectangle((4.55, 3.9), 0.9, 2.8, fc=Y)); ax.add_patch(Circle((5, 2.9), 0.5, fc=Y))
def m2(ax):
    for k in range(4): ax.add_patch(Ellipse((5, 5), 1.6 + k * 2.2, 1.2 + k * 1.8, fc="none", ec=[R, O, Y, T][k], lw=4))
    ax.text(5, 5, "L", ha="center", va="center", fontsize=40, fontfamily="Anton", color=W)
def m3(ax):
    cloud(ax, 5, 8.6, 1.4, fc=W); ax.add_patch(Polygon([[3.4, 7.6], [6.6, 7.6], [5.4, 0.8], [4.8, 0.8]], fc=T))
    for y in (6.2, 4.6, 3.0): ax.add_patch(Arc((5.1, y), 0.8 + (y - 1) * 0.42, 0.5, theta1=180, theta2=360, color=BG, lw=3))
def m4(ax):
    for k in range(3):
        xs = np.linspace(0.5, 9.5, 100); ax.plot(xs, 2.4 + k * 1.6 + 0.5 * np.sin(xs * 1.6 + k), color=[T, W, T][k], lw=5)
    ax.add_patch(Polygon([[3.0, 7.2], [5.0, 9.4], [7.0, 7.2]], fc=Y)); ax.add_patch(Rectangle((3.6, 6.0), 2.8, 1.2, fc=Y))
def m5(ax): cloud(ax, 5, 7.8, 1.6, fc=W); ax.add_patch(Polygon([[5.4, 6.6], [3.8, 3.6], [5.2, 3.8], [3.8, 0.4], [7.0, 4.6], [5.6, 4.4], [6.8, 6.6]], fc=Y))
def m6(ax):
    ax.plot([0.5, 3, 3.8, 4.6, 5.4, 6.2, 7.0, 9.5], [5, 5, 8.4, 1.6, 8.0, 2.4, 5, 5], color=Y, lw=5)
    ax.plot([0.5, 9.5], [1.0, 1.0], color=W, lw=4)
def m7(ax):
    ax.add_patch(Polygon([[0.5, 0.8], [4.2, 6.0], [5.8, 6.0], [9.5, 0.8]], fc=W)); ax.add_patch(Polygon([[4.2, 6.0], [5.8, 6.0], [5.5, 4.6], [4.5, 4.6]], fc=O))
    for k in range(5): cloud(ax, 5 + (k - 2) * 0.6, 7.0 + k * 0.5, 0.45, fc=["#9e9e9e", "#bdbdbd"][k % 2])
    ax.add_patch(Polygon([[4.6, 4.6], [5.4, 4.6], [5.8, 1.6], [4.2, 1.6]], fc=R))
def m8(ax):
    xs = np.linspace(0.3, 9.7, 200); ax.fill_between(xs, 0.5, 2.6 + 4.6 * np.exp(-((xs - 6.2) / 1.6) ** 2), color=T)
    ax.add_patch(Arc((5.0, 7.0), 3.2, 2.4, theta1=0, theta2=200, color=W, lw=5))
def m9(ax):
    ax.plot([5, 5], [0.8, 6.0], color=W, lw=4); ax.plot([2.6, 7.4], [6.0, 6.0], color=W, lw=4)
    for x, s in [(2.6, 1), (7.4, -1)]: ax.add_patch(Wedge((x, 6.0), 1.0, 90 if s > 0 else 270, 270 if s > 0 else 450, fc=Y))
    ax.add_patch(Ellipse((5, 7.4), 1.6, 1.0, fc=Y)); ax.plot([5, 5], [6.0, 6.9], color=W, lw=4)
def m10(ax):
    ax.add_patch(FancyBboxPatch((2.0, 1.0), 6.0, 7.6, boxstyle="round,pad=0,rounding_size=0.6", fc="none", ec=W, lw=5)); ax.add_patch(Rectangle((3.6, 8.0), 2.8, 1.2, fc=W))
    for i in range(3): ax.add_patch(Rectangle((3.0, 5.8 - i * 1.7), 0.9, 0.9, fc=[Y, O, R][i])); ax.plot([4.4, 7.2], [6.25 - i * 1.7, 6.25 - i * 1.7], color=W, lw=4)

if __name__ == "__main__":
    random.seed(2)
    warnings(); isobars(); barometer(); tornado(); runoff(); lightning(); fault(); volcano(); wave_parts(); tsunami(); instruments(); towers(); forecast_chart(); floor_plan(); town_map(); barometer_scale()
    banner(); patbg("wx_bg", Y, 0.08, 3); patbg("wx_bg2", T, 0.1, 4)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
