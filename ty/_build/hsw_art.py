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
INK = "#1d2a20"; MUTED = "#5c6a5f"
Y = "#F9C80E"; O = "#F86624"; T = "#3BCEAC"; W = "#EEF4ED"; BG = "#0B2545"; LB = "#8DA9C4"
RED = "#e63946"; BLUE = "#457b9d"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)
def arrow(ax, a, b, c=INK, lw=2.5, ms=18): ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=lw, color=c, mutation_scale=ms))
def gear(ax, x, y, r, n, fc, ec=INK, lw=1.5, hole=0.35, rot=0, hc="white"):
    pts = []
    for k in range(n * 4):
        a = rot + 2 * math.pi * k / (n * 4); rr = r if (k % 4) in (1, 2) else r * 0.84; pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    ax.add_patch(Polygon(pts, fc=fc, ec=ec, lw=lw))
    if hole: ax.add_patch(Circle((x, y), r * hole, fc=hc, ec=ec, lw=lw))

def system():
    f, ax = fig(9, 3, (0, 27), (0, 9))
    for i, (h, ex, c) in enumerate([("INPUT", "button press", "#bde0fe"), ("PROCESS", "chip decides\nwhich code to send", "#ffe8a3"), ("OUTPUT", "infrared light\nsignal", "#c8f0d8")]):
        x = 0.5 + i * 9.2; ax.add_patch(FancyBboxPatch((x, 3.2), 7, 4.2, boxstyle="round,pad=0,rounding_size=0.6", fc=c, ec=INK, lw=1.8))
        ax.text(x + 3.5, 6.3, h, ha="center", fontsize=17, weight="bold"); ax.text(x + 3.5, 4.6, ex, ha="center", va="center", fontsize=12.5)
        if i < 2: arrow(ax, (x + 7.2, 5.3), (x + 9.0, 5.3))
    ax.text(13.5, 1.2, "Example: a TV remote control", ha="center", fontsize=12.5, color=MUTED)
    save(f, "system")

def touchscreen():
    f, ax = fig(7, 4.4, (0, 14), (0, 8.8))
    ax.add_patch(Rectangle((0.5, 0.5), 8.4, 7.4, fc="#e8f4fb", ec=INK, lw=2))
    for k in range(1, 8): ax.plot([0.5 + k * 1.05, 0.5 + k * 1.05], [0.5, 7.9], color=BLUE, lw=1.4, alpha=0.7)
    for k in range(1, 7): ax.plot([0.5, 8.9], [0.5 + k * 1.06, 0.5 + k * 1.06], color=O, lw=1.4, alpha=0.7)
    ax.add_patch(Circle((4.7, 4.74), 0.75, fc="none", ec=RED, lw=3))
    ax.add_patch(Polygon([[4.1, 5.0], [5.3, 5.0], [6.4, 8.8], [3.8, 8.8]], fc="#f2c9a5", ec=INK, lw=1.2)); ax.add_patch(Ellipse((4.7, 5.1), 1.25, 0.8, fc="#f2c9a5", ec=INK, lw=1.2))
    ax.text(9.4, 7.1, "Grid of see-through\nelectrodes holds charge", fontsize=11.5, va="top")
    ax.text(9.4, 4.9, "Your finger draws a\ntiny bit of charge here", fontsize=11.5, va="top", color=RED)
    ax.text(9.4, 2.6, "The chip works out\nwhich lines changed:\nthat's where you touched", fontsize=11.5, va="top")
    save(f, "touchscreen")

