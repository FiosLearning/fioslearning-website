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
INK = "#1d2a20"; MUTED = "#5c6a5f"; RED = "#e63946"; BLUE = "#457b9d"; GREEN = "#2a9d8f"
Y = "#FCA311"; R = "#EF233C"; T = "#3DDC97"; W = "#F5F5F5"; BG = "#14213D"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)
def arrow(ax, a, b, c=INK, lw=2.2, ms=16): ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=lw, color=c, mutation_scale=ms))
def egg(ax, x, y, s, fc="#fff3dc", ec=INK): ax.add_patch(Ellipse((x, y), 1.0 * s, 1.35 * s, fc=fc, ec=ec, lw=1.5))

def impact():
    f, ax = fig(8, 4.0, (0, 22), (-1.0, 10))
    ax.add_patch(Rectangle((0.5, 0.5), 9, 0.8, fc="#9e9e9e")); egg(ax, 5, 2.4, 1.6); ax.plot([4.4, 5.0, 4.6, 5.4], [1.6, 2.2, 2.6, 3.0], color=RED, lw=2)
    arrow(ax, (5, 8.6), (5, 4.0)); ax.text(5, 9.0, "hard floor: sudden stop", ha="center", fontsize=12, weight="bold")
    ax.text(5, 0.0, "BIG force: egg breaks", ha="center", fontsize=11.5, color=RED, weight="bold")
    ax.add_patch(Rectangle((12.5, 0.5), 9, 0.8, fc="#9e9e9e")); ax.add_patch(FancyBboxPatch((14.0, 1.3), 6.0, 1.6, boxstyle="round,pad=0,rounding_size=0.5", fc="#b3e5fc", ec=INK)); egg(ax, 17, 3.9, 1.6)
    arrow(ax, (17, 8.6), (17, 5.2)); ax.text(17, 9.0, "cushion: slower stop", ha="center", fontsize=12, weight="bold")
    ax.text(17, 0.0, "smaller force: egg survives", ha="center", fontsize=11.5, color=GREEN, weight="bold")
    save(f, "impact")

def design_cycle():
    f, ax = fig(5.4, 5.4, (-6, 6), (-6, 6))
    steps = ["ASK", "IMAGINE", "PLAN", "CREATE", "TEST", "IMPROVE"]; cols = [Y, "#ffd166", T, "#8ecae6", "#b39ddb", R]
    for i, (s, c) in enumerate(zip(steps, cols)):
        a = math.pi / 2 - i * 2 * math.pi / 6; x, y = 3.9 * math.cos(a), 3.9 * math.sin(a)
        ax.add_patch(Circle((x, y), 1.45, fc=c, ec=INK, lw=1.2)); ax.text(x, y, s, ha="center", va="center", fontsize=11, weight="bold")
        a2 = a - 2 * math.pi / 6; ax.annotate("", xy=(3.9 * math.cos(a2 + 0.42), 3.9 * math.sin(a2 + 0.42)), xytext=(3.9 * math.cos(a - 0.42), 3.9 * math.sin(a - 0.42)), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8, connectionstyle="arc3,rad=-0.25"))
    ax.text(0, 0, "design\ncycle", ha="center", va="center", fontsize=13, weight="bold", color=MUTED)
    save(f, "design_cycle")

def paper_shapes():
    f, ax = fig(8, 2.8, (0, 24), (0, 8.4))
    ax.plot([1, 6], [4, 4], color=INK, lw=3); ax.text(3.5, 1.4, "flat: flops", ha="center", fontsize=12)
    xs = np.linspace(8, 13, 11); ax.plot(xs, [4 + (0.9 if i % 2 else -0.9) for i in range(11)], color=INK, lw=3); ax.text(10.5, 1.4, "concertina", ha="center", fontsize=12)
    ax.add_patch(Circle((17.0, 4), 1.4, fc="none", ec=INK, lw=3)); ax.text(17.0, 1.4, "tube", ha="center", fontsize=12)
    ax.add_patch(Rectangle((20.5, 2.8), 2.6, 2.4, fc="none", ec=INK, lw=3)); ax.text(21.8, 1.4, "box beam", ha="center", fontsize=12)
    ax.text(12, 7.4, "Same paper, different shapes: much stiffer when folded or rolled", ha="center", fontsize=11, color=MUTED)
    save(f, "paper_shapes")

