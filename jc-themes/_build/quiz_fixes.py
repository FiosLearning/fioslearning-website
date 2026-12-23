"""Changes to the questions taken from the FIOS chapter quizzes, for the unit retrieval quizzes only."""
import re

DROP = {(10, "Which keyword matches this definition: “A resistor whose resistance varies with temperature”?")}  # asked twice in the same quiz
REWORD = {"Which scientist proved Copernicus’ model?": "Which scientist’s observations supported Copernicus’ model?"}


def _q(q, options, answer):
    return {"q": q, "o": options, "a": answer}


# Unit 1 matches only the measurement chapter, so these cover the rest of the unit.
EXTRA_QUESTIONS = {1: [
    _q("Which of these is an observation, not an inference?", ["The box holds a coin", "The box rattles when shaken", "Someone taped the box shut", "The object is made of metal"], 1),
    _q("You spill water on the laboratory floor. What should you do first?", ["Leave it to dry", "Walk around it", "Tell the teacher and have it wiped up", "Cover it with a bag"], 2),
    _q("Anything that could cause harm is called a…", ["hazard", "risk", "control measure", "variable"], 0),
    _q("You test how wing length affects the fall time of a paper helicopter. Which is the independent variable?", ["Fall time", "Drop height", "Type of paper", "Wing length"], 3),
    _q("In the same helicopter test, which is the dependent variable?", ["Wing length", "Fall time", "Drop height", "Type of paper"], 1),
    _q("Why are the other variables kept the same in a fair test?", ["To finish sooner", "To use less equipment", "So only one thing could cause the change", "To make the graph straight"], 2),
    _q("Three trials give 4 s, 5 s and 6 s. What is the mean?", ["5 s", "4 s", "6 s", "15 s"], 0),
    _q("Reaction distances are 14 cm, 15 cm, 28 cm and 16 cm. Which is most likely an anomaly?", ["14 cm", "15 cm", "16 cm", "28 cm"], 3),
    _q("What does a line of best fit show?", ["Every point joined up", "The general pattern of the points", "The largest value", "The mistakes"], 1),
    _q("Which part of a scientific explanation uses science ideas to link the evidence to the claim?", ["Title", "Method", "Reasoning", "Prediction"], 2),
]}


def prepare(unit, pools):
    seen, out = set(), []
    for pool in pools:
        keep = []
        for q in pool:
            m = re.search(r"“(.*)”", q["q"])
            left = re.findall(r"[^\W_]+", m.group(1)) if m and "_____" in q["q"] else None
            if left is not None and len(left) <= 4:  # the blanks take out too much to answer
                continue
            if (unit, q["q"]) in DROP or q["q"] in seen:
                continue
            seen.add(q["q"])
            keep.append(dict(q, q=REWORD.get(q["q"], q["q"])))
        out.append(keep)
    if unit == 5:  # the measurement chapter is Unit 1's quiz, so keep this one to energy
        out = out[:1]
    return out