def electromagnet():
    f, ax = fig(7, 4.2, (0, 14), (0, 8.4))
    ax.add_patch(Rectangle((2.5, 4.2), 8, 0.6, fc="#b0b0b0", ec=INK)); ax.add_patch(Polygon([[10.5, 4.2], [11.6, 4.5], [10.5, 4.8]], fc="#b0b0b0", ec=INK)); ax.add_patch(Rectangle((2.2, 3.9), 0.3, 1.2, fc="#b0b0b0", ec=INK))
    for k in range(14): x = 3.0 + k * 0.5; ax.add_patch(Ellipse((x, 4.5), 0.35, 1.3, fc="none", ec="#b5651d", lw=2.2))
    ax.plot([3.0, 3.0, 1.0], [3.85, 1.4, 1.4], color="#b5651d", lw=2.2); ax.plot([9.5, 9.5, 7.0], [3.85, 1.4, 1.4], color="#b5651d", lw=2.2)
    ax.add_patch(Rectangle((1.0, 0.9), 6.0, 1.0, fc="#2a2a2a", ec=INK)); ax.add_patch(Rectangle((6.9, 1.15), 0.3, 0.5, fc="#999")); ax.text(4.0, 1.4, "1.5 V cell", ha="center", va="center", color="white", fontsize=11)
    for k, (w, h) in enumerate([(9.6, 3.0), (11.6, 4.6)]): ax.add_patch(Ellipse((6.5, 4.5), w, h, fc="none", ec=BLUE, lw=1.4, ls="--"))
    for x in (11.9, 12.3): ax.add_patch(Rectangle((x, 2.6), 0.25, 1.4, fc="none", ec=INK, lw=1.4))
    ax.text(6.5, 7.6, "magnetic field (dashed)", ha="center", fontsize=11.5, color=BLUE); ax.text(12.6, 2.0, "paper clips", ha="center", fontsize=10.5)
    ax.text(6.3, 3.0, "coil of wire", ha="center", fontsize=11.5, color="#8a4a12"); ax.text(1.0, 5.6, "iron nail", fontsize=11.5)
    save(f, "electromagnet")

def speaker():
    f, ax = fig(7, 4.4, (0, 14), (0, 8.8))
    ax.add_patch(Rectangle((0.6, 2.4), 2.4, 4.0, fc="#6d6875", ec=INK)); ax.text(1.8, 4.4, "magnet", ha="center", va="center", color="white", fontsize=11, rotation=90)
    ax.add_patch(Rectangle((3.0, 3.6), 1.6, 1.6, fc="none", ec="#b5651d", lw=2))
    for k in range(5): ax.plot([3.1 + k * 0.33] * 2, [3.6, 5.2], color="#b5651d", lw=2)
    ax.add_patch(Polygon([[4.6, 3.6], [4.6, 5.2], [8.6, 8.2], [8.6, 0.6]], fc="#e9d8a6", ec=INK, lw=1.5))
    ax.plot([2.2, 3.8], [0.6, 3.5], color=MUTED, lw=1); ax.text(0.3, 0.2, "coil (current changes)", fontsize=10.5)
    ax.text(6.0, 8.3, "cone", fontsize=11.5, weight="bold"); arrow(ax, (5.6, 1.4), (7.2, 1.4), c=RED, lw=2); arrow(ax, (7.2, 1.0), (5.6, 1.0), c=RED, lw=2); ax.text(7.6, 1.2, "in and out", fontsize=10.5, color=RED, va="center")
    for k in range(4): ax.add_patch(Arc((8.6, 4.4), 2.4 + k * 1.6, 3.6 + k * 1.6, theta1=-50, theta2=50, color=BLUE, lw=2))
    ax.text(11.4, 0.5, "air pushed:\nsound waves", ha="center", fontsize=11, color=BLUE)
    save(f, "speaker")

def motor():
    f, ax = fig(5, 5.6, (0, 10), (0, 11.2))
    ax.add_patch(Rectangle((2.6, 0.6), 4.8, 1.0, fc="#9aa3ad", ec=INK)); ax.text(5, 1.1, "magnet", ha="center", va="center", fontsize=11, color="white")
    ax.add_patch(Rectangle((4.0, 1.6), 2.0, 6.4, fc="#2a2a2a", ec=INK)); ax.add_patch(Rectangle((4.6, 8.0), 0.8, 0.4, fc="#999", ec=INK)); ax.text(5, 4.8, "AA battery", ha="center", va="center", color="white", fontsize=11, rotation=90)
    ax.text(5, 7.3, "+", ha="center", color="white", fontsize=16, weight="bold"); ax.text(5, 2.0, "−", ha="center", color="white", fontsize=16, weight="bold")
    ax.plot([5, 5, 2.2, 2.2, 2.6], [8.4, 9.4, 9.4, 1.8, 1.3], color="#b5651d", lw=3); ax.plot([5, 7.8, 7.8, 7.4], [9.4, 9.4, 1.8, 1.3], color="#b5651d", lw=3)
    ax.annotate("", xy=(7.4, 9.8), xytext=(2.6, 9.8), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=RED, mutation_scale=18, connectionstyle="arc3,rad=0.15"))
    ax.text(5, 10.65, "spins", ha="center", fontsize=12, color=RED, weight="bold"); ax.text(8.1, 5.0, "copper\nwire", fontsize=11, color="#8a4a12")
    save(f, "motor")

