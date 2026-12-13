from brain_lessons import LESSONS
ID = "brain"; FOLDER = "brain"; NUM = 1
MODNAME = "Module 1: Brain Games and Psychology"; STORY = "The Brain Games League"
SHEET_PHASES = ("League challenge",)

FACTS = {
 1: "Your brain is about 2% of your body's mass but uses roughly 20% of its energy.",
 2: "Each of your eyes has a blind spot where there are no light-sensitive cells at all. Your brain paints over it.",
 3: "In 1956 psychologist George Miller suggested short-term memory holds about 7 items. Newer research suggests nearer 4 chunks.",
 4: "The fastest nerve signals in your body travel at up to about 120 metres per second: over 400 km/h.",
 5: "The Stroop effect is named after John Ridley Stroop, who published it in 1935.",
 6: "Your tongue detects five basic tastes: sweet, sour, salty, bitter and umami. Most of the rest of 'flavour' is smell.",
 7: "During the teenage years the body clock shifts later, so melatonin, the sleep hormone, is released later at night.",
 8: "In Solomon Asch's experiments, about three out of four people went along with an obviously wrong group answer at least once.",
 9: "Your brain keeps rewiring itself all through life. This is called neuroplasticity: practice really does change your brain.",
 10: "The first psychology laboratory was set up by Wilhelm Wundt in Leipzig, Germany, in 1879.",
}

PRINT_ONCE = ["Brain Lab Notebook: 24 copies (students keep it for all ten lessons).", "League table poster: 1 copy, put it on the wall.", "Support pack: only the pages you need, when you need them."]
PRINT = {
 1: [("Brain Lab Notebook (brain-lab-notebook.pdf)", "24", "One per student, kept all module. Print now."), ("League table poster (league-table.pdf)", "1", "Put it on the wall; update it every lesson."),
     ("L01 worksheet", "24", ""), ("L01 activity sheet", "24", ""), ("Brain part function cards (brain-cards.pdf)", "6 sets", "Cut out. One set per team."), ("Support pack page 1", "As needed", "Labelled brain diagram.")],
 2: [("L02 worksheet", "24", ""), ("L02 activity sheet", "24", ""), ("Illusion sheet (illusions.pdf)", "12", "One per pair. Includes the blind spot card."), ("Support pack page 2", "As needed", "Prediction tick table.")],
 3: [("L03 worksheet", "24", ""), ("L03 activity sheet", "24", ""), ("Memory lists (memory-lists.pdf)", "1", "Teacher copy to show; or put on the board. Keep hidden until each round."), ("Support pack page 3", "As needed", "Memory palace route.")],
 4: [("L04 worksheet", "24", ""), ("L04 activity sheet", "24", ""), ("Support pack page 4", "As needed", "Calculation frame.")],
 5: [("L05 worksheet", "24", ""), ("L05 activity sheet", "24", ""), ("Stroop cards (stroop-cards.pdf)", "12 sets", "Print in COLOUR. One set per pair. Or show on the board."), ("Support pack page 5", "As needed", "Results table with example.")],
 6: [("L06 worksheet", "24", ""), ("L06 activity sheet", "24", ""), ("Station cards (station-cards.pdf)", "1", "One card per station."), ("Support pack page 6", "As needed", "Two-point tick table.")],
 7: [("L07 worksheet", "24", ""), ("L07 activity sheet", "24", "Includes the sample data and graph."), ("Support pack page 7", "As needed", "Graph with axes drawn.")],
 8: [("L08 worksheet", "24", ""), ("L08 activity sheet", "24", ""), ("Asch line cards (asch-cards.pdf)", "1", "Teacher copy; show on the board. Page 7 is the volunteer brief."), ("Advert cards (advert-cards.pdf)", "6 sets", "One set per team."), ("Support pack page 8", "As needed", "Technique checklist.")],
 9: [("L09 worksheet", "24", ""), ("L09 activity sheet", "24", ""), ("Career cards (career-cards.pdf)", "6 sets", "Cut out. One set per team."), ("Support pack page 9", "As needed", "Pulse counting sheet.")],
 10: [("L10 worksheet", "24", ""), ("L10 activity sheet", "24", "Includes the planner and results table."), ("Rubric (rubric.pdf)", "6", "One per team, for the teacher."), ("Portfolio reflection (portfolio-reflection.pdf)", "24", ""),
      ("Certificate (certificate.pdf)", "24", "Optional. Card looks good."), ("Support pack page 10", "As needed", "Worked example plan.")],
}

