"""Chapter 28: The Electron. Content follows the FIOS Chapter 28 revision notes."""
from art import *

RES = ["FIOS Chapter 28 Revision Notes (PDF)", "FIOS Chapter 28 Keywords and Definitions (PDF)"]
S1, S2 = "Strand 4.1: The electron", "Strand 4.2: Photoelectric emission and X-Ray production"

def art():
    f, ax = blank(10, 4.2, (0, 10), (0, 4.2))
    ax.add_patch(FancyBboxPatch((0.3, 0.8), 9.4, 2.6, boxstyle="round,pad=0.02,rounding_size=1.2", fc="#f2f5fa", ec=INK, lw=2))
    ax.plot([0.9, 1.4], [2.1, 2.1], color=RED, lw=6, solid_capstyle="round"); ax.text(1.15, 2.55, "hot\ncathode", ha="center", fontsize=11, color=RED)
    ax.plot([2.6, 2.6], [1.2, 1.95], color=INK, lw=5); ax.plot([2.6, 2.6], [2.25, 3.0], color=INK, lw=5); ax.text(2.6, 3.1, "anode (+)", ha="center", fontsize=11)
    ax.plot([1.45, 9.55], [2.1, 2.1], color=BLUE, lw=2.5, ls=(0, (4, 3))); ax.text(5.0, 2.3, "beam of electrons (cathode rays)", ha="center", fontsize=12, color=BLUE)
    ax.add_patch(Rectangle((3.8, 1.35), 1.4, 0.12, fc=MUTE, ec="none")); ax.add_patch(Rectangle((3.8, 2.73), 1.4, 0.12, fc=MUTE, ec="none")); ax.text(4.5, 0.95, "deflecting plates", ha="center", fontsize=11, color=MUTE)
    ax.plot([9.6, 9.6], [1.0, 3.2], color=GREEN, lw=6); ax.text(9.25, 3.55, "fluorescent screen", ha="center", fontsize=11, color=GREEN)
    ax.text(5.0, 0.3, "vacuum, so electrons do not collide with gas molecules", ha="center", fontsize=12, color=INK)
    save(f, "ch28_crt.png")

L1 = dict(
    title="The electron and thermionic emission",
    spec=[S1, "Unifying strand: Scientific knowledge"],
    intentions=["State the mass and charge of the electron and explain that charge is quantised", "Outline the discovery of the electron", "Describe thermionic emission"],
    prior="Chapter 18 (charge); Chapter 26 (deflection of an electron beam).",
    starter=[("Charge on an electron?", "−1.6 × 10⁻¹⁹ C"), ("Where are electrons in an atom?", "Orbiting the nucleus"), ("Which rule gives the force on a current in a field?", "Fleming's left-hand rule"),
             ("What is a vacuum?", "A space with (almost) no particles")],
    blocks=[
        dict(k="define", t="The electron", m=5, items=[("Mass", "9.109 × 10⁻³¹ kg"), ("Charge", "−1.602 × 10⁻¹⁹ C, written e"),
                                                       ("Quantised charge", "e is the smallest charge found in isolation; all charges are whole-number multiples of it")],
             note="Quarks carry ±⅓e or ±⅔e but are only found in groups with a total charge of a whole multiple of e.", plan="Properties of the electron."),
        dict(k="table", t="Discovery of the electron", m=10, w=[1.6, 10.5], head=["Year", "Who and what"],
             rows=[["1854", "High voltage across a vacuum tube: a green glow opposite the cathode"], ["1869", "Hittorff: an object casts a shadow, so rays come from the cathode: cathode rays"],
                   ["1879", "Crookes: rays are deflected by a magnetic field like negative particles"],
                   ["1897", "J.J. Thomson: rays deflected by an electric field too; they are electrons. He found e/m"],
                   ["1911", "Millikan: oil-drop charges are always multiples of 1.602 × 10⁻¹⁹ C"]],
             plan="Timeline of the discovery of the electron."),
        dict(k="concept", t="Thermionic emission", m=6, pts=["Free electrons in a metal move faster as the temperature rises", "At room temperature they cannot escape the surface",
                                                            "At a high enough temperature (around 800 °C) some escape: thermionic emission"],
             plan="Thermionic emission."),
        dict(k="check", t="Practice", m=27, qs=[("What does 'charge is quantised' mean?", "Charge comes in whole-number multiples of e"),
                                                ("Who showed cathode rays are electrons?", "J.J. Thomson (1897)"), ("What did Millikan measure?", "The charge on the electron (oil drops)"),
                                                ("Define thermionic emission.", "Emission of electrons from the surface of a hot metal"),
                                                ("How many electrons carry −8.0 × 10⁻¹⁹ C?", "5")],
             plan="Practice questions.")],
    exit=[("Mass of an electron?", "9.109 × 10⁻³¹ kg"), ("What is thermionic emission?", "Emission of electrons from a hot metal surface"), ("Who discovered the electron?", "J.J. Thomson")],
    homework="Electron questions on the FIOS Chapter 28 Student Worksheet.",
    resources=RES + ["FIOS Chapter 28 Student Worksheet (PDF)"],
    support="Give a blank timeline to complete.",
    stretch="Explain why a charge of 2.4 × 10⁻¹⁹ C could not be found on an oil drop.",
    misconceptions=["Thinking any value of charge is possible."],
)

