import math, os, random, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, Polygon, FancyBboxPatch, Wedge, Arc, FancyArrowPatch
from matplotlib import font_manager as fm
FD = "/home/claude/tybuild/fonts/"
for f in ["SS3-Reg.ttf", "SS3-Bold.ttf", "SS3-Semi.ttf"]: fm.fontManager.addfont(FD + f)
fm.fontManager.addfont("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf")
plt.rcParams["font.family"] = "FiosSS Semi"
IMG = "/home/claude/tybuild/img/"; ART = "/home/claude/tybuild/art/"
INK = "#1d2a20"; GREEN = "#173a24"; MUTED = "#5c6a5f"
C = dict(fr="#e76f51", pa="#f4a261", te="#2a9d8f", oc="#457b9d", ce="#9b5de5", bs="#6d6875")
CY = "#2DE2E6"; PK = "#FF3EA5"; YL = "#FFE45E"; WH = "#F3F0FF"; BG = "#120E2B"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)

def brain_parts():
    f, ax = fig(8, 5.6, (0, 16), (0, 11.2))
    # cerebrum outline as union of regions (front on the left)
    th = np.linspace(0, math.pi, 200)
    cx, cy, rx, ry = 7.6, 5.2, 6.4, 4.6
    pts = lambda a0, a1: [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(a0, a1, 60)]
    fr = pts(math.pi * 0.55, math.pi * 1.02) + [(5.6, 4.6), (6.4, 6.8)]
    pa = pts(math.pi * 0.2, math.pi * 0.55) + [(6.4, 6.8), (9.6, 6.0)]
    oc = pts(-math.pi * 0.12, math.pi * 0.2) + [(9.6, 6.0), (11.4, 3.2)]
    te = [(1.3, 4.6), (5.6, 4.6), (6.4, 6.8), (9.6, 6.0), (11.4, 3.2), (9.5, 2.0), (6, 1.6), (3, 2.4)]
    for poly, col, lab, xy in [(fr, C["fr"], "Frontal\nlobe", (3.6, 7.3)), (pa, C["pa"], "Parietal\nlobe", (8.2, 8.6)), (oc, C["oc"], "Occipital\nlobe", (12.6, 5.6)), (te, C["te"], "Temporal\nlobe", (6.4, 3.4))]:
        ax.add_patch(Polygon(poly, closed=True, fc=col, ec="white", lw=3, alpha=0.95)); ax.text(*xy, lab, ha="center", va="center", fontsize=13, weight="bold", color="white")
    ax.add_patch(Ellipse((11.3, 1.9), 3.6, 2.2, fc=C["ce"], ec="white", lw=3)); ax.text(11.3, 1.9, "Cerebellum", ha="center", va="center", fontsize=11.5, weight="bold", color="white")
    ax.add_patch(Polygon([(8.6, 2.2), (9.8, 2.0), (9.6, -0.2), (8.8, -0.2)], fc=C["bs"], ec="white", lw=3)); ax.text(7.0, 0.5, "Brain stem →", ha="center", va="center", fontsize=11.5, weight="bold", color=C["bs"])
    ax.text(0.4, 10.6, "FRONT", fontsize=11, color=MUTED, weight="bold"); ax.text(14.2, 10.6, "BACK", fontsize=11, color=MUTED, weight="bold")
    save(f, "brain_parts")

