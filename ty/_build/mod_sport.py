from sport_lessons import LESSONS, REACT, FOODS
ID = "sport"; FOLDER = "sport"; NUM = 3
MODNAME = "Module 3: Sports Science"; STORY = "The Human Machine: build your Player Card"
SHEET_PHASES = ("Player card",)

FACTS = {
 1: "Your heart beats about 100,000 times a day, without a single rest day.",
 2: "Some elite endurance athletes have resting heart rates below 40 beats per minute.",
 3: "You breathe roughly 20,000 times every day.",
 4: "One gram of fat stores about 9 kcal of energy: more than twice as much as a gram of carbohydrate.",
 5: "Every litre of sweat that evaporates carries away about 2,400 kilojoules of heat from your body.",
 6: "In athletics, reacting to the starting gun in under 0.1 seconds counts as a false start.",
 7: "Usain Bolt's 100 m world record of 9.58 seconds (2009) works out at an average of about 37.6 km/h.",
 8: "Your body has more than 600 muscles, and every one of them can only pull, never push.",
 9: "Deep sleep is when your body releases most of its growth hormone, which helps repair muscles.",
 10: "At rest your heart pumps about 5 litres of blood a minute. During hard exercise it can be four times that.",
}

PRINT_ONCE = ["Player Card and Training Log: 24 copies (students keep it for all ten sessions).", "Combine station cards: 1 set (used in Sessions 1 and 10).", "Support pack: only the pages you need, when you need them."]
PRINT = {
 1: [("Player Card and Training Log (player-log.pdf)", "24", "One per student, kept all module. Print now."), ("Combine station cards (combine-cards.pdf)", "1", "One card per station; keep for Session 10."),
     ("Reaction conversion chart (reaction-chart.pdf)", "6", "One for the reaction station (keep for Session 6)."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "Picture results card.")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", "Includes the graph."), ("Support pack page 2", "As needed", "Graph with axes and time points.")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), ("Support pack page 3", "As needed", "Labelled breathing system.")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), ("Fuel cards (fuel-cards.pdf)", "6 sets", "Cut out. One set per team."), ("Support pack page 4", "As needed", "Calculation frame.")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), ("Support pack page 5", "As needed", "Table and graph with axes.")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", "Includes the conversion chart."), ("Reaction conversion chart (reaction-chart.pdf)", "12", "One per pair (or reuse from Session 1)."), ("Support pack page 6", "As needed", "Worked averages.")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), ("Support pack page 7", "As needed", "Flight-time worked example.")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", ""), ("Arm template (arm-template.pdf)", "12", "Print on CARD. One per pair."), ("Support pack page 8", "As needed", "Build guide and lever labels.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), ("Career cards (career-cards.pdf)", "1", "One card per station (six stations)."), ("Support pack page 9", "As needed", "Career profile frame.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", ""), ("Combine station cards (combine-cards.pdf)", "1", "Reuse from Session 1."), ("Rubric (rubric.pdf)", "6", "One per team, for the teacher."),
      ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""), ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Worked example plan.")],
}

STAT_ROWS = [["Power: broad jump (cm)", "1", "", "", ""], ["Flexibility: sit-and-reach (cm)", "1", "", "", ""], ["Balance: stork stand (s)", "1", "", "", ""], ["Reaction (ms)", "1 and 6", "", "", ""],
             ["Recovery: bpm drop in 1 min", "2", "", "—", "—"], ["Lung volume (litres)", "3", "", "—", "—"], ["Jump height (cm)", "7", "", "—", "—"]]
CAREERS = [("Physiotherapist", "Assesses and treats injuries, and helps people recover movement through exercise and hands-on treatment. Route: a physiotherapy degree; must register with CORU to work in Ireland."),
           ("Sports scientist", "Tests and monitors athletes' fitness, fatigue and performance using data, and advises coaches. Route: a sport and exercise science degree."),
           ("Strength and conditioning coach", "Designs gym and fitness programmes to make athletes stronger, faster and less injury-prone. Route: a sport science degree plus coaching qualifications."),
           ("Dietitian or sports nutritionist", "Advises athletes on what to eat and drink for training, competition and recovery. Route: a nutrition or dietetics degree; dietitians must register with CORU."),
           ("Performance analyst", "Uses video and data to analyse matches and help coaches plan tactics. Route: sport science, data or computing degrees; good with software and stats."),
           ("PE teacher", "Teaches physical education and often coaches school teams. Route: a degree in physical education, with teaching registration from the Teaching Council.")]