BRAIN_CARDS = [("Plans and makes decisions", "Frontal lobe"), ("Controls movements you choose to make", "Frontal lobe"), ("Feels touch, pressure and pain", "Parietal lobe"), ("Knows where your body parts are", "Parietal lobe"),
               ("Hearing", "Temporal lobe"), ("Understanding speech", "Temporal lobe"), ("Storing new memories", "Temporal lobe"), ("Seeing", "Occipital lobe"), ("Recognising shapes and colours", "Occipital lobe"),
               ("Balance", "Cerebellum"), ("Smooth, coordinated movement", "Cerebellum"), ("Breathing and heart rate", "Brain stem")]
LIST_A = ["Elephant", "Guitar", "Pizza", "Rocket", "Umbrella", "Candle", "Volcano", "Toothbrush", "Penguin", "Ladder", "Football", "Diamond", "Cactus", "Helicopter", "Sandwich", "Kangaroo", "Telescope", "Bucket", "Tractor", "Crown"]
LIST_B = ["Giraffe", "Trumpet", "Burger", "Submarine", "Scarf", "Lantern", "Iceberg", "Hairbrush", "Octopus", "Bicycle", "Hurley", "Ruby", "Mushroom", "Balloon", "Pancake", "Koala", "Microscope", "Kettle", "Robot", "Anchor"]
ASCH = [("B", None), ("A", None), ("C", "A"), ("B", None), ("A", "C"), ("C", "B")]
ADS = [("NEUROZAP GUMMIES", "Clinically proven* to make you SMARTER in just 7 days!", "*Tested on 12 people"),
       ("VORTEXA KICKS", "Worn by three of Ireland's top influencers. ONLY 50 PAIRS LEFT!", "Limited edition"),
       ("FOCUSFUEL+", "Join over 1 million students who study smarter with FocusFuel+.", "Contains caffeine"),
       ("GLOWMOSS FACE WASH", "4.9 stars from 12,000 reviews. Everyone's switching!", "Reviews collected on our own website"),
       ("STUDYROCKET APP", "9 out of 10 teachers recommend StudyRocket*", "*Of the 10 teachers we asked"),
       ("AQUANOVA WATER", "With activated hydro-ions for sharper concentration. Offer ends midnight!", "Hydro-ions: our name for water")]
CAREERS = [("I help people with mental health difficulties using talking therapies. I usually need a psychology degree and a doctorate.", "Clinical psychologist"),
           ("I work with schools to help students with learning or behaviour difficulties.", "Educational psychologist"),
           ("I help athletes handle pressure, focus and confidence before big games.", "Sports psychologist"),
           ("I study how the brain and nerves work, often in a laboratory.", "Neuroscientist"),
           ("I help people get back to everyday activities after illness or injury, like getting dressed or going back to work.", "Occupational therapist"),
           ("I'm a nurse who cares for people with mental health conditions, in hospitals or the community.", "Psychiatric (mental health) nurse"),
           ("I help students in school with subject choices, college applications and personal problems.", "Guidance counsellor")]

