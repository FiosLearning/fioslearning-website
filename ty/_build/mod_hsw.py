from hsw_lessons import LESSONS
ID = "howstuff"; FOLDER = "how-stuff-works"; NUM = 6
MODNAME = "Module 6: How Stuff Works"; STORY = "Reverse Engineers"
SHEET_PHASES = ("Engineer stamp",)

FACTS = {
 1: "A smartphone contains dozens of different chemical elements, including tiny amounts of gold.",
 2: "Touchscreens were first described in 1965 by E. A. Johnson, an engineer working on air traffic control in England.",
 3: "Speakers and microphones are built the same way: a magnet, a coil and a cone. A speaker can even work as a microphone.",
 4: "Michael Faraday built the first electric motor in 1821.",
 5: "Early fridges used toxic gases such as ammonia. Modern refrigerants are much safer.",
 6: "The story goes that engineer Percy Spencer invented the microwave oven in the 1940s after a chocolate bar in his pocket melted while he worked near radar equipment.",
 7: "The 'safety bicycle', with a chain and two equal-sized wheels, appeared in the 1880s and replaced the penny-farthing.",
 8: "Your eye works like a camera: the image on the back of your eye is upside down, and your brain flips it.",
 9: "Light in a fibre-optic cable travels at about 200,000 km every second: about two-thirds of its speed in a vacuum.",
 10: "The word 'engineer' comes from the Latin 'ingenium', meaning cleverness.",
}

PRINT_ONCE = ["Engineer's Notebook: 24 copies (students keep it for all ten lessons).", "Stamp sheets: 6 (one per crew), cut out as earned.", "Support pack: only the pages you need, when you need them."]
PRINT = {
 1: [("Engineer's Notebook (engineers-notebook.pdf)", "24", "One per student, kept all module. Print now."), ("Stamp sheets (stamp-sheet.pdf)", "6", "One per crew; cut out stamps as they're earned."),
     ("Parts cards (parts-cards.pdf)", "6 sets", "One set per crew."), ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Support pack page 1", "As needed", "Input, process, output frame.")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), ("Support pack page 2", "As needed", "Materials table with predictions.")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", "Includes the graph."), ("Support pack page 3", "As needed", "Results table and axes.")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "12", "One per pair."), ("Support pack page 4", "As needed", "Motor build card.")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), ("Support pack page 5", "As needed", "Fridge loop with word bank.")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), ("Spectrum cards (spectrum-cards.pdf)", "6 sets", "Cut out and shuffle. One set per crew."), ("Support pack page 6", "As needed", "Calculation frame.")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", ""), ("Support pack page 7", "As needed", "Gear calculation frame.")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "12", "One per pair."), ("Support pack page 8", "As needed", "Pinhole camera build card.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), ("Binary cards (binary-cards.pdf)", "6 sets", "Cut out. One set per crew."), ("Support pack page 9", "As needed", "Binary table.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the expo planner."), ("Rubric (rubric.pdf)", "2", "Teacher and one helper."), ("Visitor feedback slips (feedback-slips.pdf)", "4 sheets", "Cut out. Enough for visitors."),
      ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""), ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Exhibit frame.")],
}

STAMPS = ["Teardown", "Touch Tech", "Sound Engineer", "Motor Maker", "Cool Customer", "Wave Measurer", "Gear Head", "Sharp Shooter", "Code Breaker", "Chief Engineer"]

