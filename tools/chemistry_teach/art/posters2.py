from art import *
W = '#fff'; Y = '#ffd166'
PO = {}

# 10 Conservation of mass
h = L(561, 110, 561, 560, '#c9d2de', 18) + R(430, 548, 262, 26, '#c9d2de', INK, 5, 10) + L(200, 130, 922, 130, '#c9d2de', 16) + O(561, 128, 20, Y, INK, 5)
for x in (235, 887): h += L(x, 134, x - 150, 380, W, 4) + L(x, 134, x + 150, 380, W, 4) + P(f'M{x - 185} 380H{x + 185}Q{x} 450 {x - 185} 380Z', Y, INK, 5)
h += mol('CH4', 130, 310, .85) + mol('O2', 255, 285, .85) + mol('O2', 325, 345, .85) + mol('CO2', 850, 285, .8) + mol('H2O', 800, 340, .72) + mol('H2O', 965, 325, .72)
h += big(235, 500, 'CH₄ + 2O₂', 40, W) + big(887, 500, 'CO₂ + 2H₂O', 40, W) + T(235, 540, '16 g + 64 g = 80 g', 28, Y) + T(887, 540, '44 g + 36 g = 80 g', 28, Y) + big(561, 60, 'Nothing is lost', 40, W)
PO[10] = dict(bg='#b45309,#5c2503', hero=h, m=[
 (R(30, 90, 70, 60, '#b3e6ff') + T(65, 50, 'melting ice', 20) + P('M32 170q35 -14 70 0', 'none', '#5aa9e6', 8) + R(210, 100, 80, 16, '#9aa5b5') + flame(250, 100, .6) + T(250, 170, 'burning Mg', 20) + T(65, 206, 'physical', 22, '#1d6fb8') + T(250, 206, 'chemical', 22, '#d62839'), 'Physical or chemical?', 'Did you make a new substance? If yes, it is a chemical change.'),
 (R(20, 45, 130, 62, '#fff3cd') + big(85, 88, 'H₂O₂', 34) + ar(160, 76, 195, 76, INK, 6) + R(205, 45, 105, 62, '#d4edff') + big(257, 88, 'HO', 34) + T(85, 140, 'molecular', 21) + T(257, 140, 'empirical', 21) + T(165, 192, 'divide by the smallest', 21, '#b45309'), 'Simplest ratio', 'The empirical formula is the simplest whole-number ratio of atoms.'),
 (''.join(R(30 + i * 22, 150 - i * 52, 200, 44, c, r=8) + T(130 + i * 22, 180 - i * 52, s, 21) for i, (s, c) in enumerate((('1  change to moles', '#ffe0b3'), ('2  use the ratio', '#ffd166'), ('3  change to grams', '#ff9f6b')))), 'Three-step sums', 'Moles, ratio, answer. It works for every equation question.')],
 big='Atoms are only rearranged, so the total mass stays the same.', q='Balance this: N₂ + H₂ → NH₃')