BOOKLET = dict(file="brain-lab-notebook.pdf", kind="Lab notebook", title="Brain Lab Notebook", sub="The Brain Games League · keep this all module", blocks=[
 ("callout", "Welcome to the Brain Lab", ["For ten weeks you are both the test subject and the scientist.", "Every lesson, your team competes in a League challenge. Points go on the league table.", "Record your own results in My Brain Profile. Only you need to see them."]),
 ("h", "Lab rules"), ("bullets", ["Everyone gives consent before being tested, and can stop at any time.", "Results are private unless you choose to share them.", "No one is laughed at for a result: brains are different, not better or worse.", "Never taste anything in the lab."]),
 ("h", "Map of the brain"), ("img", "brain_parts", 0.8),
 ("pagebreak",), ("h", "My Brain Profile"), ("table", ["Lesson", "Test", "My result"], [["1", "Brain parts I can name (out of 6)", ""], ["2", "Illusions that fooled me (out of 3)", ""], ["2", "My blind spot distance (cm)", ""], ["3", "Memory Round 1 / Round 2 (out of 20)", ""], ["4", "Class time per person in the chain (s)", ""], ["5", "My Stroop delay (s)", ""], ["6", "Smells identified (out of 6)", ""], ["6", "Fingertip two-point threshold (mm)", ""], ["7", "My best sleep tip", ""], ["8", "Persuasion techniques I can name", ""], ["9", "Heart rate change after slow breathing (bpm)", ""], ["10", "Our experiment's conclusion", ""]], [.1, .55, .35], 11),
 ("pagebreak",), ("h", "The Brain Games League table"), ("p", "Write your team names, then add the points after each League challenge."),
 ("table", ["Team", "L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8", "L9", "L10", "Total"], [[""] * 12 for _ in range(6)], [.2] + [.065] * 10 + [.15], 12),
 ("space", 10), ("h", "My sleep diary (optional and private)"), ("table", ["Night", "Went to sleep", "Woke up", "Hours", "Screen in last hour? (Y/N)", "How I felt next day (1 to 5)"], [[d, "", "", "", "", ""] for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]], [.12, .17, .17, .12, .22, .2], 9),
 ("pagebreak",), ("h", "Experiment ideas for Lesson 10"), ("p", "Jot down ideas for your own experiment as the module goes on. Which test did you find most interesting? What would you change about it?"), ("lines", 10)])

