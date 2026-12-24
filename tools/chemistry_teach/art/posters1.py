from art import *
W = '#fff'; Y = '#ffd166'
PO = {}

# 1 Nature of science
h = bench(470, '#2b4a63')
steps = [('Observe', '#ffd166'), ('Question', '#ff9f6b'), ('Hypothesis', '#8fe3c0'), ('Experiment', '#8fd3ff'), ('Data', '#d9b3ff'), ('Conclusion', '#ffb3c7')]
for i, (s, c) in enumerate(steps):
    a = -math.pi / 2 + i * math.pi / 3; x = 561 + 330 * math.cos(a); y = 268 + 205 * math.sin(a)
    b = a + math.pi / 3
    h += carc(561 + 330 * math.cos(a + .30), 268 + 205 * math.sin(a + .30), 561 + 330 * math.cos(b - .33), 268 + 205 * math.sin(b - .33), -14, W, 7)
    h += O(x, y, 88, c, INK, 5, 42) + T(x, y + 9, s, 27)
h += person(561, 400, 1.0) + bub(692, 262, ['What if…?'], 604, 236, 26) + O(120, 440, 55, '#cfeaff', INK, 8) + L(158, 482, 205, 540, '#8a5a2b', 18) + T(120, 454, '?', 50) + flask(1000, 540, .95, '#4fc3c3', .5, bubbles(960, 480, 80, 40, 6))
PO[1] = dict(bg='#0f6b78,#123f63', hero=h, m=[
 (bench2(180) + tube(80, 185, 110, '#8fd3ff') + tube(165, 185, 110, '#5aa9e6') + tube(250, 185, 110, '#1d6fb8') + T(80, 60, '10 °C') + T(165, 60, '20 °C') + T(250, 60, '30 °C') + T(165, 212, 'same volume, same acid', 19), 'Make it a fair test', 'Change one thing. Measure one thing. Keep everything else the same.'),
 (R(18, 20, 140, 175, '#fff3cd') + T(88, 60, 'LAW', 30) + lines(88, 100, ['says what', 'happens'], 22, w=600) + R(172, 20, 140, 175, '#d4edff') + T(242, 60, 'THEORY', 30) + lines(242, 100, ['says why', 'it happens'], 22, w=600), 'Law or theory?', 'A theory is not a guess. It is a tested explanation with evidence behind it.'),
 (person(75, 200, .62) + person(165, 200, .62, '#d4edff', '#8d5a3b', '#1b1b1b') + person(255, 200, .62, '#ffe3d1', '#f1c7a5', '#b5532a') + bub(165, 32, ['Can we repeat it?'], 165, 66, 20, '#e4f7ec'), 'Check each other’s work', 'Peer review: other experts check the method, the data and the conclusion.')],
 big='A good hypothesis can be tested, and an experiment could show it is wrong.', q='Why should you change only one variable at a time?')