# 11 Acids and bases
h = B(250, 270, 130, '#ffe135', '', 'happy') + big(250, 460, 'ACID', 48, '#fff') + T(250, 500, 'proton donor', 32, '#fff') + B(872, 270, 130, '#4f8cff', '', 'wow') + big(872, 460, 'BASE', 48, '#fff') + T(872, 500, 'proton acceptor', 32, '#fff')
h += carc(395, 215, 725, 215, -90, W, 12) + B(560, 150, 46, '#e8453c', 'H⁺', z=36) + bub(215, 65, ['Here, take a proton!'], 235, 145, 28) + bub(900, 65, ['Thanks!'], 880, 145, 28)
h += pill(561, 400, 'HCl + NH₃ → NH₄⁺ + Cl⁻', 32, '#fff') + T(561, 460, 'Brønsted-Lowry theory', 28, '#fff') + T(561, 570, 'Every acid leaves behind its conjugate base: HCl becomes Cl⁻', 29, W)
PO[11] = dict(bg='#2f7d32,#0f3d1a', hero=h, m=[
 (O(60, 90, 42, '#ffe135', ry=32) + P('M100 90l16 -4M20 90l-10 2') + T(60, 160, 'lemon', 21) + R(135, 45, 60, 95, '#f3e9ff', r=10) + R(150, 25, 30, 22, '#7a3b9a', r=4) + T(165, 160, 'vinegar', 21) + R(238, 50, 72, 90, '#4f8cff', r=8) + T(275, 100, 'soda', 22, W) + T(270, 160, 'baking soda', 19) + T(110, 200, 'acids', 23, '#b45309') + T(275, 200, 'base', 23, '#1d4e89'), 'Acids and bases at home', 'Citric acid, ethanoic acid and sodium hydrogencarbonate.'),
 (beaker(25, 165, 115, 120, '#ffd6d6', .75) + ''.join(O(45 + (i * 37) % 80, 95 + (i * 23) % 58, 8, '#e8453c', INK, 2) for i in range(8)) + beaker(190, 165, 115, 120, '#ffd6d6', .75) + ''.join(O(212 + (i * 31) % 78, 95 + i * 13, 8, '#e8453c' if i == 2 else W, INK, 2) for i in range(5)) + T(82, 200, 'strong', 22) + T(247, 200, 'weak', 22), 'Strong or weak?', 'A strong acid splits up completely. A weak acid splits up only a little.'),
 (tube(75, 165, 130, '#d4f1ff', .6, 56) + ''.join(O(62 + (i * 17) % 30, 60 + i * 15, 6, W, INK, 2) for i in range(6)) + R(60, 132, 28, 14, '#8b93a5', r=3) + T(75, 200, 'Zn + acid', 21) + lines(225, 60, ['+ metal → H₂', '+ base → water', '+ carbonate → CO₂'], 21) + T(225, 165, 'always a salt', 24, '#2f7d32'), 'What acids do', 'Metal, base or carbonate: each one makes a salt and something else.')],
 big='An acid gives away a proton (H⁺). A base takes one.', q='What is the conjugate base of H₂SO₄?')

# 12 Volumetric analysis
h = bench(520, '#4a3426') + R(250, 40, 16, 490, '#c9d2de', INK, 4, 4) + R(170, 505, 230, 24, '#c9d2de', INK, 5, 6) + L(258, 190, 345, 190, '#c9d2de', 14) + bur(355, 20, 330, '#dff3ff', .72, 40) + O(355, 440, 6, '#8fd3ff', INK, 2, 9) + flask(355, 600, .95, '#ff9fd0', .5).replace('GL', '') 
h += pill(130, 110, 'Burette: acid', 25) + L(200, 110, 330, 130, W, 3) + pill(140, 300, 'Read at eye level', 25) + pill(560, 560, 'Flask: base + indicator', 25) + pill(545, 400, 'Drop by drop near the end', 25, Y)
h += R(660, 60, 420, 270, 'rgba(255,255,255,.95)', INK, 5, 22) + T(870, 105, 'Colour at the end point', 28) + ''.join(flask(x, 245, .55, c, .55) for x, c in ((720, '#ffd93d'), (820, '#ffab8f'), (930, '#ff9fd0'), (1028, '#f3f8fb'))) + ar(757, 210, 782, 210, INK, 5) + ar(967, 210, 992, 210, INK, 5) + T(770, 283, 'methyl orange', 22) + T(978, 283, 'phenolphthalein', 22) + T(870, 317, 'acid added to base', 20, w=600)
h += O(960, 500, 62, 'rgba(255,255,255,.95)', INK, 5) + '' 
h = h.replace(O(960, 500, 62, 'rgba(255,255,255,.95)', INK, 5), R(740, 385, 340, 100, 'rgba(255,255,255,.95)', INK, 5, 20) + T(910, 447, 'V₁M₁ ÷ n₁ = V₂M₂ ÷ n₂', 31))
PO[12] = dict(bg='#c2185b,#5a0a2c', hero=h, m=[
 (''.join(beaker(20 + i * 104, 165, 80, 90, c, .7) + T(60 + i * 104, 200, s, 21) for i, (c, s) in enumerate((('#7a3b9a', '1 M'), ('#c39be0', '0.1 M'), ('#efe2f8', '0.01 M')))) + carc(65, 55, 155, 55, -26, INK, 5) + carc(170, 55, 260, 55, -26, INK, 5) + T(110, 26, '÷ 10', 20) + T(215, 26, '÷ 10', 20), 'Dilution', 'Add water and the moles stay the same: V₁M₁ = V₂M₂.'),
 (vflask(85, 215, .7, '#8fd3ff') + L(150, 66, 105, 66, '#d62839', 4) + T(158, 74, 'fill to the mark', 21, a='start') + T(158, 130, '250 cm³', 25, a='start') + T(158, 170, 'then mix well', 21, a='start'), 'Standard solution', 'Its concentration is known exactly. Start with a pure, stable solid.'),
 (T(110, 45, 'burette', 21) + tick(35, 40, .7) + T(150, 80, 'own solution', 22, '#1f8a4c') + T(110, 120, 'pipette', 21) + tick(35, 115, .7) + T(150, 152, 'own solution', 22, '#1f8a4c') + T(105, 185, 'flask', 21) + tick(35, 183, .7) + T(170, 212, 'water only', 22, '#1d6fb8') + flask(280, 160, .5, '#8fd3ff', .3), 'Rinse it right', 'Extra solution in the flask would add extra moles, so use water only.')],
 big='A titration uses a known solution to find an unknown one.', q='Why do we remove the funnel from the burette?')

