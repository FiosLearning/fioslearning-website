"""Ray diagrams for the light chapters."""
import math, numpy as np
from art import *

def ray(ax, x1, y1, x2, y2, col=RED, lw=2.6, mid=True, dashed=False):
    ax.plot([x1, x2], [y1, y2], color=col, lw=lw, ls="--" if dashed else "-", zorder=3)
    if mid and not dashed:
        xm, ym = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        arrow(ax, xm - dx / L * 0.01, ym - dy / L * 0.01, xm + dx / L * 0.25, ym + dy / L * 0.25, col=col, ms=22)

def angle_arc(ax, cx, cy, a1, a2, r, label, col=INK, size=17, lr=1.35):
    ax.add_patch(Arc((cx, cy), 2 * r, 2 * r, theta1=min(a1, a2), theta2=max(a1, a2), color=col, lw=1.8))
    am = math.radians((a1 + a2) / 2)
    ax.text(cx + r * lr * math.cos(am), cy + r * lr * math.sin(am), label, ha="center", va="center", fontsize=size, color=col, fontweight="bold")

def mirror(ax, x1, x2, y):
    ax.plot([x1, x2], [y, y], color=NAVY, lw=4)
    for x in np.arange(x1, x2, 0.35): ax.plot([x, x - 0.25], [y, y - 0.3], color=NAVY, lw=1.2)

def reflection_law(name):
    f, ax = blank(8, 5.2, (0, 10), (0, 6.5))
    mirror(ax, 1, 9, 1)
    ax.plot([5, 5], [1, 6], color=MUTE, ls="--", lw=1.8); ax.text(5, 6.15, "normal", ha="center", fontsize=16, color=MUTE)
    a = math.radians(38)
    ray(ax, 5 - 4.6 * math.sin(a), 1 + 4.6 * math.cos(a), 5, 1)
    ray(ax, 5, 1, 5 + 4.6 * math.sin(a), 1 + 4.6 * math.cos(a))
    angle_arc(ax, 5, 1, 90, 90 + 38, 1.4, "i"); angle_arc(ax, 5, 1, 90 - 38, 90, 1.4, "r")
    ax.text(1.2, 4.2, "incident\nray", fontsize=16, color=RED, ha="left"); ax.text(8.8, 4.2, "reflected\nray", fontsize=16, color=RED, ha="right")
    ax.text(9, 0.35, "plane mirror", fontsize=16, color=NAVY, ha="right")
    save(f, name)

def plane_mirror_image(name):
    f, ax = blank(8, 5.4, (0, 10), (0, 6.8))
    ax.plot([5, 5], [0.4, 6.4], color=NAVY, lw=4)
    for y in np.arange(0.5, 6.4, 0.35): ax.plot([5, 5.3], [y, y - 0.25], color=NAVY, lw=1.2)
    P = (2.4, 3.4); Q = (7.6, 3.4)
    ax.plot(*P, "o", color=BLUE, ms=12); ax.text(P[0] - 0.3, P[1], "object P", ha="right", va="center", fontsize=16, color=BLUE)
    ax.plot(*Q, "o", mfc="white", mec=BLUE, mew=2, ms=12); ax.text(Q[0] + 0.3, Q[1] + 0.45, "image Q\n(virtual)", ha="left", fontsize=16, color=BLUE)
    eye = (1.0, 6.1)
    for yh in (4.6, 5.6):
        ray(ax, P[0], P[1], 5, yh)
        dx, dy = 5 - Q[0], yh - Q[1]
        ray(ax, 5, yh, 5 + dx * 0.85, yh + dy * 0.85)
        ax.plot([5, Q[0]], [yh, Q[1]], color=RED, ls="--", lw=1.8)
    ax.annotate("", xy=(2.4, 1.0), xytext=(5, 1.0), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.6))
    ax.annotate("", xy=(5, 1.0), xytext=(7.6, 1.0), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.6))
    ax.text(3.7, 0.55, "d", ha="center", fontsize=17); ax.text(6.3, 0.55, "d", ha="center", fontsize=17)
    ax.text(1.2, 5.9, "to the\neye", fontsize=15, color=MUTE)
    save(f, name)