# 2 Nuclear model
h = R(20, 250, 130, 110, '#6b7788') + T(85, 312, 'α source', 22, W) + R(150, 285, 30, 40, '#9aa5b5')
h += ''.join(B(730 + dx, y, 34, '#f5c93a') + B(730 + dx, y, 9, '#e8453c', '+', z=16) for dx in (0, 62) for y in (90, 170, 250, 330, 410, 490))
for y in (268, 290, 320, 342): h += ar(190, 305, 1080, 305 + (y - 305) * 5.2, 'rgba(255,255,255,.95)' if y != 320 else W, 5)
h += L(190, 305, 716, 246, '#ff8fa3', 7) + ar(716, 246, 560, 60, '#ff8fa3', 7) + star(722, 247, 24, '#fff')
h += pill(425, 60, 'A few bounce back', 25) + pill(950, 40, 'Most go straight through', 25) + pill(761, 566, 'Thin gold foil', 25) + pill(330, 420, 'Alpha particles (+)', 25)
h += bub(260, 545, ['So the atom is mostly empty space,', 'with a tiny positive nucleus!'], 425, 510, 25, '#ffe27a')
PO[2] = dict(bg='#5b1d7a,#2a1450', hero=h, m=[
 (O(60, 95, 44, '#8b93a5') + T(60, 170, 'Dalton', 20) + O(165, 95, 46, '#ffb3a7') + ''.join(B(165 + a, 95 + b, 9, '#8fd3ff', '−', z=16) for a, b in ((-22, -14), (16, -22), (24, 12), (-8, 20), (0, -2))) + T(165, 170, 'Thomson', 20) + O(272, 95, 48, 'none', '#7a8699', 3) + orbit(272, 95, 30, 2, ring='#7a8699') + B(272, 95, 10, '#e8453c') + T(272, 170, 'Rutherford', 20) + ar(108, 95, 116, 95, '#14263f', 4) + T(165, 205, 'solid ball   →   plum pudding   →   nucleus', 17, w=600), 'The model keeps changing', 'New evidence gave us a better picture of the atom each time.'),
 (R(15, 78, 60, 50, '#6b7788') + P('M75 103H190Q250 100 300 52', 'none', '#22b573', 7) + R(150, 40, 100, 16, '#e8453c', r=3) + T(200, 34, '+ plate', 19) + R(150, 148, 100, 16, '#3f7be0', r=3) + T(200, 188, '− plate', 19) + T(48, 150, 'cathode', 19), 'Thomson found the electron', 'Cathode rays bend towards the positive plate, so they are negative.'),
 (B(60, 80, 40, '#e8453c', '+') + B(165, 80, 40, '#b9c2cf', '0') + B(270, 80, 14, '#8fd3ff', '−', z=22) + T(60, 148, 'Proton') + T(165, 148, 'Neutron') + T(270, 148, 'Electron') + T(60, 176, 'mass 1', 19, w=600) + T(165, 176, 'mass 1', 19, w=600) + T(270, 176, 'mass 1/1836', 19, w=600), 'Three particles', 'Protons and neutrons are in the nucleus. Electrons are outside it.')],
 big='Nearly all of the mass of an atom is in a tiny, positive nucleus.', q='What did it prove when a few alpha particles bounced back?')

# 3 Bohr and flame tests
h = bench(500, '#1c1c38'); 
for i, (n, c, c2, cl) in enumerate([('Li', '#dc143c', '#ff8fa3', 'crimson'), ('Na', '#ffb300', '#fff3b0', 'yellow'), ('K', '#a77be0', '#e6d5ff', 'lilac'), ('Ba', '#8fce3a', '#e3f7b5', 'yellow-green'), ('Sr', '#ff2d2d', '#ffb09c', 'red'), ('Cu', '#17b890', '#a8ffe3', 'blue-green')]):
    x = 105 + i * 182; h += bunsen(x, 505, 1.5, c, c2) + big(x, 556, n, 34, W) + T(x, 590, cl, 25, '#ffe9b8') + O(x, 270, 110, c, 'none', 0, 120, 'opacity=".14"')
h += T(561, 90, 'Every metal has its own flame colour', 40, W) + T(561, 132, 'Heat lifts electrons up. When they drop back, they give out light.', 27, '#ffe9b8', w=600)
PO[3] = dict(bg='#161636,#3b1d5e', hero=h, m=[
 (B(70, 185, 26, '#e8453c', '+') + ''.join(P(f'M{70 + r} 200A{r} {r} 0 0 0 {70} {200 - r}', 'none', '#7a8699', 4) for r in (60, 105, 150)) + ''.join(T(78 + r, 212, f'n={i}', 17) for i, r in ((1, 52), (2, 97), (3, 142))) + O(180, 98, 10, '#3f7be0') + ar(172, 106, 124, 154, '#e07b00', 6) + P('M150 140q12 -14 24 0t24 0t24 0t24 0', 'none', '#a77be0', 6) + T(262, 118, 'light', 22, '#7a3b9a') + T(262, 60, 'E₂ − E₁ = hf', 24), 'Electron jumps', 'Light leaves the atom when an electron falls to a lower level.'),
 (R(15, 30, 300, 60, '#111', r=6) + ''.join(L(x, 32, x, 88, c, 5) for x, c in ((60, '#8a5cff'), (92, '#5a6cff'), (150, '#22d3ee'), (270, '#ff3b3b'))) + T(165, 118, 'Hydrogen: separate lines', 21) + '<defs><linearGradient id="sp"><stop offset="0" stop-color="#7a3bff"/><stop offset=".25" stop-color="#2a7bff"/><stop offset=".5" stop-color="#2ecc71"/><stop offset=".7" stop-color="#ffe135"/><stop offset="1" stop-color="#ff2d2d"/></linearGradient></defs>' + R(15, 135, 300, 44, 'url(#sp)', r=6) + T(165, 207, 'White light: every colour', 21), 'A barcode for each element', 'A line spectrum shows which element gave out the light.'),
 (O(75, 95, 52, '#8fd3ff', x_='opacity=".85"') + T(82, 178, 's: sphere', 21) + P('M235 95C190 30 190 5 235 5S280 30 235 95C280 160 280 185 235 185S190 160 235 95Z', '#ffb3c7') + T(235, 212, 'p: dumb-bell', 21), 'Orbitals', 'An orbital is a region where you are likely to find an electron. It holds up to two.')],
 big='Electrons can only have certain fixed energies.', q='Which metal gives a lilac flame?')