# 13 Acid-base questions
h = ''
st = [('Write the balanced equation', 'n₁ and n₂ are the big numbers', '#ffb3c7'), ('List what you know', 'V₁  M₁  V₂', '#ffd166'), ('Use the formula', 'V₁M₁ ÷ n₁ = V₂M₂ ÷ n₂', '#8fe3a8'), ('Undo the dilution', '× dilution factor', '#8fd3ff'), ('Change the unit', '× M for g L⁻¹, then ÷ 10 for % w/v', '#d9b3ff')]
h += P('M130 60H880Q1040 60 1040 170T880 280H240Q100 280 100 390T240 500H900', 'none', 'rgba(255,255,255,.35)', 62) + P('M130 60H880Q1040 60 1040 170T880 280H240Q100 280 100 390T240 500H900', 'none', W, 5, 'stroke-dasharray="4 20"')
for i, ((a, b, c), (x, y)) in enumerate(zip(st, ((270, 60), (790, 60), (800, 280), (300, 280), (420, 500)))):
    h += R(x - 215, y - 58, 430, 116, c, INK, 5, 24) + O(x - 215, y, 34, W, INK, 5) + big(x - 215, y + 12, str(i + 1), 34) + T(x + 10, y - 8, a, 29, w=800) + T(x + 10, y + 32, b, 23, w=600)
h += star(960, 500, 100, Y, 12, .75) + big(960, 495, 'Full', 32) + big(960, 530, 'marks!', 32)
PO[13] = dict(bg='#3f51b5,#1a2259', hero='<g transform="translate(0 26)">' + h + '</g>', m=[
 (R(25, 60, 70, 110, '#f3e2c2', r=10) + R(45, 38, 30, 24, '#8a5a2b', r=4) + T(60, 122, 'vinegar', 18) + T(60, 200, '0.85 M', 22) + ar(105, 115, 165, 115, INK, 6) + T(135, 95, '1 in 10', 20) + vflask(235, 175, .52, '#fbf3e2') + T(235, 206, '0.085 M', 22), 'Vinegar', 'Titrate the diluted vinegar, then multiply by 10 to go back.'),
 (P('M50 60L95 40L125 80L100 125L55 118Z', '#bfe3ff') + P('M95 40L85 90L125 80M85 90L55 118M85 90L50 60', 'none') + ar(140, 85, 190, 85, INK, 6) + flame(165, 180, .5) + P('M200 120Q250 60 300 120Z', W) + T(85, 165, 'Na₂CO₃.xH₂O', 20) + T(258, 165, 'Na₂CO₃', 20) + T(165, 210, 'x = moles water ÷ moles salt', 20), 'Water in crystals', 'Heat drives off the water. Find x from the two amounts in moles.'),
 (O(85, 90, 66, W) + O(85, 90, 42, '#ffb3b3') + O(85, 90, 18, '#d62839') + ''.join(cross(85 + a, 90 + b, .55, INK) for a, b in ((-5, -5), (6, 2), (-2, 8))) + O(245, 90, 66, W) + O(245, 90, 42, '#ffb3b3') + O(245, 90, 18, '#d62839') + ''.join(cross(245 + a, 90 + b, .55, INK) for a, b in ((36, -34), (44, -26), (34, -22))) + T(85, 184, 'accurate', 21) + T(85, 208, 'and precise', 21) + T(245, 184, 'precise', 21) + T(245, 208, 'not accurate', 21), 'Hit the target', 'Accurate means near the true value. Precise means the repeats agree.')],
 big='Follow the same five steps every time, and show each one.', q='A solution is 0.5 M NaOH (M = 40). What is that in g L⁻¹?')

