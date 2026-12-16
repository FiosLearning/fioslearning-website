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
INK = "#1d2a20"; MUTED = "#5c6a5f"; RED = "#e63946"; BLUE = "#457b9d"
Y = "#FFC300"; R = "#E63946"; T = "#2EC4B6"; W = "#F7F3EE"; BG = "#140D14"; PL = "#7b2d6b"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def wheel(ax, x, y, r1, r2, letters, fc, rot=0, fs=12):
    ax.add_patch(Circle((x, y), r2, fc=fc, ec=INK, lw=1.5)); ax.add_patch(Circle((x, y), r1, fc="none", ec=INK, lw=0.8))
    for i, ch in enumerate(letters):
        a = math.pi / 2 - 2 * math.pi * i / 26 + rot; rm = (r1 + r2) / 2
        ax.text(x + rm * math.cos(a), y + rm * math.sin(a), ch, ha="center", va="center", fontsize=fs, weight="bold", rotation=math.degrees(a) - 90)
        a2 = a + math.pi / 26; ax.plot([x + r1 * math.cos(a2), x + r2 * math.cos(a2)], [y + r1 * math.sin(a2), y + r2 * math.sin(a2)], color=INK, lw=0.6)
    ax.add_patch(Circle((x, y), 0.12, fc=INK))
def cipher():
    f, ax = fig(8, 3.2, (0, 20), (0, 8))
    for i in range(10):
        x = 0.6 + i * 1.9; ax.add_patch(Rectangle((x, 4.6), 1.5, 1.5, fc="#fff3c4", ec=INK)); ax.text(x + 0.75, 5.35, AL[i], ha="center", va="center", fontsize=15, weight="bold")
        ax.add_patch(Rectangle((x, 1.4), 1.5, 1.5, fc="#d7f3ef", ec=INK)); ax.text(x + 0.75, 2.15, AL[(i + 3) % 26], ha="center", va="center", fontsize=15, weight="bold")
        ax.annotate("", xy=(x + 0.75, 3.0), xytext=(x + 0.75, 4.5), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.2))
    ax.text(0.6, 6.8, "Plain letter", fontsize=12, weight="bold"); ax.text(0.6, 0.4, "Coded letter (shift of 3)", fontsize=12, weight="bold")
    save(f, "cipher")
def cipher_wheel():
    f, ax = fig(7.5, 10.75, (0, 15), (0, 21.5))
    wheel(ax, 7.5, 14.6, 4.7, 6.0, AL, "#fff3c4", fs=13); ax.text(7.5, 21.3, "Outer wheel: plain letters", ha="center", va="top", fontsize=12)
    wheel(ax, 7.5, 3.9, 2.5, 3.7, AL, "#d7f3ef", fs=11); ax.text(7.5, 7.9, "Inner wheel: coded letters (cut out and put on top)", ha="center", fontsize=12)
    save(f, "cipher_wheel")

def ph_scale():
    f, ax = fig(9, 2.8, (0, 30), (0, 9.3))
    cols = ["#d7263d", "#e84a5f", "#ef6f8a", "#e58db5", "#c98bd2", "#a37bd6", "#8a6ad6", "#6a5acd", "#4a6fd1", "#2e86c1", "#1fa38e", "#3fbf5f", "#8fcf3c", "#d4d43a", "#f0e040"]
    for p in range(15):
        ax.add_patch(Rectangle((0.5 + p * 1.94, 3.4), 1.94, 2.4, fc=cols[p], ec="white", lw=1)); ax.text(0.5 + p * 1.94 + 0.97, 4.6, str(p), ha="center", va="center", fontsize=13, weight="bold", color="white")
    ax.text(0.5, 7.0, "ACID", fontsize=14, weight="bold", color="#d7263d"); ax.text(14.6, 7.0, "NEUTRAL", ha="center", fontsize=14, weight="bold", color="#6a5acd"); ax.text(29.5, 7.0, "BASE (ALKALI)", ha="right", fontsize=14, weight="bold", color="#3f8f3f")
    for p, lab in [(2.5, "lemon juice,\nvinegar"), (7, "pure water"), (8.5, "baking soda"), (11, "washing soda"), (13, "oven cleaner")]:
        x = 0.5 + p * 1.94; ax.plot([x, x], [3.3, 2.6], color=MUTED, lw=1); ax.text(x, 2.4, lab, ha="center", va="top", fontsize=10.5)
    ax.text(15, 8.6, "Approximate red cabbage indicator colours", ha="center", fontsize=10.5, color=MUTED)
    save(f, "ph_scale")

