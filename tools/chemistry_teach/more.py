"""The second set of extra slides (January 2027): about a quarter more teaching content in every deck.
y1 to y26 add slides next to the topic they belong to (d.at picks the slide to follow). RECAP is the six-card recap,
MISTAKES tops “Spot the mistake” up to four, TF swaps true or false items that repeated another slide, MOVE puts the slides
in extra.py beside their topic, and HL lists the new slide titles that are Higher Level only."""
import math
from art import *

HL = {2: [], 3: ['Energy of one photon', 'Three series', 'Four scientists', 'How many electrons fit in level 3'], 4: ['Write the configuration', 'The blocks of the table', 'Ions: take the 4s'],
    5: ['Predict the shape of PCl₃'], 6: ['Boiling points down the halogens', 'CCl₄ or CHCl₃'], 9: [], 11: ['Find the conjugate pairs', 'Acid one minute'], 12: ['Fluoride in tap water'],
    14: ['Watch the numbers', 'Balance dichromate'], 17: ['What happens on a catalyst'], 18: ['What changes Kc'], 19: ['From pH back', 'Dilute it', 'How an indicator works', 'Your turn: round three', 'Your turn: round four'],
    20: ['Solids dissolved in river water'], 21: ['Heat of formation of ethanol'], 22: ['What forms at each electrode', 'Which metal is it'], 23: ['Cis or trans', 'Count the bonds'], 25: ['How do we know they are free radicals'],
    26: ['Spot it fast', 'Add more and more', 'Two masses, one answer']}

MOVE = {4: [('Electrons in main', 'Mass spectrometer')], 5: [('Dot-and-cross', 'Ionic or covalent'), ('Delocalised', 'What shape')], 6: [('How water pulls', 'Forces explain')], 7: [('State and cond', 'Which group is it')],
    9: [('What the kinetic', 'Everything is moving')], 10: [('Separate the', 'Physical or chemical'), ('Chromatography', 'Separate the')], 12: [('How full is', 'Ways to say')], 17: [('When collision', 'Collision theory'), ('Two energy', 'A lower hill')],
    20: [('The carbon cycle', 'Heavy metals')], 22: [('Three ways to', 'Portable power')], 23: [('Carbon at work', 'Same atoms'), ('Why alkanes', 'Why longer')], 24: [('Four ways', 'Which family'), ('Cyclohexane', 'Does it dissolve')],
    25: [('Arrows show', 'Ethene and bromine'), ('Too much or', 'How soap works'), ('Why ethanoic', 'Tests for')]}

MISTAKES = {2: [('Electrons have a mass of 1.', 'A proton and a neutron have a relative mass of 1. An electron is 1/1836 of that.')], 4: [('Sodium has the arrangement 2, 8, 1, so it is in Period 1.', 'The number of levels gives the period, so it is Period 3. The one outer electron gives Group 1.')],
    7: [('Iodine is more reactive than chlorine because it is bigger.', 'Bigger halogens are less reactive. The incoming electron is further from the nucleus.')], 8: [('One mole of water contains 3 × 6.02 × 10²³ molecules.', 'It has 6.02 × 10²³ molecules. It has three times as many atoms.')],
    11: [('Acids and bases only react in water.', 'NH₃ gas and HCl gas react in air to give white NH₄Cl.')], 13: [('To change g L⁻¹ to % w/v you multiply by 10.', 'Divide by 10. 50 g in a litre is 5 g in 100 cm³, which is 5% w/v.')],
    14: [('The oxidising agent is oxidised.', 'It takes electrons from something else, so it is reduced.')], 15: [('Read the bottom of the meniscus for potassium manganate(VII).', 'The solution is too dark to see the bottom, so read the top.')],
    16: [('1 mol of MnO₄⁻ reacts with 1 mol of Fe²⁺.', 'The ratio is 1 : 5. MnO₄⁻ gains five electrons and each Fe²⁺ loses one.')], 18: [('Heating always gives more product.', 'Only when the forward reaction is endothermic. Heating favours the endothermic direction.')],
    19: [('A weak acid is the same as a dilute acid.', 'Weak means few molecules dissociate. Dilute means there is little acid in the water.')], 20: [('The greenhouse effect is all bad.', 'Without it the Earth would be about 30 °C colder. The problem is that it is getting stronger.')],
    21: [('A negative ΔH means the temperature goes down.', 'Negative means heat is given out, so the surroundings get warmer.')], 22: [('In electrolysis the cathode is positive.', 'The cathode is the negative electrode. Reduction always happens there.')],
    24: [('Propanone is an aldehyde because it has a C=O group.', 'Its C=O is in the middle of the chain, so it is a ketone. Aldehydes have it at the end.')], 26: [('A percentage yield of 120% means the experiment went very well.', 'You cannot make more than the theoretical yield. The product is wet or impure.')]}

TF = {3: {0: ('An excited atom is unstable.', True, 'The electron soon falls back and gives out light.'), 3: ('The 4s sublevel can hold four electrons.', False, 'Any s sublevel holds two electrons at most.')},
    6: {0: ('Ice floats because it is less dense than water.', True, 'Hydrogen bonds hold the molecules in an open structure.')}, 12: {0: ('A clean flask that is wet with deionised water will spoil the titre.', False, 'Water does not change the moles of acid or base in the flask.')},
    13: {3: ('The dilution factor from 25 cm³ to 250 cm³ is 10.', True, 'Divide the final volume by the original volume.')}, 14: {2: ('Galvanising coats iron with zinc.', True, 'The zinc keeps out air and water, and it corrodes first.')},
    15: {1: ('Potassium manganate(VII) is its own indicator.', True, 'The first lasting pale pink is the end point.')}, 16: {0: ('You should average the rough titre with the others.', False, 'Use only the accurate titres that agree.')},
    17: {0: ('Powder reacts faster than lumps.', True, 'It has more surface area for collisions.'), 2: ('A catalyst gives you more product.', False, 'You get the same amount, only faster.')}, 18: {0: ('Equilibrium can be reached starting with only the products.', True, 'The reaction can run from either side.')},
    20: {0: ('Nitrogen is a greenhouse gas.', False, 'N₂ and O₂ do not absorb infrared radiation.'), 3: ('Aluminium sulfate makes small particles clump together.', True, 'This is flocculation. The clumps then settle.')},
    21: {3: ('Photosynthesis is endothermic.', True, 'It takes in energy from sunlight.')}, 22: {0: ('Ions move through the salt bridge.', True, 'They keep each side neutral. Electrons travel in the wire.')}, 23: {2: ('Hexane dissolves well in water.', False, 'Hydrocarbons are non-polar, so they do not mix with water.')},
    25: {0: ('Ethene decolourises bromine water.', True, 'Bromine adds across the double bond.'), 1: ('Ketones are not easily oxidised.', True, 'They have no hydrogen on the C=O carbon to lose.'), 3: ('Soap is made with sodium chloride and fat.', False, 'It is made with fat and sodium hydroxide. Salt only helps the soap to separate.')},
    26: {0: ('The limiting reactant is used up first.', True, 'It decides how much product can form.'), 1: ('The limiting reactant is the one with the smaller mass.', False, 'Change to moles, then use the ratio in the equation.')}}

# small drawing helpers
def dipole(x, y, s, up='#fff'): return T(x, y, s, 26)
def box2(x, y, w, h, t, c='#fff', z=26): ls = t.split('\n'); return R(x, y, w, h, c, INK, 4, 14) + lines(x + w / 2, y + h / 2 + z * .35 - (len(ls) - 1) * z * .6, ls, z)
def pts(x, y, w, h, P_, c='#d62839', r=9): return ''.join(O(x + a * w, y - b * h, r, c) for a, b in P_)

def y1(d, k):
    d.at('A fair test')
    d.table('Plan it: four investigations', ['Question', 'Change', 'Measure', 'Keep the same'], [('Does salt make ice melt faster?', 'Mass of salt', 'Time to melt', 'Size of ice cube, room'), ('Which antacid is best?', 'Type of antacid', 'Volume of acid it neutralises', 'Mass of antacid, acid used'), ('Does light fade dye?', 'Hours of light', 'Colour, by photo', 'Type of dye and cloth'), ('Does stirring speed dissolving?', 'Turns per minute', 'Time to dissolve', 'Mass, water, temperature')], 'Groups choose one and write a full method.', widths=[3, 2.2, 2.6, 2.8])
    d.at('Numbers or')
    a = graph(95, 385, 500, 300, [([(.02, .08), (.98, .86)], '#1d4e89')], 'temperature (°C)', 'rate', z=26) + pts(95, 385, 500, 300, [(.1, .13), (.25, .28), (.4, .4), (.7, .63), (.88, .79)]) + pts(95, 385, 500, 300, [(.55, .2)], '#ffd166', 12) + T(440, 352, 'does not fit', 24)
    d.picture('Draw a graph that tells the truth', k.svg('A graph with five points near a straight line and one point that does not fit', a), ['What you **change** goes along the bottom. What you **measure** goes up the side.', 'Label both axes and give the **units**.', 'Draw one smooth line of best fit. Do not join the dots.', 'Check any point that does not fit.'], ('What should you do with the yellow point?', 'Repeat that reading. Keep a note of it. Do not just delete it.'), 'Graph paper: students plot six points from their own experiment.')
    d.at('Law or theory')
    d.sort('Hypothesis, law or theory?', ['Hypothesis', 'Law', 'Theory'], [('Hot water dissolves it faster', 0), ('This plant needs iron', 0), ('This metal is zinc', 0), ('Mass is conserved', 1), ('Boyle’s law for gases', 1), ('Kinetic theory of matter', 2), ('Collision theory', 2), ('Atomic theory', 2)], 'A hypothesis is for one test. A law describes a pattern. A theory explains it.')
    d.at('Check each other')
    d.flow('From an idea to trusted science', [('Write it up', 'The team writes the method, data and conclusion.'), ('Peer review', 'Other experts look for mistakes and ask questions.'), ('Publish', 'The paper goes into a journal for anyone to read.'), ('Repeat', 'Other groups try it. Do they get the same result?'), ('Accept or reject', 'If it keeps working, it becomes part of science.'), ('Keep testing', 'New evidence can still change it years later.')], 'Act it out: groups swap experiment write-ups and review them.')
    d.compare('Would you trust it?', [('Weak evidence', None, ['“A friend told me it works.”', 'One small test, never repeated.', 'The seller paid for the study and did not say so.', 'No method or data to check.']), ('Strong evidence', None, ['Large numbers and a fair comparison.', 'Repeated by other groups.', 'Says who paid for it.', 'Method and data are open to everyone.'])], ('An influencer sells a “detox” drink. Which side is the evidence on?', 'Usually the weak side. Ask for the data and who checked it.'), 'Students bring one claim from social media and place it on a side.')
    d.table('Irish scientists who changed chemistry', ['Scientist', 'From', 'Known for'], [('Robert Boyle', 'Lismore, Co. Waterford', 'Boyle’s law, and a clear idea of an element'), ('John Tyndall', 'Leighlinbridge, Co. Carlow', 'Showed that CO₂ and water vapour absorb heat'), ('George Johnstone Stoney', 'Co. Offaly', 'Gave the electron its name'), ('Kathleen Lonsdale', 'Newbridge, Co. Kildare', 'Proved with X-rays that the benzene ring is flat')], 'Each one comes back later in the course: chapters 9, 20, 2 and 23.')
    d.table('Helpful and harmful', ['Discovery', 'How it helped', 'The cost'], [('Fertilisers', 'Food for billions of people', 'Run-off pollutes rivers'), ('Plastics', 'Light, clean and cheap', 'Waste that does not break down'), ('CFC gases', 'Safe fridges and sprays', 'Damaged the ozone layer'), ('Medicines', 'Longer, healthier lives', 'Side effects and misuse')], 'Debate: should scientists be responsible for how their discoveries are used?')

def y2(d, k):
    d.at('Watch the rays')
    d.table('Cathode rays: what the clues mean', ['What was seen', 'What it means'], [('A cross in the tube casts a sharp shadow', 'The rays travel in straight lines'), ('A small paddle wheel turns', 'The rays are particles with mass'), ('They bend towards a positive plate', 'They are negative'), ('The same rays come from every metal', 'Electrons are in all atoms')], 'Cover the right side. Students write the conclusion for each clue.')
    d.at('Rutherford fires')
    ln = lambda y, f: ''.join(ar(20, v, 300, v, '#e07b00', 5) for v in f) if not y else y
    a = ''.join(O(175 + 50 * (i % 2), 30 + 38 * i, 30, '#ffd9a8') for i in range(5)) + ''.join(ar(15, 40 + 40 * i, 310, 40 + 40 * i, '#d62839', 5) for i in range(4))
    b = ''.join(O(175 + 50 * (i % 2), 30 + 38 * i, 30, '#eef4f8') + O(175 + 50 * (i % 2), 30 + 38 * i, 6, INK) for i in range(5)) + ar(15, 46, 310, 46, '#d62839', 5) + ar(15, 168, 310, 168, '#d62839', 5) + P('M15 125H200', 'none', '#d62839', 5) + ar(200, 125, 300, 92, '#d62839', 5) + P('M15 90H165', 'none', '#d62839', 5) + ar(165, 86, 40, 66, '#d62839', 5)
    d.compare('What they expected and what they saw', [('Expected', k.small('Alpha particles going straight through spread-out atoms', a), ['Positive charge is spread thinly, like pudding.', 'Every alpha particle should go **straight through**.']), ('Saw', k.small('Most alpha particles go through, one bends and one bounces back', b), ['Most went through, some bent, a few came **back**.', 'So the positive charge is packed into a tiny nucleus.'])], ('Which result ruled out the plum pudding model?', 'The few that came back. Spread-out charge could never turn an alpha particle around.'))
    d.vote(8)
    d.worked('How many come back?', 'About 1 alpha particle in every 8000 bounced back. If 4,000,000 alpha particles hit the foil, how many bounce back?', ['Number back = total ÷ 8000', '= 4,000,000 ÷ 8000', 'Ask: what does such a small number tell you?'], '500, so the nucleus is a very small target', note='The exact fraction depends on the thickness of the foil.')
    d.at('How big is')
    al = lambda x, y: B(x, y, 30, '#ffd166', 'α', z=34); n9 = lambda x, y: nucleus(x, y, 1.15, 9)
    a = al(70, 120) + ar(110, 120, 195, 120, INK, 7) + n9(265, 120) + T(265, 200, 'nitrogen', 28) + ar(335, 120, 430, 120, INK, 7) + B(500, 120, 32, '#e8453c', '+') + T(500, 200, 'proton', 28)
    a += al(70, 320) + ar(110, 320, 195, 320, INK, 7) + n9(265, 320) + T(265, 400, 'beryllium', 28) + ar(335, 320, 430, 320, INK, 7) + B(500, 320, 32, '#b9c2cf', '0') + T(500, 400, 'neutron', 28)
    d.picture('Finding the proton and the neutron', k.svg('Alpha particles hit nitrogen and a proton comes out; they hit beryllium and a neutron comes out', a), ['Rutherford fired alpha particles at **nitrogen**. Protons came out.', 'Chadwick fired them at **beryllium** in 1932. Neutrons came out.', 'The neutron has **no charge**, so it was the hardest to find.'], ('Why is a particle with no charge hard to detect?', 'It is not bent by charged plates, so it leaves no easy clue.'))
    d.at('Three particles')
    d.table('Atom or ion?', ['Protons, neutrons, electrons', 'Charge', 'Atom or ion?'], [('11, 12, 11', '0', 'Atom: sodium'), ('12, 12, 10', '2+', 'Ion: Mg²⁺'), ('17, 18, 18', '1−', 'Ion: Cl⁻'), ('8, 8, 10', '2−', 'Ion: O²⁻'), ('6, 6, 6', '0', 'Atom: carbon')], 'Charge = protons − electrons. The neutrons do not matter.')
    d.at('Who did it')
    d.table('Six experiments, six clues', ['Scientist', 'Experiment', 'Result'], [('Crookes', 'Cathode rays in a vacuum tube', 'They travel in straight lines'), ('Thomson', 'Bent the rays with charged plates', 'Electrons are negative; e/m'), ('Millikan', 'Oil drops between charged plates', 'The charge on the electron'), ('Rutherford', 'Alpha particles at gold foil', 'The nucleus'), ('Rutherford', 'Alpha particles at nitrogen', 'The proton'), ('Chadwick', 'Alpha particles at beryllium', 'The neutron')], 'Students make a timeline in their copies: 1879, 1897, 1909, 1909 to 1911, 1919, 1932.')

