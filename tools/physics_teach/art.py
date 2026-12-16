"""Shared drawing helpers for the Physics teaching slides (original diagrams in FIOS colours)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle, Polygon, Arc, Ellipse

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img")
os.makedirs(IMG, exist_ok=True)
NAVY, BLUE, GOLD, INK, MUTE, GREEN, RED, SOFT, TEAL = "#10284A", "#1D4E89", "#E0A800", "#14263F", "#5A6B80", "#2E7D4F", "#B3261E", "#EEF3FA", "#2A9D8F"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.linewidth": 1.4})

def fig(w=8, h=6):
    f, ax = plt.subplots(figsize=(w, h), dpi=150)
    f.patch.set_alpha(0); ax.set_facecolor("none")
    return f, ax

def blank(w=8, h=6, xlim=(0, 10), ylim=(0, 7.5)):
    f, ax = fig(w, h); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect("equal"); ax.axis("off"); return f, ax

def save(f, name):
    p = os.path.join(IMG, name); f.savefig(p, transparent=True, bbox_inches="tight", pad_inches=0.08); plt.close(f); return p

def box(ax, x, y, w, h, text, fc="white", ec=BLUE, tc=INK, size=14, bold=False, r=0.25, lw=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%s" % r, fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=tc, fontsize=size, fontweight="bold" if bold else "normal", wrap=True)

def arrow(ax, x1, y1, x2, y2, col=INK, lw=2.2, ms=18, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, color=col, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0))

def graph(xl, yl, w=7, h=5):
    f, ax = fig(w, h)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.set_xlabel(xl, fontsize=15); ax.set_ylabel(yl, fontsize=15); ax.grid(alpha=.25)
    return f, ax

def exists(name): return os.path.exists(os.path.join(IMG, name))