def cell(ax, x, y, vert=True):
    if vert:
        ax.plot([x - 0.5, x + 0.5], [y + 0.15, y + 0.15], color=INK, lw=2.5); ax.plot([x - 0.25, x + 0.25], [y - 0.15, y - 0.15], color=INK, lw=4)
    else:
        ax.plot([x - 0.15, x - 0.15], [y - 0.5, y + 0.5], color=INK, lw=2.5); ax.plot([x + 0.15, x + 0.15], [y - 0.25, y + 0.25], color=INK, lw=4)
def bulb(ax, x, y, lab=None, r=0.45):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=2, zorder=3)); d = r * 0.7
    ax.plot([x - d, x + d], [y - d, y + d], color=INK, lw=1.5, zorder=4); ax.plot([x - d, x + d], [y + d, y - d], color=INK, lw=1.5, zorder=4)
    if lab: ax.text(x, y + r + 0.35, lab, ha="center", fontsize=15, weight="bold", color=RED)
def switch(ax, x, y, closed):
    ax.add_patch(Circle((x - 0.5, y), 0.09, fc=INK, zorder=4)); ax.add_patch(Circle((x + 0.5, y), 0.09, fc=INK, zorder=4))
    if closed: ax.plot([x - 0.5, x + 0.5], [y, y], color=INK, lw=2.5, zorder=4)
    else: ax.plot([x - 0.5, x + 0.4], [y, y + 0.55], color=INK, lw=2.5, zorder=4)
def wire(ax, pts): ax.plot([p[0] for p in pts], [p[1] for p in pts], color=INK, lw=2, zorder=2)
def loop(ax, x0, y0, w, h, top, bottom, title=None):
    """Simple loop: cell on the left side; top and bottom are lists of (kind, arg) placed evenly."""
    cy = y0 + h / 2; wire(ax, [(x0, y0), (x0, cy - 0.15)]); wire(ax, [(x0, cy + 0.15), (x0, y0 + h)]); cell(ax, x0, cy, vert=False)
    wire(ax, [(x0 + w, y0), (x0 + w, y0 + h)])
    for row, yy in [(top, y0 + h), (bottom, y0)]:
        n = len(row); xs = [x0 + w * (i + 1) / (n + 1) for i in range(n)]; last = x0
        for (k, a), xx in zip(row, xs):
            half = 0.5 if k != "gap" else 0.35
            wire(ax, [(last, yy), (xx - half, yy)]); last = xx + half
            if k == "bulb": wire(ax, [(xx - 0.5, yy), (xx + 0.5, yy)]); bulb(ax, xx, yy, a)
            elif k == "switch": switch(ax, xx, yy, a)
        wire(ax, [(last, yy), (x0 + w, yy)])
        if not row: wire(ax, [(x0, yy), (x0 + w, yy)])
    if title: ax.text(x0 + w / 2, y0 - 1.0, title, ha="center", fontsize=14, weight="bold")
def circuits():
    f, ax = fig(9, 3.6, (0, 25), (0, 10))
    loop(ax, 1, 2.5, 6, 5, [("bulb", None), ("bulb", None)], [("switch", True)], "Series: one loop")
    x0, y0 = 10, 2.5; cy = y0 + 2.5
    wire(ax, [(x0, y0), (x0, cy - 0.15)]); wire(ax, [(x0, cy + 0.15), (x0, y0 + 5)]); cell(ax, x0, cy, vert=False)
    wire(ax, [(x0, y0 + 5), (x0 + 4.5, y0 + 5)]); wire(ax, [(x0, y0), (x0 + 4.5, y0)])
    for yy in (y0 + 5, y0 + 2.5): pass
    wire(ax, [(x0 + 1.5, y0 + 5), (x0 + 1.5, y0 + 0)]); wire(ax, [(x0 + 4.5, y0 + 5), (x0 + 4.5, y0)])
    bulb(ax, x0 + 1.5, y0 + 2.5); bulb(ax, x0 + 4.5, y0 + 2.5)
    ax.text(x0 + 3, y0 - 1.0, "Parallel: two branches", ha="center", fontsize=14, weight="bold")
    loop(ax, 19, 2.5, 5, 5, [("bulb", None)], [("switch", False)], "Open switch: no current")
    save(f, "circuits")