def y3(d, k):
    d.at('A barcode')
    spec = ''.join(R(20 + 290 * i / 29, 40, 10.6, 110, f'hsl({270 - 270 * i / 29:.0f},85%,55%)', 'none', 0, 0) for i in range(29)); lin = R(20, 40, 290, 110, '#14263f', INK, 3, 2) + ''.join(R(x, 40, 6, 110, c, 'none', 0, 0) for x, c in ((48, '#9a5cff'), (78, '#5d7bff'), (128, '#3fe0e8'), (262, '#ff5a4d')))
    d.compare('Two kinds of spectrum', [('Continuous', k.small('A rainbow with every colour', spec + T(165, 190, 'every colour', 24)), ['From white light through a prism.', 'The colours run into each other.']), ('Line', k.small('Four coloured lines on a dark background', lin + T(165, 190, 'hydrogen: a few lines', 24)), ['From an excited element.', 'Separate lines on a **dark** background.'])], ('Why are there gaps between the lines?', 'Electrons can have only certain energies, so only certain colours are given out.'), 'Use a hand-held spectroscope: look at a window, then at a gas lamp.')
    d.vote(8)
    d.table('Where are spectra used?', ['Place', 'What is happening'], [('The Sun and stars', 'Lines show which elements are there. Helium was first found in sunlight'), ('Fireworks', 'Metal salts give each colour'), ('Neon signs', 'Each gas glows with its own colour'), ('Water laboratories', 'Lines show tiny amounts of metals such as lead')], 'Helium is named after helios, the Greek word for the Sun.')
    d.at('The Balmer')
    lv = [(390, 'n = 1'), (270, 'n = 2'), (190, 'n = 3'), (135, 'n = 4'), (95, 'n = 5')]
    a = ''.join(L(110, y, 620, y, INK, 5) + T(60, y + 9, t, 25) for y, t in lv) + ''.join(ar(x, y1_, x, y2_ - 4, c, 6) for x, y1_, y2_, c in ((170, 270, 390, '#7b3ff2'), (210, 190, 390, '#7b3ff2'), (250, 135, 390, '#7b3ff2'), (350, 190, 270, '#d62839'), (390, 135, 270, '#1d9bd1'), (430, 95, 270, '#1d4e89'), (530, 135, 190, '#8a5a00'), (570, 95, 190, '#8a5a00')))
    d.picture('Three series of lines', k.svg('Energy levels with falls to level 1, level 2 and level 3', a + T(210, 435, 'Lyman', 27) + T(390, 320, 'Balmer', 27) + T(550, 235, 'Paschen', 27)), ['Falls to n = 1: **Lyman** series, ultraviolet.', 'Falls to n = 2: **Balmer** series, visible.', 'Falls to n = 3: **Paschen** series, infrared.', 'A bigger fall gives out more energy.'], ('Which series can we see?', 'Only the Balmer series. The others are outside visible light.'))
    d.worked('Energy of one photon', 'A blue-green line of hydrogen has a frequency of 6.17 × 10¹⁴ Hz. Find the energy of one photon. (h = 6.63 × 10⁻³⁴ J s)', ['Write the equation: E = hf', 'E = 6.63 × 10⁻³⁴ × 6.17 × 10¹⁴', 'Add the powers: −34 + 14 = −20', 'E = 40.9 × 10⁻²⁰ J'], '4.09 × 10⁻¹⁹ J', note='This is the energy gap between two levels: E₂ − E₁ = hf.')
    d.at('From orbits')
    d.table('Four scientists, one new model', ['Scientist', 'Idea', 'What it changed'], [('Bohr', 'Electrons are in fixed energy levels', 'Explained the lines of hydrogen'), ('De Broglie', 'Moving electrons act as waves', 'An electron is not just a tiny ball'), ('Heisenberg', 'We cannot know position and velocity exactly', 'No more fixed orbits'), ('Schrödinger', 'Mathematics gives the chance of finding an electron', 'Orbitals')], '')
    d.at('How many electrons')
    bx = lambda x, y, n, c: ''.join(R(x + i * 58, y, 58, 52, c, INK, 4, 2) + T(x + 29 + i * 58, y + 38, '↑↓', 30) for i in range(n))
    d.worked('How many electrons fit in level 3?', 'The third main level has s, p and d sublevels. What is the most electrons it can hold?', ['3s has 1 orbital: 1 × 2 = 2', '3p has 3 orbitals: 3 × 2 = 6', '3d has 5 orbitals: 5 × 2 = 10', 'Add them: 2 + 6 + 10'], '18 electrons', k.svg('Boxes for one s, three p and five d orbitals, all full', T(40, 100, '3s', 34) + bx(75, 62, 1, '#ffe3b8') + T(40, 230, '3p', 34) + bx(75, 192, 3, '#d4e6ff') + T(40, 360, '3d', 34) + bx(75, 322, 5, '#d6f2df') + T(190, 460, 'two in each box', 32), 380, 500))
    d.at('Which metal'); d.vote(12)

def y4(d, k):
    d.at('Building the table')
    d.table('Döbereiner’s triads', ['Triad', 'Outer two masses', 'Their average', 'Real middle value'], [('Li, Na, K', '7 and 39', '23', '23'), ('Ca, Sr, Ba', '40 and 137', '88.5', '88'), ('Cl, Br, I', '35.5 and 127', '81.25', '80')], 'Students work out each average first. Then ask: why was this not enough to build a whole table?')
    d.table('Mendeleev’s best prediction', ['Property', 'Predicted in 1871', 'Germanium, found in 1886'], [('Atomic weight', '72', '72.6'), ('Density (g cm⁻³)', '5.5', '5.3'), ('Oxide', 'XO₂, density 4.7', 'GeO₂, density 4.7'), ('Chloride boils', 'below 100 °C', '86 °C')], 'He left a gap under silicon and worked out the properties from the elements around it. This is what made people believe him.')
    d.at('Your turn'); d.turn([10, 11, 12], 'Your turn: average mass')
    d.at('Electrons in main')
    sh = lambda x, n, t, u: ''.join(orbit(x, 190, 42 + 32 * i, e, '#3f7be0', 9, '#7a8699', .4 * i) for i, e in enumerate(n)) + B(x, 190, 27, '#e8453c', t, z=26) + T(x, 350, u, 30)
    d.picture('Draw the main levels', k.svg('Magnesium with 2, 8, 2 and chlorine with 2, 8, 7 electrons', sh(165, [2, 8, 2], 'Mg', 'Mg: 2, 8, 2') + sh(495, [2, 8, 7], 'Cl', 'Cl: 2, 8, 7')), ['Fill from the **inside** out: 2, then 8, then 8.', 'Both have three levels in use, so both are in **Period 3**.', 'Mg has 2 outer electrons: **Group 2**. Cl has 7: **Group 17**.'], ('What does Mg have to do to look like a noble gas?', 'Lose its two outer electrons. It becomes Mg²⁺: 2, 8.'), 'Mini whiteboards: then draw C, Ne and K.')
    d.turn([13, 15, 17], 'Your turn: ions'); d.vote(9)
    d.at('Hund and')
    d.table('Write the configuration', ['Element', 'Full', 'Short'], [('Nitrogen, 7', '1s² 2s² 2p³', '[He] 2s² 2p³'), ('Sulfur, 16', '1s² 2s² 2p⁶ 3s² 3p⁴', '[Ne] 3s² 3p⁴'), ('Calcium, 20', '1s² 2s² 2p⁶ 3s² 3p⁶ 4s²', '[Ar] 4s²'), ('Iron, 26', '1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁶', '[Ar] 4s² 3d⁶')], 'Check every answer by adding the small numbers. They must equal the atomic number.')
    cell = lambda c, r, n, m, col: ''.join(R(20 + (c + i) * 34, 60 + (r + j) * 46, 34, 46, col, INK, 2, 0) for i in range(n) for j in range(m))
    a = cell(0, 0, 1, 1, '#ffb3c7') + cell(0, 1, 2, 6, '#ffb3c7') + cell(2, 3, 10, 4, '#ffe08a') + cell(12, 1, 6, 6, '#a9d8f2') + cell(17, 0, 1, 1, '#ffb3c7') + T(54, 260, 's', 44) + T(258, 305, 'd', 44) + T(530, 260, 'p', 44) + T(330, 425, 'helium is an s block element in Group 18', 24)
    d.picture('The blocks of the table', k.svg('The Periodic Table with the s block on the left, the d block in the middle and the p block on the right', a), ['The block is the sublevel being **filled**.', 'Groups 1 and 2: **s** block. Groups 3 to 12: **d** block. Groups 13 to 18: **p** block.', 'The highest main level gives the **period**.'], ('An element ends in 3s² 3p⁵. Where is it?', 'Period 3, p block. It is chlorine.'))
    d.vote(10)
    d.at('Watch out')
    d.table('Ions: take the 4s electrons first', ['Atom', 'Ion', 'Configuration of the ion'], [('Fe: [Ar] 4s² 3d⁶', 'Fe²⁺', '[Ar] 3d⁶'), ('Fe: [Ar] 4s² 3d⁶', 'Fe³⁺', '[Ar] 3d⁵'), ('Cu: [Ar] 4s¹ 3d¹⁰', 'Cu²⁺', '[Ar] 3d⁹'), ('Zn: [Ar] 4s² 3d¹⁰', 'Zn²⁺', '[Ar] 3d¹⁰')], 'The 4s electrons go in first and come out first. Fe³⁺ is very stable because 3d⁵ is half full.')

def y5(d, k):
    d.at('Write the formula')
    d.table('Build the formula', ['Ions', 'Formula', 'Name'], [('Mg²⁺ and Cl⁻', 'MgCl₂', 'Magnesium chloride'), ('Ca²⁺ and OH⁻', 'Ca(OH)₂', 'Calcium hydroxide'), ('NH₄⁺ and SO₄²⁻', '(NH₄)₂SO₄', 'Ammonium sulfate'), ('Al³⁺ and NO₃⁻', 'Al(NO₃)₃', 'Aluminium nitrate'), ('Fe³⁺ and O²⁻', 'Fe₂O₃', 'Iron(III) oxide')], 'Use brackets when you need more than one group of atoms.')
    d.at('Dot-and')
    pair = lambda x, n, l, c: B(x - 62, 100, 52, c, l, z=46) + B(x + 62, 100, 52, c, l, z=46) + ''.join(O(x - 9, 100 + (i - (n - 1) / 2) * 30, 7, INK) + cross(x + 9, 100 + (i - (n - 1) / 2) * 30, .55) for i in range(n))
    d.compare('One, two or three shared pairs', [('Single: Cl₂', k.small('Two chlorine atoms sharing one pair', pair(165, 1, 'Cl', COL['Cl']) + T(165, 195, 'Cl–Cl', 30)), ['**One** shared pair, two electrons.']), ('Double: O₂', k.small('Two oxygen atoms sharing two pairs', pair(165, 2, 'O', COL['O']) + T(165, 195, 'O=O', 30)), ['**Two** shared pairs, four electrons.']), ('Triple: N₂', k.small('Two nitrogen atoms sharing three pairs', pair(165, 3, 'N', COL['N']) + T(165, 195, 'N≡N', 30)), ['**Three** shared pairs, six electrons. Very strong.'])], ('Why does nitrogen in the air react so little?', 'It takes a lot of energy to break the triple bond.'))
    d.vote(11)
    d.table('What is in your kitchen?', ['Substance', 'Formula', 'Bonding'], [('Table salt', 'NaCl', 'Ionic'), ('Sugar', 'C₁₂H₂₂O₁₁', 'Covalent'), ('Baking soda', 'NaHCO₃', 'Ionic, with covalent bonds inside HCO₃⁻'), ('Acid in vinegar', 'CH₃COOH', 'Covalent'), ('Bleach', 'NaClO', 'Ionic, with a covalent bond inside ClO⁻')], 'A group ion is held together by covalent bonds. The whole ion then bonds to others by ionic bonding.')
    tb = lambda x, c, t, u: tube(x, 330, 240, c, .62, 84) + T(x, 375, t, 32) + T(x, 410, u, 23, w=600)
    d.picture('Transition elements: the colourful ones', k.svg('Four tubes: pale green iron(II), yellow-brown iron(III), blue copper(II) and colourless zinc', tb(95, '#bfe8c4', 'Fe²⁺', 'pale green') + tb(250, '#d9a441', 'Fe³⁺', 'yellow-brown') + tb(405, '#4aa3e0', 'Cu²⁺', 'blue') + tb(560, '#eef6fb', 'Zn²⁺', 'colourless')), ['They can have **more than one** charge: Fe²⁺ and Fe³⁺.', 'Their compounds are usually **coloured**.', 'Many are good **catalysts**, such as iron and platinum.', 'Zinc is **not** one of them. It forms only Zn²⁺, which is colourless.'], ('What is the formula of iron(II) chloride and of iron(III) chloride?', 'FeCl₂ and FeCl₃. The Roman number is the charge.'))
    d.at('What shape')
    d.worked('Predict the shape of PCl₃', 'Phosphorus is in Group 15. What is the shape of PCl₃, and what is its bond angle?', ['Phosphorus has 5 outer electrons.', 'Three are shared with chlorine: 3 bonding pairs.', 'Two are left over: 1 lone pair.', 'Same as NH₃. The lone pair squeezes the angle.'], 'Pyramidal, less than 109.5°', note='NH₃ is 107°. PCl₃ is about 100°. Students only need to say that it is less than 109.5°.')
    d.at('Tests for anions')
    d.table('More tests for anions', ['Ion', 'Add', 'Result'], [('Carbonate, CO₃²⁻', 'Magnesium sulfate solution', 'White solid at once'), ('Hydrogencarbonate, HCO₃⁻', 'Magnesium sulfate, then heat', 'White solid only when heated'), ('Both of these', 'Dilute hydrochloric acid', 'Gas that turns limewater milky'), ('Phosphate, PO₄³⁻', 'Ammonium molybdate, then warm', 'Yellow solid'), ('Nitrate, NO₃⁻', 'Iron(II) sulfate, conc. sulfuric acid', 'Brown ring')], 'The phosphate test needs gentle warming only.', widths=[3, 3.6, 3.4])
    d.vote(10)

