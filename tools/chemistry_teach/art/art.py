"""Small drawing kit for the A3 posters. Every function returns an SVG string."""
import html, math, random
INK = '#14263f'
COL = {'H': '#ffffff', 'O': '#e8453c', 'C': '#4a4f5c', 'N': '#3f7be0', 'Cl': '#4bbf5a', 'Na': '#a06be0', 'S': '#f5c93a', 'Br': '#b5532a', 'F': '#9be36b', 'Mg': '#6fc7b8', 'Li': '#d96bd0', 'Fe': '#d9822b', 'Be': '#b7d96b', 'B': '#f2a7a0'}
e = html.escape

def T(x, y, s, z=22, f=INK, a='middle', w=700, ff='Source Sans 3', rot=0):
    r = f' transform="rotate({rot} {x} {y})"' if rot else ''
    q = f"'{ff}','DejaVu Sans'"
    return f'<text x="{x}" y="{y}" font-size="{z}" fill="{f}" text-anchor="{a}" font-weight="{w}" font-family="{q}"{r}>{e(s)}</text>'

def lines(x, y, ls, z=22, f=INK, a='middle', w=700, gap=1.2):
    return ''.join(T(x, y + i * z * gap, s, z, f, a, w) for i, s in enumerate(ls))

def big(x, y, s, z=40, f=INK, a='middle'):
    return T(x, y, s, z, f, a, 800, 'Sora')

def pill(x, y, s, z=23, bg='#fff', f=INK):
    n = sum(.33 if c in "ilj.,'’ ()|:tf" else .72 if c in 'MWmw' or c.isupper() else .53 for c in s)
    w = n * z + z * 1.15
    return f'<rect x="{x - w / 2}" y="{y - z * .95}" width="{w}" height="{z * 1.6}" rx="{z * .8}" fill="{bg}"/>' + T(x, y + z * .18, s, z, f)