BOOKLET = dict(file="player-log.pdf", kind="Player log", title="Player Card and Training Log", sub="The Human Machine · keep this all module", blocks=[
 ("callout", "How the Player Card works", ["Each session you test one part of your 'human machine' and add the stat to your card.", "Your card is about YOU. Compare only with your own earlier results, never with other people.", "In Session 10 you retest and see how far you've come."]),
 ("h", "Ground rules"), ("bullets", ["Warm up before every physical test.", "Anyone can sit out a test and be the timekeeper or recorder instead.", "Tell your teacher if you feel unwell, dizzy or in pain.", "Results are private unless you choose to share them."]),
 ("h", "My Player Card"), ("table", ["Name", "", "My sport or activity", ""], [["Position or event", "", "My target this module", ""]], [.18, .32, .22, .28], 12),
 ("table", ["Stat", "Session", "Baseline", "Session 10", "Change"], STAT_ROWS, [.34, .13, .18, .18, .17], 11),
 ("box", "Draw yourself (or your favourite athlete) in action", 34),
 ("pagebreak",), ("h", "Training log"), ("table", ["Session", "What we tested", "My result", "How I felt (1 to 5)"], [[str(i), t, "", ""] for i, t in [(1, "The Combine"), (2, "Heart rate recovery"), (3, "Lung volume"), (4, "Fuel plan"), (5, "Hydration plan"), (6, "Reaction time"), (7, "Jump height"), (8, "Muscle map"), (9, "Goal and recovery plan"), (10, "Combine Day")]], [.12, .38, .3, .2], 12),
 ("pagebreak",), ("h", "My match-day fuel plan (Session 4)"), ("table", ["When", "What I'd eat or drink", "Why"], [["2 to 3 hours before", "", ""], ["During", "", ""], ["After", "", ""]], [.25, .4, .35], 16),
 ("h", "My hydration plan for a hot day (Session 5)"), ("lines", 3), ("h", "My muscle map (Session 8)"), ("table", ["Muscle my sport uses", "One bodyweight exercise for it"], [["", ""], ["", ""], ["", ""]], [.5, .5], 11),
 ("h", "My growth-mindset goal and recovery plan (Session 9)"), ("lines", 4)])

def arm_template():
    return [("p", "Print on card. Cut out both pieces. Punch holes at the circles. Join the elbow holes with a split pin."), ("img", "arm_template", 0.72)]

PRINTABLES = [
 dict(file="combine-cards.pdf", kind="Station cards", title="Combine station cards", sub="Sessions 1 and 10 · one card per station", blocks=[
   ("callout", "STATION 1: STANDING BROAD JUMP (POWER)", ["Toes behind the line, feet apart. Swing your arms and jump forward as far as you can.", "Land on both feet. Measure from the line to the back of the nearest heel.", "Best of three. Record in cm."]), ("space", 12),
   ("callout", "STATION 2: SIT-AND-REACH (FLEXIBILITY)", ["Sit with legs straight, feet flat against the box. Shoes off if allowed.", "Reach forward slowly with both hands together. No bouncing. Hold for 2 seconds.", "Best of three. Record in cm."]), ("space", 12),
   ("callout", "STATION 3: STORK BALANCE (BALANCE)", ["Hands on hips. Lift one foot and place it against the inside of your other knee.", "Your partner times until you wobble off, move your foot or take your hands off your hips. Stop at 60 s.", "Best of three. Record in seconds."]), ("space", 12),
   ("callout", "STATION 4: RULER DROP (REACTION)", ["Forearm on the desk, hand over the edge, finger and thumb apart.", "Partner holds the ruler at 0 cm level with your thumb and drops it without warning.", "Record where you catch it. Best of three. Convert to ms with the chart."])]),
 dict(file="reaction-chart.pdf", kind="Lab sheet", title="Reaction conversion chart", sub="Sessions 1 and 6 · ruler drop distance to reaction time", blocks=[
   ("img", "reaction_chart", 0.9), ("table", ["Ruler drop distance (cm)", "Reaction time (ms)"], [list(r) for r in REACT], [.5, .5]), ("small", "Worked out from time = √(2 × distance ÷ 9.8), with distance in metres. 1000 ms = 1 second.")]),
 dict(file="fuel-cards.pdf", kind="Cut-out cards", title="Fuel cards", sub="Session 4 · one set per team · rounded example values for this activity", blocks=[
   ("cutcards", ["<font size=13><b>%s</b></font><br/><br/>Carbohydrate: %s g<br/>Protein: %s g<br/>Fat: %s g<br/><br/><b>Energy: %d kcal</b>" % (n, c, p, f, k) for n, c, p, f, k in FOODS], 2, 55),
   ("small", "Values are rounded examples for this activity, not from a specific product.")]),
 dict(file="arm-template.pdf", kind="Template", title="Model arm template", sub="Session 8 · print on card · one per pair", blocks=arm_template()),
 dict(file="career-cards.pdf", kind="Station cards", title="Career cards", sub="Session 9 · career speed-dating · one card per station", blocks=sum([[("callout", "STATION %d: %s" % (i + 1, n.upper()), [d]), ("space", 10)] for i, (n, d) in enumerate(CAREERS)], []) + [("small", "Students can find current courses on qualifax.ie and careersportal.ie.")]),
]

