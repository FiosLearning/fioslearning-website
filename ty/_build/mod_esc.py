from esc_lessons import LESSONS
ID = "escape"; FOLDER = "escape-room"; NUM = 7
MODNAME = "Module 7: Science Escape Room"; STORY = "Breakout"
SHEET_PHASES = ("Escape",)

FACTS = {
 1: "One of the first real-life escape room games was run in Kyoto, Japan, in 2007.",
 2: "Red cabbage changes colour because of pigments called anthocyanins, the same family of pigments that colour blueberries.",
 3: "Your body runs on electricity too: nerve signals are tiny electrical pulses.",
 4: "Euro banknotes have features that only show up under ultraviolet light, to help spot fakes.",
 5: "Honey is about 1.4 times as dense as water.",
 6: "Dmitri Mendeleev published his periodic table in 1869 and left gaps for elements nobody had discovered yet.",
 7: "Reflectors left on the Moon by Apollo astronauts still bounce laser beams back to Earth today.",
 8: "Pilots and astronauts train for emergencies in simulators: problems to solve against the clock, a lot like an escape room.",
 9: "Science Week runs in Ireland every November, with events all over the country.",
 10: "Solving puzzles uses the prefrontal cortex, the part of the brain at the front that plans and solves problems.",
}

PRINT_ONCE = ["Escape Log: 24 copies (students keep it for all ten lessons).", "Key tokens: 6 sheets (one per crew), cut out as earned.", "Code slips: about 2 sheets per lesson.", "Support pack: only the pages you need, when you need them."]
LOCKS = "Escape lock cards (escape-locks.pdf)"
PRINT = {
 1: [("Escape Log (escape-log.pdf)", "24", "One per student, kept all module. Print now."), ("Key tokens (key-tokens.pdf)", "6", "One sheet per crew; cut out keys as they're earned."),
     ("Cipher wheels (cipher-wheel.pdf)", "24", "Card is best. Cut out; join with a split pin."), ("Hazard symbol cards (hazard-cards.pdf)", "6 sets", "Colour if possible. Cut out."),
     (LOCKS + ", page 1", "6", "Cut into three lock cards; one set per crew in an envelope."), ("Code slips (code-slips.pdf)", "2 sheets", "Cut out."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), (LOCKS + ", page 2", "6", "One set per crew in an envelope."), ("Code slips (code-slips.pdf)", "2 sheets", ""), ("Support pack page 2", "As needed", "Colour chart: print in colour.")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), (LOCKS + ", pages 3 and 4", "6", "Page 4 is the circuit diagrams for Lock 1."), ("Code slips (code-slips.pdf)", "2 sheets", ""), ("Support pack page 3", "As needed", "")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), (LOCKS + ", page 5", "6", "Plus the secret message cards you prepare (see the lesson plan)."), ("Code slips (code-slips.pdf)", "2 sheets", ""), ("Support pack page 4", "As needed", "")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), (LOCKS + ", page 6", "6", ""), ("Code slips (code-slips.pdf)", "2 sheets", ""), ("Support pack page 5", "As needed", "")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), ("Periodic table cards (periodic-table.pdf)", "24", "Colour if possible."), (LOCKS + ", page 7", "6", ""), ("Code slips (code-slips.pdf)", "2 sheets", ""), ("Support pack page 6", "As needed", "")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), (LOCKS + ", pages 8 and 9", "6", "Page 9 is the mirror maze for Lock 3."), ("Code slips (code-slips.pdf)", "2 sheets", ""), ("Support pack page 7", "As needed", "")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", "Includes the room planner."), ("Support pack page 8", "As needed", "Ready-made story and puzzle ideas.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), ("Feedback slips (feedback-slips.pdf)", "2 sheets", "Cut out."), ("Support pack page 9", "As needed", "")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", ""), ("Feedback slips (feedback-slips.pdf)", "4 sheets", "For visitors."), ("Rubric (rubric.pdf)", "2", "Teacher and one helper."),
      ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""), ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Game master hint card.")],
}