# 14 Oxidation and reduction
h = P('M250 600L275 400H395L420 600Z', '#6fc3a5', INK, 6) + P('M285 400Q270 300 300 230H370Q400 300 385 400Z', '#7fd4b5', INK, 6) + O(335, 185, 46, '#7fd4b5', INK, 6) + face(335, 188, 40) + ''.join(P(f'M{335 + 40 * math.sin(a)} {178 - 40 * math.cos(a)}L{335 + 92 * math.sin(a)} {172 - 92 * math.cos(a)}', 'none', '#7fd4b5', 12) for a in (-1.1, -.66, -.22, .22, .66, 1.1)) + P('M292 250L225 140', 'none', '#7fd4b5', 30) + R(203, 105, 44, 38, '#c9793b', INK, 5, 5) + flame(225, 108, .7)
h += T(335, 540, 'copper with', 24) + T(335, 570, 'a green coat', 24)
h += R(480, 40, 600, 250, 'rgba(255,255,255,.95)', INK, 5, 24) + ''.join(big(530, 110 + i * 62, a, 50, c) + T(565, 107 + i * 62, b, 32, a='start') for i, (a, b, c) in enumerate((('O', 'xidation', '#d62839'), ('I', 's', '#d62839'), ('L', 'oss of electrons', '#d62839')))) + ''.join(big(852, 110 + i * 62, a, 50, c) + T(884, 107 + i * 62, b, 30, a='start') for i, (a, b, c) in enumerate((('R', 'eduction', '#1d6fb8'), ('I', 's', '#1d6fb8'), ('G', 'ain', '#1d6fb8'))))
h += B(575, 430, 72, COL['Mg'], '', 'happy') + B(985, 430, 82, COL['O'], '', 'wow') + carc(650, 390, 900, 390, -60, Y, 11) + O(745, 345, 17, '#8fd3ff') + O(795, 345, 17, '#8fd3ff') + T(745, 353, '−', 24) + T(795, 353, '−', 24) + big(575, 550, 'Mg → Mg²⁺', 32, W) + big(985, 555, 'O → O²⁻', 32, W) + T(780, 590, 'both happen together', 27, Y)
PO[14] = dict(bg='#00695c,#002f2a', hero=h, m=[
 (''.join(tube(x, 170, 130, c, .55, 52) + P(f'M{x - 5} 90L{x + 7} 165', 'none', n, 9) + T(x, 205, s, 19) for x, c, n, s in ((60, '#bfe3ff', '#b5532a', 'air + water'), (165, '#bfe3ff', '#8b93a5', 'water only'), (270, W, '#8b93a5', 'dry air')))+ R(140, 88, 50, 10, '#ffd166', 'none', 0, 2) , 'What makes iron rust?', 'Iron needs both oxygen and water. Salt makes it faster.'),
 (R(15, 40, 300, 56, W) + big(165, 80, 'H₂SO₄', 38) + T(60, 140, 'H: +1', 24, '#1d6fb8') + T(165, 140, 'S: +6', 24, '#d62839') + T(270, 140, 'O: −2', 24, '#1f8a4c') + T(165, 190, '2(+1) + 6 + 4(−2) = 0', 24), 'Oxidation numbers', 'In a compound they add up to zero.'),
 (R(25, 40, 110, 130, '#e8f1ff', r=12) + T(80, 85, 'bleach', 24) + R(55, 18, 50, 24, '#1d6fb8', r=5) + T(80, 132, 'NaClO', 27) + P('M190 60H300V165H190Z', '#ff8fa3') + P('M245 60H300V165H245Z', W) + T(245, 200, 'colour removed', 20) + T(80, 200, 'takes electrons', 20), 'Agents', 'An oxidising agent takes electrons, so it is reduced itself.')],
 big='OIL RIG: oxidation is loss, reduction is gain, and they always go together.', q='What is oxidised in Zn + Cu²⁺ → Zn²⁺ + Cu?')