def circuits_lock():
    f, ax = fig(8.2, 9.6, (0, 20), (0, 23.4))
    loop(ax, 1.2, 17.2, 7, 4.4, [("bulb", "O")], [("switch", True)], "A")
    loop(ax, 11.6, 17.2, 7, 4.4, [("bulb", "X")], [("switch", False)], "B")
    x0, y0 = 1.2, 9.2; cy = y0 + 2.6
    wire(ax, [(x0, y0), (x0, cy - 0.15)]); wire(ax, [(x0, cy + 0.15), (x0, y0 + 5.2)]); cell(ax, x0, cy, vert=False)
    wire(ax, [(x0, y0 + 5.2), (x0 + 1.5, y0 + 5.2), (x0 + 1.5, y0 + 1.6)]); wire(ax, [(x0 + 6.6, y0 + 3.6), (x0 + 6.6, y0), (x0, y0)])
    for yy, lab, cl in [(y0 + 3.6, "H", True), (y0 + 1.6, "Q", False)]:
        wire(ax, [(x0 + 1.5, yy), (x0 + 2.6, yy)]); bulb(ax, x0 + 3.1, yy, None); ax.text(x0 + 3.1, yy + 0.65, lab, ha="center", fontsize=15, weight="bold", color=RED)
        wire(ax, [(x0 + 3.6, yy), (x0 + 4.4, yy)]); switch(ax, x0 + 4.9, yy, cl); wire(ax, [(x0 + 5.4, yy), (x0 + 6.6, yy)])
    ax.text(x0 + 3.5, y0 - 1.0, "C", ha="center", fontsize=14, weight="bold")
    x0, y0 = 11.6, 9.2
    loop(ax, x0, y0, 7, 5.2, [("bulb", "W"), ("bulb", "Z")], [("gap", None)], "D")
    loop(ax, 1.2, 1.4, 7, 4.4, [("bulb", "M")], [], "E")
    ax.text(15.0, 3.6, "Each bulb is labelled\nwith a red letter.\nWhich bulbs light?", ha="center", va="center", fontsize=13)
    save(f, "circuits_lock")

def invisible_ink():
    f, ax = fig(9, 3.2, (0, 27), (0, 9.6))
    for i, (t, sub, col, tc) in enumerate([("HEAT", "lemon juice\nturns brown", "#f7f1e1", "#8a5a2b"), ("GLOW", "UV ink glows\nunder a UV torch", "#2b2140", "#7df9ff"), ("BASE", "baking soda +\nindicator: blue-green", "#c9a3d9", "#1b7f6b")]):
        x = 0.8 + i * 9.0; ax.add_patch(Rectangle((x, 3.2), 7.4, 5.4, fc=col, ec=INK, lw=1.5)); ax.text(x + 3.7, 5.9, t, ha="center", va="center", fontsize=30, weight="bold", color=tc)
        ax.text(x + 3.7, 1.6, sub, ha="center", va="center", fontsize=12)
    save(f, "invisible_ink")

def density_tower():
    f, ax = fig(5, 5.6, (0, 10), (0, 11.2))
    ax.add_patch(Polygon([[2.2, 0.6], [5.8, 0.6], [6.2, 10.0], [1.8, 10.0]], fc="none", ec=INK, lw=2))
    layers = [("honey (densest)", "#d99a1e", 0.6, 2.8), ("washing-up liquid", "#7cc36b", 2.8, 4.8), ("water (coloured)", "#4f9fdc", 4.8, 6.9), ("vegetable oil (least dense)", "#f3d36b", 6.9, 8.8)]
    for lab, c, a, b in layers:
        da = 2.2 - 0.4 * (a - 0.6) / 9.4; db = 2.2 - 0.4 * (b - 0.6) / 9.4
        ax.add_patch(Polygon([[da, a], [10 - da - 2 + 0.0, a], [10 - db - 2, b], [db, b]], fc=c, ec="none", alpha=0.9))
        ax.text(6.6, (a + b) / 2, lab, va="center", fontsize=10.5)
    ax.annotate("", xy=(0.8, 9.0), xytext=(0.8, 1.0), arrowprops=dict(arrowstyle="<-", lw=1.8, color=MUTED)); ax.text(0.45, 5, "denser", rotation=90, va="center", ha="center", fontsize=11, color=MUTED)
    save(f, "density_tower")

