"""Simple circuit-symbol helpers for matplotlib diagrams (used from Chapter 20)."""
from art import *

W = dict(color=INK, lw=2.2, solid_capstyle="round")

def wire(ax, pts):
    xs, ys = zip(*pts); ax.plot(xs, ys, **W)

def cell(ax, x, y, vertical=False, label=None):
    """Cell centred at (x, y) in a horizontal wire: long thin + plate on the left."""
    ax.add_patch(Rectangle((x - 0.22, y - 0.45), 0.44, 0.9, fc="white", ec="none", zorder=3))
    ax.plot([x - 0.1, x - 0.1], [y - 0.42, y + 0.42], color=INK, lw=2, zorder=4)
    ax.plot([x + 0.1, x + 0.1], [y - 0.22, y + 0.22], color=INK, lw=5, zorder=4)
    ax.text(x - 0.3, y + 0.45, "+", fontsize=14, color=RED, ha="center", zorder=4)
    if label: ax.text(x, y - 0.75, label, ha="center", fontsize=13, color=INK)

def resistor(ax, x, y, vertical=False, label=None, w=1.0, h=0.4):
    if vertical: w, h = h, w
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=INK, lw=2, zorder=3))
    if label: ax.text(x + (0.45 if vertical else 0), y + (0 if vertical else 0.4), label, ha="left" if vertical else "center", va="center" if vertical else "bottom", fontsize=13, color=INK)

def meter(ax, x, y, ch, label=None, color=BLUE):
    ax.add_patch(Circle((x, y), 0.32, fc="white", ec=INK, lw=2, zorder=3))
    ax.text(x, y, ch, ha="center", va="center", fontsize=14, fontweight="bold", color=color, zorder=4)
    if label: ax.text(x, y - 0.55, label, ha="center", va="top", fontsize=12, color=color)

def lamp(ax, x, y, label=None):
    ax.add_patch(Circle((x, y), 0.3, fc="white", ec=INK, lw=2, zorder=3))
    d = 0.21; ax.plot([x - d, x + d], [y - d, y + d], color=INK, lw=1.8, zorder=4); ax.plot([x - d, x + d], [y + d, y - d], color=INK, lw=1.8, zorder=4)
    if label: ax.text(x, y + 0.4, label, ha="center", fontsize=13, color=INK)

def arrow(ax, x0, y0, x1, y1, text=None, color=RED, off=(0, 0.25)):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=color, lw=2, mutation_scale=16), zorder=5)
    if text: ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], text, ha="center", fontsize=13, color=color)

def dot(ax, x, y): ax.plot(x, y, "o", color=INK, ms=7, zorder=5)