KEYS = ["Escape the Lab", "Chemical Lock", "Circuit Breaker", "Invisible Ink", "Density Tower", "Element Cipher", "Light Lock", "Room Designer", "Playtester", "Escape Day"]

BOOKLET = dict(file="escape-log.pdf", kind="Escape log", title="Escape Log", sub="Breakout · keep this all module", blocks=[
 ("callout", "Welcome to Breakout", ["Every lesson ends in an escape: crack three science locks against the clock.", "Crack all three and your crew earns a key: stick it in below.", "In Lessons 8 to 10 your crew designs and runs its own escape room for younger students."]),
 ("table", ["Crew name", "", "Crew members", ""], [["My usual role", "", "Our crew motto", ""]], [.2, .3, .2, .3], 13),
 ("h", "Key tracker"), ("table", ["Lesson", "Key", "Earned? (stick or tick)", "Time to escape"], [[str(i + 1), b, "", ""] for i, b in enumerate(KEYS)], [.1, .3, .3, .3], 14),
 ("pagebreak",), ("h", "Codes I've learned"), ("table", ["Code", "How it works", "Example"], [["Caesar cipher", "", ""], ["A = 1, B = 2…", "", ""], ["Indicator colours", "", ""], ["Element symbols", "", ""], ["Mirror writing", "", ""]], [.25, .45, .3], 14),
 ("h", "Acids and alkalis at home (Lesson 2 homework)"), ("table", ["Product", "Acid or alkali?", "Clue on the label"], [["", "", ""]] * 3, [.35, .25, .4], 11),
 ("pagebreak",), ("h", "Puzzle ideas for our own room"), ("lines", 8), ("h", "What I learned about working in a team"), ("lines", 6)])

