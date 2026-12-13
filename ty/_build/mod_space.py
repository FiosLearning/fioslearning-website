from space_lessons import LESSONS, PLANETS, MARS_SHOP
ID = "space"; FOLDER = "space"; NUM = 5
MODNAME = "Module 5: Space: The Final Frontier"; STORY = "Mission Control"
SHEET_PHASES = ("Mission badge",)

FACTS = {
 1: "Light from the Sun takes about 8 minutes and 20 seconds to reach the Earth.",
 2: "Kerry has an International Dark Sky Reserve, one of the darkest places to see stars in Europe, and Mayo has a Dark Sky Park.",
 3: "The Moon is drifting away from the Earth by about 3.8 cm every year.",
 4: "In 1610 Galileo used a small telescope to discover four moons orbiting Jupiter.",
 5: "Helium was discovered in the Sun's light in 1868, decades before it was found on Earth. It's named after Helios, the Greek word for the Sun.",
 6: "To escape the Earth's gravity a rocket must reach about 11.2 km per second: over 40,000 km/h.",
 7: "The International Space Station circles the Earth about every 90 minutes, so astronauts see around 16 sunrises a day.",
 8: "A day on Mars (a 'sol') lasts about 24 hours and 40 minutes.",
 9: "Astronomers have confirmed more than 5,000 planets orbiting other stars.",
 10: "Ireland signed up to the European Space Agency in 1975, the same year the agency was created.",
}

PRINT_ONCE = ["Mission Log: 24 copies (students keep it for all ten lessons).", "Badge stickers: 6 sheets (one per crew), cut out as earned.", "Support pack: only the pages you need, when you need them."]
PRINT = {
 1: [("Mission Log (mission-log.pdf)", "24", "One per student, kept all module. Print now."), ("Badge stickers (badge-stickers.pdf)", "6", "One sheet per crew; cut out badges as they're earned."),
     ("Planet cards (scale-cards.pdf)", "6 sets", "Cut out. One set per crew."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "Scale distances worked out.")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), ("Constellation cards (constellation-cards.pdf)", "6 sets", "One set per crew."), ("Support pack page 2", "As needed", "Labelled constellations.")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), ("Moon phase cards (moon-phase-cards.pdf)", "6 sets", "Cut out and shuffle. One set per crew."), ("Support pack page 3", "As needed", "Phase sheet with names.")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), ("Letter chart (letter-chart.pdf)", "1", "Put on the far wall for the badge."), ("Support pack page 4", "As needed", "Telescope build card.")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), ("Support pack page 5", "As needed", "Spectrum sketch sheet.")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), ("Support pack page 6", "As needed", "Speed calculation frame.")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), ("Mirror star sheet (mirror-star.pdf)", "24", "One per student for Station 2."), ("Support pack page 7", "As needed", "Effects and countermeasures card sort.")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", ""), ("Mars shop cards (mars-shop.pdf)", "6 sets", "Cut out. One set per crew."), ("Support pack page 8", "As needed", "Needs checklist.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", "Includes sample data and graph."), ("Support pack page 9", "As needed", "Light curve with axes and data.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the mission planner."), ("Rubric (rubric.pdf)", "3", "One per panel member."), ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""),
      ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Pitch frame.")],
}

BADGES = ["Scale Master", "Star Spotter", "Phase Ace", "Sharp Eye", "Spectrum Detective", "Lift-off", "Astronaut Ready", "Habitat Hero", "Planet Hunter", "Mission Commander"]
PHASES = ["New moon", "Waxing crescent", "First quarter", "Waxing gibbous", "Full moon", "Waning gibbous", "Last quarter", "Waning crescent"]

BOOKLET = dict(file="mission-log.pdf", kind="Mission log", title="Mission Log", sub="Mission Control · keep this all module", blocks=[
 ("callout", "Welcome to Mission Control", ["Your crew completes a mission every lesson.", "Complete it and you earn a mission badge: stick it in below.", "In Lesson 10 your crew pitches a real space mission."]),
 ("table", ["Crew name", "", "Crew members", ""], [["My role", "", "Our mission patch idea", ""]], [.2, .3, .2, .3], 13),
 ("h", "Badge tracker"), ("table", ["Lesson", "Badge", "Earned? (stick or tick)", "What we did"], [[str(i + 1), b, "", ""] for i, b in enumerate(BADGES)], [.1, .25, .25, .4], 14),
 ("pagebreak",), ("h", "Night sky log (Lesson 2 homework)"), ("table", ["Date", "Time", "Where", "What I saw"], [["", "", "", ""]] * 3, [.15, .12, .23, .5], 15),
 ("box", "Sketch the Plough and the Pole Star as you saw them", 50),
 ("h", "Moon diary (Lesson 3 homework)"), ("table", ["Night", "Sketch the Moon", "Phase name"], [["1", "", ""], ["2", "", ""], ["3", "", ""]], [.15, .5, .35], 22),
 ("pagebreak",), ("h", "Space questions I want answered"), ("lines", 6), ("h", "Ideas for our Lesson 10 mission"), ("lines", 8)])