def beam_forces():
    f, ax = fig(7, 3.2, (0, 21), (0, 9.6))
    ax.add_patch(Rectangle((0.5, 1.0), 3, 3.4, fc="#bdbdbd", ec=INK)); ax.add_patch(Rectangle((17.5, 1.0), 3, 3.4, fc="#bdbdbd", ec=INK))
    xs = np.linspace(2.5, 18.5, 100); top = 5.6 - 0.9 * np.sin((xs - 2.5) / 16 * math.pi); ax.fill_between(xs, top - 1.0, top, color="#ffe8a3", ec=INK)
    ax.add_patch(Rectangle((9.6, top[50] + 0.0), 1.8, 1.6, fc="#e0e0e0", ec=INK)); arrow(ax, (10.5, 9.0), (10.5, top[50] + 1.8), c=INK, lw=2.5); ax.text(11.0, 8.6, "load", fontsize=11)
    arrow(ax, (6.2, top[24] + 0.35), (8.2, top[37] + 0.25), c=RED, lw=2); arrow(ax, (14.8, top[76] + 0.35), (12.8, top[63] + 0.25), c=RED, lw=2); ax.text(4.0, 7.2, "top: squashed (compression)", fontsize=11, color=RED)
    arrow(ax, (9.0, top[40] - 1.3), (6.6, top[26] - 1.3), c=BLUE, lw=2); arrow(ax, (12.0, top[60] - 1.3), (14.4, top[74] - 1.3), c=BLUE, lw=2); ax.text(6.0, 1.2, "bottom: stretched (tension)", fontsize=11, color=BLUE)
    save(f, "beam_forces")

def balloon_car():
    f, ax = fig(7, 3.4, (0, 21), (0, 10.2))
    ax.add_patch(Rectangle((4, 3.0), 10, 0.8, fc="#d7b98e", ec=INK));
    for x in (5.4, 12.6): ax.add_patch(Circle((x, 2.6), 1.2, fc="#90caf9", ec=INK, lw=1.5)); ax.add_patch(Circle((x, 2.6), 0.2, fc=INK))
    ax.add_patch(Ellipse((9.5, 6.0), 6.0, 4.0, fc=R, ec=INK)); ax.plot([6.5, 3.2], [5.0, 4.4], color=INK, lw=4)
    for k in range(3): ax.annotate("", xy=(0.6, 4.4 + (k - 1) * 0.6), xytext=(2.8, 4.4 + (k - 1) * 0.3), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.8))
    ax.text(1.8, 6.2, "air pushed\nbackwards", ha="center", fontsize=11, color=BLUE)
    arrow(ax, (15.0, 5.4), (19.6, 5.4), c=GREEN, lw=3); ax.text(17.3, 6.3, "car pushed\nforwards", ha="center", fontsize=11, color=GREEN)
    ax.add_patch(Rectangle((0, 0), 21, 1.4, fc="#e0e0e0")); ax.text(10.5, 0.5, "friction at the axles and floor slows it down", ha="center", fontsize=10.5)
    save(f, "balloon_car")

def stability():
    f, ax = fig(7, 3.6, (0, 21), (0, 10.8))
    ax.add_patch(Polygon([[1.0, 1.0], [7.0, 1.0], [4.0, 9.0]], fc="#c5e1a5", ec=INK, lw=1.5)); ax.add_patch(Circle((4.0, 3.6), 0.3, fc=RED)); ax.text(4.0, 0.2, "wide base, low centre of mass: stable", ha="center", fontsize=10.5, color=GREEN)
    ax.add_patch(Polygon([[12.0, 1.0], [13.2, 1.0], [15.8, 9.2], [14.6, 9.4]], fc="#ffccbc", ec=INK, lw=1.5)); ax.add_patch(Circle((14.0, 5.6), 0.3, fc=RED))
    ax.plot([14.0, 14.0], [5.6, 1.0], color=RED, ls="--", lw=1.5); ax.text(15.8, 0.2, "centre of mass outside the base: topples", ha="center", fontsize=10.5, color=RED)
    ax.text(6.0, 4.2, "centre\nof mass", fontsize=9.5, color=RED)
    save(f, "stability")

