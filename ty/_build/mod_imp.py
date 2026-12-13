from imp_lessons import LESSONS
ID = "impossible"; FOLDER = "impossible"; NUM = 4
MODNAME = "Module 4: Science of the Impossible"; STORY = "The Impossible Files"
SHEET_PHASES = ("Verdict",)

FACTS = {
 1: "The record for folding a single piece of paper in half is 12 times, set by student Britney Gallivan in 2002 using a very long, thin sheet.",
 2: "Glass frogs have see-through skin on their bellies: you can watch their hearts beating.",
 3: "Shanghai's maglev train, which floats above its track, has carried passengers at up to 431 km/h.",
 4: "You can't be 'sucked under' by quicksand: your body is less dense than it, so you'd sink only part of the way.",
 5: "Astronauts on the International Space Station age very slightly slower than us: a few thousandths of a second over six months.",
 6: "A falling cat reaches a top speed of roughly 100 km/h; a falling person, roughly 200 km/h. Air resistance makes the difference.",
 7: "You can boil water in a paper cup over a flame: the water keeps the paper too cool to catch fire.",
 8: "In Bertram Forer's 1949 experiment, students rated a 'personal' reading 4.3 out of 5 for accuracy. Everyone had the same reading.",
 9: "Physicist Robert Matthews won an Ig Nobel Prize in 1996 for explaining why toast tends to land butter-side down.",
 10: "The Wright brothers' first powered flight in 1903, once thought impossible, lasted just 12 seconds.",
}

PRINT_ONCE = ["Impossible Files booklet: 24 copies (students keep it for all ten lessons).", "Verdict cards: 6 sets (one per team), reused every lesson.", "Impossibility Board poster: 1 copy for the wall."]
PRINT = {
 1: [("Impossible Files booklet (impossible-files.pdf)", "24", "One per student, kept all module. Print now."), ("Verdict cards (verdict-cards.pdf)", "6 sets", "Cut out. One set per team; keep all module."),
     ("Impossibility Board poster (impossibility-board.pdf)", "1", "Put on the wall; update after each lesson."), ("Hint cards (hint-cards.pdf)", "6", "Postcard cutting pattern; give only to teams who are stuck."),
     ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "Pattern and sentence starters.")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), ("Support pack page 2", "As needed", "Refraction diagram to label.")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), ("Support pack page 3", "As needed", "Magnet poles diagram.")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), ("Support pack page 4", "As needed", "Tick-box results table.")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), ("Support pack page 5", "As needed", "Calculations set out.")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", "Includes the graph."), ("Support pack page 6", "As needed", "Results table and axes.")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), ("Support pack page 7", "As needed", "Fire triangle and prediction tick table.")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", ""), ("Personality reading (personality-reading.pdf)", "24", "Everyone gets the same sheet. Hand out face down or in envelopes."), ("Support pack page 8", "As needed", "1089 trick worked example.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), ("Support pack page 9", "As needed", "Tally chart.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the pitch planner."), ("Rubric (rubric.pdf)", "3", "One per panel member."), ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""),
      ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Pitch frame.")],
}

CLAIMS = ["You can step through a postcard", "You can make glass invisible", "Objects can float in mid-air with no strings", "You could walk across a liquid", "Time travel is possible",
          "A hero could jump off a building and land safely", "You can hold paper in a flame without it burning", "Mind reading is real", "Toast always lands butter-side down", "Our impossible invention could work"]
READING = ["You get on well with most people, but only a few really know the real you.", "You can be hard on yourself when something goes wrong, even if no one else notices.",
           "You have abilities you haven't fully shown yet, and you know you could do more if you were really interested.", "You enjoy a bit of variety; doing the same thing every day makes you restless.",
           "Sometimes you're the life of the group, and other times you'd rather be on your own.", "You like to make up your own mind rather than just following what others say.",
           "You sometimes wonder whether you've made the right choice, even after you've decided.", "You have a few big ambitions that you don't talk about much."]