BOOKLET = dict(file="engineers-notebook.pdf", kind="Engineer's notebook", title="Engineer's Notebook", sub="Reverse Engineers · keep this all module", blocks=[
 ("callout", "Welcome to Reverse Engineers", ["Every lesson your crew takes apart or builds something to find out how it works.", "Complete the job and you earn an engineer stamp: stick it in below.", "In Lesson 10 your crew runs an exhibit at the How It Works Expo."]),
 ("table", ["Crew name", "", "Crew members", ""], [["My role", "", "Our crew logo idea", ""]], [.2, .3, .2, .3], 13),
 ("h", "Stamp tracker"), ("table", ["Lesson", "Stamp", "Earned? (stick or tick)", "What we did"], [[str(i + 1), b, "", ""] for i, b in enumerate(STAMPS)], [.1, .25, .25, .4], 14),
 ("pagebreak",), ("h", "Teardown sketch (Lesson 1)"), ("box", "Sketch and label the inside of your device", 95),
 ("h", "Devices I found at home"), ("table", ["Device", "Input", "Process", "Output"], [["", "", "", ""]] * 3, [.25, .25, .25, .25], 12),
 ("pagebreak",), ("h", "Motor count (Lesson 4 homework)"), ("table", ["Room", "Devices with motors", "Number"], [["Kitchen", "", ""], ["Living room", "", ""], ["Bedroom", "", ""], ["Bathroom", "", ""], ["Other", "", ""]], [.25, .55, .2], 12),
 ("h", "My best design idea"), ("box", "Something I'd like to invent or improve, and how it would work", 60),
 ("h", "Ideas for our expo exhibit"), ("lines", 5)])

PARTS = [("Circuit board", "Green or brown board with metal tracks", "Holds and connects the components"), ("Microchip", "Small black square or rectangle with legs or none", "The 'brain': processes signals"),
         ("Switch or button", "Rubber pads or clicky buttons over metal contacts", "Input: completes a circuit when pressed"), ("LED", "Tiny bulb with two legs, often coloured", "Output: gives out light"),
         ("Infrared LED", "Clear or dark LED at the front of a remote", "Output: sends invisible light signals"), ("Resistor", "Small tube with coloured stripes", "Controls how much current flows"),
         ("Capacitor", "Small can or disc shape, often with + and − marks", "Stores a little charge for a short time"), ("Motor", "Metal cylinder with a spinning shaft", "Output: turns electricity into movement"),
         ("Speaker or buzzer", "Round, with a cone or a flat disc", "Output: makes sound"), ("Spring", "Coiled metal", "Pushes a part back into place"),
         ("Battery contacts", "Metal springs or plates in the battery box", "Connect the battery to the circuit"), ("Wires or ribbon cable", "Coloured wires or a flat strip of many wires", "Carry current between parts")]
SPECTRUM = [("Radio waves", "Longest wavelength", "Radio, TV"), ("Microwaves", "", "Cooking, mobile phones, Wi-Fi"), ("Infrared", "", "Remote controls, heat cameras"), ("Visible light", "", "Seeing, cameras, fibre optics"),
            ("Ultraviolet", "", "Sun tans, security marking"), ("X-rays", "", "Seeing bones in hospital"), ("Gamma rays", "Shortest wavelength", "Killing cancer cells, sterilising equipment")]

PRINTABLES = [
 dict(file="stamp-sheet.pdf", kind="Cut-out stamps", title="Engineer stamps", sub="One sheet per crew · cut out each stamp when it's earned", blocks=[("cutcards", ["<font size=9>JOB %d</font><br/><font size=14><b>%s</b></font>" % (i + 1, b) for i, b in enumerate(STAMPS)], 2, 36)]),
 dict(file="parts-cards.pdf", kind="Cut-out cards", title="Parts cards", sub="Lesson 1 · one set per crew · match each card to a part you find", blocks=[("cutcards", ["<font size=12><b>%s</b></font><br/><font size=9>Looks like: %s</font><br/><font size=9>Job: %s</font>" % p for p in PARTS], 3, 32)]),
 dict(file="spectrum-cards.pdf", kind="Cut-out cards", title="Spectrum cards", sub="Lesson 6 · cut out and shuffle · put in order, longest wavelength first", blocks=[("cutcards", ["<font size=14><b>%s</b></font><br/><font size=9>Used for: %s</font>" % (n, u) for n, _, u in SPECTRUM], 2, 28), ("small", "Order: radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays.")]),
 dict(file="binary-cards.pdf", kind="Cut-out cards", title="Binary cards", sub="Lesson 9 · one set per crew · cut out the five cards", blocks=[("img", "binary_cards", 1.0), ("small", "Each card shows its value as dots. Lay them in order 16, 8, 4, 2, 1. Face up = 1, face down = 0.")]),
 dict(file="feedback-slips.pdf", kind="Cut-out slips", title="Visitor feedback slips", sub="Lesson 10 · cut out · one per visitor per exhibit", blocks=[("cutcards", ["<b>Exhibit:</b> ____________________<br/><br/><b>One thing I learned:</b><br/>__________________________________<br/><br/><b>One question I still have:</b><br/>__________________________________<br/><br/><b>Score out of 5 (circle):</b>  1   2   3   4   5"] * 6, 2, 62)]),
]

