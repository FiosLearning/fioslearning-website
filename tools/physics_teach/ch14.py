"""Chapter 14: Heat Transfer and Temperature Change. Content follows the FIOS Chapter 14 revision notes and Experiments 12 and 13."""
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 14 Revision Notes (PDF)", "FIOS Chapter 14 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.1: The transfer of heat energy and temperature change"]

def art():
    f, ax = graph("time (heating at a steady rate)", "temperature (°C)", 8.5, 4.8)
    t = [0, 1, 3, 5, 6, 12, 13]; T = [-20, 0, 0, 100, 100, 100, 120]
    t = [0, 1, 3, 6, 13, 14]; T = [-20, 0, 0, 100, 100, 120]
    ax.plot(t, T, color=BLUE, lw=3); ax.set_xticks([]); ax.set_xlim(0, 14.5); ax.set_ylim(-30, 135); ax.axhline(0, color=MUTE, lw=1)
    ax.text(1.2, 8, "melting:\ntemperature\nconstant", fontsize=13, color=RED); ax.text(7.8, 107, "boiling: temperature constant", fontsize=13, color=RED)
    ax.text(3.6, 40, "water\nwarms", fontsize=13, color=INK); ax.text(0.15, -27, "ice warms", fontsize=13, color=INK)
    save(f, "ch14_heating.png")

L1 = dict(
    title="States of matter and heat capacity",
    spec=SPEC,
    intentions=["Describe the three states of matter in terms of particles", "Explain that temperature stays constant during a change of state",
                "Define heat capacity and specific heat capacity", "Use Q = CΔθ and Q = mcΔθ"],
    prior="Chapter 13: temperature and the kelvin.",
    starter=[("Convert 20 °C to K.", "293.15 K"), ("A rise of 15 °C is a rise of how many kelvin?", "15 K"), ("Is heat the same as temperature?", "No: heat is energy"),
             ("Convert 250 g to kg.", "0.25 kg")],
    blocks=[
        dict(k="table", t="The states of matter", m=7, w=[2.6, 3.15, 3.15, 3.2], head=["", "Solid", "Liquid", "Gas"],
             rows=[["Particles", "Fixed positions; vibrate", "Close; slide past each other", "Far apart; move randomly, fast"],
                   ["Forces", "Large", "Weaker", "Negligible"], ["Shape and volume", "Fixed shape; hard to compress", "Flows; very hard to compress", "Fills container; easy to compress"]],
             plan="Particle model of solids, liquids and gases."),
        dict(k="image", t="Heating ice to steam", img="ch14_heating.png", m=6, cap="While a substance changes state, its temperature stays constant even though heat is being added.",
             plan="Heating curve; changes of state at constant temperature."),
        dict(k="define", t="Heat capacity", m=6, items=[("Heat capacity C", "The heat energy needed to change the temperature of an object by 1 K. Unit J K⁻¹. Q = CΔθ"),
                                                        ("Specific heat capacity c", "The heat energy needed to change the temperature of 1 kg of a substance by 1 K. Unit J kg⁻¹ K⁻¹"),
                                                        ("Link", "C = mc")],
             plan="Define heat capacity and specific heat capacity."),
        dict(k="formula", t="Specific heat capacity", m=4, f="Q = mcΔθ", where=[("Q", "heat gained or lost", "J"), ("m", "mass", "kg"), ("c", "specific heat capacity", "J kg⁻¹ K⁻¹"), ("Δθ", "change in temperature", "K or °C")],
             pts=["Water 4180; aluminium 910; iron 451; copper 390 J kg⁻¹ K⁻¹"], plan="Q = mcΔθ and typical values."),
        dict(k="example", t="Heating and cooling", m=5, q="(a) Heat 2.0 kg of water by 20 K. (b) Cool 0.50 kg of copper by 40 K. Find the heat energy in each case.",
             steps=["(a) Q = 2.0 × 4180 × 20 = 1.67 × 10⁵ J gained", "(b) Q = 0.50 × 390 × 40 = 7800 J lost"], ans="1.67 × 10⁵ J; 7800 J", plan="Worked examples."),
        dict(k="check", t="Practice", m=20, qs=[("Heat needed to warm 0.5 kg of water from 20 °C to 80 °C?", "0.5 × 4180 × 60 = 125 400 J"),
                                                ("An object has heat capacity 200 J K⁻¹. Heat to raise it by 15 K?", "3000 J"),
                                                ("Why does water make a good coolant?", "Its high specific heat capacity: it absorbs a lot of heat for a small temperature rise"),
                                                ("3000 J raises 0.2 kg of a metal by 33 K. Find c.", "3000 ÷ (0.2 × 33) = 455 J kg⁻¹ K⁻¹ (close to iron)")],
             plan="Practice with Q = mcΔθ and Q = CΔθ.")],
    exit=[("Define specific heat capacity.", "Heat energy needed to raise 1 kg of a substance by 1 K"), ("Unit of heat capacity?", "J K⁻¹"),
          ("What happens to the temperature while ice melts?", "It stays constant (0 °C)")],
    homework="Specific heat capacity questions on the FIOS Chapter 14 Student Worksheet.",
    resources=RES + ["FIOS Chapter 14 Student Worksheet (PDF)"],
    support="Give a Q = mcΔθ grid with each symbol and unit.",
    stretch="Explain, using specific heat capacity, why coastal places have milder winters.",
    misconceptions=["Mixing up heat capacity (whole object) and specific heat capacity (1 kg).", "Forgetting to convert grams to kilograms."],
)