PRINTABLES = [
 dict(file="brain-cards.pdf", kind="Cut-out cards", title="Brain part function cards", sub="Lesson 1 · one set per team · cut along the lines", blocks=[("cutcards", ["<b>%s</b>" % c for c, _ in BRAIN_CARDS], 3, 30), ("space", 10), ("small", "Answers are in the answer key.")]),
 dict(file="illusions.pdf", kind="Lab sheet", title="Illusion sheet", sub="Lesson 2 · one per pair", blocks=[("h", "Illusion 1: which line is longer?"), ("img", "illusion_lines", 0.8), ("h", "Illusion 2: which centre circle is bigger?"), ("img", "illusion_circles", 0.8),
   ("pagebreak",), ("h", "Illusion 3: what do you see?"), ("img", "kanizsa", 0.5), ("h", "Blind spot card"), ("p", "Hold at arm's length. Close your LEFT eye. Stare at the cross with your RIGHT eye. Move the card slowly towards you until the dot disappears."), ("img", "blindspot", 1.0)]),
 dict(file="memory-lists.pdf", kind="Teacher sheet", title="Memory lists", sub="Lesson 3 · show one list at a time · keep hidden until the round starts", blocks=[
   ("h", "Round 1: List A"), ("cutcards", ["<font size=15><b>%s</b></font>" % w for w in LIST_A], 4, 22), ("pagebreak",), ("h", "Round 2: List B"), ("cutcards", ["<font size=15><b>%s</b></font>" % w for w in LIST_B], 4, 22),
   ("pagebreak",), ("h", "Starter number (show for 5 seconds)"), ("p", "<font size=26><b>7 0 9 3 1 8 4 6 2 5</b></font>"), ("h", "League challenge: Memory Relay numbers (one per team)"),
   ("table", ["Team", "Number (show for 10 seconds)"], [["1", "4 1 9 2 0 7 3 8 6 5 1 2"], ["2", "8 3 6 0 2 9 5 1 7 4 3 0"], ["3", "2 7 5 8 1 3 0 6 9 4 8 7"], ["4", "6 0 4 3 9 1 8 2 5 7 0 6"], ["5", "9 5 2 7 4 6 1 3 0 8 2 9"], ["6", "3 8 1 5 6 2 7 9 4 0 5 3"]], [.15, .85])]),
 dict(file="stroop-cards.pdf", kind="Lab sheet", title="Stroop cards", sub="Lesson 5 · PRINT IN COLOUR · one set per pair", blocks=[("h", "Card 1: matching (name the ink colour)"), ("img", "stroop_match", 0.95), ("h", "Card 2: clashing (name the INK colour, not the word)"), ("img", "stroop_clash1", 0.95),
   ("pagebreak",), ("h", "Card 3: League challenge (clashing)"), ("img", "stroop_clash2", 0.95), ("small", "If you can't print in colour, show these cards on the board instead.")]),
 dict(file="station-cards.pdf", kind="Station cards", title="Sense station cards", sub="Lesson 6 · one card per station", blocks=[
   ("callout", "STATION 1: SUPER SNIFFER", ["Waft each pot towards your nose with your hand. Don't put your nose right in.", "Write what you think each smell is. NO TASTING.", "Put the lid back on each pot."]), ("space", 20),
   ("callout", "STATION 2: TWO-POINT TOUCH", ["Your partner closes their eyes.", "Touch their skin gently with ONE or TWO points. They say 'one' or 'two'.", "Start at 40 mm and get closer. Find the smallest gap they still feel as two.", "Test fingertip, palm, back of hand and forearm."]), ("space", 20),
   ("callout", "STATION 3: HOT OR COLD?", ["Put one hand in the cold bowl and one in the warm bowl for 30 seconds.", "Then put BOTH hands in the middle (lukewarm) bowl.", "How does each hand feel? Record it.", "Dry your hands before you leave."])]),
 dict(file="asch-cards.pdf", kind="Teacher sheet", title="Line test cards", sub="Lesson 8 · show one trial at a time on the board", blocks=sum([[("h", "Trial %d: which line, A, B or C, matches line X?" % (i + 1)), ("img", "asch_%d" % (i + 1), 0.95), ("pagebreak",)] for i in range(6)], []) + [
   ("h", "Teacher: volunteer brief (do not show)"), ("table", ["Trial", "Correct answer", "Briefed volunteers say"], [[str(i + 1), c, w or c + " (correct)"] for i, (c, w) in enumerate(ASCH)], [.2, .35, .45]),
   ("bullets", ["Brief four volunteers before the lesson. They answer first, out loud, in turn.", "Choose one confident student who agrees to take part in a 'vision test'. They answer last.", "Debrief immediately: explain the set-up, thank them, and point out that most people in Asch's study conformed at least once.", "Never use a student who might be upset or embarrassed."])]),
 dict(file="advert-cards.pdf", kind="Cut-out cards", title="Advert cards", sub="Lesson 8 · invented products · one set per team", blocks=[("cutcards", ["<font size=14><b>%d. %s</b></font><br/><br/>%s<br/><br/><font size=8>%s</font>" % (i + 1, a, b, c) for i, (a, b, c) in enumerate(ADS)], 2, 58), ("small", "All products and brands on these cards are invented for this lesson.")]),
 dict(file="career-cards.pdf", kind="Cut-out cards", title="Career cards", sub="Lesson 9 · Career Who Am I? · fold the answer under", blocks=[("cutcards", ["%s<br/><br/><font size=8>Answer: <b>%s</b></font>" % (c, a) for c, a in CAREERS], 2, 38)]),
 dict(file="league-table.pdf", kind="Poster", title="The Brain Games League", sub="Put on the wall · update after every lesson", land=True, blocks=[("table", ["Team", "L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8", "L9", "L10", "TOTAL"], [[""] * 12 for _ in range(6)], [.2] + [.065] * 10 + [.15], 20),
   ("space", 8), ("small", "Points per challenge: 1st 5, 2nd 4, 3rd 3, 4th 2, 5th and 6th 1. Lessons 3, 6, 7 and 9 score per correct answer instead.")]),
]

