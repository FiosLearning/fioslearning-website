from art import *
W = '#fff'; Y = '#ffd166'
PO = {}

# 19 pH
cs = ['#d7191c', '#e8453c', '#f26b38', '#f7943e', '#fbb84a', '#fdd95b', '#e6e34f', '#6fc24a', '#3fae6a', '#2f9e94', '#2b7fb8', '#3a62c4', '#4a48b8', '#5a35a5', '#5a1f8a']
h = big(561, 48, 'The pH rainbow', 38, W)
for i, c in enumerate(cs):
    H = 250 + (abs(i - 7) * 9); x = 46 + i * 69
    h += R(x, 330 - H / 2, 64, H, c, INK, 4, 14) + big(x + 32, 343, str(i), 32, W if i not in (4, 5, 6) else INK)
for i, s, up in ((1, 'stomach acid', 1), (2, 'lemon', 0), (3, 'vinegar', 1), (5, 'black coffee', 0), (7, 'pure water', 1), (8, 'baking soda', 0), (11, 'ammonia cleaner', 1), (14, 'caustic soda', 0)):
    x = min(1010, max(105, 78 + i * 69)); H = 250 + abs(i - 7) * 9; y = 330 - H / 2 - 32 if up else 330 + H / 2 + 38
    h += pill(x, y, s, 23)
h += ar(500, 575, 60, 575, '#ff8fa3', 12) + ar(622, 575, 1062, 575, '#9db8ff', 12) + T(270, 612, 'more H⁺, more acidic', 28, W) + T(850, 612, 'more OH⁻, more basic', 28, W) + T(561, 584, 'neutral', 28, W)
PO[19] = dict(bg='#26324d,#0e1526', hero=h, m=[
 (''.join(R(18 + i * 104, 60, 90, 90, '#eef4ff', r=10) for i in range(3)) + ''.join(O(63 + i * 104 + (k * 13) % 60 - 28, 82 + (k * 29) % 50, 7, '#e8453c', INK, 2) for i, n in ((0, 1), (1, 4), (2, 14)) for k in range(n)) + T(63, 45, 'pH 5', 22) + T(167, 45, 'pH 4', 22) + T(271, 45, 'pH 3', 22) + T(165, 192, '× 10 each step', 25, '#d62839'), 'Every step is ten times', 'pH 3 has ten times more H⁺ than pH 4, and 100 times more than pH 5.'),
 (big(165, 58, 'pH = −log₁₀[H⁺]', 31, '#1d4e89') + T(165, 108, 'pH + pOH = 14', 28) + T(165, 148, '[H⁺][OH⁻] = 1 × 10⁻¹⁴', 26) + T(165, 190, 'at 25 °C', 21, w=600), 'Do the maths', '0.01 M HCl: [H⁺] = 1 × 10⁻², so the pH is 2.'),
 (tube(62, 150, 115, '#e8453c', .6, 44) + tube(122, 150, 115, '#ffd93d', .6, 44) + tube(208, 150, 115, '#f6fafc', .6, 44) + tube(268, 150, 115, '#ff69b4', .6, 44) + T(90, 180, 'methyl orange', 18) + T(243, 180, 'phenolphthalein', 18) + T(62, 208, 'acid', 19, '#d62839') + T(122, 208, 'base', 19, '#1d6fb8') + T(208, 208, 'acid', 19, '#d62839') + T(268, 208, 'base', 19, '#1d6fb8'), 'Indicators', 'HIn ⇌ H⁺ + In⁻. The two forms have different colours.')],
 big='pH tells you how many hydrogen ions are in a solution.', q='What is the pH of 0.001 M HCl?')