# 4 Periodic Table
pt = [(1, 'H', 0, 0), (2, 'He', 17, 0)] + [(3 + i, s, c, 1) for i, (s, c) in enumerate(zip('Li Be B C N O F Ne'.split(), (0, 1, 12, 13, 14, 15, 16, 17)))] + [(11 + i, s, c, 2) for i, (s, c) in enumerate(zip('Na Mg Al Si P S Cl Ar'.split(), (0, 1, 12, 13, 14, 15, 16, 17)))] + [(19 + i, s, i, 3) for i, s in enumerate('K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr'.split())]
def blk(c, r): return '#ff9f6b' if c < 2 or (c == 17 and r == 0) else '#8fd3ff' if c < 12 else '#8fe3a8'
h = ''.join(R(31 + c * 59, 70 + r * 78, 55, 73, blk(c, r), INK, 3, 7) + T(37 + c * 59, 88 + r * 78, str(z), 15, a='start') + big(58 + c * 59, 125 + r * 78, s, 25) for z, s, c, r in pt)
h += big(561, 50, '118 elements, one tidy pattern', 34, W) + pill(120, 412, 's block', 25, '#ff9f6b') + pill(480, 412, 'd block', 25, '#8fd3ff') + pill(920, 412, 'p block', 25, '#8fe3a8')
h += R(60, 455, 1002, 135, 'rgba(255,255,255,.94)', INK, 5, 18) + T(85, 500, 'Fill the lowest level first', 27, a='start') + ''.join(big(125 + i * 124, 560, s, 32, c) + (ar(158 + i * 124, 550, 192 + i * 124, 550, '#9aa5b5', 5) if i < 7 else '') for i, (s, c) in enumerate(zip('1s 2s 2p 3s 3p 4s 3d 4p'.split(), ['#d9541e', '#d9541e', '#1f8a4c', '#d9541e', '#1f8a4c', '#d9541e', '#1d6fb8', '#1f8a4c'])))
PO[4] = dict(bg='#a83a17,#5e1a0a', hero=h, m=[
 (R(75, 15, 180, 185, '#8fe3a8') + T(95, 52, '35', 28, a='start') + big(165, 120, 'Cl', 66) + T(95, 180, '17', 28, a='start') + T(238, 50, 'A', 24, '#d62839') + T(238, 180, 'Z', 24, '#d62839') + T(292, 100, '18 n', 21), 'Read the box', 'Top: protons + neutrons (A). Bottom: protons (Z). Neutrons = A − Z.'),
 (''.join(R(20 + i * 78, 60, 66, 52, W, r=4) + ''.join(T(53 + i * 78 + dx, 97, a, 32) for dx, a in l) for i, l in enumerate([[(-13, '↑'), (13, '↓')], [(0, '↑')], [(0, '↑')]])) + T(125, 40, 'three 3p orbitals', 20) + T(125, 145, 'Sulfur: 3p⁴', 25) + face(285, 90, 40) + T(165, 192, 'one each first, then pair up', 21, w=600), 'Hund’s rule', 'Electrons fill equal orbitals singly before they pair up.'),
 (O(85, 90, 62, '#ffe3d1') + nucleus(85, 88, 1, 6) + O(240, 90, 62, '#ffe3d1') + nucleus(240, 88, 1, 9, 3) + T(85, 184, 'lighter', 22) + T(240, 184, 'heavier', 22) + T(163, 212, 'same number of protons', 20), 'Isotopes', 'They have different numbers of neutrons, but the same chemical properties.')],
 big='Elements are placed in order of atomic number, the number of protons.', q='How many neutrons are in an atom of ³⁷Cl?')