SUPPORT = [
 ("labelled brain", [("img", "brain_parts", 0.8), ("table", ["Part", "Main jobs"], [["Frontal lobe", "Planning, decisions, movement you choose"], ["Parietal lobe", "Touch, pressure, knowing where your body is"], ["Temporal lobe", "Hearing, understanding speech, memory"], ["Occipital lobe", "Seeing"], ["Cerebellum", "Balance and coordination"], ["Brain stem", "Breathing, heart rate, sleep and waking"]], [.3, .7])]),
 ("prediction tick table", [("p", "Tick your prediction BEFORE you measure. Then write what you measured."), ("table", ["Illusion", "First looks longer / bigger", "Second looks longer / bigger", "They look the same", "What I measured"], [["1: lines", "☐", "☐", "☐", ""], ["2: circles", "☐", "☐", "☐", ""]], [.16, .2, .2, .18, .26], 18),
   ("callout", "Remember", ["The illusion fools your brain, not the ruler.", "If your measurement and your prediction are different, the illusion worked!"])]),
 ("memory palace route", [("p", "Use this route through a house. Picture each item at one stop. Make the picture strange, funny or huge."), ("table", ["Stop", "Place", "Item I put there", "My crazy picture"], [[str(i + 1), p, "", ""] for i, p in enumerate(["Front door", "Hall", "Stairs", "Kitchen", "Fridge", "Sofa", "TV", "Bathroom", "Bed", "Window"])], [.08, .2, .3, .42], 12)]),
 ("calculation frame", [("table", ["Step", "Example", "Our class"], [["Number of people", "24", ""], ["Average time (s)", "6.0", ""], ["Time per person = time ÷ people", "6.0 ÷ 24 = 0.25 s", ""], ["Distance per person (m)", "1.5", ""], ["Speed = distance ÷ time", "1.5 ÷ 0.25 = 6 m/s", ""]], [.4, .3, .3], 14)]),
 ("results table with example", [("table", ["Card", "Example: Aoife", "Me"], [["Matching card (s)", "15", ""], ["Clashing card (s)", "24", ""], ["Stroop delay = clashing − matching", "24 − 15 = 9 s", ""]], [.45, .3, .25], 14),
   ("table", ["Task", "Example: Aoife", "Me"], [["Separately (s)", "18", ""], ["Alternating (s)", "29", ""], ["Switching cost = alternating − separately", "29 − 18 = 11 s", ""]], [.45, .3, .25], 14)]),
 ("two-point tick table", [("p", "Tick 'two' if your partner felt two points. Find the smallest gap with a tick."), ("table", ["Body area", "40 mm", "30 mm", "20 mm", "10 mm", "5 mm", "2 mm"], [[a, "", "", "", "", "", ""] for a in ["Fingertip", "Palm", "Back of hand", "Forearm"]], [.22] + [.13] * 6, 14)]),
 ("graph with axes drawn", [("axes", "Hours of sleep", "Ruler drop distance (cm)", 5, 10, 0.5, 10, 26, 2, 300), ("callout", "Sentence starters", ["As hours of sleep increase, the ruler drop distance …", "This means students who slept more had … reactions.", "This doesn't prove sleep causes it because …"])]),
 ("technique checklist", [("table", ["Technique", "What it means", "Look for words like"], [["Bandwagon", "Everyone is doing it, so you should too", "'Join millions', 'everyone's switching'"], ["Scarcity", "Buy now before it's gone", "'Only 3 left', 'ends midnight'"], ["Endorsement", "A famous or trusted person likes it", "'Influencers wear', 'teachers recommend'"], ["Science-y claim", "Sounds scientific but isn't explained or proven", "'Clinically proven', 'activated', 'formula'"], ["Social proof", "Lots of other people approve", "'4.9 stars', 'thousands of reviews'"]], [.2, .4, .4], 14)]),
 ("pulse counting sheet", [("p", "Two fingers on the inside of your wrist, below your thumb. Count for 15 seconds. Multiply by 4."), ("table", ["", "Beats in 15 s", "× 4", "= beats per minute"], [["Before", "", "× 4", ""], ["After", "", "× 4", ""]], [.25, .25, .2, .3], 20), ("p", "Change = before − after = ________ beats per minute")]),
 ("worked example plan", [("table", ["Part", "Example: music and memory"], [["Question", "Does music affect how many words people remember?"], ["Hypothesis", "People will remember fewer words with music playing."], ["Independent variable", "Music or silence"], ["Dependent variable", "Number of words remembered out of 15"], ["Kept the same", "Same list length, 45 s to study, 60 s to write, same room"], ["Consent script", "'We'd like to test your memory. It takes 3 minutes. You can stop at any time and your score is anonymous. Are you happy to take part?'"]], [.25, .75], 14)]),
]

