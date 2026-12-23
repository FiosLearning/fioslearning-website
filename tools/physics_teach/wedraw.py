"""Shared drawing helpers for the worked-example diagrams (original, labelled, FIOS colours)."""
from art import *
import numpy as np

def lbl(ax, x, y, t, size=18, col=INK, ha="center", va="center", bold=False, bg=None):
    kw = dict(bbox=dict(boxstyle="round,pad=0.2", fc=bg, ec="none")) if bg else {}
    ax.text(x, y, t, ha=ha, va=va, fontsize=size, color=col, fontweight="bold" if bold else "normal", **kw)

def ground(ax, x1, x2, y=1.0):
    ax.plot([x1, x2], [y, y], color=INK, lw=2.5)
    for x in np.arange(x1, x2, 0.4): ax.plot([x, x - 0.25], [y, y - 0.25], color=MUTE, lw=1)

def block(ax, x, y, w, h, t="", fc=SOFT, ec=BLUE, size=15):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=2.2)); 
    if t: lbl(ax, x + w / 2, y + h / 2, t, size)

def force(ax, x1, y1, x2, y2, t=None, col=RED, side=(0, 0.4), size=18):
    arrow(ax, x1, y1, x2, y2, col=col, lw=3, ms=22)
    if t: lbl(ax, (x1 + x2) / 2 + side[0], (y1 + y2) / 2 + side[1], t, size, col, bold=True)

def dim(ax, x1, y1, x2, y2, t, off=(0, -0.4), col=INK, size=17):
    arrow(ax, x1, y1, x2, y2, col=col, lw=1.6, ms=14, style="<|-|>")
    lbl(ax, (x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1], t, size, col)

def ball(ax, x, y, r=0.35, col=GOLD, t=None):
    ax.add_patch(Circle((x, y), r, fc=col, ec=INK, lw=1.5))
    if t: lbl(ax, x + r + 0.2, y, t, 14, INK, ha="left")

def bars(name, items, title, unit="J", w=6.5, h=4.6):
    """simple labelled bar chart, e.g. energy in and out"""
    f, ax = fig(w, h)
    xs = range(len(items)); cols = [x[2] if len(x) > 2 else BLUE for x in items]
    ax.bar(xs, [x[1] for x in items], color=cols, width=0.6)
    for i, x in enumerate(items): ax.text(i, x[1], " %s %s" % (x[1], unit), ha="center", va="bottom", fontsize=14, color=INK)
    ax.set_xticks(list(xs)); ax.set_xticklabels([x[0] for x in items], fontsize=13)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.set_yticks([])
    ax.set_ylim(0, max(x[1] for x in items) * 1.2); ax.set_title(title, fontsize=14, color=INK)
    return save(f, name)

def refr(name, i_deg, n1, n2, top="air", bot="glass", show_r=True, ilab=None, rlab=None, tir_ok=True):
    """ray going from the top medium (n1) to the bottom medium (n2) at angle i; angles labelled"""
    import math
    from optics import ray, angle_arc
    f, ax = blank(6, 5, (0, 10), (0, 8.4))
    ax.add_patch(Rectangle((0.3, 0.3), 9.4, 3.9, fc="#D6E6F5" if n2 > n1 else "white", ec="none"))
    ax.add_patch(Rectangle((0.3, 4.2), 9.4, 3.9, fc="#D6E6F5" if n1 > n2 else "white", ec="none"))
    ax.plot([0.3, 9.7], [4.2, 4.2], color=NAVY, lw=2.5); ax.plot([5, 5], [0.5, 8.0], color=MUTE, ls="--", lw=1.6)
    i = math.radians(i_deg); ray(ax, 5 - 3.6 * math.sin(i), 4.2 + 3.6 * math.cos(i), 5, 4.2)
    angle_arc(ax, 5, 4.2, 90, 90 + i_deg, 1.3, ilab or "%g°" % i_deg, size=16, lr=1.45)
    s = n1 * math.sin(i) / n2
    if s < 1 and show_r:
        r = math.asin(s); ray(ax, 5, 4.2, 5 + 3.6 * math.sin(r), 4.2 - 3.6 * math.cos(r))
        angle_arc(ax, 5, 4.2, 270, 270 + math.degrees(r), 1.3, rlab or "r", col=GREEN, size=16, lr=1.5)
    elif s >= 1 and tir_ok:
        ray(ax, 5, 4.2, 5 + 3.6 * math.sin(i), 4.2 + 3.6 * math.cos(i)); lbl(ax, 7.6, 7.4, "totally\ninternally\nreflected", 14, GREEN)
    ax.text(0.6, 7.6, top, fontsize=17, color=INK, fontweight="bold"); ax.text(0.6, 0.6, bot, fontsize=17, color=INK, fontweight="bold")
    return save(f, name)