PRINTABLES = [
 dict(file="badge-stickers.pdf", kind="Cut-out badges", title="Mission badges", sub="One sheet per crew · cut out each badge when it's earned", blocks=[("cutcards", ["<font size=9>MISSION %d</font><br/><font size=14><b>%s</b></font>" % (i + 1, b) for i, b in enumerate(BADGES)], 2, 36)]),
 dict(file="scale-cards.pdf", kind="Cut-out cards", title="Planet cards", sub="Lesson 1 · one set per crew · scale 1 AU = 1 m", blocks=[("cutcards", ["<font size=16><b>%s</b></font><br/>%s AU<br/>Place at <b>%s</b>" % (a, b, c) for a, b, c in PLANETS], 3, 34)]),
 dict(file="constellation-cards.pdf", kind="Cut-out cards", title="Constellation cards", sub="Lesson 2 · one set per crew · place over the bottom of a paper cup", blocks=[("img", "constellations", 1.0), ("small", "Cut out each circle, place it over the bottom of the cup and prick through each star.")]),
 dict(file="moon-phase-cards.pdf", kind="Cut-out cards", title="Moon phase cards", sub="Lesson 3 · cut out and shuffle · one set per crew", blocks=[("img", "phase_cards", 1.0), ("small", "As seen from Ireland (the northern hemisphere). Answers are in the answer key.")]),
 dict(file="letter-chart.pdf", kind="Chart", title="Sharp Eye letter chart", sub="Lesson 4 · put on the far wall", blocks=[("img", "letter_chart", 0.8)]),
 dict(file="mirror-star.pdf", kind="Lab sheet", title="Mirror star", sub="Lesson 7 · trace between the lines looking only in the mirror", blocks=[("img", "mirror_star", 0.85), ("p", "Times I went over the line: attempt 1 ______ &nbsp;&nbsp; attempt 2 ______")]),
 dict(file="mars-shop.pdf", kind="Cut-out cards", title="Mars shop", sub="Lesson 8 · 100 credits per crew · one set per crew", blocks=[("cutcards", ["<font size=12><b>%s</b></font><br/><br/><font size=16><b>%d credits</b></font>" % (n, c) for n, c in MARS_SHOP], 3, 30), ("small", "Costs are game credits for this activity, not real prices.")]),
]