LOCK_PAGES = [
 ("Lesson 1: Escape the Lab", [
   "<b>LOCK 1</b><br/>A Caesar cipher with a shift of 3.<br/><br/><font size=16><b>VDIHWB  ILUVW</b></font><br/><br/>Decode the message.",
   "<b>LOCK 2</b><br/>A = 1, B = 2, C = 3…<br/><br/><font size=14><b>18 5 1 4 &nbsp; 20 8 5 &nbsp; 12 1 2 5 12</b></font><br/><br/>Decode the message.",
   "<b>LOCK 3</b><br/>Four bottles stand in a row, places 1 to 4 from the left: acid, water, alcohol, salt solution.<br/>• The acid is not at either end.<br/>• The water is directly to the right of the acid.<br/>• The alcohol and the salt solution are at the two ends.<br/>• The alcohol is on the left.<br/>Bottle codes: alcohol 1, acid 4, water 7, salt solution 9.<br/><b>The code is the bottle codes from left to right.</b>"], None),
 ("Lesson 2: The Chemical Lock", [
   "<b>LOCK 1</b><br/>Add 10 drops of indicator to tubes 1 to 4.<br/><br/>Write the tube numbers in this order:<br/>the acids (smaller number first), then the neutral tube, then the base.",
   "<b>LOCK 2</b><br/>Unscramble the word that means pH 7:<br/><br/><font size=18><b>L A T U R N E</b></font>",
   "<b>LOCK 3</b><br/>Put these in order from lowest pH to highest pH. Read the letters.<br/><br/>S: oven cleaner<br/>Y: pure water<br/>K: battery acid<br/>E: vinegar"], None),
 ("Lesson 3: Circuit Breaker", [
   "<b>LOCK 1</b><br/>Look at circuits A to E on the next page.<br/><br/>Each bulb has a letter. <b>Write the letters of the bulbs that light</b>, in order from circuit A to circuit E.",
   "<b>LOCK 2</b><br/>Which of these conduct electricity?<br/><br/>Copper (C) · Plastic (P) · Aluminium (A) · Wood (W) · Steel (S) · Glass (G) · Tin (T)<br/><br/>Write the letters of the conductors, in the order listed.",
   "<b>LOCK 3</b><br/>Three identical bulbs, one cell. One bulb is removed.<br/><br/>(a) In series, how many bulbs stay lit?<br/>(b) In parallel, how many stay lit?<br/><br/>Code: answer (a) then answer (b)."], ("circuits_lock", 1.0)),
 ("Lesson 4: Invisible Ink", [
   "<b>LOCK 1</b><br/>Card 1 looks blank.<br/><br/>Shine the UV torch on it.<br/>(Never shine it into anyone's eyes.)<br/><br/>Write the word.",
   "<b>LOCK 2</b><br/>Card 2 looks blank.<br/><br/>Heat it gently with the hairdryer (hot setting), or ask the teacher.<br/><br/>Write the word.",
   "<b>LOCK 3</b><br/>Card 3 looks blank.<br/><br/>Paint it lightly with red cabbage indicator.<br/><br/>Write the word."], None),
 ("Lesson 5: The Density Tower", [
   "<b>LOCK 1</b><br/>Your liquid bottles are labelled with letters.<br/><br/>Read the letters of the layers in your tower <b>from the bottom to the top</b>.",
   "<b>LOCK 2</b><br/>A block has a mass of 90 g and a volume of 60 cm³.<br/><br/>Calculate its density in g/cm³.<br/>(Density = mass ÷ volume)",
   "<b>LOCK 3</b><br/>Which of these float in water? Write their letters in the order listed.<br/><br/>B: gold · F: ice · X: steel · L: cork · Q: granite · O: pine wood · A: candle wax · Z: iron · T: polystyrene"], None),
 ("Lesson 6: Periodic Table Cipher", [
   "<b>LOCK 1</b><br/>Change each atomic number to its symbol and read the word.<br/><br/><font size=16><b>16 &nbsp; 15 &nbsp; 8 &nbsp; 8 &nbsp; 7 &nbsp; 16</b></font>",
   "<b>LOCK 2</b><br/>Find each element. The code is their atomic numbers, in order.<br/><br/>1. I am the lightest element.<br/>2. I am the gas you breathe in to stay alive.<br/>3. I join sodium to make table salt.",
   "<b>LOCK 3</b><br/>Change each symbol to its atomic number. The code is the numbers in order.<br/><br/><font size=18><b>Fe &nbsp; Cu &nbsp; Zn</b></font>"], None),
 ("Lesson 7: Light and Mirror Puzzles", [
   "<b>LOCK 1</b><br/>The message below is in mirror writing. Use a mirror to read it.<br/><br/>(See the picture under the cards.)",
   "<b>LOCK 2</b><br/>A ray hits a plane mirror. The angle between the ray and the normal is 35°.<br/><br/>(a) What is the angle of reflection?<br/>(b) What is the angle between the reflected ray and the mirror surface?<br/><br/>Code: (a) then (b).",
   "<b>LOCK 3</b><br/>A beam of light enters the maze on the next page.<br/><br/>Follow it through the mirrors. Which letter does it hit?"], ("mirror_text", 0.7)),
]