ELS = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split()
NAMES = "Hydrogen Helium Lithium Beryllium Boron Carbon Nitrogen Oxygen Fluorine Neon Sodium Magnesium Aluminium Silicon Phosphorus Sulfur Chlorine Argon Potassium Calcium Scandium Titanium Vanadium Chromium Manganese Iron Cobalt Nickel Copper Zinc Gallium Germanium Arsenic Selenium Bromine Krypton".split()
METALLOID = {"B", "Si", "Ge", "As"}; NONMETAL = {"H", "He", "C", "N", "O", "F", "Ne", "P", "S", "Cl", "Ar", "Se", "Br", "Kr"}
def pos(z):
    if z == 1: return 1, 1
    if z == 2: return 18, 1
    if z <= 10: return (z - 2 if z <= 4 else z + 8), 2
    if z <= 18: return (z - 10 if z <= 12 else z), 3
    return z - 18, 4
def ptable(name, w, names=True):
    f, ax = fig(w, w * 0.42, (0, 18.6), (0, 7.8))
    for z in range(1, 37):
        g, p = pos(z); x = 0.3 + (g - 1) * 1.0; y = 7.6 - p * 1.55 - 0.05; s = ELS[z - 1]
        c = "#cfe8ff" if s in NONMETAL else ("#e4e0d6" if s in METALLOID else "#ffd9a8")
        ax.add_patch(Rectangle((x, y), 0.96, 1.5, fc=c, ec=INK, lw=0.8)); ax.text(x + 0.08, y + 1.32, str(z), fontsize=7 if names else 8, va="top")
        ax.text(x + 0.48, y + 0.72, s, ha="center", va="center", fontsize=13, weight="bold")
        if names: ax.text(x + 0.48, y + 0.2, NAMES[z - 1], ha="center", va="center", fontsize=5.2)
    for i, (c, lab) in enumerate([("#ffd9a8", "metal"), ("#e4e0d6", "metalloid (semi-metal)"), ("#cfe8ff", "non-metal")]):
        ax.add_patch(Rectangle((3.4 + i * 3.6, 6.4), 0.5, 0.5, fc=c, ec=INK, lw=0.8)); ax.text(4.05 + i * 3.6, 6.65, lab, va="center", fontsize=9)
    for g in range(1, 19): ax.text(0.3 + (g - 1) + 0.48, 7.55, str(g) if g in (1, 2) or g >= 13 else "", ha="center", fontsize=7, color=MUTED)
    ax.text(0.3, 0.1, "Group numbers above the columns; rows are periods 1 to 4.", fontsize=7.5, color=MUTED)
    save(f, name)
    if names:
        from PIL import Image
        Image.open(IMG + name + ".png").rotate(90, expand=True).save(IMG + name + ".png")

def reflection():
    f, ax = fig(6, 4.2, (0, 12), (0, 8.4))
    ax.add_patch(Rectangle((1, 1.0), 10, 0.4, fc="#bde0fe", ec=INK)); ax.plot([1, 11], [1.4, 1.4], color=INK, lw=2); ax.text(11, 0.4, "mirror", ha="right", fontsize=11)
    ax.plot([6, 6], [1.4, 7.8], color=MUTED, ls="--", lw=1.4); ax.text(6, 8.0, "normal", ha="center", fontsize=11, color=MUTED)
    a = math.radians(40); L = 5.5
    ax.annotate("", xy=(6, 1.4), xytext=(6 - L * math.sin(a), 1.4 + L * math.cos(a)), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=RED, mutation_scale=18))
    ax.annotate("", xy=(6 + L * math.sin(a), 1.4 + L * math.cos(a)), xytext=(6, 1.4), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=RED, mutation_scale=18))
    ax.add_patch(Arc((6, 1.4), 3.2, 3.2, theta1=90, theta2=130, color=BLUE, lw=2)); ax.add_patch(Arc((6, 1.4), 3.2, 3.2, theta1=50, theta2=90, color=BLUE, lw=2))
    ax.text(4.6, 3.6, "i", fontsize=15, weight="bold", color=BLUE); ax.text(7.2, 3.6, "r", fontsize=15, weight="bold", color=BLUE)
    ax.text(1.0, 6.6, "incident ray", fontsize=11, color=RED); ax.text(11, 6.6, "reflected ray", ha="right", fontsize=11, color=RED)
    ax.text(6, 0.1, "angle i = angle r", ha="center", fontsize=12, weight="bold")
    save(f, "reflection")