GUIDE = dict(about="Each lesson is one hour and has a PowerPoint, a lesson plan, a worksheet and an activity sheet. Students keep a Brain Lab Notebook, and teams compete all module in the Brain Games League.",
 engage=["Students test their own brains every lesson: the results are about them, which is what keeps TY students interested.", "A league table on the wall gives a reason to care every single week; points come from short, fast challenges, not written work.", "Almost every activity is physical, social or a game: building, racing, sniffing, measuring.", "Every lesson opens with a puzzle or surprise and closes with a 'Next time' teaser."],
 dims=[["Being a Learner", "Fair tests in every lesson; predictions vs measurements; designing and running an experiment in Lesson 10."], ["Personal Growth", "Sleep and stress science (Lessons 7 and 9); presenting in Lesson 10; teamwork in the league."],
       ["Civic and Community Engagement", "Persuasion, advertising honesty and peer pressure (Lesson 8); research ethics and consent."], ["Career Exploration", "Careers in psychology, neuroscience, therapy and guidance (Lesson 9), with a career profile."]],
 scheme=["Brain Part Race", "Illusion Designers (class vote)", "Memory Relay", "Fastest Team Chain", "Stroop Speed Round", "Super Sniffer", "Myth or Fact", "Honest Ad Challenge (class vote)", "Career Who Am I?", "League final: experiment presentations"],
 running=["Give out the Brain Lab Notebooks in Lesson 1 and collect them at the end of each lesson if they might go missing.", "Put the league table poster on the wall and update it at the end of every lesson. Points: 5, 4, 3, 2, 1, 1, unless the lesson says otherwise.",
          "Keep teams the same all module so the league means something; mix abilities in each team.", "Personal results stay private. Only team scores go on the league table.",
          "Lesson 8 needs four volunteers briefed before the lesson (see asch-cards.pdf, page 7).", "Lesson 9 touches on stress: know who your school's guidance counsellor is before the lesson."],
 assessment=["Formative: success criteria and an exit ticket every lesson; questioning; worksheet and activity sheets.", "Summative: the Lesson 10 experiment presentation, assessed with the rubric.", "Portfolio: the Brain Lab Notebook and the reflection sheet are both suitable for the TY portfolio."],
 check=["Lesson 8 uses a mild deception: read the guidance on choosing and debriefing the volunteer.", "Lessons 7 and 9 touch on sleep, stress and wellbeing: follow your school's wellbeing and child protection policies.", "All products in the advert cards and all people in sample data are invented."])