def y6(d, k):
    d.at('Polar bonds can')
    def cc(x, top, c): return ''.join(bd(x, 110, a, b, 1, INK, 7) + B(a, b, 24, col, l, z=24) for a, b, col, l in ((x, 42, c, top), (x - 62, 142, COL['Cl'], 'Cl'), (x + 62, 142, COL['Cl'], 'Cl'), (x + 6, 178, COL['Cl'], 'Cl'))) + B(x, 110, 28, '#9aa5b5', 'C', z=26)
    d.compare('CCl₄ or CHCl₃: which one is polar?', [('CCl₄', k.small('Carbon with four chlorine atoms', cc(165, 'Cl', COL['Cl'])), ['Four equal dipoles pull in four directions.', 'They **cancel**. The molecule is non-polar.']), ('CHCl₃', k.small('Carbon with one hydrogen and three chlorine atoms', cc(165, 'H', '#fff')), ['One bond is different.', 'The dipoles **do not cancel**. The molecule is polar.'])], ('Is CH₄ polar or non-polar?', 'Non-polar. It is symmetrical, and C–H bonds are hardly polar at all.'), 'Tug of war with four equal students, then swap one for somebody weaker.')
    d.at('Three forces')
    d.sort('What is the strongest force between them?', ['Dispersion only', 'Dipole-dipole', 'Hydrogen bonds'], [('Methane, CH₄', 0), ('Chlorine, Cl₂', 0), ('Carbon dioxide, CO₂', 0), ('Hydrogen chloride, HCl', 1), ('Propanone', 1), ('Water, H₂O', 2), ('Ammonia, NH₃', 2), ('Ethanol, C₂H₅OH', 2)], 'Every molecule also has London dispersion forces.')
    d.table('What breaks?', ['Change', 'What is broken'], [('Water boils', 'Hydrogen bonds between molecules'), ('Liquid chlorine boils', 'London dispersion forces'), ('Salt melts', 'Ionic bonds between Na⁺ and Cl⁻'), ('Electricity splits water', 'Covalent bonds inside the molecules')], 'Only the last change makes a new substance.')
    d.at('Water breaks')
    X = [18, 34, 70, 106]; Yv = [-188, -34, 59, 184]; px = [100 + x / 115 * 470 for x in X]; py = [330 - (v + 200) / 400 * 270 for v in Yv]
    a = ar(100, 370, 100, 40, INK, 4) + ar(100, 370, 600, 370, INK, 4) + P('M' + 'L'.join(f'{x} {y}' for x, y in zip(px, py)), 'none', '#1d4e89', 5) + ''.join(O(x, y, 10, '#d62839') + T(x + 14, y + 32, t, 25, a='start') for x, y, t in zip(px, py, ('F₂ −188 °C', 'Cl₂ −34 °C', 'Br₂ 59 °C', ''))) + T(px[3] - 18, py[3] + 4, 'I₂ 184 °C', 25, a='end') + T(340, 415, 'number of electrons', 26) + T(70, 205, 'boiling point', 26, rot=-90)
    d.picture('Boiling points down the halogens', k.svg('A graph of boiling point rising from fluorine to iodine as the number of electrons rises', a), ['The molecules are non-polar, so only **dispersion forces** act.', 'More electrons make bigger temporary dipoles.', 'So the forces get stronger and the boiling point **rises**.'], ('Use the graph: why is iodine a solid at room temperature?', 'Its forces are strong enough to hold the molecules in place.'))
    d.at('Forces explain')
    d.worked('Which one boils higher?', 'Propane has Mᵣ 44 and ethanol has Mᵣ 46. One boils at −42 °C and one at 78 °C. Which is which?', ['The sizes are almost the same, so dispersion forces are similar.', 'Propane is non-polar: dispersion forces only.', 'Ethanol has an O–H group: it also has hydrogen bonds.', 'Stronger forces need more energy to overcome.'], 'Propane −42 °C, ethanol 78 °C', note='Always compare size first, then the type of force.')
    d.vote(9)
    d.at('Why ice floats')
    d.table('Hydrogen bonds at work', ['Where', 'What they do'], [('Ice on a lake', 'Hold the molecules apart, so ice floats and fish survive below'), ('DNA', 'Hold the two strands together, but let them unzip'), ('Cotton towel', 'The –OH groups in cotton grab water'), ('Plants', 'Help to pull a thread of water up the stem')], 'Each bond is weak. Thousands of them together are strong.')
    d.at('How water pulls'); d.vote(8)

def y7(d, k):
    d.at('Which group is it')
    d.table('Across and down: the whole picture', ['Property', 'Across a period', 'Down a group'], [('Atomic radius', 'Decreases', 'Increases'), ('Electronegativity', 'Increases', 'Decreases'), ('First ionisation energy (HL)', 'Increases, with some dips', 'Decreases'), ('Metal to non-metal', 'Metals, then non-metals', 'More like metals')], 'Ask for a reason for each box: nuclear charge, distance or screening.')
    d.at('Alkali metals')
    d.table('Drop them in water', ['Metal', 'What you see', 'Why'], [('Lithium', 'Floats and fizzes gently', 'Outer electron is close to the nucleus'), ('Sodium', 'Melts into a ball and darts about', 'Outer electron is further out'), ('Potassium', 'Catches fire with a lilac flame', 'Further out again, so it is lost easily')], 'Teacher demonstration only, with a tiny piece, a screen and goggles. A video is a good alternative.')
    a = lambda x, n, t: ''.join(orbit(x, 105, 30 + 26 * i, e, '#3f7be0', 8, '#7a8699', .5 * i) for i, e in enumerate(n)) + B(x, 105, 20, '#a06be0', t, z=20)
    d.compare('Group 1 or Group 2?', [('Sodium, Group 1', k.small('Sodium with one outer electron', a(165, [2, 8, 1], 'Na')), ['Loses **one** electron: Na⁺.', 'Chloride is NaCl. Fizzes fast in cold water.']), ('Magnesium, Group 2', k.small('Magnesium with two outer electrons', a(165, [2, 8, 2], 'Mg')), ['Loses **two** electrons: Mg²⁺.', 'Chloride is MgCl₂. Hardly reacts with cold water.'])], ('Why is magnesium less reactive than sodium?', 'It must lose two electrons, and its nucleus pulls them harder.'))
    d.table('Finish the equation', ['Reactants', 'Balanced equation'], [('Potassium and water', '2K + 2H₂O → 2KOH + H₂'), ('Lithium and oxygen', '4Li + O₂ → 2Li₂O'), ('Sodium and chlorine', '2Na + Cl₂ → 2NaCl'), ('Calcium and water', 'Ca + 2H₂O → Ca(OH)₂ + H₂')], 'Group 1 hydroxides have one OH. Group 2 hydroxides have two.')
    d.vote(9)
    d.at('Halogens: Group')
    sw = lambda x, c, t, u: O(x, 150, 62, c, INK, 5) + T(x, 262, t, 30) + lines(x, 300, u, 23, w=600)
    d.picture('Know them by colour', k.svg('Fluorine pale yellow gas, chlorine green gas, bromine red-brown liquid, iodine grey-black solid', sw(90, '#f4f0b8', 'F₂', ['pale yellow', 'gas']) + sw(250, '#b9dd7e', 'Cl₂', ['green', 'gas']) + sw(410, '#9a3b1e', 'Br₂', ['red-brown', 'liquid']) + sw(570, '#3a3a48', 'I₂', ['grey-black', 'solid'])), ['They get **darker** going down the group.', 'They change from gas to liquid to solid.', 'They get **less** reactive going down.', 'Warm iodine gives a **purple** vapour.'], ('Predict astatine, the next one down.', 'A dark solid, less reactive than iodine.'))
    d.vote(8)
    d.at('Noble gases')
    d.table('Jobs for the elements', ['Element', 'Job', 'Because'], [('Helium', 'Party balloons', 'Light, and it does not burn'), ('Argon', 'Fills old light bulbs', 'Does not react with the hot wire'), ('Chlorine', 'Kills germs in water', 'A strong oxidising agent'), ('Lithium', 'Phone batteries', 'Very light and loses electrons easily'), ('Magnesium', 'Flares', 'Burns with a bright white light')], '')

def y8(d, k):
    d.at('The chemist')
    bal = lambda a, b, c: L(165, 60, 165, 185, INK, 7) + L(60, 75, 270, 75, INK, 7) + P('M30 130H100L82 150H48Z', '#c9d2dc', INK, 4) + P('M230 130H300L282 150H248Z', '#c9d2dc', INK, 4) + L(65, 75, 35, 130, INK, 3) + L(65, 75, 95, 130, INK, 3) + L(265, 75, 235, 130, INK, 3) + L(265, 75, 295, 130, INK, 3) + R(115, 185, 100, 14, INK) + O(65, 112, 19, a) + O(265, 112, 19, b)
    d.compare('Same mass is not the same number', [('12 g of carbon', k.small('Balance with carbon on both sides', bal('#4a4f5c', '#4a4f5c', 0)), ['12 ÷ 12 = **1 mol** of atoms', '6.02 × 10²³ atoms']), ('12 g of magnesium', k.small('Balance with carbon and magnesium', bal('#6fc7b8', '#6fc7b8', 0)), ['12 ÷ 24 = **0.5 mol** of atoms', '3.01 × 10²³ atoms'])], ('Which has more atoms: 10 g of gold or 10 g of iron?', 'Iron. Its atoms are lighter, so you need more of them to make 10 g.'), 'Use 100 g of rice and 100 g of dried beans to show it.')
    d.at('Match the')
    d.table('What does one mole look like?', ['Substance', 'Molar mass', 'About as much as'], [('Water', '18 g', 'Just over a tablespoon'), ('Copper', '63.5 g', 'A large egg, by weight'), ('Table salt', '58.5 g', 'Three heaped tablespoons'), ('Carbon dioxide', '44 g', 'A small beach ball full of gas'), ('Sugar', '342 g', 'A large mug full')], 'Weigh out one mole of three substances and leave them on the bench. They all have 6.02 × 10²³ entities.')
    d.at('The mole triangle')
    d.picture('The mole map', k.mini(1, 'A map: grams to moles to particles'), ['**Moles** are in the middle of every sum.', 'Grams to moles: **divide** by M. Moles to grams: **multiply** by M.', 'Moles to particles: **multiply** by 6.02 × 10²³. To go back, divide.'], ('Can you go from grams to molecules in one step?', 'No. Always stop at moles on the way.'), flip=True)
    d.sort('Multiply or divide?', ['Multiply', 'Divide'], [('Moles to grams: M', 0), ('Moles to molecules: 6.02 × 10²³', 0), ('kg to g: 1000', 0), ('mol of H₂O to mol of H: 2', 0), ('Grams to moles: M', 1), ('Atoms to moles: 6.02 × 10²³', 1), ('mg to g: 1000', 1), ('cm³ to L: 1000', 1)], 'The number after the colon is what you multiply or divide by.')
    d.at('Grams to mol')
    d.worked('Atoms in a spoon of sugar', 'A spoon holds 3.42 g of sucrose, C₁₂H₂₂O₁₁ (M = 342). How many carbon atoms is that?', ['Moles = 3.42 ÷ 342 = 0.01 mol', 'Molecules = 0.01 × 6.02 × 10²³ = 6.02 × 10²¹', 'Each molecule has 12 carbon atoms.', 'Carbon atoms = 12 × 6.02 × 10²¹'], '7.22 × 10²² carbon atoms')
    d.worked('From atoms back to grams', 'What is the mass of 3.01 × 10²³ atoms of sodium? (Na = 23)', ['Particles to moles: divide.', '3.01 × 10²³ ÷ 6.02 × 10²³ = 0.5 mol', 'Moles to grams: multiply.', '0.5 × 23'], '11.5 g')
    d.at('Your turn: round'); d.turn([30, 33, 38], 'Your turn: round three')
    d.at('Watch out for')
    d.table('Count the entities', ['You have', 'Count the', 'Answer in moles'], [('1 mol of O₂', 'oxygen atoms', '2 mol'), ('1 mol of H₂O', 'atoms of all kinds', '3 mol'), ('1 mol of NaCl', 'ions', '2 mol'), ('1 mol of CaCl₂', 'chloride ions', '2 mol'), ('2 mol of CH₄', 'hydrogen atoms', '8 mol')], 'Multiply each by 6.02 × 10²³ to get the number.')

def y9(d, k):
    d.at('What the kinetic')
    g = '#8a97a8'; a = R(50, 150, 560, 110, '#f7fbff', INK, 6, 20) + R(20, 165, 55, 80, '#dfeaf5', INK, 5, 10) + R(585, 165, 55, 80, '#dfeaf5', INK, 5, 10) + R(395, 155, 22, 100, '#fff', g, 4, 4) + ar(95, 205, 375, 205, '#3f7be0', 8) + ar(565, 205, 440, 205, '#4bbf5a', 8) + T(90, 320, 'NH₃, M = 17', 27) + T(560, 320, 'HCl, M = 36.5', 27) + T(406, 120, 'white ring, NH₄Cl', 27)
    d.picture('Two gases race along a tube', k.svg('Ammonia and hydrogen chloride meet in a tube and make a white ring nearer the hydrogen chloride end', a), ['The gases **diffuse** through the air from each end.', 'Where they meet, a white ring of ammonium chloride forms.', 'The ring is nearer the HCl end, so **NH₃ moved faster**.'], ('Why is ammonia faster?', 'Its molecules are lighter, so they move faster at the same temperature.'), 'Teacher demonstration in a fume cupboard.')
    d.at('From solid')
    d.table('Changes of state', ['Change', 'From and to', 'Energy'], [('Melting', 'Solid to liquid', 'Taken in'), ('Boiling', 'Liquid to gas', 'Taken in'), ('Condensing', 'Gas to liquid', 'Given out'), ('Freezing', 'Liquid to solid', 'Given out'), ('Subliming', 'Solid straight to gas', 'Taken in')], 'Ask why sweating cools you down: water takes in energy from your skin as it evaporates.')
    d.vote(8)
    d.at('Charles')
    c1 = graph(60, 170, 240, 130, [(fn(lambda x: min(1, .12 / (x + .1)))[1:], '#d62839')], 'volume', 'pressure'); c2 = graph(60, 170, 240, 130, [([(0, 0), (1, .9)], '#1d4e89')], 'temperature (K)', 'volume')
    d.compare('Read the gas law graphs', [('Boyle: a curve', k.small('Pressure falls in a curve as volume rises', c1), ['Double the pressure and the volume **halves**.', 'Plot p against 1/V and you get a straight line.']), ('Charles: a straight line', k.small('Volume rises in a straight line with kelvin temperature', c2), ['Double the kelvin temperature and the volume **doubles**.', 'The line points back to **0 K**, which is −273 °C.'])], ('Does going from 10 °C to 20 °C double the volume of a gas?', 'No. 283 K to 293 K is only a small rise. Use kelvin.'))
    d.at('The combined')
    d.table('Gas laws in real life', ['Where', 'What happens', 'Why'], [('Bicycle pump', 'You push and the pressure rises', 'Smaller volume: Boyle'), ('Crisps on a plane', 'The bag swells up', 'Lower pressure outside: Boyle'), ('Hot air balloon', 'Air expands and some leaves', 'Higher temperature: Charles'), ('Spray can in a fire', 'It can burst', 'Hot gas cannot expand, so pressure rises')], '')
    d.at('Your turn'); d.turn([43, 47, 50], 'Your turn: round two')
    d.at('One mole of any')
    d.worked('Equal volumes, equal numbers', '2H₂ + O₂ → 2H₂O. What volume of oxygen reacts with 100 cm³ of hydrogen, at the same temperature and pressure?', ['Avogadro: equal volumes hold equal numbers of molecules.', 'So the mole ratio is also the volume ratio.', 'H₂ : O₂ = 2 : 1', '100 ÷ 2'], '50 cm³ of oxygen', note='This only works for gases at the same temperature and pressure.')
    d.at('Ideal gas or')
    d.picture('pV = nRT: mind your units', k.mini(2, 'The ideal gas equation with its units'), ['**p** in pascals. Multiply kPa by 1000.', '**V** in m³. Divide cm³ by 10⁶, or litres by 1000.', '**n** in moles and **T** in kelvin.', '**R** is 8.31 J mol⁻¹ K⁻¹.'], ('Change 250 cm³ and 27 °C to the correct units.', '2.5 × 10⁻⁴ m³ and 300 K.'), flip=True)
    d.at('Use pV'); d.turn([55, 58, 63], 'Your turn: round three')