def mirror_text():
    f, ax = fig(8, 1.6, (0, 20), (0, 4))
    ax.text(10, 2, "MIRROR IMAGE", ha="center", va="center", fontsize=54, fontfamily="DejaVu Sans", weight="bold")
    f.canvas.draw(); im = np.asarray(f.canvas.buffer_rgba())[:, ::-1, :]; plt.close(f)
    plt.imsave(IMG + "mirror_text.png", im)
def mirror_maze():
    f, ax = fig(7.4, 6.2, (-1.6, 8.4), (-1.4, 7.0))
    for i in range(8): ax.plot([i, i], [0, 6], color="#dddddd", lw=1)
    for j in range(7): ax.plot([0, 7], [j, j], color="#dddddd", lw=1)
    ax.add_patch(Rectangle((0, 0), 7, 6, fc="none", ec=INK, lw=2))
    # light enters at left of row 2 (y = 2.5) travelling right
    ax.add_patch(Rectangle((-1.4, 2.1), 1.2, 0.8, fc="#ffd166", ec=INK)); ax.text(-0.8, 3.2, "torch", ha="center", fontsize=10)
    mirrors = [(3, 2, "/"), (3, 5, "/"), (5, 2, "\\"), (1, 4, "\\"), (5, 0, "/")]
    for c, r, k in mirrors:
        x0, y0 = c + 0.1, r + 0.1
        if k == "/": ax.plot([x0, x0 + 0.8], [y0, y0 + 0.8], color=BLUE, lw=5, solid_capstyle="round")
        else: ax.plot([x0, x0 + 0.8], [y0 + 0.8, y0], color=BLUE, lw=5, solid_capstyle="round")
    targets = {0: "K", 1: "T", 2: "M", 3: "B", 4: "R", 5: "P"}
    for r, ch in targets.items():
        ax.add_patch(Circle((7.6, r + 0.5), 0.38, fc="#fde2e4", ec=RED, lw=1.5)); ax.text(7.6, r + 0.5, ch, ha="center", va="center", fontsize=14, weight="bold")
    for c, ch in [(1, "D"), (3, "S"), (5, "F")]:
        ax.add_patch(Circle((c + 0.5, 6.6), 0.32, fc="#fde2e4", ec=RED, lw=1.5)); ax.text(c + 0.5, 6.6, ch, ha="center", va="center", fontsize=12, weight="bold")
    ax.annotate("", xy=(1.4, 2.5), xytext=(-0.2, 2.5), arrowprops=dict(arrowstyle="-|>", lw=2.5, color="#e9a23b", mutation_scale=18))
    ax.text(3.5, -0.9, "Mirrors are blue. Light enters from the torch. Which letter does it hit?", ha="center", fontsize=10.5)
    save(f, "mirror_maze")