# 15 Redox titrations
h = bench(520, '#33204a') + R(130, 30, 16, 500, '#c9d2de', INK, 4, 4) + R(60, 505, 230, 24, '#c9d2de', INK, 5, 6) + L(138, 170, 230, 170, '#c9d2de', 14) + bur(240, 10, 330, '#8e24aa', .76, 40) + flask(240, 600, .95, '#fbeaf4', .5) + O(240, 430, 6, '#8e24aa', INK, 2, 9) + pill(395, 90, 'Purple KMnO₄', 27) + pill(445, 565, 'Fe²⁺ in dilute H₂SO₄', 27)
h += ''.join(flask(x, 330, .8, c, .55) + T(x, 372, s, 26, W) for x, c, s in ((560, '#f6fbf2', 'start: pale'), (760, '#fbd3ea', 'end: pale pink'), (960, '#b23fc4', 'too far!'))) + tick(760, 110, 1.6, '#8fe3a8') + cross(960, 110, 1.4, '#ff8fa3')
h += T(780, 60, 'Stop at the first pink that stays', 34, W) + R(600, 425, 470, 74, 'rgba(255,255,255,.95)', INK, 5, 18) + T(835, 473, '1 mol MnO₄⁻ : 5 mol Fe²⁺', 34)
PO[15] = dict(bg='#8e24aa,#3b0a4d', hero=h, m=[
 (''.join(flask(x, 150, .62, c, .55) for x, c in ((52, '#a0522d'), (128, '#ffe58a'), (204, '#2b2f77'), (280, '#f4f8fb'))) + ''.join(T(x, 180, s, 18) for x, s in ((52, 'iodine'), (128, 'straw'), (204, '+ starch'), (280, 'end'))) + T(165, 212, 'I₂ + 2S₂O₃²⁻ → 2I⁻ + S₄O₆²⁻', 20), 'Iodine and thiosulfate', 'Add the starch when the colour is pale yellow, near the end.'),
 (O(70, 80, 40, '#c0392b', ry=26) + L(70, 56, 70, 104, INK, 3) + ar(115, 80, 155, 80, INK, 6) + vflask(195, 185, .55, '#e8f5d5') + ar(230, 120, 265, 120, INK, 6) + flask(290, 175, .4, '#fbd3ea', .5) + T(70, 135, 'iron tablet', 20) + T(165, 212, 'crush, dissolve, titrate', 20), 'Iron in a tablet', 'Dissolve it in dilute sulfuric acid and titrate with KMnO₄.'),
 (sun(60, 70, 26) + ar(95, 85, 135, 105, '#e07b00', 6) + R(150, 50, 80, 110, '#8a4b1f', r=10) + R(170, 28, 40, 24, INK, r=5) + T(190, 112, 'KMnO₄', 21, W) + cross(280, 100, 1.2) + T(165, 200, 'light breaks it down', 21), 'Not a primary standard', 'KMnO₄ is not pure enough and light affects it, so standardise it first.')],
 big='Potassium manganate(VII) is its own indicator.', q='Why must sulfuric acid be added to the flask?')