KEY_INTRO = [("h", "League scoring"), ("p", "Most challenges: 1st place 5 points, 2nd 4, 3rd 3, 4th 2, 5th and 6th 1. Lesson 3: 1 point per correct digit. Lesson 6: 1 point per correct smell. Lesson 7: 1 point per correct myth or fact. Lesson 9: 1 point per correct career. Lesson 10: rubric total."),
 ("h", "Lesson 1: brain part cards"), ("table", ["Card", "Answer"], [[a, b] for a, b in BRAIN_CARDS], [.6, .4]),
 ("h", "Lesson 7: Myth or Fact"), ("table", ["Statement", "Answer"], [["You can fully catch up all lost sleep at the weekend", "Myth"], ["Screens before bed can delay sleep", "Fact"], ["Teenagers need more sleep than adults", "Fact"], ["A cool, dark room helps sleep", "Fact"], ["Everyone needs exactly 8 hours", "Myth: needs vary; 8 to 10 is recommended for teenagers"], ["Caffeine in the afternoon can affect sleep that night", "Fact"], ["Teenagers who sleep late are just lazy", "Myth: the body clock shifts later"], ["Daylight in the morning helps reset the body clock", "Fact"]], [.7, .3]),
 ("h", "Lesson 8: line test answers"), ("table", ["Trial", "Correct", "Briefed volunteers say"], [[str(i + 1), c, w or "the correct answer"] for i, (c, w) in enumerate(ASCH)], [.2, .3, .5]),
 ("h", "Lesson 9: career cards"), ("table", ["Clue", "Career"], [[c, a] for c, a in CAREERS], [.7, .3])]

SHOP = [("Modelling clay, six colours", "6 packs"), ("Cocktail sticks and paper for flags", "1 box"), ("Stopwatches", "12"), ("Rulers (30 cm)", "24"), ("Metre sticks or tape measures", "6"), ("Calculators", "12"),
        ("Small opaque pots or film canisters with lids", "6"), ("Cotton wool", "1 bag"), ("Scents: vanilla essence, peppermint essence, lemon juice, ground coffee, vinegar, cinnamon", "small amount of each"),
        ("Paper clips (to bend into two-point testers)", "1 box"), ("Three bowls and a thermometer", "1 set"), ("Ice", "1 bag"), ("Paper towels", "2 rolls"), ("Coloured pens", "6 sets"),
        ("Plain paper", "1 ream"), ("Graph paper", "1 pack"), ("Speaker or phone for music (Lesson 10)", "1"), ("Colour printing for Stroop cards", "12 sets")]
SAFETY_GENERAL = ["No tasting at any point in the module.", "Check for scent allergies before Lesson 6.", "Personal results, especially sleep, heart rate and memory scores, are private; only team scores are shared.",
                  "Anyone can opt out of any test about themselves and act as timekeeper or recorder instead.", "Lesson 8's deception must be followed by an immediate, positive debrief.",
                  "Signpost support in Lesson 9: the school guidance counsellor, Jigsaw (jigsaw.ie), spunout.ie and free text support at 50808."]
RUBRIC_INTRO = "Lesson 10 experiment presentations. Each team's rubric total is added to the league table for the final."
RUBRIC = [["Question and hypothesis", "Unclear question", "Clear question", "Clear question and testable hypothesis", "Clear, interesting question with a precise hypothesis"],
          ["Fair test and ethics", "Variables unclear; no consent", "Variables named; consent asked", "Variables controlled; clear consent script", "Well controlled, ethical, and limitations planned for"],
          ["Data", "Fewer than 4 participants", "4 to 5 participants, recorded", "6 or more participants, averages calculated", "Clear table and averages, patterns spotted"],
          ["Conclusion and evaluation", "No conclusion", "Conclusion stated", "Conclusion linked to data, one limitation", "Conclusion, limitations and improvements explained"],
          ["Presentation and teamwork", "Hard to follow", "Mostly clear", "Clear, within time, everyone involved", "Confident, engaging and well timed"]]
REFLECT = [("Being a Learner", ["Which brain test surprised you most, and why?", "What did you learn about how to run a fair experiment?"]), ("Personal Growth", ["What is one thing you'll change about how you study, sleep or handle stress?", "How did you contribute to your team?"]),
           ("Civic and Community Engagement", ["How will you spot persuasion in adverts or online from now on?"]), ("Career Exploration", ["Would you consider a career linked to psychology or the brain? Why or why not?"]), ("Looking ahead", ["Set one goal for your next TY module."])]