def hazard(ax, x, y, s, kind):
    ax.add_patch(Polygon([[x, y + s], [x + s, y], [x, y - s], [x - s, y]], fc="white", ec="#d62828", lw=4))
    k = s * 0.45
    if kind in ("flame", "oxid"):
        cy = y + (0.15 * s if kind == "oxid" else 0)
        ax.add_patch(Polygon([[x - k * 0.6, cy - k * 0.5], [x + k * 0.6, cy - k * 0.5], [x + k * 0.5, cy + k * 0.2], [x + k * 0.15, cy + k * 0.05], [x + k * 0.1, cy + k * 0.9], [x - k * 0.3, cy + k * 0.3], [x - k * 0.55, cy + k * 0.5]], fc=INK))
        if kind == "oxid": ax.add_patch(Circle((x, y - 0.45 * s), k * 0.38, fc="none", ec=INK, lw=3))
        else: ax.plot([x - k * 0.8, x + k * 0.8], [y - k * 0.8, y - k * 0.8], color=INK, lw=3)
    elif kind == "skull":
        ax.add_patch(Ellipse((x, y + k * 0.3), k * 1.2, k * 1.1, fc=INK)); ax.add_patch(Circle((x - k * 0.25, y + k * 0.3), k * 0.17, fc="white")); ax.add_patch(Circle((x + k * 0.25, y + k * 0.3), k * 0.17, fc="white"))
        ax.add_patch(Rectangle((x - k * 0.3, y - k * 0.35), k * 0.6, k * 0.3, fc=INK))
        ax.plot([x - k * 0.9, x + k * 0.9], [y - k * 0.95, y - k * 0.45], color=INK, lw=4); ax.plot([x - k * 0.9, x + k * 0.9], [y - k * 0.45, y - k * 0.95], color=INK, lw=4)
    elif kind == "excl":
        ax.add_patch(Polygon([[x - k * 0.18, y + k * 0.9], [x + k * 0.18, y + k * 0.9], [x + k * 0.1, y - k * 0.3], [x - k * 0.1, y - k * 0.3]], fc=INK)); ax.add_patch(Circle((x, y - k * 0.7), k * 0.15, fc=INK))
    elif kind == "corr":
        for dx, ang in [(-0.45, -30), (0.45, 30)]:
            cx = x + dx * k; ax.add_patch(Rectangle((cx - k * 0.12, y + k * 0.2), k * 0.24, k * 0.8, angle=ang, fc="none", ec=INK, lw=2.5, rotation_point="center"))
            ax.add_patch(Circle((cx + (0.25 if dx < 0 else -0.25) * k, y - k * 0.05), k * 0.08, fc=INK))
        ax.add_patch(Rectangle((x - k * 1.0, y - k * 0.6), k * 0.8, k * 0.22, fc=INK)); ax.add_patch(Rectangle((x + k * 0.2, y - k * 0.65), k * 0.8, k * 0.3, fc=INK))