def neuron():
    f, ax = fig(8, 3.4, (0, 16), (0, 6.8))
    ax.add_patch(Circle((2.5, 3.4), 1.1, fc="#f4a261", ec=INK, lw=1.5)); ax.add_patch(Circle((2.5, 3.4), 0.4, fc="#e76f51", ec="none"))
    for a in range(0, 360, 45):
        r = math.radians(a); x0, y0 = 2.5 + 1.1 * math.cos(r), 3.4 + 1.1 * math.sin(r)
        if 60 < a < 300 or a in (0, 315):
            if a == 0: continue
            ax.plot([x0, x0 + 1.1 * math.cos(r)], [y0, y0 + 1.1 * math.sin(r)], color=INK, lw=2)
    ax.plot([3.6, 11.0], [3.4, 3.4], color=INK, lw=4)
    for x in np.arange(4.2, 10.6, 1.3): ax.add_patch(FancyBboxPatch((x, 3.05), 1.0, 0.7, boxstyle="round,pad=0,rounding_size=0.3", fc="#ffe8a3", ec=INK, lw=1))
    for dy in (-0.8, 0, 0.8): ax.plot([11.0, 11.7], [3.4, 3.4 + dy], color=INK, lw=2); ax.add_patch(Circle((11.85, 3.4 + dy), 0.18, fc=INK))
    ax.add_patch(Rectangle((13.0, 2.2), 2.4, 2.4, fc="#bde0fe", ec=INK, lw=1.5)); ax.text(14.2, 3.4, "next\nneuron", ha="center", va="center", fontsize=10)
    for (x, y) in [(12.3, 3.1), (12.5, 3.7), (12.6, 3.3), (12.4, 2.7), (12.7, 3.95)]: ax.add_patch(Circle((x, y), 0.08, fc="#e63946"))
    ax.annotate("", xy=(10.6, 5.2), xytext=(4.0, 5.2), arrowprops=dict(arrowstyle="->", lw=2, color="#e63946")); ax.text(7.3, 5.5, "electrical signal", ha="center", fontsize=11, color="#e63946", weight="bold")
    for t, x, y in [("cell body", 2.5, 1.4), ("axon", 7.3, 2.3), ("synapse:\nchemicals cross the gap", 12.4, 0.9)]: ax.text(x, y, t, ha="center", fontsize=11)
    save(f, "neuron")

def lines_ill(ax, y0=0):
    for y, out in [(y0 + 2.6, True), (y0 + 0.8, False)]:
        ax.plot([2, 8], [y, y], color=INK, lw=3)
        for x, s in [(2, 1), (8, -1)]:
            d = (-0.6 if out else 0.6) * s
            ax.plot([x, x + d], [y, y + 0.6], color=INK, lw=3); ax.plot([x, x + d], [y, y - 0.6], color=INK, lw=3)
def circles_ill(ax, x0=0):
    ax.add_patch(Circle((x0 + 2.5, 1.7), 0.55, fc="#e76f51"))
    for k in range(6): a = k * math.pi / 3; ax.add_patch(Circle((x0 + 2.5 + 1.55 * math.cos(a), 1.7 + 1.55 * math.sin(a)), 0.85, fc="#9aa3ad"))
    ax.add_patch(Circle((x0 + 7.5, 1.7), 0.55, fc="#e76f51"))
    for k in range(10): a = k * math.pi / 5; ax.add_patch(Circle((x0 + 7.5 + 0.9 * math.cos(a), 1.7 + 0.9 * math.sin(a)), 0.2, fc="#9aa3ad"))
def illusions():
    f, ax = fig(8, 3.6, (0, 21), (-1.6, 4.4)); lines_ill(ax, 0.4); circles_ill(ax, 10.5); ax.text(5, -1.2, "Which line is longer?", ha="center", fontsize=13); ax.text(15.5, -1.2, "Which centre circle is bigger?", ha="center", fontsize=13); save(f, "illusions")
    f, ax = fig(8, 2.6, (0, 10), (-0.4, 3.4)); lines_ill(ax); ax.text(0.6, 2.6, "A", fontsize=16, weight="bold", va="center"); ax.text(0.6, 0.8, "B", fontsize=16, weight="bold", va="center"); save(f, "illusion_lines")
    f, ax = fig(8, 3.4, (0, 10), (-0.8, 4.2)); circles_ill(ax); ax.text(2.5, -0.6, "A", fontsize=16, weight="bold", ha="center"); ax.text(7.5, -0.6, "B", fontsize=16, weight="bold", ha="center"); save(f, "illusion_circles")