L2 = dict(
    title="Measuring the specific heat capacity of water",
    spec=SPEC + [s for s in [xspec(12)] if s],
    intentions=["Carry out the electrical method to measure the specific heat capacity of water", "Calculate c from energy supplied, mass and temperature rise",
                "Explain sources of error and how to reduce heat loss"],
    prior="Lesson 1: Q = mcΔθ. Chapter 10: power and energy.",
    room="Lab",
    starter=[("Q = mcΔθ: what is c?", "Specific heat capacity"), ("Energy = power × ?", "time"), ("Specific heat capacity of water?", "4180 J kg⁻¹ K⁻¹"),
             ("A 50 W heater runs for 60 s. Energy?", "3000 J")],
    blocks=[
        dict(k="concept", t="The idea", m=5, pts=["An electric heater supplies a measured amount of energy to a known mass of water", "Measure the temperature rise",
                                                 "All the energy supplied goes into the water (ideally), so c = energy ÷ (mΔθ)"],
             plan="Explain the principle of the electrical method."),
        labfrom(12, 33, plan="Experiment 12: groups heat a known mass of water with an immersion heater, measure the energy supplied (joulemeter, or V, I and t) and the temperature rise, and calculate c."),
        dict(k="check", t="Calculate and evaluate", m=10, qs=[("A 40 W heater runs for 300 s in 0.20 kg of water. The temperature rises 14 K. Find c.", "12 000 ÷ (0.20 × 14) = 4286 J kg⁻¹ K⁻¹"),
                                                              ("Is the answer above or below 4180? Why?", "Above: some heat is lost to the surroundings, so the energy supplied is more than the water gains"),
                                                              ("Give one way to reduce heat loss.", "Insulate (lag) the container; use a lid; start below room temperature")],
             plan="Calculation from sample data and evaluation of errors.")],
    exit=[("Why is the measured c usually too high?", "Heat is lost to the surroundings and the container"), ("What measures the energy supplied?", "A joulemeter (or V, I and time)"),
          ("Formula for c?", "c = Q ÷ (mΔθ)")],
    homework="Write up Experiment 12.",
    resources=RES + ["Immersion heater, joulemeter (or voltmeter, ammeter and stopwatch), insulated container, thermometer, balance", "FIOS Experiment lab: Experiment 12 (physics/#lab-12)"],
    safety="Do not switch the heater on unless it is fully immersed. Take care with hot water.",
    support="Give a worked template for the calculation.",
    stretch="Why does starting a few degrees below room temperature and finishing the same amount above it reduce the error?",
    misconceptions=["Using the final temperature instead of the temperature rise."],
)