def y10(d, k):
    d.at('Chromatography')
    a = R(0, 395, 660, 55, '#d9cdb2', 'none', 0, 0) + L(150, 60, 150, 110, INK, 20) + O(150, 290, 72, '#8fd3ff', INK, 5) + R(132, 110, 36, 118, '#eef6fb', INK, 5, 4) + bunsen(150, 445, .62) + R(146, 50, 9, 150, '#fff', INK, 3, 4) + P('M168 140L230 165L520 275', 'none', '#9fc4dc', 20) + P('M215 128L470 226L455 268L200 170Z', '#d4ecfa', INK, 5) + P('M168 140L520 275', 'none', '#5a8fb0', 5) + R(500, 330, 90, 66, '#8fd3ff', INK, 5, 4) + P('M520 275L545 326', 'none', '#5a8fb0', 5) + ar(440, 335, 440, 268, '#1d4e89', 6) + ar(245, 118, 245, 60, '#1d4e89', 6)
    d.label('Label the distillation', k.svg('Distillation: flask, thermometer, condenser with cold water and a beaker', a), [(150, 300, 'Flask of salt water'), (150, 76, 'Thermometer'), (335, 198, 'Condenser'), (440, 320, 'Cold water in, at the bottom'), (245, 82, 'Warm water out, at the top'), (545, 365, 'Pure water: the distillate')], 'Cold water goes in at the bottom so that the condenser stays full.')
    d.flow('Grow copper(II) sulfate crystals', [('Dissolve', 'Stir the solid into hot water until no more dissolves.'), ('Filter hot', 'Remove any dirt while the solution is still hot.'), ('Cool slowly', 'Leave it for a day. Slow cooling gives large crystals.'), ('Collect', 'Filter off the crystals, rinse with a little cold water and dry.')], 'Compare with fast evaporation, which gives a powder.')
    d.sort('The same all through, or not?', ['Homogeneous', 'Heterogeneous'], [('Salt water', 0), ('Clean air', 0), ('Brass', 0), ('White vinegar', 0), ('Sand in water', 1), ('Oil and water', 1), ('Granite', 1), ('Vegetable soup', 1)], 'Brass is an alloy of copper and zinc. Solids can be homogeneous mixtures too.')
    d.vote(8)
    d.at('Find the empirical')
    d.worked('From percentages to the molecule', 'A sugar is 40% carbon, 6.7% hydrogen and 53.3% oxygen. Its Mᵣ is 180. Find its molecular formula.', ['Divide by Aᵣ:  C 40 ÷ 12 = 3.33   H 6.7 ÷ 1 = 6.7   O 53.3 ÷ 16 = 3.33', 'Divide by the smallest:  C 1   H 2   O 1', 'Empirical formula CH₂O, mass 30', '180 ÷ 30 = 6, so multiply by 6'], 'C₆H₁₂O₆', note='This is glucose.')
    d.at('Percentage by mass'); d.turn([66, 68, 69], 'Your turn: percentages')
    d.at('Mass from an'); d.turn([77, 81, 83], 'Your turn: masses')
    d.turn([88, 89, 90], 'Your turn: gas volumes')
    d.at('Gravimetric')
    d.worked('Sulfate by weighing', '25.0 cm³ of a sulfate solution gives 0.466 g of dry barium sulfate (M = 233). Find the molarity of the sulfate.', ['Moles of BaSO₄ = 0.466 ÷ 233 = 0.002 mol', 'Ba²⁺ + SO₄²⁻ → BaSO₄, so the ratio is 1 : 1', 'Moles of sulfate in 25.0 cm³ = 0.002 mol', 'In one litre: 0.002 × 1000 ÷ 25.0'], '0.08 mol L⁻¹')
    d.vote(9)

def y11(d, k):
    d.at('Acid or base')
    d.table('Acids and bases at home', ['Where', 'Acid or base?', 'Name'], [('Vinegar', 'Acid', 'Ethanoic acid'), ('Lemons', 'Acid', 'Citric acid'), ('Car battery', 'Acid', 'Sulfuric acid'), ('Oven cleaner', 'Base', 'Sodium hydroxide'), ('Indigestion remedy', 'Base', 'Magnesium hydroxide'), ('Window cleaner', 'Base', 'Ammonia')], 'Check the hazard symbols on real bottles. Never mix cleaning products.')
    d.at('Two ways')
    d.table('Where Arrhenius falls short', ['Problem', 'Brønsted-Lowry answer'], [('It works only in water', 'Any place where a proton can move: gases and other solvents too'), ('NH₃ has no OH⁻ but is a base', 'NH₃ accepts a proton to become NH₄⁺'), ('H⁺ does not exist alone in water', 'The proton joins water to make H₃O⁺')], 'Ask for a definition from each theory before you start.')
    bt = lambda x, c, t: R(x - 62, 190, 124, 190, '#fff', INK, 5, 16) + R(x - 62, 290, 124, 90, c, INK, 5, 14) + R(x - 26, 140, 52, 52, '#fff', INK, 5, 6) + T(x, 345, t, 30)
    d.picture('White smoke with no water', k.svg('Two open bottles of ammonia and hydrochloric acid with a white cloud between them', bt(140, '#d4e6ff', 'NH₃') + bt(520, '#ffe3b8', 'HCl') + cloud(325, 150, 1.5) + T(330, 128, 'NH₄Cl', 28) + P('M160 130Q190 90 225 92', 'none', '#7a8699', 5) + P('M500 130Q470 90 440 92', 'none', '#7a8699', 5)), ['NH₃ + HCl → NH₄Cl', 'HCl **gives** a proton, so it is the acid.', 'NH₃ **accepts** it, so it is the base.', 'Arrhenius cannot explain this. There is no water.'], ('What is the white cloud made of?', 'Tiny solid crystals of ammonium chloride.'), 'Teacher demonstration in a fume cupboard.')
    d.vote(8)
    d.at('Conjugate pairs')
    d.worked('Find the conjugate pairs', 'CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺. Name the two conjugate pairs.', ['Look for what lost H⁺: CH₃COOH → CH₃COO⁻', 'So CH₃COOH is the acid and CH₃COO⁻ is its conjugate base.', 'Look for what gained H⁺: H₂O → H₃O⁺', 'So H₂O is the base and H₃O⁺ is its conjugate acid.'], 'CH₃COOH / CH₃COO⁻ and H₃O⁺ / H₂O', note='Then try NH₃ + H₂O ⇌ NH₄⁺ + OH⁻.')
    d.table('Acid one minute, base the next', ['Species', 'Gives a proton', 'Takes a proton'], [('H₂O', 'becomes OH⁻', 'becomes H₃O⁺'), ('HCO₃⁻', 'becomes CO₃²⁻', 'becomes H₂CO₃'), ('HSO₄⁻', 'becomes SO₄²⁻', 'becomes H₂SO₄')], 'A substance that can do both is amphoteric.')
    d.at('What acids do')
    d.table('Finish the equation', ['Reactants', 'Products', 'Type'], [('Mg + H₂SO₄', 'MgSO₄ + H₂', 'Acid and metal'), ('CuO + 2HCl', 'CuCl₂ + H₂O', 'Acid and base'), ('NaOH + HNO₃', 'NaNO₃ + H₂O', 'Acid and alkali'), ('CaCO₃ + 2HCl', 'CaCl₂ + H₂O + CO₂', 'Acid and carbonate'), ('NH₃ + HNO₃', 'NH₄NO₃', 'Acid and ammonia')], 'The last one makes a fertiliser.')
    d.sort('Which gas, if any?', ['Hydrogen', 'Carbon dioxide', 'No gas'], [('Zn + HCl', 0), ('Mg + H₂SO₄', 0), ('Fe + HCl', 0), ('CaCO₃ + HCl', 1), ('Baking soda + vinegar', 1), ('K₂CO₃ + HNO₃', 1), ('NaOH + HCl', 2), ('CuO + H₂SO₄', 2)], 'Hydrogen pops with a lighted splint. Carbon dioxide turns limewater milky.')
    d.at('Neutralisation'); d.vote(10)

def y12(d, k):
    d.at('Ways to say')
    d.worked('How much alcohol is in the bottle?', 'A 330 cm³ bottle of beer is labelled 5% v/v. What volume of ethanol does it contain?', ['5% v/v means 5 cm³ of ethanol in every 100 cm³.', 'Volume of ethanol = 330 × 5 ÷ 100'], '16.5 cm³ of ethanol', note='Use % v/v for a liquid in a liquid. Link to health: one standard drink in Ireland has 10 g of pure alcohol.')
    d.worked('Fluoride in tap water', 'Tap water has 0.7 ppm of fluoride. What mass of fluoride is in 2 litres?', ['1 ppm is 1 mg in a litre.', '0.7 ppm = 0.7 mg L⁻¹', 'Mass = 0.7 × 2'], '1.4 mg', note='Most public water supplies in Ireland have fluoride added, at 0.6 to 0.8 ppm.')
    d.at('Your turn'); d.turn([93, 97, 101], 'Your turn: round two')
    d.at('How full'); d.vote(9)
    d.at('Label the titration')
    a = R(210, 20, 150, 400, '#f5faff', INK, 6, 6) + P('M213 210Q285 250 357 210V417H213Z', '#8fd3ff', 'none', 0) + P('M213 210Q285 250 357 210', 'none', INK, 5) + ''.join(L(210, 50 + 20 * i, 250 if i % 5 == 0 else 232, 50 + 20 * i, INK, 3) for i in range(18)) + L(365, 230, 560, 230, '#d62839', 5, '12 9') + T(585, 190, 'eye', 28) + O(595, 230, 30, '#fff', INK, 5, 18) + O(588, 230, 10, INK)
    d.picture('Read the meniscus', k.svg('The curved surface of a liquid in a burette with an eye level with the bottom of the curve', a), ['Get your eye **level** with the surface.', 'Read the **bottom** of the curve for clear liquids.', 'Hold a white card behind it.', 'Write burette readings to two places, such as 18.35 cm³.'], ('Your eye is above the surface. What goes wrong?', 'The reading is not correct, because you see the curve against the wrong line.'))
    d.at('Titration step')
    d.table('What happens to the titre?', ['Slip', 'Effect', 'Why'], [('Burette wet with water', 'Titre too big', 'The acid in it is diluted'), ('Air bubble below the tap', 'Titre too big', 'Some of the volume only fills the gap'), ('Pipette wet with water', 'Titre too small', 'Fewer moles go into the flask'), ('Conical flask wet with water', 'No change', 'The moles in the flask are the same')], 'The acid is in the burette here. Ask students to explain each one in their own words.')
    d.at('Pick the')
    d.table('Three indicators to know', ['Indicator', 'In acid', 'In base', 'Use it for'], [('Methyl orange', 'Red', 'Yellow', 'Strong acid and weak base'), ('Phenolphthalein', 'Colourless', 'Pink', 'Weak acid and strong base'), ('Litmus', 'Red', 'Blue', 'Testing, not titrating')], 'For a strong acid with a strong base, either of the first two will do.')
    d.at('The key formula')
    d.worked('A full titration sum', '25.0 cm³ of NaOH needs 18.5 cm³ of 0.10 M H₂SO₄. Find the molarity of the NaOH.', ['H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O, so acid 1, base 2', '(18.5 × 0.10) ÷ 1 = (25.0 × M) ÷ 2', '1.85 = 12.5 × M'], '0.148 mol L⁻¹')
    d.at('Your turn: round'); d.turn([105, 106, 108], 'Your turn: round three')

def y13(d, k):
    d.at('The vinegar question: part 2')
    d.table('Give them what they asked for', ['You have 0.8 M vinegar. They ask for', 'Do this', 'Answer'], [('grams per litre', '0.8 × 60', '48 g L⁻¹'), ('% w/v', '48 ÷ 10', '4.8%'), ('moles in 500 cm³', '0.8 × 0.5', '0.4 mol'), ('grams in 500 cm³', '0.4 × 60', '24 g')], 'Ethanoic acid has M = 60 g mol⁻¹. Underline the unit in the question before you start.', widths=[4, 3, 3])
    d.at('Your turn')
    d.turn([115, 116, 121], 'Your turn: find the molarity')
    d.worked('Drain cleaner', '10.0 cm³ of drain cleaner is diluted to 500 cm³. 25.0 cm³ of this needs 20.0 cm³ of 0.1 M HCl. Find the % w/v of NaOH. (M = 40)', ['Diluted NaOH = 20.0 × 0.1 ÷ 25.0 = 0.08 M', 'Dilution factor = 500 ÷ 10.0 = 50', 'Original = 0.08 × 50 = 4.0 M', '4.0 × 40 = 160 g L⁻¹, then ÷ 10'], '16% w/v', note='Very corrosive. This is why it is diluted before the titration.')
    d.worked('Do it with moles instead', '25.0 cm³ of 0.10 M NaOH needs 20.0 cm³ of H₂SO₄. Find the molarity of the acid.', ['Moles of NaOH = 25.0 × 0.10 ÷ 1000 = 0.0025 mol', 'H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O', 'Moles of H₂SO₄ = 0.0025 ÷ 2 = 0.00125 mol', 'Molarity = 0.00125 × 1000 ÷ 20.0'], '0.0625 mol L⁻¹', note='The formula gives the same answer. Students may use whichever they prefer.')
    d.at('Your turn: round'); d.turn([118, 125, 128], 'Your turn: round three')
    d.at('Find x')
    d.worked('Which acid is it?', '1.50 g of an acid, HX, is made up to 250 cm³. 25.0 cm³ of this needs 25.0 cm³ of 0.10 M NaOH. Find its molar mass.', ['HX + NaOH → NaX + H₂O, so the ratio is 1 : 1', 'Molarity of HX = 0.10 M', 'Moles in 250 cm³ = 0.10 × 0.250 = 0.025 mol', 'M = mass ÷ moles = 1.50 ÷ 0.025'], '60 g mol⁻¹, which fits ethanoic acid')
    d.at('Accurate or')
    d.table('Is your answer sensible?', ['Answer', 'Sensible?', 'Why'], [('Vinegar is 48% w/v', 'No', 'Shop vinegar is about 5%. Check the ÷ 10'), ('x = 9.9', 'Yes', 'Very close to 10'), ('x = 0.1', 'No', 'You may have divided the wrong way round'), ('Titres 20.10 and 20.15', 'Yes', 'They agree to within 0.1 cm³')], 'Teach students to spend ten seconds on this at the end of every question.')
    d.table('Say it for full marks', ['Question', 'Full answer'], [('Why dilute the vinegar?', 'It is too concentrated. The titre would be too large'), ('Why use a white tile?', 'To see the colour change clearly'), ('Why swirl the flask?', 'To mix the acid and base completely'), ('Why wash down the sides?', 'So that every drop takes part. Water adds no moles'), ('Why phenolphthalein?', 'A weak acid with a strong base needs it')], 'Students cover the right side and test each other.')