def upthrust():
    f, ax = fig(7, 3.4, (0, 21), (0, 10.2))
    ax.add_patch(Rectangle((0.5, 0.5), 20, 5.4, fc="#cfe8f6"))
    ax.add_patch(Polygon([[3.0, 5.9], [11.0, 5.9], [10.2, 4.4], [3.8, 4.4]], fc="#cfd8dc", ec=INK, lw=1.5)); ax.text(7.0, 6.4, "foil boat with coins", ha="center", fontsize=11)
    for x in (4.6, 5.8, 7.0, 8.2, 9.4): ax.add_patch(Ellipse((x, 4.8), 0.9, 0.3, fc="#d4a017", ec=INK))
    arrow(ax, (7.0, 9.4), (7.0, 6.8), c=RED, lw=3); ax.text(7.6, 8.6, "weight", fontsize=11, color=RED)
    arrow(ax, (7.0, 1.2), (7.0, 4.2), c=BLUE, lw=3); ax.text(7.6, 2.0, "upthrust", fontsize=11, color=BLUE)
    ax.add_patch(Circle((16.0, 1.4), 0.8, fc="#cfd8dc", ec=INK)); ax.text(16.0, 2.7, "foil ball: sinks", ha="center", fontsize=11)
    ax.text(16.0, 8.0, "Floats when\nupthrust = weight", ha="center", fontsize=12, weight="bold")
    save(f, "upthrust")

def falling_forces():
    f, ax = fig(4.6, 4.6, (0, 10), (0, 10))
    ax.add_patch(Polygon([[3.0, 6.6], [5.0, 5.4], [7.0, 6.6], [5.2, 5.6], [5.2, 2.6], [4.8, 2.6], [4.8, 5.6]], fc="#ffd166", ec=INK))
    arrow(ax, (5.0, 2.4), (5.0, 0.4), c=RED, lw=3); ax.text(5.6, 1.2, "weight", fontsize=12, color=RED)
    arrow(ax, (5.0, 6.8), (5.0, 9.2), c=BLUE, lw=3); ax.text(5.6, 8.4, "air resistance", fontsize=12, color=BLUE)
    save(f, "falling_forces")

def helicopter():
    f, ax = fig(4, 5, (0, 8), (0, 10))
    ax.add_patch(Polygon([[4, 5], [1.0, 8.8], [1.6, 9.3], [4, 6.2]], fc="#ffd166", ec=INK)); ax.add_patch(Polygon([[4, 5], [7.0, 8.8], [6.4, 9.3], [4, 6.2]], fc="#ffe9a8", ec=INK))
    ax.add_patch(Rectangle((3.4, 1.4), 1.2, 3.8, fc="#ffd166", ec=INK)); ax.add_patch(Rectangle((3.6, 0.6), 0.8, 1.0, fc="none", ec="#757575", lw=3))
    ax.add_patch(Arc((4, 9.6), 5.0, 1.0, theta1=200, theta2=340, color=MUTED, lw=1.5)); ax.text(0.4, 0.4, "paper clip", fontsize=9.5)
    save(f, "helicopter")
def helicopter_template():
    f, ax = fig(7.6, 9, (0, 19), (0, 22.5))
    for ox in (0.8, 10.4):
        ax.add_patch(Rectangle((ox, 0.8), 7.6, 20.6, fc="none", ec=INK, lw=1.5))
        ax.plot([ox + 3.8, ox + 3.8], [11.4, 21.4], color=INK, lw=1.5); ax.text(ox + 1.9, 16.5, "A", ha="center", fontsize=18, weight="bold"); ax.text(ox + 5.7, 16.5, "B", ha="center", fontsize=18, weight="bold")
        ax.plot([ox, ox + 7.6], [11.4, 11.4], color=INK, ls="--", lw=1.5); ax.text(ox + 3.8, 11.8, "fold A forward, B back", ha="center", fontsize=8.5)
        ax.plot([ox + 2.0, ox + 2.0], [0.8, 11.4], color=INK, ls="--", lw=1.2); ax.plot([ox + 5.6, ox + 5.6], [0.8, 11.4], color=INK, ls="--", lw=1.2)
        ax.plot([ox, ox + 2.0], [8.2, 8.2], color=INK, lw=1.5); ax.plot([ox + 5.6, ox + 7.6], [8.2, 8.2], color=INK, lw=1.5)
        ax.text(ox + 3.8, 5.0, "fold both\nsides in", ha="center", fontsize=9); ax.text(ox + 3.8, 1.6, "paper clip here", ha="center", fontsize=8.5)
    ax.text(9.5, 22.2, "Solid lines: cut  ·  dashed lines: fold", ha="center", fontsize=10, color=MUTED)
    save(f, "helicopter_template")