BOOKLET = dict(file="impossible-files.pdf", kind="Case files", title="The Impossible Files", sub="Science of the Impossible · keep this all module", blocks=[
 ("callout", "Your mission", ["Every lesson brings a new 'impossible' claim.", "You test it, collect evidence and stamp a verdict: BUSTED, PLAUSIBLE or CONFIRMED.", "In Lesson 10 you pitch an impossible invention of your own."]),
 ("h", "How to give a verdict"), ("table", ["Verdict", "Means", "You need"], [["BUSTED", "The claim is false", "Evidence that it doesn't work"], ["PLAUSIBLE", "It could work, but isn't proven", "Evidence it's possible, but not enough to be sure"], ["CONFIRMED", "The claim is true", "Repeated, reliable evidence that it works"]], [.2, .35, .45]),
 ("h", "My verdict tracker"), ("table", ["File", "Claim", "My verdict", "Best piece of evidence"], [[str(i + 1), c, "", ""] for i, c in enumerate(CLAIMS)], [.07, .38, .17, .38], 13),
 ("pagebreak",), ("h", "The weirdest thing I learned"), ("lines", 4), ("h", "Ideas for my impossible invention"), ("lines", 8), ("h", "Questions I still have"), ("lines", 5)])

PRINTABLES = [
 dict(file="verdict-cards.pdf", kind="Cut-out cards", title="Verdict cards", sub="One set per team · hold up to give your verdict", blocks=[("cutcards", ["<font size=34><b>BUSTED</b></font>", "<font size=30><b>PLAUSIBLE</b></font>", "<font size=28><b>CONFIRMED</b></font>"], 1, 70)]),
 dict(file="impossibility-board.pdf", kind="Poster", title="The Impossibility Board", sub="Wall poster · write each team's verdict after every lesson", land=True, blocks=[
   ("table", ["File", "Claim", "Team 1", "Team 2", "Team 3", "Team 4", "Team 5", "Team 6"], [[str(i + 1), c, "", "", "", "", "", ""] for i, c in enumerate(CLAIMS)], [.05, .35] + [.1] * 6, 12)]),
 dict(file="hint-cards.pdf", kind="Hint card", title="Postcard hint card", sub="Lesson 1 · give only to teams who are stuck", blocks=[("img", "postcard", 0.85), ("bullets", ["Fold the card in half lengthways.", "Cut along the solid lines, alternating from the fold and from the open edge. Don't cut all the way across.", "Cut along the fold, except for the two end strips.", "Open it out gently into a big loop."])]),
 dict(file="personality-reading.pdf", kind="Experiment sheet", title="Your personality profile", sub="Lesson 8 · fill in the questionnaire, then read your profile", blocks=[
   ("h", "Questionnaire"), ("table", ["Question", "Your answer"], [["Your favourite colour", ""], ["Morning person or night person?", ""], ["One word to describe yourself", ""], ["Your favourite subject", ""]], [.5, .5], 11),
   ("h", "Your personalised profile"), ("p", "Based on your answers, our analysis suggests:"), ("bullets", READING),
   ("h", "How accurate is your profile?"), ("p", "Circle a number: 0 (not like me at all) &nbsp; 1 &nbsp; 2 &nbsp; 3 &nbsp; 4 &nbsp; 5 (exactly like me)")]),
]

