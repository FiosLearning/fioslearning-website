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
Y = "#FEE715"; R = "#FF5A5F"; T = "#00C2A8"; W = "#F4F7F5"; BG = "#101820"

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)
def box(ax, x, y, w, h, fc, ec=INK, lw=1.5, r=0.4): ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%f" % r, fc=fc, ec=ec, lw=lw))

def ad_tricks():
    f, ax = fig(8, 4.4, (0, 20), (0, 11))
    box(ax, 0.5, 0.6, 12.5, 9.8, "#fff8d6")
    ax.text(6.75, 8.9, "GlowGuard Face Cream", ha="center", fontsize=17, weight="bold")
    ax.text(6.75, 6.9, "Clinically proven to reduce\nwrinkles by up to 60%!*", ha="center", va="center", fontsize=15)
    ax.text(6.75, 4.4, "“I look 10 years younger!” – a celebrity", ha="center", fontsize=12, style="italic")
    ax.text(6.75, 1.3, "*In a study of 12 women over 2 weeks.", ha="center", fontsize=8, color=MUTED)
    for (x, y), (tx, ty), lab in [((5.4, 7.6), (16.6, 9.2), "science-y words"), ((9.0, 6.2), (16.6, 6.9), "weasel words: 'up to'"), ((10.6, 4.4), (16.6, 4.4), "testimonial"), ((10.4, 1.3), (16.6, 1.8), "small print:\ntiny sample")]:
        ax.annotate("", xy=(x, y), xytext=(tx - 2.4, ty), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6)); ax.text(tx, ty, lab, ha="center", va="center", fontsize=11.5, color=RED, weight="bold")
    ax.text(6.75, 10.1, "(an invented advert)", ha="center", fontsize=8.5, color=MUTED)
    save(f, "ad_tricks")

def variables():
    f, ax = fig(8, 3.2, (0, 24), (0, 9.6))
    for i, (h, d, c) in enumerate([("INDEPENDENT", "what you change\n(brand of towel)", "#ffe8a3"), ("DEPENDENT", "what you measure\n(water absorbed, ml)", "#c8f0d8"), ("CONTROLLED", "what stays the same\n(size, time, water)", "#d6e4f0")]):
        x = 0.5 + i * 8; box(ax, x, 1.4, 7, 6.6, c); ax.text(x + 3.5, 6.4, h, ha="center", fontsize=14, weight="bold"); ax.text(x + 3.5, 3.8, d, ha="center", va="center", fontsize=12.5)
    save(f, "variables")

def detergent():
    f, ax = fig(8, 4, (0, 20), (0, 10))
    ax.add_patch(Rectangle((0, 0), 20, 5.2, fc="#dbeffa")); ax.text(0.4, 0.4, "water", fontsize=12, color=BLUE)
    ax.add_patch(Ellipse((10, 5.2), 8, 3.2, fc="#f6d365", ec="#b58b00", lw=1.5)); ax.text(10, 5.6, "grease", ha="center", fontsize=13, weight="bold", color="#7a5c00")
    for k in range(9):
        a = math.pi + (k + 0.5) * math.pi / 9; hx, hy = 10 + 6.2 * math.cos(a), 5.2 + 3.6 * math.sin(a); tx, ty = 10 + 3.4 * math.cos(a), 5.2 + 1.5 * math.sin(a)
        ax.plot([hx, tx], [hy, ty], color=INK, lw=2); ax.add_patch(Circle((hx, hy), 0.42, fc=RED, ec=INK, zorder=3))
    ax.add_patch(Circle((16.8, 8.6), 0.42, fc=RED, ec=INK)); ax.plot([17.2, 19.4], [8.6, 8.6], color=INK, lw=2)
    ax.text(16.8, 9.5, "head: loves water", ha="center", fontsize=11); ax.text(18.3, 7.7, "tail: loves grease", ha="center", fontsize=11)
    ax.text(3.2, 8.6, "One detergent molecule →", fontsize=11, color=MUTED)
    save(f, "detergent")