# 5 Bonding
h = B(190, 250, 110, COL['Na'], '', 'happy') + orbit(190, 250, 150, 1, '#ffe27a', 19, off=-.25) + big(190, 445, 'Na', 40, W) + B(520, 250, 95, COL['Cl'], '', 'wow') + orbit(520, 250, 135, 7, '#8fd3ff', 15, off=.4) + big(520, 445, 'Cl', 40, W)
h += carc(335, 200, 420, 175, -60, Y, 10) + bub(300, 55, ['You can have my electron!'], 215, 135, 27)
h += pill(355, 500, 'IONIC: give and take', 30, Y) + T(355, 552, 'Na⁺ and Cl⁻ attract', 27, W) + L(705, 60, 705, 580, 'rgba(255,255,255,.5)', 4, '4 16')
h += O(845, 260, 118, 'rgba(143,211,255,.45)', INK, 5) + O(975, 260, 118, 'rgba(255,179,199,.5)', INK, 5) + B(820, 260, 48, W, '', 'happy') + B(1002, 260, 48, W, '', 'happy') + O(910, 235, 14, '#8fd3ff') + O(910, 285, 14, '#ff8fa3') + bub(910, 75, ['Let’s share!'], 850, 190, 27) + pill(910, 500, 'COVALENT: share', 30, '#8fe3c0') + T(910, 552, 'H₂: one shared pair', 27, W)
sh = lambda x, n, a, g: T(x, 178, n, 19) + T(x, 205, a, 21, '#1d4e89')
PO[5] = dict(bg='#1d5f94,#0c2f55', hero=h, m=[
 (''.join(bd(x1, y1, x2, y2, 1, w=6) for x1, y1, x2, y2 in ((60, 85, 60, 35), (60, 85, 24, 110), (60, 85, 96, 110), (60, 85, 68, 130), (170, 80, 136, 112), (170, 80, 204, 112), (170, 80, 170, 128), (280, 75, 250, 114), (280, 75, 310, 114))) + ''.join(B(x, y, 13, W) for x, y in ((60, 35), (24, 110), (96, 110), (68, 130), (136, 112), (204, 112), (170, 128), (250, 114), (310, 114))) + O(170, 40, 13, '#fff3b0', INK, 3, 20) + O(263, 34, 12, '#fff3b0', INK, 3, 19) + O(297, 34, 12, '#fff3b0', INK, 3, 19) + B(60, 85, 21, COL['C']) + B(170, 80, 21, COL['N']) + B(280, 75, 21, COL['O']) + sh(60, 'CH₄', '109.5°', 0) + sh(170, 'NH₃', '107°', 0) + sh(280, 'H₂O', '104.5°', 0), 'Lone pairs squeeze', 'Electron pairs push apart. Lone pairs push harder, so the angle gets smaller.'),
 (''.join(B(60 + i * 42, 40 + j * 42, 21 if (i + j) % 2 else 15, COL['Cl'] if (i + j) % 2 else COL['Na'], '−' if (i + j) % 2 else '+', z=24) for j in range(4) for i in range(6)) + T(165, 210, 'Na⁺ and Cl⁻ in a lattice', 21), 'Ionic crystal', 'Millions of ions held in a regular pattern. That is why salt is made of cubes.'),
 (tube(70, 165, 125, '#dff3ff', .7, 50, W) + tube(165, 165, 125, '#dff3ff', .7, 50, W) + tube(260, 165, 125, '#fff7d1', .7, 50) + R(235, 82, 50, 14, '#8a5a2b', r=4) + T(70, 200, 'chloride', 20) + T(165, 200, 'sulfate', 20) + T(260, 200, 'nitrate', 20), 'Test for anions', 'AgNO₃: white with chloride. BaCl₂: white with sulfate. Brown ring: nitrate.')],
 big='Atoms bond to become more stable, often with eight outer electrons.', q='What shape is a water molecule, and why?')

