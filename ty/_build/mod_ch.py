from ch_lessons import LESSONS, SCORING
ID = "challenges"; FOLDER = "science-challenges"; NUM = 10
MODNAME = "Module 10: Science Challenges"; STORY = "Challenge League"
SHEET_PHASES = ("Test-off",)

FACTS = {
 1: "Car crumple zones work like your egg cushion: they make a crash last longer, which reduces the force on the people inside.",
 2: "Folding paper into a concertina can make it strong enough to hold many times its own weight.",
 3: "A balloon car and a space rocket move for the same reason: they push gas backwards, and the gas pushes them forwards.",
 4: "When the Eiffel Tower was finished in 1889 it was the tallest structure in the world, and its wide, spreading base keeps it stable.",
 5: "Archimedes is said to have worked out his principle of floating while getting into a bath.",
 6: "Sycamore seeds spin like helicopters as they fall, so the wind can carry them further from the parent tree.",
 7: "Without air resistance, a launch angle of 45° gives the greatest range.",
 8: "More than 2 billion people around the world don't have safely managed drinking water at home.",
 9: "A marble rolling down a slope turns gravitational potential energy into kinetic energy, losing some as heat and sound.",
 10: "Engineers usually build and test many prototypes before a design is finished.",
}

PRINT_ONCE = ["Design Journal: 24 copies (students keep it for all ten rounds).", "League table: 1 large copy (A3 if possible) for the wall, updated every round.", "Challenge cards: one card per crew each round.", "Support pack: only the pages you need, when you need them."]
CC = "Challenge cards (challenge-cards.pdf), round %d"
PRINT = {
 1: [("Design Journal (design-journal.pdf)", "24", "One per student, kept all module. Print now."), ("League table (league-table.pdf)", "1 (A3)", "For the wall. Update after every round."),
     (CC % 1, "6", "One per crew."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), (CC % 2, "6", ""), ("Support pack page 2", "As needed", "")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), (CC % 3, "6", ""), ("Support pack page 3", "As needed", "Build card.")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), (CC % 4, "6", ""), ("Support pack page 4", "As needed", "")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), (CC % 5, "6", ""), ("Support pack page 5", "As needed", "")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), ("Helicopter templates (helicopter-template.pdf)", "12", "Two per page; cut out."), (CC % 6, "6", ""), ("Support pack page 6", "As needed", "")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), ("Target mats (target-mat.pdf)", "2", "Card or laminated if possible."), (CC % 7, "6", ""), ("Support pack page 7", "As needed", "Build card.")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", ""), ("Clarity chart (clarity-chart.pdf)", "6", "One per crew; laminate if possible."), (CC % 8, "6", ""), ("Support pack page 8", "As needed", "")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), (CC % 9, "6", ""), ("Support pack page 9", "As needed", "")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the final planner."), ("Rubric (rubric.pdf)", "2", "Teacher and one helper."),
      ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""), ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Presentation frame.")],
}

ROUNDS = [L["title"] for L in LESSONS]

BOOKLET = dict(file="design-journal.pdf", kind="Design journal", title="Design Journal", sub="Challenge League · keep this all module", blocks=[
 ("callout", "Welcome to the Challenge League", ["Every round your crew designs, builds and tests something against the clock.", SCORING, "In Round 10 your crew reruns its best challenge in the Grand Final."]),
 ("table", ["Crew name", "", "Crew members", ""], [["My role", "", "Our crew motto", ""]], [.2, .3, .2, .3], 13),
 ("h", "Our league record"), ("table", ["Round", "Challenge", "Our result", "Place", "Points"], [[str(i + 1), r, "", "", ""] for i, r in enumerate(ROUNDS)], [.1, .3, .25, .15, .2], 12),
 ("pagebreak",), ("h", "The design cycle"), ("img", "design_cycle", 0.7), ("h", "Best idea from each round"), ("table", ["Round", "The best idea we saw (ours or another crew's)", "The science behind it"], [[str(i + 1), "", ""] for i in range(9)], [.1, .5, .4], 10),
 ("pagebreak",), ("h", "Protecting things from impact (Round 1 homework)"), ("lines", 4), ("h", "Career profile (Round 9 homework)"), ("table", ["Career", "What they do", "Subjects and courses", "Would it suit me?"], [["", "", "", ""]], [.2, .3, .3, .2], 30),
 ("h", "Grand Final plan"), ("lines", 6)])