RATE = ["I worked well with my team", "I took part in the tests", "I explained my results clearly", "I respected other people's privacy"]
CERT = dict(title="Certified Brain Scientist", lines=["took part in the Brain Games League, testing memory, perception, attention, senses and reactions,", "and designed and ran their own psychology experiment."], badge=["BRAIN", "LAB"])
EXTRAS = [["teacher-guide.pdf", "Teacher guide", "Overview, TY Programme Statement links, scheme of work and how to run the league"],
          ["brain-lab-notebook.pdf", "Brain Lab Notebook (students)", "Student booklet for all ten lessons: profile, league table, sleep diary"],
          ["printing-checklist.pdf", "Printing checklist", "Everything to print, lesson by lesson, with copies for a class of 24"],
          ["equipment-and-preparation.pdf", "Equipment and preparation", "Shopping list for a class of 24, and lesson-by-lesson set-up"],
          ["safety-notes.pdf", "Safety and wellbeing notes", "Hazards, wellbeing and control measures for each lesson"],
          ["answer-key.pdf", "Answer key", "Model answers, card answers and league scoring"],
          ["support-pack.pdf", "Support pack", "Differentiation sheets: one page per lesson"],
          ["league-table.pdf", "League table poster", "Wall poster for the Brain Games League"],
          ["brain-cards.pdf", "Brain part cards", "Lesson 1 cut-out function cards"], ["illusions.pdf", "Illusion sheet", "Lesson 2 illusions and blind spot card"],
          ["memory-lists.pdf", "Memory lists", "Lesson 3 word lists and relay numbers"], ["stroop-cards.pdf", "Stroop cards", "Lesson 5 colour cards (print in colour)"],
          ["station-cards.pdf", "Sense station cards", "Lesson 6 station instructions"], ["asch-cards.pdf", "Line test cards", "Lesson 8 conformity demo and volunteer brief"],
          ["advert-cards.pdf", "Advert cards", "Lesson 8 invented adverts"], ["career-cards.pdf", "Career cards", "Lesson 9 Career Who Am I?"],
          ["rubric.pdf", "Rubric", "Lesson 10 experiment presentations"], ["portfolio-reflection.pdf", "Portfolio reflection", "End-of-module reflection"], ["certificate.pdf", "Certificate", "Certified Brain Scientist"]]

THEME = dict(colors=dict(bg="#120E2B", card="#221C4A", y="#2DE2E6", y2="#1FC3C7", w="#F3F0FF", mute="#9C95C9", r="#FF3EA5", t="#FFE45E", k="#120E2B"),
 words=dict(bgpat="brain_bg.png", bgpat2="brain_bg2.png", banner="brain_banner.png", prefix="brain_", tag="BRAIN LAB  ·  LEVEL %02d", ep="LEVEL %02d OF 10",
  series="BRAIN GAMES AND PSYCHOLOGY   ·   THE BRAIN GAMES LEAGUE   ·   FIOS LEARNING TY SCIENCE", mission="MISSION BRIEFING", starter="BRAIN WARM-UP", tps="THINK · PAIR · SHARE",
  polaroid="LAB NOTE", lab="LAB TIME", safe="STAY SAFE", case_prefixes=["league update"], case_stamp="LEAGUE UPDATE", note1="#FF8CC8", note2="#FFC4E1",
  factfoot="BRAIN LAB  ·  LEVEL %02d  ·  BRAIN FACT FILE", factink="#0B4F52", before="BEFORE YOU GO", next="NEXT TIME IN THE BRAIN LAB", close_big="GAME COMPLETE",
  close_text="You've been the subject and the scientist. Add your Brain Lab Notebook and reflection to your TY portfolio.", close_stamp="CHAMPIONS",
  lab_prefixes=["activity", "challenge"], remind="Remind students to bring their Brain Lab Notebook.", final_note="Announce the Brain Games League champions, then hand out certificates.", case_phases=["League challenge"]))