L3 = dict(
    title="Latent heat",
    spec=SPEC + [s for s in [xspec(13)] if s],
    level="Higher and Ordinary (specific latent heat, Q = ml, is Higher Level)",
    intentions=["Define latent heat, and latent heat of fusion and vaporisation", "Explain where the energy goes during a change of state", "(HL) Use Q = ml", "Carry out the experiment to measure the specific latent heat of fusion of ice"],
    prior="Lessons 1 and 2.",
    room="Lab",
    starter=[("Q = mcΔθ: heat to warm 1 kg of water by 10 K?", "41 800 J"), ("What happens to temperature during melting?", "It stays constant"),
             ("Name the change from liquid to gas.", "Evaporation or boiling (vaporisation)"), ("Particles in a liquid can…?", "Slide past each other")],
    blocks=[
        dict(k="define", t="Latent heat", m=6, items=[("Latent heat", "The heat energy needed to change the state of a substance without changing its temperature"),
                                                      ("Fusion", "Solid to liquid, at the melting point"), ("Vaporisation", "Liquid to gas, at the boiling point"),
                                                      ("Where the energy goes", "Into overcoming the forces between the molecules, not into raising their kinetic energy")],
             plan="Define latent heat; explain where the energy goes."),
        dict(k="formula", t="Specific latent heat (HL)", kick="Higher Level", m=5, f="Q = ml", where=[("l", "specific latent heat", "J kg⁻¹")],
             pts=["Fusion of ice: 3.3 × 10⁵ J kg⁻¹;  vaporisation of water: 2.3 × 10⁶ J kg⁻¹", "The same energy is given out in the reverse change"],
             plan="HL: specific latent heat and values for water."),
        dict(k="example", t="Ice to steam (HL)", m=6, q="Find the heat needed to turn 0.20 kg of water at 20 °C into steam at 100 °C.",
             steps=["Heating: 0.20 × 4180 × 80 = 66 880 J", "Boiling: 0.20 × 2.3 × 10⁶ = 4.6 × 10⁵ J", "Total = 66 880 + 460 000"], ans="5.3 × 10⁵ J", plan="Combined calculation."),
        labfrom(13, 25, plan="Experiment 13: groups add dried ice to warm water in a calorimeter and use heat lost by the water and calorimeter = heat gained by the ice to find l."),
        dict(k="check", t="Practice", m=6, qs=[("Heat to melt 0.50 kg of ice at 0 °C?", "0.50 × 3.3 × 10⁵ = 1.65 × 10⁵ J"),
                                               ("Why is a scald from steam worse than one from boiling water?", "Steam gives out its large latent heat of vaporisation as it condenses on the skin"),
                                               ("Why is the ice dried before it is added?", "Water on it would add mass that does not need latent heat to melt")],
             plan="Short questions.")],
    exit=[("Define latent heat.", "Heat to change state without a change in temperature"), ("Unit of specific latent heat?", "J kg⁻¹"),
          ("Which is bigger for water: l of fusion or l of vaporisation?", "Vaporisation")],
    homework="Write up Experiment 13. Latent heat questions in the FIOS Chapter 14 Worked Examples.",
    resources=RES + ["Calorimeter, ice, paper towels, thermometer, balance", "FIOS Experiment lab: Experiment 13 (physics/#lab-13)"],
    support="Give a 'heat lost = heat gained' template.",
    stretch="Explain why sweating cools you down.",
    misconceptions=["Using Q = mcΔθ during melting or boiling."],
)