def hazard_symbols():
    f, ax = fig(9, 2.4, (0, 30), (0, 8))
    for i, kd in enumerate(["flame", "corr", "skull", "excl", "oxid"]):
        x = 3 + i * 6; hazard(ax, x, 4.4, 2.6, kd); ax.text(x, 0.6, "Symbol %d" % (i + 1), ha="center", fontsize=12, weight="bold")
    save(f, "hazard_symbols")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=Y)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("BREAKOUT", "•", "ESCAPE THE ROOM", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else (1.9 if t.startswith("B") else 3.2)
    save(f, "esc_banner", ART, True)
def lockshape(ax, x, y, s, col, lw=3, fill="none"):
    ax.add_patch(Arc((x, y + s * 0.55), s * 1.0, s * 1.1, theta1=0, theta2=180, color=col, lw=lw * 1.6))
    ax.plot([x - s * 0.5, x - s * 0.5], [y + s * 0.2, y + s * 0.55], color=col, lw=lw * 1.6); ax.plot([x + s * 0.5, x + s * 0.5], [y + s * 0.2, y + s * 0.55], color=col, lw=lw * 1.6)
    ax.add_patch(FancyBboxPatch((x - s * 0.75, y - s * 0.75), s * 1.5, s * 1.0, boxstyle="round,pad=0,rounding_size=%f" % (s * 0.12), fc=fill, ec=col, lw=lw))
def patbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for _ in range(16):
        x, y, s = random.uniform(0.5, 9.5), random.uniform(0.5, 9.5), random.uniform(0.3, 0.8); lockshape(ax, x, y, s, col, lw=1.5)
    for k in range(8): ax.text(random.uniform(0, 10), random.uniform(0, 10), random.choice(["0110", "A=1", "pH 7", "Fe", "ODE", "1479"]), fontsize=14, color=col, alpha=1)
    for p in ax.patches: p.set_alpha(a)
    for t in ax.texts: t.set_alpha(a)
    for l in ax.lines: l.set_alpha(a)
    save(f, name, ART, True)
def motif(n, draw): f, ax = fig(5, 5); draw(ax); save(f, "esc_L%02d" % n, ART, True)
def m1(ax): wheel(ax, 5, 5, 3.0, 4.4, AL, "none", fs=11); [t.set_color(W) for t in ax.texts]; [l.set_color(Y) for l in ax.lines]; [p.set_edgecolor(Y) for p in ax.patches]
def m2(ax):
    for i, c in enumerate(["#e84a5f", "#a37bd6", "#2e86c1", "#3fbf5f"]):
        x = 1.6 + i * 2.2; ax.add_patch(FancyBboxPatch((x - 0.6, 1.2), 1.2, 6.5, boxstyle="round,pad=0,rounding_size=0.6", fc="none", ec=W, lw=3)); ax.add_patch(FancyBboxPatch((x - 0.5, 1.3), 1.0, 3.6, boxstyle="round,pad=0,rounding_size=0.5", fc=c, ec="none"))
def m3(ax): loop(ax, 1.5, 2.5, 7, 5, [("bulb", None)], [("switch", True)]); [(l.set_color(Y), l.set_linewidth(l.get_linewidth() * 2.5)) for l in ax.lines]; [p.set_linewidth(4) for p in ax.patches]; [p.set_edgecolor(Y) for p in ax.patches]; [p.set_facecolor("none") for p in ax.patches]
def m4(ax):
    ax.add_patch(Rectangle((1.2, 1.5), 7.6, 6.4, fc="#2b2140", ec=W, lw=3)); ax.text(5, 4.7, "GLOW", ha="center", va="center", fontsize=44, fontfamily="Anton", color="#7df9ff")
    ax.add_patch(Polygon([[8.2, 9.6], [9.8, 8.8], [7.2, 6.0], [6.4, 6.4]], fc=Y))
def m5(ax):
    for i, c in enumerate(["#d99a1e", "#7cc36b", "#4f9fdc", "#f3d36b"]): ax.add_patch(Rectangle((2.6, 1.0 + i * 1.9), 4.8, 1.9, fc=c))
    ax.add_patch(Rectangle((2.6, 1.0), 4.8, 8.2, fc="none", ec=W, lw=4))
def m6(ax):
    for i, (z, s) in enumerate([(26, "Fe"), (8, "O"), (29, "Cu")]):
        x = 0.6 + i * 3.1; ax.add_patch(Rectangle((x, 3.0), 2.8, 3.6, fc="none", ec=[Y, T, R][i], lw=4)); ax.text(x + 0.3, 6.2, str(z), color=W, fontsize=16, va="top")
        ax.text(x + 1.4, 4.4, s, ha="center", va="center", fontsize=40, fontfamily="Anton", color=W)
def m7(ax):
    ax.plot([1.5, 8.5], [1.5, 1.5], color=T, lw=8); ax.plot([1.5, 5, 8.5], [8.5, 1.6, 8.5], color=Y, lw=5)
    ax.plot([5, 5], [1.6, 8.5], color=W, lw=2, ls="--")
def m8(ax):
    ax.add_patch(Rectangle((1.4, 1.2), 7.2, 7.6, fc="none", ec=W, lw=4))
    for i in range(3): ax.plot([2.2, 7.8], [6.8 - i * 1.6, 6.8 - i * 1.6], color=Y, lw=3)
    ax.add_patch(Polygon([[6.2, 1.8], [9.4, 5.0], [8.8, 5.6], [5.6, 2.4]], fc=R)); ax.add_patch(Polygon([[5.6, 2.4], [6.2, 1.8], [5.2, 1.4]], fc=W))
def m9(ax): lockshape(ax, 5, 4.6, 4.0, Y, lw=4); ax.add_patch(Circle((5, 3.6), 0.5, fc=Y)); ax.add_patch(Rectangle((4.8, 2.4), 0.4, 1.0, fc=Y))
def m10(ax):
    ax.add_patch(Rectangle((2.4, 0.8), 5.2, 8.4, fc="none", ec=W, lw=4)); ax.add_patch(Polygon([[2.4, 0.8], [5.4, 1.8], [5.4, 9.6], [2.4, 9.2]], fc=Y)); ax.add_patch(Circle((4.8, 5.0), 0.3, fc=BG))

if __name__ == "__main__":
    cipher(); cipher_wheel(); ph_scale(); circuits(); circuits_lock(); invisible_ink(); density_tower(); ptable("periodic_table", 9, names=False); ptable("periodic_table_print", 11, names=True)
    reflection(); mirror_text(); mirror_maze(); hazard_symbols()
    banner(); patbg("esc_bg", Y, 0.08, 3); patbg("esc_bg2", T, 0.1, 4)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