# 6 Electronegativity
h = P('M130 160Q561 40 990 160', 'none', '#c9793b', 16) + B(120, 250, 78, '#ffd1dc', '', 'sad') + big(120, 365, 'H  2.2', 32, W) + B(985, 235, 112, COL['F'], '', 'happy') + big(1000, 395, 'F  4.0', 32, W)
h = L(198, 250, 885, 235, '#c9793b', 16) + B(120, 250, 78, '#ffd1dc', '', 'sad') + big(120, 370, 'H  2.2', 34, W) + B(985, 235, 112, COL['F'], '', 'happy') + big(985, 395, 'F  4.0', 34, W)
h += O(740, 232, 21, '#8fd3ff') + O(790, 246, 21, '#8fd3ff') + T(740, 240, '−', 28) + T(790, 254, '−', 28) + ar(650, 192, 830, 190, Y, 10) + big(470, 205, 'Tug of war!', 36, W) + big(120, 150, 'δ+', 44, Y) + big(985, 100, 'δ−', 44, Y) + bub(800, 90, ['Mine!'], 905, 170, 30) + T(545, 310, 'The shared pair sits nearer to fluorine', 28, W, w=600)
h += '<defs><linearGradient id="cb"><stop offset="0" stop-color="#8fe3c0"/><stop offset=".45" stop-color="#ffd166"/><stop offset="1" stop-color="#ff7b6b"/></linearGradient></defs>' + R(70, 470, 982, 58, 'url(#cb)', INK, 5, 29) + T(195, 508, 'Non-polar', 27) + T(560, 508, 'Polar covalent', 27) + T(935, 508, 'Ionic', 27) + ''.join(L(x, 462, x, 536, INK, 5) + T(x, 566, s, 26, W) for x, s in ((330, '0.4'), (790, '1.7'))) + T(561, 446, 'Difference in electronegativity', 27, W)
PO[6] = dict(bg='#7a2f8f,#3a1559', hero=h, m=[
 (mol('H2O', 85, 60, 1) + mol('H2O', 240, 130, 1) + L(130, 98, 200, 122, '#e07b00', 6, '2 12') + T(130, 150, 'hydrogen bond', 20, '#b35c00') + T(85, 185, 'δ+ H meets δ− O', 19, w=600), 'Hydrogen bonds', 'Strong attraction between H on N, O or F and a lone pair on the next molecule.'),
 (mol('CO2', 165, 55, .85) + ar(150, 110, 70, 110, '#d62839', 6) + ar(180, 110, 260, 110, '#d62839', 6) + T(165, 150, 'equal pulls cancel out', 22) + T(165, 185, 'CO₂ is not polar', 22, '#1f8a4c'), 'Polar bonds can cancel', 'A symmetrical molecule can have polar bonds and still be non-polar.'),
 (P('M80 20V60Q80 92 110 100Q150 110 180 150V200', 'none', '#5aa9e6', 16) + R(60, 5, 40, 26, '#9aa5b5') + R(215, 60, 34, 120, '#ff9f6b', r=10) + ''.join(T(198, 90 + i * 32, '−', 34, '#1d6fb8') for i in range(3)) + T(265, 208, 'charged rod', 20), 'Water bends', 'A charged rod pulls a thin stream of water, because water is polar.')],
 big='The bigger the difference in electronegativity, the more polar the bond.', q='Which bond is more polar: H–Cl or H–F?')

# 7 Trends
h = big(300, 60, 'Down the group: bigger', 32, W) + big(800, 60, 'Across the period: smaller', 32, W)
for i, (s, r) in enumerate((('Li', 38), ('Na', 50), ('K', 64), ('Rb', 74))): 
    y = (120, 218, 344, 492)[i]; h += B(190, y, r, ['#ffd166', '#ffb347', '#ff8a3d', '#f25c2a'][i], s, z=34)