def catapult():
    f, ax = fig(7, 3.4, (0, 21), (0, 10.2))
    ax.add_patch(Rectangle((2.0, 1.0), 10.0, 0.6, fc="#d7b98e", ec=INK)); ax.add_patch(Rectangle((6.0, 1.6), 1.2, 1.8, fc="#bcaaa4", ec=INK)); ax.text(6.6, 2.4, "pivot", ha="center", fontsize=8.5)
    ax.plot([2.0, 13.0], [1.3, 4.2], color="#8d6e63", lw=6); ax.add_patch(Ellipse((13.4, 4.5), 1.6, 0.8, fc="#e0e0e0", ec=INK)); ax.add_patch(Circle((13.4, 5.1), 0.5, fc=R))
    ax.annotate("", xy=(19.6, 6.0), xytext=(14.0, 5.6), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2, connectionstyle="arc3,rad=-0.4"))
    ax.text(3.0, 6.6, "bent arm stores\nelastic energy", fontsize=11, color=BLUE); ax.text(15.0, 9.0, "kinetic energy", fontsize=11, color=GREEN)
    save(f, "catapult")
def target_mat():
    f, ax = fig(7, 7, (-7, 7), (-7, 7))
    for r, c, s in [(6.5, "#e3f2fd", 1), (5.0, "#bbdefb", 2), (3.5, "#90caf9", 3), (2.0, "#ffcc80", 5), (0.8, "#ef5350", 10)]:
        ax.add_patch(Circle((0, 0), r, fc=c, ec=INK, lw=1.5)); ax.text(0, r - 0.65 if r > 1 else 0, str(s), ha="center", va="center", fontsize=16 if r > 1 else 14, weight="bold")
    save(f, "target_mat")
def clarity_chart():
    f, ax = fig(7, 5.6, (0, 14), (0, 11.2))
    y = 10.4
    for i, s in enumerate([34, 26, 20, 15, 11, 8, 6, 4.5]):
        ax.text(1.2, y, "%d" % (i + 1), fontsize=12, weight="bold", va="center", color=MUTED); ax.text(2.4, y, "CLEAN WATER", fontsize=s, va="center", fontfamily="DejaVu Sans", weight="bold"); y -= s / 72 * 2.0 + 0.45
    ax.text(7, 0.3, "Score = the number of the smallest line you can read through the water", ha="center", fontsize=10, color=MUTED)
    save(f, "clarity_chart")

def water_filter():
    f, ax = fig(5.4, 5.9, (0, 11.6), (0, 12.7))
    ax.add_patch(Polygon([[1.6, 11.4], [7.6, 11.4], [7.6, 6.4], [5.4, 4.6], [3.8, 4.6], [1.6, 6.4]], fc="none", ec=INK, lw=2))
    layers = [("gravel", "#9e9e9e", 9.6, 11.0), ("coarse sand", "#d7b98e", 8.2, 9.6), ("fine sand", "#f0d9a8", 6.8, 8.2), ("cotton wool", "#ffffff", 5.2, 6.8)]
    for lab, c, a, b in layers:
        w1 = 1.6 if a >= 6.4 else 1.6 + (6.4 - a) * 2.2 / 1.8; ax.add_patch(Rectangle((max(1.65, 1.65), a), 5.9, b - a, fc=c, ec=INK, lw=0.6) if a >= 6.4 else Polygon([[1.65, 6.4], [7.55, 6.4], [5.6, 5.0], [3.6, 5.0]], fc=c, ec=INK, lw=0.6))
        ax.text(7.9, (a + b) / 2, lab, fontsize=10, va="center")
    ax.add_patch(Rectangle((3.0, 0.4), 3.2, 4.0, fc="#e3f2fd", ec=INK, lw=1.5)); ax.add_patch(Rectangle((3.0, 0.4), 3.2, 1.6, fc="#bbdefb"))
    arrow(ax, (4.6, 12.0), (4.6, 11.2), c="#795548", lw=2); ax.text(1.2, 11.8, "muddy water in", fontsize=9.5, color="#795548")
    save(f, "water_filter")

