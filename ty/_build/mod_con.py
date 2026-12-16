from con_lessons import LESSONS, DRINKS
ID = "consumer"; FOLDER = "consumer-science"; NUM = 8
MODNAME = "Module 8: Consumer Science"; STORY = "Ad Busters"
SHEET_PHASES = ("Verdict",)

FACTS = {
 1: "'Chemical-free' is impossible: everything, including water, air and you, is made of chemicals.",
 2: "Paper towels soak up water through capillary action: water creeps into the tiny gaps between the fibres.",
 3: "Detergent molecules have a water-loving head and a grease-loving tail.",
 4: "An SPF 30 sun cream blocks about 97% of UVB, and SPF 50 about 98%: a much smaller difference than the numbers suggest.",
 5: "A level teaspoon of sugar weighs about 4 g.",
 6: "Limescale in a kettle is calcium carbonate left behind by hard water.",
 7: "Salt water conducts electricity because dissolved salt splits into charged particles called ions.",
 8: "Two things that rise together aren't necessarily linked: ice cream sales and sunburn both rise in summer because of the sunshine.",
 9: "The ℮ symbol on a pack means the average contents of a batch must be at least the amount on the label.",
 10: "Scientists ask the same question you've been asking all module: where's the evidence?",
}

PRINT_ONCE = ["Ad Busters Notebook: 24 copies (students keep it for all ten lessons).", "Badge stickers: 6 sheets (one per crew), cut out as earned.", "Verdict cards: 6 sets (one per crew), used every lesson.", "Support pack: only the pages you need, when you need them."]
PRINT = {
 1: [("Ad Busters Notebook (ad-busters-notebook.pdf)", "24", "One per student, kept all module. Print now."), ("Badge stickers (badge-stickers.pdf)", "6", "One sheet per crew; cut out badges as they're earned."),
     ("Verdict cards (verdict-cards.pdf)", "6 sets", "Card is best. Kept and reused every lesson."), ("Advert cards (advert-cards.pdf)", "6 sets", "Cut out. One set per crew."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", "Includes the bar chart."), ("Support pack page 2", "As needed", "")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), ("Support pack page 3", "As needed", "")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), ("UV test card (uv-test-card.pdf)", "6", "One per crew. Print in colour if possible."), ("Support pack page 4", "As needed", "")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), ("Drink label cards (drink-labels.pdf), page 1", "6 sets", "Cut out. Kept for Lesson 7."), ("Support pack page 5", "As needed", "")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), ("Support pack page 6", "As needed", "")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), ("Drink label cards (drink-labels.pdf), page 2", "6 sets", "Cut out."), ("Support pack page 7", "As needed", "")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", "Includes the graph grid."), ("Graph cards (graph-cards.pdf)", "6 sets", "One set per crew."), ("Support pack page 8", "As needed", "Graph checklist.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), ("Consumer rights scenario cards (rights-scenarios.pdf)", "6 sets", "Cut out."), ("Support pack page 9", "As needed", "Rights summary card.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the report planner."), ("Rubric (rubric.pdf)", "2", "Teacher and one helper."),
      ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""), ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Report frame.")],
}

BADGES = ["Claim Spotter", "Fair Tester", "Suds Scientist", "UV Defender", "Sugar Detective", "Water Tester", "Label Reader", "Graph Buster", "Rights Expert", "Ad Buster"]

BOOKLET = dict(file="ad-busters-notebook.pdf", kind="Ad Busters notebook", title="Ad Busters Notebook", sub="Ad Busters · keep this all module", blocks=[
 ("callout", "Welcome to Ad Busters", ["Every lesson your crew tests a claim made by an (invented) product.", "You give a verdict: backed by evidence, not proven, or misleading.", "A verdict backed by evidence earns a badge: stick it in below."]),
 ("table", ["Crew name", "", "Crew members", ""], [["My role", "", "Our crew logo idea", ""]], [.2, .3, .2, .3], 13),
 ("h", "Badge and verdict tracker"), ("table", ["Lesson", "Badge", "The claim we tested", "Our verdict"], [[str(i + 1), b, "", ""] for i, b in enumerate(BADGES)], [.1, .22, .4, .28], 14),
 ("pagebreak",), ("h", "Real adverts I've spotted"), ("table", ["Product (and where I saw it)", "The claim", "The trick"], [["", "", ""]] * 4, [.35, .35, .3], 15),
 ("h", "UV index diary (Lesson 4 homework)"), ("table", ["Day", "UV index", "Did I need sun protection?"], [["", "", ""]] * 3, [.3, .2, .5], 10),
 ("pagebreak",), ("h", "My drink label check (Lesson 5 homework)"), ("table", ["Drink", "Volume", "Sugar per 100 ml", "Total sugar", "Teaspoons"], [["", "", "", "", ""]], [.3, .15, .2, .15, .2], 14),
 ("h", "Career profile (Lesson 9 homework)"), ("table", ["Career", "What they do", "Subjects and courses", "Would it suit me?"], [["", "", "", ""]], [.2, .3, .3, .2], 30),
 ("h", "Ideas for our final Ad Busters report"), ("lines", 5)])

ADVERTS = [
 ("GlowGuard Face Cream", "Clinically proven to reduce wrinkles by up to 60%!*", "*In a study of 12 women over 2 weeks."),
 ("PureLeaf Shampoo", "100% chemical-free and natural. Your hair will thank you.", ""),
 ("TurboBrain Gummies", "Boost your brain power! The choice of top gamers.", "Pictured: a famous gamer holding the pack."),
 ("AquaMax Water", "Special 'structured' water that detoxes your body.", ""),
 ("SparkleMax Washing-Up Liquid", "Twice the bubbles! Lasts twice as long!", ""),
 ("ZoomKicks Runners", "Run faster! As worn by champions.", ""),
 ("FreshBreath Gum", "Kills 99.9% of germs!*", "*In a laboratory test on a dish."),
 ("FastCharge Cable", "Charges up to 3 times faster!*", "*Compared with our oldest cable, using our fastest charger."),
]
def drink_label(name, vol, rows, warn=""):
    r = "".join("%s: %s<br/>" % (a, b) for a, b in rows)
    return "<font size=12><b>%s</b></font> &nbsp; <b>%s</b><br/><font size=8>Nutrition per 100 ml</font><br/><font size=9>%s</font>%s" % (name, vol, r, ("<font size=8><b>%s</b></font>" % warn) if warn else "")
LABELS5 = [
 drink_label("FizzPop Cola", "500 ml", [("Energy", "180 kJ / 43 kcal"), ("Carbohydrate", "10.6 g"), ("of which sugars", "10.6 g"), ("Salt", "0 g")]),
 drink_label("Sunny 100% Orange Juice", "330 ml", [("Energy", "185 kJ / 44 kcal"), ("Carbohydrate", "9.6 g"), ("of which sugars", "9.0 g"), ("Protein", "0.6 g")], "No added sugar"),
 drink_label("ZeroZap Diet Cola", "500 ml", [("Energy", "1 kJ / 0.3 kcal"), ("Carbohydrate", "0 g"), ("of which sugars", "0 g"), ("Contains sweeteners", "")]),
 drink_label("Vita Sport", "500 ml", [("Energy", "110 kJ / 26 kcal"), ("Carbohydrate", "6.4 g"), ("of which sugars", "6.0 g"), ("Salt", "0.13 g")]),
 drink_label("LemonLite Flavoured Water", "500 ml", [("Energy", "45 kJ / 11 kcal"), ("Carbohydrate", "2.5 g"), ("of which sugars", "2.5 g"), ("Salt", "0 g")]),
 drink_label("ChocoShake Milk Drink", "330 ml", [("Energy", "290 kJ / 69 kcal"), ("Fat", "1.5 g"), ("Carbohydrate", "10.2 g"), ("of which sugars", "9.5 g"), ("Protein", "3.4 g")]),
]
WARN = "High caffeine content. Not recommended for children or pregnant or breastfeeding women."
LABELS7 = [
 drink_label("Volt X Energy", "250 ml", [("Energy", "195 kJ / 46 kcal"), ("Carbohydrate", "11 g"), ("of which sugars", "11 g"), ("Caffeine", "32 mg")], WARN),
 drink_label("Volt X Max Energy", "500 ml", [("Energy", "195 kJ / 46 kcal"), ("Carbohydrate", "11 g"), ("of which sugars", "11 g"), ("Caffeine", "32 mg")], WARN),
 drink_label("Hydra-Max Sports Drink", "500 ml", [("Energy", "110 kJ / 26 kcal"), ("Carbohydrate", "6.4 g"), ("of which sugars", "6 g"), ("Salt", "0.13 g"), ("Caffeine", "0 mg")], "The sports drink you need after PE!"),
]
SCENARIOS = [
 "<b>1.</b> Aoife's new headphones stopped working after 2 weeks. The shop says it can only send them away for repair.",
 "<b>2.</b> Cian bought a jumper in a shop. It's fine, but he's changed his mind and wants his money back.",
 "<b>3.</b> Saoirse ordered trainers online 7 days ago. They arrived in perfect condition, but she doesn't want them.",
 "<b>4.</b> Liam's phone stopped charging after 5 months. He didn't drop or damage it.",
 "<b>5.</b> A shop has a sign: 'No refunds on sale items.' Ella's sale jacket has a broken zip.",
 "<b>6.</b> A website shows 'Was €80, now €40!', but the jacket was never sold for €80.",
]

PRINTABLES = [
 dict(file="badge-stickers.pdf", kind="Cut-out badges", title="Ad Busters badges", sub="One sheet per crew · cut out each badge when it's earned", blocks=[("cutcards", ["<font size=9>TEST %d</font><br/><font size=14><b>%s</b></font>" % (i + 1, b) for i, b in enumerate(BADGES)], 2, 36)]),
 dict(file="verdict-cards.pdf", kind="Verdict cards", title="Verdict cards", sub="One set per crew · hold up your verdict · kept all module", blocks=[("img", "verdict_cards", 0.74)]),
 dict(file="advert-cards.pdf", kind="Cut-out cards", title="Advert cards", sub="Lesson 1 · one set per crew · all products are invented", blocks=[("cutcards", ["<font size=8>ADVERT %d</font><br/><font size=13><b>%s</b></font><br/><br/><font size=11>%s</font><br/><br/><font size=7>%s</font>" % (i + 1, a, b, c) for i, (a, b, c) in enumerate(ADVERTS)], 2, 50)]),
 dict(file="drink-labels.pdf", kind="Cut-out cards", title="Drink label cards", sub="Lessons 5 and 7 · all brands are invented", blocks=[("h", "Page 1: Lesson 5 drinks"), ("cutcards", LABELS5, 2, 52), ("pagebreak",), ("h", "Page 2: Lesson 7 drinks"), ("cutcards", LABELS7, 2, 60)]),
 dict(file="uv-test-card.pdf", kind="Test card", title="UV test card", sub="Lesson 4 · put a UV bead on each circle · score the colour 0 to 4", blocks=[("img", "uv_test_card", 1.0)]),
 dict(file="graph-cards.pdf", kind="Graph cards", title="Graph cards", sub="Lesson 8 · one set per crew · all data is invented", blocks=[("img", "graph_cards_1", 0.72), ("pagebreak",), ("img", "graph_cards_2", 0.95)]),
 dict(file="rights-scenarios.pdf", kind="Cut-out cards", title="Consumer rights scenarios", sub="Lesson 9 · one set per crew", blocks=[("cutcards", [s + "<br/><br/><i>What are their rights?</i>" for s in SCENARIOS], 2, 42)]),
]

SUPPORT = [
 ("advertising tricks list", [("table", ["Trick", "Example", "Question to ask"], [["Weasel words", "'Helps', 'up to', 'fights'", "How much, exactly?"], ["Science-y words", "'Clinically proven', 'natural', 'chemical-free'", "Proven how? By whom?"], ["Testimonials", "A celebrity uses it", "Is that evidence?"], ["Small print", "*In a study of 12 people", "What does the small print change?"], ["Unfair comparison", "'Twice as good'", "Compared with what?"]], [.22, .38, .4], 14)]),
 ("soak test results frame", [("table", ["Brand", "Try 1 (ml)", "Try 2 (ml)", "Try 3 (ml)", "Total", "Average = total ÷ 3"], [["A", "", "", "", "", ""], ["B", "", "", "", "", ""], ["C", "", "", "", "", ""]], [.12, .15, .15, .15, .15, .28], 14),
  ("callout", "Worked example", ["12 ml + 14 ml + 13 ml = 39 ml", "39 ÷ 3 = 13 ml"])]),
 ("detergent molecule diagram", [("img", "detergent", 0.85), ("table", ["Part", "Loves…", "Job"], [["Head", "", ""], ["Tail", "", ""]], [.2, .3, .5], 16), ("p", "Word bank: water, grease, holds the grease, pulls it into the water.")]),
 ("bead colour scale", [("img", "uv_test_card", 0.9), ("p", "0 = white (no UV got through) · 4 = darkest (lots of UV got through).")]),
 ("sugar calculation frame", [("callout", "Worked example", ["A 330 ml drink with 10 g of sugar per 100 ml.", "Total sugar = 10 × 330 ÷ 100 = 33 g.", "Teaspoons = 33 ÷ 4 ≈ 8 teaspoons."]),
  ("table", ["Drink", "Sugar per 100 ml (g)", "× volume (ml)", "÷ 100 = total (g)", "÷ 4 = teaspoons"], [["", "", "", "", ""]] * 6, [.28, .18, .18, .18, .18], 11)]),
 ("lather test steps", [("steps", [("Measure", "Put 10 ml of the water in a tube.", ""), ("Add", "Add 1 drop of soap solution. Bung and shake 5 times.", ""), ("Check", "Does the lather last 30 seconds?", "If not, add another drop."), ("Count", "Count the drops until it does.", "More drops = harder water.")])]),
 ("label and conductivity frame", [("callout", "Worked example", ["A 500 ml can with 32 mg of caffeine per 100 ml.", "Total caffeine = 32 × 500 ÷ 100 = 160 mg."]), ("img", "conductivity", 0.7), ("p", "If the LED lights, the liquid contains electrolytes (ions) that carry current.")]),
 ("graph checklist", [("bullets", ["Does the y-axis start at zero?", "Are the pictures scaled fairly (height only, not height and width)?", "What time period is shown? Is anything missing?", "How many people or things were tested?", "Compared with what?", "Is it cause, or just two things happening together?"])]),
 ("rights summary card", [("table", ["Situation", "Your rights"], [["Faulty within 30 days", "Reject it for a full refund (or choose repair or replacement)."], ["Faulty after 30 days", "Repair or replacement; if that fails, a refund or price reduction."], ["Changed your mind in a shop", "No legal right: depends on the shop's policy."], ["Bought online", "Usually 14 days to cancel, for any reason."], ["'No refunds' signs", "Can't remove your legal rights for faulty goods."], ["Misleading prices", "Report to the CCPC."]], [.35, .65], 14), ("small", "Check ccpc.ie for the latest information.")]),
 ("report frame", [("table", ["Heading", "What we'll say"], [["The claim", ""], ["Our test", ""], ["Our results", ""], ["Our verdict", ""], ["How we could improve", ""]], [.25, .75], 24)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Every lesson, crews test a claim made by an invented product and give a verdict: backed by evidence, not proven, or misleading. They finish by testing a claim of their own.",
 engage=["Students are the experts, catching companies out: it taps into teenagers' instinct to question.", "Every lesson uses products they recognise from daily life: towels, washing-up liquid, sun cream, drinks, water.",
         "Real-world skills: reading labels, spotting misleading graphs, knowing their consumer rights.", "A verdict and a badge every lesson give a quick, clear win."],
 dims=[["Civic and Community Engagement", "Consumer rights, honest advertising and checking claims (Lessons 1, 8 and 9)."], ["Being a Learner", "Fair tests, variables and repeats every lesson."],
       ["Personal Growth", "Sun safety, sugar and caffeine: informed choices (Lessons 4, 5 and 7)."], ["Career Exploration", "Quality control, food science, testing and regulation (Lesson 9)."]],
 scheme=BADGES[:9] + ["Ad Buster: final report"],
 running=["Form crews of four in Lesson 1 and keep them all module.", "All brands in the printed materials are invented. When you use real products, label them A, B and C rather than criticising named brands.",
          "Lesson 5 and Lesson 7: focus on reading labels and informed choices; avoid comments about individuals' diets or bodies.", "Lesson 6: any taste test only if your school's food policy allows, outside the lab, with clean new cups.",
          "Lesson 9: check the consumer rights summary against ccpc.ie before teaching, in case the rules have changed."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Lesson 10 Ad Busters report, assessed with the rubric.", "Portfolio: the Ad Busters Notebook and the reflection sheet are both suitable for the TY portfolio."],
 check=["Consumer rights summary (Lesson 9): based on the Consumer Rights Act 2022; check ccpc.ie for any changes.", "Sugar tax details (Lesson 5): rules differ for some drinks such as pure fruit juice and milk-based drinks.", "Caffeine guide (Lesson 7): EFSA's guide of about 3 mg per kg of body weight per day for young people.", "SPF percentages (Lesson 4) are the commonly quoted approximate values.", "Skin cancer statistic (Lesson 4 hook): check the latest figures from the Irish Cancer Society or the National Cancer Registry."])

KEY_INTRO = [("h", "Lesson 1: advert tricks"), ("table", ["Advert", "Main tricks"], [["1 GlowGuard", "'Up to', 'clinically proven', tiny sample in small print"], ["2 PureLeaf", "'Chemical-free' (impossible), 'natural'"], ["3 TurboBrain", "Vague claim ('boost'), celebrity testimonial"], ["4 AquaMax", "Pseudo-science ('structured', 'detox'): not testable as stated"], ["5 SparkleMax", "'Twice' compared with nothing stated"], ["6 ZoomKicks", "Testimonial, vague 'run faster'"], ["7 FreshBreath", "Small print: on a dish, not in a mouth"], ["8 FastCharge", "'Up to', unfair comparison in small print"]], [.25, .75], 0),
 ("h", "Lesson 5: sugar answers"), ("table", ["Drink", "Total sugar", "Teaspoons (≈)"], [["FizzPop Cola", "53 g", "13"], ["Sunny Orange Juice", "29.7 g", "7"], ["ZeroZap Diet Cola", "0 g", "0"], ["Vita Sport", "30 g", "8 (7.5)"], ["LemonLite", "12.5 g", "3"], ["ChocoShake", "31.4 g", "8"]], [.4, .3, .3], 0),
 ("h", "Lesson 7: label answers"), ("p", "Volt X: 80 mg caffeine, 27.5 g sugar. Volt X Max: 160 mg caffeine, 55 g sugar. Hydra-Max: 0 mg caffeine, 30 g sugar."),
 ("h", "Lesson 8: graph cards"), ("bullets", ["Card 1: truncated y-axis (starts at 80), so a 3-point difference looks huge.", "Card 2: picture scaled in height and width, so doubling looks like four times.", "Card 3: cherry-picked months; the full-year table shows sales fell overall.", "Card 4: tiny sample (10 people, all staff), no comparison group.", "Card 5: correlation, not causation: both rise in sunny months."]),
 ("h", "Lesson 9: rights scenarios (check ccpc.ie for changes)"), ("bullets", ["1: Faulty within 30 days: Aoife can reject the headphones for a full refund; she doesn't have to accept a repair.", "2: No legal right; it depends on the shop's returns policy.", "3: Most online purchases can be cancelled within 14 days, so Saoirse can cancel and return them.", "4: Faulty, not his fault: Liam is entitled to a repair or replacement (and if that fails, a refund or price reduction).", "5: The sign can't remove her rights for faulty goods: the broken zip is a fault.", "6: A misleading price is an unfair commercial practice; it can be reported to the CCPC."])]

SHOP = [("Paper towels: three brands", "1 pack each"), ("100 ml measuring cylinders, 10 ml measuring cylinders", "6 each"), ("Washing-up liquids: three brands", "1 each"), ("Boiling tubes with bungs, droppers", "18"),
        ("Ground black pepper, vegetable oil", "1 each"), ("UV-sensitive beads", "1 pack (about 100)"), ("Sun creams SPF 15, 30, 50 and a plain moisturiser", "1 each"), ("Acetate sheets or plastic wallets", "6"),
        ("Sunglasses (several, including cheap pairs)", "3 to 6"), ("UV torches", "6"), ("Granulated sugar, teaspoons, small clear bags", "1 kg, 6, 20"), ("Electronic balances", "3"),
        ("Bottled waters (two or three still brands), distilled water", "1 each"), ("Universal indicator paper", "1 pack"), ("Soap solution", "250 ml"), ("Evaporating basins, hot plate", "4, 1"),
        ("Conductivity testers (AA cells, holder, LED, probes, leads)", "6"), ("Sports drink and energy drink (to test, not drink)", "1 each"), ("Packs of pasta or rice with a stated net weight", "6 to 12"), ("Safety glasses", "24")]
SAFETY_GENERAL = ["Never taste or drink anything in the lab, including food products.", "Safety glasses for detergents, water tests and conductivity.", "UV torches: never into eyes; never look at the Sun.",
                  "Sun cream on plastic sheets, not skin, in case of allergies.", "Hot plates and basins get very hot: let them cool.", "Conductivity testers: low voltage cells only.", "Wellbeing: label-reading lessons focus on information, not judging anyone's diet or body."]
RUBRIC_INTRO = "Lesson 10 Ad Busters reports. Score each crew; add comments for improvement."
RUBRIC = [["The claim", "No clear claim", "Claim stated", "Claim stated and made testable", "Claim clearly made testable, with what would count as success"],
          ["Fair test", "Not fair", "Some variables controlled", "Variables named and controlled; repeats", "Well-controlled with repeats and a sensible method"],
          ["Results", "None", "Some results", "Clear table or graph", "Clear table and graph, with averages"],
          ["Verdict", "No verdict", "Verdict with little evidence", "Verdict backed by the results", "Verdict backed by results, with limitations discussed"],
          ["Communication", "Hard to follow", "Mostly clear", "Clear; question answered", "Confident, clear and persuasive; question answered with evidence"]]
REFLECT = [("Civic and Community Engagement", ["Which advertising trick will you now spot? Give an example.", "What's one consumer right you didn't know before?"]), ("Being a Learner", ["Which test was most convincing, and why?"]),
           ("Personal Growth", ["Has this module changed any choice you make (sun cream, drinks, what you buy)?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I worked well with my crew", "I ran fair tests", "My verdicts were backed by evidence", "I followed the safety rules"]
CERT = dict(title="Certified Ad Buster", lines=["tested ten claims, from paper towels and sun cream to sports drinks and misleading graphs,", "and backed every verdict with evidence."], badge=["AD", "BUSTED"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run Ad Busters"],
          ["ad-busters-notebook.pdf", "Ad Busters Notebook (students)", "Student booklet for all ten lessons: badge and verdict tracker, home tasks"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each lesson"], ["answer-key.pdf", "Answer key", "Model answers, label maths, graph tricks and rights scenarios"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"], ["badge-stickers.pdf", "Badges", "Ten cut-out badges per crew"], ["verdict-cards.pdf", "Verdict cards", "Backed, not proven, misleading"],
          ["advert-cards.pdf", "Advert cards", "Lesson 1"], ["uv-test-card.pdf", "UV test card", "Lesson 4"], ["drink-labels.pdf", "Drink label cards", "Lessons 5 and 7"], ["graph-cards.pdf", "Graph cards", "Lesson 8"],
          ["rights-scenarios.pdf", "Consumer rights scenarios", "Lesson 9"], ["rubric.pdf", "Rubric", "Lesson 10 reports"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Certified Ad Buster"]]

THEME = dict(colors=dict(bg="#101820", card="#1D2B36", y="#FEE715", y2="#E5CF0C", w="#F4F7F5", mute="#97A6B1", r="#FF5A5F", t="#00C2A8", k="#101820"),
 words=dict(bgpat="con_bg.png", bgpat2="con_bg2.png", banner="con_banner.png", prefix="con_", tag="AD BUSTERS  ·  TEST %02d", ep="TEST %02d OF 10",
  series="CONSUMER SCIENCE   ·   AD BUSTERS   ·   FIOS LEARNING TY SCIENCE", mission="THE CLAIM", starter="SPOT THE CATCH", tps="THINK · PAIR · SHARE",
  polaroid="EXHIBIT", lab="TEST", safe="SAFETY", case_prefixes=["verdict"], case_stamp="VERDICT", note1="#FEE715", note2="#FFF59E",
  factfoot="TEST %02d  ·  THE SMALL PRINT", factink="#4D4400", before="BEFORE YOU BUY", next="NEXT TEST", close_big="AD BUSTED",
  close_text="Ten claims tested. Add your Ad Busters Notebook and reflection to your TY portfolio.", close_stamp="ALL BADGES",
  lab_prefixes=["lab"], remind="Remind students to bring their Ad Busters Notebook.", final_note="Announce the most convincing report, then hand out certificates.", case_phases=["Verdict"]))