h += ar(60, 100, 60, 550, Y, 14) + star(420, 200, 40, '#fff3b0') + star(420, 350, 66, '#ffd166') + star(420, 505, 98, '#ff8a3d', 12) + T(420, 207, 'fizz', 22) + T(420, 359, 'flame', 25) + T(420, 515, 'explodes!', 30) + T(420, 130, 'In water', 26, W)
xs = [578, 684, 774, 852, 920, 980, 1034]
for x, s, r in zip(xs, 'Na Mg Al Si P S Cl'.split(), (56, 46, 40, 35, 31, 27, 24)): h += B(x, 190, r, '#8fd3ff', s, z=r * .8)
h += ar(540, 290, 1090, 290, Y, 14) + T(815, 340, 'More protons pull the electrons in', 28, W)
h += R(560, 385, 522, 195, 'rgba(255,255,255,.95)', INK, 5, 20) + T(820, 425, 'First ionisation energy', 26) + graph(640, 540, 390, 90, [([(0, .1), (.14, .6), (.28, .3), (.42, .62), (.57, .9), (.72, .85), (.86, 1.05), (1, 1.25)][:0] + [(i / 7, v) for i, v in enumerate((.05, .32, .15, .4, .7, .68, .9, 1.12))], '#d62839')], 'Na to Ar', 'energy')
PO[7] = dict(bg='#0b6e6e,#073b4c', hero=h, m=[
 (B(60, 110, 24, '#e8453c', '+') + ''.join(O(60, 110, r, 'none', '#7a8699', 3) for r in (36, 54)) + ''.join(R(150 + i * 22, 50, 12, 120, '#b9c2cf', r=3) for i in range(3)) + O(285, 110, 13, '#8fd3ff') + T(285, 150, 'outer e⁻', 20) + T(180, 200, 'inner electrons in the way', 20), 'Screening', 'Inner electrons shield the outer one from the pull of the nucleus.'),
 (''.join(tube(x, 165, 130, c, .65, 52) + T(x, 200, s, 20) for x, c, s in ((60, '#e6f5b0', 'chlorine'), (165, '#e88b3a', 'bromine'), (270, '#6b3fa0', 'iodine'))), 'Halogens', 'Reactivity falls down the group. Chlorine pushes out bromine and iodine.'),
 (balloon(80, 80, 48, '#ff8fa3') + T(80, 88, 'He', 30) + R(180, 40, 120, 80, INK, '#ff5ea8', 6, 12) + T(240, 92, 'Ne', 44, '#ff5ea8') + L(80, 145, 80, 195, INK, 3) + T(225, 165, 'full outer level', 21) + T(225, 192, '= unreactive', 21), 'Noble gases', 'They have a full outer level, so they almost never react.')],
 big='Nuclear charge, distance and screening explain every trend.', q='Why is potassium more reactive than sodium?')

# 8 The mole
h = bench(420, '#5b3a22')
for x, c, s, m, sh in ((160, '#4a4f5c', 'Carbon', '12 g', 0), (430, '#5aa9e6', 'Water', '18 g', 1), (700, '#fff', 'Salt', '58.5 g', 2), (965, '#f28c50', 'Copper', '63.5 g', 3)):
    h += R(x - 100, 385, 200, 50, '#dfe5ec', INK, 5, 10) + R(x - 62, 396, 124, 30, '#14311f', INK, 3, 5) + T(x, 419, m, 25, '#7dff9b') + big(x, 480, s, 30, W) + O(x, 380, 85, '#cfd8e3', INK, 4, 12)
    h += [P(f'M{x - 60} 376Q{x - 30} 320 {x} 326Q{x + 40} 318 {x + 60} 376Z', c), beaker(x - 42, 376, 84, 90, c, .4), P(f'M{x - 74} 376Q{x} 262 {x + 74} 376Z', c), ''.join(R(x - 50, 348 - i * 24, 100, 24, c, INK, 4, 4) for i in range(3))][sh]
h += star(561, 145, 0) + big(561, 120, '6.02 × 10²³', 92, W) + T(561, 178, 'particles in every one of these piles', 34, Y) + T(561, 548, 'Same number of particles, different masses', 32, W)
PO[8] = dict(bg='#5b3e96,#2b1a55', hero=h, m=[
 (P('M165 20L300 190H30Z', '#e9e2ff') + L(82, 122, 248, 122) + L(165, 122, 165, 190) + big(165, 95, 'm', 44) + big(118, 172, 'n', 42) + big(208, 172, 'M', 42) + T(60, 50, 'mass', 21) + T(165, 214, 'cover the one you want', 19, w=600), 'The mole triangle', 'n = m ÷ M. Moles = mass in grams ÷ molar mass.'),
 (R(10, 70, 80, 60, '#ffd9b3', r=14) + T(50, 108, 'grams', 22) + R(125, 70, 80, 60, '#d9b3ff', r=14) + T(165, 108, 'moles', 22) + R(240, 70, 84, 60, '#b3e6ff', r=14) + T(282, 108, 'particles', 20) + ar(92, 85, 122, 85, INK, 5) + T(107, 60, '÷ M', 20) + ar(207, 85, 238, 85, INK, 5) + T(222, 58, '× N_A'.replace('_A', 'ᴀ'), 20) + ar(238, 116, 207, 116, '#d62839', 5) + ar(122, 116, 92, 116, '#d62839', 5) + T(165, 180, 'go through moles every time', 21), 'The mole map', 'You cannot jump from grams to particles. Always stop at moles.'),
 (mol('O2', 85, 80, 1) + T(85, 150, '1 molecule', 21) + T(165, 90, '=', 40) + B(225, 80, 32, COL['O'], 'O') + B(295, 80, 32, COL['O'], 'O') + T(260, 150, '2 atoms', 21) + T(165, 195, 'O₂  N₂  H₂  Cl₂', 26), 'Watch out for pairs', 'One mole of O₂ has a mass of 32 g, not 16 g.')],
 big='A mole is a counting number, like a dozen, but much, much bigger.', q='How many moles are in 36 g of water?')

