"""Slide builder for the LC Chemistry teaching PowerPoints. See README.md."""
import copy, hashlib, io, json, math, os, random, re, subprocess, sys
from lxml import etree
import segno
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR as TH
from pptx.enum.shapes import MSO_SHAPE as S
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, HERE + '/art']
from anim import add_timing
CHEM = os.path.join(ROOT, 'chemistry'); CACHE = os.environ.get('ART_CACHE', '/tmp/chem_art'); SITE = 'https://fioslearning.github.io/fioslearning-website/chemistry/'
J = lambda f: json.load(open(os.path.join(CHEM, f), encoding='utf-8'))
from extra import TITLES as HLT, PARTS as HLP
from more import HL as HL2, MISTAKES
for _n, _t in HL2.items(): HLT[_n] = HLT.get(_n, []) + _t
DEFS, NOTES, QUIZ, EXPS, NUM = J('defs.json'), J('notes.json'), J('quiz.json'), J('exps.json'), J('practice.json')['num']
EXAM = [x for x in J('practice.json')['docs'] if x['k'] == 'exam']
TITLES = {c['n']: c['title'] for c in J('manifest.json')['chapters']}
W, H, M = 13.333, 7.5, 0.6
INK, CREAM, WHITE, GOLD, GREEN, RED = '14263F', 'F7F5EE', 'FFFFFF', 'FFD166', '1B6B3A', 'B3261E'
STRAND = lambda n: 'A83A17' if n < 5 else '1D4E89' if n < 8 else '5B3E96' if n < 11 else '8A5A00' if n < 17 else '0B6E6E' if n < 20 else '1B6B3A' if n < 23 else '9B1C31'
FONT = {b: '/usr/share/fonts/truetype/crosextra/Carlito-%s.ttf' % ('Bold' if b else 'Regular') for b in (0, 1)}
_f = {}
def width(s, z, b):
    f = _f.setdefault(b, ImageFont.truetype(FONT[b], 200)); return f.getlength(s) * z / 200 / 72

def nlines(t, w, z, b):
    n = 0
    for para in t.split('\n'):
        cur = ''; n += 1
        for word in para.split(' '):
            nxt = (cur + ' ' + word).strip()
            if width(nxt, z, b) > w and cur: n += 1; cur = word
            else: cur = nxt
            if width(word, z, b) > w: return 999
    return n

def fit(t, w, h, hi, lo, b, gap=0):
    """Largest size in points that fits the box. Fails loudly if even the smallest does not."""
    for z in range(hi, lo - 1, -1):
        if nlines(t, w * .97, z, b) * z * 1.22 / 72 + t.count('\n') * gap / 72 <= h: return z
    raise ValueError(f'does not fit {w:.1f}x{h:.1f} at {lo}pt: {t}')

def mix(c, k):  # tint towards white
    return ''.join('%02X' % round(int(c[i:i + 2], 16) * k + 255 * (1 - k)) for i in (0, 2, 4))

def nb(t):  # keep numbers with their units, and simple reaction arrows with their neighbours
    t = re.sub(r'(\d) %', r'\1%', t)
    return re.sub(r'(\d) (?=(?:g|kg|mg|cm³|L|mol|K|°C|kJ|J|kPa|Pa|M|V|s|min|marks?|nm|m³|m)\b)', '\\1\u00a0', t)