L2 = dict(
    title="Cathode rays and the electronvolt",
    spec=[S1],
    intentions=["Describe the cathode ray tube", "List the properties of cathode rays", "Explain deflection in electric and magnetic fields", "HL: use eV = ½mv² and the electronvolt"],
    prior="Lesson 1; Chapter 19 (W = QV); Chapter 26 (F = Bqv).",
    starter=[("W = QV: 2 C through 10 V?", "20 J"), ("KE formula?", "½mv²"), ("Electron charge?", "1.6 × 10⁻¹⁹ C"), ("Thermionic emission needs?", "A hot cathode")],
    blocks=[
        dict(k="image", t="The cathode ray tube", img="ch28_crt.png", m=6, cap="Filament heats cathode; anode accelerates electrons; beam hits the screen and makes it glow.",
             plan="Parts of the cathode ray tube."),
        dict(k="concept", t="Properties of cathode rays", m=5, pts=["Travel in straight lines and have kinetic energy", "Deflected by electric and magnetic fields, so they are charged",
                                                                   "Produce X-rays when they strike a metal target", "Invisible: the fluorescent screen shows where they land"],
             plan="Properties of cathode rays."),
        dict(k="concept", t="Deflection", m=5, pts=["Electric field: electrons move towards the positive plate; bigger p.d., more deflection",
                                                   "Y-plates move the spot up and down; X-plates move it sideways",
                                                   "Magnetic field: Fleming's left-hand rule, with current opposite to the electron motion"],
             plan="Deflection in electric and magnetic fields."),
        dict(k="formula", t="HL: energy of an accelerated electron", m=5, f="eV = ½mv²", where=[("e", "electron charge", "C"), ("V", "accelerating voltage", "V"), ("m", "electron mass", "kg")],
             pts=["1 electronvolt (eV) = 1.6 × 10⁻¹⁹ J; 1 keV = 10³ eV; 1 MeV = 10⁶ eV"], plan="eV = ½mv² and the electronvolt."),
        dict(k="example", t="HL: speed of an electron", m=5, q="Electrons are accelerated through 2000 V. Find their kinetic energy and speed.",
             steps=["KE = eV = 1.6 × 10⁻¹⁹ × 2000 = 3.2 × 10⁻¹⁶ J", "v = √(2 × 3.2 × 10⁻¹⁶ ÷ 9.1 × 10⁻³¹)"], ans="2.65 × 10⁷ m s⁻¹", plan="Worked example."),
        dict(k="check", t="Practice", m=22, qs=[("Why does the tube contain a vacuum?", "So electrons do not collide with gas molecules"),
                                                ("HL: 500 V accelerating voltage. KE of each electron?", "8.0 × 10⁻¹⁷ J"), ("HL: and its speed?", "1.3 × 10⁷ m s⁻¹"),
                                                ("Convert 5 keV to joules.", "8.0 × 10⁻¹⁶ J"), ("Towards which plate is an electron beam deflected?", "The positive plate")],
             plan="Practice questions.")],
    exit=[("1 eV in joules?", "1.6 × 10⁻¹⁹ J"), ("What makes the screen glow?", "Electrons striking the fluorescent coating"), ("HL: formula linking V and v?", "eV = ½mv²")],
    homework="Cathode ray questions in the FIOS Chapter 28 Worked Examples.",
    resources=RES + ["Cathode ray tube or video (if available)", "FIOS Chapter 28 Worked Examples (PDF)"],
    support="Give a labelled CRT diagram.",
    stretch="HL: find the radius of an electron's path (v = 3.0 × 10⁶ m s⁻¹) in a 2.0 × 10⁻³ T field using r = mv ÷ (Be). (8.5 × 10⁻³ m)",
    misconceptions=["Forgetting to convert eV to joules.", "Thinking cathode rays are visible."],
)