def kanizsa():
    f, ax = fig(5, 4.6, (0, 10), (0, 9.2))
    P3 = [(1.6, 1.4), (8.4, 1.4), (5, 7.3)]
    for (x, y) in P3:
        cxy = np.mean(P3, axis=0); ang = math.degrees(math.atan2(cxy[1] - y, cxy[0] - x))
        ax.add_patch(Wedge((x, y), 1.3, ang + 30, ang - 30, fc=INK))
    for (x, y), (x2, y2) in [((1.6, 6.2), (8.4, 6.2)), ((8.4, 6.2), (5, 0.3)), ((5, 0.3), (1.6, 6.2))]:
        pass
    tri = [(1.6, 6.0), (8.4, 6.0), (5, 0.1)]
    for i in range(3):
        a, b = np.array(tri[i]), np.array(tri[(i + 1) % 3])
        for t0, t1 in [(0.0, 0.28), (0.72, 1.0)]: p, q = a + (b - a) * t0, a + (b - a) * t1; ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=3)
    save(f, "kanizsa")

def blindspot():
    f, ax = fig(8, 1.6, (0, 20), (0, 4))
    ax.add_patch(Rectangle((0.2, 0.2), 19.6, 3.6, fc="white", ec=MUTED, lw=1, ls="--"))
    ax.plot([2.5, 4.1], [2, 2], color=INK, lw=4); ax.plot([3.3, 3.3], [1.2, 2.8], color=INK, lw=4)
    ax.add_patch(Circle((16.5, 2), 0.75, fc="#e63946")); save(f, "blindspot")

def memory_palace():
    f, ax = fig(7, 4.6, (0, 14), (0, 9.2))
    ax.add_patch(Rectangle((0.5, 0.5), 13, 8, fc="#fbfaf5", ec=INK, lw=2.5))
    for x in (5, 9.5): ax.plot([x, x], [0.5, 8.5], color=INK, lw=1.5)
    ax.plot([0.5, 13.5], [4.5, 4.5], color=INK, lw=1.5)
    rooms = [("1 Front door", 2.7, 2.5, "giant pizza\nstuck in it"), ("2 Hall", 7.2, 2.5, "elephant on\nthe coat rack"), ("3 Kitchen", 11.5, 2.5, "rocket in\nthe oven"),
             ("4 Sofa", 11.5, 6.5, "penguin\nwatching TV"), ("5 Bathroom", 7.2, 6.5, "volcano\nin the bath"), ("6 Bedroom", 2.7, 6.5, "guitar\nunder the duvet")]
    for t, x, y, it in rooms: ax.text(x, y + 1.1, t, ha="center", fontsize=11, weight="bold", color=GREEN); ax.text(x, y - 0.4, it, ha="center", fontsize=10.5, color="#9b1c24", style="italic")
    for (a, b), (c, d) in [((3.9, 2.5), (6.0, 2.5)), ((8.4, 2.5), (10.3, 2.5)), ((11.5, 3.6), (11.5, 5.2)), ((10.3, 6.5), (8.4, 6.5)), ((6.0, 6.5), (3.9, 6.5))]:
        ax.annotate("", xy=(c, d), xytext=(a, b), arrowprops=dict(arrowstyle="->", lw=1.8, color="#2a9d8f"))
    save(f, "memory_palace")

def reflex():
    f, ax = fig(8, 2.4, (0, 20), (0, 6))
    steps = [("Receptor", "#f4a261"), ("Sensory\nneuron", "#e9c46a"), ("Brain", "#e76f51"), ("Motor\nneuron", "#2a9d8f"), ("Muscle", "#457b9d")]
    for i, (t, c) in enumerate(steps):
        x = 0.4 + i * 4.0; ax.add_patch(FancyBboxPatch((x, 1.6), 3.0, 2.8, boxstyle="round,pad=0,rounding_size=0.4", fc=c, ec="none")); ax.text(x + 1.5, 3.0, t, ha="center", va="center", fontsize=12.5, weight="bold", color="white")
        if i < 4: ax.annotate("", xy=(x + 3.95, 3.0), xytext=(x + 3.05, 3.0), arrowprops=dict(arrowstyle="->", lw=2.5, color=INK))
    save(f, "reflex")