SUPPORT = [
 ("picture results card", [("table", ["Station", "What to do", "Attempt 1", "Attempt 2", "Attempt 3", "Best"], [["Broad jump", "Jump forward, land on two feet. Measure to the heel.", "", "", "", ""], ["Sit-and-reach", "Legs straight, reach forward slowly, hold 2 s.", "", "", "", ""], ["Stork balance", "Hands on hips, foot on knee, time until you wobble.", "", "", "", ""], ["Ruler drop", "Catch the ruler; read the cm at your thumb.", "", "", "", ""]], [.16, .36, .12, .12, .12, .12], 18), ("img", "fitness_wheel", 0.55)]),
 ("graph with axes and time points", [("axes", "Time after exercise (minutes)", "Heart rate (bpm)", 0, 3, 0.5, 50, 190, 20, 330), ("callout", "Plot these points", ["Resting heart rate: draw a dotted line across", "0, 1, 2 and 3 minutes after exercise: plot a cross for each", "Join the crosses with a smooth line"])]),
 ("labelled breathing system", [("img", "lungs", 0.7), ("table", ["Part", "Job"], [["Trachea", "Windpipe: carries air to the lungs"], ["Bronchi", "Two tubes into the lungs"], ["Alveoli", "Tiny air sacs: oxygen into the blood"], ["Diaphragm", "Muscle that helps you breathe in"]], [.3, .7])]),
 ("calculation frame", [("table", ["Food", "Carb g × 4", "Protein g × 4", "Fat g × 9", "Total kcal"], [["Example: 20 g, 5 g, 4 g", "20 × 4 = 80", "5 × 4 = 20", "4 × 9 = 36", "80 + 20 + 36 = 136"]] + [[f[0], "  × 4 =", "  × 4 =", "  × 9 =", ""] for f in FOODS], [.26, .17, .17, .17, .23], 13)]),
 ("table and graph with axes", [("table", ["Time (min)", "1: Dry", "2: Wet", "3: Wet and fanned"], [[str(i), "", "", ""] for i in range(7)], [.25, .25, .25, .25], 9), ("axes", "Time (minutes)", "Temperature (°C)", 0, 6, 1, 10, 26, 2, 260)]),
 ("worked averages", [("table", ["Drop", "1", "2", "3", "4", "5", "Total", "Average"], [["Example", "18", "15", "16", "20", "17", "86", "86 ÷ 5 = 17.2 cm"], ["Dominant", "", "", "", "", "", "", ""], ["Non-dominant", "", "", "", "", "", "", ""], ["Distracted", "", "", "", "", "", "", ""]], [.17, .08, .08, .08, .08, .08, .13, .3], 14), ("p", "17.2 cm is between 17.5 cm (189 ms) and 15 cm (175 ms), so the reaction time is about 187 ms.")]),
 ("flight-time worked example", [("steps", [("Count frames", "From the frame where the feet leave the floor to the frame where they touch down. Example: 75 frames.", ""), ("Check the frame rate", "Slow-motion video is often 240 frames per second (check your phone's settings).", ""), ("Flight time", "75 ÷ 240 = 0.31 s", "Time = frames ÷ frame rate"), ("Square it", "0.31 × 0.31 = 0.096", ""), ("Height", "9.8 × 0.096 ÷ 8 = 0.12 m = 12 cm", "Height = 9.8 × time² ÷ 8")])]),
 ("build guide and lever labels", [("img", "arm_model", 0.6), ("img", "levers", 0.95)]),
 ("career profile frame", [("table", ["Question", "Example: Physiotherapist", "Career I chose"], [["What they do", "Treat injuries and help people move again", ""], ["Where they work", "Hospitals, clinics, sports clubs", ""], ["Route in", "Physiotherapy degree, then CORU registration", ""], ["One skill needed", "Good communication", ""], ["Would it suit me?", "", ""]], [.25, .4, .35], 16)]),
 ("worked example plan", [("table", ["Part", "Example: warm-up and broad jump"], [["Question", "Does a warm-up help us jump further?"], ["Hypothesis", "We will jump further after a 5-minute warm-up."], ["What we change", "Warm-up or no warm-up"], ["What we measure", "Broad jump distance (cm), best of three"], ["What stays the same", "Same floor, same shoes, same measuring method, same people"]], [.3, .7], 15)]),
]