# 20 Environment
h = '<rect x="0" y="-22" width="1122" height="332" fill="#8fd0f0"/>' + sun(110, 70, 48) + cloud(330, 80, 1.1) + cloud(760, 50, .9) + P('M-10 310Q250 200 520 290Q800 190 1140 270V400H-10Z', '#5aa84a', INK, 5)
h += ''.join(P(f'M{x} 262l14 -20l14 20', 'none', INK, 0) + O(x, 258, 26, W, INK, 4, 17) + O(x - 28, 248, 11, W, INK, 4) + O(x + 6, 254, 9, INK, 'none', 0, 6) + ''.join(L(x + a, 272, x + a, 290, INK, 5) for a in (-14, 14)) for x in (180, 275)) + R(860, 170, 130, 100, '#c9793b', INK, 5, 4) + P('M845 172L925 110L1005 172Z', '#8a2f1b', INK, 5) + R(905, 215, 40, 55, '#5b3a22', INK, 4, 3)
h += '<rect x="0" y="330" width="1122" height="390" fill="#1f7fae"/>' + '<rect x="370" y="330" width="380" height="390" fill="#3f8f5a"/><rect x="750" y="330" width="372" height="390" fill="#54603a"/>' + P('M0 330q35 -16 70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0', 'none', W, 5)
h += fish(130, 440, 1) + fish(260, 520, .8, '#ff7f7f') + ''.join(P(f'M{x} 600q-14 -30 0 -60t0 -50', 'none', '#2fae5a', 9) for x in (60, 200, 330)) + ''.join(O(385 + i * 26, 338 + (i % 3) * 7, 19, '#8bd34a', INK, 3, 12) for i in range(14)) + fish(560, 470, .8, '#ffb35c') + ''.join(O(770 + i * 28, 338 + (i % 3) * 7, 19, '#7a7a2f', INK, 3, 12) for i in range(13)) + '<g transform="rotate(180 930 450)">' + fish(930, 450, .95, '#b9b9a5', True) + '</g>' + ''.join(O(820 + (i * 53) % 260, 500 + (i * 31) % 60, 9, '#ff8fa3', INK, 2, 5) for i in range(12))
h += ar(420, 215, 420, 312, Y, 11) + pill(480, 195, 'fertiliser and slurry wash in', 26, Y) + pill(185, 585, '1  clean water', 27) + pill(560, 585, '2  algae block the light', 27) + pill(935, 585, '3  oxygen runs out', 27)
PO[20] = dict(bg='#2e7d32,#12401a', hero=h, m=[
 ('<rect width="330" height="225" fill="#0f2540"/>' + O(165, 235, 110, '#3f8fd0', INK, 4) + P('M95 175q30 -30 60 -8t50 -4q30 10 20 30l-60 20q-50 0 -70 -38Z', '#5aa84a', 'none', 0) + P('M35 225A130 130 0 0 1 295 225', 'none', 'rgba(255,255,255,.45)', 16) + sun(40, 40, 18) + ar(62, 55, 125, 115, '#ffe27a', 7) + ar(200, 130, 245, 45, '#ff7b6b', 7) + carc(225, 150, 262, 172, -50, '#ff7b6b', 7) + T(285, 32, 'infrared', 19, W), 'Greenhouse effect', 'Gases such as CO₂, CH₄ and water vapour absorb infrared and send some back.'),
 (''.join(R(10 + i * 64, 90, 54, 60, c, r=6) + T(37 + i * 64, 178 + (i % 2) * 26, s, 18) for i, (c, s) in enumerate((('#b08d57', 'screen'), ('#c9b27c', 'clump'), ('#b9d3c2', 'settle'), ('#a5dbe8', 'filter'), ('#8fd8ff', 'chlorine')))) + ''.join(ar(62 + i * 64, 120, 74 + i * 64, 120, INK, 3) for i in range(4)) + T(165, 55, 'dirty  →  clean', 24), 'Cleaning our water', 'Screening, flocculation, sedimentation, filtration, then chlorination.'),
 (R(65, 30, 70, 130, '#d8ecfa', r=12) + R(195, 30, 70, 130, '#d8ecfa', r=12) + R(80, 14, 40, 20, INK, r=4) + R(210, 14, 40, 20, INK, r=4) + ''.join(O(80 + (i * 17) % 42, 55 + i * 9, 5, '#1d6fb8', 'none', 0) for i in range(10)) + ''.join(O(212 + (i * 17) % 40, 70 + i * 30, 5, '#1d6fb8', 'none', 0) for i in range(3)) + T(100, 190, 'day 0', 22) + T(230, 190, 'day 5', 22) + T(165, 100, '→', 34) + T(165, 214, 'dissolved oxygen drops', 19), 'BOD', 'The oxygen used up in five days at 20 °C in the dark. High BOD means pollution.')],
 big='Small amounts of the wrong substance can change a whole river.', q='Why does a river with too much algae lose its oxygen?')

