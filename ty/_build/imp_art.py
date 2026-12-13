import math, os, random, numpy as np, matplotlib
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
AM = "#FFB703"; OR = "#FB5607"; VI = "#8E5CF7"; WH = "#FFF8E7"; BG = "#160F29"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)

def refraction():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    ax.add_patch(Rectangle((0, 0), 14, 4, fc="#cfe8f5")); ax.text(0.4, 7.2, "Air", fontsize=13, weight="bold"); ax.text(0.4, 0.5, "Water or glass", fontsize=13, weight="bold")
    ax.plot([2, 7], [8, 4], color="#e63946", lw=3); ax.plot([7, 9.2], [4, 0], color="#e63946", lw=3)
    ax.annotate("", xy=(4.5, 6), xytext=(3.5, 6.8), arrowprops=dict(arrowstyle="->", lw=2.5, color="#e63946")); ax.annotate("", xy=(8.3, 1.6), xytext=(7.8, 2.5), arrowprops=dict(arrowstyle="->", lw=2.5, color="#e63946"))
    ax.plot([7, 7], [7.5, 0.5], color=MUTED, lw=1.2, ls="--"); ax.text(7.3, 7.2, "normal", fontsize=10.5, color=MUTED)
    ax.text(7.5, 3.4, "boundary:\nlight bends", fontsize=12, weight="bold", color="#173a24")
    ax.plot([11.2, 12.4], [7.5, 4], color="#e9a23b", lw=6); ax.plot([12.4, 13.8], [4, 2.4], color="#e9a23b", lw=6); ax.text(10.4, 1.4, "pencil looks\n'bent'", fontsize=10.5)
    save(f, "refraction")

def magnets():
    f, ax = fig(8, 3.6, (0, 20), (0, 9))
    def bar(x, y, l, r):
        ax.add_patch(Rectangle((x, y), 2.2, 1.2, fc="#e63946" if l == "N" else "#457b9d")); ax.add_patch(Rectangle((x + 2.2, y), 2.2, 1.2, fc="#457b9d" if l == "N" else "#e63946"))
        ax.text(x + 1.1, y + 0.6, l, ha="center", va="center", color="white", fontsize=14, weight="bold"); ax.text(x + 3.3, y + 0.6, r, ha="center", va="center", color="white", fontsize=14, weight="bold")
    bar(0.5, 6.4, "S", "N"); bar(5.5, 6.4, "S", "N"); ax.text(5, 8.2, "attract", ha="center", fontsize=12, weight="bold", color="#2a9d8f")
    bar(0.5, 2.4, "S", "N"); bar(6.5, 2.4, "N", "S"); ax.text(5.5, 4.2, "repel", ha="center", fontsize=12, weight="bold", color="#e63946")
    ax.annotate("", xy=(4.7, 7.0), xytext=(5.3, 7.0), arrowprops=dict(arrowstyle="<->", lw=2, color="#2a9d8f"))
    ax.annotate("", xy=(5.3, 3.0), xytext=(4.7, 3.0), arrowprops=dict(arrowstyle="<->", lw=2, color="#e63946"))
    ax.plot([15.5, 15.5], [0.5, 8.6], color="#8a6d12", lw=5)
    for y in (0.8, 2.0, 3.7, 5.9): ax.add_patch(Rectangle((14, y), 3, 0.7, fc="#6d6875", ec="white", lw=1))
    ax.text(17.6, 4.4, "ring magnets\nfloating on\na pencil", fontsize=11)
    save(f, "magnets")