def chain():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    n = 12
    for i in range(n):
        a = math.pi * 2 * i / n; x, y = 7 + 5.2 * math.cos(a), 4 + 3.0 * math.sin(a)
        ax.add_patch(Circle((x, y + 0.45), 0.32, fc="#457b9d")); ax.plot([x, x], [y + 0.1, y - 0.55], color="#457b9d", lw=4)
    ax.add_patch(Circle((12.2, 4.45), 0.38, fc="#e63946")); ax.text(12.2, 5.3, "START\n(stopwatch)", ha="center", fontsize=9.5, weight="bold", color="#e63946")
    ax.add_patch(Arc((7, 4), 8.6, 4.6, theta1=20, theta2=330, color="#2a9d8f", lw=2.5, ls="--"))
    ax.annotate("", xy=(11.0, 5.25), xytext=(11.3, 4.9), arrowprops=dict(arrowstyle="->", lw=2.5, color="#2a9d8f"))
    ax.text(7, 4, "squeeze passes\nfrom hand to hand", ha="center", va="center", fontsize=12, color=GREEN, weight="bold")
    save(f, "chain")

COLS = {"RED": "#d62828", "BLUE": "#1d4ed8", "GREEN": "#15803d", "PURPLE": "#7e22ce", "ORANGE": "#ea580c"}
def stroop_grid(name, match, seed):
    random.seed(seed); words = list(COLS); f, ax = fig(8, 4.6, (0, 10), (0, 5.75))
    for r in range(5):
        for c in range(4):
            w = random.choice(words); col = w if match else random.choice([x for x in words if x != w])
            ax.text(1.25 + c * 2.5, 5.0 - r * 1.1, w, ha="center", va="center", fontsize=26, weight="bold", color=COLS[col])
    save(f, name)
def stroop():
    stroop_grid("stroop_match", True, 1); stroop_grid("stroop_clash1", False, 2); stroop_grid("stroop_clash2", False, 3)
    random.seed(7); words = list(COLS); f, ax = fig(6, 3.2, (0, 9), (0, 4.8))
    for r in range(3):
        for c in range(3):
            w = random.choice(words); col = random.choice([x for x in words if x != w]); ax.text(1.5 + c * 3, 4.0 - r * 1.5, w, ha="center", va="center", fontsize=24, weight="bold", color=COLS[col])
    save(f, "stroop")

def twopoint():
    f, ax = fig(8, 3.6, (0, 20), (0, 9))
    data = [("Fingertip", 3), ("Palm", 10), ("Back of hand", 25), ("Forearm", 35), ("Back", 40)]
    for i, (t, v) in enumerate(data):
        y = 7.6 - i * 1.6; ax.text(4.2, y, t, ha="right", va="center", fontsize=12, weight="bold"); ax.add_patch(Rectangle((4.6, y - 0.45), v * 0.32, 0.9, fc="#2a9d8f")); ax.text(4.8 + v * 0.32, y, "about %d mm" % v, va="center", fontsize=11)
    ax.text(10, 0.2, "Typical two-point thresholds (approximate; people vary)", ha="center", fontsize=10.5, color=MUTED, style="italic")
    save(f, "twopoint")

def sleepclock():
    f = plt.figure(figsize=(8, 3.6)); ax = f.add_axes([0.08, 0.2, 0.9, 0.72])
    x = np.linspace(12, 36, 400)
    def curve(peak): return np.exp(-((x - peak) / 2.6) ** 2)
    ax.plot(x, curve(26.5), color="#457b9d", lw=3, label="Adult"); ax.plot(x, curve(28.5), color="#e63946", lw=3, label="Teenager")
    ax.set_xticks([12, 16, 20, 24, 28, 32, 36]); ax.set_xticklabels(["noon", "4 pm", "8 pm", "midnight", "4 am", "8 am", "noon"]); ax.set_yticks([])
    ax.set_ylabel("Melatonin"); ax.legend(frameon=False, fontsize=11); ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("Schematic: melatonin rises later in teenagers", fontsize=12, color=MUTED)
    f.savefig(IMG + "sleepclock.png", dpi=200, facecolor="white"); plt.close(f)