def marble_energy():
    f, ax = fig(7, 3.6, (0, 21), (0, 10.8))
    xs = np.linspace(1, 20, 200); ys = 1.2 + 7.6 * np.exp(-(xs - 1) / 5.0); ax.plot(xs, ys, color="#8d6e63", lw=5)
    ax.add_patch(Circle((2.0, 7.8), 0.45, fc=BLUE)); ax.add_patch(Circle((13.0, 1.95), 0.45, fc=BLUE))
    ax.text(3.0, 9.4, "high: lots of gravitational\npotential energy", fontsize=11); ax.text(13.6, 3.6, "low and fast:\nkinetic energy", fontsize=11)
    ax.text(10.5, 0.3, "some energy lost to friction as heat and sound", ha="center", fontsize=10.5, color=MUTED)
    save(f, "marble_energy")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=Y));
    for i in range(0, 64, 2): ax.add_patch(Rectangle((i * 0.25, 0.0), 0.25, 0.12, fc=BG)); ax.add_patch(Rectangle((i * 0.25 + 0.25, 0.88), 0.25, 0.12, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("CHALLENGE LEAGUE", "•", "DESIGN · BUILD · TEST", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=28, va="center", color=BG); x += 0.55 if t == "•" else (3.4 if t.startswith("C") else 3.9)
    save(f, "ch_banner", ART, True)
def patbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for _ in range(14):
        x, y, s = random.uniform(0.5, 9.5), random.uniform(0.5, 9.5), random.uniform(0.3, 0.7)
        k = random.choice([0, 1, 2])
        if k == 0: ax.add_patch(Polygon([[x, y], [x + s, y], [x + s / 2, y + s * 0.9]], fc="none", ec=col, lw=1.5, alpha=a))
        elif k == 1: ax.add_patch(Circle((x, y), s / 2, fc="none", ec=col, lw=1.5, alpha=a))
        else: ax.add_patch(Rectangle((x, y), s, s, fc="none", ec=col, lw=1.5, alpha=a))
    save(f, name, ART, True)
def motif(n, draw): f, ax = fig(5, 5); draw(ax); save(f, "ch_L%02d" % n, ART, True)
def m1(ax):
    egg(ax, 5, 6.4, 3.2, fc=W, ec="none"); ax.add_patch(Polygon([[2.0, 4.6], [8.0, 4.6], [7.0, 3.2], [3.0, 3.2]], fc=Y))
    for x in (3.4, 5.0, 6.6): ax.plot([x, x], [3.2, 1.0], color=T, lw=5)
def m2(ax):
    ax.add_patch(Rectangle((0.4, 1.0), 2.0, 4.0, fc=W)); ax.add_patch(Rectangle((7.6, 1.0), 2.0, 4.0, fc=W))
    xs = np.linspace(1.4, 8.6, 19); ax.plot(xs, [5.6 + (0.6 if i % 2 else 0) for i in range(19)], color=Y, lw=5)
    ax.add_patch(Polygon([[4.2, 6.4], [5.8, 6.4], [5.6, 8.6], [4.4, 8.6]], fc=R))
def m3(ax):
    ax.add_patch(Rectangle((2.6, 3.4), 6.2, 0.7, fc=W)); ax.add_patch(Circle((3.6, 2.8), 1.0, fc=T)); ax.add_patch(Circle((7.8, 2.8), 1.0, fc=T))
    ax.add_patch(Ellipse((5.6, 6.0), 4.0, 3.0, fc=R)); ax.plot([3.8, 1.2], [5.2, 4.4], color=W, lw=4)
    for k in range(3): ax.plot([0.2, 1.0], [4.0 + k * 0.5, 4.3 + k * 0.2], color=Y, lw=3)
def m4(ax):
    ax.add_patch(Polygon([[2.0, 0.8], [8.0, 0.8], [5.4, 8.0], [4.6, 8.0]], fc="none", ec=W, lw=5)); ax.plot([2.9, 7.1], [3.2, 3.2], color=W, lw=4); ax.plot([3.8, 6.2], [5.6, 5.6], color=W, lw=4)
    ax.plot([2.9, 6.2], [3.2, 5.6], color=Y, lw=3); ax.plot([7.1, 3.8], [3.2, 5.6], color=Y, lw=3); ax.add_patch(Circle((5.0, 8.8), 0.8, fc="#d4e157"))
def m5(ax):
    xs = np.linspace(0, 10, 100); ax.fill_between(xs, 0, 3.0 + 0.3 * np.sin(xs * 2), color=T, alpha=0.7)
    ax.add_patch(Polygon([[1.6, 4.6], [8.4, 4.6], [7.4, 2.8], [2.6, 2.8]], fc=W));
    for x in (3.2, 4.4, 5.6, 6.8): ax.add_patch(Ellipse((x, 4.9), 1.0, 0.45, fc=Y))
def m6(ax):
    ax.add_patch(Polygon([[5, 4.6], [1.0, 9.0], [1.8, 9.6], [5, 5.8]], fc=Y)); ax.add_patch(Polygon([[5, 4.6], [9.0, 9.0], [8.2, 9.6], [5, 5.8]], fc=W))
    ax.add_patch(Rectangle((4.4, 0.8), 1.2, 4.0, fc=Y)); ax.add_patch(Arc((5, 10.0), 7.0, 1.6, theta1=200, theta2=340, color=T, lw=4))
def m7(ax):
    for r, c in [(4.2, W), (3.0, T), (1.8, Y), (0.7, R)]: ax.add_patch(Circle((5, 5), r, fc=c))
    ax.annotate("", xy=(5.1, 5.1), xytext=(9.8, 9.8), arrowprops=dict(arrowstyle="-|>", color=BG, lw=4, mutation_scale=30))
def m8(ax):
    ax.add_patch(Polygon([[5, 9.6], [8.0, 5.2], [8.0, 5.0], [2.0, 5.0], [2.0, 5.2]], fc=T)); ax.add_patch(Ellipse((5, 5.0), 6.0, 6.4, fc=T))
    for i, c in enumerate(["#9e9e9e", "#d7b98e", W]): ax.add_patch(Rectangle((3.2, 5.6 - i * 1.0), 3.6, 0.8, fc=c))
def m9(ax):
    ax.plot([1, 8.6], [8.6, 6.6], color=W, lw=5); ax.plot([8.6, 1.6], [5.4, 3.6], color=W, lw=5); ax.plot([1.6, 8.8], [2.4, 0.8], color=W, lw=5)
    ax.add_patch(Circle((2.2, 9.2), 0.6, fc=Y)); ax.add_patch(Circle((6.0, 1.9), 0.6, fc=R))
def m10(ax):
    ax.add_patch(Polygon([[2.4, 9.0], [7.6, 9.0], [7.0, 5.6], [5.6, 4.4], [4.4, 4.4], [3.0, 5.6]], fc=Y)); ax.add_patch(Rectangle((4.4, 2.0), 1.2, 2.6, fc=Y)); ax.add_patch(Rectangle((3.0, 1.0), 4.0, 1.2, fc=W))
    ax.add_patch(Arc((2.4, 7.4), 2.4, 2.8, theta1=90, theta2=270, color=Y, lw=5)); ax.add_patch(Arc((7.6, 7.4), 2.4, 2.8, theta1=270, theta2=450, color=Y, lw=5))

if __name__ == "__main__":
    random.seed(5)
    impact(); design_cycle(); paper_shapes(); beam_forces(); balloon_car(); stability(); upthrust(); falling_forces(); helicopter(); helicopter_template(); catapult(); target_mat(); clarity_chart(); water_filter(); marble_energy()
    banner(); patbg("ch_bg", Y, 0.09, 3); patbg("ch_bg2", T, 0.1, 4)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