SUPPORT = [
 ("scale distances worked out", [("table", ["Object", "Distance (AU)", "Model distance", "Tick when placed"], [[a, b, c, "☐"] for a, b, c in PLANETS], [.25, .25, .25, .25], 11), ("callout", "Remember the order", ["My Very Easy Method Just Speeds Up Naming", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune"])]),
 ("labelled constellations", [("img", "constellations", 1.0), ("callout", "Finding the Pole Star", ["Find the Plough (a saucepan shape).", "Follow the two stars at the end of the 'pan' upwards.", "The first bright star you reach is Polaris."])]),
 ("phase sheet with names", [("img", "moon_phases", 0.85), ("table", ["Position", "Phase name"], [[str(i + 1), p] for i, p in enumerate(PHASES)], [.3, .7])]),
 ("telescope build card", [("img", "telescope", 0.9), ("steps", [("Front lens", "The long-focus lens goes at the far end of the wide tube.", "It collects light."), ("Eye lens", "The short-focus lens goes at the end of the narrow tube.", "It magnifies."), ("Slide", "Slide the narrow tube in and out until the image is sharp.", ""), ("Never", "Never point it at the Sun.", "")])]),
 ("spectrum sketch sheet", [("p", "Mark where you see bright colours or lines on each rainbow strip."), ("img", "spectrum_strips", 1.0)]),
 ("speed calculation frame", [("table", ["Run", "Distance (m)", "Time (s)", "Speed = distance ÷ time"], [["Example", "4.5", "1.5", "4.5 ÷ 1.5 = 3 m/s"], ["1", "", "", ""], ["2", "", "", ""], ["3", "", "", ""]], [.15, .25, .25, .35], 14)]),
 ("effects and countermeasures card sort", [("cutcards", ["<b>Bones get weaker</b>", "Exercise every day with resistance machines", "<b>Muscles shrink</b>", "Treadmill with a harness", "<b>Fluid moves to the head</b>", "Thigh cuffs that keep more fluid in the legs", "<b>Feeling isolated</b>", "Video calls home, a strict routine", "<b>Radiation</b>", "Shielded sleeping areas, limited mission length"], 2, 22)]),
 ("needs checklist", [("table", ["Need", "Why astronauts need it", "Item that meets it"], [["Air", "To breathe", ""], ["Water", "Drinking, food, hygiene", ""], ["Food", "Energy", ""], ["Power", "Everything runs on it", ""], ["Shelter and warmth", "Mars averages about −60 °C", ""], ["Radiation protection", "Thin atmosphere", ""], ["Communication", "Contact with Earth", ""]], [.25, .4, .35], 12)]),
 ("light curve with axes and data", [("table", ["Time (s)", "0", "1", "2", "3", "4", "5", "6", "7", "8"], [["Brightness (%)", "100", "100", "97", "92", "91", "92", "97", "100", "100"]], [.19] + [.09] * 9, 9), ("axes", "Time (s)", "Brightness (%)", 0, 8, 1, 88, 102, 2, 260), ("p", "Plot each point, then join them. The dip shows the planet passing in front of the star.")]),
 ("pitch frame", [("table", ["Part", "Sentence starter"], [["Hook", "Imagine being the first people to …"], ["Mission", "Our mission will travel to … to find out …"], ["How", "We will send … because …"], ["Challenges", "The biggest challenge is … We'll solve it by …"], ["Ask", "Fund our mission because …"]], [.2, .8], 18)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Crews earn a mission badge every lesson and finish by pitching a space mission to Mission Control.",
 engage=["Every lesson is a 'mission' with a badge to earn, so there's a clear goal and a quick win each week.", "Students build and use real things: a corridor Solar System, constellation viewers, telescopes, spectroscopes, rockets.",
         "Personal challenges (astronaut training) and a team design brief (Mars habitat) mix physical, creative and scientific skills.", "Strong Irish links: dark-sky reserves, EIRSAT-1 and Ireland's membership of the European Space Agency."],
 dims=[["Being a Learner", "Models, measurements and investigations every lesson."], ["Career Exploration", "Space careers and Ireland's space sector (Lesson 9)."],
       ["Civic and Community Engagement", "Light pollution and protecting dark skies (Lesson 2)."], ["Personal Growth", "Astronaut training and a crew mission pitch (Lessons 7 and 10)."]],
 scheme=["Scale Master", "Star Spotter", "Phase Ace", "Sharp Eye", "Spectrum Detective", "Lift-off", "Astronaut Ready", "Habitat Hero (class vote)", "Planet Hunter", "Mission Commander: mission pitches"],
 running=["Form crews of four in Lesson 1 and keep them all module. Let each crew choose a name and design a mission patch.", "Give out the Mission Logs and badge sheets in Lesson 1; crews cut out and stick in badges as they earn them.",
          "Lesson 1 needs a corridor or yard at least 31 m long.", "Lessons 3, 5 and 9 work best in a darkened room.", "Lessons 4 and 5: never let anyone point a lens, telescope or spectroscope at the Sun.",
          "Lesson 6's canister rockets are a teacher demonstration outdoors, with safety glasses."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Lesson 10 mission pitch, assessed with the rubric.", "Portfolio: the Mission Log and the reflection sheet are both suitable for the TY portfolio."],
 check=["Never look at the Sun through any optical instrument.", "Lens kits vary: check focal lengths before Lesson 4.", "Mars shop costs are game credits, not real prices."])

KEY_INTRO = [("h", "Lesson 1: Scale Master answers"), ("bullets", ["Steps from Sun to Neptune: about 40 to 45 normal steps (30 m).", "Earth on this scale: about 0.085 mm across, smaller than a grain of sand.", "Nearest star on this scale: about 268 km, roughly Dublin to Cork."]),
 ("h", "Lesson 3: phase card order"), ("p", "C new, E waxing crescent, G first quarter, A waxing gibbous, H full, D waning gibbous, B last quarter, F waning crescent."), ("h", "Lesson 9: sample light curve"), ("p", "The dip is about 9% (from 100% to 91%), lasting about 4 seconds as the large planet crosses.")]

SHOP = [("Tape measures (30 m) or till roll", "2"), ("Masking tape", "3 rolls"), ("Paper cups", "30"), ("Pins or thumbtacks, Blu Tack", "1 pack each"), ("Torches", "6"), ("Lamp with a bare bulb", "2"), ("Polystyrene balls and pencils", "24"),
        ("Convex lenses: long focus (300 to 500 mm) and short focus (50 to 100 mm)", "6 pairs"), ("Cardboard tubes that slide inside each other", "6 pairs"), ("Old CDs or DVDs", "6"), ("Black card, kitchen foil", "1 pack each"),
        ("Long balloons", "1 pack"), ("String or fishing line, straws", "1 each"), ("Stopwatches", "12"), ("Film canisters with snap-in lids, effervescent tablets (teacher demo)", "6"), ("Safety glasses", "24"),
        ("Thick gloves, nuts and bolts, small building blocks, small mirrors", "6 sets"), ("Large paper, markers, card, scissors", "As needed"), ("Balls of different sizes on sticks", "3 per crew"), ("Phones with a light-sensor app (optional)", "6")]
SAFETY_GENERAL = ["Never look at the Sun through a lens, telescope, spectroscope or binoculars: permanent eye damage.", "Lenses left in sunlight can focus heat and start fires.", "Darkened rooms: keep cables tidy and walkways clear.",
                  "Canister rockets: teacher demonstration outdoors, safety glasses on, everyone at least 3 m back; never lean over an unlaunched canister.", "Cut CDs can have sharp edges: the teacher cuts them.", "Check for latex allergies before using balloons."]
RUBRIC_INTRO = "Lesson 10 mission pitches. Panel members score each crew; the highest total gets the mission funded."
RUBRIC = [["Science", "No science used", "Some science mentioned", "Science from the module used correctly", "Science used clearly and accurately throughout"],
          ["Challenges and solutions", "None identified", "One challenge", "Three challenges with solutions", "Three well-explained challenges with realistic solutions"],
          ["Mission plan", "Unclear", "Destination and goal clear", "Clear plan: crew or robots, spacecraft, timeline", "Detailed, realistic and well justified"],
          ["Persuasion", "Hard to follow", "Mostly clear", "Clear and convincing", "Confident, engaging, strong reason to fund"],
          ["Teamwork and questions", "One person does everything", "Most of the crew involved", "Everyone involved; question answered", "Smooth crew pitch; question answered with evidence"]]
REFLECT = [("Being a Learner", ["Which mission did you enjoy most, and why?", "What's the most surprising thing you learned about space?"]), ("Personal Growth", ["How did you contribute to your crew?"]),
           ("Career Exploration", ["Would you consider a space-related career? Which one?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I worked well with my crew", "I took part in every mission", "I used the science accurately", "I followed safety rules (especially the Sun)"]
CERT = dict(title="Mission Control Graduate", lines=["completed ten missions, from building the Solar System down a corridor to hunting for exoplanets,", "and pitched a space mission to Mission Control."], badge=["MISSION", "COMPLETE"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run Mission Control"],
          ["mission-log.pdf", "Mission Log (students)", "Student booklet for all ten lessons: badge tracker, sky and Moon diaries"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each lesson"], ["answer-key.pdf", "Answer key", "Model answers and badge answers"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"], ["badge-stickers.pdf", "Mission badges", "Ten cut-out badges per crew"],
          ["scale-cards.pdf", "Planet cards", "Lesson 1 scale model"], ["constellation-cards.pdf", "Constellation cards", "Lesson 2 viewers"], ["moon-phase-cards.pdf", "Moon phase cards", "Lesson 3 card sort"],
          ["letter-chart.pdf", "Letter chart", "Lesson 4 Sharp Eye badge"], ["mirror-star.pdf", "Mirror star", "Lesson 7 astronaut training"], ["mars-shop.pdf", "Mars shop cards", "Lesson 8 habitat budget"],
          ["rubric.pdf", "Rubric", "Lesson 10 mission pitches"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Mission Control Graduate"]]

THEME = dict(colors=dict(bg="#05081A", card="#121A3A", y="#FFD166", y2="#F5BE3A", w="#F4F6FF", mute="#8D97C2", r="#EF476F", t="#06D6A0", k="#05081A"),
 words=dict(bgpat="space_bg.png", bgpat2="space_bg2.png", banner="space_banner.png", prefix="space_", tag="MISSION CONTROL  ·  MISSION %02d", ep="MISSION %02d OF 10",
  series="SPACE: THE FINAL FRONTIER   ·   MISSION CONTROL   ·   FIOS LEARNING TY SCIENCE", mission="MISSION BRIEFING", starter="COUNTDOWN", tps="THINK · PAIR · SHARE",
  polaroid="MISSION FILE", lab="LAUNCH", safe="SAFETY CHECK", case_prefixes=["mission badge"], case_stamp="BADGE EARNED", note1="#FFD166", note2="#FFE6A3",
  factfoot="MISSION %02d  ·  SPACE FACT FILE", factink="#5A4200", before="BEFORE YOU GO", next="NEXT MISSION", close_big="MISSION COMPLETE",
  close_text="Ten missions, ten badges. Add your Mission Log and reflection to your TY portfolio.", close_stamp="ALL BADGES",
  lab_prefixes=["launch"], remind="Remind students to bring their Mission Log.", final_note="Announce the funded mission, then hand out certificates.", case_phases=["Mission badge"]))