PRINTABLES = [
 dict(file="key-tokens.pdf", kind="Cut-out keys", title="Breakout keys", sub="One sheet per crew · cut out each key when it's earned", blocks=[("cutcards", ["<font size=9>KEY %d</font><br/><font size=14><b>%s</b></font>" % (i + 1, b) for i, b in enumerate(KEYS)], 2, 36)]),
 dict(file="code-slips.pdf", kind="Cut-out slips", title="Code slips", sub="One per crew per lesson · show the teacher to check your codes", blocks=[("cutcards", ["<b>Crew:</b> ____________ &nbsp; <b>Lesson:</b> ____<br/><br/><b>Lock 1:</b> ______________________<br/><br/><b>Lock 2:</b> ______________________<br/><br/><b>Lock 3:</b> ______________________<br/><br/><b>Time:</b> ______ &nbsp;&nbsp; Teacher ✓ ____"] * 6, 2, 62)]),
 dict(file="cipher-wheel.pdf", kind="Cut-out", title="Cipher wheel", sub="Lesson 1 · cut out both wheels · put the small wheel on top and pin through the centres", blocks=[("img", "cipher_wheel", 0.95)]),
 dict(file="hazard-cards.pdf", kind="Cut-out cards", title="Hazard symbol cards", sub="Lesson 1 · cut out · match each symbol to its meaning", blocks=[("img", "hazard_symbols", 1.0), ("cutcards", ["<b>Catches fire easily.</b> Keep away from flames and heat.", "<b>Burns or destroys skin, eyes and metals.</b> Wear eye protection and gloves.", "<b>Can poison or kill</b> if swallowed, breathed in or absorbed. Avoid contact.",
   "<b>Can irritate skin and eyes, or harm health.</b> Avoid contact; wash hands.", "<b>Makes other substances burn more fiercely.</b> Keep away from flammable substances."], 2, 24),
   ("small", "Answers: flame = catches fire easily (flammable); test tubes over hand and metal = corrosive; skull = toxic; exclamation mark = harmful or irritant; flame over circle = oxidising. Symbols are simplified drawings for classroom use.")]),
 dict(file="periodic-table.pdf", kind="Reference card", title="Periodic table: elements 1 to 36", sub="Lesson 6 · keep it for the escape", blocks=[("img", "periodic_table_print", 0.47), ("small", "Turn the page sideways to read the table.")]),
 dict(file="escape-locks.pdf", kind="Lock cards", title="Escape lock cards", sub="Cut out each lesson's three cards · one set per crew, sealed in an envelope", blocks=[]),
 dict(file="feedback-slips.pdf", kind="Cut-out slips", title="Feedback slips", sub="Lessons 9 and 10 · one per player per room", blocks=[("cutcards", ["<b>Room:</b> ____________________<br/><br/><b>Did you escape?</b> Yes / No &nbsp; <b>Time:</b> ______<br/><br/><b>Best puzzle:</b> ______________________<br/><br/><b>One thing to improve:</b><br/>__________________________________<br/><br/><b>Score out of 5 (circle):</b> 1  2  3  4  5"] * 6, 2, 62)]),
]

def _lock_blocks():
    b = []
    for i, (h, cards, image) in enumerate(LOCK_PAGES):
        if i: b.append(("pagebreak",))
        b += [("h", h), ("cutcards", cards, 1, 46)]
        if image and image[0] == "mirror_text": b += [("img", "mirror_text", 0.7)]
        if image:
            b += [("pagebreak",), ("h", h + ": " + ("circuits A to E (Lock 1)" if image[0] == "circuits_lock" else "mirror maze (Lock 3)")), ("img", "circuits_lock" if image[0] == "circuits_lock" else "mirror_maze", 1.0)]
    return b
PRINTABLES[5]["blocks"] = _lock_blocks()