def fridge():
    f, ax = fig(7, 5, (0, 14), (0, 10))
    ax.add_patch(Rectangle((0.6, 0.6), 7.0, 8.8, fc="#f1f6fa", ec=INK, lw=2)); ax.text(4.1, 8.7, "INSIDE (cold)", ha="center", fontsize=12, weight="bold", color=BLUE)
    ax.plot([1.4, 6.6, 6.6, 1.4, 1.4, 6.6], [7.6, 7.6, 6.9, 6.9, 6.2, 6.2], color=BLUE, lw=4); ax.text(4.0, 5.3, "refrigerant evaporates:\ntakes in heat", ha="center", fontsize=11, color=BLUE)
    ax.add_patch(Rectangle((8.4, 0.8), 1.6, 1.4, fc="#6d6875", ec=INK)); ax.text(9.2, 0.25, "compressor", ha="center", fontsize=10.5)
    for y in np.arange(3.0, 8.6, 0.7): ax.plot([10.6, 12.6], [y, y], color=RED, lw=3)
    ax.plot([12.6, 12.6], [3.0, 8.6], color=RED, lw=3); ax.text(11.6, 9.1, "BACK (warm)", ha="center", fontsize=12, weight="bold", color=RED)
    ax.text(13.6, 5.8, "condenses:\ngives out heat", ha="center", fontsize=11, color=RED, rotation=90)
    ax.plot([6.6, 7.9, 7.9, 8.4], [6.2, 6.2, 1.5, 1.5], color=BLUE, lw=3); ax.plot([10.0, 10.6, 10.6], [1.5, 1.5, 3.0], color=RED, lw=3); ax.plot([10.6, 10.2, 10.2, 7.9, 7.9, 6.6], [8.6, 8.6, 9.7, 9.7, 7.6, 7.6], color="#9b5de5", lw=3)
    arrow(ax, (8.0, 3.6), (8.0, 2.6), c=BLUE, lw=2); arrow(ax, (10.6, 2.0), (10.6, 2.8), c=RED, lw=2); arrow(ax, (9.2, 9.7), (8.4, 9.7), c="#9b5de5", lw=2)
    save(f, "fridge")

def chocolate():
    f, ax = fig(7, 4.4, (0, 14), (0, 8.8))
    ax.add_patch(Ellipse((4.6, 4.8), 8.8, 7.6, fc="#f6f6f6", ec=INK, lw=1.5)); ax.add_patch(Rectangle((1.4, 3.4), 6.4, 2.8, fc="#6b3e26", ec=INK))
    for x in (2.4, 4.6, 6.8): ax.add_patch(Ellipse((x, 4.8), 0.9, 0.8, fc="#a86b45", ec="#3e2214"))
    ax.annotate("", xy=(4.6, 2.7), xytext=(2.4, 2.7), arrowprops=dict(arrowstyle="<->", lw=2, color=RED)); ax.text(3.5, 1.8, "half a wavelength", ha="center", fontsize=11, color=RED)
    xs = np.linspace(9.0, 13.6, 200); ax.plot(xs, 5.0 + 1.0 * np.sin((xs - 9.0) / 2.3 * 2 * math.pi), color=BLUE, lw=2.5)
    ax.annotate("", xy=(11.875, 6.6), xytext=(9.575, 6.6), arrowprops=dict(arrowstyle="<->", lw=1.6, color=MUTED)); ax.text(10.7, 7.0, "one wavelength", ha="center", fontsize=10.5)
    ax.text(11.3, 2.8, "speed =\nfrequency × wavelength", ha="center", fontsize=11.5, weight="bold"); ax.text(4.6, 7.8, "melted spots (turntable removed)", ha="center", fontsize=11)
    save(f, "chocolate")

