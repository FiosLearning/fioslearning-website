"""What the planner knows about each set: interests (0 to 3), best and worst start months, lab lessons.

Interests: crime, food, show (fizz and tricks), space, build, sport, medicine, nature, climate, music, art, tech,
business, mind, debate, careers, research.
"""
SETS = {
    "kitchen-chemistry": ("food3 show1 business1", [], []),
    "climate-action-lab": ("climate3 debate1 business1", [], []),
    "engineering-challenge": ("build3 business1", [2, 3], []),
    "medical-detectives": ("medicine3 crime1 careers1", [], []),
    "wild-ireland": ("nature3 climate1", [9, 3, 4], [11, 12, 1]),
    "young-researcher": ("research3", [9, 1], []),
    "science-of-music": ("music3 build1 tech1", [], []),
    "grow-it-sell-it": ("business3 nature2 food1", [1, 2, 3, 4, 9], [10, 11, 12]),
    "fashion-lab": ("art3 climate1 business1", [], []),
    "ocean-ireland": ("nature2 climate2 build1", [3, 4, 9], []),
    "cryptid-files": ("crime3 nature2 debate1", [10], []),
    "ai-and-science": ("tech3 debate2", [], []),
    "lc-tasters": ("careers3", [12, 1, 2], []),
    "funfair-forces": ("build2 show2", [], []),
    "code-breakers": ("crime3 tech2", [], []),
    "electric-art": ("art3 tech2 build1", [11, 12], []),
    "rocket-week": ("space3 build2 show1", [4, 5, 9], [11, 12, 1, 2]),
    "sleep-science": ("mind3 sport2 medicine1", [], []),
    "science-on-stage": ("show3 debate1", [11, 5], []),
    "science-careers": ("careers3 medicine1 nature1", [], []),
    "bad-science": ("debate3 business1", [], []),
    "debates": ("debate3", [], []),
    "missions": ("build2 research1 tech1", [], []),
    "brain": ("mind3 research1 careers1", [], []),
    "csi": ("crime3 medicine1", [], []),
    "sport": ("sport3 medicine1 research1", [], []),
    "impossible": ("show3 mind1", [], []),
    "space": ("space3", [10, 11, 12, 1], []),
    "how-stuff-works": ("tech3 build1", [], []),
    "escape-room": ("crime3 show1", [], []),
    "consumer-science": ("debate2 business2 food1", [4, 5, 9], [11, 12, 1]),
    "extreme-weather": ("climate3 space1", [10, 11, 1, 2], []),
    "science-challenges": ("build3 show1", [], []),
    # the 14 modules added on 31 December 2026
    "ancient-ireland-lab": ("crime2 research2 nature1", [], []),
    "animal-minds": ("nature3 mind2", [], []),
    "beauty-lab": ("medicine2 business2 debate1", [], []),
    "flight-school": ("build3 space1 sport1", [], []),
    "future-city": ("climate3 build2 debate1", [], []),
    "game-makers": ("mind2 business2 tech1", [], []),
    "hidden-worlds": ("nature2 art2 research1", [4, 5, 9], [12, 1]),
    "jurassic-lab": ("nature3 research2", [], []),
    "masters-of-time": ("build2 space2", [], []),
    "mavericks-of-science": ("research2 debate2 careers1", [11], []),
    "movie-magic": ("show3 art2 build1", [], []),
    "robot-workshop": ("tech3 build3", [], []),
    "survival-island": ("nature2 medicine2 build2", [], []),
    "toy-factory": ("build3 business3", [10, 11], []),
}
# single lessons that aren't in a themed set
SINGLES = {
    "one-off-lessons": ["mind2 food1", "crime3 food1", "build3", "show3", "nature1 medicine2", "build3", "medicine3", "debate3", "sport1 nature1", "show2 debate1"],
    "more-one-off-lessons": ["crime3", "crime3 show1", "sport3 mind2", "show3", "space3 build2", "art2 show2", "show2 build1", "mind3 crime1"],
    "grab-and-go": ["tech3", "nature2 space1 crime1", "build2", "nature2 climate2", "show1", "nature2 medicine1", "research1", "research2", "crime3 tech1", "show2",
                    "nature2 art1", "research1", "nature2", "nature2 medicine2", "business3 careers1", "research1", "show1 research1", "tech1 show1", "show3", "show3"],
    "big-ideas-and-seasonal-lessons": ["nature2 debate2", "space3", "climate2 research1", "business2 research1", "show3 crime1", "space1 build2", "medicine2 show1", "build3"],
    "make-and-test-lessons": ["build3 sport1", "business3 show1", "business2 medicine1", "art3 build1", "build3 show1", "climate2 food2", "art1 show2", "space3 build2", "show3 art1"],
    "mystery-lessons": ["crime3 build1", "build2 debate1", "medicine2 debate2", "crime3 art3", "nature2 climate1", "medicine2 mind2", "space3 debate1", "nature3", "nature2 debate1"],
    "people-and-chance-lessons": ["research2 debate1", "research2 mind1", "mind3", "sport1 medicine1 mind2", "mind3 show1", "tech1 mind2", "sport3 research1", "mind3 sport1", "research2 show2"],
    "missions": ["build2 space1", "sport3 mind1", "build1 research2", "space3 build1", "build3", "show2", "tech3", "tech1 build1", "music3", "climate2 research1", "build2 show1",
                 "tech2 build2", "sport2 research1", "space2 build1", "sport3", "show2 research1", "build3", "build3 sport1", "build2 tech1", "build1 climate1", "sport1 research1", "art2 show1",
                 "food1 research1", "show2 research1", "tech2 food1", "show2 research1", "nature3", "medicine2 mind2", "sport3 medicine1", "nature3 climate1", "nature3 build1",
                 "build2 show1", "music1 research1", "climate2 build2", "art2 show2", "art2 build1", "food1 research1", "food2 research1", "build1 business1", "nature3", "medicine2 build2"],
}
# good first classes, for getting a group talking
STARTERS = ["more-one-off-lessons.7", "one-off-lessons.3", "grab-and-go.1", "one-off-lessons.9", "grab-and-go.3", "grab-and-go.7"]
# lab lessons in the original modules and missions, whose files don't say which room they need
LABS = {
    "consumer-science": [3, 6, 7], "csi": [3, 4, 5, 6, 8], "escape-room": [2, 3, 4, 5, 7], "extreme-weather": [3, 4, 7, 8],
    "how-stuff-works": [3, 4, 5], "impossible": [2, 4, 7], "science-challenges": [5, 8], "space": [4, 5], "sport": [3, 5],
    "missions": [6, 7, 9, 10, 18, 19, 20, 24, 25, 26, 30, 38, 39, 40],
}
# modules whose lessons stand alone, so a short block can use just the first few
PARTS = ["kitchen-chemistry", "wild-ireland", "missions", "brain", "sport", "impossible", "space", "how-stuff-works", "escape-room",
         "consumer-science", "extreme-weather", "science-challenges"]