SUPPORT = [
 ("cipher help", [("img", "cipher", 0.9), ("table", ["Normal", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M"], [["Shift 3", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P"]], [.16] + [.0646] * 13, 9),
  ("table", ["Normal", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"], [["Shift 3", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "A", "B", "C"]], [.16] + [.0646] * 13, 9), ("p", "To decode, find the coded letter on the bottom row and read the letter above it.")]),
 ("indicator colour chart", [("img", "ph_scale", 1.0), ("table", ["Colour with red cabbage", "Means"], [["Red", "Strong acid"], ["Pink", "Weak acid"], ["Purple", "Neutral"], ["Blue or blue-green", "Weak base"], ["Green", "Stronger base"], ["Yellow", "Strong base"]], [.5, .5], 9)]),
 ("circuit symbols and rules", [("img", "circuits", 0.9), ("callout", "Rules", ["A bulb lights only if there is a complete loop through it back to the cell.", "An open switch or a gap breaks the loop.", "Series: one loop. Parallel: separate branches."])]),
 ("invisible ink method cards", [("steps", [("Heat", "Write with lemon juice. Let it dry. Heat gently with a hairdryer.", "The writing turns brown."), ("UV", "Write with a UV pen. Shine a UV torch on it.", "Never into eyes."), ("Chemical", "Write with baking soda solution. Let it dry. Paint lightly with red cabbage indicator.", "The writing turns blue-green.")])]),
 ("density calculation frame", [("callout", "Worked example", ["A stone: mass 60 g, volume 20 cm³.", "Density = mass ÷ volume = 60 ÷ 20 = 3 g/cm³.", "3 is more than 1 (water), so it sinks."]), ("table", ["Object or liquid", "Mass (g)", "Volume (cm³)", "Density = mass ÷ volume", "Float or sink in water?"], [["", "", "", "", ""]] * 4, [.25, .15, .15, .25, .2], 14)]),
 ("common elements list", [("table", ["Element", "Symbol", "Atomic number"], [["Hydrogen", "H", "1"], ["Helium", "He", "2"], ["Carbon", "C", "6"], ["Nitrogen", "N", "7"], ["Oxygen", "O", "8"], ["Sodium", "Na", "11"], ["Magnesium", "Mg", "12"], ["Aluminium", "Al", "13"], ["Phosphorus", "P", "15"], ["Sulfur", "S", "16"], ["Chlorine", "Cl", "17"], ["Potassium", "K", "19"], ["Calcium", "Ca", "20"], ["Iron", "Fe", "26"], ["Copper", "Cu", "29"], ["Zinc", "Zn", "30"]], [.4, .3, .3], 7)]),
 ("reflection sheet", [("img", "reflection", 0.85), ("p", "Measure both angles from the normal (the dashed line), not from the mirror."), ("table", ["Angle of incidence (°)", "Angle of reflection (°)"], [["20", ""], ["30", ""], ["40", ""], ["50", ""], ["60", ""]], [.5, .5], 9)]),
 ("ready-made room story and puzzle ideas", [("callout", "Story: The Sealed Lab", ["A scientist has locked the lab after an experiment went wrong. The antidote formula is in a locked box. Players have 15 minutes to find the code."]),
  ("table", ["Puzzle type", "Science", "Example"], [["Cipher message", "Lab safety", "A Caesar-shifted safety rule gives the next clue"], ["Colour code", "Acids and bases", "Indicator colours in numbered cups give digits"], ["Element code", "Periodic table", "Atomic numbers spell a word"], ["Hidden ink", "Chemical change or UV", "A blank card reveals a number"], ["Mirror message", "Reflection", "Mirror writing gives the final code"]], [.25, .25, .5], 12)]),
 ("feedback sentence starters", [("bullets", ["The best part of your room was … because …", "Puzzle __ was confusing because …", "Puzzle __ could have two answers: … and …", "You could make it clearer by …", "It took us about __ minutes. It felt too easy / too hard / about right because …"])]),
 ("game master hint card", [("table", ["Hint level", "When to give it", "Example"], [["1: Nudge", "Stuck for 2 minutes", "Have you looked at every card?"], ["2: Pointer", "Stuck for 4 minutes", "The colours might mean numbers…"], ["3: Near answer", "Stuck for 6 minutes", "Red means acid. Which tubes went red?"]], [.2, .3, .5], 14),
  ("callout", "Debrief script", ["Well done for escaping (or getting so far)!", "Puzzle 1 used … science. It worked because …", "What was your favourite puzzle?", "Please fill in a feedback slip."])]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Lessons 1 to 7 end in a 10-minute escape: three lock cards that need the science just learned. Crews then design, build and run their own escape room for younger students.",
 engage=["Every lesson ends with a race against the clock: three locks, one key.", "The science is the key to escaping, so students have a reason to pay attention in the first 40 minutes.",
         "Hands-on practicals every lesson: indicators, circuits, invisible inks, density towers, mirrors.", "Designing and running a room for first years gives a real audience and real responsibility."],
 dims=[["Being a Learner", "Practical investigations and applying science to puzzles."], ["Personal Growth", "Teamwork, roles and working under pressure."],
       ["Civic and Community Engagement", "Running an escape room for first-year students (Lessons 8 to 10)."], ["Career Exploration", "Game design, science communication and science careers (Lesson 9)."]],
 scheme=[k + (": crack three locks" if i < 7 else "") for i, k in enumerate(KEYS)],
 running=["Form crews of four in Lesson 1 and keep them all module.", "Padlocks are optional. Crews write their answers on a code slip and show the teacher. If you have combination padlocks and boxes, set them to each lesson's codes.",
          "Answers to every lock are in the answer key. Keep the lock cards sealed until the Escape phase.", "Lesson 2 needs red cabbage indicator: make it the day before and keep it in a fridge; it's used again in Lesson 4.",
          "Lesson 4 needs secret message cards prepared at least an hour before the lesson.", "Book a first-year class (or another class) for Lesson 10 when you start the module."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the escape room the crew designs and runs, assessed with the rubric and visitor feedback.", "Portfolio: the Escape Log and the reflection sheet are both suitable for the TY portfolio."],
 check=["Hazard symbols in the cards are simplified drawings for recognition, not official artwork.", "Red cabbage colours vary with the cabbage and the water: test your indicator first.", "Washing soda solution is an irritant: safety glasses on."])

KEY_INTRO = [("h", "Escape lock answers"), ("table", ["Lesson", "Lock 1", "Lock 2", "Lock 3"], [
  ["1", "SAFETY FIRST", "READ THE LABEL", "1479 (alcohol, acid, water, salt solution)"],
  ["2", "3412 (if tubes are set up as in the lesson plan: 1 water, 2 baking soda, 3 vinegar, 4 lemon juice)", "NEUTRAL", "KEYS (battery acid, vinegar, water, oven cleaner)"],
  ["3", "OHM (circuits A, C and E light)", "CAST (copper, aluminium, steel, tin)", "0 then 2 (02)"],
  ["4", "GLOW (UV)", "HEAT (lemon juice)", "BASE (baking soda)"],
  ["5", "SINK (honey S, washing-up liquid I, water N, oil K)", "1.5 g/cm³", "FLOAT (ice, cork, pine wood, candle wax, polystyrene)"],
  ["6", "SPOONS (S P O O N S)", "1, 8, 17 (hydrogen, oxygen, chlorine)", "26 29 30"],
  ["7", "MIRROR IMAGE", "35 then 55 (3555)", "P (two reflections)"]], [.1, .3, .3, .3], 0),
 ("p", "Lesson 1 practice messages: SCIENCE and GOGGLES.")]

SHOP = [("Split pins (for cipher wheels)", "30"), ("Envelopes", "60"), ("Combination padlocks and small lockable boxes (optional)", "6"), ("Red cabbage", "1"), ("Test tubes, racks and droppers", "6 sets"),
        ("Lemon juice, white vinegar, baking soda, washing soda", "1 each"), ("Safety glasses", "24"), ("Circuit kits: cells, bulbs, holders, switches, leads", "6"), ("Test materials (copper wire, foil, steel clips, tin, wood, glass, plastic)", "6 sets"),
        ("UV invisible-ink pens and UV torches", "6 each"), ("Hairdryers", "2"), ("Cotton buds, paintbrushes", "1 pack each"), ("Tall clear glasses or 100 ml measuring cylinders", "6"),
        ("Honey, washing-up liquid, vegetable oil, food colouring", "1 each"), ("Electronic balances", "3"), ("Grapes, corks, plastic beads, coins, candle pieces", "6 sets"),
        ("Ray boxes or narrow-beam torches", "6"), ("Plane mirrors with holders, small hand mirrors", "18"), ("Protractors and rulers", "12"), ("Card, markers, small boxes", "As needed")]
SAFETY_GENERAL = ["Safety glasses whenever indicator, washing soda or other liquids are used.", "Red cabbage indicator: the teacher handles just-boiled water.", "Circuits: low voltage cells only, never the mains.",
                  "UV torches: never into eyes. Hairdryers and irons: hot; the teacher uses any iron.", "Density tower: wipe up oil and washing-up liquid spills at once; check for honey allergies.",
                  "Ray boxes get hot; handle mirrors carefully.", "Escape Day: only approved, safe materials for visitors."]
RUBRIC_INTRO = "Lessons 8 to 10: the crew's own escape room. Score on Escape Day; add visitor feedback when giving comments."
RUBRIC = [["Science", "No science in puzzles", "Some puzzles use science", "Every puzzle uses correct science", "Science is accurate, varied and explained in the debrief"],
          ["Puzzle design", "Puzzles unclear or unsolvable", "Some puzzles fair", "All puzzles fair with one answer", "Puzzles link in a clever chain with a satisfying final code"],
          ["Story and presentation", "No story", "Basic story", "Clear story and tidy materials", "Engaging story; materials look great"],
          ["Running the room", "Disorganised", "Mostly runs", "Runs on time with useful hints", "Smooth, well-timed, excellent hints and debrief"],
          ["Teamwork and safety", "One person does everything", "Most of the crew involved", "Everyone has a role; safe set-up", "Excellent teamwork; safety well managed"]]
REFLECT = [("Being a Learner", ["Which lock was hardest to crack, and what science did it use?", "What science from this module will you remember?"]), ("Personal Growth", ["What role did you play in your crew, and how did you help?"]),
           ("Civic and Community Engagement", ["How did running a room for younger students go? What did they enjoy?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I worked well with my crew", "I stayed calm under time pressure", "I used the science accurately", "I helped run our room for visitors"]
CERT = dict(title="Breakout Champion", lines=["cracked science locks across ten rooms, from ciphers and indicators to circuits and mirrors,", "and designed and ran a science escape room for younger students."], badge=["YOU", "ESCAPED"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run Breakout"],
          ["escape-log.pdf", "Escape Log (students)", "Student booklet for all ten lessons: key tracker, codes and room ideas"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each lesson"], ["answer-key.pdf", "Answer key", "Model answers and every lock code"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"], ["escape-locks.pdf", "Escape lock cards", "Three locks for each of Lessons 1 to 7"],
          ["key-tokens.pdf", "Keys", "Ten cut-out keys per crew"], ["code-slips.pdf", "Code slips", "For checking codes each lesson"], ["cipher-wheel.pdf", "Cipher wheel", "Lesson 1"],
          ["hazard-cards.pdf", "Hazard symbol cards", "Lesson 1"], ["periodic-table.pdf", "Periodic table card", "Lesson 6"], ["feedback-slips.pdf", "Feedback slips", "Lessons 9 and 10"],
          ["rubric.pdf", "Rubric", "Escape room design and Escape Day"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Breakout Champion"]]

THEME = dict(colors=dict(bg="#140D14", card="#2A1A2A", y="#FFC300", y2="#E5AE00", w="#F7F3EE", mute="#A898A8", r="#E63946", t="#2EC4B6", k="#140D14"),
 words=dict(bgpat="esc_bg.png", bgpat2="esc_bg2.png", banner="esc_banner.png", prefix="esc_", tag="BREAKOUT  ·  ROOM %02d", ep="ROOM %02d OF 10",
  series="SCIENCE ESCAPE ROOM   ·   BREAKOUT   ·   FIOS LEARNING TY SCIENCE", mission="YOUR OBJECTIVE", starter="THE CLOCK IS TICKING", tps="THINK · PAIR · SHARE",
  polaroid="EVIDENCE", lab="LAB", safe="SAFETY", case_prefixes=["escape"], case_stamp="UNLOCKED", note1="#FFC300", note2="#FFE49A",
  factfoot="ROOM %02d  ·  CLUE", factink="#5A4500", before="BEFORE YOU ESCAPE", next="NEXT ROOM", close_big="YOU ESCAPED",
  close_text="Ten rooms, ten keys. Add your Escape Log and reflection to your TY portfolio.", close_stamp="ALL KEYS",
  lab_prefixes=["lab", "build"], remind="Remind students to bring their Escape Log.", final_note="Read out visitor feedback, count keys, then hand out certificates.", case_phases=["Escape"]))