# 21 Thermochemistry
def prof(x, y, up, c1, c2, a, b, t, dh):
    e1 = y + 270 if up else y + 170; e2 = y + 180 if up else y + 290; top = y + 95
    s = R(x, y, 500, 390, 'rgba(255,255,255,.95)', INK, 5, 24) + big(x + 250, y + 46, t, 32, c1) + ar(x + 45, y + 355, x + 45, y + 70, INK, 4) + ar(x + 45, y + 355, x + 470, y + 355, INK, 4) + T(x + 28, y + 215, 'energy', 22, rot=-90)
    s += P(f'M{x + 60} {e1}H{x + 160}C{x + 210} {e1} {x + 215} {top} {x + 250} {top}S{x + 290} {e2} {x + 340} {e2}H{x + 450}', 'none', c1, 8)
    return s + T(x + 110, e1 - 14, a, 23) + T(x + 402, e2 + (-14 if up else 32), b, 23) + ar(x + 318, e1, x + 318, e2 + (6 if up else -6), c2, 7) + L(x + 165, e1, x + 335, e1, '#9aa5b5', 3, '7 7') + T(x + 330, (e1 + e2) / 2 + 8, dh, 26, c2, 'start')
h = prof(40, 20, 0, '#d62839', '#e07b00', 'reactants', 'products', 'Exothermic: heat out', 'ΔH −') + prof(582, 20, 1, '#1d6fb8', '#1d6fb8', 'reactants', 'products', 'Endothermic: heat in', 'ΔH +')
h += flame(105, 600, 1.1) + T(320, 505, 'burning, respiration,', 28, W) + T(320, 540, 'neutralisation', 28, W) + T(320, 580, 'feels hot', 28, Y) + P('M590 600L615 500H680L705 600Z', '#bfe8ff', INK, 5) + ''.join(L(648 - 30 * math.cos(a), 555 - 30 * math.sin(a), 648 + 30 * math.cos(a), 555 + 30 * math.sin(a), '#1d6fb8', 6) for a in (0, 1.047, 2.094)) + T(890, 505, 'photosynthesis,', 28, W) + T(890, 540, 'cold packs', 28, W) + T(890, 580, 'feels cold', 28, '#a8e4ff')
PO[21] = dict(bg='#e65100,#7a1f00', hero=h, m=[
 (B(75, 70, 30, W, 'H') + B(150, 70, 30, COL['Cl'], 'Cl') + star(112, 70, 26, '#ff8a1f') + T(112, 135, 'break: energy in', 21, '#1d6fb8') + mol('HCl', 262, 70, .9) + T(232, 165, 'make: energy out', 21, '#d62839') + T(165, 208, 'ΔH = in − out', 24), 'Bond energies', 'Breaking bonds takes in energy. Making bonds gives out energy.'),
 (R(60, 60, 110, 110, '#fff', r=12) + R(72, 85, 86, 75, '#ffd1a8', 'none', 0, 6) + R(48, 46, 134, 20, '#c9d2de', r=5) + therm(110, 140, 120, .55) + big(250, 88, 'q = mcΔT', 27, '#d62839') + T(250, 128, 'then divide', 21) + T(250, 154, 'by moles', 21) + T(115, 205, 'polystyrene cup', 20), 'Measure it', 'Mix the solutions, find the temperature rise and work out the heat.'),
 (O(60, 165, 34, '#ffe0b3') + T(60, 173, 'start', 20) + O(270, 165, 34, '#c9f2d8') + T(270, 173, 'finish', 20) + O(165, 45, 34, '#d4e6ff') + T(165, 53, 'via', 20) + ar(98, 165, 232, 165, '#d62839', 8) + ar(85, 138, 135, 72, '#1d6fb8', 8) + ar(195, 72, 245, 138, '#1d6fb8', 8) + T(165, 219, 'same ΔH both ways', 20), 'Hess’s law', 'The heat change depends only on the start and the finish, not the route.')],
 big='Exothermic reactions give out heat. Endothermic reactions take it in.', q='Is breaking a bond exothermic or endothermic?')