def diffuse_regular(name):
    f, axs = plt.subplots(1, 2, figsize=(12, 4.2), dpi=150); f.patch.set_alpha(0)
    for ax, rough, t in ((axs[0], False, "Regular reflection: smooth surface"), (axs[1], True, "Diffuse reflection: rough surface")):
        ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.set_aspect("equal"); ax.axis("off")
        if rough:
            xs = np.linspace(0.5, 9.5, 40); ys = 1 + 0.18 * np.sin(xs * 5.1) + 0.12 * np.cos(xs * 9.7)
            ax.fill_between(xs, 0.3, ys, color="#C9D6E8"); ax.plot(xs, ys, color=NAVY, lw=2)
        else:
            ax.fill_between([0.5, 9.5], 0.3, 1, color="#C9D6E8"); ax.plot([0.5, 9.5], [1, 1], color=NAVY, lw=3)
        rng = np.random.default_rng(2)
        for k, x0 in enumerate((2.0, 3.0, 4.0)):
            xh = x0 + 3; ray(ax, x0 - 2.0, 5.2, xh - 2.0 + 0.0, 1.0, mid=True)
            a = math.radians(45 if not rough else (150, 72, 20)[k])
            ax.plot([xh - 2.0, xh - 2.0 + 3.2 * math.cos(a)], [1.0, 1.0 + 3.2 * math.sin(a)], color=GREEN, lw=2.6)
        ax.set_title(t, fontsize=17, color=INK, fontweight="bold")
    save(f, name)

def refraction(name, dense_first=False, i_deg=40, label_media=("air", "glass")):
    f, ax = blank(7, 6, (0, 10), (0, 8.6))
    ax.add_patch(Rectangle((0.3, 0.3), 9.4, 3.9, fc="#D6E6F5" if not dense_first else "white", ec="none"))
    ax.add_patch(Rectangle((0.3, 4.2), 9.4, 4.1, fc="white" if not dense_first else "#D6E6F5", ec="none"))
    ax.plot([0.3, 9.7], [4.2, 4.2], color=NAVY, lw=2.5)
    ax.plot([5, 5], [0.5, 8.1], color=MUTE, ls="--", lw=1.8); ax.text(5.15, 7.9, "normal", fontsize=15, color=MUTE)
    n1, n2 = (1.5, 1.0) if dense_first else (1.0, 1.5)
    i = math.radians(i_deg); r = math.asin(n1 * math.sin(i) / n2)
    ray(ax, 5 - 3.6 * math.sin(i), 4.2 + 3.6 * math.cos(i), 5, 4.2)
    ray(ax, 5, 4.2, 5 + 3.6 * math.sin(r), 4.2 - 3.6 * math.cos(r))
    angle_arc(ax, 5, 4.2, 90, 90 + i_deg, 1.3, "i"); angle_arc(ax, 5, 4.2, 270, 270 + math.degrees(r), 1.3, "r")
    top, bot = (label_media[1], label_media[0]) if dense_first else label_media
    ax.text(0.6, 7.7, top, fontsize=17, color=INK, fontweight="bold"); ax.text(0.6, 0.6, bot, fontsize=17, color=INK, fontweight="bold")
    ax.text(9.6, 0.6, "bends away from\nthe normal" if dense_first else "bends towards\nthe normal", ha="right", fontsize=15, color=GREEN)
    save(f, name)

def tir(name):
    f, axs = plt.subplots(1, 3, figsize=(14, 4.8), dpi=150); f.patch.set_alpha(0)
    C = math.degrees(math.asin(1 / 1.5))
    for ax, (ideg, t) in zip(axs, ((30, "i < C: refracts out"), (C, "i = C: r = 90°"), (55, "i > C: total internal reflection"))):
        ax.set_xlim(0, 10); ax.set_ylim(0, 8); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((0.3, 0.3), 9.4, 4.0, fc="#D6E6F5", ec="none")); ax.plot([0.3, 9.7], [4.3, 4.3], color=NAVY, lw=2.5)
        ax.plot([5, 5], [0.4, 7.8], color=MUTE, ls="--", lw=1.6)
        i = math.radians(ideg); ray(ax, 5 - 3.8 * math.sin(i), 4.3 - 3.8 * math.cos(i), 5, 4.3)
        if ideg < C - 0.5:
            r = math.asin(1.5 * math.sin(i)); ray(ax, 5, 4.3, 5 + 3.4 * math.sin(r), 4.3 + 3.4 * math.cos(r))
            ax.plot([5, 5 + 2.6 * math.sin(i)], [4.3, 4.3 - 2.6 * math.cos(i)], color=RED, lw=1.2, alpha=.5)
        elif ideg < C + 0.5:
            ray(ax, 5, 4.3, 9.4, 4.38)
        else:
            ray(ax, 5, 4.3, 5 + 3.8 * math.sin(i), 4.3 - 3.8 * math.cos(i))
        ax.text(0.5, 0.55, "glass", fontsize=15, fontweight="bold", color=INK); ax.text(0.5, 7.2, "air", fontsize=15, fontweight="bold", color=INK)
        ax.set_title(t, fontsize=16, color=INK, fontweight="bold")
    save(f, name)