def oobleck():
    f, ax = fig(8, 3.4, (0, 20), (0, 8.5)); random.seed(4)
    for x0, title, tight in [(0.5, "Push slowly: grains slide past, it flows", False), (10.5, "Push fast: grains jam, it acts solid", True)]:
        ax.add_patch(Rectangle((x0, 0.5), 9, 6, fc="#cfe8f5", ec=INK, lw=1.5))
        for i in range(48):
            if tight: x, y = x0 + 1.5 + (i % 8) * 0.85, 0.9 + (i // 8) * 0.8
            else: x, y = x0 + random.uniform(0.6, 8.4), random.uniform(0.9, 6.0)
            ax.add_patch(Circle((x, y), 0.33, fc="#f1e5c7", ec="#8a6d12", lw=1))
        ax.text(x0 + 4.5, 7.4, title, ha="center", fontsize=12, weight="bold")
    save(f, "oobleck")

def lighttime():
    f, ax = fig(8, 3, (0, 20), (0, 7.5))
    ax.plot([1, 19], [3, 3], color=INK, lw=3)
    for x, lab, t, c in [(1.5, "Earth", "now", "#2a9d8f"), (5.5, "Moon", "1.3 seconds ago", "#9aa3ad"), (10.5, "Sun", "about 8 minutes ago", "#e9a23b"), (17.5, "Nearest star", "over 4 years ago", "#e63946")]:
        ax.add_patch(Circle((x, 3), 0.7, fc=c)); ax.text(x, 4.3, lab, ha="center", fontsize=13, weight="bold"); ax.text(x, 1.4, t, ha="center", fontsize=11.5)
    ax.text(10, 6.4, "What you see, and when the light left it (not to scale)", ha="center", fontsize=12, color=MUTED)
    save(f, "lighttime")

def terminal():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    for x, (up, down, lab) in zip([2, 7, 12], [(0.4, 2.6, "Just dropped:\nspeeding up"), (1.5, 2.6, "Faster:\nmore air resistance"), (2.6, 2.6, "Balanced:\nterminal velocity")]):
        ax.add_patch(Polygon([[x - 0.9, 4.6], [x + 0.9, 4.6], [x + 0.6, 3.8], [x - 0.6, 3.8]], fc="#f4a261", ec=INK))
        ax.annotate("", xy=(x, 3.6 - down), xytext=(x, 3.6), arrowprops=dict(arrowstyle="->", lw=3, color="#457b9d"))
        ax.annotate("", xy=(x, 4.8 + up), xytext=(x, 4.8), arrowprops=dict(arrowstyle="->", lw=3, color="#e63946"))
        ax.text(x, 0.1, lab, ha="center", fontsize=10.5)
    ax.text(0.2, 7.5, "air resistance", fontsize=11, color="#e63946", weight="bold"); ax.text(0.2, 6.9, "weight", fontsize=11, color="#457b9d", weight="bold")
    save(f, "terminal")

def firetriangle():
    f, ax = fig(5, 4.6, (0, 10), (0, 9.2))
    ax.add_patch(Polygon([[5, 8.6], [0.6, 1.0], [9.4, 1.0]], fc="none", ec="#e63946", lw=8))
    ax.text(2.0, 5.2, "HEAT", fontsize=17, weight="bold", rotation=60, ha="center", color="#e63946"); ax.text(8.0, 5.2, "OXYGEN", fontsize=17, weight="bold", rotation=-60, ha="center", color="#457b9d")
    ax.text(5, 0.1, "FUEL", fontsize=17, weight="bold", ha="center", color="#8a6d12")
    ax.add_patch(Ellipse((5, 3.6), 2.0, 3.0, fc="#f4a261")); ax.add_patch(Ellipse((5, 3.2), 1.1, 1.8, fc="#e9c46a"))
    save(f, "firetriangle")

def eeg():
    f, ax = fig(7, 3.6, (0, 14), (0, 7.2))
    ax.add_patch(Ellipse((3.2, 3.6), 5.2, 6.0, fc="#f1e5c7", ec=INK, lw=2))
    for (x, y) in [(1.6, 5.4), (3.2, 6.3), (4.8, 5.4), (1.2, 3.6), (5.2, 3.6), (3.2, 4.6)]: ax.add_patch(Circle((x, y), 0.28, fc="#457b9d"))
    t = np.linspace(0, 6, 400)
    for k, c in enumerate(["#e63946", "#2a9d8f", "#457b9d"]):
        ax.plot(7 + t, 5.6 - k * 1.8 + 0.4 * np.sin(t * (4 + 3 * k)) * np.cos(t * 1.3), color=c, lw=2)
    ax.text(10, 0.2, "EEG traces: patterns of electrical activity", ha="center", fontsize=11.5)
    save(f, "eeg")

def toast():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    ax.add_patch(Rectangle((0.3, 5.0), 6, 0.4, fc="#8a6d12")); ax.add_patch(Rectangle((0.8, 0.5), 0.4, 4.5, fc="#8a6d12")); ax.plot([0, 14], [0.5, 0.5], color=INK, lw=2)
    for i, (x, y, a) in enumerate([(5.6, 5.6, 0), (6.9, 5.1, -40), (7.9, 3.8, -90), (8.6, 2.3, -140), (9.0, 0.8, -180)]):
        ax.add_patch(Rectangle((x - 0.8, y - 0.12), 1.6, 0.24, angle=a, rotation_point="center", fc="#e9c46a", ec=INK, lw=1))
        r = math.radians(a + 90); ax.add_patch(Circle((x + 0.22 * math.cos(r), y + 0.22 * math.sin(r)), 0.11, fc="#e63946"))
    ax.text(10.4, 4.2, "about half a turn\nbefore it lands", fontsize=12, weight="bold"); ax.text(3.0, 6.0, "butter (red) side up", fontsize=11, color="#e63946")
    save(f, "toast")

def postcard():
    f, ax = fig(7, 3.6, (0, 14), (0, 7.2))
    ax.add_patch(Rectangle((1, 1.2), 12, 4.4, fc="white", ec=INK, lw=2)); ax.plot([1, 13], [1.2, 1.2], color=MUTED, lw=3, ls="--")
    ax.text(13.2, 1.0, "fold", fontsize=11, color=MUTED); ax.text(13.2, 5.4, "open\nedges", fontsize=11, color=MUTED)
    xs = np.linspace(1.6, 12.4, 15)
    for i, x in enumerate(xs):
        if i % 2 == 0: ax.plot([x, x], [1.2, 5.0], color="#e63946", lw=2.2)
        else: ax.plot([x, x], [5.6, 1.8], color="#e63946", lw=2.2)
    ax.plot([xs[0], xs[-1]], [1.2, 1.2], color="#e63946", lw=3.5)
    ax.text(7, 6.4, "The card, folded in half (fold at the bottom)", ha="center", fontsize=12, weight="bold")
    ax.text(7, 0.2, "Red: cut. Alternate cuts from the fold and from the open edges. Then cut along the fold from the first cut to the last.", ha="center", fontsize=9.5)
    save(f, "postcard")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=AM)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("IMPOSSIBLE?", "•", "TEST IT", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else 2.4
    save(f, "imp_banner", ART, True)
def starbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for _ in range(60):
        x, y, s = random.uniform(0, 10), random.uniform(0, 10), random.uniform(0.04, 0.16); ax.add_patch(Circle((x, y), s, fc=col, alpha=a * 2))
    for k in range(5): ax.add_patch(Circle((5, 5), 1 + k * 1.1, fc="none", ec=col, lw=2, alpha=a))
    save(f, name, ART, True)
def motif(n, draw):
    f, ax = fig(5, 5); draw(ax); save(f, "imp_L%02d" % n, ART, True)
def m1(ax):
    ax.text(5, 4.6, "?", fontfamily="Anton", fontsize=180, ha="center", va="center", color=AM); ax.add_patch(Circle((2, 8), 0.5, fc=OR)); ax.add_patch(Circle((8.4, 2.2), 0.7, fc=VI))
def m2(ax):
    ax.add_patch(Polygon([[3, 9], [7, 9], [6.4, 1], [3.6, 1]], fc="none", ec=WH, lw=6, ls="--")); ax.add_patch(Rectangle((3.4, 1.2), 3.2, 4.0, fc=AM, alpha=0.6))
def m3(ax):
    ax.add_patch(Circle((5, 6.4), 1.6, fc=AM)); ax.plot([5, 5], [0.6, 4.2], color=WH, lw=6)
    for y in (1.0, 2.2, 3.4): ax.add_patch(Rectangle((3.4, y), 3.2, 0.6, fc=VI))
    for dx in (-2.8, 2.8): ax.plot([5 + dx, 5 + dx * 0.8], [5.2, 7.6], color=OR, lw=4, ls=":")
def m4(ax):
    xs = np.linspace(0.5, 9.5, 100); ax.fill_between(xs, 0.5, 3.4 + 0.3 * np.sin(xs * 2), color=AM, alpha=0.8)
    ax.add_patch(Ellipse((3.6, 4.4), 1.4, 2.4, fc=WH)); ax.add_patch(Ellipse((6.4, 6.2), 1.4, 2.4, fc=WH))
def m5(ax):
    ax.add_patch(Circle((5, 5), 4.0, fc="none", ec=AM, lw=8)); ax.plot([5, 5], [5, 8], color=WH, lw=6); ax.plot([5, 2.8], [5, 4.0], color=OR, lw=6)
    for k in range(12): a = k * math.pi / 6; ax.plot([5 + 3.3 * math.cos(a), 5 + 3.7 * math.cos(a)], [5 + 3.3 * math.sin(a), 5 + 3.7 * math.sin(a)], color=AM, lw=3)
    ax.annotate("", xy=(1.0, 8.4), xytext=(2.6, 9.6), arrowprops=dict(arrowstyle="->", lw=5, color=VI))
def m6(ax):
    ax.add_patch(Polygon([[5, 9.2], [2, 6.4], [3.4, 6.4], [3.4, 2.0], [6.6, 2.0], [6.6, 6.4], [8, 6.4]], fc=OR)); ax.text(5, 4.0, "!", fontfamily="Anton", fontsize=70, ha="center", va="center", color=BG)
    for x in (1.0, 9.0): ax.plot([x, x], [1, 4], color=WH, lw=4)
def m7(ax):
    ax.add_patch(Ellipse((5, 5.2), 4.0, 6.4, fc=OR)); ax.add_patch(Ellipse((5, 4.4), 2.4, 4.0, fc=AM)); ax.add_patch(Ellipse((5, 3.8), 1.0, 2.0, fc=WH))
def m8(ax):
    ax.add_patch(Ellipse((5, 5.6), 5.2, 6.4, fc="none", ec=VI, lw=8)); ax.add_patch(Circle((5, 6.0), 1.3, fc=AM)); ax.add_patch(Circle((5, 6.0), 0.5, fc=BG))
    for k in range(7): a = math.pi * k / 6; ax.plot([5 + 1.8 * math.cos(a), 5 + 2.6 * math.cos(a)], [6 + 1.8 * math.sin(a), 6 + 2.6 * math.sin(a)], color=WH, lw=4)
def m9(ax):
    ax.add_patch(FancyBboxPatch((2, 2.5), 6, 5.4, boxstyle="round,pad=0,rounding_size=1.4", fc=AM, ec="none")); ax.add_patch(FancyBboxPatch((3.0, 3.4), 4, 3.6, boxstyle="round,pad=0,rounding_size=0.8", fc="#FFD670"))
    ax.add_patch(Rectangle((3.6, 4.6), 2.8, 1.0, fc=WH))
def m10(ax):
    ax.add_patch(Circle((5, 6.2), 2.6, fc=AM)); ax.add_patch(Rectangle((4.0, 2.4), 2.0, 1.4, fc=WH)); ax.add_patch(Rectangle((4.2, 1.4), 1.6, 0.9, fc=OR))
    for k in range(9): a = math.pi * k / 8; ax.plot([5 + 3.0 * math.cos(a), 5 + 4.0 * math.cos(a)], [6.2 + 3.0 * math.sin(a), 6.2 + 4.0 * math.sin(a)], color=VI, lw=4)

if __name__ == "__main__":
    refraction(); magnets(); oobleck(); lighttime(); terminal(); firetriangle(); eeg(); toast(); postcard()
    banner(); starbg("imp_bg", AM, 0.08, 1); starbg("imp_bg2", VI, 0.12, 2)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
