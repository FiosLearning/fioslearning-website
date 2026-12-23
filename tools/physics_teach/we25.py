"""Chapter 25 worked examples (Magnets and Magnetic Fields)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def bar(ax, x, y, w=3.0, left="N", lcol=RED, rcol=BLUE):
    ax.add_patch(Rectangle((x, y - 0.4), w / 2, 0.8, fc=lcol, ec=INK)); ax.add_patch(Rectangle((x + w / 2, y - 0.4), w / 2, 0.8, fc=rcol, ec=INK))
    lbl(ax, x + w / 4, y, left, 16, "white", bold=True); lbl(ax, x + 3 * w / 4, y, "S" if left == "N" else "N", 16, "white", bold=True)

def art():
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.4)); bar(ax, 3.5, 2.7)
    for (x, y) in ((1.6, 2.7), (8.4, 2.7), (5, 4.5)): ax.add_patch(Circle((x, y), 0.45, fc="white", ec=INK, lw=2)); lbl(ax, x, y - 0.8, "?", 15, RED, bold=True)
    save(f, "we25_compass.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.4)); bar(ax, 0.6, 2.7); bar(ax, 6.4, 2.7, left="S", lcol=BLUE, rcol=RED); ax.plot(5, 2.7, "x", color=GREEN, ms=14, mew=3); lbl(ax, 5, 3.5, "X", 16, GREEN, bold=True)
    save(f, "we25_neutral.png")
    f, ax = blank(6.0, 4.0, (0, 10), (0, 6.4)); ax.plot([5, 5], [0.4, 6.0], color=INK, lw=4); arrow(ax, 5, 3.0, 5, 5.6, col=RED, lw=3); lbl(ax, 5.7, 5.4, "I", 18, RED, bold=True)
    from matplotlib.patches import Ellipse
    for r in (1.2, 2.2): ax.add_patch(Ellipse((5, 2.0), 2 * r, 0.7 * r, fc="none", ec=BLUE, lw=2))
    lbl(ax, 8.6, 2.0, "field: which way?", 14, BLUE); save(f, "we25_wire.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((2, 2), 6, 1, fc="#9AA5B1", ec=INK))
    for x in np.arange(2.3, 8, 0.45): ax.add_patch(Arc((x, 2.5), 0.4, 1.6, theta1=-90, theta2=90, color=ORANGE, lw=2))
    ax.plot([2.1, 1.0], [1.7, 0.8], color=ORANGE, lw=2); ax.plot([7.9, 9.0], [1.7, 0.8], color=ORANGE, lw=2); lbl(ax, 5, 4.2, "solenoid on a soft-iron core", 14, NAVY); save(f, "we25_magnet.png")
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((1, 3), 2.4, 0.6, fc="#9AA5B1", ec=INK)); lbl(ax, 2.2, 4.1, "iron nail", 13)
    bar(ax, 5.2, 3.3); ax.add_patch(Rectangle((1, 1.0), 2.4, 0.6, fc="#9AA5B1", ec=INK)); lbl(ax, 2.2, 0.5, "steel bar", 13); save(f, "we25_test.png")

WE = [
    dict(L=1, after="Field of a bar magnet", t="Which way does the compass point?", img="we25_compass.png",
         q="Three plotting compasses are placed around a bar magnet as shown. Which way does each needle's north end point? Explain.",
         steps=["Field lines go from N to S outside the magnet", "A compass's north end points along the field", "Left of the N pole: points away from the magnet (to the left)", "Right of the S pole: points towards the magnet (to the left)", "Above the middle: parallel to the magnet, from N to S (to the right)"],
         ans="Left compass: left; right compass: left; top compass: right", yt=("Why do compasses point north on the earth?", "The earth has a magnetic field; its magnetic south pole is near the geographic north pole")),
    dict(L=1, after="Mapping a field", t="A neutral point", img="we25_neutral.png",
         q="Two bar magnets are placed with their north poles facing each other. Explain why there is a point X midway between them where a compass shows no direction.",
         steps=["Each magnet's field points away from its N pole", "At X the two fields are equal in size", "They point in opposite directions, so they cancel"], ans="X is a neutral point: the resultant field is zero",
         yt=("Would there be a neutral point between a N and a S pole facing each other?", "No: the fields point the same way and add")),
    dict(L=2, after="Field around a straight wire", t="Direction of the field around a wire", img="we25_wire.png",
         q="A vertical wire carries current upwards. Seen from above, which way do the circular field lines go?",
         steps=["Use the right-hand grip rule", "Thumb points along the current (up)", "Fingers curl the way the field goes"], ans="Anticlockwise, seen from above",
         yt=("The current is reversed. What happens to the field?", "It reverses: clockwise seen from above")),
    dict(L=2, after="Electromagnets", t="Making a stronger electromagnet", img="we25_magnet.png",
         q="Give three ways to make an electromagnet stronger, and say why its core is made of soft iron.",
         steps=["Increase the current", "Increase the number of turns", "Use an iron core", "Soft iron magnetises and demagnetises easily, so the magnet switches off when the current stops"],
         ans="More current, more turns, iron core; soft iron loses its magnetism at once", yt=("Why would steel be a poor core?", "Steel stays magnetised when the current is switched off")),
    dict(L=2, after="Uses of magnets", t="Is it a magnet?", img="we25_test.png",
         q="You have a bar magnet, an iron nail and a steel bar that may be magnetised. How can you tell if the steel bar is a magnet?",
         steps=["Attraction happens between a magnet and any magnetic material", "So attraction does not prove the bar is a magnet", "Repulsion only happens between two magnets", "Test each end of the steel bar against the N pole of the magnet"],
         ans="If one end is repelled, it is a magnet", yt=("Why is repulsion the only true test?", "Because both a magnet and unmagnetised iron are attracted to a magnet")),
]