# 9 Gases
def ptc(x, y, w, h_, n, sd, c='#ffd166', v=16):
    q = random.Random(sd); s = ''
    for _ in range(n):
        a = q.random() * 6.28; px = x + 18 + q.random() * (w - 36); py = y + 18 + q.random() * (h_ - 36)
        s += L(px - v * math.cos(a), py - v * math.sin(a), px, py, 'rgba(255,255,255,.6)', 3) + O(px, py, 10, c, INK, 3)
    return s
h = ''
for i, (x, k, p, l) in enumerate(((60, 0, '100 kPa', '4 L'), (330, 90, '133 kPa', '3 L'), (600, 180, '200 kPa', '2 L'))):
    h += R(x, 130, 200, 330, 'rgba(255,255,255,.14)', W, 6, 6) + ptc(x, 130 + k * 330 / 360, 200, 330 * (1 - k / 360), 13, i + 3) + R(x + 3, 118 + k * 330 / 360, 194, 24, '#c9d2de', INK, 4, 4) + R(x + 90, 60, 20, 60 + k * 330 / 360, '#c9d2de', INK, 4, 3) + big(x + 100, 512, p, 32, Y) + T(x + 100, 548, l, 28, W)
h += R(x_ := 850, 90, 226, 230, '#fff', INK, 5, 16) + graph(900, 280, 140, 145, [(fn(lambda t: .16 / (t * .85 + .15)), '#d62839')], 'volume', 'pressure') + T(963, 360, 'Boyle’s law', 30, Y) + T(963, 400, 'p₁V₁ = p₂V₂', 34, W) + T(963, 440, 'temperature stays the same', 20, W, w=600) + T(415, 595, 'Squeeze a gas: more hits on the walls, more pressure', 28, W)
PO[9] = dict(bg='#c0392b,#5a1010', hero=h, m=[
 (balloon(80, 95, 36, '#8fd3ff') + balloon(235, 80, 62, '#ff8fa3') + T(80, 172, 'cold', 23) + T(296, 172, 'hot', 23) + T(150, 210, 'V₁ ÷ T₁ = V₂ ÷ T₂', 22) + ar(125, 95, 160, 95, INK, 6), 'Charles’ law', 'Heat a gas at constant pressure and it expands. Use kelvin.'),
 (''.join(O(35 + i * 18, 70 + j * 18, 9, '#8fe3a8', INK, 2) for i in range(4) for j in range(4)) + R(20, 45, 90, 95, 'none') + R(122, 45, 90, 95, 'none') + ''.join(O(137 + (i * 19) % 72, 92 + (i // 4) * 18 + (i % 2) * 5, 9, '#8fd3ff', INK, 2) for i in range(11)) + R(224, 45, 90, 95, 'none') + ''.join(O(240 + a, 60 + b, 9, '#ff8fa3', INK, 2) for a, b in ((5, 5), (48, 20), (20, 45), (55, 62))) + T(65, 175, 'solid', 22) + T(167, 175, 'liquid', 22) + T(269, 175, 'gas', 22), 'Kinetic theory', 'All particles are moving. Hotter particles move faster.'),
 (big(165, 85, 'pV = nRT', 50, '#c0392b') + T(165, 128, 'Pa   m³   mol   K', 24) + T(165, 172, 'R = 8.31 J mol⁻¹ K⁻¹', 22) + T(165, 203, 'K = °C + 273', 22), 'Ideal gas equation', 'Check the units first: cm³ ÷ 1 000 000 gives m³.')],
 big='Gas pressure comes from particles hitting the walls.', q='A gas is at 27 °C. What is that in kelvin?')
