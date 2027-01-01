"""Chapter 13: Temperature and Thermometers. Content follows the FIOS Chapter 13 revision notes and Experiment 11."""
import numpy as np
from art import *
from lab import labfrom, spec as xspec

RES = ["FIOS Chapter 13 Revision Notes (PDF)", "FIOS Chapter 13 Keywords and Definitions (PDF)"]
SPEC = ["Strand 2.1: The transfer of heat energy and temperature change"]

def art():
    f, ax = graph("temperature θ (°C)", "resistance R", 7, 4.6)
    t = np.linspace(0, 80, 200); ax.plot(t, np.exp(-t / 30), color=BLUE, lw=3)
    ax.set_xlim(0, 85); ax.set_ylim(0, 1.1); ax.set_yticks([])
    ax.set_title("Expected: thermistor calibration curve (shape only)", fontsize=13, color=INK)
    save(f, "ch13_calibration.png")

L1 = dict(
    title="Temperature and temperature scales",
    spec=SPEC,
    intentions=["Define temperature and give its SI unit", "Convert between degrees Celsius and kelvin", "Define thermometric property and thermometer",
                "Describe four thermometric properties"],
    prior="Junior Cycle: heat and temperature; using thermometers.",
    starter=[("Name the seven SI base units.", "metre, kilogram, second, ampere, kelvin, mole, candela"), ("At what temperature does water freeze in °C?", "0 °C"),
             ("Is heat the same as temperature?", "No: heat is energy; temperature measures hotness"), ("Does a metal expand or contract when heated?", "Expands")],
    blocks=[
        dict(k="define", t="Temperature", m=5, items=[("Temperature", "A measure of the hotness or coldness of a body"),
                                                      ("SI unit", "The kelvin (K), symbol T; one of the seven base units"),
                                                      ("Everyday unit", "The degree Celsius (°C), symbol θ. 1 K and 1 °C are the same size")],
             plan="Define temperature, the kelvin and the degree Celsius."),
        dict(k="table", t="Celsius and kelvin", m=6, w=[4.0, 4.05, 4.05], head=["Event", "Celsius (°C)", "Kelvin (K)"],
             rows=[["Absolute zero", "−273.15", "0"], ["Water freezes", "0", "273.15"], ["Water boils", "100", "373.15"]],
             plan="Compare the two scales."),
        dict(k="formula", t="Converting", m=5, f="T (K) = θ (°C) + 273.15", pts=["θ (°C) = T (K) − 273.15", "25 °C = 298.15 K;  310 K = 36.85 °C",
                                                                                 "A rise of 20 K is a rise of 20 °C", "Write 300 K, never 300 °K"],
             plan="Conversions between scales."),
        dict(k="define", t="Thermometric property", m=5, items=[("Thermometric property", "Any physical property that changes measurably with temperature"),
                                                                ("Thermometer", "An instrument based on a thermometric property, used to measure temperature")],
             plan="Define thermometric property and thermometer."),
        dict(k="table", t="Thermometers", m=9, w=[3.2, 3.3, 2.4, 3.2], head=["Thermometer", "Thermometric property", "Range", "Comment"],
             rows=[["Mercury-in-glass", "Length of liquid column", "−39 to 356 °C", "Cheap; mercury dangerous if broken"],
                   ["Alcohol-in-glass", "Length of liquid column", "−114 to 78 °C", "Cheap, portable"],
                   ["Platinum resistance", "Electrical resistance", "−200 to 1200 °C", "Very accurate; slow to respond"],
                   ["Thermocouple", "Voltage (emf)", "−250 to 1500 °C", "Small; follows rapid changes"], ["Constant-volume gas", "Pressure of a fixed mass of gas", "−270 to 1500 °C", "Very accurate: the standard; bulky and slow"]],
             plan="Types of thermometer; colour as a fourth property (furnaces, crystals)."),
        dict(k="check", t="Practice", m=18, qs=[("Convert 37 °C to kelvin.", "310.15 K"), ("Convert 77 K to °C.", "−196.15 °C"),
                                                ("A temperature rises from 20 °C to 50 °C. What is the rise in kelvin?", "30 K"),
                                                ("Name the thermometric property of a thermocouple.", "The emf (voltage) between two junctions of different metals"),
                                                ("What happens to the resistance of a thermistor as temperature rises?", "It decreases rapidly")],
             plan="Conversion and thermometric property questions.")],
    exit=[("SI unit of temperature?", "kelvin"), ("0 K in °C?", "−273.15 °C"), ("Define thermometric property.", "A property that changes measurably with temperature")],
    homework="Learn the four thermometric properties and the conversion formula.",
    resources=RES + ["Examples of thermometers to show (liquid-in-glass, digital, thermocouple)"],
    support="Give a number line from −300 to 400 with both scales marked.",
    stretch="Why can a temperature in kelvin never be negative?",
    misconceptions=["Writing °K.", "Confusing heat and temperature.", "Using θ for kelvin and T for Celsius."],
)