# 22 Electrochemistry
h = beaker(130, 560, 300, 260, '#dfe9f2', .8) + beaker(690, 560, 300, 260, '#4aa3e8', .8)
h = R(235, 220, 60, 270, '#aab4c2', INK, 5, 4) + R(825, 220, 60, 270, '#d9793b', INK, 5, 4) + h + P('M360 500V270Q360 235 400 235H720Q760 235 760 270V500', 'none', INK, 44) + P('M360 500V270Q360 235 400 235H720Q760 235 760 270V500', 'none', '#fff3c4', 34)
h += P('M265 220V75H500M620 75H855V220', 'none', INK, 10) + P('M265 220V75H500M620 75H855V220', 'none', '#ffb3b3', 4) + bulb(561, 72, 1.15) + ''.join(O(x, 75, 17, '#8fd3ff') + T(x, 83, '−', 25) for x in (320, 395, 710, 790)) + ar(320, 125, 470, 125, Y, 9) + ar(660, 125, 800, 125, Y, 9)
h += pill(561, 268, 'salt bridge: ions flow', 25, '#fff3c4') + big(190, 262, 'Zn', 36, W) + big(935, 262, 'Cu', 36, W) + B(180, 470, 27, '#b9c2cf', 'Zn²⁺', z=20) + B(405, 520, 24, '#b9c2cf', 'Zn²⁺', z=18) + B(930, 460, 27, '#1d4e89', 'Cu²⁺', z=20) + B(790, 525, 24, '#1d4e89', 'Cu²⁺', z=18)
h += pill(280, 595, 'Anode: Zn → Zn²⁺ + 2e⁻', 27) + pill(842, 595, 'Cathode: Cu²⁺ + 2e⁻ → Cu', 27) + T(561, 420, 'electrons go', 27, W) + T(561, 452, 'through the wire', 27, W) + big(561, 525, '1.10 V', 46, Y)
PO[22] = dict(bg='#1b6b3a,#08301a', hero=h, m=[
 (beaker(65, 165, 200, 120, '#e3f3ff', .75) + R(110, 40, 16, 105, '#6b7788', r=2) + R(204, 40, 16, 105, '#6b7788', r=2) + ''.join(O(100 + (i * 13) % 34, 85 + i * 6, 5, W, INK, 2) for i in range(11)) + ''.join(O(196 + (i * 13) % 34, 88 + i * 10, 5, W, INK, 2) for i in range(5)) + T(118, 30, '−', 34, '#1d6fb8') + T(212, 30, '+', 34, '#d62839') + T(100, 200, '2H₂ cathode', 21) + T(240, 200, 'O₂ anode', 21), 'Electrolysis', 'Electricity splits water: twice as much hydrogen as oxygen.'),
 (R(35, 30, 260, 135, '#e8edf3', r=14) + R(50, 45, 50, 105, '#4a4f5c', r=4) + R(230, 45, 50, 105, '#6f86d6', r=4) + L(165, 42, 165, 154, '#9aa5b5', 5, '8 9') + ''.join(B(130 + i * 34, 70 + i * 28, 14, COL['Li'], '+', z=22) for i in range(3)) + ar(120, 145, 215, 145, '#d62839', 5) + T(80, 195, 'anode: carbon', 19) + T(248, 195, 'cathode: CoO₂', 19), 'Lithium-ion battery', 'Using it: Li⁺ ions move to the cathode. Charging sends them back.'),
 (''.join(R(25, 20 + i * 36, 170 - i * 24, 30, c, INK, 3, 6) + T(35, 43 + i * 36, s, 21, a='start') for i, (s, c) in enumerate((('K  Na  Mg', '#ff7b6b'), ('Zn  Fe', '#ffb35c'), ('Pb', '#ffe27a'), ('Cu', '#c9f2d8'), ('Ag  Au', '#d4e6ff')))) + ar(285, 185, 285, 30, '#d62839', 9) + T(255, 110, 'more reactive', 21, rot=-90), 'Electrochemical series', 'A metal pushes out any metal that is lower down.')],
 big='In every cell: oxidation at the anode, reduction at the cathode.', q='Which way do the electrons move in a zinc and copper cell?')

