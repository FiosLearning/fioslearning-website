"""Chapter 15: Waves and Wave Motion. Content follows the FIOS Chapter 15 revision notes and Experiment 28."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 15 Revision Notes (PDF)", "FIOS Chapter 15 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.2: Travelling waves as models of disturbances transferring energy without transferring matter", "Strand 2.3: Wave behaviour caused by the interaction of waves with their environment",
        "Strand 2.6: Principle of superposition of waves", "Strand 2.7: Wave effects"]

def art():
    f, ax = fig(9, 4.2); ax.axis("off")
    x = np.linspace(0, 4, 400); ax.plot(x, np.sin(2 * np.pi * x / 2), color=BLUE, lw=3); ax.axhline(0, color=MUTE, lw=1.2, ls="--")
    ax.annotate("", xy=(0.5, 1.0), xytext=(0.5, 0), arrowprops=dict(arrowstyle="<->", color=RED, lw=2)); ax.text(0.6, 0.45, "amplitude A", fontsize=15, color=RED, bbox=dict(fc="white", ec="none", pad=2))
    ax.annotate("", xy=(2.5, 1.25), xytext=(0.5, 1.25), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=2)); ax.text(1.5, 1.38, "wavelength λ", ha="center", fontsize=15, color=GREEN)
    ax.text(1.5, -1.25, "trough", ha="center", fontsize=14, color=INK); ax.text(3.5, 0.82, "crest", ha="center", fontsize=14, color=INK)
    ax.set_xlim(-0.1, 4.1); ax.set_ylim(-1.5, 1.6)
    save(f, "ch15_wave.png")
    f, ax = fig(9, 3.6); ax.axis("off")
    x = np.linspace(0, 3, 400)
    for ph in np.linspace(0, np.pi, 5): ax.plot(x, np.sin(np.pi * x) * np.cos(ph), color=BLUE, lw=2, alpha=.6)
    for n in (0, 1, 2, 3): ax.plot(n, 0, "o", color=RED, ms=9); ax.text(n, -0.32, "N", ha="center", fontsize=15, color=RED, fontweight="bold")
    for a in (0.5, 1.5, 2.5): ax.text(a, 1.12, "A", ha="center", fontsize=15, color=GREEN, fontweight="bold")
    ax.annotate("", xy=(1, -0.62), xytext=(0, -0.62), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.6)); ax.text(0.5, -0.9, "λ/2", ha="center", fontsize=15)
    ax.set_ylim(-1.05, 1.3)
    save(f, "ch15_stationary.png")
    f, axs = plt.subplots(1, 2, figsize=(12, 5), dpi=150); f.patch.set_alpha(0)
    for ax, t in zip(axs, ("Stationary source", "Source moving right")):
        ax.set_xlim(-6, 6); ax.set_ylim(-5, 5); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=16, color=INK, fontweight="bold")
        for k in range(1, 6):
            cx = 0 if t.startswith("Stat") else 2 - 0.7 * (k - 1)
            ax.add_patch(Circle((cx, 0), k * 0.95, fc="none", ec=BLUE, lw=1.8))
        ax.plot(0 if t.startswith("Stat") else 2, 0, "o", color=RED, ms=9)
    axs[1].set_xlim(-6, 7.4); axs[1].text(6.1, -0.6, "shorter λ,\nhigher f", ha="center", fontsize=14, color=GREEN); axs[1].text(-5.7, -4.9, "longer λ,\nlower f", ha="center", fontsize=14, color=RED)
    save(f, "ch15_doppler.png")

L1 = dict(
    title="Travelling waves",
    spec=SPEC[:1],
    intentions=["Describe mechanical and electromagnetic waves", "Explain that waves transfer energy but not matter", "Tell the difference between transverse and longitudinal waves",
                "Define amplitude, wavelength, frequency and period, and use T = 1 ÷ f", "Explain that wave energy is proportional to amplitude squared"],
    prior="Junior Cycle: sound and light as waves.",
    starter=[("Speed of light?", "3 × 10⁸ m s⁻¹"), ("Can sound travel through a vacuum?", "No"), ("What does the prefix M mean?", "mega, × 10⁶"),
             ("Name two types of electromagnetic wave.", "For example: radio waves, light, X-rays")],
    blocks=[
        dict(k="concept", t="What is a wave?", m=6, pts=["A travelling wave is a disturbance that travels out from a source, transferring energy without transferring matter",
                                                        "Mechanical waves need a medium: water waves, waves on a rope, sound",
                                                        "Electromagnetic waves need no medium and travel at 3 × 10⁸ m s⁻¹ in a vacuum",
                                                        "As a wave passes, each point of a rope moves about its rest position; the rope does not travel"],
             note="Use a slinky: a pulse travels along, but a ribbon tied to one coil only moves back and forth.", plan="Demonstrate pulses on a slinky; mechanical and electromagnetic waves."),
        dict(k="table", t="Transverse and longitudinal waves", m=8, w=[2.6, 4.75, 4.75], head=["", "Transverse", "Longitudinal"],
             rows=[["Vibration", "Perpendicular to the direction of travel", "Parallel to the direction of travel"], ["Features", "Crests and troughs", "Compressions and rarefactions"],
                   ["Examples", "Waves on a rope, water waves, all electromagnetic waves", "Sound, ultrasound, compression waves on a spring"]],
             plan="Transverse and longitudinal waves with a slinky."),
        dict(k="image", t="Describing a wave", img="ch15_wave.png", m=6, cap="Frequency f: cycles per second (hertz). Period T: time for one cycle. T = 1 ÷ f.",
             plan="Amplitude, wavelength, frequency, period."),
        dict(k="concept", t="Frequency, period and energy", m=5, pts=["T = 1 ÷ f. Mains electricity is 50 Hz, so T = 0.020 s", "1 kHz = 10³ Hz; 1 MHz = 10⁶ Hz; 1 GHz = 10⁹ Hz",
                                                                     "Energy carried ∝ (amplitude)²: double the amplitude, four times the energy"],
             plan="T = 1 ÷ f and energy ∝ A²."),
        dict(k="check", t="Practice", m=23, qs=[("Is sound transverse or longitudinal?", "Longitudinal"), ("A wave has f = 200 Hz. Period?", "0.005 s"),
                                                ("A wave's period is 0.25 s. Frequency?", "4 Hz"), ("Amplitude trebled: energy?", "9 times bigger"),
                                                ("Do water waves carry water across a pond?", "No: they carry energy; the water moves up and down")],
             plan="Practice questions.")],
    exit=[("Define wavelength.", "Distance from a point on one cycle to the corresponding point on the next"), ("Give an example of a transverse wave.", "Light (or any electromagnetic wave), water waves"),
          ("f = 50 Hz. T?", "0.02 s")],
    homework="Wave definitions on the FIOS Chapter 15 Student Worksheet.",
    resources=RES + ["Slinky spring and ribbon", "FIOS Chapter 15 Student Worksheet (PDF)", "FIOS waves simulation (Physics simulations)"],
    support="Give a labelled wave diagram to copy.",
    stretch="Halving the amplitude: what fraction of the energy remains? (a quarter)",
    misconceptions=["Saying waves carry matter.", "Mixing up transverse and longitudinal."],
)

L2 = dict(
    title="The wave equation and wave behaviour",
    spec=SPEC[:2],
    intentions=["Use v = fλ and c = fλ", "Describe reflection, refraction and diffraction of waves", "Explain that frequency does not change in refraction"],
    prior="Lesson 1.",
    starter=[("T = 1 ÷ f: f = 10 Hz, T?", "0.1 s"), ("Define amplitude.", "Maximum displacement from the rest position"), ("Is light transverse or longitudinal?", "Transverse"),
             ("1 MHz in Hz?", "10⁶ Hz")],
    blocks=[
        dict(k="formula", t="The wave equation", m=5, f="v = fλ", where=[("v", "speed", "m s⁻¹"), ("f", "frequency", "Hz"), ("λ", "wavelength", "m")],
             pts=["For electromagnetic waves in a vacuum: c = fλ, with c = 3 × 10⁸ m s⁻¹"], plan="The wave equation."),
        dict(k="example", t="Sound and radio", m=5, q="(a) A 500 Hz sound has wavelength 0.68 m. Find its speed. (b) Find the wavelength of a 100 MHz radio wave.",
             steps=["(a) v = 500 × 0.68 = 340 m s⁻¹", "(b) λ = c ÷ f = 3 × 10⁸ ÷ 1 × 10⁸"], ans="340 m s⁻¹; 3.0 m", plan="Worked examples."),
        dict(k="table", t="Wave behaviour", m=10, w=[2.8, 9.3], head=["Behaviour", "Description"],
             rows=[["Reflection", "Waves bounce off an obstacle; angle of incidence = angle of reflection. An echo is reflected sound"],
                   ["Refraction", "Waves change direction when their speed changes. Frequency stays the same; if speed increases, wavelength increases"],
                   ["Diffraction", "Waves spread out after a gap or around an obstacle. Most noticeable when the gap is about the size of the wavelength"]],
             note="A ripple tank shows all three well. Diffraction: show waves through a wide and then a narrow gap.",
             plan="Reflection, refraction and diffraction with a ripple tank or video."),
        dict(k="check", t="Practice", m=28, qs=[("Radio 1 broadcasts at 88 MHz. Wavelength?", "3 × 10⁸ ÷ 8.8 × 10⁷ = 3.4 m"),
                                                ("Sound at 340 m s⁻¹ has wavelength 2 m. Frequency?", "170 Hz"),
                                                ("Light enters glass and slows down. What happens to its frequency and wavelength?", "Frequency stays the same; wavelength decreases"),
                                                ("Why can you hear someone round a corner but not see them?", "Sound has a wavelength similar to the doorway, so it diffracts a lot; light's wavelength is tiny"),
                                                ("A 12 kHz wave has λ = 0.025 m. Speed?", "300 m s⁻¹")],
             plan="Practice using v = fλ; reasoning about diffraction.")],
    exit=[("Write the wave equation.", "v = fλ"), ("What stays the same when a wave refracts?", "Its frequency"), ("When is diffraction greatest?", "When the gap is about the same size as the wavelength")],
    homework="v = fλ questions in the FIOS Chapter 15 Worked Examples.",
    resources=RES + ["Ripple tank (or video)", "FIOS Chapter 15 Worked Examples (PDF)"],
    support="Give a formula triangle for v = fλ.",
    stretch="Explain why long-wave radio can be received behind hills when FM radio cannot.",
    misconceptions=["Saying frequency changes in refraction.", "Using kHz or MHz without converting to Hz."],
)

L3 = dict(
    title="Interference, polarisation and stationary waves",
    spec=SPEC[1:3],
    intentions=["State the principle of superposition", "Explain constructive and destructive interference and coherent sources", "Explain polarisation and why only transverse waves can be polarised",
                "Explain how a stationary wave forms and identify nodes and antinodes"],
    prior="Lesson 2.",
    starter=[("v = fλ: f = 60 Hz, λ = 2 m. v?", "120 m s⁻¹"), ("Define diffraction.", "Spreading of waves after a gap or around an obstacle"), ("Is sound transverse?", "No: longitudinal"),
             ("What happens to f in refraction?", "It stays the same")],
    blocks=[
        dict(k="define", t="Superposition and interference", m=8, items=[("Principle of superposition", "When waves meet, the resultant displacement is the algebraic sum of the individual displacements"),
                                                                         ("Constructive interference", "Waves in phase (crest meets crest): bigger amplitude"),
                                                                         ("Destructive interference", "Waves out of phase (crest meets trough): smaller amplitude, possibly zero"),
                                                                         ("Coherent sources", "Same frequency and in phase, or with a constant phase difference")],
             plan="Superposition, interference and coherent sources; two-dipper ripple tank pattern."),
        dict(k="concept", t="Polarisation", m=6, pts=["Polarisation: confining the vibrations of a transverse wave to one plane", "A vertical slit lets through only vertical vibrations of a rope",
                                                     "A horizontal slit after it then blocks the wave completely", "Only transverse waves can be polarised: this shows light is transverse"],
             note="Show two polaroid filters: rotate one and the light fades to dark.", plan="Polarisation with a rope and slits, and polaroid filters."),
        dict(k="image", t="Stationary waves", img="ch15_stationary.png", m=8, cap="N: nodes, always at rest. A: antinodes, maximum amplitude. Node to node is λ/2; node to antinode is λ/4.",
             plan="Stationary waves on a string; nodes and antinodes."),
        dict(k="concept", t="How a stationary wave forms", m=4, pts=["Two travelling waves of the same frequency and amplitude, moving in opposite directions, meet and interfere",
                                                                     "Often a wave and its reflection from a fixed end", "No net energy is carried along a stationary wave"],
             plan="Formation of stationary waves."),
        dict(k="example", t="From nodes to speed", m=4, q="Nodes on a string are 0.50 m apart and the frequency is 60 Hz. Find the speed of the travelling waves.",
             steps=["Node to node = λ/2, so λ = 1.0 m", "v = fλ = 60 × 1.0"], ans="60 m s⁻¹", plan="Worked example."),
        dict(k="check", t="Practice", m=18, qs=[("Two waves of amplitude 3 cm meet in phase. Resultant amplitude?", "6 cm"),
                                                ("The same waves meet completely out of phase?", "0 cm"), ("Can sound be polarised? Why?", "No: it is longitudinal"),
                                                ("Distance from a node to the next antinode is 0.2 m. Wavelength?", "0.8 m")],
             plan="Practice questions.")],
    exit=[("State the principle of superposition.", "The resultant displacement is the algebraic sum of the individual displacements"), ("What is a node?", "A point on a stationary wave that is always at rest"),
          ("Why does polarisation show light is transverse?", "Only transverse waves can be polarised")],
    homework="Stationary wave and interference questions on the FIOS Chapter 15 Student Worksheet.",
    resources=RES + ["Ripple tank with two dippers (or video), slinky, polaroid filters"],
    support="Give a diagram of a stationary wave to label N and A.",
    stretch="Explain why stationary waves do not transfer energy along the string.",
    misconceptions=["Using λ for the distance between adjacent nodes: it is λ/2.", "Mixing up nodes and antinodes."],
)

L4 = dict(
    title="The Doppler effect",
    spec=SPEC[3:] + [s for s in [xspec(28)] if s],
    intentions=["Describe the Doppler effect", "Use f′ = fc ÷ (c ± u)", "Explain red shift", "Describe uses of the Doppler effect", "Use frequency data to find the speed of sound"],
    prior="Lessons 1–3.",
    starter=[("v = fλ: λ = 0.5 m, v = 340 m s⁻¹. f?", "680 Hz"), ("What is a node?", "A point that is always at rest"), ("Speed of sound in air (about)?", "340 m s⁻¹"),
             ("Define frequency.", "Number of cycles per second")],
    blocks=[
        dict(k="image", t="The Doppler effect", img="ch15_doppler.png", m=7, cap="The apparent change in frequency due to the motion of the source or the observer.",
             note="Play a recording of a passing racing car or ambulance siren.", plan="Introduce the Doppler effect with a sound clip and the wavefront diagram."),
        dict(k="formula", t="Doppler formula (moving source)", m=6, f="f′ = fc ÷ (c ± u)",
             where=[("f′", "observed frequency", "Hz"), ("f", "frequency of the source", "Hz"), ("c", "speed of the waves", "m s⁻¹"), ("u", "speed of the source", "m s⁻¹")],
             pts=["Towards the observer: c − u (higher f′). Away: c + u (lower f′)"], plan="The Doppler formula and which sign to use."),
        dict(k="example", t="A moving source", m=5, q="A 500 Hz source moves at 30 m s⁻¹ (c = 340 m s⁻¹). Find the observed frequency as it approaches and as it moves away.",
             steps=["Towards: f′ = 500 × 340 ÷ (340 − 30) = 548 Hz", "Away: f′ = 500 × 340 ÷ (340 + 30) = 459 Hz"], ans="548 Hz; 459 Hz", plan="Worked example."),
        dict(k="concept", t="Red shift and uses", m=5, pts=["Light from a star moving away from us is shifted towards longer (red) wavelengths: red shift",
                                                           "This shows how fast stars and galaxies are moving", "Doppler ultrasound: blood flow in the heart, monitoring a baby",
                                                           "Doppler weather radar; laser speed guns"],
             plan="Red shift and applications."),
        labfrom(28, 18, plan="Experiment 28 (data analysis): students use observed frequencies from an approaching and a receding source to find the speed of sound."),
        dict(k="check", t="Exam practice", m=7, qs=[("A source moves away. Is the observed frequency higher or lower?", "Lower"),
                                                    ("A 1000 Hz siren approaches at 20 m s⁻¹ (c = 340). f′?", "1000 × 340 ÷ 320 = 1063 Hz"),
                                                    ("What does red shift tell us about a galaxy?", "It is moving away from us")],
             plan="Exam-style questions; then FIOS Chapter 15 Chapter Test.")],
    exit=[("Define the Doppler effect.", "The apparent change in frequency due to motion of the source or observer"), ("Which sign for a source moving towards you?", "c − u"),
          ("Give one use of the Doppler effect.", "For example: blood flow measurement, weather radar, speed guns")],
    homework="FIOS Chapter 15 Chapter Test.",
    resources=RES + ["Recording of a passing siren", "FIOS Experiment lab: Experiment 28 (physics/#lab-28)", "FIOS Chapter 15 Chapter Test (PDF)"],
    support="Give a 'towards: minus, away: plus' reminder card.",
    stretch="Explain why the change in pitch is greater for a faster car.",
    misconceptions=["Using c + u for a source moving towards you."],
)

CH = dict(n=15, title="Waves and Wave Motion", spec=SPEC + [s for s in [xspec(28)] if s], lessons=[L1, L2, L3, L4])