# 16 Redox questions
h = R(60, 60, 420, 480, '#fffdf5', INK, 6, 14) + R(170, 38, 200, 46, '#9aa5b5', INK, 5, 10) + big(270, 135, 'My plan', 38)
for i, s in enumerate(('Ratio from the equation', 'Find the molarity', 'Moles in the full flask', 'Change moles to mass', 'Work out the %')): h += R(95, 172 + i * 70, 36, 36, W, INK, 4, 6) + tick(112, 188 + i * 70, .9) + T(150, 200 + i * 70, s, 28, a='start')
h += R(540, 60, 540, 100, '#c9f2d8', INK, 5, 20) + T(810, 123, 'MnO₄⁻  :  Fe²⁺  =  1 : 5', 38) + R(540, 185, 540, 100, '#d4e6ff', INK, 5, 20) + T(810, 248, 'I₂  :  S₂O₃²⁻  =  1 : 2', 38)
h += O(690, 430, 105, '#c0392b', INK, 6, 72) + L(690, 362, 690, 498, INK, 4) + big(690, 445, 'Fe', 54, W) + big(925, 400, '% Fe', 44, Y) + T(925, 450, 'mass of iron', 28, W) + L(825, 464, 1025, 464, W, 4) + T(925, 496, 'mass of tablet', 28, W) + T(1085, 474, '× 100', 26, W, a='end') .replace('x="1085"', 'x="1112"') + T(810, 580, 'Same unit on the top and on the bottom', 27, W)
PO[16] = dict(bg='#4527a0,#1c0f4d', hero=h, m=[
 (R(20, 45, 80, 125, '#e8f1ff', r=12) + R(40, 22, 40, 24, '#1d6fb8', r=5) + T(60, 115, 'bleach', 21) + T(215, 60, 'ClO⁻ → I₂', 25) + T(215, 100, 'I₂ → 2 S₂O₃²⁻', 25) + T(215, 160, '1 ClO⁻ : 2 S₂O₃²⁻', 25, '#4527a0'), 'Bleach', 'Hypochlorite makes iodine. Then thiosulfate measures the iodine.'),
 (P('M20 170H310', 'none') + ''.join(O(60 + a, 100 + b, 8, '#1d6fb8') for a, b in ((0, 0), (22, -28), (45, 24), (-14, 30), (50, -12))) + L(82, 45, 82, 160, '#1f8a4c', 4, '8 8') + ''.join(O(248 + a, 100 + b, 8, '#d62839') for a, b in ((0, 0), (12, -16), (20, 14), (6, 26), (24, -4))) + L(200, 45, 200, 160, '#1f8a4c', 4, '8 8') + T(85, 200, 'random', 22) + T(245, 200, 'systematic', 22), 'Two kinds of error', 'Repeats fix random errors. Checking the equipment fixes systematic ones.'),
 (big(165, 60, '% error', 34) + T(165, 105, 'error', 26) + L(85, 118, 245, 118, INK, 4) + T(165, 146, 'true value', 26) + T(290, 127, '× 100', 24) + T(165, 200, '0.098 not 0.100 = 2%', 22, '#4527a0'), 'How far out?', 'A small percentage error means an accurate result.')],
 big='Get the ratio right and the rest is multiplying and dividing.', q='0.01 mol of MnO₄⁻ reacts with how many moles of Fe²⁺?')

# 17 Rates
h = ''
for x, t, n, ls in ((190, 'Too slow', 'sad', ['not enough energy']), (561, 'Wrong angle', 'sad', ['bad aim']), (930, 'Just right!', 'happy', ['fast + right angle'])):
    g = x == 930
    h += R(x - 165, 20, 330, 290, 'rgba(255,255,255,.14)' if not g else 'rgba(255,209,102,.3)', W if not g else Y, 5, 24) + (star(x, 145, 95, Y, 12, .7) if g else '') + B(x - 72, 145 - (0 if g else 62 if x == 561 else 0), 48, '#8fd3ff', '', n) + B(x + 72, 145 + (0 if g else 18 if x == 561 else 0), 48, '#ff8fa3', '', n) + big(x, 260, t, 32, W) + T(x, 292, ls[0], 25, W, w=600)
