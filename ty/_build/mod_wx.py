from wx_lessons import LESSONS
ID = "weather"; FOLDER = "extreme-weather"; NUM = 9
MODNAME = "Module 9: Extreme Weather and Natural Disasters"; STORY = "Red Alert"
SHEET_PHASES = ("Red Alert",)

FACTS = {
 1: "Storm Éowyn's gust of 183 km/h at Mace Head, Co. Galway, in January 2025 provisionally broke an Irish record set in 1945.",
 2: "Meteorologists call a storm whose pressure drops by about 24 hPa in 24 hours a 'weather bomb'.",
 3: "The fastest wind ever measured, about 484 km/h, was recorded by radar inside a tornado in Oklahoma in 1999.",
 4: "1 mm of rain falling on 1 square metre is 1 litre of water.",
 5: "Lightning heats the air around it to about 30,000 °C: around five times hotter than the surface of the Sun.",
 6: "Each step up the earthquake magnitude scale releases about 32 times more energy.",
 7: "In 2010 ash from Iceland's Eyjafjallajökull volcano closed airspace across much of Europe, including Ireland.",
 8: "In the deep ocean a tsunami can travel at around 800 km/h, as fast as a jet plane.",
 9: "A weather report from Blacksod Point in Co. Mayo helped delay the D-Day landings in June 1944.",
 10: "Ireland's national weather service, now Met Éireann, was set up in 1936.",
}

PRINT_ONCE = ["Field Log: 24 copies (students keep it for all ten lessons).", "Badge stickers: 6 sheets (one per crew), cut out as earned.", "Red Alert cards: one page per lesson, 6 copies each (one per crew).", "Support pack: only the pages you need, when you need them."]
AL = "Red Alert cards (alert-cards.pdf), page %s"
PRINT = {
 1: [("Field Log (field-log.pdf)", "24", "One per student, kept all module. Print now."), ("Badge stickers (badge-stickers.pdf)", "6", "One sheet per crew; cut out badges as they're earned."),
     ("Warning cards (warning-cards.pdf)", "6 sets", "Cut out. One set per crew."), (AL % "1", "6", "One per crew."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", "Includes the graph grid."), ("Support pack page 1", "As needed", "")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), ("Barometer scales (barometer-scale.pdf)", "6", "Card is best. One per crew."), (AL % "2", "6", ""), ("Support pack page 2", "As needed", "")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), (AL % "3", "6", "Includes the school floor plan."), ("Support pack page 3", "As needed", "")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), ("Carraig Bay map (town-map.pdf)", "6", "One per crew. Kept for Lesson 10."), (AL % "4", "6", ""), ("Support pack page 4", "As needed", "")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), (AL % "5", "6", ""), ("Support pack page 5", "As needed", "")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), (AL % "6", "6", ""), ("Support pack page 6", "As needed", "")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), (AL % "7", "6", ""), ("Support pack page 7", "As needed", "")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", ""), (AL % "8", "6", ""), ("Support pack page 8", "As needed", "")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), (AL % "9", "6", "Includes the forecast chart."), ("Support pack page 9", "As needed", "Build cards for the three instruments.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the plan planner."), ("Carraig Bay map (town-map.pdf)", "6", "If not kept from Lesson 4."), ("Rubric (rubric.pdf)", "2", "Teacher and one panel member."),
      ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""), ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Plan frame.")],
}

BADGES = ["Warning Reader", "Pressure Pro", "Vortex Expert", "Flood Planner", "Lightning Safe", "Quake Ready", "Volcano Watcher", "Wave Expert", "Forecaster", "Emergency Planner"]