GUIDE = dict(about="Each session is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Students build a Player Card of their own stats over the module and retest on Combine Day in Session 10.",
 engage=["Students test their own bodies: the data is about them, which keeps TY students interested.", "The Player Card turns the module into a personal challenge with a payoff in Session 10, where most students beat at least one baseline.",
         "Every session is active: jumping, stepping, building, timing, filming.", "Students compete only with their own earlier results, so less sporty students can succeed too."],
 dims=[["Personal Growth", "Fitness, recovery, sleep, fuel and mindset; setting and reviewing personal targets on the Player Card."], ["Being a Learner", "Fair tests, graphs and calculations every session; a team investigation in Session 10."],
       ["Career Exploration", "Career speed-dating in Session 9: physiotherapy, sport science, coaching, nutrition, analysis and teaching."], ["Civic and Community Engagement", "Respectful, inclusive participation: no comparisons of bodies, and anyone can take a recording role."]],
 scheme=["Combine baseline: power, flexibility, balance, reaction", "Recovery", "Lung volume", "Match-day fuel plan", "Hydration plan", "Reaction update", "Jump height", "Muscle map", "Goal and recovery plan", "Combine Day: beat your baseline"],
 running=["Give out the Player Card and Training Log in Session 1 and collect them at the end of each session if they might go missing.", "Keep the Combine stations identical in Sessions 1 and 10 so the comparison is fair: same floor, same equipment, same method.",
          "Never compare students' results publicly. Celebrate personal improvement.", "Check school records for medical conditions before Sessions 1, 2, 3, 7 and 10, and remind students they can take a recording role instead.",
          "Session 4 (fuel) is about fuelling sport, not weight or dieting. Avoid any discussion of body size.", "Session 7 uses slow-motion video: follow your school's phone policy; film only with consent and delete clips afterwards."],
 assessment=["Formative: success criteria and an exit ticket every session; questioning; worksheet and activity sheets.", "Summative: the Session 10 team investigation presentation, assessed with the rubric.", "Portfolio: the Player Card and Training Log and the reflection sheet are both suitable for the TY portfolio."],
 check=["Physical tests: check medical needs and follow your PE department's safety practice.", "Session 4 touches on food: follow your school's wellbeing policy and be alert to students who may find the topic difficult.", "Food values on the fuel cards are rounded examples, not real product data."])

KEY_INTRO = [("h", "Session 4: fuel card calculations"), ("table", ["Food", "Carb × 4", "Protein × 4", "Fat × 9", "Total", "Best use"], [[n, "%g" % (4 * c), "%g" % (4 * p), "%g" % (9 * f), str(k), u] for (n, c, p, f, k), u in zip(FOODS, ["Before or during (quick carbohydrate)", "Occasional snack; high in fat", "During long, hard sessions", "After: carbohydrate plus protein", "Before (1 to 2 hours) or after", "Main meal 2 to 3 hours before, or after"])], [.24, .1, .12, .1, .09, .35]),
 ("h", "Session 6: reaction conversion"), ("table", ["Distance (cm)", "Reaction time (ms)"], [list(r) for r in REACT], [.5, .5])]

SHOP = [("Tape measures", "6"), ("Sit-and-reach box, or rulers taped to a bench", "2"), ("Stopwatches", "12"), ("Rulers (30 cm)", "24"), ("Sturdy steps or low benches (20 to 30 cm)", "6"),
        ("5-litre plastic bottles", "6"), ("Washing-up bowls", "6"), ("Flexible plastic tubing (50 cm lengths)", "6"), ("Disposable straws or mouthpieces", "50"), ("Measuring jug", "1"),
        ("Thermometers (digital preferred)", "18"), ("Paper towels", "3 rolls"), ("Elastic bands", "1 bag"), ("Small fans, or card to fan with", "6"),
        ("Sticky notes", "2 packs"), ("Card for templates", "15 sheets"), ("Split pins", "1 box"), ("Hole punch", "2"), ("Pencils and coins (lever test)", "12 sets"), ("Calculators", "12"), ("Metronome app or speaker", "1")]