def uv_spectrum():
    f, ax = fig(8, 2.8, (0, 24), (0, 8.4))
    ax.add_patch(Rectangle((1, 3.2), 5, 2.2, fc="#7b2cbf")); ax.text(3.5, 4.3, "UVB", ha="center", va="center", fontsize=15, weight="bold", color="white")
    ax.add_patch(Rectangle((6, 3.2), 6, 2.2, fc="#9d4edd")); ax.text(9, 4.3, "UVA", ha="center", va="center", fontsize=15, weight="bold", color="white")
    cols = plt.cm.turbo(np.linspace(0.05, 0.95, 200)); ax.imshow(cols[None, :, :], extent=(12, 23, 3.2, 5.4), aspect="auto")
    ax.text(17.5, 4.3, "visible light", ha="center", va="center", fontsize=13, weight="bold", color="white")
    ax.text(3.5, 2.3, "burns skin", ha="center", fontsize=11.5); ax.text(9, 2.3, "ages skin, through\nglass and cloud", ha="center", va="top", fontsize=11.5)
    ax.annotate("", xy=(23, 6.6), xytext=(1, 6.6), arrowprops=dict(arrowstyle="->", color=MUTED)); ax.text(12, 7.1, "longer wavelength, less energy →", ha="center", fontsize=10.5, color=MUTED)
    save(f, "uv_spectrum")

def nutrition_label():
    f, ax = fig(5, 4.6, (0, 10), (0, 9.2))
    ax.add_patch(Rectangle((0.5, 0.4), 9, 8.4, fc="white", ec=INK, lw=2)); ax.text(5, 8.1, "Nutrition per 100 ml", ha="center", fontsize=13, weight="bold")
    rows = [("Energy", "180 kJ / 43 kcal"), ("Fat", "0 g"), ("Carbohydrate", "10.6 g"), ("  of which sugars", "10.6 g"), ("Protein", "0 g"), ("Salt", "0 g")]
    for i, (a, b) in enumerate(rows):
        y = 7.0 - i * 1.05; ax.plot([0.5, 9.5], [y + 0.55, y + 0.55], color=INK, lw=0.8)
        hl = "sugars" in a
        if hl: ax.add_patch(Rectangle((0.55, y - 0.48), 8.9, 1.02, fc="#fff3a0"))
        ax.text(0.9, y, a, va="center", fontsize=12, weight="bold" if hl else "normal"); ax.text(9.1, y, b, va="center", ha="right", fontsize=12, weight="bold" if hl else "normal")
    ax.text(5, 0.75, "FizzPop Cola (invented) · 500 ml", ha="center", fontsize=10, color=MUTED)
    save(f, "nutrition_label")

def hard_water():
    f, ax = fig(7, 3.4, (0, 20), (0, 9.7))
    for i, (lab, foam, sc) in enumerate([("soft water", 3.0, 3), ("hard water", 0.7, 12)]):
        x = 2 + i * 9; ax.add_patch(Rectangle((x, 1.2), 3, 5.4, fc="#dbeffa", ec=INK, lw=1.5)); ax.add_patch(Rectangle((x, 6.6 - 0.01), 3, 0.01, fc=INK))
        for k in range(int(foam * 10)): ax.add_patch(Circle((x + random.uniform(0.2, 2.8), 4.6 + random.uniform(0, foam)), 0.22, fc="white", ec=MUTED, lw=0.6))
        for k in range(sc): ax.add_patch(Circle((x + random.uniform(0.3, 2.7), random.uniform(1.4, 3.0)), 0.09, fc="#9a8c74"))
        ax.text(x + 1.5, 0.4, lab, ha="center", fontsize=12, weight="bold")
    ax.text(5.6, 8.4, "lots of lather", fontsize=11); ax.text(14.6, 8.4, "little lather, more scum", fontsize=11)
    save(f, "hard_water")