BOOKLET = dict(file="field-log.pdf", kind="Field log", title="Field Log", sub="Red Alert · keep this all module", blocks=[
 ("callout", "Welcome to Red Alert", ["Every lesson ends with an emergency in Carraig Bay, an invented town.", "Your crew uses that lesson's science to decide what's happening and what to do.", "A response backed by evidence earns a badge: stick it in below."]),
 ("table", ["Crew name", "", "Crew members", ""], [["My role", "", "Our crew logo idea", ""]], [.2, .3, .2, .3], 13),
 ("h", "Badge tracker"), ("table", ["Lesson", "Badge", "Earned? (stick or tick)", "The emergency"], [[str(i + 1), b, "", ""] for i, b in enumerate(BADGES)], [.1, .25, .25, .4], 14),
 ("pagebreak",), ("h", "Weather diary (Lessons 1 and 2 homework)"), ("table", ["Date", "Forecast or warning (met.ie)", "Barometer: rising, falling or steady?", "What the weather actually did"], [["", "", "", ""]] * 5, [.15, .3, .25, .3], 13),
 ("h", "My street flood-risk sketch (Lesson 4 homework)"), ("box", "Mark permeable and impermeable surfaces and where water would go", 60),
 ("pagebreak",), ("h", "Thunderstorm log (Lesson 5 homework)"), ("table", ["Date", "Flash-to-bang (s)", "Distance (km)"], [["", "", ""]] * 3, [.4, .3, .3], 10),
 ("h", "Instrument readings (Lesson 9 homework)"), ("table", ["Day", "Instrument", "Reading", "Weather"], [["", "", "", ""]] * 3, [.2, .25, .25, .3], 10),
 ("h", "Home emergency kit check (Lesson 10)"), ("lines", 5)])

ALERTS = [
 ("Lesson 1: Storm forecast", ["Met Éireann's forecast for Carraig Bay on Thursday: gusts of up to 110 km/h, heavy rain, trees likely to come down, some flooding near the coast, travel disruption likely."],
  ["Which warning colour fits best: yellow, orange or red? Why?", "List three actions Carraig Bay school should take.", "Who in the town might be most at risk?"], None),
 ("Lesson 2: Falling pressure", ["Barometer readings at Carraig Bay harbour (hPa): 09:00 1008 · 12:00 1001 · 15:00 992 · 18:00 983 · 21:00 975."],
  ["How much did the pressure fall in 12 hours?", "What kind of weather is coming? How do you know?", "Give two actions for harbour owners and two for families."], None),
 ("Lesson 3: Funnel cloud", ["A funnel cloud has been seen a few kilometres from Carraig Bay school. Strong winds are expected within minutes. Use the floor plan below."],
  ["Where should students and staff shelter? Mark it on the plan.", "Which places should everyone avoid? Why?", "What should happen once the danger has passed?"], "floor_plan"),
 ("Lesson 4: Rising river", ["After two days of heavy rain the River Carr is rising. Normal level 1.2 m · flood level 3.0 m. Readings: 1 pm 2.4 m · 2 pm 2.6 m · 3 pm 2.8 m. Rain is still falling. Use your Carraig Bay map."],
  ["If the river keeps rising at the same rate, when will it reach flood level?", "Which zones on the map (A to F) need a warning? Why?", "Give three actions for people in those zones."], None),
 ("Lesson 5: Storm at the pitch", ["An under-16 match is on at Carraig Bay GAA pitch. Flash-to-bang times: 7:02 pm 24 s · 7:06 pm 15 s · 7:10 pm 6 s."],
  ["Work out the storm's distance at each time.", "Is it coming closer or moving away? How fast?", "What should the referee, players and spectators do now?"], None),
 ("Lesson 6: Earthquake abroad", ["Carraig Bay TY students are visiting a museum abroad when the floor starts to shake. Glass cases rattle and objects fall from shelves."],
  ["What should everyone do during the shaking?", "What should they do once it stops?", "Why should they expect more shaking later?"], None),
 ("Lesson 7: Ash cloud", ["A volcano in Iceland has erupted explosively. Satellite images show an ash cloud high in the atmosphere drifting south-east towards Ireland. Carraig Bay students are due to fly to Spain tomorrow."],
  ["What is likely to happen to flights? Why?", "What advice would you give the students and their families?", "Why does an explosive eruption produce so much ash?"], None),
 ("Lesson 8: The sea draws back", ["On a school trip to a coast abroad, a strong earthquake is felt. A few minutes later the sea suddenly drains away from the beach, leaving fish flapping on the sand."],
  ["What is about to happen?", "What should everyone do, right now?", "When is it safe to return?"], None),
 ("Lesson 9: Event day", ["Carraig Bay school's outdoor sports day is on Saturday. Use the forecast chart below."],
  ["Describe the weather expected on Saturday, using the chart.", "Should the sports day go ahead, change or be cancelled? Why?", "What message would you send to parents?"], "forecast_chart"),
]

