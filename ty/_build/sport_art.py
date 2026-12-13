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
INK = "#1d2a20"; GREEN = "#173a24"; MUTED = "#5c6a5f"
LI = "#C6F432"; OR = "#FF7A1A"; SK = "#3FD0FF"; WH = "#F2F6FF"; BG = "#0B1A2E"
PAL = ["#e76f51", "#f4a261", "#e9c46a", "#2a9d8f", "#457b9d", "#9b5de5", "#6d6875", "#e63946", "#43aa8b", "#277da1"]

def fig(w, h, xl=(0, 10), yl=(0, 10)):
    f = plt.figure(figsize=(w, h)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def save(f, n, d=IMG, tr=False): f.savefig(d + n + ".png", dpi=200, facecolor="white" if not tr else "none", transparent=tr); plt.close(f)

def fitness_wheel():
    f, ax = fig(6, 6, (-6, 6), (-6, 6))
    comps = ["Endurance", "Strength", "Muscular\nendurance", "Speed", "Power", "Agility", "Flexibility", "Balance", "Coordination", "Reaction\ntime"]
    for i, c in enumerate(comps):
        a0 = 90 - i * 36; ax.add_patch(Wedge((0, 0), 5.6, a0 - 36, a0, width=3.2, fc=PAL[i], ec="white", lw=3))
        m = math.radians(a0 - 18); ax.text(4.0 * math.cos(m), 4.0 * math.sin(m), c, ha="center", va="center", fontsize=10.5, color="white", weight="bold")
    ax.add_patch(Circle((0, 0), 2.3, fc="#173a24")); ax.text(0, 0, "FITNESS", ha="center", va="center", fontsize=15, color="white", fontfamily="Anton")
    save(f, "fitness_wheel")

def playercard():
    f, ax = fig(4, 5.6, (0, 10), (0, 14))
    ax.add_patch(FancyBboxPatch((0.4, 0.4), 9.2, 13.2, boxstyle="round,pad=0,rounding_size=0.8", fc="#0B1A2E", ec=LI, lw=5))
    ax.add_patch(FancyBboxPatch((1.2, 7.6), 7.6, 5.2, boxstyle="round,pad=0,rounding_size=0.5", fc="#16294A", ec="none"))
    ax.add_patch(Circle((5, 11.0), 1.2, fc=SK)); ax.add_patch(Ellipse((5, 8.6), 4.0, 2.6, fc=SK))
    ax.text(5, 6.7, "YOUR NAME", ha="center", fontfamily="Anton", fontsize=20, color=WH)
    for i, (k, v) in enumerate([("POW", "___"), ("FLX", "___"), ("BAL", "___"), ("REA", "___"), ("REC", "___"), ("LNG", "___")]):
        x = 2.2 + (i % 2) * 4.0; y = 5.0 - (i // 2) * 1.5
        ax.text(x, y, v, fontfamily="Anton", fontsize=17, color=LI, ha="right"); ax.text(x + 0.3, y, k, fontfamily="Anton", fontsize=17, color=WH)
    save(f, "playercard")

def hr_graph():
    f = plt.figure(figsize=(7, 3.8)); ax = f.add_axes([0.11, 0.17, 0.86, 0.75])
    t = [0, 1, 2, 3]; a = [150, 112, 96, 88]; b = [150, 130, 116, 104]
    ax.plot(t, a, "o-", color="#2a9d8f", lw=3, label="Faster recovery"); ax.plot(t, b, "o-", color="#e76f51", lw=3, label="Slower recovery")
    ax.axhline(75, color=MUTED, ls="--", lw=1.5); ax.text(2.1, 78, "resting", color=MUTED, fontsize=11)
    ax.set_xlabel("Minutes after exercise", fontsize=12); ax.set_ylabel("Heart rate (bpm)", fontsize=12); ax.set_xticks(t); ax.set_ylim(60, 160)
    ax.legend(frameon=False, fontsize=11); ax.spines[["top", "right"]].set_visible(False); ax.set_title("Example data", fontsize=11, color=MUTED)
    f.savefig(IMG + "hr_graph.png", dpi=200, facecolor="white"); plt.close(f)

def spirometer():
    f, ax = fig(6, 5, (0, 12), (0, 10))
    ax.add_patch(Rectangle((1, 0.5), 10, 3, fc="#cfe8f5", ec=INK, lw=2))
    ax.add_patch(FancyBboxPatch((4, 2.0), 3, 7.0, boxstyle="round,pad=0,rounding_size=0.6", fc="#cfe8f5", ec=INK, lw=2))
    ax.add_patch(Rectangle((4.05, 6.2), 2.9, 2.7, fc="white", ec="none"))
    for y in np.arange(2.8, 8.8, 0.6): ax.plot([4.0, 4.5], [y, y], color=INK, lw=1)
    ax.plot([2.0, 2.0, 5.5, 5.5], [8.8, 1.2, 1.2, 7.0], color="#e76f51", lw=4)
    ax.text(1.0, 9.2, "breathe out\nhere (own straw)", fontsize=10.5, color="#e76f51")
    ax.text(7.4, 7.5, "air pushes the\nwater down", fontsize=10.5); ax.text(7.4, 4.2, "marks every\n250 ml", fontsize=10.5); ax.text(8.2, 1.3, "basin of water", fontsize=10.5)
    save(f, "spirometer")

def lungs():
    f, ax = fig(5, 5, (0, 10), (0, 10))
    ax.plot([5, 5], [9.6, 6.2], color="#457b9d", lw=10); ax.plot([5, 3.4], [6.2, 5.0], color="#457b9d", lw=7); ax.plot([5, 6.6], [6.2, 5.0], color="#457b9d", lw=7)
    ax.add_patch(Ellipse((2.9, 4.4), 3.4, 6.0, fc="#f4a8a8", ec="#c0504d", lw=2, alpha=0.8)); ax.add_patch(Ellipse((7.1, 4.4), 3.4, 6.0, fc="#f4a8a8", ec="#c0504d", lw=2, alpha=0.8))
    ax.plot([5, 3.4], [6.2, 5.0], color="#457b9d", lw=7); ax.plot([5, 6.6], [6.2, 5.0], color="#457b9d", lw=7)
    for (x, y) in [(2.4, 3.6), (3.2, 2.8), (7.6, 3.4), (6.8, 2.6)]: ax.add_patch(Circle((x, y), 0.35, fc="#c0504d"))
    ax.add_patch(Arc((5, 0.9), 8.4, 2.0, theta1=0, theta2=180, color="#2a9d8f", lw=5))
    for t, xy, xt in [("Trachea", (5.1, 8.5), (6.4, 9.2)), ("Bronchi", (6.2, 5.4), (7.6, 7.4)), ("Alveoli", (2.4, 3.6), (0.1, 7.6)), ("Diaphragm", (5, 1.9), (5.8, 0.2))]:
        ax.annotate(t, xy=xy, xytext=xt, fontsize=12, weight="bold", arrowprops=dict(arrowstyle="-", color=MUTED))
    save(f, "lungs")

def energy_bars():
    f, ax = fig(7.6, 3, (0, 17), (0, 6.6))
    for i, (t, v, c) in enumerate([("Carbohydrate", 4, "#e9c46a"), ("Protein", 4, "#e76f51"), ("Fat", 9, "#457b9d")]):
        y = 4.6 - i * 1.7; ax.text(3.0, y, t, ha="right", va="center", fontsize=13, weight="bold"); ax.add_patch(Rectangle((3.3, y - 0.55), v * 1.0, 1.1, fc=c)); ax.text(3.5 + v, y, "about %d kcal per gram" % v, va="center", fontsize=12)
    save(f, "energy_bars")

def evap_setup():
    f, ax = fig(7, 3.6, (0, 14), (0, 7))
    for i, (lab, wet, fan) in enumerate([("1: dry", False, False), ("2: wet", True, False), ("3: wet + fan", True, True)]):
        x = 2 + i * 4.5
        ax.add_patch(FancyBboxPatch((x - 0.25, 1.6), 0.5, 4.8, boxstyle="round,pad=0,rounding_size=0.25", fc="white", ec=INK, lw=1.5)); ax.add_patch(Circle((x, 1.6), 0.55, fc="#e63946", ec=INK))
        ax.add_patch(Rectangle((x - 0.08, 1.6), 0.16, 2.4, fc="#e63946"))
        if wet: ax.add_patch(Ellipse((x, 1.6), 1.6, 1.4, fc="#bde0fe", ec="#457b9d", lw=1.5, alpha=0.8))
        if fan:
            for dy in (-0.4, 0, 0.4): ax.annotate("", xy=(x - 0.9, 1.6 + dy), xytext=(x - 2.2, 1.6 + dy), arrowprops=dict(arrowstyle="->", lw=2, color="#2a9d8f"))
        ax.text(x, 0.2, lab, ha="center", fontsize=13, weight="bold")
    save(f, "evap_setup")

def reaction_chart():
    f = plt.figure(figsize=(7, 3.8)); ax = f.add_axes([0.11, 0.17, 0.86, 0.75])
    d = np.linspace(0, 30, 200); t = np.sqrt(2 * d / 100 / 9.8) * 1000
    ax.plot(d, t, color="#2a9d8f", lw=3); ax.set_xlabel("Ruler drop distance (cm)", fontsize=12); ax.set_ylabel("Reaction time (ms)", fontsize=12)
    ax.set_xlim(0, 30); ax.set_ylim(0, 260); ax.grid(alpha=0.3); ax.spines[["top", "right"]].set_visible(False)
    f.savefig(IMG + "reaction_chart.png", dpi=200, facecolor="white"); plt.close(f)

def jump():
    f, ax = fig(7, 4, (0, 14), (0, 8))
    ax.plot([0.5, 13.5], [0.6, 0.6], color=INK, lw=2)
    def person(x, y, c):
        ax.add_patch(Circle((x, y + 2.6), 0.4, fc=c)); ax.plot([x, x], [y + 2.2, y + 0.9], color=c, lw=5); ax.plot([x, x - 0.4], [y + 0.9, y], color=c, lw=5); ax.plot([x, x + 0.4], [y + 0.9, y], color=c, lw=5)
        ax.plot([x, x + 0.2], [y + 2.0, y + 3.4], color=c, lw=5)
    person(2.5, 0.6, "#457b9d"); person(7.0, 2.6, "#e76f51"); person(11.5, 0.6, "#457b9d")
    ax.annotate("", xy=(6.6, 3.4), xytext=(3.2, 1.6), arrowprops=dict(arrowstyle="->", lw=2, color="#2a9d8f", connectionstyle="arc3,rad=-0.2"))
    ax.annotate("", xy=(10.8, 1.6), xytext=(7.5, 3.4), arrowprops=dict(arrowstyle="->", lw=2, color="#2a9d8f", connectionstyle="arc3,rad=-0.2"))
    ax.text(2.5, 6.6, "take-off", ha="center", fontsize=12, weight="bold"); ax.text(11.5, 6.6, "landing", ha="center", fontsize=12, weight="bold")
    ax.text(7, 7.3, "flight time", ha="center", fontsize=12, weight="bold", color="#2a9d8f")
    ax.annotate("", xy=(1.6, 3.4), xytext=(1.6, 0.7), arrowprops=dict(arrowstyle="->", lw=3, color="#e63946")); ax.text(0.2, 3.7, "ground\npushes up", fontsize=10.5, color="#e63946")
    save(f, "jump")

def arm_model():
    f, ax = fig(5, 4.4, (0, 10), (0, 8.8))
    ax.add_patch(Rectangle((3.0, 2.2), 1.1, 6.0, fc="#e9e2cf", ec=INK, lw=2))
    ax.add_patch(Rectangle((2.4, 1.6), 7.0, 1.1, fc="#e9e2cf", ec=INK, lw=2))
    ax.add_patch(Circle((3.55, 2.15), 0.22, fc=INK))
    ax.plot([4.1, 4.9], [7.6, 2.7], color="#e63946", lw=6); ax.plot([3.0, 2.55], [7.6, 2.2], color="#457b9d", lw=6)
    ax.text(5.1, 5.6, "biceps:\ncontracts\nto bend", fontsize=11.5, color="#e63946", weight="bold")
    ax.text(0.0, 5.6, "triceps:\ncontracts to\nstraighten", fontsize=11.5, color="#457b9d", weight="bold")
    ax.text(3.6, 0.5, "elbow (fulcrum)", fontsize=11.5, ha="center", weight="bold")
    ax.text(3.55, 8.4, "shoulder", fontsize=11, ha="center", color=MUTED)
    save(f, "arm_model")

def levers():
    f, ax = fig(9, 3.2, (0, 27), (0, 9.6))
    for i, (cls, order, ex) in enumerate([("1st class", ["E", "F", "L"], "Nodding your head"), ("2nd class", ["F", "L", "E"], "Standing on tiptoe"), ("3rd class", ["F", "E", "L"], "Bending your elbow")]):
        x0 = 1 + i * 9; ax.plot([x0, x0 + 7], [4.5, 4.5], color=INK, lw=5)
        for j, k in enumerate(order):
            x = x0 + j * 3.5
            if k == "F": ax.add_patch(Polygon([[x - 0.6, 3.3], [x + 0.6, 3.3], [x, 4.4]], fc="#2a9d8f"))
            elif k == "E":
                if cls == "1st class": ax.annotate("", xy=(x, 4.7), xytext=(x, 6.7), arrowprops=dict(arrowstyle="->", lw=3, color="#e63946"))
                else: ax.annotate("", xy=(x, 6.7), xytext=(x, 4.7), arrowprops=dict(arrowstyle="->", lw=3, color="#e63946"))
            else: ax.add_patch(Rectangle((x - 0.6, 4.7), 1.2, 1.0, fc="#457b9d"))
            ax.text(x, 7.4 if k != "F" else 2.4, {"F": "fulcrum", "E": "effort", "L": "load"}[k], ha="center", fontsize=10.5, color={"F": "#2a9d8f", "E": "#e63946", "L": "#457b9d"}[k], weight="bold")
        ax.text(x0 + 3.5, 8.8, cls, ha="center", fontsize=13, weight="bold"); ax.text(x0 + 3.5, 0.8, ex, ha="center", fontsize=11.5)
    save(f, "levers")

def arm_template():
    f, ax = fig(7.5, 9.6, (0, 15), (0, 19.2))
    def hole(x, y, lab, dx=0, dy=-1.3, ha="center"):
        ax.add_patch(Circle((x, y), 0.35, fc="white", ec=INK, lw=2)); ax.text(x + dx, y + dy, lab, ha=ha, fontsize=10.5)
    ax.text(7.5, 18.3, "UPPER ARM", ha="center", fontsize=15, weight="bold")
    ax.add_patch(FancyBboxPatch((1, 13), 13, 3.6, boxstyle="round,pad=0,rounding_size=1.0", fc="white", ec=INK, lw=2, ls="--"))
    hole(2.3, 15.6, "A: biceps band", 0, 1.2); hole(2.3, 14.0, "B: triceps band", 0, -1.4); hole(12.7, 14.8, "C: elbow", 0, 1.2)
    ax.text(7.5, 10.8, "FOREARM", ha="center", fontsize=15, weight="bold")
    ax.add_patch(FancyBboxPatch((1, 6.2), 13, 3.2, boxstyle="round,pad=0,rounding_size=1.0", fc="white", ec=INK, lw=2, ls="--"))
    hole(4.6, 7.8, "C: elbow (split pin)", 0.6, -2.4); hole(2.0, 7.8, "E: triceps", -0.3, -2.4); hole(6.8, 8.6, "D: biceps", 0, 1.2)
    ax.text(7.5, 3.6, "Join hole C on both pieces with a split pin.", ha="center", fontsize=11.5)
    ax.text(7.5, 2.6, "Biceps band: hole A to hole D.   Triceps band: hole B to hole E.", ha="center", fontsize=11.5)
    ax.text(7.5, 1.6, "Hole E is behind the elbow, just like the real triceps attachment.", ha="center", fontsize=11.5, color=MUTED)
    ax.text(7.5, 0.4, "Cut along the dashed lines. Punch holes at the circles.", ha="center", fontsize=10.5, color=MUTED)
    save(f, "arm_template")

# ---------------- slide art ----------------
def banner():
    f = plt.figure(figsize=(16, 1.0)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 1, fc=LI)); ax.add_patch(Rectangle((0, 0.07), 16, 0.04, fc=BG)); ax.add_patch(Rectangle((0, 0.89), 16, 0.04, fc=BG))
    x = 0.2
    while x < 16:
        for t in ("PERFORMANCE LAB", "•", "PERSONAL BEST", "•"):
            ax.text(x, 0.5, t, fontfamily="Anton", fontsize=30, va="center", color=BG); x += 0.55 if t == "•" else 3.1
    save(f, "sport_banner", ART, True)
def trackbg(name, col, a):
    f, ax = fig(8, 8, (0, 10), (0, 10))
    for k in range(7): ax.add_patch(Arc((5, 5), 3 + k * 1.3, 2 + k * 1.3, theta1=0, theta2=360, color=col, lw=3, alpha=a))
    save(f, name, ART, True)
def motif(n, draw):
    f, ax = fig(5, 5); draw(ax); save(f, "sport_L%02d" % n, ART, True)
def runner(ax, c=LI):
    ax.add_patch(Circle((6.2, 8.4), 0.9, fc=c))
    for (a, b) in [((5.8, 7.4), (4.6, 4.6)), ((5.6, 6.8), (7.6, 6.0)), ((5.6, 6.8), (3.6, 7.2)), ((4.6, 4.6), (6.6, 3.0)), ((6.6, 3.0), (6.2, 0.8)), ((4.6, 4.6), (3.0, 2.8)), ((3.0, 2.8), (1.2, 3.2))]:
        ax.plot([a[0], b[0]], [a[1], b[1]], color=c, lw=12, solid_capstyle="round")
    for y in (5.0, 6.2, 7.4): ax.plot([0.2, 2.0], [y, y], color=SK, lw=5)
def m2(ax):
    ax.add_patch(Polygon([[5, 1.2], [1, 5.6], [1.6, 7.8], [3.4, 8.6], [5, 7.2], [6.6, 8.6], [8.4, 7.8], [9, 5.6]], fc=OR)); ax.plot([0.3, 2.6, 3.4, 4.3, 5.2, 6.0, 9.7], [5, 5, 7.4, 2.8, 6.4, 5, 5], color=WH, lw=6)
def m3(ax):
    ax.plot([5, 5], [9.6, 6.6], color=SK, lw=12); ax.plot([5, 3.6], [6.6, 5.4], color=SK, lw=9); ax.plot([5, 6.4], [6.6, 5.4], color=SK, lw=9)
    ax.add_patch(Ellipse((2.9, 4.4), 3.2, 6.0, fc="none", ec=LI, lw=9)); ax.add_patch(Ellipse((7.1, 4.4), 3.2, 6.0, fc="none", ec=LI, lw=9))
def m4(ax):
    ax.add_patch(FancyBboxPatch((1.2, 2.0), 7.0, 5.0, boxstyle="round,pad=0,rounding_size=0.6", fc="none", ec=LI, lw=9)); ax.add_patch(Rectangle((8.4, 3.6), 0.9, 1.8, fc=LI))
    ax.add_patch(Polygon([[5.2, 6.6], [3.0, 4.2], [4.6, 4.2], [3.8, 2.4], [6.4, 5.0], [4.8, 5.0], [5.8, 6.6]], fc=OR))
def m5(ax):
    ax.add_patch(FancyBboxPatch((3.4, 2.6), 1.6, 6.8, boxstyle="round,pad=0,rounding_size=0.8", fc="none", ec=WH, lw=8)); ax.add_patch(Circle((4.2, 2.0), 1.5, fc=OR)); ax.add_patch(Rectangle((3.9, 2.4), 0.6, 4.0, fc=OR))
    ax.add_patch(Circle((7.4, 4.2), 1.1, fc=SK)); ax.add_patch(Polygon([[6.45, 4.7], [7.4, 7.0], [8.35, 4.7]], fc=SK))
def m6(ax):
    ax.add_patch(Circle((5, 4.6), 3.8, fc="none", ec=LI, lw=10)); ax.add_patch(Rectangle((4.3, 8.4), 1.4, 1.2, fc=LI)); ax.plot([5, 5], [4.6, 7.4], color=OR, lw=8); ax.plot([5, 7.0], [4.6, 4.6], color=WH, lw=6)
def m7(ax):
    th = np.linspace(math.pi * 0.95, math.pi * 0.05, 60); ax.plot(5 + 4 * np.cos(th), 2 + 6 * np.sin(th), color=SK, lw=5, ls="--")
    ax.add_patch(Circle((5, 8.4), 0.8, fc=LI)); ax.plot([5, 5], [7.6, 5.6], color=LI, lw=11); ax.plot([5, 3.6], [7.2, 8.6], color=LI, lw=9); ax.plot([5, 6.4], [7.2, 8.6], color=LI, lw=9)
    ax.plot([5, 4.0], [5.6, 4.4], color=LI, lw=9); ax.plot([5, 6.0], [5.6, 4.4], color=LI, lw=9); ax.plot([0.5, 9.5], [0.8, 0.8], color=WH, lw=5)
def m8(ax):
    ax.add_patch(Polygon([[1, 1.5], [1, 4.0], [4.8, 4.6], [6.0, 8.6], [8.4, 8.0], [7.6, 4.4], [6.2, 1.5]], fc="none", ec=OR, lw=9))
    ax.add_patch(Ellipse((4.4, 5.3), 3.4, 2.2, angle=20, fc=LI))
def m9(ax):
    ax.add_patch(Circle((3.8, 6.2), 2.8, fc=SK)); ax.add_patch(Circle((5.1, 7.0), 2.5, fc=BG))
    for r, c in [(2.6, LI), (1.7, WH), (0.8, OR)]: ax.add_patch(Circle((7.0, 2.8), r, fc="none", ec=c, lw=6))
def m10(ax):
    ax.add_patch(Polygon([[2.6, 9.0], [7.4, 9.0], [7.0, 5.6], [5.8, 4.4], [4.2, 4.4], [3.0, 5.6]], fc=LI)); ax.add_patch(Rectangle((4.5, 2.4), 1.0, 2.1, fc=LI)); ax.add_patch(Rectangle((3.0, 1.0), 4.0, 1.4, fc=OR))
    ax.add_patch(Arc((2.6, 7.2), 2.4, 2.8, theta1=90, theta2=270, color=LI, lw=7)); ax.add_patch(Arc((7.4, 7.2), 2.4, 2.8, theta1=-90, theta2=90, color=LI, lw=7))
    ax.text(5, 6.8, "PB", fontfamily="Anton", fontsize=40, ha="center", va="center", color=BG)

if __name__ == "__main__":
    fitness_wheel(); playercard(); hr_graph(); spirometer(); lungs(); energy_bars(); evap_setup(); reaction_chart(); jump(); arm_model(); levers(); arm_template()
    banner(); trackbg("sport_bg", LI, 0.08); trackbg("sport_bg2", OR, 0.12)
    for i, d in enumerate([runner, m2, m3, m4, m5, m6, m7, m8, m9, m10]): motif(i + 1, d)
    print("ok")