L4 = dict(
    title="Heat transfer, insulation and heat pumps",
    spec=SPEC + ["Cross-cutting theme: Sustainability"],
    intentions=["Describe conduction, convection and radiation", "Define U-value and use it to compare materials", "Explain how insulation reduces energy use",
                "Explain how a heat pump transfers heat from a cooler to a warmer region"],
    prior="Lessons 1–3.",
    starter=[("Q = ml: what is l?", "Specific latent heat"), ("Does temperature change during boiling?", "No"), ("Name the three ways heat travels.", "Conduction, convection, radiation"),
             ("Unit of power?", "watt")],
    blocks=[
        dict(k="table", t="Heat transfer", m=10, w=[2.6, 5.0, 4.5], head=["", "How it works", "Notes"],
             rows=[["Conduction", "Particles at the hot end vibrate more and pass the vibration on; no overall movement", "Metals conduct well; wood and water are insulators"],
                   ["Convection", "Heated fluid becomes less dense and rises; cooler fluid takes its place", "Liquids and gases only; needs gravity"],
                   ["Radiation", "Hot surfaces emit electromagnetic waves", "Needs no medium; dark surfaces emit and absorb better"]],
             note="Demonstrations: a metal and a wooden rod with wax; potassium permanganate convection in a beaker; black and shiny cans cooling.",
             plan="Conduction, convection and radiation, with quick demonstrations."),
        dict(k="define", t="U-value", m=6, items=[("U-value", "The heat energy conducted per second through 1 m² of a structure when a temperature difference of 1 K is kept across it. Unit W m⁻² K⁻¹"),
                                                  ("Good insulator", "Low U-value. Heat flow rate = U-value × area × temperature difference")],
             plan="Define U-value; low U-value means good insulation."),
        dict(k="concept", t="Insulation and sustainability", m=5, pts=["To keep a room warm, heat must be supplied as fast as it escapes", "Attic, wall and floor insulation; double or triple glazing",
                                                                      "Thermal images show where heat escapes (red and yellow)", "Less heat loss: lower bills and less use of non-renewable fuels"],
             plan="Insulation and energy use in the home."),
        dict(k="concept", t="The heat pump", m=7, pts=["Moves heat from a cooler region to a warmer one, for example a fridge; work must be done",
                                                       "A liquid with a high latent heat of vaporisation and a low boiling point circulates in a closed circuit",
                                                       "At the expansion valve the pressure drops: the liquid vaporises and takes in latent heat from inside the fridge",
                                                       "At the compressor the pressure rises: the vapour condenses and gives out its latent heat to the surroundings"],
             plan="How a heat pump (fridge) works."),
        dict(k="check", t="Exam practice", m=20, qs=[("Why can convection not happen in a solid?", "Particles in a solid cannot move from place to place to form a current"),
                                                     ("A wall has U-value 0.5 W m⁻² K⁻¹, area 10 m² and a 20 K temperature difference. Heat loss per second?", "0.5 × 10 × 20 = 100 W"),
                                                     ("Which is the better insulator: U = 0.3 or U = 2.0?", "U = 0.3"),
                                                     ("How does heat reach us from the Sun?", "Radiation (no medium needed)"),
                                                     ("In a fridge, where does the liquid take in latent heat?", "In the pipes inside the fridge, after the expansion valve, as it vaporises")],
             plan="Exam-style questions; then FIOS Chapter 14 Examination Questions.")],
    exit=[("Define U-value.", "Heat conducted per second through 1 m² with a 1 K temperature difference"), ("Which surface emits radiation better: dull black or shiny?", "Dull black"),
          ("What job does the compressor do in a heat pump?", "Raises the pressure so the vapour condenses and gives out heat")],
    homework="FIOS Chapter 14 Chapter Test.",
    resources=RES + ["Conduction rods, beaker with potassium permanganate crystal, black and shiny cans (optional)", "FIOS Chapter 14 Examination Questions (PDF)", "FIOS Chapter 14 Chapter Test (PDF)"],
    support="Give the heat transfer table with gaps.",
    stretch="Why does a heat pump deliver more heat energy into a house than the electrical energy it uses?",
    misconceptions=["Thinking a high U-value is a good insulator.", "Saying convection happens in solids."],
)

CH = dict(n=14, title="Heat Transfer and Temperature Change", spec=SPEC + [s for s in [xspec(12), xspec(13)] if s] + ["Cross-cutting theme: Sustainability"], lessons=[L1, L2, L3, L4])