def _alert_blocks():
    b = []
    for i, (h, info, qs, image) in enumerate(ALERTS):
        if i: b.append(("pagebreak",))
        b += [("h", h), ("warn", "RED ALERT", info)]
        if image: b.append(("img", image, 0.78))
        b += [("bullets", qs), ("lines", 9 if not image else 4)]
    return b

PRINTABLES = [
 dict(file="badge-stickers.pdf", kind="Cut-out badges", title="Red Alert badges", sub="One sheet per crew · cut out each badge when it's earned", blocks=[("cutcards", ["<font size=9>ALERT %d</font><br/><font size=14><b>%s</b></font>" % (i + 1, b) for i, b in enumerate(BADGES)], 2, 36)]),
 dict(file="warning-cards.pdf", kind="Cut-out cards", title="Weather and warning cards", sub="Lesson 1 · one set per crew", blocks=[
   ("h", "Weather or climate?"), ("cutcards", ["It's snowing in Cavan this morning.", "Ireland has mild, wet winters.", "Yesterday's maximum was 24 °C in Kilkenny.", "The west of Ireland gets more rain than the east.", "A thunderstorm hit Cork at 4 pm.", "Irish summers are rarely very hot.", "Fog is closing Dublin Airport right now.", "The average July temperature in Ireland is mild."], 2, 18),
   ("h", "Which warning colour?"), ("cutcards", ["Some heavy showers; a few puddles on roads; take care.", "Gusts strong enough to bring down trees and power lines; travel disruption likely.", "Extreme winds expected; danger to life from flying debris; stay indoors.",
     "Frost and some icy patches on untreated roads overnight.", "Very heavy rain; flooding of homes and roads likely in some areas.", "Exceptional flooding; homes evacuated; danger to life."], 2, 20),
   ("small", "Suggested answers: yellow, orange, red, yellow, orange, red. These are classroom examples; Met Éireann sets real warnings using its own criteria (see met.ie).")]),
 dict(file="alert-cards.pdf", kind="Red Alert cards", title="Red Alert cards", sub="One page per lesson · one copy per crew", blocks=[]),
 dict(file="barometer-scale.pdf", kind="Template", title="Barometer scale", sub="Lesson 2 · cut out and fold along the dashed line so it stands up", blocks=[("img", "barometer_scale", 0.6)]),
 dict(file="town-map.pdf", kind="Map", title="Carraig Bay map", sub="Lessons 4 and 10 · an invented town", blocks=[("img", "town_map", 1.0)]),
]
PRINTABLES[2]["blocks"] = _alert_blocks()