SUPPORT = [
 ("pattern and sentence starters", [("img", "postcard", 0.75), ("callout", "Verdict sentence starters", ["Our verdict is … because when we tested it …", "This evidence shows that …", "We would need more evidence about … to be sure."])]),
 ("refraction diagram to label", [("img", "refraction", 0.75), ("table", ["Label", "Meaning"], [["Air", "Light travels fastest here"], ["Water or glass", "Light slows down here"], ["Boundary", "Where the light changes direction (refracts)"]], [.3, .7])]),
 ("magnet poles diagram", [("img", "magnets", 0.8), ("callout", "Remember", ["N and S: attract (pull together)", "N and N, or S and S: repel (push apart)"])]),
 ("tick-box results table", [("table", ["Recipe", "Slow finger: solid / liquid?", "Quick tap: solid / liquid?", "Marble: bounce / sink?", "Squeeze: solid / liquid?"], [["1 : 1", "☐ S  ☐ L", "☐ S  ☐ L", "☐ B  ☐ S", "☐ S  ☐ L"], ["1.5 : 1", "☐ S  ☐ L", "☐ S  ☐ L", "☐ B  ☐ S", "☐ S  ☐ L"], ["2 : 1", "☐ S  ☐ L", "☐ S  ☐ L", "☐ B  ☐ S", "☐ S  ☐ L"]], [.16, .21, .21, .21, .21], 16)]),
 ("calculations set out", [("table", ["Object", "Distance (km)", "÷ 300,000 =", "Time"], [["Moon", "384,000", "384,000 ÷ 300,000 =", "_____ seconds"], ["Sun", "150,000,000", "150,000,000 ÷ 300,000 =", "_____ seconds = _____ minutes (÷ 60)"], ["Mars (closest)", "56,000,000", "56,000,000 ÷ 300,000 =", "_____ seconds = _____ minutes"]], [.17, .2, .33, .3], 16)]),
 ("results table and axes", [("table", ["Cases", "Time 1", "Time 2", "Time 3", "Total", "Average = total ÷ 3"], [["Example", "1.2", "1.4", "1.3", "3.9", "3.9 ÷ 3 = 1.3 s"]] + [[str(i), "", "", "", "", ""] for i in range(1, 6)], [.1, .12, .12, .12, .14, .4], 11), ("axes", "Number of cases", "Average fall time (s)", 0, 5, 1, 0, 2.0, 0.25, 240)]),
 ("fire triangle and predictions", [("img", "firetriangle", 0.55), ("table", ["Demonstration", "Will it burn or pop?", "What happened"], [["Paper cup of water", "☐ Yes  ☐ No", ""], ["Air balloon", "☐ Yes  ☐ No", ""], ["Water balloon", "☐ Yes  ☐ No", ""], ["Carbon dioxide over candles", "☐ Out  ☐ Stay lit", ""]], [.35, .25, .4], 14)]),
 ("1089 trick worked example", [("steps", [("Pick a number", "Example: 742 (first digit at least 2 more than the last)", ""), ("Reverse it", "247", ""), ("Subtract", "742 − 247 = 495", "The middle digit is always 9"), ("Reverse the answer", "594", ""), ("Add", "495 + 594 = 1089", "Always 1089!")])]),
 ("tally chart", [("table", ["Surface", "Butter UP (tally)", "Butter DOWN (tally)", "Total down out of 20"], [["Desk", "", "", ""], ["Higher surface", "", "", ""]], [.2, .3, .3, .2], 30), ("p", "Probability of butter down = number down ÷ 20. Example: 14 ÷ 20 = 0.7")]),
 ("pitch frame", [("table", ["Part", "Sentence starter"], [["Hook", "Imagine a world where …"], ["Problem", "Right now, people struggle with …"], ["Science", "Our invention works using … which we saw in Lesson …"], ["Honesty", "What we can't do yet is … because …"], ["Ask", "Back our invention because …"]], [.2, .8], 18)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Every lesson opens an 'Impossible File': a claim that teams test and then judge as busted, plausible or confirmed.",
 engage=["Every lesson starts with something that seems impossible, and students find out the truth by doing it themselves.", "Verdict cards and the Impossibility Board give every lesson a dramatic ending and a reason to argue with evidence.",
         "Hands-on and surprising: vanishing glass, floating magnets, oobleck, fire demos, a personality experiment, toast drops.", "It builds critical thinking about claims students meet online and in adverts."],
 dims=[["Being a Learner", "A claim, a test and evidence in every lesson; fair tests, repeats and data."], ["Civic and Community Engagement", "Fire safety at home (Lesson 7); critical thinking about mind-reading, horoscopes and online claims (Lesson 8)."],
       ["Career Exploration", "Research, engineering, science communication and lab careers (Lesson 9)."], ["Personal Growth", "Creative thinking and pitching an invention to a panel (Lesson 10)."]],
 scheme=["Three impossible claims", "Make glass invisible", "Float with no strings", "Walk on a liquid", "Time travel", "Superhero landing", "Paper in a flame", "Mind reading", "Toast always lands butter-down", "Our invention could work"],
 running=["Give out the Impossible Files booklets and verdict cards in Lesson 1; collect them at the end of each lesson if they might go missing.", "Put the Impossibility Board poster on the wall and record every team's verdict after each lesson.",
          "Insist every verdict has a piece of evidence. 'Plausible' is a good answer when the evidence isn't conclusive.", "Lesson 7: every flame is a teacher demonstration. Check your school's rules for flames in classrooms.",
          "Lesson 8 involves a mild deception (everyone gets the same 'personal' reading). Debrief the whole class straight away.", "Lesson 10 works well with a visiting panel of two or three teachers or senior students."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Lesson 10 invention pitch, assessed with the rubric.", "Portfolio: the Impossible Files booklet and the reflection sheet are both suitable for the TY portfolio."],
 check=["Lesson 7 uses open flames: teacher demonstrations only, with a fire blanket and extinguisher to hand.", "Lesson 8's personality reading involves a mild deception that must be followed by an immediate debrief.", "Oobleck (Lesson 4) must go in the bin, not down the sink."])

KEY_INTRO = [("h", "Expected verdicts"), ("table", ["File", "Claim", "Likely verdict"], [["1", "Step through a postcard", "Confirmed"], ["1", "Lift ice with string", "Confirmed"], ["1", "Fold paper more than 7 times", "Plausible (very hard with A4; possible with big, thin paper)"], ["2", "Make glass invisible", "Confirmed (Pyrex in oil, almost)"], ["3", "Float with no strings", "Confirmed (magnets, air)"],
   ["4", "Walk on a liquid", "Confirmed, if you keep moving"], ["5", "Time travel", "Into the future: confirmed (tiny amounts). Into the past: busted (no evidence)"], ["6", "Hero landing", "Busted"], ["7", "Paper in a flame", "Confirmed (with water inside)"], ["8", "Mind reading", "Scanners: plausible, limited. Mentalists: busted"], ["9", "Toast always butter-down", "Plausible from table height; not 'always'"]], [.08, .4, .52]),
 ("small", "Accept any verdict that is supported by the team's own evidence.")]

SHOP = [("Postcards or index cards", "1 pack"), ("Scissors", "12"), ("Salt", "1 bag"), ("String", "1 ball"), ("Pyrex or borosilicate test tubes or small beakers", "12"), ("Vegetable oil or glycerine", "2 litres"), ("Clear plastic cups", "50"),
        ("Ring magnets", "24"), ("Hairdryers (cool setting)", "2"), ("Ping-pong balls", "6"), ("Cornflour", "2 kg"), ("Marbles", "12"), ("Bowls and trays", "18"), ("Paper cake cases", "120"), ("Stopwatches", "12"),
        ("Metre sticks", "6"), ("Calculators", "12"), ("Tealights, balloons, paper cups, baking soda, vinegar, jug (teacher demos)", "1 set"), ("Thick card and stickers ('toast')", "12"), ("Newspaper, paper towels, aprons", "As needed")]
SAFETY_GENERAL = ["Lesson 7: all flames are teacher demonstrations; students stay at least 2 m back; fire blanket and extinguisher to hand.", "Lesson 2: handle glass carefully; oil spills are slippery; oil and oobleck must not go down the sink.",
                  "Lesson 3: strong magnets can pinch; keep them away from phones, cards and anyone with a pacemaker. Hairdryers on cool only.", "Lesson 6: no climbing on furniture to drop cake cases.",
                  "Lesson 8: debrief the personality experiment immediately and positively.", "No food is eaten in any lesson."]
RUBRIC_INTRO = "Lesson 10 Invention Den pitches. Panel members score each team; the highest total wins."
RUBRIC = [["Real science", "No science used", "Names one idea", "Explains two pieces of science correctly", "Explains the science clearly, linked to the module"],
          ["Honesty and feasibility", "Claims it all works", "Mentions a limitation", "Clear on what's possible now and what isn't", "Thoughtful about limits and how they might be solved"],
          ["Creativity", "Copies an existing idea", "Some original thinking", "Original and interesting", "Surprising, clever and well thought out"],
          ["Persuasion", "Hard to follow", "Mostly clear", "Clear and convincing", "Confident, engaging, strong ask"],
          ["Answering questions", "No answer", "Partly answers", "Answers clearly", "Answers clearly with evidence"]]
REFLECT = [("Being a Learner", ["Which 'impossible' file surprised you most, and why?", "How has this module changed how you judge claims online or in adverts?"]), ("Personal Growth", ["How did you contribute to your team's invention pitch?"]),
           ("Career Exploration", ["Which science career from Lesson 9 interests you most?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I backed every verdict with evidence", "I took part in the experiments", "I kept an open mind", "I worked well with my team"]
CERT = dict(title="Impossible Files Investigator", lines=["tested ten impossible claims with evidence, from vanishing glass and floating magnets to time travel,", "and pitched an impossible invention to the panel."], badge=["FILES", "CLOSED"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run the Impossible Files"],
          ["impossible-files.pdf", "Impossible Files booklet (students)", "Student booklet for all ten lessons: verdict tracker and invention ideas"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety and wellbeing notes", "Hazards and control measures for each lesson"], ["answer-key.pdf", "Answer key", "Model answers and expected verdicts"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"], ["verdict-cards.pdf", "Verdict cards", "BUSTED, PLAUSIBLE, CONFIRMED cards for every team"],
          ["impossibility-board.pdf", "Impossibility Board poster", "Wall poster for every team's verdicts"], ["hint-cards.pdf", "Postcard hint card", "Lesson 1 cutting pattern"],
          ["personality-reading.pdf", "Personality reading", "Lesson 8 experiment sheet"], ["rubric.pdf", "Rubric", "Lesson 10 invention pitches"],
          ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Impossible Files Investigator"]]

THEME = dict(colors=dict(bg="#160F29", card="#2A1F45", y="#FFB703", y2="#F29E00", w="#FFF8E7", mute="#A99BC9", r="#FB5607", t="#8E5CF7", k="#160F29"),
 words=dict(bgpat="imp_bg.png", bgpat2="imp_bg2.png", banner="imp_banner.png", prefix="imp_", tag="IMPOSSIBLE FILE  ·  No. %02d", ep="FILE %02d OF 10",
  series="SCIENCE OF THE IMPOSSIBLE   ·   THE IMPOSSIBLE FILES   ·   FIOS LEARNING TY SCIENCE", mission="MISSION", starter="IMPOSSIBLE?", tps="THINK · PAIR · SHARE",
  polaroid="FILE PHOTO", lab="EXPERIMENT", safe="STAY SAFE", case_prefixes=["verdict"], case_stamp="VERDICT", note1="#FFB703", note2="#FFD670",
  factfoot="IMPOSSIBLE FILE No. %02d  ·  WEIRD BUT TRUE", factink="#4A2A00", before="BEFORE YOU GO", next="NEXT IMPOSSIBLE FILE", close_big="FILES CLOSED",
  close_text="You've tested the impossible. Add your Impossible Files booklet and reflection to your TY portfolio.", close_stamp="CONFIRMED",
  lab_prefixes=["experiment"], remind="Remind students to bring their Impossible Files booklet.", final_note="Announce the winning invention, then hand out certificates.", case_phases=["Verdict"]))