CARDS = [
 ("Round 1: Egg Drop", "Protect a raw egg dropped from 2 m.", "10 straws · 1 m tape · 2 sheets A4 · 1 plastic bag · 4 elastic bands", "Plan 5 minutes before touching materials. The egg must be removable after the drop.", "Survivors go again at 2.5 m. Ranking: highest survived drop, then lightest device."),
 ("Round 2: Paper Bridge", "Span a 20 cm gap and carry the biggest load in a cup.", "2 sheets A4 · 30 cm tape", "The cup sits in the middle. No taping the bridge to the supports.", "Ranking: mass held before collapse."),
 ("Round 3: Balloon Car", "Travel as far as possible on balloon power.", "Card chassis · 4 bottle caps · 2 skewers · 2 straws · 2 balloons · bendy straw · tape · elastic bands", "No pushing. Inflate only through the straw.", "Ranking: best of two runs (distance)."),
 ("Round 4: Paper Tower", "Build the tallest free-standing tower that holds a tennis ball for 10 s.", "10 sheets A4 · 50 cm tape · scissors", "No taping to the table. 20 minutes to build.", "Ranking: height, if it holds the ball for 10 s."),
 ("Round 5: Foil Boats", "Carry as many coins as possible.", "Two 15 cm × 15 cm squares of foil (one practice, one final)", "Coins are added one at a time, spread out.", "Ranking: coins held before sinking or water coming in."),
 ("Round 6: Paper Helicopters", "Design the slowest-falling helicopter.", "Templates · scissors · paper clips (at least one must be used)", "Dropped from 2 m by an arm-raised drop or the teacher.", "Ranking: longest average of three drops."),
 ("Round 7: Catapult", "Hit the bullseye at 2.5 m.", "10 lolly sticks · 6 elastic bands · 1 plastic spoon · tape · soft projectiles", "Safety glasses on. Launch from the line only, when the teacher says go.", "Ranking: total target score from three shots."),
 ("Round 8: Clean Water", "Make muddy water as clear as possible.", "Cut bottle · gravel · coarse and fine sand · cotton wool · optional charcoal", "200 ml of muddy water. NEVER drink the water.", "Ranking: clarity score first, then fastest time."),
 ("Round 9: Marble Run", "Make a marble run take as close to 30 s as possible.", "Card · tubes · cups · 1 m tape · scissors · 1 marble", "The marble must not be touched once released. Catch it at the end.", "Ranking: average of three runs closest to 30 s."),
]

PRINTABLES = [
 dict(file="challenge-cards.pdf", kind="Challenge cards", title="Challenge cards", sub="One card per crew each round · cut along the lines", blocks=[("cutcards", ["<font size=13><b>%s</b></font><br/><br/><b>The challenge:</b> %s<br/><b>Materials:</b> %s<br/><b>Rules:</b> %s<br/><b>Scoring:</b> %s<br/><br/><font size=8>%s</font>" % (a, b, c, d, e, SCORING) for a, b, c, d, e in CARDS], 1, 62)]),
 dict(file="league-table.pdf", kind="League table", title="Challenge League table", sub="Put it on the wall · update after every round", blocks=[("small", SCORING), ("table", ["Crew"] + ["R%d" % i for i in range(1, 11)] + ["Total"], [[""] * 12 for _ in range(6)], [.2] + [.064] * 10 + [.16], 22)]),
 dict(file="helicopter-template.pdf", kind="Template", title="Paper helicopter template", sub="Round 6 · cut along solid lines · fold along dashed lines", blocks=[("img", "helicopter_template", 0.9)]),
 dict(file="target-mat.pdf", kind="Target", title="Catapult target mat", sub="Round 7 · put it on the floor 2.5 m from the launch line", blocks=[("img", "target_mat", 0.95)]),
 dict(file="clarity-chart.pdf", kind="Chart", title="Clarity chart", sub="Round 8 · hold behind a clear cup of the water · the smallest line you can read is your score", blocks=[("img", "clarity_chart", 0.95)]),
]