# 23 Carbon
h = ''
c0 = (210, 225); nb = [(210, 95), (95, 285), (325, 270), (235, 350)]
st = [[(150, 55), (270, 55), (232, 45)], [(40, 240), (45, 335), (120, 350)], [(385, 225), (382, 320), (330, 340)], [(170, 395), (300, 392), (240, 415)]]
h += ''.join(L(*nb[i], *p, 'rgba(191,232,255,.6)', 6, '3 11') for i in range(4) for p in st[i]) + ''.join(L(*c0, *p, '#bfe8ff', 10) for p in nb) + ''.join(B(*p, 30, '#bfe8ff', 'C') for p in nb + [c0])
for k in range(3): h += '<g transform="translate(%d %d) skewX(-28) scale(1 .3)">' % (505, 110 + k * 115) + hexes(20, 40, 38, 4, 3, W, '#9fb0c8', 9) + '</g>'
h += ''.join(L(500 + i * 62, 195 + k * 115, 500 + i * 62, 226 + k * 115, 'rgba(255,255,255,.65)', 3, '4 9') for k in (0, 1) for i in range(4))
cx, cy = 935, 240; h += O(cx, cy, 128, 'rgba(255,255,255,.16)', W, 6)
pn = [(cx + 48 * math.sin(i * 1.2566), cy - 48 * math.cos(i * 1.2566)) for i in range(5)]; po = [(cx + 90 * math.sin(i * 1.2566), cy - 90 * math.cos(i * 1.2566)) for i in range(5)]
rm = [(cx + 127 * math.sin(i * 1.2566 + d), cy - 127 * math.cos(i * 1.2566 + d)) for i in range(5) for d in (-.24, .24)]; md = [(cx + 98 * math.sin(i * 1.2566 + .628 + d), cy - 98 * math.cos(i * 1.2566 + .628 + d)) for i in range(5) for d in (-.0,)]
h += ''.join(L(*pn[i], *pn[(i + 1) % 5], W, 6) + L(*pn[i], *po[i], W, 6) + L(*po[i], *rm[2 * i], W, 5) + L(*po[i], *rm[2 * i + 1], W, 5) for i in range(5)) + ''.join(O(x, y, 10, Y, INK, 3) for x, y in pn + po + rm)
for x, t, a, b in ((210, 'Diamond', 'every atom joined to 4 others', 'very hard, does not conduct'), (575, 'Graphite', 'flat layers that slide', 'soft, conducts electricity'), (935, 'Fullerene C₆₀', 'a cage like a football', 'a separate molecule')): h += big(x, 480, t, 36, Y) + T(x, 522, a, 26, W) + T(x, 556, b, 26, W, w=600)
h += T(561, 604, 'All three are made of carbon only', 30, W)
PO[23] = dict(bg='#9b1c31,#3d0711', hero=h, m=[
 (R(70, 25, 90, 150, '#dfe5ec', r=8) + ''.join(R(72, 28 + i * 29, 86, 27, c, 'none', 0, 2) + T(176, 49 + i * 29, s, 20, a='start') for i, (s, c) in enumerate((('gas, 1–4 C', '#eaf6ff'), ('petrol', '#ffe99c'), ('kerosene', '#ffc766'), ('diesel', '#d98b3a'), ('bitumen', '#3a2a20')))) + ar(45, 45, 45, 165, '#d62839', 6) + T(30, 105, 'hotter', 20, rot=-90) + flame(115, 224, .42), 'Splitting crude oil', 'Longer chains have stronger forces, so they boil at higher temperatures.'),
 (mol('CH4', 42, 80, .58) + mol('C2H4', 150, 80, .62) + bd(254, 80, 290, 80, 3, INK, 4) + L(238, 80, 250, 80, INK, 5) + L(300, 80, 312, 80, INK, 5) + B(228, 80, 10, W) + B(255, 80, 18, COL['C']) + B(293, 80, 18, COL['C']) + B(318, 80, 10, W) + T(50, 150, 'alkane', 21) + T(150, 150, 'alkene', 21) + T(278, 150, 'alkyne', 21) + T(50, 180, 'single', 20, '#9b1c31') + T(150, 180, 'double', 20, '#9b1c31') + T(278, 180, 'triple', 20, '#9b1c31'), 'Three families', 'Alkenes and alkynes are unsaturated. Alkanes are saturated.'),
 (tube(85, 165, 130, '#d9602b', .6, 54) + ar(130, 105, 195, 105, INK, 7) + tube(245, 165, 130, '#f6fafc', .6, 54) + T(162, 85, '+ ethene', 21) + T(85, 200, 'bromine water', 20) + T(245, 200, 'colourless', 20), 'Test for C=C', 'An alkene turns bromine water from orange to colourless.')],
 big='Carbon can form four bonds, so it makes chains, rings and cages.', q='Why can graphite conduct electricity but diamond cannot?')