def gears():
    f, ax = fig(8, 4.2, (0, 17), (0, 8.9))
    ax.plot([4.2, 12.4], [8.0, 5.6], color=INK, lw=3); ax.plot([4.2, 12.4], [0.8, 3.2], color=INK, lw=3)
    gear(ax, 4.2, 4.4, 3.6, 48, "#9aa3ad", hole=0.42); gear(ax, 12.4, 4.4, 1.2, 16, "#9aa3ad", hole=0.3)
    ax.text(4.2, 4.4, "front\n48 teeth", ha="center", va="center", fontsize=12, weight="bold"); ax.text(12.4, 2.6, "back\n16 teeth", ha="center", va="top", fontsize=12, weight="bold")
    ax.text(15.3, 7.6, "gear ratio\n= 48 ÷ 16\n= 3", ha="center", va="top", fontsize=12.5, color=RED, weight="bold")
    ax.text(8.5, 0.05, "One pedal turn: the back wheel turns 3 times", ha="center", fontsize=11.5, color=MUTED)
    save(f, "gears")

def tree(ax, x, y, s, flip=False):
    k = -1 if flip else 1
    ax.add_patch(Rectangle((x - 0.15 * s, y), 0.3 * s, k * 1.2 * s, fc="#8a5a2b")); ax.add_patch(Polygon([[x - 1.0 * s, y + k * 1.0 * s], [x + 1.0 * s, y + k * 1.0 * s], [x, y + k * 3.4 * s]], fc="#2a9d8f"))
def pinhole():
    f, ax = fig(8, 3.6, (0, 18), (0, 8.1))
    tree(ax, 2.2, 1.6, 1.6); ax.add_patch(Rectangle((9.0, 1.2), 5.0, 6.6, fc="#2b2b2b", ec=INK)); ax.add_patch(Rectangle((8.9, 4.3), 0.25, 0.4, fc="white"))
    ax.add_patch(Rectangle((13.5, 1.4), 0.25, 6.2, fc="#f3efe0")); tree(ax, 13.3, 6.42, 1.06, flip=True)
    ax.plot([2.2, 9.0, 13.5], [7.04, 4.5, 2.82], color=Y, lw=2); ax.plot([2.2, 9.0, 13.5], [1.6, 4.5, 6.42], color=Y, lw=2)
    ax.text(9.0, 0.45, "pinhole", ha="center", fontsize=11.5, weight="bold"); ax.text(15.8, 4.5, "screen:\nimage\nupside\ndown", ha="center", va="center", fontsize=11)
    save(f, "pinhole")