def vt(name, xs, ys, xl="time (s)", yl="velocity (m s⁻¹)", shade=False, ann=None, w=6.2, h=4.4, marks=True):
    f, ax = graph(xl, yl, w, h)
    ax.plot(xs, ys, color=BLUE, lw=3)
    if marks: ax.plot(xs, ys, "o", color=BLUE, ms=7)
    if shade: ax.fill_between(xs, ys, color="#BFD3EA", alpha=0.7)
    for a in (ann or []): ax.text(a[0], a[1], a[2], fontsize=15, color=a[3] if len(a) > 3 else INK, ha="center")
    ax.set_xlim(0, max(xs) * 1.05); ax.set_ylim(min(0, min(ys)) * 1.1, max(ys) * 1.2 if max(ys) > 0 else 1)
    return save(f, name)

def car(ax, x, y, s=1.0, col=BLUE):
    ax.add_patch(FancyBboxPatch((x, y + 0.25 * s), 2.4 * s, 0.7 * s, boxstyle="round,pad=0,rounding_size=0.2", fc=col, ec=NAVY, lw=2))
    ax.add_patch(FancyBboxPatch((x + 0.5 * s, y + 0.95 * s), 1.3 * s, 0.5 * s, boxstyle="round,pad=0,rounding_size=0.2", fc="#9DB7D8", ec=NAVY, lw=2))
    for dx in (0.5, 1.9): ax.add_patch(Circle((x + dx * s, y + 0.25 * s), 0.25 * s, fc=INK))

import circuits as cc

def series(name, comps, cell_label=None, extra=None, w=6.4, h=4.0):
    """rectangular loop: cell on the bottom, components spaced along the top. comps: list of (kind, label) with kind R, L, A, V"""
    f, ax = blank(w, h, (0, 10), (0, 6.2))
    cc.wire(ax, [(1, 1), (1, 5), (9, 5), (9, 1), (1, 1)])
    cc.cell(ax, 5, 1, label=cell_label)
    n = len(comps)
    for i, (k, t) in enumerate(comps):
        x = 1 + 8 * (i + 1) / (n + 1)
        if k == "R": cc.resistor(ax, x, 5, label=t)
        elif k == "L": cc.lamp(ax, x, 5, label=t)
        else: cc.meter(ax, x, 5, k); lbl(ax, x, 5.75, t, 13)
    if extra: extra(ax)
    return save(f, name)

def parallel(name, branches, cell_label=None, total=None, w=6.4, h=4.4):
    f, ax = blank(w, h, (0, 10), (0, 7))
    ys = [6.0 - i * (4.2 / max(1, len(branches) - 1)) * 0.6 for i in range(len(branches))] if len(branches) > 1 else [4]
    top, bot = max(ys), min(ys)
    cc.wire(ax, [(1, 0.8), (1, top), (3, top)]); cc.wire(ax, [(9, top), (9, 0.8), (1, 0.8)])
    cc.wire(ax, [(3, bot), (3, top)]); cc.wire(ax, [(7, bot), (7, top)]); cc.wire(ax, [(7, top), (9, top)])
    for y, (k, t) in zip(ys, branches):
        cc.wire(ax, [(3, y), (7, y)])
        if k == "R": cc.resistor(ax, 5, y, label=t)
        else: cc.lamp(ax, 5, y, label=t)
    cc.cell(ax, 5, 0.8, label=cell_label)
    if total: lbl(ax, 1.9, (top + 0.8) / 2, total, 14, RED, ha="left")
    return save(f, name)