def y14(d, k):
    d.at('OIL RIG')
    d.table('Redox is all around you', ['Where', 'Oxidised', 'Reduced'], [('Gas cooker', 'Methane', 'Oxygen'), ('Your cells', 'Glucose', 'Oxygen'), ('A rusting gate', 'Iron', 'Oxygen'), ('Zinc in copper sulfate', 'Zinc', 'Copper ions'), ('Bleached hair', 'The hair pigment', 'Hydrogen peroxide')], 'The two always happen together. Ask: where did the electrons go?')
    d.worked('Two halves make a whole', 'Magnesium is put in copper(II) sulfate solution. Write the two half equations and the full ionic equation.', ['Magnesium loses electrons: Mg → Mg²⁺ + 2e⁻', 'That is oxidation.', 'Copper ions gain them: Cu²⁺ + 2e⁻ → Cu', 'That is reduction. Add the two and cancel the electrons.'], 'Mg + Cu²⁺ → Mg²⁺ + Cu')
    d.vote(11)
    d.at('Agents do')
    d.table('Who is the agent?', ['Reaction', 'Oxidising agent', 'Reducing agent'], [('Zn + Cu²⁺ → Zn²⁺ + Cu', 'Cu²⁺', 'Zn'), ('Cl₂ + 2Br⁻ → 2Cl⁻ + Br₂', 'Cl₂', 'Br⁻'), ('Fe₂O₃ + 3CO → 2Fe + 3CO₂', 'Fe₂O₃', 'CO'), ('2Na + Cl₂ → 2NaCl', 'Cl₂', 'Na')], 'The agent is always a reactant, never a product.', widths=[4, 3, 3])
    d.vote(9)
    d.at('Your turn'); d.turn([133, 134, 137], 'Your turn: round two')
    d.at('What is the oxidation number of')
    d.table('Watch the numbers change', ['Change', 'From and to', 'Result'], [('MnO₄⁻ → Mn²⁺', 'Mn: +7 to +2', 'Reduced, gains 5 electrons'), ('Cr₂O₇²⁻ → 2Cr³⁺', 'Cr: +6 to +3', 'Reduced, 3 electrons each'), ('Fe²⁺ → Fe³⁺', 'Fe: +2 to +3', 'Oxidised, loses 1 electron'), ('2I⁻ → I₂', 'I: −1 to 0', 'Oxidised, 1 electron each'), ('SO₃²⁻ → SO₄²⁻', 'S: +4 to +6', 'Oxidised, loses 2 electrons')], 'Number goes up: oxidised. Number goes down: reduced.')
    d.at('Balance a redox')
    d.worked('Balance dichromate and iron(II)', 'Balance: Cr₂O₇²⁻ + Fe²⁺ + H⁺ → Cr³⁺ + Fe³⁺ + H₂O', ['Two Cr go from +6 to +3: 6 electrons gained.', 'Each Fe goes from +2 to +3: 1 electron lost. So use 6 Fe²⁺.', 'Seven O atoms make 7H₂O.', '7H₂O needs 14H⁺. Check the charge: +24 on each side.'], 'Cr₂O₇²⁻ + 6Fe²⁺ + 14H⁺ → 2Cr³⁺ + 6Fe³⁺ + 7H₂O')
    d.at('Stop the rust'); d.vote(10)

def y15(d, k):
    d.at('Purple to')
    a = graph(95, 380, 500, 300, [([(i / 30, 1 - .12 * i / 30 - .82 / (1 + math.exp(-(i / 30 - .5) * 16))) for i in range(31)], '#8a2be2')], 'time', 'purple colour left', z=27) + T(235, 155, 'slow', 30) + T(470, 190, 'fast', 30)
    d.picture('Slow start, fast finish', k.svg('The purple colour fades slowly at first and then quickly', a), ['The first drops lose their colour **slowly**.', 'The reaction makes Mn²⁺ ions.', 'Mn²⁺ is a **catalyst** for the same reaction.', 'So it speeds itself up. This is **autocatalysis**.'], ('Why does each new drop fade at once after the first few?', 'Some Mn²⁺ has formed, and it catalyses the reaction.'))
    d.table('Know them by colour', ['Substance', 'Colour', 'When you see it'], [('MnO₄⁻', 'Deep purple', 'In the burette'), ('Mn²⁺', 'Almost colourless', 'After it reacts'), ('MnO₂', 'Brown solid', 'Not enough acid was added'), ('I₂ in the flask', 'Red-brown to pale yellow', 'Before you add starch'), ('I₂ with starch', 'Blue-black', 'Just before the end point')], '')
    d.at('The iron salt')
    d.flow('Make up the iron(II) solution', [('Weigh', 'Weigh 9.80 g of ammonium iron(II) sulfate on a clock glass.'), ('Dissolve', 'Stir it into dilute sulfuric acid, not plain water.'), ('Transfer', 'Pour it through a funnel into a 250 cm³ volumetric flask. Add the rinsings.'), ('Fill', 'Add deionised water until the bottom of the meniscus is on the mark.'), ('Mix', 'Stopper it and turn it over about 20 times.'), ('Check', '9.80 ÷ 392 = 0.025 mol in 250 cm³, so it is 0.10 M.')], 'The acid stops air from oxidising Fe²⁺ to Fe³⁺.')
    d.at('Standardise the manganate')
    d.table('Why do we do that?', ['Step', 'Reason'], [('Add dilute sulfuric acid', 'To supply H⁺, so that all the MnO₄⁻ becomes Mn²⁺'), ('Do not use hydrochloric acid', 'MnO₄⁻ would oxidise Cl⁻ to chlorine'), ('Do not use nitric acid', 'It is an oxidising agent itself'), ('Read the top of the meniscus', 'The solution is too dark to see the bottom'), ('Keep it in a brown bottle', 'Light slowly breaks it down')], 'Each of these is a common exam question.')
    d.at('Iodine and')
    d.table('Make iodine on purpose', ['Add', 'Its job'], [('25.0 cm³ of potassium iodate', 'The standard solution. It decides how much iodine forms'), ('Extra potassium iodide', 'Makes the iodine, and keeps it dissolved'), ('Dilute sulfuric acid', 'Supplies the H⁺'), ('Starch, near the end', 'Shows when the last iodine is gone')], 'IO₃⁻ + 5I⁻ + 6H⁺ → 3I₂ + 3H₂O. One iodate gives three iodine molecules.')
    d.worked('Standardise the thiosulfate', '25.0 cm³ of 0.01 M KIO₃ makes iodine that needs 30.0 cm³ of sodium thiosulfate. Find the molarity of the thiosulfate.', ['Moles of IO₃⁻ = 25.0 × 0.01 ÷ 1000 = 0.00025', 'Each IO₃⁻ gives 3I₂: 0.00075 mol of I₂', 'Each I₂ needs 2S₂O₃²⁻: 0.0015 mol', 'Molarity = 0.0015 × 1000 ÷ 30.0'], '0.05 mol L⁻¹')
    d.at('Iodine finds'); d.vote(8)
    d.at('Your turn'); d.turn([140, 143, 144], 'Your turn: round two')
    d.at('Which titration')
    d.table('Two redox titrations side by side', ['', 'Manganate(VII)', 'Iodine and thiosulfate'], [('Indicator', 'None needed', 'Starch, added late'), ('End point', 'First lasting pale pink', 'Blue-black to colourless'), ('Ratio', '1 MnO₄⁻ to 5 Fe²⁺', '1 I₂ to 2 S₂O₃²⁻'), ('Meniscus', 'Read the top', 'Read the bottom'), ('Used for', 'Iron tablets', 'Bleach')], 'A good page to copy for revision.')

def y16(d, k):
    d.at('Iron in a tablet: part 2')
    d.table('Say why, for full marks', ['Question', 'Full answer'], [('Why crush the tablets?', 'So that they dissolve completely'), ('Why dissolve in dilute sulfuric acid?', 'To stop Fe²⁺ from being oxidised by air'), ('Why rinse the beaker into the flask?', 'So that no iron is left behind'), ('Why use five tablets and not one?', 'One tablet may not be typical, and a larger mass gives a smaller error')], '')
    d.worked('Percentage of iron in the salt', 'Ammonium iron(II) sulfate has M = 392 g mol⁻¹. What percentage of it is iron? (Fe = 56)', ['One mole contains one mole of iron: 56 g', '% Fe = 56 ÷ 392 × 100'], '14.3%')
    d.at('Your turn')
    d.worked('How pure is the iron wire?', '1.40 g of iron wire is dissolved in acid and made up to 250 cm³. 25.0 cm³ needs 24.0 cm³ of 0.02 M KMnO₄. Find the % purity.', ['Fe²⁺ = 24.0 × 0.02 × 5 ÷ 25.0 = 0.096 M', 'Moles in 250 cm³ = 0.096 × 0.250 = 0.024 mol', 'Mass of iron = 0.024 × 56 = 1.344 g', '% purity = 1.344 ÷ 1.40 × 100'], '96%')
    d.worked('Water in iron(II) sulfate', '6.95 g of FeSO₄.xH₂O is made up to 250 cm³. 25.0 cm³ needs 20.0 cm³ of 0.025 M KMnO₄. Find x. (FeSO₄ = 152)', ['Fe²⁺ = 20.0 × 0.025 × 5 ÷ 25.0 = 0.10 M', 'Moles in 250 cm³ = 0.025 mol, mass of FeSO₄ = 3.80 g', 'Mass of water = 6.95 − 3.80 = 3.15 g = 0.175 mol', 'x = 0.175 ÷ 0.025'], 'x = 7')
    d.at('Your turn: round'); d.turn([151], 'Your turn: bleach')
    d.at('Random or')
    d.table('Too high or too low?', ['Slip', 'Result', 'Why'], [('You go past the pink end point', 'Iron too high', 'The titre is too big'), ('Some tablet is left undissolved', 'Iron too low', 'Less Fe²⁺ in the flask'), ('The solution stands in air for a week', 'Iron too low', 'Fe²⁺ turns to Fe³⁺'), ('Flask filled past the mark', 'Iron too low', 'The solution is too dilute')], 'Ask: is each of these a random error or a systematic error?')
    d.at('How far out'); d.vote(8); d.turn([153, 154], 'Your turn: percentage error')
    d.table('Ten-second checks', ['Check', 'Sensible'], [('Ratio used the right way round?', 'Moles of Fe²⁺ must be 5 times moles of MnO₄⁻'), ('Did you scale up?', '25 cm³ to 250 cm³ is × 10'), ('Per tablet?', 'Divide by the number of tablets'), ('Percentage?', 'Never more than 100'), ('x?', 'Close to a whole number')], 'Students tick each one on their last answer.')

def y17(d, k):
    d.at('Read the graph')
    a = graph(95, 380, 500, 300, [(fn(lambda x: .85 * (1 - math.exp(-7 * x))), '#d62839'), (fn(lambda x: .85 * (1 - math.exp(-2.9 * x)) / (1 - math.exp(-2.9))), '#1d4e89')], 'time', 'volume of gas', z=27) + T(215, 110, 'powder', 28, '#b3261e') + T(415, 235, 'lumps', 28, '#1d4e89')
    d.picture('Two curves, one finish', k.svg('Two curves of gas against time: powder is steeper but both end at the same height', a), ['The powder curve is **steeper**: it is faster.', 'Both end at the **same height**.', 'The same mass of reactant gives the same volume of gas.', 'A flat line means the reaction is **over**.'], ('How would the curve change with half the mass of powder?', 'It would finish at half the height.'))
    d.at('Your turn'); d.turn([158, 159, 161], 'Your turn: average rates'); d.turn([163, 164], 'Your turn: tangents')
    d.at('Instantaneous')
    d.table('How can you follow a reaction?', ['Reaction', 'What to measure'], [('Marble chips and acid', 'Loss of mass on a balance'), ('Hydrogen peroxide and MnO₂', 'Volume of oxygen in a gas syringe'), ('Sodium thiosulfate and acid', 'Time until a cross disappears'), ('Bleach and a food dye', 'Time for the colour to fade')], 'Ask why loss of mass does not work well for hydrogen: it is too light.')
    d.at('Five ways')
    f = lambda t: [(x / 50, 2.35 * (x / 50) ** 2 / t ** 1.5 * math.exp(-4.6 * (x / 50) ** 2 / t) * 1.9) for x in range(51)]
    hot = f(1.7); P_ = [(x, y) for x, y in hot if x >= .68]; sh = P('M' + 'L'.join(f'{95 + x * 500:.1f} {380 - y * 300 * 1.35:.1f}' for x, y in P_) + f'L595 380L{95 + .68 * 500} 380Z', '#ffc9b3', 'none', 0)
    sc = lambda c: [(x, y * 1.35) for x, y in c]
    a = sh + graph(95, 380, 500, 300, [(sc(f(1)), '#1d4e89'), (sc(hot), '#d62839')], 'energy of the particles', 'number of particles', z=26) + L(435, 380, 435, 120, INK, 4, '10 8') + T(435, 105, 'activation energy', 25) + T(185, 90, 'cold', 28, '#1d4e89') + T(345, 190, 'hot', 28, '#b3261e')
    d.picture('Why a little heat does so much', k.svg('Two energy curves: the hot curve has more particles beyond the activation energy', a), ['Only particles past the **dashed line** can react.', 'Heating moves the whole curve to the **right**.', 'The shaded part grows a lot, so there are many more useful collisions.', 'The activation energy itself does **not** change.'], ('What would a catalyst do to this picture?', 'Move the dashed line to the left. The curves stay where they are.'))
    d.at('Three kinds')
    d.table('Catalysts at work', ['Catalyst', 'Where', 'Job'], [('Iron', 'Haber process', 'Makes ammonia'), ('Nickel', 'Food factories', 'Adds hydrogen to vegetable oils'), ('Platinum, palladium, rhodium', 'Car exhausts', 'Cleans up CO and NO'), ('Aluminium oxide', 'School laboratory', 'Turns ethanol into ethene'), ('Enzymes', 'Washing powder', 'Break down stains at 30 °C')], '')
    d.flow('What happens on a catalyst surface', [('Arrive', 'CO and NO molecules land on the metal.'), ('Stick', 'They are adsorbed. Their bonds are weakened.'), ('React', 'Close together, they swap atoms to form CO₂ and N₂.'), ('Leave', 'The products are desorbed. The active site is free again.')], 'This is the surface adsorption theory. Lead sticks for good, so it poisons the catalyst.')
    d.at('When collision'); d.vote(10)
    d.at('Two energy'); d.vote(9)