SUPPORT = [
 ("input, process, output frame", [("table", ["Input", "Process", "Output"], [["Example (TV remote): button press", "The chip picks the right code", "Infrared light signal"], ["My device:", "", ""]], [.33, .34, .33], 22),
  ("table", ["Part", "Clue to spot it"], [[a, b] for a, b, _ in PARTS[:8]], [.3, .7])]),
 ("materials table with predictions", [("table", ["Material", "Conductor or insulator?", "Prediction", "Result"], [["Kitchen foil", "Conductor", "Works", ""], ["Paper", "Insulator", "Doesn't work", ""], ["Plastic ruler", "Insulator", "Doesn't work", ""], ["Wooden pencil", "Insulator", "Doesn't work", ""], ["Metal spoon", "Conductor", "Works (best when held)", ""], ["Wool glove", "Insulator", "Doesn't work", ""], ["Damp cotton bud", "Conductor", "Works", ""], ["Sausage (in bag)", "Conductor", "Try it!", ""]], [.25, .25, .25, .25], 10)]),
 ("results table and axes", [("table", ["Turns", "Clips (try 1)", "Clips (try 2)", "Clips (try 3)", "Average = total ÷ 3"], [[str(t), "", "", "", ""] for t in (10, 20, 30, 40)], [.2, .2, .2, .2, .2], 11), ("axes", "Number of turns", "Average clips lifted", 0, 50, 10, 0, 20, 2, 230), ("p", "Plot each average as a point, then draw a line of best fit.")]),
 ("motor build card", [("img", "motor", 0.75), ("steps", [("Glasses", "Put on safety glasses.", ""), ("Stack", "Stand the battery, negative (flat) end down, on the magnet.", ""), ("Bend", "Bend the wire into a loop that rests on the top of the battery.", "Ends just touch the magnet's side."), ("Let go", "Release gently. Adjust if it doesn't spin.", "Run for a few seconds only: it gets hot.")])]),
 ("fridge loop with word bank", [("img", "fridge", 0.75), ("callout", "Word bank", ["evaporates · condenses · compressor · inside · outside · takes in heat · gives out heat"]),
  ("table", ["Where", "What the refrigerant does"], [["Inside the fridge", "It ______________ and ______________"], ["The compressor", "______________ the gas and pumps it round"], ["At the back (outside)", "It ______________ and ______________"]], [.35, .65], 14)]),
 ("calculation frame", [("table", ["Step", "Working"], [["1. Distance between melted spots (cm)", ""], ["2. Wavelength = 2 × distance (cm)", ""], ["3. Wavelength in metres = cm ÷ 100", ""], ["4. Frequency (on the oven label)", "2,450,000,000 Hz"], ["5. Speed = frequency × wavelength", ""]], [.5, .5], 16),
  ("callout", "Worked example", ["Spots 6 cm apart, so the wavelength is 12 cm = 0.12 m.", "Speed = 2,450,000,000 × 0.12 = 294,000,000 m/s."])]),
 ("gear calculation frame", [("callout", "Worked example", ["Front 48 teeth, back 16 teeth: gear ratio = 48 ÷ 16 = 3.", "Wheel circumference 2.1 m: distance = 3 × 2.1 = 6.3 m per pedal turn."]),
  ("table", ["Front teeth", "Back teeth", "Ratio = front ÷ back", "Circumference (m)", "Distance = ratio × circumference"], [["", "", "", "", ""]] * 3, [.18, .18, .2, .2, .24], 16)]),
 ("pinhole camera build card", [("img", "pinhole", 0.8), ("steps", [("Cut", "Cut the tube about 5 cm from the closed end.", "Ask the teacher for help."), ("Screen", "Tape tracing paper over the short piece's open end.", ""), ("Rejoin", "Tape the long piece back on, so the screen is inside.", ""), ("Pinhole", "Foil over the closed end; one tiny pin hole in the centre.", ""), ("Look", "Dark cloth over your head; point at a bright window.", "Never at the Sun.")])]),
 ("binary table", [("table", ["Number", "16", "8", "4", "2", "1"], [[str(n)] + list(format(n, "05b")) for n in range(0, 16)], [.25, .15, .15, .15, .15, .15], 7), ("p", "Pattern: the 1s column switches every number, the 2s column every two numbers, the 4s column every four…")]),
 ("exhibit frame", [("table", ["Heading", "What we'll say or show"], [["What is it?", ""], ["What's inside?", ""], ["How does it work?", ""], ["Try it!", ""], ["Fun fact", ""]], [.25, .75], 24)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Crews earn an engineer stamp every lesson and finish by running a How It Works Expo.",
 engage=["Every lesson is hands-on: taking things apart, building motors and cameras, testing materials on real touchscreens.", "Students learn how the devices they use every day actually work: phones, speakers, fridges, microwaves, bikes, the internet.",
         "An engineer stamp every lesson gives a quick, clear win.", "The expo gives a real audience and a reason to understand things well enough to explain them."],
 dims=[["Being a Learner", "Investigations and builds every lesson."], ["Career Exploration", "Technology careers and apprenticeships (Lesson 9)."],
       ["Civic and Community Engagement", "Repair and e-waste (Lesson 1), heat pumps (Lesson 5), the expo for junior students (Lesson 10)."], ["Personal Growth", "Running and presenting an exhibit (Lesson 10)."]],
 scheme=STAMPS[:9] + ["Chief Engineer: How It Works Expo"],
 running=["Form crews of four in Lesson 1 and keep them all module.", "Collect old battery-powered devices a week before Lesson 1. Remove all batteries and check every device yourself.",
          "Lesson 6's chocolate experiment is a teacher demonstration with the school microwave (check school policy).", "Lesson 7 needs a bike with gears (with the owner's permission).",
          "Lesson 8 needs crisp tubes or shoeboxes: ask students to bring them in.", "Lesson 10: invite a junior class if you can."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Lesson 10 expo exhibit, assessed with the rubric and visitor feedback.", "Portfolio: the Engineer's Notebook and the reflection sheet are both suitable for the TY portfolio."],
 check=["No mains devices and no devices with built-in batteries for teardowns.", "Neodymium magnets: keep away from pacemakers, phones and bank cards.", "Microwave demonstration: teacher only, never run empty."])

KEY_INTRO = [("h", "Lesson 2: expected material results"), ("p", "Work: foil, metal spoon (best when held), damp cotton bud, sausage. Don't work: paper, plastic, wood, wool glove."),
 ("h", "Lesson 6: example calculation"), ("p", "Spots about 6 cm apart, so the wavelength is about 12 cm = 0.12 m. Speed = 2,450,000,000 × 0.12 ≈ 294,000,000 m/s."),
 ("h", "Lesson 9: Code Breaker stamp"), ("p", "01000 00101 01100 01100 01111 = 8, 5, 12, 12, 15 = HELLO.")]

SHOP = [("Old battery-powered devices (batteries removed)", "6"), ("Small screwdriver sets", "6"), ("Safety glasses", "24"), ("Trays or tubs for screws", "6"), ("Tablets or phones with a drawing app (with permission)", "6"),
        ("Kitchen foil, cotton buds, tape", "1 each"), ("Large iron nails (10 cm)", "6"), ("Insulated copper wire", "10 m"), ("AA batteries and holders", "18"), ("Paper clips", "1 box"),
        ("Neodymium disc magnets (about 12 mm)", "12"), ("Bare copper wire (about 1 mm)", "5 m"), ("Pliers", "6"), ("Thermometers or temperature probes", "12"), ("Insulation materials (bubble wrap, cotton wool, polystyrene)", "As needed"),
        ("Paper cups", "30"), ("Chocolate bars (flat), plate (teacher demo)", "2"), ("Bike with gears (borrowed)", "1"), ("Crisp tubes or shoeboxes, tracing paper, black card", "12"), ("Torches, clear plastic bottles", "6")]
SAFETY_GENERAL = ["Teardowns: batteries out, no mains devices, no devices with built-in or swollen batteries; safety glasses on.", "Electromagnets and motors: low voltage (single AA cells) only; short runs because wires get hot.",
                  "Neodymium magnets snap together and pinch: keep apart, and away from pacemakers, phones and bank cards.", "Microwave demonstration: teacher only, never run empty, no metal inside, let food cool.",
                  "Bikes: fingers away from chains and spokes; bike secure on a bench or stand.", "Never look at the Sun through a pinhole camera or lens.", "Water near electrics: battery torches only, wipe spills."]
RUBRIC_INTRO = "Lesson 10 expo. Score each crew's exhibit; add visitor feedback when giving comments."
RUBRIC = [["Science", "No science explained", "Some correct science", "Device explained correctly using module science", "Clear, accurate explanation with key words used well"],
          ["Demonstration or model", "None", "Something to look at", "A working demonstration or model", "Engaging demonstration visitors can try safely"],
          ["Diagram or poster", "Missing", "Basic", "Clear and labelled", "Clear, labelled and easy for a younger student to follow"],
          ["Communication", "Hard to follow", "Mostly clear", "Clear for the audience", "Confident, adapted to each visitor, answers questions well"],
          ["Teamwork and safety", "One person does everything", "Most of the crew involved", "Everyone involved; safe set-up", "Smooth teamwork; safety well managed"]]
REFLECT = [("Being a Learner", ["Which job did you enjoy most, and why?", "Which device do you now understand that you didn't before?"]), ("Personal Growth", ["How did you contribute to your crew's expo exhibit?"]),
           ("Career Exploration", ["Would you consider an engineering or technology career or apprenticeship? Which one?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I worked well with my crew", "I took part in every job", "I explained the science accurately", "I followed the safety rules"]
CERT = dict(title="Certified Reverse Engineer", lines=["completed ten jobs, from tearing down old tech to building motors, cameras and codes,", "and explained how it works at the How It Works Expo."], badge=["ALL JOBS", "DONE"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run Reverse Engineers"],
          ["engineers-notebook.pdf", "Engineer's Notebook (students)", "Student booklet for all ten lessons: stamp tracker, sketches and home tasks"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety notes", "Hazards and control measures for each lesson"], ["answer-key.pdf", "Answer key", "Model answers and stamp answers"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"], ["stamp-sheet.pdf", "Engineer stamps", "Ten cut-out stamps per crew"],
          ["parts-cards.pdf", "Parts cards", "Lesson 1 teardown"], ["spectrum-cards.pdf", "Spectrum cards", "Lesson 6 card sort"], ["binary-cards.pdf", "Binary cards", "Lesson 9 code breakers"],
          ["feedback-slips.pdf", "Visitor feedback slips", "Lesson 10 expo"], ["rubric.pdf", "Rubric", "Lesson 10 expo"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Certified Reverse Engineer"]]

THEME = dict(colors=dict(bg="#0B2545", card="#13315C", y="#F9C80E", y2="#E0B000", w="#EEF4ED", mute="#8DA9C4", r="#F86624", t="#3BCEAC", k="#0B2545"),
 words=dict(bgpat="hsw_bg.png", bgpat2="hsw_bg2.png", banner="hsw_banner.png", prefix="hsw_", tag="REVERSE ENGINEERS  ·  JOB %02d", ep="JOB %02d OF 10",
  series="HOW STUFF WORKS   ·   REVERSE ENGINEERS   ·   FIOS LEARNING TY SCIENCE", mission="THE BRIEF", starter="WARM-UP", tps="THINK · PAIR · SHARE",
  polaroid="BLUEPRINT", lab="WORKSHOP", safe="SAFETY FIRST", case_prefixes=["engineer stamp"], case_stamp="STAMPED", note1="#F9C80E", note2="#FFE58A",
  factfoot="JOB %02d  ·  HOW IT WORKS FILE", factink="#5A4500", before="CLOCK OUT", next="NEXT JOB", close_big="ALL JOBS DONE",
  close_text="Ten jobs, ten stamps. Add your Engineer's Notebook and reflection to your TY portfolio.", close_stamp="ALL STAMPS",
  lab_prefixes=["workshop"], remind="Remind students to bring their Engineer's Notebook.", final_note="Read out visitor feedback, then hand out certificates.", case_phases=["Engineer stamp"]))
