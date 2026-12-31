"""Chapter 16: Vibrations and Sound. Content follows the FIOS Chapter 16 revision notes and Experiment 16."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 16 Revision Notes (PDF)", "FIOS Chapter 16 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.5: Sound Energy", "Strand 2.6: Principle of superposition of waves"]
X16 = [s for s in [xspec(16)] if s]

def art():
    f, axs = plt.subplots(3, 1, figsize=(9, 5.4), dpi=150); f.patch.set_alpha(0)
    x = np.linspace(0, 1, 300)
    for n, ax in zip((1, 2, 3), axs):
        ax.axis("off"); ax.set_xlim(-0.05, 1.6); ax.set_ylim(-1.3, 1.3)
        for s in (1, -1): ax.plot(x, s * np.sin(n * np.pi * x), color=BLUE, lw=2.5)
        ax.plot([0, 1], [0, 0], color=MUTE, lw=1, ls="--"); ax.plot([0, 1], [0, 0], "s", color=INK, ms=7)
        lab = {1: "fundamental (1st harmonic): f", 2: "2nd harmonic: 2f", 3: "3rd harmonic: 3f"}[n]
        ax.text(1.06, 0, lab, va="center", fontsize=14, color=INK)
    save(f, "ch16_harmonics.png")
    f, ax = fig(9, 3.2); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3)
    xs = np.linspace(0.3, 9.7, 70)
    dens = 0.5 + 0.5 * np.cos(2 * np.pi * (xs - 0.3) / 3.1)
    pos = []; p = 0.3
    while p < 9.7:
        d = 0.5 + 0.5 * np.cos(2 * np.pi * (p - 0.3) / 3.1); pos.append(p); p += 0.09 + 0.22 * (1 - d)
    for p in pos: ax.plot([p, p], [0.6, 2.2], color=BLUE, lw=1.6)
    for c in (0.3, 3.4, 6.5, 9.6): ax.text(c, 2.45, "C", ha="center", fontsize=15, color=GREEN, fontweight="bold")
    for r in (1.85, 4.95, 8.05): ax.text(r, 2.45, "R", ha="center", fontsize=15, color=RED, fontweight="bold")
    ax.annotate("", xy=(6.5, 0.35), xytext=(3.4, 0.35), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.6)); ax.text(4.95, 0.02, "λ", ha="center", fontsize=16)
    ax.text(0.3, 2.85, "C = compression   R = rarefaction", fontsize=13, color=MUTE)
    save(f, "ch16_sound.png")
    f, ax = graph("1/l (m⁻¹)", "f (Hz)", 7, 4.6)
    x = np.linspace(0, 1, 50); ax.plot(x, x, color=BLUE, lw=3); ax.set_xlim(0, 1.05); ax.set_ylim(0, 1.1); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("Expected: straight line through the origin", fontsize=13, color=INK)
    save(f, "ch16_expected.png")

L1 = dict(
    title="Sound as a wave",
    spec=SPEC,
    intentions=["Explain that every sound comes from a vibrating object", "Give evidence that sound is a wave (reflection, refraction, diffraction, interference)",
                "Describe sound as a longitudinal wave of compressions and rarefactions", "Explain why sound needs a medium and compare its speed in different media",
                "Use echoes to find distances"],
    prior="Chapter 15: waves, v = fλ, interference.",
    starter=[("v = fλ: f = 170 Hz, v = 340 m s⁻¹. λ?", "2 m"), ("Is sound transverse or longitudinal?", "Longitudinal"), ("Name four wave properties.", "Reflection, refraction, diffraction, interference"),
             ("Can sound travel through space?", "No")],
    blocks=[
        dict(k="concept", t="Sources of sound", m=5, pts=["Every sound is produced by something vibrating: guitar strings, a loudspeaker cone, a tuning fork, vocal cords",
                                                         "Frequency: the number of cycles per second, in hertz (Hz)", "The frequency of the sound wave equals the frequency of the source",
                                                         "Audible range: 20 Hz to 20 000 Hz"],
             note="Ping a ruler over the desk edge, then strike a tuning fork and touch it to water.", plan="Vibrating sources: ruler, tuning fork in water."),
        dict(k="image", t="Sound is a longitudinal wave", img="ch16_sound.png", m=6, cap="Molecules vibrate parallel to the direction of travel, forming compressions and rarefactions.",
             plan="Compressions and rarefactions; a slinky model."),
        dict(k="table", t="Evidence that sound is a wave", m=7, w=[2.6, 9.5], head=["Property", "Example with sound"],
             rows=[["Reflection", "An echo off a wall or cliff"], ["Refraction", "Sound is heard more clearly on a cold night or over cool water"],
                   ["Diffraction", "Sound travels round corners through gaps"],
                   ["Interference", "Two loudspeakers on the same signal generator: walking past them, the loudness rises and falls"]],
             note="Demonstration 16.1: two loudspeakers connected to one signal generator. Students walk slowly across the room and listen for loud and quiet spots.",
             plan="Evidence for sound as a wave; two-loudspeaker interference demonstration."),
        dict(k="table", t="Speed of sound", m=6, w=[4.0, 4.0, 4.0], head=["Material", "Approx. speed (m s⁻¹)", "Density (kg m⁻³)"],
             rows=[["Dry air (0 °C)", "331", "1.28"], ["Water", "1500", "1000"], ["Copper", "3400", "8940"], ["Steel", "4800", "7850"], ["Diamond", "12 000", "3500"]],
             note="Speed depends on stiffness as well as density: diamond is less dense than steel, but much stiffer. In air, speed rises with temperature (331 at 0 °C, 344 at 20 °C). Use 340 m s⁻¹ unless told otherwise. Bell-jar demonstration if available.",
             plan="Speed of sound in different media; sound needs a medium (bell jar)."),
        dict(k="example", t="Echo", m=4, q="You clap and hear the echo 0.50 s later. How far away is the wall? (speed of sound 340 m s⁻¹)",
             steps=["The sound goes to the wall and back", "distance = (speed × time) ÷ 2 = (340 × 0.50) ÷ 2"], ans="85 m", plan="Worked example: echo."),
        dict(k="check", t="Practice", m=20, qs=[("An echo returns after 1.2 s. Distance to the cliff?", "(340 × 1.2) ÷ 2 = 204 m"),
                                                ("Why is sound heard better at night?", "Cooler air near the ground refracts sound downwards"),
                                                ("Which shows sound is a wave: reflection or interference?", "Interference (only waves interfere)"),
                                                ("Why does sound travel faster in steel than in air?", "Steel is much stiffer; speed depends on stiffness as well as density"),
                                                ("A 256 Hz tuning fork: frequency of the sound it makes?", "256 Hz")],
             plan="Practice questions.")],
    exit=[("Why can sound not travel through a vacuum?", "It needs molecules to pass the vibration on"), ("What is a rarefaction?", "A region where molecules are spread apart"),
          ("Echo after 0.4 s: distance?", "68 m")],
    homework="Sound questions on the FIOS Chapter 16 Student Worksheet.",
    resources=RES + ["Ruler, tuning forks, beaker of water", "Two loudspeakers and a signal generator", "Bell jar and vacuum pump (if available)", "FIOS Chapter 16 Student Worksheet (PDF)"],
    support="Give an echo diagram showing the out-and-back path.",
    stretch="Explain why diamond carries sound faster than steel despite being less dense.",
    misconceptions=["Forgetting the return trip in echo calculations.", "Saying sound is transverse."],
)

L2 = dict(
    title="Loudness, pitch, ultrasound and resonance",
    spec=SPEC[:1],
    intentions=["Relate loudness to amplitude and pitch to frequency", "State the frequency limits of audibility", "Describe uses of ultrasound",
                "Define natural frequency and resonance, and give examples"],
    prior="Lesson 1.",
    starter=[("Audible range?", "20 Hz to 20 000 Hz"), ("Echo after 1 s: distance?", "170 m"), ("Energy depends on amplitude how?", "Energy ∝ (amplitude)²"),
             ("Unit of frequency?", "Hertz (Hz)")],
    blocks=[
        dict(k="table", t="Loudness and pitch", m=7, w=[2.6, 4.75, 4.75], head=["", "Loudness", "Pitch"],
             rows=[["Depends on", "Amplitude", "Frequency"], ["Rule", "Bigger amplitude, louder sound (more energy per second into the ear)", "Higher frequency, higher pitch"],
                   ["Check", "Compare waveforms on an oscilloscope", "Tuning forks in order of increasing pitch: read the frequency on each"]],
             note="Use a signal generator and loudspeaker with an oscilloscope (or a phone app) to show amplitude and frequency changes.", plan="Loudness and pitch with signal generator and oscilloscope."),
        dict(k="concept", t="Limits of hearing and ultrasound", m=5, pts=["Frequency limits of audibility: 20 Hz to 20 000 Hz for a normal ear; the upper limit falls with age",
                                                                          "Above 20 000 Hz: ultrasound. Dogs and bats can hear some of it",
                                                                          "Medical: images of organs and foetuses; Doppler ultrasound for blood flow; therapy",
                                                                          "Technology: crack testing in welds, motion sensors, ultrasonic cleaners",
                                                                          "Advantage over X-rays: non-invasive and non-ionising"],
             note="A hearing-range test with a signal generator works well; students compare upper limits.", plan="Hearing range test; uses of ultrasound."),
        dict(k="define", t="Resonance", m=5, items=[("Natural frequency", "The frequency at which an object vibrates when it is disturbed and left to itself"),
                                                    ("Driving frequency", "The frequency of a periodic force applied to the object"),
                                                    ("Resonance", "When the driving frequency equals (or is very close to) the natural frequency, the body vibrates with a very large amplitude")],
             plan="Define resonance."),
        dict(k="table", t="Examples of resonance", m=7, w=[3.2, 8.9], head=["Example", "What happens"],
             rows=[["Barton's pendulums", "The pendulum with the same length as the driver swings most"], ["Swing", "Pushing at its natural frequency builds up big swings"],
                   ["Sonometer", "The wire resonates with a tuning fork and a paper rider jumps off"], ["Human body", "Voice resonates in throat, mouth and nose; ear canal resonates at 2000–4000 Hz"],
                   ["Bridges and buildings", "Tacoma bridge (1940); soldiers break step on bridges"]],
             note="Set up Barton's pendulums if available.", plan="Barton's pendulums demonstration; examples of resonance."),
        dict(k="check", t="Practice", m=24, qs=[("A sound gets louder but stays the same note. What changed?", "The amplitude increased"),
                                                ("A 30 000 Hz sound: can a person hear it?", "No: it is ultrasound"),
                                                ("Give two advantages of ultrasound over X-rays.", "Non-invasive and non-ionising"),
                                                ("Why do soldiers break step on a bridge?", "To avoid driving it at its natural frequency (resonance)"),
                                                ("In Barton's pendulums, which pendulum swings most?", "The one with the same length (natural frequency) as the driver")],
             plan="Practice questions.")],
    exit=[("Pitch depends on?", "Frequency"), ("Define resonance.", "Large-amplitude vibration when the driving frequency equals the natural frequency"), ("Give one use of ultrasound.", "For example: scanning a foetus")],
    homework="Resonance and ultrasound questions on the FIOS Chapter 16 Student Worksheet.",
    resources=RES + ["Signal generator, loudspeaker, oscilloscope or phone app", "Barton's pendulums (if available)"],
    support="Give a 'loud = amplitude, pitch = frequency' card.",
    stretch="Explain why the ear is most sensitive at 2000–4000 Hz.",
    misconceptions=["Saying loudness depends on frequency or pitch on amplitude.", "Saying resonance happens at any driving frequency."],
)

L3 = dict(
    title="Stationary waves on a string",
    spec=SPEC[1:] + SPEC[:1],
    intentions=["Describe stationary waves on a stretched string with nodes at the fixed ends", "Identify the fundamental and harmonics",
                "State how frequency depends on length, tension and mass per unit length", "Use f = (1 ÷ 2l)√(T ÷ μ)"],
    prior="Chapter 15: stationary waves, nodes and antinodes.",
    starter=[("Node to node distance?", "λ ÷ 2"), ("Node to antinode distance?", "λ ÷ 4"), ("What is a node?", "A point always at rest"), ("√(100 ÷ 0.001)?", "316")],
    blocks=[
        dict(k="image", t="Modes of a stretched string", img="ch16_harmonics.png", m=7, cap="The fixed ends are nodes. The fundamental has one antinode at the centre.",
             note="The pitch heard matches the fundamental. Quality: the mix of other harmonics makes the same note sound different on different instruments.",
             plan="Modes of vibration and harmonics; quality."),
        dict(k="table", t="What sets the fundamental frequency?", m=8, w=[3.2, 3.0, 5.9], head=["Factor", "Relationship", "Example"],
             rows=[["Length l", "f ∝ 1/l", "Halving l doubles f"], ["Tension T", "f ∝ √T", "4 × the tension doubles f"], ["Mass per unit length μ", "f ∝ 1/√μ", "4 × μ halves f"]],
             note="Graphs of f against 1/l, √T and 1/√μ are straight lines through the origin.", plan="The three laws of strings."),
        dict(k="formula", t="Fundamental frequency of a string", m=4, f="f = (1 ÷ 2l) √(T ÷ μ)",
             where=[("l", "length", "m"), ("T", "tension", "N"), ("μ", "mass per unit length", "kg m⁻¹"), ("f", "frequency", "Hz")], pts=["You do not need the proof"],
             plan="The string formula."),
        dict(k="example", t="String frequency", m=5, q="A string 0.60 m long has tension 100 N and μ = 1.0 × 10⁻³ kg m⁻¹. Find its fundamental frequency.",
             steps=["√(T ÷ μ) = √(100 ÷ 0.001) = 316", "f = (1 ÷ 1.2) × 316"], ans="263 Hz", plan="Worked example."),
        dict(k="check", t="Practice", m=24, qs=[("A string's length is halved. New frequency if it was 200 Hz?", "400 Hz"),
                                                ("Tension is increased four times. Frequency if it was 150 Hz?", "300 Hz"),
                                                ("l = 0.50 m, T = 64 N, μ = 4.0 × 10⁻⁴ kg m⁻¹. f?", "√(160 000) = 400; f = 400 Hz"),
                                                ("What is the second harmonic of a 220 Hz string?", "440 Hz"),
                                                ("Why do two instruments playing the same note sound different?", "Different mixtures of harmonics (quality)")],
             plan="Practice questions.")],
    exit=[("Write the string formula.", "f = (1 ÷ 2l)√(T ÷ μ)"), ("Doubling l does what to f?", "Halves it"), ("What are the ends of the string?", "Nodes")],
    homework="String formula questions in the FIOS Chapter 16 Worked Examples.",
    resources=RES + ["Sonometer or a guitar to demonstrate", "FIOS Chapter 16 Worked Examples (PDF)"],
    support="Give the three proportionalities on a card.",
    stretch="Show that v = √(T ÷ μ) and λ = 2l give the same formula using v = fλ.",
    misconceptions=["Leaving out the 2 in the formula.", "Using cm and g instead of m and kg m⁻¹."],
)

L4 = dict(
    title="Experiment 16: the sonometer",
    spec=SPEC[1:] + X16,
    intentions=["Describe how a sonometer works", "Use resonance with a paper rider to match the wire to a tuning fork",
                "Investigate how frequency depends on length (and tension)", "Plot f against 1/l and interpret the graph"],
    prior="Lesson 3.",
    starter=[("f ∝ ? (length)", "1/l"), ("f ∝ ? (tension)", "√T"), ("What happens at resonance?", "Large amplitude vibration"), ("How is 1/l found for l = 0.25 m?", "4.0 m⁻¹")],
    blocks=[
        dict(k="concept", t="The sonometer", m=6, pts=["A wire stretched over a sounding board between two movable bridges",
                                                      "Tension set with a winder and newton balance, or hanging masses",
                                                      "Put a paper rider at the centre of the wire and the stem of a vibrating fork on a bridge",
                                                      "When the wire's frequency matches the fork, it resonates and the rider jumps off"],
             plan="How the sonometer and paper-rider method work."),
        labfrom(16, 36, img="ch16_expected.png", plan="Experiment 16: groups use tuning forks to find the resonant length for each frequency and plot f against 1/l."),
        dict(k="check", t="Exam practice", m=6, qs=[("Why does the rider jump off?", "The wire resonates with an antinode at its centre"),
                                                    ("What graph shows f ∝ 1/l?", "f against 1/l: a straight line through the origin"),
                                                    ("Give one precaution.", "For example: keep the tension constant while varying length")],
             plan="Exam-style questions; then FIOS Chapter 16 Chapter Test.")],
    exit=[("How do you know the wire is at resonance?", "The paper rider jumps off"), ("What is kept constant when varying length?", "Tension (and μ)"),
          ("What does a straight line through the origin show?", "Direct proportion")],
    homework="Write up Experiment 16 and complete the FIOS Chapter 16 Chapter Test.",
    resources=RES + ["Sonometer, tuning forks of known frequency, paper riders, metre stick", "FIOS Experiment lab: Experiment 16 (physics/#lab-16)", "FIOS Chapter 16 Chapter Test (PDF)"],
    support="Give a results table with 1/l column headed.",
    stretch="Use the slope of the graph with T and μ to check the formula.",
    misconceptions=["Plotting f against l instead of 1/l."],
)

CH = dict(n=16, title="Vibrations and Sound", spec=SPEC + X16, lessons=[L1, L2, L3, L4])