def y18(d, k):
    d.at('Reaching equi')
    c1 = graph(60, 170, 240, 130, [(fn(lambda x: .35 + .6 * math.exp(-5 * x)), '#d62839'), (fn(lambda x: .6 * (1 - math.exp(-5 * x))), '#1d4e89')], 'time', 'amount') + T(112, 62, 'reactants', 19, '#b3261e', 'start') + T(215, 78, 'products', 19, '#1d4e89', 'start')
    c2 = graph(60, 170, 240, 130, [(fn(lambda x: .5 + .45 * math.exp(-5 * x)), '#d62839'), (fn(lambda x: .5 * (1 - math.exp(-5 * x))), '#1d4e89')], 'time', 'rate') + T(112, 58, 'forward', 19, '#b3261e', 'start') + T(140, 142, 'reverse', 19, '#1d4e89', 'start')
    d.compare('Read the equilibrium graphs', [('Amounts against time', k.small('Reactants fall and products rise until both are level', c1), ['Both lines go **flat**.', 'They need not meet: amounts are constant, not equal.']), ('Rates against time', k.small('Forward rate falls and reverse rate rises until they meet', c2), ['The lines **meet**.', 'Equal rates, so nothing seems to change.'])], ('Where on each graph does equilibrium begin?', 'Where the lines first go flat.'), 'Students often mix up these two. Ask them to label the axes from memory.')
    d.vote(9)
    d.at('Which way does'); d.vote(8)
    d.at('Le Châtelier')
    d.table('Equilibrium in everyday life', ['Where', 'Stress', 'What shifts'], [('Opening a fizzy drink', 'Pressure drops', 'CO₂ leaves the water as bubbles'), ('Blood in the lungs', 'Plenty of oxygen', 'Haemoglobin picks oxygen up'), ('Blood in a muscle', 'Little oxygen', 'Haemoglobin lets oxygen go'), ('Living on a high mountain', 'Less oxygen in the air', 'The body makes more haemoglobin')], 'CO₂(g) ⇌ CO₂(aq) and Hb + oxygen ⇌ oxyhaemoglobin.')
    d.at('Changing the')
    d.table('See it, then explain it', ['Do this', 'You see', 'Because it shifts'], [('Add Fe³⁺ to Fe³⁺ + CNS⁻ ⇌ Fe(CNS)²⁺', 'Deeper red', 'Forward, to use up Fe³⁺'), ('Heat 2NO₂ ⇌ N₂O₄', 'Darker brown', 'Back, the endothermic way'), ('Add acid to chromate(VI)', 'Yellow to orange', 'Towards dichromate(VI)'), ('Add base to dichromate(VI)', 'Orange to yellow', 'Towards chromate(VI)')], 'Cr₂O₇²⁻ + H₂O ⇌ 2CrO₄²⁻ + 2H⁺. Chromium(VI) compounds are toxic, so use tiny amounts.', widths=[4.4, 2.6, 3.4])
    d.at('The constant')
    d.table('Write the expression for Kc', ['Equation', 'Kc ='], [('H₂ + I₂ ⇌ 2HI', '[HI]² ÷ ([H₂][I₂])'), ('N₂ + 3H₂ ⇌ 2NH₃', '[NH₃]² ÷ ([N₂][H₂]³)'), ('N₂O₄ ⇌ 2NO₂', '[NO₂]² ÷ [N₂O₄]'), ('CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O', '[CH₃COOC₂H₅][H₂O] ÷ ([CH₃COOH][C₂H₅OH])')], 'Products on top. The big numbers become powers.', widths=[5, 5])
    d.table('What changes Kc?', ['Change', 'Effect on Kc'], [('Add more reactant', 'None'), ('Raise the pressure', 'None'), ('Add a catalyst', 'None'), ('Heat an endothermic forward reaction', 'Kc gets bigger'), ('Heat an exothermic forward reaction', 'Kc gets smaller')], 'Only temperature changes Kc. The position can move without changing Kc.')
    d.at('Your turn'); d.turn([165, 168, 173], 'Your turn: round two')
    d.turn([169, 172], 'Your turn: round three')

def y19(d, k):
    d.at('The pH scale')
    d.picture('Every step is ten times', k.mini(0, 'pH steps: each one is ten times more hydrogen ions'), ['One step down the scale means **10 times** more H⁺.', 'Two steps means **100 times** more.', 'pH 3 to pH 6 is 1000 times **less**.'], ('Rain has pH 5 and a lake has pH 7. How many times more H⁺ is in the rain?', '100 times.'), flip=True)
    d.at('Estimate the')
    d.table('How can you measure pH?', ['Method', 'How', 'Good and bad'], [('Litmus paper', 'Dip it in', 'Quick, but only says acid or base'), ('Universal indicator', 'Match the colour to a chart', 'Gives a number, but only roughly'), ('pH meter or sensor', 'Put the probe in the liquid', 'Most accurate, but must be calibrated')], 'Calibrate the sensor with two solutions of known pH before use.')
    d.at('Universal ind')
    d.table('Strong is not the same as concentrated', ['Solution', 'Strong or weak?', 'Concentrated or dilute?'], [('10 M hydrochloric acid', 'Strong', 'Concentrated'), ('0.001 M hydrochloric acid', 'Strong', 'Dilute'), ('Pure ethanoic acid', 'Weak', 'Concentrated'), ('Vinegar', 'Weak', 'Dilute')], 'Strong or weak: how much of it dissociates. Concentrated or dilute: how much is in the water.')
    d.vote(10)
    d.at('pH of a strong acid')
    d.worked('From pH back to [H⁺]', 'Orange juice has a pH of 3.4. What is its hydrogen ion concentration?', ['pH = −log₁₀[H⁺], so turn it around.', '[H⁺] = 10 to the power of −pH', 'On the calculator: SHIFT, log, −3.4'], '3.98 × 10⁻⁴ mol L⁻¹', note='Check: 10⁻³ is pH 3 and 10⁻⁴ is pH 4, so the answer must be between them.')
    d.worked('Dilute it and find the pH', '10 cm³ of 0.1 M HCl is made up to 1000 cm³ with water. What is the new pH?', ['V₁M₁ = V₂M₂: 10 × 0.1 = 1000 × M₂', 'M₂ = 0.001 M, and HCl is a strong acid', '[H⁺] = 0.001 = 10⁻³'], 'pH 3', note='Diluting a strong acid 100 times raises the pH by 2.')
    d.at('Your turn: round'); d.turn([178, 181, 184], 'Your turn: round three'); d.turn([186, 190, 193], 'Your turn: round four')
    d.at('Titration curves'); d.vote(13)
    a = flask(140, 300, 1.15, '#ff8a8a', .5) + flask(520, 300, 1.15, '#ffe27a', .5) + T(140, 350, 'HIn: red', 30) + T(520, 350, 'In⁻: yellow', 30) + ar(240, 185, 420, 185, '#1b6b3a', 9) + ar(420, 230, 240, 230, '#b3261e', 9) + T(330, 160, 'add base', 27) + T(330, 275, 'add acid', 27) + T(330, 415, 'HIn ⇌ H⁺ + In⁻', 40)
    d.picture('How an indicator works', k.svg('Methyl orange is red as HIn and yellow as In minus', a), ['Many indicators are **weak acids** with two colours.', 'Acid adds H⁺ and pushes it **left**: colour of HIn.', 'Base removes H⁺ and pulls it **right**: colour of In⁻.'], ('What colour is methyl orange halfway?', 'Orange. There are equal amounts of both colours.'), 'This is methyl orange. Link it to Le Châtelier’s principle.')