L3 = dict(
    title="The photoelectric effect and photons",
    spec=[S2],
    intentions=["Describe the photoelectric effect and its discovery", "Describe a photocell", "Define threshold frequency and work function",
                "Explain why the wave model fails and use E = hf"],
    prior="Chapter 17 (electromagnetic spectrum, c = fλ).",
    starter=[("Which has a higher frequency: UV or red light?", "UV"), ("c = fλ: λ = 500 nm. f?", "6.0 × 10¹⁴ Hz"), ("1 eV in J?", "1.6 × 10⁻¹⁹ J"), ("Is light a wave?", "Yes (it shows interference)")],
    blocks=[
        dict(k="concept", t="The photoelectric effect", m=6, pts=["1887 Hertz: sparks jump more easily when UV falls on an electrode", "1888 Hallwachs: UV makes a negatively charged zinc plate lose its charge",
                                                                 "Photoelectric effect: emission of electrons from a metal when light of suitable frequency falls on it"],
             note="Charged zinc plate on an electroscope: UV discharges it; visible light does not; a glass sheet (blocks UV) stops it. Never look at the UV lamp.", plan="Zinc plate and electroscope demonstration."),
        dict(k="concept", t="The photocell", m=5, pts=["Evacuated tube: a curved photocathode and a positive rod anode", "Light of suitable frequency releases photoelectrons, giving a photocurrent of a few μA",
                                                      "Photocurrent ∝ light intensity; stops when the light is switched off"],
             plan="The photocell."),
        dict(k="define", t="Threshold frequency and work function", m=5, items=[("Threshold frequency f₀", "Below it no electrons are emitted, however intense the light"),
                                                                                ("Work function φ", "The minimum energy needed to remove an electron from the metal surface"),
                                                                                ("Intensity", "Above f₀, brighter light gives more electrons (bigger photocurrent)")],
             plan="Threshold frequency and work function."),
        dict(k="concept", t="Einstein: photons", m=6, pts=["The wave model cannot explain a threshold frequency", "Light is a stream of photons, each with energy E = hf (h = 6.63 × 10⁻³⁴ J s)",
                                                         "One electron absorbs one photon. If hf < φ, no emission; if hf > φ, the extra energy is kinetic energy"],
             plan="The particle model of light."),
        dict(k="example", t="Energy of a photon", m=4, q="Find the energy of a photon of frequency 6.0 × 10¹⁴ Hz in joules and electronvolts.",
             steps=["E = hf = 6.63 × 10⁻³⁴ × 6.0 × 10¹⁴ = 3.98 × 10⁻¹⁹ J", "÷ 1.6 × 10⁻¹⁹"], ans="3.98 × 10⁻¹⁹ J (2.5 eV)", plan="Worked example."),
        dict(k="check", t="Practice", m=22, qs=[("Photon of frequency 1.0 × 10¹⁵ Hz. Energy?", "6.63 × 10⁻¹⁹ J (about 4.1 eV)"),
                                                ("Light below f₀ is made much brighter. Emission?", "None"), ("What does brighter light (above f₀) change?", "The number of electrons emitted"),
                                                ("Why could the wave model not explain the effect?", "It predicted emission at any frequency if the light was bright enough"),
                                                ("Work function 2.0 eV. In joules?", "3.2 × 10⁻¹⁹ J")],
             plan="Practice questions.")],
    exit=[("Define the photoelectric effect.", "Emission of electrons from a metal when light of suitable frequency falls on it"), ("E = hf: what is h?", "Planck's constant"),
          ("Define work function.", "The minimum energy to remove an electron from the surface")],
    homework="Photoelectric questions on the FIOS Chapter 28 Student Worksheet.",
    resources=RES + ["Zinc plate, electroscope, UV lamp, glass sheet (if available)"],
    support="Give a 'frequency decides if; intensity decides how many' card.",
    stretch="Explain why a single high-energy photon can release an electron when many low-energy ones cannot.",
    misconceptions=["Saying brighter light below threshold causes emission.", "Saying frequency changes the number of electrons."],
    safety="UV lamp: never look at it directly; use the shield and switch off when not in use.",
)