def conductivity():
    f, ax = fig(6, 4.2, (0, 14), (0, 9.8))
    ax.add_patch(Polygon([[4.0, 0.6], [10.0, 0.6], [10.4, 4.6], [3.6, 4.6]], fc="#cfe8ff", ec=INK, lw=1.5)); ax.text(7, 1.4, "liquid", ha="center", fontsize=11)
    ax.add_patch(Rectangle((5.2, 1.8), 0.35, 4.6, fc="#9aa3ad", ec=INK)); ax.add_patch(Rectangle((8.45, 1.8), 0.35, 4.6, fc="#9aa3ad", ec=INK))
    ax.plot([5.37, 5.37, 2.0, 2.0, 4.6], [6.4, 7.2, 7.2, 8.6, 8.6], color=INK, lw=2); ax.plot([10.4, 12.4, 12.4, 8.62, 8.62], [8.6, 8.6, 7.2, 7.2, 6.4], color=INK, lw=2)
    ax.add_patch(Rectangle((4.6, 8.1), 2.6, 1.0, fc="#2b2b2b")); ax.text(5.9, 8.6, "2 × AA", ha="center", va="center", color="white", fontsize=9)
    ax.plot([7.2, 9.6], [8.6, 8.6], color=INK, lw=2); ax.add_patch(Polygon([[9.6, 8.2], [9.6, 9.0], [10.4, 8.6]], fc=RED, ec=INK)); ax.plot([10.4, 10.4], [8.2, 9.0], color=INK, lw=2)
    ax.text(10.0, 9.3, "LED", ha="center", fontsize=10)
    ax.text(12.6, 4.5, "probes", ha="center", fontsize=10.5); ax.annotate("", xy=(8.9, 4.8), xytext=(12.0, 4.7), arrowprops=dict(arrowstyle="-|>", color=MUTED))
    save(f, "conductivity")

def truncated_axis():
    f = plt.figure(figsize=(8, 3.4))
    for i, (lo, t) in enumerate([(80, "Advert: axis starts at 80"), (0, "Honest: axis starts at 0")]):
        ax = f.add_axes([0.08 + i * 0.5, 0.18, 0.38, 0.66]); ax.bar(["BrightSmile", "Ordinary"], [85, 82], color=[R, "#9aa3ad"], width=0.6); ax.set_ylim(lo, 86 if lo else 100)
        ax.set_title(t, fontsize=12, weight="bold"); ax.set_ylabel("Whiteness score", fontsize=10); ax.spines[["top", "right"]].set_visible(False)
    f.savefig(IMG + "truncated_axis.png", dpi=200, facecolor="white"); plt.close(f)

def net_weight():
    f, ax = fig(7, 3.2, (0, 21), (0, 9.6))
    ax.add_patch(Rectangle((0.6, 1.0), 5.6, 1.0, fc="#cfd8dc", ec=INK)); ax.add_patch(FancyBboxPatch((1.6, 2.0), 3.6, 5.2, boxstyle="round,pad=0,rounding_size=0.5", fc="#ffd9a8", ec=INK)); ax.text(3.4, 4.6, "PASTA\n500 g ℮", ha="center", va="center", fontsize=12, weight="bold")
    ax.text(3.4, 0.3, "gross: 507 g", ha="center", fontsize=12)
    ax.text(7.6, 4.6, "−", fontsize=30, ha="center", va="center")
    ax.add_patch(Rectangle((9.0, 1.0), 5.6, 1.0, fc="#cfd8dc", ec=INK)); ax.add_patch(Polygon([[10.2, 2.0], [13.4, 2.0], [13.0, 4.2], [10.6, 4.2]], fc="#ffe9cc", ec=INK)); ax.text(11.8, 0.3, "empty bag: 6 g", ha="center", fontsize=12)
    ax.text(15.8, 4.6, "=", fontsize=30, ha="center", va="center"); ax.text(18.6, 4.6, "net:\n501 g", ha="center", va="center", fontsize=17, weight="bold", color=GREEN)
    save(f, "net_weight")

def verdict_cards():
    f, ax = fig(8, 10.4, (0, 20), (0, 26))
    for i, (t, c, s) in enumerate([("BACKED BY\nEVIDENCE", "#2a9d8f", "The tests support the claim."), ("NOT\nPROVEN", "#e9c46a", "Not enough evidence either way."), ("MISLEADING", "#e63946", "The claim is false or tricks people.")]):
        y = 17.8 - i * 8.6; ax.add_patch(Rectangle((0.6, y), 18.8, 7.6, fc=c, ec=INK, lw=1.5, ls="--")); ax.text(10, y + 4.4, t, ha="center", va="center", fontsize=40, fontfamily="Anton", color="white" if i != 1 else INK, linespacing=1.0)
        ax.text(10, y + 0.9, s, ha="center", fontsize=13, color="white" if i != 1 else INK)
    save(f, "verdict_cards")