def y20(d, k):
    d.at('The green river')
    d.table('Pollution: source, harm, fix', ['Pollution', 'The harm', 'One fix'], [('Fertiliser run-off', 'Eutrophication', 'Spread less, and not before rain'), ('Slurry and silage', 'Very high BOD', 'Store it in sealed tanks'), ('Lead and mercury', 'Poison people and fish', 'Recycle batteries'), ('Microplastics', 'Enter the food chain', 'Less single-use plastic'), ('Acid rain', 'Harms fish and trees', 'Remove SO₂ from chimneys')], 'Ask which of these could happen in your own area.')
    d.at('Your turn'); d.turn([196], 'Your turn: BOD again')
    d.worked('Solids dissolved in river water', '500 cm³ of filtered river water is evaporated. 0.12 g of solid is left. Express this in ppm.', ['0.12 g = 120 mg', '120 mg in 500 cm³ is 240 mg in one litre', '1 ppm = 1 mg L⁻¹'], '240 ppm'); d.turn([198, 199], 'Your turn: dissolved solids')
    d.at('Water treatment')
    d.table('Your own tap', ['Fact', 'Why it matters'], [('Chlorine is added', 'It kills germs all the way to your tap'), ('Fluoride, 0.6 to 0.8 ppm, in most public supplies', 'It helps to protect teeth'), ('Some old houses have lead pipes', 'Lead is toxic, so they should be replaced'), ('Sometimes there is a boil water notice', 'Treatment failed and microorganisms may be present')], 'Students look up the water quality report for their own supply on the Uisce Éireann website.', widths=[5, 5])
    d.at('The carbon cycle')
    sh = lambda x, y, s: P(f'M{x - 50 * s} {y}Q{x - 46 * s} {y - 60 * s} {x} {y - 64 * s}Q{x + 46 * s} {y - 60 * s} {x + 50 * s} {y}Q{x} {y + 18 * s} {x - 50 * s} {y}Z', '#f3c9a5', INK, 4) + ''.join(L(x, y + 6 * s, x + a * s, y - (62 - abs(a) * .3) * s, INK, 3) for a in (-28, -10, 10, 28))
    a = R(0, 190, 660, 260, '#7cc3ea', 'none', 0, 0) + P('M0 190Q40 175 80 190T160 190T240 190T320 190T400 190T480 190T560 190T640 190T720 190', 'none', '#1d4e89', 6) + T(330, 75, 'CO₂', 52) + ar(330, 95, 330, 240, '#d62839', 10) + T(330, 290, 'CO₂ + H₂O ⇌ H₂CO₃', 36) + sh(120, 405, 1.1) + sh(540, 405, 1.1) + T(330, 385, 'pH falls', 36)
    d.picture('The sea is getting more acidic', k.svg('Carbon dioxide dissolving in the sea to form carbonic acid, with shellfish on the sea bed', a, bg='#dff1fb'), ['About a quarter of the CO₂ we make dissolves in the sea.', 'It forms **carbonic acid**, so the pH falls.', 'Shells are calcium carbonate. They are harder to build in more acidic water.'], ('Irish oyster farmers worry about this. Why?', 'Young oysters need carbonate to build their shells.'))
    d.vote(9)
    d.at('Heavy metals')
    d.flow('How acid rain forms', [('Burn', 'Coal and oil contain sulfur. Burning it makes SO₂.'), ('Mix', 'SO₂ and nitrogen oxides rise into the clouds.'), ('React', 'They join with water and oxygen to form acids.'), ('Fall', 'The rain has a pH below 5.6.'), ('Harm', 'Lakes lose their fish. Limestone buildings wear away.'), ('Fix', 'Remove sulfur from fuels, and use wind and solar power.')], 'Normal rain is about pH 5.6 because of dissolved CO₂.')
    d.at('The greenhouse')
    e = lambda n: R(0, 160, 330, 60, '#8fe3a8', 'none', 0, 0) + sun(38, 38, 20) + ar(62, 55, 125, 155, '#e0a100', 7) + ar(165, 155, 165, 15, '#d62839', 8 if n == 1 else 5) + ''.join(O(205 + 30 * (i % 4), 40 + 28 * (i // 4), 10, '#6b7788') for i in range(4 * n)) + (ar(225, 90, 225, 155, '#d62839', 5) if n == 1 else ar(225, 118, 225, 156, '#d62839', 9) + ar(270, 118, 270, 156, '#d62839', 9))
    d.compare('Natural or enhanced?', [('Natural greenhouse effect', k.small('A few greenhouse gas molecules send some heat back', e(1)), ['Keeps the Earth about **30 °C warmer**.', 'Life needs it.']), ('Enhanced greenhouse effect', k.small('More greenhouse gas molecules send more heat back', e(2)), ['Extra gases from fuels, farms and landfill.', 'More heat is sent back, so the Earth **warms up**.'])], ('Which Irishman showed that CO₂ absorbs heat?', 'John Tyndall, from Leighlinbridge in Co. Carlow.'))
    d.at('Greenhouse gases')
    d.worked('CO₂ from a litre of petrol', 'One litre of petrol holds about 684 g of octane, C₈H₁₈ (M = 114). What mass of CO₂ does it give? (CO₂ = 44)', ['2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O', 'Moles of octane = 684 ÷ 114 = 6 mol', 'Each octane gives 8CO₂: 48 mol', 'Mass = 48 × 44'], '2112 g, which is over 2 kg', note='The CO₂ weighs more than the petrol because oxygen from the air is added.')

def y21(d, k):
    d.at('Heat out or')
    a = graph(95, 395, 510, 320, [([(0, .55), (.2, .55), (.33, .75), (.45, .95), (.58, .78), (.74, .2), (1, .2)], '#d62839')], 'progress of the reaction', 'energy', z=26) + L(95, 219, 560, 219, '#6b7788', 3, '9 8') + ar(325, 215, 325, 98, '#1d4e89', 6) + ar(545, 222, 545, 325, '#1b6b3a', 6)
    d.label('Label the energy profile', k.svg('An exothermic energy profile with the products lower than the reactants', a), [(140, 200, 'Reactants'), (325, 150, 'Activation energy'), (380, 78, 'Top of the hill'), (545, 270, 'ΔH, heat given out'), (520, 365, 'Products')], 'Then ask students to draw the endothermic one.')
    d.table('Hot and cold in real life', ['Product', 'What happens', 'Type'], [('Hand warmer', 'Iron powder rusts', 'Exothermic'), ('Instant cold pack', 'A salt dissolves in water', 'Endothermic'), ('Gas boiler', 'Methane burns', 'Exothermic'), ('A leaf', 'Photosynthesis', 'Endothermic'), ('Setting concrete', 'Cement reacts with water', 'Exothermic')], 'Dissolve some ammonium chloride in water to show the cold pack.')
    d.vote(8)
    d.at('Heat of combustion')
    d.table('Why is my answer too small?', ['Problem', 'Fix'], [('Heat goes into the air', 'Put a screen round the burner'), ('Heat goes into the beaker', 'Use a thin copper can'), ('The fuel burns with soot', 'Give it more air'), ('Fuel evaporates from the wick', 'Keep the cap on before and after')], 'Students improve their own method, then predict which fix matters most.')
    d.table('Which fuel packs the most?', ['Fuel', 'kJ per mole', 'kJ per gram'], [('Hydrogen', '286', '143'), ('Methane', '890', '56'), ('Propane', '2220', '50'), ('Octane', '5470', '48'), ('Ethanol', '1367', '30')], 'kJ per gram = kJ per mole ÷ molar mass. Hydrogen wins by mass, but it is hard to store.')
    d.at('Your turn'); d.turn([202, 205, 208], 'Your turn: measured heats')
    d.at('Heat of neutral')
    d.table('Why are these nearly the same?', ['Acid and base', 'ΔH (kJ mol⁻¹)', 'Reason'], [('HCl and NaOH', '−57', 'H⁺ + OH⁻ → H₂O'), ('HNO₃ and KOH', '−57', 'The same reaction again'), ('CH₃COOH and NaOH', '−55', 'Some energy is used to dissociate the weak acid')], 'The other ions only watch. They are spectator ions.')
    d.at('Heat of formation')
    d.worked('Heat of formation of ethanol', 'C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O, ΔH = −1367. Heats of formation: CO₂ −394, H₂O −286. Find ΔHf of ethanol.', ['ΔH = sum for products − sum for reactants', '−1367 = [2(−394) + 3(−286)] − x', '−1367 = −1646 − x', 'x = −1646 + 1367'], '−279 kJ mol⁻¹', note='All values are in kJ mol⁻¹. Oxygen counts as zero because it is an element.')
    d.at('Your turn: round two'); d.turn([213, 214, 212], 'Your turn: round three')

def y22(d, k):
    d.at('What happens at')
    d.table('Name the two electrodes', ['Cell', 'Anode: oxidation', 'Cathode: reduction'], [('Zinc and copper', 'Zn → Zn²⁺ + 2e⁻', 'Cu²⁺ + 2e⁻ → Cu'), ('Magnesium and copper', 'Mg → Mg²⁺ + 2e⁻', 'Cu²⁺ + 2e⁻ → Cu'), ('Zinc and silver', 'Zn → Zn²⁺ + 2e⁻', 'Ag⁺ + e⁻ → Ag'), ('Iron and copper', 'Fe → Fe²⁺ + 2e⁻', 'Cu²⁺ + 2e⁻ → Cu')], 'The more reactive metal is always the anode in a galvanic cell.')
    d.at('Your turn')
    d.worked('Which metal is it?', 'A copper half-cell (E° = +0.34 V) is the cathode. The cell gives 0.78 V. Find E° for the other metal.', ['Cell voltage = E°(cathode) − E°(anode)', '0.78 = 0.34 − x', 'x = 0.34 − 0.78'], '−0.44 V, so the metal is iron', note='Check it in the table of electrode potentials.')
    d.turn([218, 221], 'Your turn: round two')
    d.at('Saving ships')
    d.sort('How does it stop rust?', ['Keeps out air and water', 'Another metal corrodes first'], [('Paint on a gate', 0), ('Grease on a bike chain', 0), ('Plastic on a wire fence', 0), ('Oil on garden tools', 0), ('Zinc blocks on a ship', 1), ('Magnesium on a gas pipe', 1), ('Zinc under a jetty', 1), ('A scratched zinc-coated bucket', 1)], 'Zinc coating does both jobs. When it is scratched, the zinc still corrodes first.')
    d.at('Three ways to'); d.vote(8); d.vote(9)
    d.at('Plug it in')
    d.flow('The life of a battery', [('Mine', 'Lithium and cobalt are dug from the ground.'), ('Make', 'The cell is built in a dry factory. Lithium reacts with water.'), ('Use', 'It is charged and discharged hundreds of times.'), ('Reuse', 'Old car batteries can store energy from solar panels.'), ('Recycle', 'Shops must take back old batteries. The metals are used again.'), ('Never bin it', 'A crushed cell can catch fire in the bin lorry.')], 'Look for the blue battery boxes in Irish shops and schools.')
    d.vote(10)
    d.at('Galvanic or')
    d.table('What forms at each electrode?', ['Solution', 'Cathode', 'Anode'], [('Acidified water', 'Hydrogen', 'Oxygen'), ('Copper(II) chloride', 'Copper', 'Chlorine'), ('Potassium iodide', 'Hydrogen and OH⁻', 'Iodine')], 'Inert electrodes, such as graphite or platinum. Potassium is never made at the cathode in water, because water is reduced more easily.')
    d.table('Electrolysis at work', ['Job', 'What happens'], [('Making aluminium', 'Molten aluminium oxide is split. The oxide is refined in Limerick'), ('Silver plating', 'The spoon is the cathode. Silver ions coat it'), ('Pure copper', 'Impure copper dissolves and pure copper forms'), ('Green hydrogen', 'Wind power splits water')], 'The plant at Aughinish makes aluminium oxide. The electrolysis is done in countries with cheap electricity.')

def y23(d, k):
    d.at('Carbon at work'); d.vote(8)
    d.at('Families of')
    d.table('The first six alkanes', ['Name', 'Formula', 'Boiling point', 'State at 20 °C'], [('Methane', 'CH₄', '−162 °C', 'Gas'), ('Ethane', 'C₂H₆', '−89 °C', 'Gas'), ('Propane', 'C₃H₈', '−42 °C', 'Gas'), ('Butane', 'C₄H₁₀', '−1 °C', 'Gas'), ('Pentane', 'C₅H₁₂', '36 °C', 'Liquid'), ('Hexane', 'C₆H₁₄', '69 °C', 'Liquid')], 'Remember the names: My Elephant Prefers Bananas, Plums, Honey.')
    d.at('From crude')
    fl = lambda c, c2: bunsen(165, 205, 1, c, c2)
    d.compare('Blue flame or yellow flame?', [('Plenty of air', k.small('A blue Bunsen flame', fl('#3f7be0', '#bfe3ff')), ['**Complete** combustion: CO₂ and water.', 'Hot, clean and blue.']), ('Too little air', k.small('A yellow Bunsen flame', fl('#ffb31f', '#ffe98a')), ['**Incomplete**: soot, carbon monoxide and water.', 'Yellow, smoky and **dangerous**.'])], ('Why should every home with a boiler or stove have a carbon monoxide alarm?', 'The gas is poisonous and has no smell or colour.'), 'Show both flames on a Bunsen burner.')
    d.vote(9)
    d.table('Balance the burning', ['Fuel', 'Complete combustion'], [('Methane', 'CH₄ + 2O₂ → CO₂ + 2H₂O'), ('Ethene', 'C₂H₄ + 3O₂ → 2CO₂ + 2H₂O'), ('Propane', 'C₃H₈ + 5O₂ → 3CO₂ + 4H₂O'), ('Butane', '2C₄H₁₀ + 13O₂ → 8CO₂ + 10H₂O'), ('Ethyne', '2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O')], 'Balance carbon, then hydrogen, then oxygen. Double everything if you need half an O₂.')
    d.at('How to name')
    d.table('Name it', ['Formula', 'Longest chain', 'Name'], [('CH₃CH₂CH₃', '3 carbons', 'Propane'), ('CH₃CH(CH₃)CH₃', '3 carbons', '2-methylpropane'), ('CH₃CH(CH₃)CH₂CH₃', '4 carbons', '2-methylbutane'), ('CH₃CH(CH₃)CH(CH₃)CH₃', '4 carbons', '2,3-dimethylbutane'), ('CH₂=CHCH₃', '3 carbons, C=C', 'Propene')], 'Draw each one in full first. Then number from the end nearest the branch.')
    d.at('Isomers of')
    def al(x, t):
        h = bd(x - 42, 110, x + 42, 110, 2) + bd(x - 42, 110, x - 92, 62) + bd(x + 42, 110, x + 92, 62 if t == 'c' else 158) + bd(x - 42, 110, x - 92, 158) + bd(x + 42, 110, x + 92, 158 if t == 'c' else 62)
        g = lambda a, b, s, c, r: B(a, b, r, c, s, z=22)
        return h + g(x - 42, 110, 'C', '#9aa5b5', 24) + g(x + 42, 110, 'C', '#9aa5b5', 24) + g(x - 92, 58, 'CH₃', '#ffd166', 32) + g(x + 92, 58 if t == 'c' else 162, 'CH₃', '#ffd166', 32) + g(x - 92, 160, 'H', '#fff', 20) + g(x + 92, 160 if t == 'c' else 60, 'H', '#fff', 20)
    d.compare('Cis or trans?', [('Cis-but-2-ene', k.small('Both CH3 groups on the same side of the double bond', al(165, 'c')), ['The CH₃ groups are on the **same** side.']), ('Trans-but-2-ene', k.small('CH3 groups on opposite sides of the double bond', al(165, 't')), ['The CH₃ groups are on **opposite** sides.'])], ('Why does butane have no cis and trans forms?', 'Its C–C single bond can rotate freely. A C=C bond cannot.'), 'Make both with model kits and try to turn one into the other.')
    d.at('Benzene is')
    d.table('Count the bonds', ['Molecule', 'Sigma bonds', 'Pi bonds', 'Shape'], [('Ethane, C₂H₆', '7', '0', 'Tetrahedral at each C'), ('Ethene, C₂H₄', '5', '1', 'Flat'), ('Ethyne, C₂H₂', '3', '2', 'Straight line')], 'Every single bond is one sigma. A double bond is one sigma and one pi. A triple bond is one sigma and two pi.')
    d.at('Why alkanes'); d.vote(10)

def y24(d, k):
    d.at('Four ways')
    d.table('Name it', ['Formula', 'Family', 'Name'], [('CH₃CH₂CH₂OH', 'Alcohol', 'Propan-1-ol'), ('CH₃CH₂CHO', 'Aldehyde', 'Propanal'), ('CH₃COCH₃', 'Ketone', 'Propanone'), ('HCOOH', 'Carboxylic acid', 'Methanoic acid'), ('CH₃COOC₂H₅', 'Ester', 'Ethyl ethanoate'), ('CH₃CH₂Cl', 'Chloroalkane', 'Chloroethane')], 'Find the group first, then count the carbons.')
    d.vote(8); d.vote(10)
    d.worked('Name the ester', 'Methanol reacts with ethanoic acid. Name the ester and give its formula.', ['The alcohol gives the first word: methanol → methyl', 'The acid gives the second word: ethanoic → ethanoate', 'Acid part CH₃COO–, alcohol part –CH₃'], 'Methyl ethanoate, CH₃COOCH₃', note='Then try ethanol with methanoic acid: ethyl methanoate, HCOOC₂H₅.')
    d.at('Who boils')
    m = lambda x, f: bd(x, 180, x + 75 * f, 180, 1) + bd(x + 75 * f, 180, x + 125 * f, 115, 2) + bd(x + 75 * f, 180, x + 125 * f, 245, 1) + B(x, 180, 40, '#c9d2dc', 'CH₃', z=28) + B(x + 75 * f, 180, 26, '#9aa5b5', 'C', z=26) + B(x + 125 * f, 112, 30, COL['O'], 'O', z=30) + B(x + 125 * f, 248, 30, COL['O'], 'O', z=30)
    a = m(80, 1) + m(580, -1) + B(262, 248, 20, '#fff', 'H', z=22) + B(398, 112, 20, '#fff', 'H', z=22) + bd(235, 248, 245, 248) + L(286, 248, 420, 248, '#1b6b3a', 8, '4 16') + L(240, 112, 374, 112, '#1b6b3a', 8, '4 16') + T(330, 60, 'hydrogen bond', 27, '#1b6b3a') + T(330, 315, 'hydrogen bond', 27, '#1b6b3a') + T(330, 400, 'two molecules act as one', 30)
    d.picture('Why acids boil so high', k.svg('Two ethanoic acid molecules joined by two hydrogen bonds', a), ['Two acid molecules join as a **pair**, called a dimer.', 'There are **two** hydrogen bonds in every pair.', 'Ethanoic acid boils at 118 °C. Propan-1-ol, the same size, boils at 97 °C.'], ('Why can an aldehyde not do this?', 'It has no O–H group, so it has no hydrogen to share between molecules.'))
    d.at('Making plastic')
    u = lambda c2, t: bd(90, 105, 240, 105, 1) + bd(20, 105, 90, 105, 1) + bd(240, 105, 310, 105, 1) + ''.join(bd(x, 105, x, y) for x in (90, 240) for y in (45, 165)) + ''.join(B(x, 105, 28, '#9aa5b5', 'C', z=26) for x in (90, 240)) + ''.join(B(x, y, 20, '#fff', 'H', z=22) for x, y in ((90, 42), (90, 168), (240, 42))) + B(240, 168, 26, COL['Cl'], 'Cl', z=24)
    mo = bd(105, 105, 225, 105, 2) + ''.join(bd(a, 105, b, y) for a, b in ((105, 50), (225, 280)) for y in (50, 160)) + ''.join(B(x, 105, 28, '#9aa5b5', 'C', z=26) for x in (105, 225)) + ''.join(B(x, y, 20, '#fff', 'H', z=22) for x, y in ((50, 50), (50, 160), (280, 50))) + B(280, 160, 26, COL['Cl'], 'Cl', z=24)
    d.compare('Draw the repeating unit', [('Monomer: chloroethene', k.small('Chloroethene with a carbon to carbon double bond', mo), ['Has a **C=C** double bond.']), ('Repeating unit of PVC', k.small('The same atoms with a single bond and an open bond at each end', u(0, 0)), ['C–C **single** bond, open at each end. Put it in brackets with n.'])], ('What is lost when the monomers join?', 'Nothing. That is why it is called addition.'), 'Students draw it for ethene, then propene.')
    d.table('Four plastics you use', ['Polymer', 'Monomer', 'Used for'], [('Poly(ethene)', 'Ethene', 'Bags and bottles'), ('PVC', 'Chloroethene', 'Window frames and pipes'), ('Polystyrene', 'Phenylethene', 'Cups and packaging'), ('Polypropene', 'Propene', 'Ropes and lunch boxes')], 'Students look for the recycling number on plastic in their bags.')
    d.table('Plastic in Ireland', ['What we do', 'How it helps'], [('Bag levy, since 2002', 'Far fewer bags are thrown away'), ('Deposit return, since 2024', 'You get 15c or 25c back on a bottle or can'), ('Recycling bin', 'All clean plastic packaging can go in'), ('Refill and reuse', 'The best choice: no new plastic at all')], 'Ask: why can plastic not be left to rot like paper? Its long C–C chains are too stable for microorganisms.')
    d.at('Medicines from'); d.vote(9)

def y25(d, k):
    d.at('Three kinds')
    bx = lambda x, y, t, c: box2(x, y, 168, 66, t, c, 27); ar2 = lambda *a: ar(*a, INK, 6)
    a = bx(20, 60, 'ethene', '#d6f2df') + bx(20, 290, 'ethanol', '#ffe3b8') + bx(246, 290, 'ethanal', '#d4e6ff') + bx(472, 290, 'ethanoic\nacid', '#ffd0d0').replace('font-size="27"', 'font-size="25"') + bx(472, 60, 'ethyl\nethanoate', '#eadcff').replace('font-size="27"', 'font-size="25"') + ar2(104, 286, 104, 130) + ar2(192, 313, 240, 313) + ar2(240, 335, 192, 335) + ar2(418, 323, 466, 323) + ar2(556, 286, 556, 130)
    a += lines(125, 200, ['lose', 'water'], 24, a='start', w=600) + T(216, 275, 'oxidise', 23, w=600) + T(216, 385, 'H₂ and Ni', 23, w=600) + T(440, 275, 'oxidise', 23, w=600) + lines(540, 200, ['add', 'ethanol'], 24, a='end', w=600)
    d.picture('The reaction map', k.svg('A map from ethanol to ethene, ethanal, ethanoic acid and ethyl ethanoate', a), ['**Ethanol** is the centre of the map.', 'Learn each arrow: what you start with, what you add and what you get.', 'To go back from ethanal to ethanol, add **hydrogen** with nickel.'], ('How would you make ethanoic acid from ethene in three steps?', 'Ethene to ethanol, ethanol to ethanal, ethanal to ethanoic acid.'), 'Students draw the map from memory every week until they have it.')
    d.at('Ethene and bromine')
    d.table('How do we know they are free radicals?', ['Evidence', 'What it shows'], [('No reaction in the dark', 'Light is needed to make the first radicals'), ('One photon makes thousands of molecules', 'It is a chain reaction'), ('Traces of ethane are found', 'Two CH₃• radicals have joined'), ('Tetramethyllead speeds it up', 'It is a source of CH₃• radicals')], 'Evidence comes up often in exams. Students learn two of these well.')
    d.at('What type of'); d.vote(3)
    d.at('Oxidise an')
    d.table('Reagents and conditions', ['Change', 'You need', 'Type'], [('Ethanol to ethene', 'Hot aluminium oxide', 'Elimination'), ('Ethanol to ethanal', 'Acidified Na₂Cr₂O₇, distil at once', 'Oxidation'), ('Ethanal to ethanoic acid', 'Acidified Na₂Cr₂O₇, reflux', 'Oxidation'), ('Ethanal to ethanol', 'Hydrogen, nickel catalyst', 'Reduction'), ('Ethanoic acid to an ester', 'Ethanol, conc. H₂SO₄, reflux', 'Substitution')], 'Cover one column at a time and test the class.')
    d.at('Tests for')
    d.table('Three bottles have lost their labels', ['Test', 'Ethanol', 'Ethanal', 'Ethanoic acid'], [('Add sodium carbonate', 'No change', 'No change', 'Fizzes'), ('Warm with Fehling’s solution', 'No change', 'Red solid', 'No change'), ('Warm with Tollens’ reagent', 'No change', 'Silver mirror', 'No change'), ('Warm with acidified KMnO₄', 'Loses its purple', 'Loses its purple', 'No change')], 'Ask for the smallest number of tests that will name all three: two.')
    d.vote(8)
    d.at('Arrows show'); d.vote(9)
    d.at('Making soap')
    d.worked('How much soap can you make?', '8.9 g of a fat (M = 890) reacts fully with sodium hydroxide. What mass of soap forms? (soap = 306)', ['Moles of fat = 8.9 ÷ 890 = 0.01 mol', 'One fat gives three soap: 0.03 mol', 'Mass of soap = 0.03 × 306'], '9.18 g', note='The soap is sodium stearate. 0.03 mol of NaOH is needed.')
    d.at('Making and')
    d.table('Is it pure?', ['Sample melts at', 'Pure?', 'Why'], [('121.5 to 122.5 °C', 'Yes', 'Narrow range, at the book value of 122 °C'), ('114 to 119 °C', 'No', 'Too low, and the range is wide'), ('120 to 121 °C, still damp', 'Not yet', 'Water is an impurity. Dry it and try again')], 'Benzoic acid melts at about 122 °C.')

def y26(d, k):
    d.at('With molecules')
    d.table('Spot it fast: 2H₂ + O₂ → 2H₂O', ['Start with', 'Runs out first', 'Water made'], [('4 mol H₂ and 1 mol O₂', 'Oxygen', '2 mol'), ('1 mol H₂ and 1 mol O₂', 'Hydrogen', '1 mol'), ('6 mol H₂ and 3 mol O₂', 'Both together', '6 mol'), ('3 mol H₂ and 2 mol O₂', 'Hydrogen', '3 mol')], 'Divide each by its number in the equation. The smaller answer is limiting.')
    d.at('How much product')
    a = graph(95, 380, 500, 300, [([(0, 0), (.55, .75), (1, .75)], '#d62839')], 'moles of HCl added', 'volume of CO₂', z=26) + L(370, 155, 370, 380, INK, 3, '9 8') + T(230, 165, 'HCl runs', 25) + T(230, 195, 'out first', 25) + T(490, 210, 'CaCO₃ runs', 25) + T(490, 240, 'out first', 25)
    d.picture('Add more and more', k.svg('Gas volume rises with the amount of acid and then goes flat', a), ['At first the **acid** is limiting. More acid gives more gas.', 'At the corner, both are just used up.', 'After that the **CaCO₃** is limiting. More acid makes no difference.'], ('How would you get more gas after the corner?', 'Add more calcium carbonate.'), 'CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂')
    d.worked('Two masses, one answer', 'N₂ + 3H₂ → 2NH₃. 28 g of N₂ is mixed with 9 g of H₂. What mass of NH₃ can form, and what is left? (N 14, H 1)', ['N₂: 28 ÷ 28 = 1 mol. H₂: 9 ÷ 2 = 4.5 mol', 'Divide: 1 ÷ 1 = 1 and 4.5 ÷ 3 = 1.5. N₂ is limiting.', 'NH₃ = 2 mol = 2 × 17 = 34 g', 'H₂ used = 3 mol, so 1.5 mol = 3 g is left'], '34 g of NH₃, with 3 g of H₂ left over', note='Check the mass: 28 + 9 = 37 and 34 + 3 = 37.')
    d.at('Your turn'); d.turn([225, 226], 'Your turn: limiting reactants')
    d.at('Percentage yield')
    d.worked('Three steps, three losses', 'A medicine is made in three steps. Each step has a yield of 80%. What is the total yield?', ['After step 1: 80%', 'After step 2: 80% of 80% = 64%', 'After step 3: 80% of 64%'], '51.2%', note='This is why chemists look for shorter routes with fewer steps.')
    d.vote(8)
    d.at('Your turn: round'); d.turn([228, 230, 233], 'Your turn: round three')
    d.at('Why is it never'); d.vote(11)
    d.at('Why industry')
    d.table('Waste less: greener chemistry', ['Idea', 'Example'], [('Use a catalyst', 'Iron in the Haber process'), ('Recycle what did not react', 'N₂ and H₂ go round again'), ('Use the by-products', 'Glycerol from soap goes into hand cream'), ('Use fewer steps', 'Less is lost on the way')], 'A high yield is good, but ask about the energy and the waste too.')

RECAP = {
 1: [('What makes a good hypothesis?', 'It can be tested, and a test could show it is wrong.'), ('Which variable do you change?', 'The independent variable.'), ('What does a theory do that a law does not?', 'It explains why.'), ('What is peer review?', 'Other experts check the work before it is published.'), ('What is qualitative data?', 'A description, such as a colour.'), ('What is wrong with every model?', 'It leaves something out.')],
 2: [('Who measured e/m for the electron?', 'J.J. Thomson.'), ('What did the oil drops measure?', 'The charge on the electron.'), ('Why did most alpha particles go through?', 'The atom is mostly empty space.'), ('Who found the neutron?', 'James Chadwick, in 1932.'), ('What is the mass of an electron?', 'About 1/1836 of a proton.'), ('Why is an atom neutral?', 'It has equal numbers of protons and electrons.')],
 3: [('What does a line spectrum look like?', 'Coloured lines on a dark background.'), ('Flame colour of lithium?', 'Crimson.'), ('Flame colour of copper?', 'Blue-green.'), ('When is light given out?', 'When an electron falls to a lower level.'), ('What is an orbital?', 'A region where there is a high chance of finding an electron.'), ('What can a spectrum tell you?', 'Which elements are present.')],
 4: [('Modern table: arranged by what?', 'Increasing atomic number.'), ('What are isotopes?', 'Same protons, different neutrons.'), ('How do you find neutrons?', 'Mass number − atomic number.'), ('What does the number of levels tell you?', 'The period.'), ('What do the outer electrons tell you?', 'The group.'), ('Five stages of a mass spectrometer?', 'Vaporise, ionise, accelerate, separate, detect.')],
 5: [('What is an ionic bond?', 'The attraction between opposite ions.'), ('What is a covalent bond?', 'A shared pair of electrons.'), ('Formula of calcium hydroxide?', 'Ca(OH)₂'), ('Shape of water?', 'V-shaped.'), ('Test for chloride?', 'Silver nitrate: white solid that dissolves in dilute ammonia.'), ('When does salt conduct?', 'When it is molten or dissolved.')],
 6: [('Most electronegative element?', 'Fluorine, 4.0.'), ('A difference of 2.0 suggests what?', 'An ionic bond.'), ('Which force do all molecules have?', 'London dispersion forces.'), ('Hydrogen bonds need H joined to what?', 'N, O or F.'), ('What breaks when water boils?', 'Hydrogen bonds between molecules.'), ('What does “like dissolves like” mean?', 'Polar dissolves polar. Non-polar dissolves non-polar.')],
 7: [('Radius across a period?', 'It decreases.'), ('Radius down a group?', 'It increases.'), ('Most reactive in Group 1 of Li, Na, K?', 'Potassium.'), ('Most reactive halogen?', 'Fluorine.'), ('Cl₂ + 2KBr gives what?', '2KCl + Br₂'), ('Why are noble gases so unreactive?', 'They have full outer levels.')],
 8: [('How many entities in one mole?', '6.02 × 10²³'), ('Grams to moles?', 'Divide by M.'), ('Moles to molecules?', 'Multiply by 6.02 × 10²³.'), ('Molar mass of O₂?', '32 g mol⁻¹'), ('Moles in 22 g of CO₂?', '0.5 mol'), ('What does .5H₂O mean?', 'Five water molecules in each formula unit.')],
 9: [('°C to kelvin?', 'Add 273.'), ('Boyle’s law?', 'p₁V₁ = p₂V₂ at constant temperature.'), ('Charles’s law?', 'V₁/T₁ = V₂/T₂ at constant pressure, in kelvin.'), ('Volume of one mole at s.t.p.?', '22.4 L'), ('Units of V in pV = nRT?', 'm³'), ('What is diffusion?', 'Particles spreading out to fill the space.')],
 10: [('What is never lost in a reaction?', 'Mass. The atoms are only rearranged.'), ('What may you change to balance?', 'Only the numbers in front.'), ('Separate sand and water?', 'Filter it.'), ('% of an element?', 'Its mass ÷ molar mass × 100.'), ('Three steps in every sum?', 'To moles, use the ratio, back to grams.'), ('What is an empirical formula?', 'The simplest whole number ratio of atoms.')],
 11: [('Brønsted-Lowry acid?', 'A proton donor.'), ('Arrhenius base?', 'Gives OH⁻ in water.'), ('What is a strong acid?', 'One that dissociates completely.'), ('Acid and metal gives?', 'A salt and hydrogen.'), ('Acid and carbonate gives?', 'A salt, water and carbon dioxide.'), ('What is an alkali?', 'A base that dissolves in water.')],
 12: [('Moles in a solution?', 'cm³ × molarity ÷ 1000'), ('What is a standard solution?', 'One whose concentration is known exactly.'), ('Why is NaOH not a primary standard?', 'It absorbs water and CO₂ from the air.'), ('What do you rinse the flask with?', 'Deionised water only.'), ('When do two titres agree?', 'Within 0.1 cm³.'), ('Phenolphthalein in base?', 'Pink.')],
 13: [('First step in any titration sum?', 'Write the balanced equation.'), ('25 cm³ made up to 250 cm³: factor?', '10'), ('Molarity to g L⁻¹?', 'Multiply by the molar mass.'), ('g L⁻¹ to % w/v?', 'Divide by 10.'), ('What does x mean in .xH₂O?', 'Moles of water for each mole of salt.'), ('What does precise mean?', 'The results agree with each other.')],
 14: [('OIL RIG?', 'Oxidation is loss, reduction is gain, of electrons.'), ('What does rust need?', 'Oxygen and water.'), ('What happens to the oxidising agent?', 'It is reduced.'), ('What is galvanising?', 'Coating iron with zinc.'), ('Name a reducing bleach.', 'Sulfur dioxide.'), ('What is oxidised when gas burns?', 'The fuel.')],
 15: [('End point with KMnO₄?', 'The first lasting pale pink.'), ('Which acid do you add?', 'Dilute sulfuric acid.'), ('MnO₄⁻ to Fe²⁺?', '1 to 5.'), ('I₂ to S₂O₃²⁻?', '1 to 2.'), ('When do you add starch?', 'When the iodine is pale yellow.'), ('What is a brown solid a sign of?', 'Not enough acid. MnO₂ has formed.')],
 16: [('Moles of iron to grams?', 'Multiply by 56.'), ('25 cm³ out of 250 cm³: then what?', 'Multiply by 10.'), ('% error?', 'Error ÷ true value × 100.'), ('What does a random error do?', 'Scatters results both ways.'), ('How do you remove a systematic error?', 'Check and calibrate the equipment.'), ('What does anhydrous mean?', 'With no water of crystallisation.')],
 17: [('What is rate?', 'Change in concentration or amount per unit time.'), ('When is a reaction fastest?', 'Usually at the start.'), ('What must particles do to react?', 'Collide with enough energy, the right way round.'), ('Why is powder faster?', 'It has more surface area.'), ('What does a catalyst lower?', 'The activation energy.'), ('Are catalysts used up?', 'No.')],
 18: [('What is equal at equilibrium?', 'The forward and reverse rates.'), ('Le Châtelier’s principle?', 'The system shifts to relieve the stress.'), ('Heating favours which way?', 'The endothermic direction.'), ('Higher pressure favours which side?', 'The side with fewer gas molecules.'), ('What does a catalyst do to the position?', 'Nothing. It only gets there sooner.'), ('Catalyst in the Haber process?', 'Iron.')],
 19: [('What is pH?', '−log₁₀[H⁺]'), ('pH of pure water at 25 °C?', '7'), ('One pH step is how many times?', '10 times.'), ('Strong or concentrated: which is about dissociation?', 'Strong.'), ('Methyl orange in acid?', 'Red.'), ('Most accurate way to measure pH?', 'A pH meter or sensor.')],
 20: [('What does BOD measure?', 'Oxygen used by microorganisms in the water.'), ('What starts eutrophication?', 'Nitrates and phosphates.'), ('Why is chlorine added to water?', 'To kill microorganisms.'), ('What does flocculation do?', 'Makes small particles clump.'), ('Name three greenhouse gases.', 'Water vapour, CO₂ and CH₄.'), ('What makes the sea more acidic?', 'Dissolved CO₂.')],
 21: [('Sign of ΔH when heat is given out?', 'Negative.'), ('Breaking bonds: energy in or out?', 'In.'), ('Heat equation?', 'q = mcΔT'), ('Heat of combustion is for how much?', 'One mole, burned in excess oxygen.'), ('Strong acid with strong base?', 'About −57 kJ mol⁻¹.'), ('Why are school results too small?', 'Heat is lost to the air.')],
 22: [('What happens at the cathode?', 'Reduction, always.'), ('What crosses the salt bridge?', 'Ions.'), ('Mg and CuSO₄?', 'Mg displaces the copper.'), ('Which cell can you recharge?', 'A secondary cell.'), ('What does a hydrogen fuel cell give out?', 'Only water.'), ('What does electrolysis need?', 'Electricity from outside.')],
 23: [('Why does graphite conduct?', 'It has delocalised electrons that can move.'), ('General formula of alkanes?', 'CₙH₂ₙ₊₂'), ('What makes an alkene unsaturated?', 'A C=C double bond.'), ('Why do longer chains boil higher?', 'Stronger London dispersion forces.'), ('What are structural isomers?', 'Same molecular formula, different structure.'), ('Test for C=C?', 'Bromine water loses its colour.')],
 24: [('Which group is –CHO?', 'An aldehyde.'), ('Which group is –COOH?', 'A carboxylic acid.'), ('Why do alcohols boil higher than alkanes?', 'They have hydrogen bonds.'), ('What smells fruity?', 'Esters.'), ('Monomer of PVC?', 'Chloroethene.'), ('What is a secondary alcohol?', 'The C with –OH is joined to two other carbons.')],
 25: [('CH₄ + Cl₂ needs what?', 'Ultraviolet light.'), ('Ethanol to ethanal is what type?', 'Oxidation.'), ('Silver mirror means what?', 'An aldehyde is present.'), ('Acid and alcohol give what?', 'An ester and water.'), ('What is soap made from?', 'A fat and sodium hydroxide.'), ('What does a sharp melting point show?', 'The solid is pure.')],
 26: [('What is the theoretical yield?', 'The most product the equation allows.'), ('Percentage yield?', 'Actual ÷ theoretical × 100.'), ('First step in a yield sum?', 'Change grams to moles.'), ('Over 100%: what happened?', 'The product is wet or impure.'), ('Why is it rarely 100%?', 'Losses, side reactions, or it did not finish.'), ('Why does industry want high yields?', 'They save money and energy and make less waste.')]}