def fibre(name):
    f, ax = blank(12, 3.6, (0, 16), (0, 4.6))
    ax.add_patch(FancyBboxPatch((0.5, 1.0), 15, 2.4, boxstyle="round,pad=0,rounding_size=0.3", fc="#E6F0FA", ec=NAVY, lw=2))
    ax.add_patch(Rectangle((0.5, 1.35), 15, 1.7, fc="#C9DDF2", ec="none"))
    ax.text(15.4, 3.7, "cladding (lower refractive index)", ha="right", fontsize=14, color=NAVY)
    ax.text(15.4, 0.45, "core", ha="right", fontsize=14, color=NAVY)
    xs = [0.2, 2.2, 4.6, 7.0, 9.4, 11.8, 14.2, 15.9]; ys = [2.2, 3.05, 1.35, 3.05, 1.35, 3.05, 1.35, 2.3]
    for k in range(len(xs) - 1): ray(ax, xs[k], ys[k], xs[k + 1], ys[k + 1], mid=(k % 2 == 0))
    save(f, name)

def lens_diagram(name, u, f, h=1.6, title=None):
    """converging (f>0) or diverging (f<0) thin lens; object at distance u left of the lens, height h. Units are drawing units."""
    v = 1 / (1 / f - 1 / u) if abs(1 / f - 1 / u) > 1e-9 else None   # real-is-positive convention, v<0 virtual
    W = max(u, abs(f) * 2.2, abs(v) if v else 0) + 1.5
    fg, ax = blank(11, 5.2, (-W, W), (-3.6, 3.9))
    ax.plot([-W, W], [0, 0], color=MUTE, lw=1.4)
    # lens symbol
    if f > 0:
        ax.add_patch(Ellipse((0, 0), 0.5, 6.0, fc="#D6E6F5", ec=NAVY, lw=2))
    else:
        ax.plot([0, 0], [-3, 3], color=NAVY, lw=2.5)
        for yy, d in ((3, -1), (-3, 1)):
            ax.plot([-0.3, 0, 0.3], [yy + 0.3 * d * -1, yy, yy + 0.3 * d * -1], color=NAVY, lw=2.5)
    F = abs(f)
    for x, lab in ((F, "F"), (-F, "F"), (2 * F, "2F"), (-2 * F, "2F")):
        if abs(x) < W - 0.2:
            ax.plot([x, x], [-0.12, 0.12], color=INK, lw=2); ax.text(x, -0.55, lab, ha="center", fontsize=15, color=INK)
    # object
    ax.annotate("", xy=(-u, h), xytext=(-u, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3, mutation_scale=22))
    ax.text(-u - 0.15, h * 0.55, "object", ha="right", va="center", fontsize=15, color=BLUE)
    hi = -h * v / u if v else None
    if f > 0:
        # ray 1 parallel then through far focus
        ray(ax, -u, h, 0, h)
        if v and v > 0:
            ray(ax, 0, h, v, hi); ray(ax, -u, h, v, hi)  # through centre
            ax.annotate("", xy=(v, hi), xytext=(v, 0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3, mutation_scale=22))
            ax.text(v, hi - 0.45 if hi < 0 else hi + 0.3, "real image", ha="center", fontsize=15, color=GREEN)
        elif v and v < 0:
            x2 = W - 0.2; ray(ax, 0, h, x2, h + (h / -F) * x2 * -1 if False else h - h / F * x2)
            k = (x2 + u) / u; ray(ax, -u, h, x2, h + (0 - h) / u * (x2 + u))
            ax.plot([0, v], [h, hi], color=RED, ls="--", lw=1.8); ax.plot([-u, v], [h, hi], color=RED, ls="--", lw=1.8)
            ax.annotate("", xy=(v, hi), xytext=(v, 0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3, mutation_scale=22, linestyle="--"))
            ax.text(v - 0.15, hi * 0.55, "virtual\nimage", ha="right", va="center", fontsize=15, color=GREEN)
    else:
        x2 = W - 0.2
        ray(ax, -u, h, 0, h); ray(ax, 0, h, x2, h + h / F * x2)
        ax.plot([0, -F], [h, 0], color=RED, ls="--", lw=1.8)
        ray(ax, -u, h, x2, h - h / u * (x2 + u))
        ax.annotate("", xy=(v, hi), xytext=(v, 0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3, mutation_scale=22))
        ax.text(v, -1.1, "virtual image", ha="center", fontsize=15, color=GREEN)
    if title: ax.set_title(title, fontsize=17, color=INK, fontweight="bold")
    save(fg, name)