L2 = dict(
    title="Comparing thermometers",
    spec=SPEC + [s for s in [xspec(11)] if s],
    intentions=["List the features of a good thermometric property", "Explain why different thermometers give different readings at the same temperature",
                "Carry out the experiment to compare thermometric properties and calibrate a thermistor"],
    prior="Lesson 1.",
    room="Lab",
    starter=[("Convert 100 °C to K.", "373.15 K"), ("Thermometric property of a mercury thermometer?", "Length of the liquid column"),
             ("What happens to a metal's resistance as it is heated?", "It increases"), ("Which thermometer follows rapid temperature changes?", "Thermocouple")],
    blocks=[
        dict(k="concept", t="A good thermometric property", m=7, pts=["Accurately measurable and very sensitive to temperature change",
                                                                     "Varies continuously and linearly with temperature over a wide range",
                                                                     "Takes very little heat from the object (small heat capacity)", "Responds quickly to a change in temperature"],
             plan="Characteristics of a good thermometric property."),
        dict(k="concept", t="Why thermometers disagree", m=5, pts=["Each thermometric property varies with temperature in its own way",
                                                                   "Two thermometers agree at the fixed points they are calibrated at, but may differ between them",
                                                                   "So a thermistor must be calibrated against a standard thermometer"],
             plan="Why thermometers based on different properties can disagree."),
        labfrom(11, 28, img="ch13_calibration.png", plan="Experiment 11: groups heat water, recording thermistor resistance against the liquid-in-glass thermometer reading, and draw a calibration curve."),
        dict(k="check", t="Exam practice", m=8, qs=[("Give two features of a good thermometric property.", "Any two from the list: measurable, sensitive, wide range, linear, quick response, small heat capacity"),
                                                    ("Why must a thermistor be calibrated?", "Its resistance does not change linearly with temperature, so it needs a graph against a standard thermometer"),
                                                    ("Why is a platinum resistance thermometer poor at following rapid changes?", "It has a large heat capacity")],
             plan="Exam-style questions; then FIOS Chapter 13 Chapter Test.")],
    exit=[("What is a calibration curve?", "A graph of the thermometric property against temperature from a standard thermometer"),
          ("Does a thermistor's resistance rise or fall with temperature?", "Fall"), ("Name one feature of a good thermometric property.", "For example: varies linearly with temperature")],
    homework="Write up Experiment 11. FIOS Chapter 13 Chapter Test.",
    resources=RES + ["Thermistor, ohmmeter, liquid-in-glass thermometer, beaker of water, heat source", "FIOS Experiment lab: Experiment 11 (physics/#lab-11)", "FIOS Chapter 13 Chapter Test (PDF)"],
    safety="Take care with hot water and the heat source.",
    support="Give a results table and axes for the calibration curve.",
    stretch="Use your calibration curve to find the temperature when the resistance is half its room-temperature value.",
    misconceptions=["Saying resistance always rises with temperature: it falls for thermistors."],
)

CH = dict(n=13, title="Temperature and Thermometers", spec=SPEC + [s for s in [xspec(11)] if s], lessons=[L1, L2])
