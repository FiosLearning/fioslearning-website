"""Builds the decks.  python3 build.py 5 [6 ...] | all    Output: chemistry/teach/chNN-teaching-slides.pptx"""
import importlib, json, os, sys
import deck, extra, more
from deck import Art, Deck, HERE, ROOT, render_art
from art import *
import posters1, posters2, posters3
PO = {**posters1.PO, **posters2.PO, **posters3.PO}
CR = json.load(open(HERE + '/img/credits.json')) if os.path.exists(HERE + '/img/credits.json') else {}
SIMS = {'atom': 'Build an atom', 'shape': 'Shapes of molecules', 'gas': 'Gas laws', 'rate': 'Rate of reaction', 'equil': 'Equilibrium', 'titr': 'Titration', 'cell': 'Galvanic cell'}

class Kit:
    """The pictures for one chapter: the poster drawings, new drawings and photos."""
    def __init__(s, n): s.n, s.p = n, PO[n]
    def hero(s, alt): return Art(alt, s.p['hero'], (1122, 630), None)
    def scene(s, alt): c = s.p['bg'].split(','); return Art(alt, f'<defs><linearGradient id="bgx" x2=".4" y2="1"><stop stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient></defs><rect width="1122" height="640" fill="url(#bgx)"/>' + s.p['hero'], (1122, 640), None)
    def mini(s, i, alt, n=None): return Art(alt, PO[n or s.n]['m'][i][0])
    def svg(s, alt, body, w=660, h=450, bg='#eef4f8'): a = Art(alt, body, (w, h), bg); a.vb = (w, h); return a
    def small(s, alt, body): return s.svg(alt, body, 330, 215)  # for the narrow boxes on a compare slide
    def photo(s, key, alt=None): return Art(alt or CR[key]['alt'], photo=key)
    def pick(s, key, other): return s.photo(key) if key in CR else other
    student = property(lambda s: Art('Cartoon student thinking', person(150, 520, 1.35, '#8fd3ff', ['#e0a578', '#8d5a3b', '#f1c7a5'][s.n % 3], ['#4a2f1b', '#1b1b1b', '#b5532a'][s.n % 3], 'sad', False) + bub(150, 90, ['Is this', 'right?'], 150, 215, 44), (300, 520), '#dfeef6'))

def links(n, sim, labs):
    E = {e['n']: e['title'] for e in deck.EXPS}
    r = [(f'Simulation: {SIMS[k]}', f'#sim-{k}', 'Change it and see what happens') for k in sim] + [('Virtual experiment', f'#lab-{k}', E[k]) for k in labs[:2]]
    return (r + [('Flashcards', '#fc-%02d' % n, 'Every key word in this chapter'), ('Quick quiz', '#quiz-%02d' % n, 'Marks itself and explains each answer'), ('Chapter page', '#ch%02d' % n, 'Notes, worksheets and exam questions')])[:4]

def finish(d, k, tf, qi, words, parts, scheme, tip, sims, labs, tickets):
    """The closing slides that every chapter shares."""
    tf = [more.TF.get(d.n, {}).get(i, t) for i, t in enumerate(tf)]
    d.truefalse(tf); d.mistakes(k.student); _, end = d.board(qi, words); d.link(end, d.exam(parts, scheme, tip)); d.exam2(); d.recap(more.RECAP[d.n]); d.online(links(d.n, sims, labs)); d.exit(*tickets)

def make(n):
    m = importlib.import_module('ch%02d' % n); k = Kit(n)
    for go in (0, 1):  # the first pass collects the drawings, the second places them
        d = Deck(n, k.p['bg'].split(','), CR)
        if not go: d.pic = lambda a, x, y, w, h, **z: type('Q', (), dict(box=(x, y, w, h)))()
        m.build(d, k); getattr(extra, f'x{n}', lambda d, k: None)(d, k)
        for t, a in more.MOVE.get(n, []): d.move(t, a)
        getattr(more, f'y{n}')(d, k); d.at(); finish(d, k, **m.END); d.credits()
        if not go: render_art()
    return d

if __name__ == '__main__':
    a = sys.argv[1:]; os.makedirs(ROOT + '/chemistry/teach', exist_ok=True)
    for n in (range(1, 27) if a == ['all'] else map(int, a)):
        d = make(n); f = f'{ROOT}/chemistry/teach/ch{n:02d}-teaching-slides.pptx'; d.save(f); print(n, len(d.p.slides), 'slides', os.path.getsize(f) // 1024, 'KB')