def dotcard(ax, x, y, w, h, v, face=True, fs=20):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.3", fc="white" if face else "#2b2d42", ec=INK, lw=1.5))
    if not face: ax.text(x + w / 2, y + h / 2, "0", ha="center", va="center", fontsize=fs, color="white", weight="bold"); return
    cols = {16: 4, 8: 4, 4: 2, 2: 2, 1: 1}[v]; rows = math.ceil(v / cols); dx = w / (cols + 1); dy = (h * 0.62) / (rows + 1)
    for i in range(v): ax.add_patch(Circle((x + dx * (i % cols + 1), y + h * 0.3 + dy * (i // cols + 1)), min(dx, dy) * 0.32, fc=INK))
    ax.text(x + w / 2, y + h * 0.14, str(v), ha="center", va="center", fontsize=fs * 0.8, weight="bold")
def binary():
    f, ax = fig(8, 3.2, (0, 20), (0, 8))
    for i, v in enumerate([16, 8, 4, 2, 1]): dotcard(ax, 0.4 + i * 3.9, 1.8, 3.4, 5.2, v, face=v in (4, 1), fs=18)
    ax.text(10, 0.7, "Showing 5:  0 0 1 0 1   (4 + 1 = 5)", ha="center", fontsize=13, weight="bold")
    save(f, "binary")
def binary_cards():
    f, ax = fig(8, 7.2, (0, 20), (0, 18))
    for i, v in enumerate([16, 8, 4, 2, 1]):
        x = 0.4 + (i % 3) * 6.6; y = 9.4 if i < 3 else 0.6; dotcard(ax, x, y, 6.0, 8.0, v, fs=28)
    save(f, "binary_cards")
def fibre():
    f, ax = fig(8, 2.6, (0, 20), (0, 6.5))
    ax.add_patch(Rectangle((0.5, 1.6), 19, 3.0, fc="#d8f3ff", ec=INK, lw=1.5))
    xs = [0.5]; ys = [3.1]; x, y, d = 0.5, 3.1, 1
    while x < 19.5: x += 1.6; y = 4.5 if d > 0 else 1.7; d = -d; xs.append(min(x, 19.5)); ys.append(y)
    ax.plot(xs, ys, color=RED, lw=2.5)
    ax.text(10, 5.4, "Light reflects off the inside wall again and again (total internal reflection)", ha="center", fontsize=11.5)
    ax.text(10, 0.6, "glass fibre: thinner than a hair", ha="center", fontsize=11, color=MUTED)
    save(f, "fibre")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=Y)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("REVERSE ENGINEERS", "•", "HOW STUFF WORKS", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else (3.7 if t.startswith("R") else 3.3)
    save(f, "hsw_banner", ART, True)
def gridbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for k in range(0, 11): ax.plot([k, k], [0, 10], color=col, lw=1, alpha=a); ax.plot([0, 10], [k, k], color=col, lw=1, alpha=a)
    gear(ax, 5, 5, 3.6, 14, "none", ec=col, lw=2.5, hole=0.3, hc="none"); ax.patches[-1].set_alpha(a * 2.5); ax.patches[-2].set_alpha(a * 2.5)
    gear(ax, 8.6, 8.4, 1.4, 8, "none", ec=col, lw=2, hole=0.3, hc="none"); ax.patches[-1].set_alpha(a * 2.5); ax.patches[-2].set_alpha(a * 2.5)
    save(f, name, ART, True)
def motif(n, draw): f, ax = fig(5, 5); draw(ax); save(f, "hsw_L%02d" % n, ART, True)
def m1(ax):
    ax.add_patch(Polygon([[1.2, 1.6], [2.0, 0.8], [6.4, 5.2], [5.6, 6.0]], fc=Y)); ax.add_patch(Polygon([[5.4, 5.8], [6.2, 5.0], [8.8, 7.6], [8.0, 8.4]], fc=W))
    ax.add_patch(Polygon([[8.0, 8.4], [8.8, 7.6], [9.5, 8.6], [9.0, 9.1]], fc=LB))
    for x, y in [(2.0, 7.6), (3.4, 8.6), (7.6, 2.0)]: ax.add_patch(Circle((x, y), 0.45, fc=O)); ax.plot([x - 0.3, x + 0.3], [y, y], color=BG, lw=3)
def m2(ax):
    ax.add_patch(FancyBboxPatch((2.6, 0.6), 4.8, 8.8, boxstyle="round,pad=0,rounding_size=0.8", fc=W)); ax.add_patch(Rectangle((3.0, 1.6), 4.0, 6.8, fc=BG))
    for r in (0.5, 1.1, 1.7): ax.add_patch(Circle((5, 5), r, fc="none", ec=T, lw=3))
def m3(ax):
    ax.add_patch(Circle((3.6, 5), 2.6, fc=W)); ax.add_patch(Circle((3.6, 5), 1.6, fc=LB)); ax.add_patch(Circle((3.6, 5), 0.6, fc=BG))
    for k in range(3): ax.add_patch(Arc((5.0, 5), 4 + k * 2, 5 + k * 2, theta1=-45, theta2=45, color=Y, lw=5))
def m4(ax):
    ax.add_patch(Rectangle((3.2, 1.0), 3.6, 0.8, fc=LB)); ax.add_patch(Rectangle((4.0, 1.8), 2.0, 5.2, fc=W)); ax.add_patch(Rectangle((4.5, 7.0), 1.0, 0.4, fc=W))
    ax.plot([5, 5, 2.2, 2.2], [7.4, 8.4, 8.4, 1.6], color=O, lw=5); ax.plot([5, 7.8, 7.8], [8.4, 8.4, 1.6], color=O, lw=5)
    ax.add_patch(Arc((5, 9.0), 6, 1.4, theta1=200, theta2=340, color=Y, lw=5))
def m5(ax):
    for k in range(6):
        a = k * math.pi / 3; ax.plot([5, 5 + 4 * math.cos(a)], [5, 5 + 4 * math.sin(a)], color=W, lw=6)
        for s in (2.2, 3.2): bx, by = 5 + s * math.cos(a), 5 + s * math.sin(a); ax.plot([bx, bx + 0.9 * math.cos(a + 0.8)], [by, by + 0.9 * math.sin(a + 0.8)], color=T, lw=4); ax.plot([bx, bx + 0.9 * math.cos(a - 0.8)], [by, by + 0.9 * math.sin(a - 0.8)], color=T, lw=4)
def m6(ax):
    xs = np.linspace(0.5, 9.5, 200); ax.plot(xs, 5 + 2.4 * np.sin(xs * 1.3), color=Y, lw=7); ax.plot(xs, 5 + 1.2 * np.sin(xs * 2.6 + 1), color=T, lw=4, alpha=0.8)
def m7(ax): gear(ax, 4.2, 5.4, 3.6, 16, Y, ec="none", hole=0.35, hc=BG); gear(ax, 8.4, 2.2, 1.5, 8, W, ec="none", hole=0.35, hc=BG)
def m8(ax):
    ax.add_patch(FancyBboxPatch((0.8, 2.2), 8.4, 5.6, boxstyle="round,pad=0,rounding_size=0.8", fc=W)); ax.add_patch(Rectangle((2.0, 7.8), 2.2, 0.9, fc=W))
    ax.add_patch(Circle((5, 5), 2.3, fc=BG)); ax.add_patch(Circle((5, 5), 1.4, fc=LB)); ax.add_patch(Circle((5.5, 5.5), 0.4, fc=W)); ax.add_patch(Circle((8.0, 7.0), 0.35, fc=O))
def m9(ax):
    for i, row in enumerate(["1 0 1", "0 1 1", "1 1 0"]): ax.text(5, 8 - i * 3, row, ha="center", va="center", fontfamily="Anton", fontsize=60, color=[Y, T, W][i])
def m10(ax):
    ax.add_patch(Circle((5, 6.2), 3.0, fc=Y)); ax.add_patch(Rectangle((3.8, 1.8), 2.4, 1.8, fc=W)); ax.add_patch(Rectangle((4.1, 0.8), 1.8, 0.9, fc=LB))
    for k in range(9): a = math.pi * k / 8; ax.plot([5 + 3.4 * math.cos(a), 5 + 4.4 * math.cos(a)], [6.2 + 3.4 * math.sin(a), 6.2 + 4.4 * math.sin(a)], color=O, lw=4)
    xs = np.linspace(4.0, 6.0, 80); ax.plot(xs, 5.2 + 0.35 * np.sin((xs - 4.0) * 3 * math.pi), color=BG, lw=3); ax.plot([4.0, 4.0], [3.6, 5.2], color=BG, lw=3); ax.plot([6.0, 6.0], [3.6, 5.2], color=BG, lw=3)

if __name__ == "__main__":
    system(); touchscreen(); electromagnet(); speaker(); motor(); fridge(); chocolate(); gears(); pinhole(); binary(); binary_cards(); fibre()
    banner(); gridbg("hsw_bg", Y, 0.07, 7); gridbg("hsw_bg2", LB, 0.1, 8)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