SUPPORT = [
 ("egg drop design ideas", [("img", "impact", 0.8), ("bullets", ["Parachute: a plastic bag canopy slows the fall.", "Cushioned cage: straws around the egg crumple on impact.", "Crumple legs: straw legs underneath squash first, making the stop longer."])]),
 ("folding ideas", [("img", "paper_shapes", 0.9), ("p", "Concertina, tube and box beam: all much stiffer than flat paper.")]),
 ("balloon car build card", [("img", "balloon_car", 0.85), ("steps", [("Bearings", "Tape two straws across the card.", ""), ("Axles", "Push skewers through the straws.", "They must spin freely."), ("Wheels", "Push bottle caps onto the skewer ends.", "Check they're straight."), ("Engine", "Tape a balloon over a bendy straw, pointing backwards.", "")])]),
 ("starter tower design", [("img", "stability", 0.85), ("p", "Start with a tripod of three rolled tubes, joined with cross-braces in triangles. Keep the base wide.")]),
 ("good boat shape", [("img", "upthrust", 0.8), ("p", "A wide, flat base and low, straight sides. Fold the corners carefully so there are no holes. Spread the coins out.")]),
 ("variable test frame", [("table", ["Blade length (cm)", "Drop 1 (s)", "Drop 2 (s)", "Drop 3 (s)", "Total", "Average = total ÷ 3"], [["6", "", "", "", "", ""], ["8", "", "", "", "", ""], ["10", "", "", "", "", ""]], [.2, .14, .14, .14, .14, .24], 14), ("callout", "Keep the same", ["Drop height", "Number of paper clips", "Blade width", "How you let go"])]),
 ("catapult build card", [("img", "catapult", 0.8), ("steps", [("Stack", "Band 8 lolly sticks together at both ends.", ""), ("Arm", "Band 2 sticks together at one end only; tape the spoon to the top one.", ""), ("Pivot", "Push the stack between the 2 sticks; band it in a cross shape.", ""), ("Fire", "Safety glasses on. Soft projectiles only.", "")])]),
 ("working filter diagram", [("img", "water_filter", 0.75), ("p", "Coarse at the top, fine at the bottom. Never drink the water.")]),
 ("ways to slow the marble", [("img", "marble_energy", 0.8), ("bullets", ["Gentle slopes", "Long zigzag paths", "A spiral funnel made from a cup", "Small drops between sections"])]),
 ("presentation frame", [("table", ["Heading", "What we'll say"], [["Our challenge", ""], ["What we improved and why", ""], ["The science", ""], ["Our result", ""]], [.3, .7], 28)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Every round, crews design, build and test something against the clock, and score points in the Challenge League. In Round 10 they rerun their best challenge in the Grand Final.",
 engage=["A new hands-on challenge every week, with a test-off and a league table on the wall.", "Bonus points for the best science explanation keep the science central, not just the winning.",
         "Short build times, limited materials and a clear winner suit students who switch off in theory-heavy lessons.", "Awards for most improved and best teamwork mean every crew has something to aim for."],
 dims=[["Personal Growth", "Teamwork, perseverance and handling winning and losing (every round)."], ["Being a Learner", "The design cycle, fair tests and evidence every round."],
       ["Career Exploration", "Engineering and design careers, including apprenticeships (Round 9)."], ["Civic and Community Engagement", "Clean water around the world (Round 8)."]],
 scheme=["Round %d: %s" % (i + 1, r) for i, r in enumerate(ROUNDS)],
 running=["Form crews of four in Round 1 and keep them all module.", "Put the league table on the wall and update it at the end of every round.", "Give identical material packs to every crew: fairness matters to students.",
          "Ask students to bring cardboard tubes and plastic bottles before Rounds 8 and 9.", "Celebrate the science: always award the +2 bonus for the best explanation, not just the best result."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Grand Final demonstration and explanation, assessed with the rubric.", "Portfolio: the Design Journal and the reflection sheet are both suitable for the TY portfolio."],
 check=["Egg drop: teacher-only drops; check for egg allergies.", "Catapults: safety glasses and soft projectiles only.", "Clean water: students must never drink the filtered water.", "The global water figure (Round 8) is from WHO and UNICEF reporting; check for the latest figure."])

KEY_INTRO = [("h", "Scoring"), ("p", SCORING), ("p", "Model answers follow. Test-off results vary by crew; the activity sheet answers describe what usually happens.")]

SHOP = [("Raw eggs", "12"), ("Straws (including some bendy straws and wide straws)", "100"), ("Masking tape", "6 rolls"), ("A4 paper", "1 ream"), ("Plastic bags, elastic bands", "1 pack each"),
        ("Bin bags or a tarpaulin (egg drop)", "1"), ("Paper cups, coins or 10 g masses", "6 cups, about 500 coins"), ("Corrugated card, bottle caps, wooden skewers", "6 sets"), ("Balloons", "1 pack"),
        ("Tennis balls", "6"), ("Kitchen foil", "1 roll"), ("Basins or trays", "6"), ("Paper clips", "1 box"), ("Lolly sticks, plastic spoons, pom-poms", "60, 6, 30"),
        ("Safety glasses", "24"), ("Large plastic bottles, gravel, coarse and fine sand, cotton wool, soil", "6 sets"), ("Cardboard tubes, card, marbles", "6 sets"), ("Stopwatches, tape measures, metre sticks", "12, 6, 6"), ("Electronic balance", "1")]
SAFETY_GENERAL = ["Drops (Rounds 1 and 6): teacher-only or arm-raised from the floor; nobody climbs on chairs or tables.", "Raw egg: wash hands; check for allergies; clean up at once.",
                  "Sharp items: skewers, scissors, cut bottles; tape sharp ends and edges.", "Catapults: safety glasses, soft projectiles only, launch only when the zone is clear.",
                  "Water: wipe spills; never drink filtered water; wash hands after handling soil.", "Marbles: catch them at the end to avoid slips.", "Check for latex allergies before using balloons."]
RUBRIC_INTRO = "Round 10 Grand Final. Score each crew; add the rubric score to the league as the final round's points."
RUBRIC = [["Improvement", "No change", "A small change", "A clear improvement based on evidence", "A well-reasoned improvement with a clearly better result"],
          ["Science explanation", "No science", "Some science, some errors", "Correct science with key words", "Clear, accurate science that explains the result fully"],
          ["Result", "Didn't work", "Worked partly", "Worked as planned", "Beat the crew's earlier best"],
          ["Teamwork", "One person did everything", "Most of the crew involved", "Everyone had a role", "Excellent teamwork throughout"],
          ["Presentation", "Hard to follow", "Mostly clear", "Clear and under two minutes", "Confident, clear and engaging"]]
REFLECT = [("Personal Growth", ["How did your crew handle winning and losing?", "What role did you play, and how did you help?"]), ("Being a Learner", ["Which challenge taught you the most science? Why?"]),
           ("Career Exploration", ["Would you consider engineering or design? Which area?"]), ("Looking ahead", ["Set one goal for the rest of TY."])]
RATE = ["I worked well with my crew", "I planned before building", "I explained the science behind our designs", "I followed the safety rules"]
CERT = dict(title="Challenge League Finalist", lines=["designed, built and tested ten science challenges, from egg drops and bridges to catapults and clean water,", "and competed in the Challenge League Grand Final."], badge=["GRAND", "FINAL"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run the Challenge League"],
          ["design-journal.pdf", "Design Journal (students)", "Student booklet for all ten rounds: league record, best ideas and home tasks"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each round"], ["answer-key.pdf", "Answer key", "Model answers and scoring"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per round"], ["challenge-cards.pdf", "Challenge cards", "Rules, materials and scoring for Rounds 1 to 9"],
          ["league-table.pdf", "League table", "Wall poster for the Challenge League"], ["helicopter-template.pdf", "Helicopter template", "Round 6"], ["target-mat.pdf", "Target mat", "Round 7"],
          ["clarity-chart.pdf", "Clarity chart", "Round 8"], ["rubric.pdf", "Rubric", "Grand Final"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Challenge League Finalist"]]

THEME = dict(colors=dict(bg="#14213D", card="#1F2E52", y="#FCA311", y2="#E08F00", w="#F5F5F5", mute="#9AA5B8", r="#EF233C", t="#3DDC97", k="#14213D"),
 words=dict(bgpat="ch_bg.png", bgpat2="ch_bg2.png", banner="ch_banner.png", prefix="ch_", tag="CHALLENGE LEAGUE  ·  ROUND %02d", ep="ROUND %02d OF 10",
  series="SCIENCE CHALLENGES   ·   CHALLENGE LEAGUE   ·   FIOS LEARNING TY SCIENCE", mission="THE CHALLENGE", starter="WARM-UP", tps="THINK · PAIR · SHARE",
  polaroid="DESIGN", lab="BUILD", safe="SAFETY", case_prefixes=["test-off"], case_stamp="SCORED", note1="#FCA311", note2="#FFD58A",
  factfoot="ROUND %02d  ·  THE SCIENCE BEHIND IT", factink="#5A3A00", before="BEFORE YOU GO", next="NEXT ROUND", close_big="CHAMPIONS",
  close_text="Ten rounds, one league. Add your Design Journal and reflection to your TY portfolio.", close_stamp="GRAND FINAL",
  lab_prefixes=["build"], remind="Remind students to bring their Design Journal.", final_note="Announce the champions and awards, then hand out certificates.", case_phases=["Test-off"]))