def asch_card(name, correct, seed):
    f, ax = fig(8, 3.4, (0, 20), (0, 8.5)); random.seed(seed)
    L = random.choice([3.6, 4.2, 4.8]); others = [L * 0.7, L * 1.3]; random.shuffle(others)
    lens = {}; it = iter(others)
    for k in "ABC": lens[k] = L if k == correct else next(it)
    ax.plot([2.5, 2.5], [1.2, 1.2 + L], color=INK, lw=7); ax.text(2.5, 0.4, "X", ha="center", fontsize=20, weight="bold")
    for i, k in enumerate("ABC"):
        x = 9 + i * 4; ax.plot([x, x], [1.2, 1.2 + lens[k]], color=INK, lw=7); ax.text(x, 0.4, k, ha="center", fontsize=20, weight="bold")
    ax.plot([5.5, 5.5], [0.5, 8], color=MUTED, lw=1, ls="--")
    save(f, name)
def asch():
    from mod_brain import ASCH
    for i, (c, _) in enumerate(ASCH): asch_card("asch_%d" % (i + 1), c, i + 11)
    asch_card("asch", "B", 99)

def boxbreath():
    f, ax = fig(5, 5, (0, 10), (0, 10))
    ax.add_patch(Rectangle((2, 2), 6, 6, fill=False, ec="#2a9d8f", lw=5))
    for (x, y, t, r) in [(5, 8.7, "Breathe in: 4", 0), (8.9, 5, "Hold: 4", -90), (5, 1.1, "Breathe out: 4", 0), (1.1, 5, "Hold: 4", 90)]: ax.text(x, y, t, ha="center", va="center", fontsize=15, weight="bold", rotation=r, color=GREEN)
    for (a, b) in [((2.5, 8), (7.5, 8)), ((8, 7.5), (8, 2.5)), ((7.5, 2), (2.5, 2)), ((2, 2.5), (2, 7.5))]: ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", lw=3, color="#e76f51"))
    save(f, "boxbreath")

# ---------------- slide art (transparent, neon) ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=PK)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("BRAIN GAMES", "•", "LEVEL UP", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else 2.55
    save(f, "brain_banner", ART, True)
def netbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8, (0, 10), (0, 10)); pts = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(45)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            if math.dist(p, q) < 2.1: ax.plot([p[0], q[0]], [p[1], q[1]], color=col, lw=2, alpha=a)
        ax.add_patch(Circle(p, 0.09, fc=col, alpha=a * 2))
    save(f, name, ART, True)
def motif(n, draw):
    f, ax = fig(5, 5); draw(ax); save(f, "brain_L%02d" % n, ART, True)
def m1(ax):
    th = np.linspace(0, 2 * math.pi, 200); ax.plot(5 + 3.8 * np.cos(th), 5.4 + 3.0 * np.sin(th), color=PK, lw=9)
    ax.plot([5, 5], [2.5, 8.3], color=CY, lw=5)
    for k, y in enumerate([3.4, 4.6, 5.8, 7.0]):
        xs = np.linspace(1.6, 4.6, 40); ax.plot(xs, y + 0.35 * np.sin(xs * 3 + k), color=CY, lw=4); ax.plot(10 - xs, y + 0.35 * np.sin(xs * 3 + k + 1), color=CY, lw=4)
    ax.plot([5.6, 6.2], [2.5, 0.8], color=PK, lw=9)
def m2(ax):
    t = np.linspace(0, math.pi, 100); ax.plot(5 + 4.4 * np.cos(t), 5 + 2.6 * np.sin(t), color=CY, lw=9); ax.plot(5 + 4.4 * np.cos(t), 5 - 2.6 * np.sin(t), color=CY, lw=9)
    ax.add_patch(Circle((5, 5), 1.9, fc=PK)); ax.add_patch(Circle((5, 5), 0.85, fc=BG)); ax.add_patch(Circle((5.5, 5.5), 0.3, fc=WH))
def m3(ax):
    for i in range(3):
        for j in range(3):
            x, y = 1 + i * 2.9, 1 + j * 2.9; ax.add_patch(FancyBboxPatch((x, y), 2.3, 2.3, boxstyle="round,pad=0,rounding_size=0.3", fc=[PK, CY, YL][(i + j) % 3], ec="none"))
            ax.text(x + 1.15, y + 1.15, "?" if (i + j) % 2 else "7", fontfamily="Anton", fontsize=40, ha="center", va="center", color=BG)