SUPPORT = [
 ("warning colour card", [("table", ["Colour", "Meaning", "What to do"], [["Yellow", "Be aware: not unusual, but some local danger", "Keep an eye on the forecast; take care"], ["Orange", "Be prepared: dangerous weather that's not common", "Prepare; avoid unnecessary travel in the area"], ["Red", "Take action: rare and very dangerous", "Follow official advice; stay safe indoors"]], [.15, .45, .4], 16), ("small", "Check met.ie for the official descriptions.")]),
 ("barometer build card", [("img", "barometer", 0.75), ("steps", [("Balloon", "Cut the neck off a balloon and stretch it tight over the jar.", "Rubber band round the rim."), ("Pointer", "Tape one end of a straw to the middle of the balloon.", "The straw rests on the rim."), ("Scale", "Stand the scale behind the straw's far end.", "Mark the start."), ("Read", "Pressure falls: pointer moves down. Pressure rises: pointer moves up.", "Keep away from heat.")])]),
 ("tornado bottle results frame", [("table", ["Test", "Try 1 (s)", "Try 2 (s)", "Try 3 (s)", "Total (s)", "Average = total ÷ 3"], [["No swirl", "", "", "", "", ""], ["With swirl", "", "", "", "", ""]], [.2, .14, .14, .14, .14, .24], 16), ("callout", "Shelter rules", ["Lowest floor", "Small inner room or corridor", "Away from windows", "Cover your head"])]),
 ("map with flood plain shaded", [("img", "town_map", 0.9), ("p", "The flood plain is the low, flat land beside the river and the bay. Zones on it are most at risk.")]),
 ("static and storm distance helper", [("img", "lightning", 0.6), ("table", ["Seconds from flash to bang", "÷ 3", "= Distance (km)"], [["3", "3 ÷ 3", "1 km"], ["6", "", ""], ["15", "", ""], ["24", "", ""]], [.4, .3, .3], 9)]),
 ("strong and weak tower shapes", [("img", "towers", 0.85), ("p", "Triangles and a wide base make towers stronger. Tall, thin towers with square frames wobble and fall.")]),
 ("viscosity results frame", [("table", ["Liquid", "Try 1", "Try 2", "Try 3", "Average", "Rank (1 = runniest)"], [["Water", "", "", "", "", ""], ["Washing-up liquid", "", "", "", "", ""], ["Honey", "", "", "", "", ""], ["Golden syrup", "", "", "", "", ""]], [.26, .12, .12, .12, .14, .24], 12),
  ("p", "Conclusion frame: The most viscous liquid was … because it took the longest time. Warming the honey made it flow …")]),
 ("wave diagram and speed frame", [("img", "wave_parts", 0.85), ("callout", "Speed", ["Speed = distance ÷ time", "Example: 50 cm in 0.5 s = 100 cm/s"])]),
 ("instrument build cards", [("img", "instruments", 0.9), ("bullets", ["Rain gauge: cut-off bottle with the top turned upside down as a funnel; stones in the bottom; ruler taped on the side; zero at the top of the stones.", "Wind vane: card arrow with a big tail, pushed onto a straw; a pin through the straw into a pencil eraser; the pencil stuck upright in clay; mark N, E, S, W with a compass.", "Anemometer: four cups taped to two crossed straws; a pin through the middle into a pencil eraser; mark one cup; count turns in 30 seconds."])]),
 ("plan frame", [("table", ["Heading", "Our ideas"], [["The hazard and the science", ""], ["Who and where is at risk", ""], ["Before", ""], ["During", ""], ["After", ""]], [.3, .7], 24)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Every lesson ends with a Red Alert: an emergency in Carraig Bay, an invented town, that crews respond to using the science they've just learned. They finish by presenting a disaster response plan.",
 engage=["Real Irish events (Storm Éowyn, the 2010 ash cloud, Blacksod Point) make it feel close to home.", "Every lesson has a hands-on model: barometers, tornado bottles, run-off trays, static, jelly earthquakes, lava races, wave tanks.",
         "The Red Alert gives an urgent, practical reason to use the science, and a badge every lesson.", "Students learn safety skills they can actually use: warnings, lightning, floods and earthquakes."],
 dims=[["Civic and Community Engagement", "Weather warnings, flood risk and a community disaster plan (Lessons 1, 4 and 10)."], ["Being a Learner", "Models, fair tests and data every lesson."],
       ["Career Exploration", "Meteorology, climate science and emergency management (Lesson 9)."], ["Personal Growth", "Staying safe and presenting a plan (Lessons 5, 6 and 10)."]],
 scheme=BADGES[:9] + ["Emergency Planner: disaster response plan"],
 running=["Form crews of four in Lesson 1 and keep them all module.", "Lesson 6 needs jelly made the day before, in baking trays.", "Lesson 8 needs long clear tanks or boxes; tanks can be shared between crews.",
          "Lesson 9: an outdoor test of the instruments works best; check the weather!", "Sensitive topic: some students may have been affected by storms, floods or disasters. Keep the tone practical and supportive."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Lesson 10 disaster response plan, assessed with the rubric.", "Portfolio: the Field Log and the reflection sheet are both suitable for the TY portfolio."],
 check=["Warning colour descriptions: check met.ie for the current wording.", "Storm Éowyn gust figure (183 km/h) was reported by Met Éireann as provisional.", "The 1755 Lisbon tsunami reaching the south coast of Ireland is based on historical accounts.", "Safety advice (lightning, earthquakes, tsunamis) is general guidance; follow local official advice."])

KEY_INTRO = [("h", "Red Alert answers"), ("bullets", [
 "Alert 1: Orange fits best (dangerous, travel disruption, trees down). Actions: check met.ie, secure outdoor objects, plan for closure or early finish, avoid travel, check on vulnerable neighbours. Most at risk: elderly people, people living near the coast, people on the roads.",
 "Alert 2: Pressure fell 33 hPa (1008 to 975) in 12 hours: a deep, fast-developing storm. Actions: secure boats and moor them safely, tie down loose objects, charge phones, avoid the coast, check forecasts.",
 "Alert 3: Shelter in the ground-floor inner rooms (corridor and toilets in the middle of the building, away from windows). Avoid the hall (large windows and wide roof), upstairs rooms and outside walls. Afterwards: account for everyone, check for injuries, don't touch fallen power lines.",
 "Alert 4: Rising 0.2 m per hour from 2.8 m: flood level (3.0 m) in about 1 hour (around 4 pm). Warn zones A (riverside houses), B (caravan park on the flood plain) and C (car park by the river). Actions: move to higher ground, move cars, sandbags, never walk or drive through flood water.",
 "Alert 5: 8 km, 5 km, 2 km: coming closer, about 6 km in 8 minutes. Stop the match now; everyone indoors or into cars; not under trees or in the open; wait 30 minutes after the last thunder.",
 "Alert 6: During: drop, cover, hold on, away from glass cases and shelves. After: follow staff out calmly to an open space away from buildings; check for injuries; expect aftershocks.",
 "Alert 7: Flights are likely to be cancelled or delayed because ash can damage jet engines. Advice: check with the airline, follow official advice, have a backup plan. Explosive eruptions come from viscous, gas-rich magma that shatters into ash.",
 "Alert 8: A tsunami is about to arrive. Move immediately inland and uphill on foot; warn others; don't go to look at the seabed. Return only when officials say it's safe: more waves can follow.",
 "Alert 9: A deep low (960 hPa) with tightly packed isobars over Carraig Bay, gusts up to 100 km/h, heavy rain and an orange warning: postpone or move indoors. Message to parents: clear, early, with the new plan."])]

SHOP = [("Graph paper", "1 pack"), ("Glasses, card, basin (demonstration)", "1 set"), ("Plastic bottles 500 ml with lids", "6"), ("Glass jars, balloons, rubber bands, straws", "6 sets"),
        ("Pairs of 1.5 or 2 litre plastic bottles, tornado connectors (or washers and waterproof tape)", "6"), ("Food colouring", "1"), ("Trays (same size) for run-off", "3"), ("Soil, sand, plastic sheet or tile", "1 bag each"),
        ("Watering can or jug with holes, measuring jugs", "3"), ("Balloons, wool cloths, tissue, salt, pepper, empty cans", "6 sets"), ("Jelly (enough for six baking trays), baking trays", "6"),
        ("Dry spaghetti, mini marshmallows", "2 packs each"), ("Honey, golden syrup, washing-up liquid", "1 each"), ("Ramps (boards or trays)", "6"), ("Long clear plastic tanks or boxes", "3 to 6"),
        ("Paper cups, pins, pencils with erasers, modelling clay, compasses", "6 sets"), ("Stopwatches, rulers", "12 each"), ("Towels and trays", "6"), ("Large paper, markers", "As needed")]
SAFETY_GENERAL = ["Water activities (Lessons 2, 3, 4 and 8): work over trays; wipe spills at once.", "Hot water: only warm tap water; the teacher handles it; never boiling water in plastic bottles.",
                  "Balloons: check for latex allergies.", "Spaghetti snaps into sharp pieces; don't eat jelly, marshmallows or honey used in the lab; check food allergies.",
                  "Cut bottles and pins (Lesson 9): the teacher cuts bottles; tape sharp edges.", "Wellbeing: some students may have experienced storms, floods or disasters; keep discussion supportive."]
RUBRIC_INTRO = "Lesson 10 disaster response plans. Score each crew; the council picks the most convincing plan."
RUBRIC = [["Science", "No science used", "Some science mentioned", "Hazard explained correctly using module science", "Clear, accurate science that shapes the whole plan"],
          ["Before, during, after", "One stage only", "Two stages", "All three stages covered", "All three stages with specific, realistic actions"],
          ["People at risk", "Not considered", "Mentioned", "Vulnerable people and places identified", "Specific actions to protect vulnerable people"],
          ["Map and communication", "None", "Basic map or message", "Clear map with risk areas and shelters", "Clear map and a plan for warning everyone"],
          ["Presentation", "Hard to follow", "Mostly clear", "Clear; question answered", "Confident and convincing; question answered with evidence"]]
REFLECT = [("Being a Learner", ["Which model or experiment helped you understand a disaster best?", "What science from this module surprised you?"]), ("Civic and Community Engagement", ["What could your own community do to be better prepared?"]),
           ("Personal Growth", ["What will you do differently next time there's a red warning or a thunderstorm?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I worked well with my crew", "I used science to back up our responses", "I followed the safety rules", "I contributed to our disaster plan"]
CERT = dict(title="Red Alert Responder", lines=["responded to nine emergencies, from storms and floods to earthquakes and tsunamis,", "and presented a disaster response plan backed by science."], badge=["RED", "ALERT"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run Red Alert"],
          ["field-log.pdf", "Field Log (students)", "Student booklet for all ten lessons: badge tracker, weather diary and home tasks"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each lesson"], ["answer-key.pdf", "Answer key", "Model answers and every Red Alert"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"], ["alert-cards.pdf", "Red Alert cards", "One emergency for each of Lessons 1 to 9"],
          ["badge-stickers.pdf", "Badges", "Ten cut-out badges per crew"], ["warning-cards.pdf", "Weather and warning cards", "Lesson 1"], ["barometer-scale.pdf", "Barometer scale", "Lesson 2"],
          ["town-map.pdf", "Carraig Bay map", "Lessons 4 and 10"], ["rubric.pdf", "Rubric", "Lesson 10 plans"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Red Alert Responder"]]

THEME = dict(colors=dict(bg="#0D1B2A", card="#1B263B", y="#FFD60A", y2="#E6BF00", w="#E0E1DD", mute="#8D99AE", r="#E63946", t="#8ECAE6", k="#0D1B2A"),
 words=dict(bgpat="wx_bg.png", bgpat2="wx_bg2.png", banner="wx_banner.png", prefix="wx_", tag="RED ALERT  ·  BRIEFING %02d", ep="BRIEFING %02d OF 10",
  series="EXTREME WEATHER AND NATURAL DISASTERS   ·   RED ALERT   ·   FIOS LEARNING TY SCIENCE", mission="THE BRIEFING", starter="INCOMING", tps="THINK · PAIR · SHARE",
  polaroid="FIELD DATA", lab="LAB", safe="SAFETY", case_prefixes=["red alert"], case_stamp="RESPONDED", note1="#FFD60A", note2="#FFEB8A",
  factfoot="BRIEFING %02d  ·  FIELD NOTE", factink="#5A4A00", before="BEFORE YOU GO", next="NEXT BRIEFING", close_big="STAND DOWN",
  close_text="Ten briefings, ten badges. Add your Field Log and reflection to your TY portfolio.", close_stamp="ALL BADGES",
  lab_prefixes=["lab"], remind="Remind students to bring their Field Log.", final_note="Announce the council's choice, then hand out certificates.", case_phases=["Red Alert"]))