# 24 Families
h = big(561, 48, 'Spot the functional group', 38, W)
F = [('Alcohol', '–OH', 'ethanol', 'hand gel', '#8fd3ff'), ('Aldehyde', '–CHO', 'benzaldehyde', 'almonds', '#ffd9a8'), ('Ketone', 'C=O', 'propanone', 'nail varnish remover', '#ffb3c7'), ('Carboxylic acid', '–COOH', 'ethanoic acid', 'vinegar', '#ffe27a'), ('Ester', '–COO–', 'ethyl ethanoate', 'fruity smells', '#c9f2a8'), ('Chloroalkane', '–Cl', 'dichloromethane', 'solvents', '#d9b3ff')]
for i, (n, g, ex, us, c) in enumerate(F):
    x = 40 + (i % 3) * 354; y = 80 + (i // 3) * 262; cx = x + 270; cy = y + 95
    h += R(x, y, 336, 245, c, INK, 5, 24) + T(x + 22, y + 42, n, 30, a='start', w=800) + big(x + 22, y + 112, g, 46, '#9b1c31', 'start') + T(x + 22, y + 170, ex, 25, a='start') + T(x + 22, y + 210, us, 24, '#3d4b60', 'start', 600)
    X, Yy = x + 285, y + 175
    h += [R(X - 30, Yy - 55, 60, 95, '#eaf6ff', INK, 5, 10) + R(X - 12, Yy - 82, 24, 28, INK, INK, 4, 4) + T(X, Yy + 5, 'gel', 24),
          O(X - 14, Yy, 25, '#b5793b', INK, 5, 36) + O(X + 16, Yy + 18, 20, '#c98d4c', INK, 5, 30) + L(X - 18, Yy - 18, X - 18, Yy + 18, INK, 3),
          R(X - 28, Yy - 15, 56, 55, '#ff5c8a', INK, 5, 12) + R(X - 13, Yy - 72, 26, 58, INK, INK, 4, 5),
          P(f'M{X - 14} {Yy - 80}H{X + 14}V{Yy - 45}Q{X + 32} {Yy - 25} {X + 32} {Yy}V{Yy + 40}H{X - 32}V{Yy}Q{X - 32} {Yy - 25} {X - 14} {Yy - 45}Z', '#c98d4c', INK, 5),
          P(f'M{X - 5} {Yy + 40}Q{X + 60} {Yy + 10} {X + 28} {Yy - 60}Q{X + 26} {Yy} {X - 32} {Yy + 14}Q{X - 26} {Yy + 40} {X - 5} {Yy + 40}Z', '#ffd93d', INK, 5),
          R(X - 32, Yy - 40, 64, 80, '#b9c2cf', INK, 5, 6) + R(X - 14, Yy - 62, 28, 22, '#e8453c', INK, 4, 4) + T(X, Yy + 8, 'Cl', 28)][i]
PO[24] = dict(bg='#00796b,#00332c', hero=h, m=[
 (''.join(R(20 + i * 76, 170 - v, 60, v, c, INK, 4, 4) + T(50 + i * 76, 195, s, 17) for i, (v, c, s) in enumerate(((32, '#c9d2de', 'alkane'), (68, '#ffd9a8', 'aldehyde'), (102, '#8fd3ff', 'alcohol'), (135, '#ffe27a', 'acid')))) + T(110, 45, 'boiling point', 22) + T(165, 217, 'similar size', 18, w=600), 'Who boils highest?', 'Hydrogen bonds hold alcohols and acids together.'),
 (B(50, 60, 22, COL['C']) + bd(72, 60, 92, 60, 2, INK, 5) + B(114, 60, 22, COL['C']) + ar(145, 60, 190, 60, INK, 6) + T(255, 68, 'many join', 21) + ''.join(L(22 + i * 36, 150, 58 + i * 36, 150, INK, 6) for i in range(8)) + ''.join(B(40 + i * 36, 150, 16, COL['C']) for i in range(8)) + T(82, 108, 'ethene', 20) + T(165, 200, 'poly(ethene)', 22), 'Plastics', 'The C=C bonds open and thousands of monomers join. Nothing is lost.'),
 (P('M80 40V190', 'none', '#6b4a2b', 12) + ''.join(P(f'M80 {60 + i * 28}Q{80 + d * 40} {40 + i * 28} {80 + d * 58} {66 + i * 28}Q{80 + d * 34} {74 + i * 28} 80 {60 + i * 28}Z', '#6fbf5a', INK, 3) for i in range(4) for d in (-1, 1)) + ar(150, 110, 200, 110, INK, 7) + O(262, 105, 46, W) + L(222, 105, 302, 105, INK, 4) + T(262, 175, 'aspirin', 22) + T(80, 214, 'willow', 22), 'Medicines from nature', 'Aspirin came from a substance in willow bark.')],
 big='The functional group decides how a compound behaves.', q='Which boils higher, propane or ethanol? Why?')

# 25 Organic reactions
h = ''
nd = {'alkane': (150, 110, 'Alkane', 'C₂H₆', '#c9d2de'), 'alkene': (561, 110, 'Alkene', 'C₂H₄', '#8fd3ff'), 'cl': (150, 330, 'Chloroalkane', 'C₂H₅Cl', '#c9f2a8'), 'ol': (561, 330, 'Alcohol', 'C₂H₅OH', '#ffe27a'), 'al': (970, 330, 'Aldehyde', 'CH₃CHO', '#ffd9a8'), 'ac': (970, 535, 'Carboxylic acid', 'CH₃COOH', '#ff9f8f'), 'es': (561, 535, 'Ester', 'CH₃COOC₂H₅', '#ffb3e0')}
cl = '#fff'
h += ar(420, 110, 292, 110, cl, 10) + ar(150, 162, 150, 276, cl, 10) + ar(440, 155, 262, 278, cl, 10) + ar(561, 276, 561, 164, cl, 10) + ar(703, 330, 828, 330, cl, 10) + ar(970, 384, 970, 482, cl, 10) + ar(828, 535, 705, 535, cl, 10) + ar(561, 384, 561, 482, cl, 10)
for x, y, n, f, c in nd.values(): h += R(x - 140, y - 50, 280, 100, c, INK, 5, 26) + T(x, y - 8, n, 28, w=800) + T(x, y + 30, f, 28)
for x, y, s in ((356, 78, '+ H₂ (Ni)'), (150, 220, 'Cl₂, UV light'), (372, 222, '+ HCl'), (650, 222, 'Al₂O₃, heat'), (766, 296, 'oxidise'), (1040, 434, 'oxidise'), (766, 574, '+ alcohol'), (650, 434, '+ acid')): h += pill(x, y, s, 23, Y)
h += '<g transform="translate(860 40)">' + R(0, 0, 230, 150, 'rgba(255,255,255,.14)', W, 4, 20) + lines(115, 42, ['Map of organic', 'reactions: follow', 'the arrows'], 27, W) + '</g>'
h += '<g transform="translate(150 530)">' + flask(0, 60, .7, '#ffb3e0', .5, bubbles(-30, 5, 60, 40, 6)) + '</g>'
PO[25] = dict(bg='#ad1457,#4a0524', hero='<g transform="translate(28 12) scale(.95)">' + h + '</g>', m=[
 (O(165, 105, 38, '#f0c040') + T(165, 112, 'grease', 20) + ''.join(P(f'M{165 + 34 * math.cos(a)} {105 + 34 * math.sin(a)}L{165 + 72 * math.cos(a)} {105 + 72 * math.sin(a)}', 'none', '#7a8699', 5) + O(165 + 78 * math.cos(a), 105 + 78 * math.sin(a), 12, '#4f8cff', INK, 3) for a in [i * math.pi / 6 for i in range(12)]) + T(165, 214, 'heads in water, tails in grease', 19), 'How soap works', 'Fat + NaOH makes soap. It lifts grease off so water can rinse it away.'),
 (B(60, 70, 30, COL['Cl'], 'Cl') + B(112, 70, 30, COL['Cl'], 'Cl') + star(88, 25, 18, '#a77be0', 8, .5) + T(150, 28, 'UV', 24, '#7a3b9a') + ar(155, 70, 200, 70, INK, 6) + B(235, 70, 30, COL['Cl'], 'Cl•', z=22) + B(300, 70, 26, COL['Cl'], 'Cl•', z=20) + T(165, 145, 'start, keep going, stop', 22) + T(165, 185, 'CH₄ + Cl₂ → CH₃Cl + HCl', 21, '#ad1457'), 'Substitution', 'UV light splits chlorine into free radicals. They start a chain reaction.'),
 (flask(75, 170, .72, '#fdf3dc', .5) + ar(130, 110, 175, 110, INK, 6) + ''.join(P(f'M{205 + i * 26} {160 - (i % 2) * 14}l12 -46l12 46Z', '#e6f6ff', INK, 3) for i in range(4)) + T(75, 200, 'hot solution', 20) + T(250, 200, 'pure crystals', 20) + T(250, 80, 'cool it', 22, '#1d6fb8'), 'Recrystallisation', 'Dissolve in hot water, filter, cool, then filter and dry the crystals.')],
 big='Learn the map: each arrow is a reaction with its own conditions.', q='What do you need to turn ethanol into ethene?')

# 26 Limiting reactants
h = bench(500, '#6b3f1d')
br = lambda x, y, w=120, c='#e8b36a': P(f'M{x - w / 2} {y}V{y - 34}Q{x - w / 2 - 14} {y - 62} {x} {y - 64}Q{x + w / 2 + 14} {y - 62} {x + w / 2} {y - 34}V{y}Z', c, INK, 5)
ch = lambda x, y, w=110: R(x - w / 2, y - 20, w, 20, '#ffd21f', INK, 4, 3) + O(x - 20, y - 10, 5, '#e0a800', 'none', 0) + O(x + 24, y - 8, 4, '#e0a800', 'none', 0)
def sw(x, y): return R(x - 70, y - 22, 140, 22, '#e8b36a', INK, 5, 6) + P(f'M{x - 64} {y - 22}H{x + 64}L{x + 50} {y - 34}H{x - 50}Z', '#ffd21f', INK, 4) + R(x - 70, y - 58, 140, 24, '#e8b36a', INK, 5, 10)
h += ''.join(R(70 + (i % 2) * 130, 480 - (i // 2) * 44 - 34, 120, 34, '#e8b36a', INK, 5, 10) for i in range(8)) + T(195, 270, '8 slices of bread', 28, W) + ''.join(ch(470, 490 - i * 34) for i in range(3)) + T(470, 350, '3 slices of cheese', 28, W) + big(355, 425, '+', 54, Y) + ar(560, 430, 660, 430, Y, 14) + ''.join(sw(780, 490 - i * 72) for i in range(3)) + T(780, 250, '3 sandwiches', 30, W) + ''.join(R(925, 480 - i * 44 - 34, 120, 34, '#e8b36a', INK, 5, 10) for i in range(2)) + T(985, 370, '2 left over', 28, W)
h += big(561, 60, '2 bread + 1 cheese → 1 sandwich', 38, W) + bub(490, 170, ['We ran out first.', 'I am the limiting reactant!'], 480, 318, 28, '#ffe27a') + T(561, 575, 'Excess: the bread. Limiting: the cheese.', 34, W)
PO[26] = dict(bg='#37598f,#16264a', hero=h, m=[
 (''.join(mol('H2', 45 + (i % 2) * 62, 45 + (i // 2) * 48, .75) for i in range(4)) + mol('O2', 75, 150, .75) + ar(130, 90, 175, 90, INK, 6) + ''.join(mol('H2O', 222 + i * 78, 45, .55) for i in range(2)) + ''.join(mol('H2', 230 + i * 62, 130, .75) for i in range(2)) + T(262, 170, 'H₂ left over', 20) + T(165, 210, '2H₂ + O₂ → 2H₂O', 22), 'With molecules', 'Four H₂ and one O₂: the oxygen is used up first.'),
 (big(165, 50, '% yield', 34, '#37598f') + T(140, 95, 'actual yield', 25) + L(55, 108, 225, 108, INK, 4) + T(140, 138, 'theoretical yield', 25) + T(280, 116, '× 100', 25) + R(40, 165, 250, 28, W, r=14) + R(40, 165, 188, 28, '#8fe3a8', r=14) + T(134, 187, '75%', 21), 'How much did you get?', 'Real reactions lose some product, so the yield is below 100%.'),
 (R(30, 25, 125, 60, '#ffd9a8') + T(92, 50, 'moles A', 20) + T(92, 75, '÷ number', 20) + R(175, 25, 125, 60, '#d4e6ff') + T(237, 50, 'moles B', 20) + T(237, 75, '÷ number', 20) + T(165, 130, 'compare them', 23) + ar(165, 142, 165, 172, INK, 6) + T(165, 203, 'smaller one is limiting', 23, '#d62839'), 'Find the limiting one', 'Divide the moles by the number in front, then pick the smaller answer.')],
 big='The limiting reactant runs out first and decides how much you make.', q='You have 3 mol H₂ and 2 mol O₂. Which one is limiting?')