SAFETY_GENERAL = ["Check school records for medical conditions (asthma, heart conditions, injuries) before any physical test.", "Warm up before every physical test; no maximum efforts while cold.",
                  "Any student can sit out a test and take a recording or timing role instead.", "Never compare students' bodies or results publicly; students compare only with their own earlier results.",
                  "Session 3: every student uses their own new straw or mouthpiece; breathe out only.", "Session 4: focus on fuelling sport; avoid discussion of weight, body size or dieting.",
                  "Session 7: follow the school phone policy; film only with consent and delete clips after the lesson."]
RUBRIC_INTRO = "Session 10 team investigation presentations."
RUBRIC = [["Question and hypothesis", "Unclear question", "Clear question", "Clear question and testable hypothesis", "Precise, interesting question and hypothesis"],
          ["Fair test", "Several things changed", "One thing changed", "One thing changed, others controlled", "Well controlled with repeats and averages"],
          ["Data", "Incomplete", "Recorded in a table", "Table with averages", "Clear table, averages and patterns spotted"],
          ["Conclusion and evaluation", "No conclusion", "Conclusion stated", "Conclusion linked to data, one limitation", "Conclusion, limitations and improvements explained"],
          ["Presentation and teamwork", "Hard to follow", "Mostly clear", "Clear, within time, everyone involved", "Confident, engaging and well timed"]]
REFLECT = [("Personal Growth", ["Which stat improved most on your Player Card? Why do you think it did?", "What is one habit (sleep, food, warm-up, mindset) you'll keep after this module?"]),
           ("Being a Learner", ["What did you learn about running a fair test?"]), ("Career Exploration", ["Which sport career interested you most, and why?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I warmed up and took part safely", "I recorded my results carefully", "I compared with myself, not others", "I worked well with my team"]
CERT = dict(title="Performance Lab Graduate", lines=["tested their own human machine, from heart and lungs to reactions and jumps,", "built a Player Card and beat their baseline on Combine Day."], badge=["PERSONAL", "BEST"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run the Player Card"],
          ["player-log.pdf", "Player Card and Training Log (students)", "Student booklet for all ten sessions"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, session by session, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and session-by-session set-up"],
          ["safety-notes.pdf", "Safety and wellbeing notes", "Hazards, wellbeing and control measures for each session"],
          ["answer-key.pdf", "Answer key", "Model answers and fuel calculations"], ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per session"],
          ["combine-cards.pdf", "Combine station cards", "Sessions 1 and 10 station instructions"], ["reaction-chart.pdf", "Reaction conversion chart", "Ruler drop distance to milliseconds"],
          ["fuel-cards.pdf", "Fuel cards", "Session 4 food cards"], ["arm-template.pdf", "Model arm template", "Session 8 cut-out arm (print on card)"],
          ["career-cards.pdf", "Career cards", "Session 9 career speed-dating"], ["rubric.pdf", "Rubric", "Session 10 investigation presentations"],
          ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Performance Lab Graduate"]]

THEME = dict(colors=dict(bg="#0B1A2E", card="#16294A", y="#C6F432", y2="#AEDB1F", w="#F2F6FF", mute="#8FA3BF", r="#FF7A1A", t="#3FD0FF", k="#0B1A2E"),
 words=dict(bgpat="sport_bg.png", bgpat2="sport_bg2.png", banner="sport_banner.png", prefix="sport_", tag="PERFORMANCE LAB  ·  SESSION %02d", ep="SESSION %02d OF 10",
  series="SPORTS SCIENCE   ·   THE HUMAN MACHINE   ·   FIOS LEARNING TY SCIENCE", mission="GAME PLAN", starter="WARM-UP", tps="THINK · PAIR · SHARE",
  polaroid="PLAYBOOK", lab="TRAINING GROUND", safe="PLAY SAFE", case_prefixes=["player card"], case_stamp="CARD UPDATE", note1="#C6F432", note2="#E4FA9E",
  factfoot="PERFORMANCE LAB  ·  SESSION %02d  ·  SPORTS FACT FILE", factink="#2F4200", before="COOL-DOWN", next="NEXT SESSION IN THE PERFORMANCE LAB", close_big="FULL TIME",
  close_text="Compare your Player Card with Session 1. Every improvement counts. Add it and your reflection to your TY portfolio.", close_stamp="PB!",
  lab_prefixes=["training"], remind="Remind students to bring their Player Card and Training Log.", final_note="Compare Player Cards with Session 1: celebrate every improvement, then hand out certificates.", case_phases=["Player card"]))