mb = lambda t, s=1: fn(lambda q: 2.6 * (q / t) ** .5 / t * math.exp(-q / t * 1.0) * .3 * s, 60)
h += R(60, 345, 560, 250, 'rgba(255,255,255,.95)', INK, 5, 22) + graph(120, 550, 420, 130, [(fn(lambda q: 9.5 * (q * 3) ** .5 * math.exp(-q * 9) / 3.2 * 1.02, 60), '#1d6fb8'), (fn(lambda q: 9.5 * (q * 3) ** .5 * math.exp(-q * 5.6) / 5.1, 60), '#d62839')], 'energy of particles', 'number') + L(400, 400, 400, 550, INK, 4, '9 9') + T(408, 395, 'activation energy', 21) + T(205, 432, 'cold', 23, '#1d6fb8') + T(330, 470, 'hot', 23, '#d62839')
h += R(650, 345, 412, 250, 'rgba(255,255,255,.95)', INK, 5, 22) + P('M690 480C760 480 780 385 850 385S930 540 1030 540', 'none', '#d62839', 7) + P('M690 480C760 480 790 435 850 435S930 540 1030 540', 'none', '#1f8a4c', 7, 'stroke-dasharray="12 12"') + T(985, 412, 'no catalyst', 23, '#d62839') + T(840, 495, 'with catalyst', 23, '#1f8a4c') + T(700, 510, 'start', 21, a='start') + T(1040, 575, 'finish', 21, a='end')
PO[17] = dict(bg='#d84315,#6a1b06', hero=h, m=[
 (R(30, 50, 90, 90, '#c9d2de', r=4) + ''.join(R(180 + (i % 5) * 26, 50 + (i // 5) * 26, 17, 17, '#c9d2de', INK, 3, 2) for i in range(20)) + T(75, 175, 'lump: slow', 22) + T(240, 175, 'powder: fast', 22), 'Particle size', 'Small pieces have more surface, so more collisions happen each second.'),
 (graph(55, 165, 230, 115, [(fn(lambda t: 1 - math.exp(-t * 4.5)), '#d84315'), ([(0, .02), (.38, 1.12)], '#1d6fb8')], 'time', 'volume of gas') + T(215, 100, 'slope = rate', 21, '#1d6fb8'), 'Read the graph', 'Steep means fast. Flat means the reaction is over.'),
 (cloud(80, 70, .9, '#c9d2de') + T(80, 58, 'CO, NO', 21) + ar(135, 65, 165, 65, INK, 5) + R(130, 95, 110, 60, '#9aa5b5', r=20) + ''.join(L(150 + i * 18, 100, 150 + i * 18, 150, INK, 3) for i in range(5)) + cloud(262, 70, .9) + T(262, 58, 'CO₂, N₂', 21) + T(165, 195, 'platinum catalyst in a car', 20), 'Catalysts', 'They speed up a reaction by lowering the activation energy.')],
 big='Particles must hit each other hard enough and at the right angle.', q='Why does milk go off more slowly in a fridge?')

# 18 Equilibrium
h = P('M130 560L720 60', 'none', '#c9d2de', 1)
h = P('M90 560L330 110H790L1030 560Z', 'rgba(255,255,255,.12)', 'none', 0)
for x, up, c, l in ((330, 1, '#8fe3c0', 'forward'), (650, 0, '#ffb3c7', 'back')):
    h += P(f'M{x - 170} 540L{x + 90} 110H{x + 230}L{x - 10} 540Z', '#5f7186', INK, 6) + ''.join(L(x - 170 + i * 32.5 + 8, 540 - i * 53.7, x - 10 + i * 30 - 8, 540 - i * 53.7, '#c9d2de', 7) for i in range(1, 8))
h += person(280, 400, .72) + person(400, 235, .72, '#ffe3d1', '#8d5a3b', '#1b1b1b') + person(690, 300, .72, '#d4edff', '#f1c7a5', '#b5532a') + person(605, 480, .72, '#efe2f8') + ar(185, 330, 275, 180, '#8fe3c0', 14) + ar(860, 230, 780, 370, '#ffb3c7', 14)
h += pill(130, 375, 'N₂ + 3H₂', 30) + pill(985, 180, '2NH₃', 30) + bub(910, 60, ['Same number up and down'], 760, 110, 27, Y) + pill(920, 480, 'Still moving, but', 27) + pill(920, 525, 'the amounts stay the same', 27) + big(180, 60, 'N₂ + 3H₂ ⇌ 2NH₃', 34, W, 'start').replace('x="180"', 'x="60"')
PO[18] = dict(bg='#00838f,#003d47', hero=h, m=[
 (P('M165 175l-22 28h44Z', '#ffd166') + '<g transform="rotate(-9 165 160)">' + R(25, 156, 280, 16, '#c9793b') + B(70, 128, 27, '#ff8fa3') + B(262, 128, 27, '#8fe3c0') + '</g>' + bub(170, 40, ['Too much? I’ll shift!'], 170, 80, 21), 'Le Châtelier’s principle', 'Push a system at equilibrium and it moves to undo the push.'),
 (tube(70, 165, 130, '#e8a25a', .65, 54) + tube(165, 165, 130, '#c0392b', .65, 54) + tube(260, 165, 130, '#7a1020', .65, 54) + T(70, 200, 'hot', 22) + T(165, 200, 'start', 22) + T(260, 200, '+ CNS⁻', 22), 'See it shift', 'Fe³⁺ + CNS⁻ ⇌ Fe(CNS)²⁺. More CNS⁻ makes it redder. Heat makes it paler.'),
 (big(70, 118, 'Kc =', 34) + T(215, 92, '[products]', 28, '#1f8a4c') + L(130, 106, 300, 106, INK, 5) + T(215, 138, '[reactants]', 28, '#d62839') + therm(60, 190, 0, 0).replace('height="0"', 'height="0"') .replace(therm(60, 190, 0, 0), '') + T(165, 195, 'only temperature changes Kc', 22), 'The constant Kc', 'Big Kc: mostly products. Small Kc: mostly reactants.')],
 big='At equilibrium, both reactions keep going at the same rate.', q='What happens to the yield of NH₃ if you raise the pressure?')