# ---------- art ----------
JOBS = {}
def art_path(svg, vw, vh, bg):
    k = hashlib.md5(f'{vw}{vh}{bg}{svg}'.encode()).hexdigest()[:16]; p = f'{CACHE}/{k}.png'
    if not os.path.exists(p):
        z = 1280 / vw
        JOBS[k] = dict(out=p, w=1280, h=round(vh * z), svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="1280" height="{round(vh * z)}">' + (f'<rect width="{vw}" height="{vh}" fill="{bg}"/>' if bg else '') + svg + '</svg>')
    return p

def render_art():
    if not JOBS: return
    os.makedirs(CACHE, exist_ok=True); json.dump(list(JOBS.values()), open(CACHE + '/jobs.json', 'w'))
    css = os.environ.get('ART_FONTS') or CACHE + '/none.css'; open(css, 'a').close()
    subprocess.run(['node', HERE + '/render.js', CACHE + '/jobs.json', css], check=True)
    for j in JOBS.values():
        im = Image.open(j['out']); (im.quantize(200, method=Image.Quantize.FASTOCTREE) if im.mode == 'RGBA' and im.getextrema()[3][0] < 255 else im.convert('RGB').quantize(200)).save(j['out'])
    JOBS.clear()

class Art:
    """A drawing (svg) or a photo (key in img/credits.json), with alt text."""
    def __init__(s, alt, svg=None, vb=(330, 225), bg='#eef4f8', photo=None):
        s.alt, s.photo = alt, photo
        if photo:
            s.path = f'{HERE}/img/{photo}.jpg'; w, h = Image.open(s.path).size; s.ar = w / h
        else: s.path = art_path(svg, *vb, bg); s.ar = vb[0] / vb[1]

# ---------- template ----------
def template():
    p = Presentation(); p.slide_width, p.slide_height = Inches(W), Inches(H)
    ls = p.slide_layouts; keep = {'Title Only', 'Title Slide'}
    for l in list(ls):
        if l.name not in keep: ls.remove(l)
    mst = p.slide_master
    th = next(r.target_part for r in mst.part.rels.values() if r.reltype == RT.THEME); x = th.blob.decode('utf8')
    cols = dict(dk1=INK, lt1=WHITE, dk2=INK, lt2=CREAM, accent1='A83A17', accent2='1D4E89', accent3='5B3E96', accent4='8A5A00', accent5='0B6E6E', accent6='1B6B3A', hlink='FFFFFF', folHlink='8FA0B8')
    for k, v in cols.items(): x = re.sub(rf'<a:{k}>.*?</a:{k}>', f'<a:{k}><a:srgbClr val="{v}"/></a:{k}>', x, flags=re.S)
    x = re.sub(r'(<a:(?:clrScheme|fontScheme|theme)[^>]* name=)"[^"]*"', r'\1"FIOS Chemistry"', x); th._blob = x.encode('utf8')
    for sh in list(mst.placeholders) + [q for l in ls for q in l.placeholders]:
        t = sh.placeholder_format.type
        if str(t).startswith(('DATE', 'FOOTER')): sh._element.getparent().remove(sh._element)
        elif str(t).startswith('SLIDE_NUMBER'):
            sh.left, sh.top, sh.width, sh.height = Inches(11.73), Inches(7.05), Inches(1), Inches(.3)
        elif str(t).startswith(('TITLE', 'CENTER_TITLE')):
            sh.left, sh.top, sh.width, sh.height = Inches(M), Inches(.78), Inches(W - 2 * M), Inches(.75)
        elif str(t).startswith('BODY') : sh.left, sh.top, sh.width, sh.height = Inches(M), Inches(1.7), Inches(W - 2 * M), Inches(5)
        elif str(t).startswith('SUBTITLE'): sh._element.getparent().remove(sh._element)
    bg = mst._element.cSld.find(qn('p:bg'))
    if bg is not None: mst._element.cSld.remove(bg)
    mst._element.cSld.insert(0, etree.fromstring('<p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:bgPr><a:solidFill><a:schemeClr val="bg2"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'))
    ts = mst._element.find('.//' + qn('p:titleStyle') + '/' + qn('a:lvl1pPr')); ts.set('algn', 'l'); d = ts.find(qn('a:defRPr')); d.set('sz', '3400'); d.set('b', '1')
    return p

class Deck:
    def __init__(s, n, colors, credits):
        s.n, s.c, s.p, s.cr = n, STRAND(n), template(), credits; s.used = []; s.colors = colors; s._at = None
        s.p.core_properties.title = f'Chapter {n}: {TITLES[n]}'; s.p.core_properties.author = 'FIOS Learning'; s.p.core_properties.subject = 'Leaving Cert Chemistry teaching slides'

    # -- basics --
    def slide(s, title, kick, notes, dark=False, tcol=None, tw=None):
        sl = s.p.slides.add_slide(next(l for l in s.p.slide_layouts if l.name == 'Title Only')); s.s = sl; s.place(); sl._main, sl._trig = [], []
        t = sl.shapes.title
        z = fit(title, tw or W - 2 * M, .75, 36, 26, 1) if not dark else 40
        t.text_frame.text = title; t.text_frame.word_wrap = True; t.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = t.text_frame._txBody.bodyPr; [bp.set(k, '0') for k in ('lIns', 'rIns', 'tIns', 'bIns')]
        r = t.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(z); s.col(r.font.color, WHITE if dark else INK)
        if tw: t.left, t.top, t.width, t.height = Inches(M), Inches(.78), Inches(tw), Inches(.75)
        if kick and not dark: s.box(kick, M, .36, width(kick, 15, 1) + .4, .36, s.c, WHITE, 15, 15, b=1, al='c', r=.5, ln=None, pad=.05)
        if not dark:
            s.text(f'FIOS Learning · Leaving Cert Chemistry · Chapter {s.n}', M, 7.08, 6, .28, 11, 11, c='5A6B80')
            s.number()
        sl.notes_slide.notes_text_frame.text = notes.strip()
        if any(title.startswith(t) for t in HLT.get(s.n, [])): s.hl()
        return sl

    def titles(s): return [x.shapes.title.text for x in s.p.slides]
    def at(s, title=None):
        """The next slides go straight after the slide with this title, or the last one that starts with it. at() goes back to the end."""
        if title is None: s._at = None; return
        T = s.titles(); s._at = (T.index(title) if title in T else max(i for i, t in enumerate(T) if t.startswith(title))) + 1
    def place(s):
        if s._at is not None: l = s.p.slides._sldIdLst; e = l[-1]; l.remove(e); l.insert(s._at, e); s._at += 1
    def move(s, title, after):
        l = s.p.slides._sldIdLst; T = s.titles(); e = l[next(i for i, t in enumerate(T) if t.startswith(title))]; a = l[max(i for i, t in enumerate(T) if t.startswith(after))]; l.remove(e); a.addnext(e)

    def hl(s): s.box('Higher Level', W - M - 1.75, .36, 1.75, .36, '5B3E96', WHITE, 15, 15, b=1, al='c', r=.5, ln=None, pad=.05, name='Higher Level')

    def number(s):
        b = s.text('0', 11.73, 7.08, 1, .28, 11, 11, c='5A6B80', al='r'); pa = b.text_frame.paragraphs[0]._p; r = pa.find(qn('a:r'))
        f = etree.SubElement(pa, qn('a:fld')); f.set('id', '{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}'); f.set('type', 'slidenum'); f.append(r.find(qn('a:rPr'))); tx = etree.SubElement(f, qn('a:t')); tx.text = str(len(s.p.slides)); pa.replace(r, f)

    def col(s, c, v):
        m = {INK: TH.TEXT_1, WHITE: TH.BACKGROUND_1, CREAM: TH.BACKGROUND_2, 'A83A17': TH.ACCENT_1, '1D4E89': TH.ACCENT_2, '5B3E96': TH.ACCENT_3, '8A5A00': TH.ACCENT_4, '0B6E6E': TH.ACCENT_5, '1B6B3A': TH.ACCENT_6}
        if v in m: c.theme_color = m[v]
        else: c.rgb = RGBColor.from_string(v)

    def box(s, t, x, y, w, h, fill, c=INK, hi=22, lo=15, b=0, al='l', r=.12, ln=INK, lw=2, shape=None, pad=.14, va='m', name=None, gap=0, sh=False):
        q = s.s.shapes.add_shape(shape or (S.ROUNDED_RECTANGLE if r else S.RECTANGLE), Inches(x), Inches(y), Inches(w), Inches(h))
        if shape is None and r: q.adjustments[0] = r if r == .5 else min(.5, r / min(w, h))
        if fill: q.fill.solid(); s.col(q.fill.fore_color, fill)
        else: q.fill.background()
        if ln: q.line.width = Pt(lw); s.col(q.line.color, ln)
        else: q.line.fill.background()
        st = q._element.find(qn('p:style'))
        if st is not None: q._element.remove(st)
        if t: s.fill_text(q, nb(t), w - 2 * pad, h - .08, c, hi, lo, b, al, va, pad, gap)
        if name: q.name = name
        return q

    def fill_text(s, q, t, w, h, c, hi, lo, b, al, va, pad, gap=0):
        f = q.text_frame; f.word_wrap = True; bp = f._txBody.bodyPr
        for k, v in (('lIns', pad), ('rIns', pad), ('tIns', .04), ('bIns', .04)): bp.set(k, str(int(v * 914400)))
        f.vertical_anchor = dict(t=MSO_ANCHOR.TOP, m=MSO_ANCHOR.MIDDLE, b=MSO_ANCHOR.BOTTOM)[va]
        z = fit(t.replace('**', ''), w, h, hi, lo, b, gap)
        for i, para in enumerate(t.split('\n')):
            p = f.paragraphs[0] if i == 0 else f.add_paragraph(); p.alignment = dict(l=PP_ALIGN.LEFT, c=PP_ALIGN.CENTER, r=PP_ALIGN.RIGHT)[al]
            if i and gap: p.space_before = Pt(gap)
            for k, part in enumerate(para.split('**')):
                if not part: continue
                r = p.add_run(); r.text = part; r.font.size = Pt(z); r.font.bold = bool(b or k % 2); s.col(r.font.color, c)
        return z

    def text(s, t, x, y, w, h, hi=22, lo=14, c=INK, b=0, al='l', va='m', gap=0, name=None):
        q = s.s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); s.fill_text(q, nb(t), w, h, c, hi, lo, b, al, va, 0, gap)
        if name: q.name = name
        return q

    def pic(s, a, x, y, w, h, frame=True, cover=False, r=.14):
        """Places the picture inside the box (or crops it to fill the box), keeping its proportions."""
        q = s.s.shapes.add_picture(a.path if not a.photo else s.photo_file(a, w / h if cover else None), Inches(x), Inches(y))
        ar = w / h if cover else a.ar; ww, hh = (w, w / ar) if w / ar <= h else (h * ar, h)
        q.left, q.top, q.width, q.height = Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2), Inches(ww), Inches(hh)
        if frame:
            q.auto_shape_type = S.ROUNDED_RECTANGLE; g = q._element.spPr.find(qn('a:prstGeom')); av = g.find(qn('a:avLst'))
            if av is None: av = etree.SubElement(g, qn('a:avLst'))
            gd = etree.SubElement(av, qn('a:gd')); gd.set('name', 'adj'); gd.set('fmla', 'val %d' % (r / min(ww, hh) * 100000))
            q.line.width = Pt(2.5); s.col(q.line.color, INK)
        q._element.nvPicPr.cNvPr.set('descr', a.alt); q.name = 'Picture'
        if a.photo and a.photo not in s.used: s.used.append(a.photo)
        q.box = (x + (w - ww) / 2, y + (h - hh) / 2, ww, hh); return q

    def photo_file(s, a, ar):
        im = Image.open(a.path)
        if ar:
            w, h = im.size
            if w / h > ar: k = round(h * ar); im = im.crop(((w - k) // 2, 0, (w - k) // 2 + k, h))
            else: k = round(w / ar); t = round((h - k) * s.cr[a.photo].get('cy', .5)); im = im.crop((0, t, w, t + k))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=82); b.seek(0); return b

    def show(s, *items): s.s._main.append([(i if isinstance(i, tuple) else (i, 'fade')) for i in items])
    def on(s, trigger, *items): s.s._trig.append((trigger, [(i if isinstance(i, tuple) else (i, 'fade')) for i in items]))
    def done(s): add_timing(s.s, s.s._main, s.s._trig)
    def disc(s, t, x, y, d, fill, c=WHITE, z=20, ln=INK, name=None): return s.box(t, x, y, d, d, fill, c, z, 10, b=1, al='c', shape=S.OVAL, pad=.01, ln=ln, name=name)
    def ask(s, q, a, y=6.02, h=.86, x=M, w=W - 2 * M):
        """A question strip. The answer covers the prompt when you click."""
        l = w * .5
        s.box('', x, y, w, h, GOLD); s.disc('?', x + .14, y + (h - .56) / 2, .56, INK, WHITE, 24)
        s.text(q, x + .85, y + .05, l - .95, h - .1, 21, 15, b=1)
        g = s.box('Discuss, then click to check', x + l, y + .07, w - l - .08, h - .14, WHITE, '5A6B80', 18, 14, al='c')
        v = s.box(a, x + l, y + .07, w - l - .08, h - .14, GREEN, WHITE, 21, 14, b=1, al='c', name='Answer'); s.on(g, v); s.show(v)

    def bg_image(s, colors):
        a, b = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in colors]; im = Image.new('RGB', (320, 180))
        im.putdata([tuple(round(a[k] + (b[k] - a[k]) * (x / 320 * .35 + y / 180 * .65)) for k in range(3)) for y in range(180) for x in range(320)])
        f = io.BytesIO(); im.resize((960, 540)).save(f, 'JPEG', quality=92); f.seek(0)
        q = s.s.shapes.add_picture(f, 0, 0, Inches(W), Inches(H)); q._element.nvPicPr.cNvPr.set('descr', ''); q.name = 'Background'
        s.s.shapes._spTree.remove(q._element); s.s.shapes._spTree.insert(2, q._element)

    def link(s, shape, slide=None, url=None):
        if slide is not None: shape.click_action.target_slide = slide
        else: shape.click_action.hyperlink.address = url

    # -- slide types --
    def cover(s, hook, hero, sections):
        s.slide(TITLES[s.n], None, f'Chapter {s.n}: {TITLES[s.n]}\nIn this deck: ' + '; '.join(sections) + '.\n\nHow the slides work:\nQuestions stay on screen until you click. Press Next (space or arrow) to show an answer, or click the boxes, cards and options themselves.\nOn the game board, click a number to open its question.\nEvery slide has notes with timings and answers.\nThe deck is meant for several classes. Stop at any point and pick up from there.', dark=True)
        s.bg_image(s.colors); t = s.s.shapes.title; ti = TITLES[s.n]; z = fit(ti, 4.5, 2.6, 46, 28, 1); t.left, t.top, t.width, t.height = Inches(M), Inches(1.75), Inches(4.5), Inches(2.6)
        t.text_frame.paragraphs[0].runs[0].font.size = Pt(z); t.text_frame.vertical_anchor = MSO_ANCHOR.TOP
        s.box(f'Leaving Cert Chemistry · Chapter {s.n}', M, 1.0, width(f'Leaving Cert Chemistry · Chapter {s.n}', 16, 1) + .5, .42, GOLD, INK, 16, 16, b=1, al='c', r=.5, ln=None)
        s.pic(hero, 5.35, .7, 7.55, 4.5, frame=False)
        s.box(hook, M, 5.45, W - 2 * M, 1.0, WHITE, INK, 30, 20, b=1, al='c', r=.2)
        s.text('FIOS Learning', M, 6.78, 5, .35, 14, 14, c=WHITE, b=1); s.done()

    def starter(s, title, a, scene, qs, ans, notes=''):
        s.slide(title, 'Think, pair, share', f'(5 minutes)\nOne minute alone, two minutes in pairs, then share.\nClick once for the answer.\nAnswer: {ans}\n{notes}')
        s.pic(a, M, 1.75, 6.0, 4.05, cover=bool(a.photo)); s.text(scene, 6.95, 1.75, 5.78, 1.15, 22, 17, va='t')
        h = 2.8 / len(qs)
        for i, q in enumerate(qs):
            y = 3.05 + i * h; s.box(q, 6.95, y, 5.78, h - .12, WHITE, INK, 22, 16, b=1, pad=.75); s.disc(str(i + 1), 7.05, y + (h - .12 - .5) / 2, .5, s.c, z=18)
        g = s.box('Discuss, then click to check', M, 6.0, W - 2 * M, .9, mix(GREEN, .15), GREEN, 20, 15, b=1, al='c'); v = s.box(ans, M, 6.0, W - 2 * M, .9, GREEN, WHITE, 22, 15, b=1, al='c', name='Answer'); s.on(g, v); s.show(v); s.done()

    def outcomes(s, items):
        s.slide('What you will be able to do', 'Learning outcomes', '(2 minutes)\nRead them together. Students pick the one they feel least sure about and come back to it on the exit ticket.')
        n = len(items); cols = 2; rows = math.ceil(n / 2); h = 5.0 / rows
        for i, t in enumerate(items):
            x = M + (i % 2) * 6.17; y = 1.8 + (i // 2) * h; s.box(t, x, y, 5.96, h - .22, WHITE, INK, 23, 17, pad=1.0); s.disc(str(i + 1), x + .18, y + (h - .22 - .64) / 2, .64, s.c, z=24)
        s.done()

    def keywords(s, ts):
        ds = [next(d for d in DEFS if d['c'] == s.n and d['t'] == t) for t in ts]
        s.slide('Key words: click a card to flip it', 'Key words', '(6 minutes)\nClick any card to turn it over. Students say the meaning first.\nPress Next to turn over every card at once.\n' + '\n'.join(f"{d['t']}: {d['d']}" for d in ds))
        k = 4 if len(ds) == 8 else 3; w = (W - 2 * M - .25 * (k - 1)) / k; bk = []
        for i, d in enumerate(ds):
            x = M + (i % k) * (w + .25); y = 1.8 + (i // k) * 2.55
            f = s.box(d['t'] + (' (HL)' if d.get('hl') else ''), x, y, w, 2.35, s.c, WHITE, 28, 17, b=1, al='c', r=.18, name='Card ' + d['t'])
            b = s.box(d['p'] if len(d['p']) > 25 else d['d'], x, y, w, 2.35, WHITE, INK, 22, 15, al='c', r=.18, name='Meaning of ' + d['t']); s.on(f, b); bk.append(b)
        s.show(*bk); s.done()

    def points(s, pts, x, y, w, h):
        n = len(pts); hh = min(h / n, 1.15); y += (h - hh * n) / 2; z = min(fit(p.replace('**', ''), w - .55, hh - .12, 23, 15, 1 if '**' in p else 0) for p in map(nb, pts))
        for i, p in enumerate(pts):
            s.box('', x, y + i * hh + hh / 2 - .13, .26, .26, s.c, shape=S.OVAL, ln=INK, lw=1.5); s.text(p, x + .52, y + i * hh, w - .52, hh, z, 15)

    def picture(s, title, a, pts, ask=None, note='', kick='Look and learn', flip=False):
        s.slide(title, kick, f'(4 minutes)\n{note}\n' + (f'Ask: {ask[0]}\nAnswer: {ask[1]}' if ask else ''))
        h = 4.1 if ask else 5.0; w = min(h * a.ar, 7.3) if not a.photo else 6.2; x = W - M - w if flip else M
        s.pic(a, x, 1.75, w, h, cover=bool(a.photo)); s.points(pts, M if flip else M + w + .4, 1.75, W - 2 * M - w - .4, h)
        if ask: s.ask(*ask)
        s.done()

    def compare(s, title, cols, ask=None, note='', kick='Compare'):
        """cols: (heading, art or None, points)"""
        s.slide(title, kick, f'(5 minutes)\n{note}\n' + (f'Ask: {ask[0]}\nAnswer: {ask[1]}' if ask else ''))
        n = len(cols); w = (W - 2 * M - .3 * (n - 1)) / n; h = 4.1 if ask else 5.1
        for i, (hd, a, pts) in enumerate(cols):
            x = M + i * (w + .3); s.box('', x, 1.75, w, h, WHITE, r=.16); c = [s.c, INK, '0B6E6E' if s.c != '0B6E6E' else '8A5A00', '5B3E96'][i]
            s.box(hd, x + .12, 1.87, w - .24, .5, c, WHITE, 22, 15, b=1, al='c', ln=None); y = 2.45; r = h - .8
            if a: ph = min(r * .56, (w - .3) / a.ar) if not a.photo else r * .56; s.pic(a, x + .15, y, w - .3, ph, cover=bool(a.photo), r=.08); y += ph + .06; r -= ph + .06
            s.text('\n'.join(pts), x + .2, y, w - .4, r, 20, 14, al='c' if a else 'l', gap=5)
        if ask: s.ask(*ask)
        s.done()

    def flow(s, title, steps, note='', kick='Step by step', a=None):
        """Numbered steps that appear one click at a time."""
        s.slide(title, kick, '(6 minutes)\nAsk what comes next before each click.\n' + note + '\n' + '\n'.join(f'{i + 1}. {h}: {t}' for i, (h, t) in enumerate(steps)))
        n = len(steps)
        if a:
            s.pic(a, M, 1.75, 5.6, 5.1, cover=bool(a.photo)); h = 5.1 / n
            for i, (hd, t) in enumerate(steps):
                y = 1.75 + i * h; s.wait(6.5, y, 6.23, h - .12, i, 6.6, y + (h - .12 - .5) / 2, .5); b = s.box(f'**{hd}.** {t}', 6.5, y, 6.23, h - .12, WHITE, INK, 20, 14, pad=.74); d = s.disc(str(i + 1), 6.6, y + (h - .12 - .5) / 2, .5, s.c, z=18); s.show(b, d)
        else:
            k = 2 if n in (2, 4) else 3; rows = math.ceil(n / k); w = (W - 2 * M - .3 * (k - 1)) / k; h = 5.0 / rows
            for i, (hd, t) in enumerate(steps):
                x = M + (i % k) * (w + .3); y = 1.8 + (i // k) * h; hh = h - .22
                s.wait(x, y, w, hh, i, x + .15, y + .15, .55, .16); b = s.box('', x, y, w, hh, WHITE, r=.16); d = s.disc(str(i + 1), x + .15, y + .15, .55, s.c, z=20)
                u = s.text(hd, x + .85, y + .12, w - 1, .62, 22, 15, b=1); v = s.text(t, x + .2, y + .82, w - .4, hh - .92, 21, 14, va='t'); s.show(b, d, u, v)
        s.done()

    def table(s, title, hdr, rows, note='', kick='Fill in the table', a=None, guess=True, widths=None):
        s.slide(title, kick, '(5 minutes)\nStudents fill in the table in their copies first. Each click shows a row.\n' + note + '\n' + '\n'.join(' | '.join(r) for r in rows))
        W0 = W - 2 * M - (4.6 if a else 0); k = len(hdr); ws = [v * W0 / sum(widths) for v in widths] if widths else [W0 * (.3 if k == 3 else .36 if k == 2 else 1 / k)] + [W0 * ((.7 / 2) if k == 3 else .64 if k == 2 else 1 / k)] * (k - 1); h = min(5.05 / (len(rows) + 1), 1.12)
        xs = [M + sum(ws[:i]) for i in range(k)]
        for x, w, t in zip(xs, ws, hdr): s.box(t, x, 1.78, w - .08, h - .08, s.c, WHITE, 22, 14, b=1, al='c', r=.08)
        for j, r in enumerate(rows):
            y = 1.78 + (j + 1) * h; hide = []
            for i, (x, w, t) in enumerate(zip(xs, ws, r)):
                if i and guess: s.box('?', x, y, w - .08, h - .08, 'FBFAF6', '5A6B80', 20, 13, al='c', r=.08, lw=1.25, ln='B9C2CF')
                q = s.box(t, x, y, w - .08, h - .08, mix(s.c, .13) if i == 0 else WHITE, INK, 23, 13, b=i == 0, al='l' if i else 'c', r=.08, lw=1.25)
                if i: hide.append(q)
            if guess: s.show(*hide)
        if a: s.pic(a, W - M - 4.35, 1.78, 4.35, min(5.0, h * (len(rows) + 1) - .08) if a.photo else 5.0, cover=bool(a.photo))
        s.done()

    def label(s, title, a, labs, note='', kick='Label the diagram'):
        """labs: (x, y, name) in the drawing's own units. Click a number to see its name."""
        s.slide(title, kick, '(5 minutes)\nStudents write 1 to ' + str(len(labs)) + ' in their copies and name each part.\nClick a number on the picture, or its row, to show the name. Press Next to show them all.\n' + note + '\n' + '\n'.join(f'{i + 1}. {l[2]}' for i, l in enumerate(labs)))
        vw = a.vb[0]; q = s.pic(a, M, 1.75, 7.6, 5.1); bx, by, bw, bh = q.box; n = len(labs); h = min(5.1 / n, .85); rx = bx + bw + .4; rw = W - M - rx; al = []
        for i, (x, y, t) in enumerate(labs):
            yy = 1.75 + i * h; d = s.disc(str(i + 1), bx + x / vw * bw - .24, by + y / vw * bw - .24, .48, GOLD, INK, 18, name=f'Number {i + 1}')
            s.disc(str(i + 1), rx, yy + (h - .1 - .5) / 2, .5, GOLD, INK, 18); g = s.box('?', rx + .65, yy, rw - .65, h - .1, WHITE, '5A6B80', 22, 14, al='c')
            v = s.box(t, rx + .65, yy, rw - .65, h - .1, GREEN, WHITE, 21, 13, b=1, al='c', name='Label ' + t); s.on(d, v); s.on(g, v); al.append(v)
        s.show(*al); s.done()

    def sort(s, title, bins, items, note='', kick='Sort it'):
        """Click an item and it slides into its box."""
        s.slide(title, kick, '(5 minutes)\nStudents vote on each one, then click it. It slides to the correct box.\nPress Next to move every one.\n' + note + '\n' + '\n'.join(f'{b}: ' + ', '.join(t for t, k in items if k == i) for i, b in enumerate(bins)))
        n = len(bins); w = (W - 2 * M - .3 * (n - 1)) / n; cnt = [0] * n; k = 4; iw = (W - 2 * M - .2 * (k - 1)) / k; nr = math.ceil(len(items) / k); ih = .62
        mx = max(sum(1 for _, b in items if b == i) for i in range(n)); two = n == 2; per = 2 if two else 1; top = 1.72 + nr * (ih + .1) + .12; bh = 6.9 - top
        cs = [s.c, INK, '0B6E6E' if s.c != '0B6E6E' else '8A5A00']
        for i, b in enumerate(bins): s.box('', M + i * (w + .3), top, w, bh, mix(cs[i], .13), r=.16); s.box(b, M + i * (w + .3) + .12, top + .1, w - .24, .48, cs[i], WHITE, 21, 14, b=1, al='c', ln=None)
        sw = (w - .24 - .12 * (per - 1)) / per; use = min(iw, sw); rows = math.ceil(mx / per); rh = (bh - .72) / rows
        assert rh >= ih - .02, (title, 'too many items', rh)
        rnd = items[:]; random.Random(s.n).shuffle(rnd); mv = []
        for j, (t, b) in enumerate(rnd):
            x = M + (j % k) * (iw + .2) + (iw - use) / 2; y = 1.72 + (j // k) * (ih + .1); c = cnt[b]; cnt[b] += 1
            tx = M + b * (w + .3) + .12 + (c % per) * (sw + .12) + (sw - use) / 2; ty = top + .66 + (c // per) * rh + (rh - ih) / 2
            q = s.box(t, x, y, use, ih - .04, WHITE, INK, 18, 12, b=1, al='c', pad=.06, name='Item ' + t); m = (q, ('move', (tx - x) / W, (ty - y) / H)); s.on(q, m); mv.append(m)
        s.show(*mv); s.done()

    def worked(s, title, q, steps, ans, a=None, note=''):
        s.slide(title, 'Worked example', f'(6 minutes)\nEach click shows one line. Ask for the next line before you click.\n{note}\nQuestion: {q}\n' + '\n'.join(steps) + f'\nAnswer: {ans}')
        w = W - 2 * M - (4.3 if a else 0); s.box(q, M, 1.75, w, 1.25, mix(s.c, .13), INK, 23, 16, b=1); n = len(steps); h = min(2.85 / n, .8)
        for i, t in enumerate(steps):
            y = 3.15 + i * h; s.disc(str(i + 1), M, y + (h - .46) / 2, .46, mix(s.c, .13), s.c, 17, ln=s.c); d = s.disc(str(i + 1), M, y + (h - .46) / 2, .46, s.c, z=17); v = s.text(t, M + .65, y, w - .65, h, 24, 15); s.show(d, v)
        s.box('Answer: ?', M, 6.08, w, .8, mix(GREEN, .15), GREEN, 24, 16, b=1, al='c')
        s.show(s.box('Answer: ' + ans, M, 6.08, w, .8, GREEN, WHITE, 26, 16, b=1, al='c', name='Answer'))
        if a: s.pic(a, W - M - 4.05, 1.75, 4.05, 5.13, cover=bool(a.photo))
        s.done()

    def turn(s, nums, title='Your turn'):
        """Questions from the site's calculation practice, by number."""
        P = [next(x for x in NUM if x['n'] == n) for n in nums]
        s.slide(title, 'Calculate', '(8 minutes)\nStudents work alone, then compare with a partner. Click a green button, or press Next, for each full answer.\nMore of these are in Calculation practice on the site.\n' + '\n'.join(f"{p['q']}\nWorking: " + '; '.join(p['w']) for p in P))
        n = len(P); w = (W - 2 * M - .3 * (n - 1)) / n
        if all(p.get('hl') for p in P) and not any(title.startswith(t) for t in HLT.get(s.n, [])): s.hl()
        for i, p in enumerate(P):
            x = M + i * (w + .3); s.box('', x, 1.75, w, 5.1, WHITE, r=.16); s.box(['First', 'Then', 'Challenge'][i], x + .15, 1.9, 1.5, .4, [s.c, INK, '5B3E96'][i], WHITE, 16, 14, b=1, al='c', r=.5, ln=None)
            s.text(p['q'].replace('N_A', 'Avogadro constant').replace(' Type the number, with a minus sign if it is negative.', ''), x + .2, 2.4, w - .4, 1.95, 22, 14, va='t'); wk = [z for z in p['w']]; full = '\n'.join(wk) + ('' if re.sub(r'\s', '', p['a']) in re.sub(r'\s', '', wk[-1]) else '\n' + p['a'])
            g = s.box('Show the working', x + .15, 4.45, w - .3, 2.25, mix(GREEN, .15), GREEN, 20, 15, b=1, al='c'); v = s.box(full, x + .15, 4.45, w - .3, 2.25, GREEN, WHITE, 21, 12, al='c', gap=3, name='Working'); s.on(g, v); s.show(v)
        s.done()

    def practical(s, n, a, steps, ask, extra=''):
        x = next(e for e in EXPS if e['n'] == n); t = x['title']; k = 'Student experiment'
        s.slide(t, k, f"(One double class)\nAim: {x['aim']}\nYou need: {x['app']}\nMethod:\n" + '\n'.join(f'{i + 1}. {m}' for i, m in enumerate(x['method'])) + '\n' + '\n'.join(f'{q}: {v}' for q, v in x['teach'].items()) + '\nDo your own risk assessment before the class.\n' + extra)
        w = min(3.95 * a.ar, 5.9) if not a.photo else 5.4; s.pic(a, M, 1.75, w, 3.95, cover=bool(a.photo)); X = M + w + .35; ww = W - M - X; h = 3.95 / len(steps)
        for i, u in enumerate(steps):
            y = 1.75 + i * h; s.wait(X, y, ww, h - .09, i, X + .1, y + (h - .09 - .46) / 2, .46); b = s.box(u, X, y, ww, h - .09, WHITE, INK, 20, 14, pad=.68); d = s.disc(str(i + 1), X + .1, y + (h - .09 - .46) / 2, .46, s.c, z=17); s.show(b, d)
        s.ask(*ask, y=5.9, h=.95); s.done()

    def vote(s, i, extra=''):
        """i is the position of the question among the chapter's quiz questions."""
        q = [x for x in QUIZ if x['c'] == s.n][i]; L = 'ABCD'
        s.slide('Vote: A, B, C or D', 'Hands up', f"(3 minutes)\nStudents hold up cards or fingers. Click the option the class picked: it shows a tick or a cross.\nPress Next for the answer.\n{q['q']}\nAnswer: {L[q['a']]}, {q['o'][q['a']]}. {q['e']}\n{extra}")
        if q.get('hl'): s.hl()
        s.box(q['q'], M, 1.75, W - 2 * M, 1.2, mix(s.c, .13), INK, 28, 18, b=1, al='c'); ok = None
        for k, o in enumerate(q['o']):
            x = M + (k % 2) * 6.17; y = 3.15 + (k // 2) * 1.38; g = s.box(o, x, y, 5.96, 1.2, WHITE, INK, 25, 16, pad=1.05, name='Option ' + L[k]); d = s.disc(L[k], x + .2, y + .25, .7, s.c, z=26)
            r = k == q['a']; v = s.box(('✓  ' if r else '✗  ') + ('Yes: ' if r else 'Not this one: ') + o, x, y, 5.96, 1.2, GREEN if r else RED, WHITE, 24, 14, b=1, al='c', name='Feedback ' + L[k]); s.on(g, v); s.on(d, v)
            if r: ok = v
        s.show(ok, s.box(q['e'], M, 5.98, W - 2 * M, .9, GOLD, INK, 21, 14, b=1, al='c', name='Reason')); s.done()

    def truefalse(s, items):
        s.slide('True or false? Stand up, sit down', 'Move', '(4 minutes)\nStand for true, sit for false. Click a statement, or press Next, for each answer.\n' + '\n'.join(f"{t} {'True' if v else 'False'}. {w}" for t, v, w in items))
        h = 5.1 / len(items)
        for i, (t, v, w) in enumerate(items):
            y = 1.75 + i * h; g = s.box(t, M, y, 6.3, h - .14, WHITE, INK, 22, 15, b=1, pad=.2); s.box('True or false?', 7.05, y, 5.68, h - .14, 'FBFAF6', '5A6B80', 20, 14, al='c', ln='B9C2CF'); r = s.box(f"**{'True' if v else 'False'}.** {w}", 7.05, y, 5.68, h - .14, GREEN if v else RED, WHITE, 20, 14, name='Answer'); s.on(g, r); s.show(r)
        s.done()

    def mistakes(s, person):
        ms = [m[:2] for m in NOTES[str(s.n)]['m'] + MISTAKES.get(s.n, [])][:4]; s.slide('Spot the mistake', 'Fix it', '(5 minutes)\nEach student below has made a common mistake. The class corrects it in their own words, then click the bubble.\n' + '\n'.join(f'{a} Correct: {b}' for a, b in ms)); n = len(ms); h = 5.1 / n; s.pic(person, M, 1.75, 2.9, 5.1, cover=False)
        for i, (a, b) in enumerate(ms):
            y = 1.75 + i * h; g = s.box('“' + a + '”', 3.8, y, 8.93, h - .14, WHITE, INK, 24, 16, b=1, al='c', r=.3); s.box('', 3.55, y + h / 2 - .2, .26, .26, WHITE, shape=S.ISOSCELES_TRIANGLE).rotation = 270
            v = s.box('✓  ' + b, 3.8, y, 8.93, h - .14, GREEN, WHITE, 24, 15, b=1, al='c', r=.3, name='Correction'); s.on(g, v); s.show(v)
        s.done()

    def board(s, qi, words):
        Q = [x for x in QUIZ if x['c'] == s.n]; qs = [dict(k='Warm up', q=Q[i]) for i in qi[:3]] + [dict(k='Think', q=Q[i]) for i in qi[3:6]] + [dict(k='Key words', d=next(d for d in DEFS if d['c'] == s.n and d['t'] == w)) for w in words]
        b = s.slide('Pick a number: team game', 'Game board', '(12 minutes)\nTwo to four teams. A team picks a number, and you click it to open the question.\nClick “Back to the board” after each one. Used numbers fade.\nA wrong answer passes to the next team.\nUse “End the game” when you are finished.')
        tiles = []
        for c in range(3):
            x = M + c * 4.12; s.box(qs[c * 3]['k'], x, 1.75, 3.9, .6, s.c, WHITE, 24, 18, b=1, al='c')
            for r in range(3): tiles.append(s.box(str((r + 1) * 100), x, 2.5 + r * 1.22, 3.9, 1.08, INK, WHITE, 40, 40, b=1, al='c', name=f"Tile {qs[c * 3]['k']} {(r + 1) * 100}"))
        end = s.box('End the game', 9.7, 6.28, 3.03, .56, GOLD, INK, 20, 16, b=1, al='c', r=.5, name='End the game'); s.text('Write each team’s score on the board.', M, 6.28, 8, .56, 18, 15)
        s.done(); made = []
        for i, e in enumerate(qs):
            pts = (i % 3 + 1) * 100
            if 'q' in e:
                q = e['q']; ans = 'ABCD'[q['a']] + ': ' + q['o'][q['a']]; sl = s.slide(q['q'] if False else f"{e['k']} for {pts}", 'Game', f"{q['q']}\nAnswer: {ans}. {q['e']}")
                if q.get('hl'): s.hl()
                s.box(q['q'], M, 1.75, W - 2 * M, 1.35, mix(s.c, .13), INK, 28, 18, b=1, al='c')
                for k, o in enumerate(q['o']): x = M + (k % 2) * 6.17; y = 3.3 + (k // 2) * .95; s.box(o, x, y, 5.96, .8, WHITE, INK, 23, 14, pad=.8); s.disc('ABCD'[k], x + .13, y + .14, .52, s.c, z=20)
                t = f'{ans}. {q["e"]}'
            else:
                d = e['d']; sl = s.slide(f"Key words for {pts}", 'Game', f"Which word means: {d['d']}\nAnswer: {d['t']}"); s.hl() if d.get('hl') else None; s.box('Which key word means this?', M, 1.75, W - 2 * M, .7, mix(s.c, .13), INK, 26, 18, b=1, al='c')
                s.box(d['d'], M, 2.6, W - 2 * M, 2.45, WHITE, INK, 32, 18, al='c', r=.2, pad=.5); t = d['t']
            g = s.box('Click for the answer', M, 5.3, W - 2 * M, .95, mix(GREEN, .15), GREEN, 22, 18, b=1, al='c'); v = s.box(t, M, 5.3, W - 2 * M, .95, GREEN, WHITE, 26, 15, b=1, al='c', name='Answer'); s.on(g, v); s.show(v)
            bk = s.box('Back to the board', 9.7, 6.42, 3.03, .52, GOLD, INK, 19, 16, b=1, al='c', r=.5, name='Back to the board'); s.link(bk, b); s.done(); made.append(sl)
        for t, sl in zip(tiles, made):
            s.link(t, sl); r = t.text_frame.paragraphs[0].runs[0]._r.find(qn('a:rPr')); rid = b.part.relate_to(sl.part, RT.SLIDE)
            for f in r.findall(qn('a:solidFill')): r.remove(f)
            h = etree.SubElement(r, qn('a:hlinkClick')); h.set(qn('r:id'), rid); h.set('action', 'ppaction://hlinksldjump')
        return b, end

    def exam(s, parts, scheme, tip, no=''):
        parts = [(('(HL) ' if i in HLP.get(s.n, []) else '') + q, m) for i, (q, m) in enumerate(parts)]
        s.slide('Exam-style question' + no, 'Write it', '(10 minutes, in silence)\nThis is an original question in the style of the exam, not a past paper question.\nThe next slide has the marking.\n' + '\n'.join(f'{q} ({m})' for q, m in parts)); first = s.s
        n = len(parts); tot = sum(m for _, m in parts); h = 4.35 / n
        for i, (q, m) in enumerate(parts):
            y = 1.75 + i * h; s.box(q, M, y, 10.75, h - .14, WHITE, INK, 24, 15, pad=.85); s.disc('abcde'[i], M + .16, y + (h - .14 - .54) / 2, .54, s.c, z=20); s.box(f'{m} marks', 11.5, y, 1.23, h - .14, mix(s.c, .13), INK, 19, 13, b=1, al='c', pad=.03)
        s.box(f'**{tot} marks.** Tip: {tip}', M, 6.18, W - 2 * M, .7, GOLD, INK, 21, 15); s.done()
        s.slide('Mark it like an examiner' + no, 'Marking', '(6 minutes)\nSwap copies. Each click shows the marking for one part.\nMarks here are our own suggestion, to practise with.\n' + '\n'.join(f"({'abcde'[i]}) {t}" for i, t in enumerate(scheme)))
        for i, t in enumerate(scheme):
            h2 = 5.1 / n; y = 1.75 + i * h2; s.disc('abcde'[i], M, y + (h2 - .14 - .6) / 2, .6, s.c, z=22); g = s.box('Click to show the marking', M + .8, y, W - 2 * M - .8, h2 - .14, 'FBFAF6', '5A6B80', 20, 14, al='c', ln='B9C2CF'); v = s.box(t, M + .8, y, W - 2 * M - .8, h2 - .14, WHITE, INK, 23, 13, pad=.2, name='Marking'); s.on(g, v); s.show(v)
        s.done(); return first

    def wait(s, x, y, w, h, i, dx, dy, dd, r=.12):
        """An empty numbered place that shows the class a step is still to come."""
        s.box('', x, y, w, h, 'FBFAF6', ln='B9C2CF', r=r); s.disc(str(i + 1), dx, dy, dd, mix(s.c, .13), s.c, 17, ln=s.c)

    def exam2(s):
        """The chapter's question from the site's exam practice, with its marking."""
        q = next(x for x in EXAM if x['c'] == s.n)['items'][0]; P = q['parts']; n = len(P); tot = q['marks']; stem = ' '.join(q['q']); m = lambda v: f"{v} mark{'s' if v > 1 else ''}"
        s.slide('Exam-style question 2', 'Write it', '(12 minutes, in silence)\nThis is an original question in the style of the exam, not a past paper question.\nIt is also in Exam questions on the site.\nThe next slide has the marking.\n' + stem + '\n' + '\n'.join(f"{p['id']} {p['q']} ({p['marks']})" for p in P))
        s.box(stem, M, 1.7, W - 2 * M, 1.12, mix(s.c, .13), INK, 21, 13, b=1, pad=.2); h = 4.0 / n
        for i, p in enumerate(P):
            y = 2.95 + i * h; s.box(('(HL) ' if p.get('hl') else '') + p['q'], M, y, 10.75, h - .1, WHITE, INK, 22, 13, pad=.8); s.disc('abcdef'[i], M + .16, y + (h - .1 - .5) / 2, .5, s.c, z=18); s.box(m(p['marks']), 11.5, y, 1.23, h - .1, mix(s.c, .13), INK, 18, 12, b=1, al='c', pad=.03)
        s.done(); s.slide('Mark question 2', 'Marking', '(6 minutes)\nSwap copies. Each click shows the answer to one part.\nMarks here are our own suggestion, to practise with.\n' + '\n'.join(f"{p['id']} {' '.join(p['a'])}" for p in P)); h = 5.1 / n
        for i, p in enumerate(P):
            y = 1.75 + i * h; s.disc('abcdef'[i], M, y + (h - .14 - .6) / 2, .6, s.c, z=22); g = s.box('Click to show the answer', M + .8, y, 9.95, h - .14, 'FBFAF6', '5A6B80', 20, 14, al='c', ln='B9C2CF'); v = s.box(' '.join(p['a']), M + .8, y, 9.95, h - .14, WHITE, INK, 22, 13, pad=.2, name='Marking'); s.on(g, v); s.show(v)
            s.box(m(p['marks']), 11.5, y, 1.23, h - .14, mix(s.c, .13), INK, 18, 12, b=1, al='c', pad=.03)
        s.done()

    def recap(s, items):
        """Six questions on the whole chapter. Click one for its answer."""
        s.slide('Six things to remember', 'Recap', '(5 minutes)\nGive pairs one minute to answer all six from memory. Then click a card, or press Next, for each answer.\nUse it again at the start of the next class.\n' + '\n'.join(f'{q} {a}' for q, a in items)); w = (W - 2 * M - .5) / 3
        for i, (q, a) in enumerate(items):
            x = M + (i % 3) * (w + .25); y = 1.8 + (i // 3) * 2.55; g = s.box(q, x, y, w, 2.35, mix(s.c, .13), INK, 24, 16, b=1, al='c', r=.18, name=f'Question {i + 1}'); v = s.box(f'{q}\n**{a}**', x, y, w, 2.35, GREEN, WHITE, 22, 14, al='c', r=.18, gap=6, name=f'Answer {i + 1}'); s.on(g, v); s.show(v)
        s.done()

    def online(s, extra):
        s.slide('Try it on your phone or laptop', 'On the website', '(Homework or 10 minutes in class)\nStudents scan the code, or click a button to open it from this slide.\n' + '\n'.join(f'{t}: {SITE}{u}' for t, u, _ in extra))
        f = io.BytesIO(); segno.make(SITE + '#ch%02d' % s.n, error='m').save(f, kind='png', scale=16, border=2, dark='#' + INK, light='#ffffff'); f.seek(0)
        q = s.s.shapes.add_picture(f, Inches(M), Inches(1.75), Inches(4.4), Inches(4.4)); q._element.nvPicPr.cNvPr.set('descr', f'QR code for the Chapter {s.n} page'); q.line.width = Pt(2.5); s.col(q.line.color, INK)
        s.text(f'Scan for the Chapter {s.n} page', M, 6.25, 4.4, .5, 20, 16, b=1, al='c'); h = 5.1 / len(extra)
        for i, (t, u, d) in enumerate(extra):
            y = 1.75 + i * h; s.box('', 5.4, y, 7.33, h - .18, WHITE, r=.16); s.text(t, 5.65, y + .08, 4.6, (h - .3) * .5, 24, 16, b=1); s.text(d, 5.65, y + .06 + (h - .3) * .5, 4.8, (h - .3) * .5, 18, 13)
            b = s.box('Open', 10.75, y + (h - .18 - .6) / 2, 1.75, .6, s.c, WHITE, 20, 18, b=1, al='c', r=.5, name='Open ' + t); s.link(b, url=SITE + u)
        s.done()

    def exit(s, a, b, c):
        s.slide('Exit ticket: 3, 2, 1', 'Before you go', '(4 minutes)\nStudents write this on a slip of paper and hand it to you at the door. Use the answers to plan the start of the next class.')
        for i, (n, t) in enumerate(((3, a), (2, b), (1, c))):
            y = 1.8 + i * 1.7; s.box(t, 2.2, y, W - M - 2.2, 1.5, WHITE, INK, 28, 18, r=.2, pad=.35); s.disc(str(n), M, y + .05, 1.4, [s.c, INK, GOLD][i], INK if i == 2 else WHITE, 48)
        s.done()

    def credits(s):
        s.slide('Sources and photo credits', 'Credits', 'Drawings and text: FIOS Learning.')
        L = ['Drawings, questions and text: FIOS Learning.'] + [f"{c['what']}: {c['a']}, {c['L']}, {c['src']}" + (' (cropped)' if 'crop' not in c else '') for c in (s.cr[k] for k in s.used)] + (['Photo page addresses are in the notes below this slide.'] if s.used else [])
        s.text('\n'.join(L), M, 1.8, W - 2 * M, 5.0, 20, 12, va='t', gap=8)
        s.s.notes_slide.notes_text_frame.text = 'Drawings and text: FIOS Learning.\n' + '\n'.join(f"{s.cr[k]['what']}: {s.cr[k]['u']}" for k in s.used); s.done()

    def save(s, f):
        for i, x in enumerate(s.p.slides, 1):
            for e in x._element.iter(qn('a:fld')): e.find(qn('a:t')).text = str(i)
        s.p.save(f)