def L(x1, y1, x2, y2, c=INK, w=4, d=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{d}"' if d else '') + '/>'

def P(d, f='none', s=INK, w=4, x=''):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'

def R(x, y, w, h, f='#fff', s=INK, sw=4, r=8, x_=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {x_}/>'

def O(x, y, r, f='#fff', s=INK, w=4, ry=None, x_=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{f}" stroke="{s}" stroke-width="{w}" {x_}/>'

def face(x, y, r, m='happy', c=INK):
    k = r / 40
    s = O(x - 13 * k, y - 6 * k, 5 * k, c, 'none', 0) + O(x + 13 * k, y - 6 * k, 5 * k, c, 'none', 0)
    d = {'happy': f'M{x - 14 * k} {y + 8 * k}Q{x} {y + 24 * k} {x + 14 * k} {y + 8 * k}', 'sad': f'M{x - 12 * k} {y + 18 * k}Q{x} {y + 5 * k} {x + 12 * k} {y + 18 * k}'}
    return s + (O(x, y + 13 * k, 7 * k, c, 'none', 0) if m == 'wow' else P(d[m], 'none', c, 4 * k))

def B(x, y, r, c, s='', m='', z=None, f=None):
    """Atom or ion ball, with an optional label or a face."""
    dark = c in ('#4a4f5c', '#3f7be0', '#b5532a', '#e8453c', '#a06be0', INK, '#1d4e89')
    f = f or ('#fff' if dark else INK)
    h = O(x, y, r, c, INK, max(2, r / 11)) + O(x - r * .35, y - r * .45, r * .28, '#fff', 'none', 0, r * .17, 'opacity=".55"')
    if m: h += face(x, y, r, m, f)
    if s: h += T(x, y + (z or r * .8) * .35, s, z or r * .8, f, w=800)
    return h

def bd(x1, y1, x2, y2, n=1, c=INK, w=8):
    d = math.hypot(x2 - x1, y2 - y1); ox, oy = -(y2 - y1) / d, (x2 - x1) / d
    return ''.join(L(x1 + ox * k, y1 + oy * k, x2 + ox * k, y2 + oy * k, c, w) for k in {1: [0], 2: [-9, 9], 3: [-13, 0, 13]}[n])

def ar(x1, y1, x2, y2, c='#ffd166', w=9):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = f'{x2},{y2} {bx - h * .62 * math.sin(a)},{by + h * .62 * math.cos(a)} {bx + h * .62 * math.sin(a)},{by - h * .62 * math.cos(a)}'
    return L(x1, y1, bx, by, c, w) + f'<polygon points="{p}" fill="{c}"/>'

def carc(x1, y1, x2, y2, bend, c='#ffd166', w=8):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; d = math.hypot(x2 - x1, y2 - y1)
    qx, qy = mx - (y2 - y1) / d * bend, my + (x2 - x1) / d * bend
    a = math.atan2(y2 - qy, x2 - qx); h = w * 2.6; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = f'{x2},{y2} {bx - h * .62 * math.sin(a)},{by + h * .62 * math.cos(a)} {bx + h * .62 * math.sin(a)},{by - h * .62 * math.cos(a)}'
    return P(f'M{x1} {y1}Q{qx} {qy} {bx} {by}', 'none', c, w) + f'<polygon points="{p}" fill="{c}"/>'

def bub(x, y, ls, tx, ty, z=23, bg='#fff'):
    """Speech bubble centred on x, y with its tail at tx, ty."""
    w = max(len(s) for s in ls) * z * .5 + 36; h = len(ls) * z * 1.2 + 24
    return f'<polygon points="{x - 14},{y} {x + 14},{y} {tx},{ty}" fill="{bg}"/>' + f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="20" fill="{bg}"/>' + lines(x, y - h / 2 + 12 + z * .92, ls, z)

def star(x, y, r, c='#ffd166', n=10, k=.55):
    p = ' '.join(f'{x + (r if i % 2 == 0 else r * k) * math.sin(i * math.pi / n):.1f},{y - (r if i % 2 == 0 else r * k) * math.cos(i * math.pi / n):.1f}' for i in range(2 * n))
    return f'<polygon points="{p}" fill="{c}"/>'

GL = 'rgba(255,255,255,.35)'
def beaker(x, y, w, h, c, f=.6):
    """Bottom left corner at x, y."""
    t = y - h * f
    return P(f'M{x} {t}H{x + w}V{y - 12}Q{x + w} {y} {x + w - 12} {y}H{x + 12}Q{x} {y} {x} {y - 12}Z', c, 'none', 0) + P(f'M{x - 10} {y - h}L{x} {y - h + 10}V{y - 12}Q{x} {y} {x + 12} {y}H{x + w - 12}Q{x + w} {y} {x + w} {y - 12}V{y - h + 10}L{x + w + 10} {y - h}', GL, INK, 5) + ''.join(L(x + w - 22, y - h * k, x + w - 6, y - h * k, INK, 3) for k in (.25, .45, .65))

def flask(x, y, s, c, f=.45, extra=''):
    """Conical flask: base centre at x, y. Height 190 * s."""
    hw = 80 * s; nh = 60 * s; bh = 130 * s; nw = 20 * s; k = f; ww = hw - (hw - nw) * k; t = y - bh * k
    return P(f'M{x - ww} {t}H{x + ww}L{x + hw} {y - 8}Q{x + hw} {y} {x + hw - 10} {y}H{x - hw + 10}Q{x - hw} {y} {x - hw} {y - 8}Z', c, 'none', 0) + extra + P(f'M{x - nw - 6 * s} {y - bh - nh}H{x + nw + 6 * s}M{x - nw} {y - bh - nh}V{y - bh}L{x - hw} {y - 12}Q{x - hw - 2} {y} {x - hw + 12} {y}H{x + hw - 12}Q{x + hw + 2} {y} {x + hw} {y - 12}L{x + nw} {y - bh}V{y - bh - nh}', GL, INK, 5)

def vflask(x, y, s, c, f=1):
    """Volumetric flask: base centre at x, y."""
    r = 62 * s
    return O(x, y - r, r, c, INK, 5) + R(x - 11 * s, y - 280 * s, 22 * s, 170 * s, GL, INK, 5, 3) + R(x - 9 * s, y - 210 * s, 18 * s, 108 * s, c, 'none', 0, 0) + L(x - 20 * s, y - 212 * s, x + 20 * s, y - 212 * s, '#e8453c', 5) + R(x - 14 * s, y - 296 * s, 28 * s, 20 * s, '#e8453c', INK, 4, 4)

def bur(x, y, h, c, f=.7, w=30):
    """Burette: top centre at x, y; tip is at y + h + 62."""
    return R(x - w / 2, y + h * (1 - f), w, h * f, c, 'none', 0, 0) + R(x - w / 2, y, w, h, GL, INK, 5, 4) + ''.join(L(x - w / 2, y + h * k / 10, x - (4 if k % 5 else -4), y + h * k / 10, INK, 2.5) for k in range(1, 10)) + R(x - 6, y + h, 12, 60, c, INK, 4, 3) + R(x - 26, y + h + 14, 52, 16, '#e8453c', INK, 4, 6)

def tube(x, y, h, c, f=.5, w=46, ppt=''):
    """Test tube: bottom centre at x, y."""
    q = w / 2; t = y - h * f
    p = P(f'M{x - q} {t}V{y - q}A{q} {q} 0 0 0 {x + q} {y - q}V{t}Z', c, 'none', 0)
    if ppt: p += P(f'M{x - q} {y - q - 14}Q{x} {y - q - 30} {x + q} {y - q - 14}V{y - q}A{q} {q} 0 0 1 {x - q} {y - q}Z', ppt, 'none', 0)
    return p + P(f'M{x - q - 6} {y - h}H{x + q + 6}M{x - q} {y - h}V{y - q}A{q} {q} 0 0 0 {x + q} {y - q}V{y - h}', GL, INK, 5)

def flame(x, y, s, c='#ff8a1f', c2='#ffe27a'):
    """Base centre at x, y. Height 120 * s."""
    f = lambda k, col: P(f'M{x} {y - 120 * s * k}C{x + 14 * s * k} {y - 80 * s * k} {x + 44 * s * k} {y - 62 * s * k} {x + 36 * s * k} {y - 24 * s * k}C{x + 30 * s * k} {y} {x - 30 * s * k} {y} {x - 36 * s * k} {y - 24 * s * k}C{x - 42 * s * k} {y - 58 * s * k} {x - 12 * s * k} {y - 74 * s * k} {x} {y - 120 * s * k}Z', col, 'none', 0)
    return f(1, c) + f(.6, c2)

def bunsen(x, y, s, c='#ff8a1f', c2='#ffe27a'):
    """Base centre at x, y."""
    return flame(x, y - 104 * s, s, c, c2) + R(x - 11 * s, y - 108 * s, 22 * s, 96 * s, '#9aa5b5', INK, 4, 3) + R(x - 15 * s, y - 44 * s, 30 * s, 18 * s, '#6b7788', INK, 4, 3) + R(x - 42 * s, y - 14 * s, 84 * s, 14 * s, '#6b7788', INK, 4, 5)

def graph(x, y, w, h, cs, xl, yl, c=INK, z=20):
    """Bottom left corner at x, y. Curves use points from 0 to 1."""
    s = ''
    for pts, col in cs:
        s += P('M' + 'L'.join(f'{x + px * w:.1f} {y - py * h:.1f}' for px, py in pts), 'none', col, 6)
    return ar(x, y, x, y - h - 16, c, 4) + ar(x, y, x + w + 16, y, c, 4) + s + T(x + w / 2, y + z * 1.35, xl, z, c) + T(x - 14, y - h / 2, yl, z, c, rot=-90)

def fn(f, n=40): return [(i / n, f(i / n)) for i in range(n + 1)]
def bubbles(x, y, w, h, n, c='#fff', seed=1, r=(3, 8)):
    q = random.Random(seed); return ''.join(O(x + q.random() * w, y + q.random() * h, q.uniform(*r), 'rgba(255,255,255,.5)', c, 2) for _ in range(n))

def mol(k, x, y, s=1, m=''):
    b = lambda dx, dy, r, el, lab=True: B(x + dx * s, y + dy * s, r * s, COL[el], el if lab else '', '')
    j = lambda x1, y1, x2, y2, n=1: bd(x + x1 * s, y + y1 * s, x + x2 * s, y + y2 * s, n, INK, 8 * s)
    if k == 'H2O': r = b(-36, 34, 22, 'H') + b(36, 34, 22, 'H') + (b(0, 0, 36, 'O') if not m else B(x, y, 36 * s, COL['O'], '', m))
    elif k == 'CO2': r = b(-58, 0, 32, 'O') + b(58, 0, 32, 'O') + b(0, 0, 32, 'C')
    elif k == 'CH4': r = b(0, -48, 21, 'H') + b(-46, 20, 21, 'H') + b(46, 20, 21, 'H') + b(0, 0, 35, 'C') + b(10, 42, 21, 'H')
    elif k == 'NH3': r = b(-42, 26, 21, 'H') + b(42, 26, 21, 'H') + (b(0, 0, 34, 'N') if not m else B(x, y, 34 * s, COL['N'], '', m)) + b(0, 38, 21, 'H')
    elif k in ('H2', 'O2', 'N2', 'Cl2', 'Br2', 'F2'):
        el = k[:-1]; q = 22 if el == 'H' else 32; r = b(-q * .8, 0, q, el) + b(q * .8, 0, q, el)
    elif k == 'HCl': r = b(-34, 0, 22, 'H') + b(12, 0, 38, 'Cl')
    elif k == 'C2H4': r = j(-38, 0, 38, 0, 2) + ''.join(j(a * 38, 0, a * 78, c * 46) + b(a * 78, c * 46, 20, 'H') for a in (-1, 1) for c in (-1, 1)) + b(-38, 0, 32, 'C') + b(38, 0, 32, 'C')
    elif k == 'ethanol': r = ''.join(j(a, 0, a, c) + b(a, c, 20, 'H') for a in (-62, 10) for c in (-58, 58)) + j(-62, 0, -120, 0) + b(-120, 0, 20, 'H') + j(-62, 0, 80, 0) + j(80, 0, 122, -28) + b(122, -28, 20, 'H') + b(-62, 0, 32, 'C') + b(10, 0, 32, 'C') + b(80, 0, 32, 'O')
    elif k == 'benzene':
        pt = [(60 * math.sin(i * math.pi / 3), -60 * math.cos(i * math.pi / 3)) for i in range(6)]
        r = P('M' + 'L'.join(f'{x + a * s} {y + c * s}' for a, c in pt) + 'Z', '#fff', INK, 6 * s) + O(x, y, 34 * s, 'none', INK, 5 * s)
    return r

def hexes(x, y, r, cols, rows, dot='#4a4f5c', c=INK, d=6):
    h = ''; seen = set(); lk = set(); W = r * math.sqrt(3)
    for j in range(rows):
        for i in range(cols):
            cx = x + i * W + (j % 2) * W / 2; cy = y + j * r * 1.5
            pt = [(round(cx + r * math.sin(k * math.pi / 3)), round(cy - r * math.cos(k * math.pi / 3))) for k in range(6)]
            for k in range(6): lk.add(tuple(sorted((pt[k], pt[(k + 1) % 6])))); seen.add(pt[k])
    return ''.join(L(a[0], a[1], b_[0], b_[1], c, 4) for a, b_ in lk) + ''.join(O(a, b_, d, dot, INK, 2) for a, b_ in seen)

def person(x, y, s, coat='#fff', skin='#e0a578', hair='#4a2f1b', m='happy', goggles=True):
    """Scientist: base centre at x, y. Height about 230 * s."""
    h = P(f'M{x - 62 * s} {y}Q{x - 66 * s} {y - 110 * s} {x} {y - 114 * s}Q{x + 66 * s} {y - 110 * s} {x + 62 * s} {y}Z', coat, INK, 5) + P(f'M{x - 18 * s} {y - 112 * s}L{x} {y - 76 * s}L{x + 18 * s} {y - 112 * s}', '#4fc3c3', INK, 4) + L(x, y - 76 * s, x, y, INK, 3)
    h += O(x, y - 176 * s, 52 * s, hair, INK, 5) + O(x, y - 160 * s, 44 * s, skin, INK, 5) + P(f'M{x - 45 * s} {y - 172 * s}Q{x - 20 * s} {y - 212 * s} {x + 45 * s} {y - 174 * s}Q{x + 30 * s} {y - 226 * s} {x - 6 * s} {y - 222 * s}Q{x - 46 * s} {y - 216 * s} {x - 45 * s} {y - 172 * s}Z', hair, 'none', 0)
    h += face(x, y - 154 * s, 38 * s, m)
    if goggles: h += ''.join(O(x + d * 14 * s, y - 160 * s, 14 * s, 'rgba(160,220,255,.45)', INK, 4) for d in (-1, 1))
    return h

def bulb(x, y, s, on=True):
    return (star(x, y, 78 * s, '#ffe27a', 12, .75) if on else '') + O(x, y, 34 * s, '#fff3b0' if on else '#dde3ea', INK, 5) + P(f'M{x - 12 * s} {y + 6 * s}L{x - 5 * s} {y - 10 * s}L{x + 5 * s} {y + 6 * s}L{x + 12 * s} {y - 10 * s}', 'none', '#e07b00', 3) + R(x - 15 * s, y + 31 * s, 30 * s, 22 * s, '#9aa5b5', INK, 4, 4)

def fish(x, y, s, c='#ff9f43', dead=False):
    return P(f'M{x + 40 * s} {y}L{x + 74 * s} {y - 24 * s}V{y + 24 * s}Z', c, INK, 4) + O(x, y, 46 * s, c, INK, 4, 27 * s) + (T(x - 24 * s, y + 5 * s, '×', 30 * s) if dead else O(x - 24 * s, y - 5 * s, 5 * s, INK, 'none', 0))

def therm(x, y, h, f, c='#e8453c'):
    """Thermometer: bulb centre at x, y."""
    return R(x - 9, y - h, 18, h, '#fff', INK, 4, 9) + R(x - 4, y - h * f, 8, h * f, c, 'none', 0, 3) + O(x, y, 17, c, INK, 4)

def sun(x, y, r): return star(x, y, r * 1.7, '#ffd166', 14, .72) + O(x, y, r, '#ffe27a', INK, 4)
def cloud(x, y, s, c='#fff'):
    return P(f'M{x - 60 * s} {y}a28 28 0 0 1 6 -40a40 40 0 0 1 70 -18a32 32 0 0 1 48 26a22 22 0 0 1 -4 34Z' if s == 1 else f'M{x - 60 * s} {y}a{28 * s} {28 * s} 0 0 1 {6 * s} {-40 * s}a{40 * s} {40 * s} 0 0 1 {70 * s} {-18 * s}a{32 * s} {32 * s} 0 0 1 {48 * s} {26 * s}a{22 * s} {22 * s} 0 0 1 {-4 * s} {34 * s}Z', c, INK, 4)
def balloon(x, y, r, c): return P(f'M{x} {y + r}l-7 12h14Z', c, INK, 3) + O(x, y, r, c, INK, 4, r * 1.12) + O(x - r * .35, y - r * .4, r * .16, '#fff', 'none', 0, r * .3, 'opacity=".6"')
def bench(y, c='#5b3a22'): return f'<rect x="0" y="{y}" width="1122" height="{700 - y}" fill="{c}"/><rect x="0" y="{y}" width="1122" height="10" fill="rgba(255,255,255,.25)"/>'
def bench2(y, w=330, c='#d9cdb2'): return f'<rect x="0" y="{y}" width="{w}" height="300" fill="{c}"/>'
def tick(x, y, s=1, c='#1f9d55'): return P(f'M{x - 14 * s} {y}l{10 * s} {12 * s}l{20 * s} {-26 * s}', 'none', c, 8 * s)
def cross(x, y, s=1, c='#d62839'): return L(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, c, 8 * s) + L(x + 12 * s, y - 12 * s, x - 12 * s, y + 12 * s, c, 8 * s)
def nucleus(x, y, s=1, n=6, z=9):
    """n particles, of which at most z are protons."""
    pts = [(-16, -10), (12, -16), (0, 6), (-20, 14), (20, 10), (2, 26), (-2, -30), (28, -8), (-32, 2)][:n]
    return ''.join(B(x + a * s, y + b_ * s, 15 * s, '#e8453c' if i % 2 == 0 and i < 2 * z else '#b9c2cf', '+' if i % 2 == 0 and i < 2 * z else '', z=20 * s) for i, (a, b_) in enumerate(pts))
def orbit(x, y, r, es, c='#8fd3ff', er=11, ring='rgba(255,255,255,.75)', off=0, w=3, ry=None):
    return O(x, y, r, 'none', ring, w, ry) + ''.join(O(x + r * math.cos(off + 2 * math.pi * i / es), y + (ry or r) * math.sin(off + 2 * math.pi * i / es), er, c, INK, 3) for i in range(es))