def uv_test_card():
    f, ax = fig(8, 5.4, (0, 20), (0, 13.5))
    labs = ["Control\n(nothing)", "Moisturiser\n(SPF 0)", "SPF 15", "SPF 30", "SPF 50"]
    for i, l in enumerate(labs):
        x = 2 + i * 4; ax.add_patch(Circle((x, 9.6), 1.4, fc="none", ec=INK, lw=1.5, ls="--")); ax.text(x, 7.2, l, ha="center", va="top", fontsize=11)
    ax.text(10, 12.7, "Sun creams: put one bead in each circle", ha="center", fontsize=12, weight="bold")
    ax.text(10, 4.6, "Colour score", ha="center", fontsize=12, weight="bold")
    for i, c in enumerate(["#ffffff", "#f1dff5", "#d8a8e6", "#b26acf", "#7b2cbf"]):
        x = 2 + i * 4; ax.add_patch(Circle((x, 2.6), 1.0, fc=c, ec=INK, lw=1.2)); ax.text(x, 0.8, str(i), ha="center", fontsize=14, weight="bold")
    save(f, "uv_test_card")

def graph_cards():
    # page 1: cards 1 to 3
    f = plt.figure(figsize=(8, 10.6))
    ax = f.add_axes([0.12, 0.73, 0.76, 0.22]); ax.bar(["BrightSmile", "Ordinary paste"], [85, 82], color=[R, "#9aa3ad"], width=0.55); ax.set_ylim(80, 86); ax.set_ylabel("Whiteness score")
    ax.set_title("CARD 1  ·  'BrightSmile: WAY whiter teeth!'", fontsize=13, weight="bold", loc="left"); ax.spines[["top", "right"]].set_visible(False)
    ax2 = f.add_axes([0.05, 0.38, 0.9, 0.27]); ax2.set_xlim(0, 20); ax2.set_ylim(0, 10); ax2.axis("off"); ax2.set_aspect("equal")
    ax2.text(0, 9.6, "CARD 2  ·  'FizzPop sales DOUBLED!'", fontsize=13, weight="bold")
    def bottle(x, y, s, c):
        ax2.add_patch(FancyBboxPatch((x, y), 2 * s, 4.2 * s, boxstyle="round,pad=0,rounding_size=%f" % (0.4 * s), fc=c, ec=INK)); ax2.add_patch(Rectangle((x + 0.65 * s, y + 4.2 * s), 0.7 * s, 0.9 * s, fc=c, ec=INK))
    bottle(3.4, 0.9, 0.8, "#e9a23b"); bottle(10.5, 0.9, 1.6, "#e9a23b"); ax2.text(4.2, 0.2, "2024: 1 million", ha="center", fontsize=11); ax2.text(12.2, 0.2, "2025: 2 million", ha="center", fontsize=11)
    ax3 = f.add_axes([0.12, 0.06, 0.5, 0.22]); m = ["Oct", "Nov", "Dec"]; ax3.plot(m, [42, 47, 55], marker="o", color=GREEN, lw=3); ax3.set_ylim(40, 56); ax3.set_ylabel("Sales (thousands)")
    ax3.set_title("CARD 3  ·  'Sales are SOARING!'", fontsize=13, weight="bold", loc="left"); ax3.spines[["top", "right"]].set_visible(False)
    f.text(0.66, 0.24, "Full year (small print):", fontsize=9.5, weight="bold")
    full = [("Jan", 90), ("Feb", 86), ("Mar", 81), ("Apr", 77), ("May", 70), ("Jun", 66), ("Jul", 60), ("Aug", 55), ("Sep", 49), ("Oct", 42), ("Nov", 47), ("Dec", 55)]
    for i, (a, b) in enumerate(full): f.text(0.66 + (i // 6) * 0.15, 0.215 - (i % 6) * 0.025, "%s: %d" % (a, b), fontsize=9)
    f.savefig(IMG + "graph_cards_1.png", dpi=200, facecolor="white"); plt.close(f)
    # page 2: cards 4 and 5
    f = plt.figure(figsize=(8, 8))
    ax = f.add_axes([0.05, 0.55, 0.9, 0.4]); ax.set_xlim(0, 20); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(0, 9.5, "CARD 4  ·  'CleanCat Litter'", fontsize=13, weight="bold")
    ax.text(10, 5.6, "9 out of 10\ncats prefer it!*", ha="center", va="center", fontsize=30, fontfamily="Anton", color=R, linespacing=1.0)
    ax.text(10, 1.4, "*10 cats owned by CleanCat staff were offered CleanCat or no litter.", ha="center", fontsize=9, color=MUTED)
    ax2 = f.add_axes([0.12, 0.08, 0.76, 0.36]); months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    ice = [5, 6, 9, 14, 22, 30, 34, 31, 20, 11, 7, 6]; burn = [1, 1, 3, 6, 11, 16, 18, 15, 8, 3, 1, 1]
    ax2.plot(months, ice, marker="o", color="#e9a23b", lw=2.5, label="Ice cream sales"); ax2.plot(months, burn, marker="s", color=R, lw=2.5, label="Sunburn cases"); ax2.legend(fontsize=9, frameon=False)
    ax2.set_title("CARD 5  ·  'Ice cream CAUSES sunburn!'", fontsize=13, weight="bold", loc="left"); ax2.spines[["top", "right"]].set_visible(False); ax2.set_yticks([]); ax2.tick_params(axis="x", labelsize=8)
    f.savefig(IMG + "graph_cards_2.png", dpi=200, facecolor="white"); plt.close(f)

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=Y)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("AD BUSTERS", "•", "WHERE'S THE EVIDENCE?", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else (2.2 if t.startswith("A") else 4.3)
    save(f, "con_banner", ART, True)
def patbg(name, col, a, seed):
    random.seed(seed); f, ax = fig(8, 8)
    for _ in range(14):
        x, y = random.uniform(0.5, 9.5), random.uniform(0.5, 9.5); ax.add_patch(Polygon([[x, y], [x + 1.2, y], [x + 1.6, y + 0.5], [x + 1.2, y + 1.0], [x, y + 1.0]], fc="none", ec=col, lw=1.5, alpha=a)); ax.add_patch(Circle((x + 1.25, y + 0.5), 0.12, fc="none", ec=col, alpha=a))
    for k in range(10): ax.text(random.uniform(0, 9.5), random.uniform(0, 9.8), random.choice(["*", "UP TO", "99.9%", "SALE", "€", "NEW!"]), fontsize=14, color=col, alpha=a)
    save(f, name, ART, True)
def motif(n, draw): f, ax = fig(5, 5); draw(ax); save(f, "con_L%02d" % n, ART, True)
def m1(ax):
    ax.add_patch(Polygon([[1.0, 3.0], [3.0, 3.0], [7.6, 6.2], [7.6, 0.2], [3.0, 3.0 - 0.01]], fc=Y)); ax.add_patch(Rectangle((1.0, 2.0), 2.0, 2.4, fc=Y)); ax.add_patch(Rectangle((1.6, 0.4), 0.9, 2.0, fc=W))
    for k in range(3): ax.add_patch(Arc((7.6, 3.2), 2.2 + k * 1.6, 3.2 + k * 1.6, theta1=-40, theta2=40, color=R, lw=4))
    ax.text(5.2, 8.0, "*", fontsize=60, color=W, ha="center", va="center")
def m2(ax):
    for i, hgt in enumerate([4.5, 7.5, 5.8]): ax.add_patch(Rectangle((1.4 + i * 2.6, 1.0), 2.0, hgt, fc=[T, Y, W][i]))
    ax.plot([0.8, 9.2], [1.0, 1.0], color=W, lw=4)
def m3(ax):
    for k in range(9): ax.add_patch(Circle((random.uniform(1.5, 8.5), random.uniform(3.5, 9)), random.uniform(0.4, 1.3), fc="none", ec=W, lw=3))
    ax.add_patch(FancyBboxPatch((3.4, 0.4), 3.2, 4.6, boxstyle="round,pad=0,rounding_size=0.6", fc=T)); ax.add_patch(Rectangle((4.4, 5.0), 1.2, 1.0, fc=Y))
def m4(ax):
    ax.add_patch(Circle((5, 6.2), 2.0, fc=Y))
    for k in range(12): a = 2 * math.pi * k / 12; ax.plot([5 + 2.6 * math.cos(a), 5 + 3.6 * math.cos(a)], [6.2 + 2.6 * math.sin(a), 6.2 + 3.6 * math.sin(a)], color=Y, lw=4)
    ax.add_patch(Rectangle((1.5, 0.8), 3.0, 1.4, fc=BG, ec=W, lw=3)); ax.add_patch(Rectangle((5.5, 0.8), 3.0, 1.4, fc=BG, ec=W, lw=3)); ax.plot([4.5, 5.5], [1.6, 1.6], color=W, lw=3)
def m5(ax):
    for i in range(3): ax.add_patch(Rectangle((1.2 + i * 2.8, 1.0 + i * 0.0), 2.2, 2.2, fc=W, ec=BG, lw=1)); ax.add_patch(Rectangle((2.6 + i * 2.8 - 1.4, 3.4), 2.2, 2.2, fc=W, ec=BG, lw=1)) if i < 2 else None
    ax.add_patch(Rectangle((3.3, 5.8), 2.2, 2.2, fc=W, ec=BG, lw=1)); ax.add_patch(Ellipse((7.4, 8.2), 2.4, 1.2, fc=Y)); ax.plot([7.4, 7.4], [4.5, 7.6], color=Y, lw=5)
def m6(ax):
    ax.add_patch(Polygon([[5, 9.6], [8.2, 4.6], [8.2, 4.4], [1.8, 4.4], [1.8, 4.6]], fc=T)); ax.add_patch(Ellipse((5, 4.4), 6.4, 6.4, fc=T))
    ax.add_patch(Ellipse((3.8, 4.4), 1.2, 2.0, fc=W, alpha=0.6))
def m7(ax):
    ax.add_patch(FancyBboxPatch((2.8, 0.8), 4.4, 8.0, boxstyle="round,pad=0,rounding_size=0.8", fc=W)); ax.add_patch(Rectangle((2.8, 3.0), 4.4, 3.4, fc=R))
    ax.add_patch(Polygon([[5.6, 6.0], [4.0, 4.6], [5.0, 4.6], [4.4, 3.4], [6.0, 5.0], [5.0, 5.0]], fc=Y))
def m8(ax):
    ax.plot([1, 1, 9.2], [9.2, 1, 1], color=W, lw=4)
    ax.plot([1.6, 3.6, 5.4, 7.2, 8.8], [2.4, 4.6, 3.8, 6.8, 8.4], color=Y, lw=5, marker="o", markersize=12)
    ax.text(7.0, 3.0, "?", fontsize=60, fontfamily="Anton", color=R, ha="center", va="center")
def m9(ax):
    ax.plot([5, 5], [1.0, 8.6], color=W, lw=5); ax.plot([1.6, 8.4], [7.4, 7.4], color=W, lw=5)
    for x in (1.6, 8.4): ax.plot([x - 1.2, x, x + 1.2], [3.6, 7.4, 3.6], color=Y, lw=3); ax.add_patch(Wedge((x, 3.6), 1.2, 180, 360, fc=Y))
    ax.add_patch(Rectangle((3.4, 0.6), 3.2, 0.8, fc=W))
def m10(ax):
    ax.add_patch(Circle((5, 5), 4.2, fc="none", ec=R, lw=10)); ax.plot([2.2, 7.8], [7.8, 2.2], color=R, lw=10)
    ax.text(5, 5, "AD", fontsize=48, fontfamily="Anton", color=W, ha="center", va="center")

if __name__ == "__main__":
    random.seed(1)
    ad_tricks(); variables(); detergent(); uv_spectrum(); nutrition_label(); hard_water(); conductivity(); truncated_axis(); net_weight(); verdict_cards(); uv_test_card(); graph_cards()
    banner(); patbg("con_bg", Y, 0.09, 3); patbg("con_bg2", T, 0.1, 4)
    for i, d in enumerate([m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