def m4(ax):
    ax.add_patch(Polygon([[5.6, 9.6], [2.6, 4.6], [4.8, 4.6], [3.8, 0.4], [7.6, 5.8], [5.3, 5.8], [6.8, 9.6]], fc=YL))
    for k in range(5): ax.add_patch(Circle((1 + k * 2, 0.9 if k % 2 else 1.4), 0.45, fc=CY))
def m5(ax):
    for (t, c, y) in [("RED", CY, 7.2), ("BLUE", YL, 4.8), ("GREEN", PK, 2.4)]: ax.text(5, y, t, fontfamily="Anton", fontsize=62, ha="center", va="center", color=c)
def m6(ax):
    ax.add_patch(FancyBboxPatch((2.5, 0.5), 5, 5, boxstyle="round,pad=0,rounding_size=1.5", fc="none", ec=CY, lw=8))
    for i, x in enumerate([2.9, 4.1, 5.3, 6.5]): ax.add_patch(FancyBboxPatch((x, 5.0), 0.9, 3.8 - abs(i - 1.5) * 0.6, boxstyle="round,pad=0,rounding_size=0.45", fc="none", ec=CY, lw=8))
    for (x, y) in [(4.2, 3.2), (5.8, 3.2), (5, 2.0)]: ax.add_patch(Circle((x, y), 0.35, fc=PK))
def m7(ax):
    ax.add_patch(Circle((4.4, 5.2), 3.4, fc=YL)); ax.add_patch(Circle((5.9, 6.3), 3.0, fc="none", ec="none")); ax.add_patch(Circle((6.0, 6.2), 2.9, fc=BG))
    for (x, y, s) in [(6.8, 8.6, 44), (8.0, 7.2, 34), (8.9, 6.0, 26)]: ax.text(x, y, "Z", fontfamily="Anton", fontsize=s, color=CY)
def m8(ax):
    for i in range(5):
        y = 1.2 + i * 1.9; c = PK if i == 2 else CY; d = -1 if i == 2 else 1
        ax.annotate("", xy=(5 + 3.6 * d, y), xytext=(5 - 3.6 * d, y), arrowprops=dict(arrowstyle="-|>,head_width=0.8,head_length=1.2", lw=8, color=c))
def m9(ax):
    ax.add_patch(Polygon([[5, 1.2], [1, 5.6], [1.6, 7.8], [3.4, 8.6], [5, 7.2], [6.6, 8.6], [8.4, 7.8], [9, 5.6]], fc=PK))
    ax.plot([0.3, 2.6, 3.4, 4.3, 5.2, 6.0, 9.7], [5, 5, 7.4, 2.8, 6.4, 5, 5], color=WH, lw=6)
def m10(ax):
    ax.add_patch(Polygon([[3.6, 9.3], [3.6, 6], [0.9, 1.0], [6.3, 1.0], [3.6 + 0.01, 6.0]], fc="none", ec=CY, lw=8)); ax.plot([3.0, 4.2], [9.3, 9.3], color=CY, lw=8)
    ax.add_patch(Polygon([[1.6, 2.4], [5.6, 2.4], [6.3, 1.0], [0.9, 1.0]], fc=PK))
    ax.add_patch(FancyBboxPatch((6.3, 2.2), 3.2, 4.4, boxstyle="round,pad=0,rounding_size=0.3", fc=YL, ec="none"))
    for y in (5.6, 4.6, 3.6): ax.plot([6.8, 9.0], [y, y], color=BG, lw=5)

if __name__ == "__main__":
    brain_parts(); neuron(); illusions(); kanizsa(); blindspot(); memory_palace(); reflex(); chain(); stroop(); twopoint(); sleepclock(); asch(); boxbreath()
    banner(); netbg("brain_bg", CY, 0.09, 1); netbg("brain_bg2", PK, 0.12, 2)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