L4 = dict(
    title="Einstein's equation, applications and X-rays",
    spec=[S2],
    intentions=["HL: use hf = φ + ½mv²max and φ = hf₀", "Describe applications of the photoelectric effect", "Describe the hot cathode X-ray tube", "Compare X-ray production with the photoelectric effect"],
    prior="Lessons 1–3.",
    starter=[("E = hf: f = 5 × 10¹⁴ Hz?", "3.3 × 10⁻¹⁹ J"), ("Define work function.", "Minimum energy to remove an electron"), ("Thermionic emission needs?", "A hot metal"),
             ("Are X-rays EM waves?", "Yes")],
    blocks=[
        dict(k="formula", t="HL: Einstein's photoelectric law", m=5, f="hf = φ + ½mv²max", where=[("hf", "photon energy", "J"), ("φ", "work function = hf₀", "J"), ("½mv²max", "maximum kinetic energy", "J")],
             pts=["Maximum KE increases with frequency but not with intensity"], plan="Einstein's photoelectric law."),
        dict(k="example", t="HL: maximum speed", m=6, q="φ = 3.0 × 10⁻¹⁹ J and f = 8.0 × 10¹⁴ Hz. Find the maximum speed of the electrons and the threshold frequency.",
             steps=["hf = 5.30 × 10⁻¹⁹ J; ½mv² = 5.30 × 10⁻¹⁹ − 3.0 × 10⁻¹⁹ = 2.3 × 10⁻¹⁹ J", "v = √(2 × 2.3 × 10⁻¹⁹ ÷ 9.1 × 10⁻³¹) = 7.1 × 10⁵ m s⁻¹",
                    "f₀ = φ ÷ h = 3.0 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴"], ans="7.1 × 10⁵ m s⁻¹; 4.5 × 10¹⁴ Hz", plan="Worked example."),
        dict(k="concept", t="Applications", m=4, pts=["A beam on a photocell: break it and the current stops: burglar alarms, automatic doors, counting items",
                                                     "Film soundtracks; photomultiplier tubes (radiation detectors, night vision)", "Many are now replaced by semiconductor devices"],
             plan="Applications of the photoelectric effect."),
        dict(k="concept", t="X-rays", m=6, pts=["Röntgen, 1895: very penetrating, very high frequency electromagnetic radiation",
                                               "Hot cathode X-ray tube: thermionic emission; very high voltage (about 80 000 V) accelerates electrons onto a tungsten target",
                                               "Less than 1% of the energy becomes X-rays; the rest is heat, removed by coolant", "A lead shield with a small window protects people"],
             plan="The hot cathode X-ray tube."),
        dict(k="table", t="Photoelectric effect and X-rays compared", m=4, w=[2.0, 5.05, 5.05], head=["", "Photoelectric effect", "X-ray production"],
             rows=[["In", "Electromagnetic radiation strikes a metal", "Fast electrons strike a metal target"], ["Energy", "Given to electrons", "Lost by electrons"],
                   ["Out", "Electrons", "Electromagnetic radiation (X-rays)"]],
             plan="Comparison."),
        dict(k="check", t="Exam practice", m=23, qs=[("HL: φ = 2.0 eV. Threshold frequency?", "3.2 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴ = 4.8 × 10¹⁴ Hz"),
                                                     ("What happens to the maximum KE if the light is brighter?", "Nothing; more electrons are emitted"),
                                                     ("Why is tungsten used as the target?", "It has a high melting point"), ("Why is a coolant needed?", "Over 99% of the energy becomes heat"),
                                                     ("Give one use of a photocell.", "For example: burglar alarm, automatic door")],
             plan="Exam-style questions; then FIOS Chapter 28 Chapter Test.")],
    exit=[("HL: write Einstein's equation.", "hf = φ + ½mv²max"), ("X-ray tube: what goes in, what comes out?", "Electrons in, X-rays out"), ("Who discovered X-rays?", "Röntgen")],
    homework="FIOS Chapter 28 Chapter Test.",
    resources=RES + ["FIOS Chapter 28 Chapter Test (PDF)"],
    support="Give the comparison table with blanks.",
    stretch="Explain why X-ray production is described as 'the reverse' of the photoelectric effect.",
    misconceptions=["Forgetting to convert eV to joules.", "Saying intensity changes the maximum KE."],
)

CH = dict(n=28, title="The Electron", spec=[S1, S2], lessons=[L1, L2, L3, L4])
