"""One vetted simulation, video or reference link per lesson (where one genuinely helps).

Every URL here was checked by hand. PhET simulations are the free HTML5 versions, which run in any browser
with no sign-up. Lessons with no entry are hands-on or discussion lessons where a simulation adds nothing;
the lesson card says so rather than linking something weak.
"""

PHET = "https://phet.colorado.edu/en/simulations/"
P = {  # PhET slug -> display name
    "states-of-matter-basics": "States of Matter: Basics",
    "density": "Density",
    "build-an-atom": "Build an Atom",
    "isotopes-and-atomic-mass": "Isotopes and Atomic Mass",
    "build-a-molecule": "Build a Molecule",
    "balancing-chemical-equations": "Balancing Chemical Equations",
    "reactants-products-and-leftovers": "Reactants, Products and Leftovers",
    "ph-scale-basics": "pH Scale: Basics",
    "concentration": "Concentration",
    "energy-forms-and-changes": "Energy Forms and Changes",
    "energy-skate-park-basics": "Energy Skate Park: Basics",
    "energy-skate-park": "Energy Skate Park",
    "pendulum-lab": "Pendulum Lab",
    "forces-and-motion-basics": "Forces and Motion: Basics",
    "friction": "Friction",
    "gravity-and-orbits": "Gravity and Orbits",
    "my-solar-system": "My Solar System",
    "circuit-construction-kit-dc": "Circuit Construction Kit: DC",
    "ohms-law": "Ohm's Law",
    "natural-selection": "Natural Selection",
    "greenhouse-effect": "The Greenhouse Effect",
    "hookes-law": "Hooke's Law",
    "center-and-variability": "Center and Variability",
}
O = {  # other vetted links: key -> (title, url, source)
    "cells": ("Inside a cell (interactive)", "https://teach.genetics.utah.edu/content/cells/", "University of Utah"),
    "heredity": ("Heredity and traits", "https://teach.genetics.utah.edu/content/heredity/", "University of Utah"),
    "genes": ("Basics of genes and inheritance", "https://learn.genetics.utah.edu/content/basics", "University of Utah"),
    "bdi": ("Biodiversity maps and species records", "https://biodiversityireland.ie", "National Biodiversity Data Centre"),
    "seasons": ("What causes the seasons?", "https://spaceplace.nasa.gov/seasons/", "NASA Space Place"),
    "moon": ("Moon phases", "https://spaceplace.nasa.gov/moon-phases/", "NASA Space Place"),
    "esa": ("ESA classroom resources", "https://www.esa.int/Education/Classroom_resources", "European Space Agency"),
    "seai": ("SEAI schools energy resources", "https://www.seai.ie/plan-your-energy-journey/schools", "SEAI"),
    "hse": ("How to clean your hands", "https://www.hse.ie/conditions/how-to-clean-your-hands/", "HSE"),
    "noaa": ("Trends in atmospheric carbon dioxide", "https://gml.noaa.gov/ccgg/trends/", "NOAA"),
    "epa": ("Ireland is warmer and wetter: the evidence", "https://epa.ie/news-releases/news-releases-2021/the-evidence-is-clear-global-climate-change-means-ireland-is-warmer-and-wetter.php", "EPA"),
}

# (unit, lesson) -> list of keys (PhET slug or key in O) and a short "how to use it" line
L = {
    (1, 4): (["pendulum-lab"], "Change one variable at a time (length, mass, angle) and time ten swings."),
    (1, 5): (["friction"], "Use it after the practical to see why surfaces change the result."),
    (1, 7): (["center-and-variability"], "Show how one anomaly pulls the mean, and why repeats help."),
    (1, 8): (["energy-forms-and-changes"], "Practise turning an observation into a model-based explanation."),
    (2, 1): (["states-of-matter-basics"], "Watch particle spacing and motion in solid, liquid and gas."),
    (2, 2): (["states-of-matter-basics"], "Heat and cool a substance and watch the particles change state."),
    (2, 3): (["reactants-products-and-leftovers"], "New substances form in a reaction; nothing is created or lost."),
    (2, 4): (["balancing-chemical-equations"], "Count atoms on both sides: the same atoms, rearranged."),
    (2, 5): (["build-an-atom"], "Build atoms of the first elements and see how the element is fixed by protons."),
    (2, 6): (["build-a-molecule"], "Join atoms into simple compounds and read their formulae."),
    (2, 7): (["concentration"], "Add solute, add water and watch concentration and saturation change."),
    (2, 9): (["density"], "Compare materials of equal mass or equal volume."),
    (3, 2): (["cells"], "Zoom into an animal cell and name the parts students saw."),
    (3, 3): (["cells"], "Compare plant and animal cells side by side."),
    (3, 4): (["cells"], "Scale from cell to tissue to organ."),
    (3, 5): (["bdi"], "Look up species recorded near the school before the habitat study."),
    (3, 6): (["natural-selection"], "See how a trait helps survival in one environment and not another."),
    (3, 9): (["bdi"], "Check local records to compare biodiversity between areas."),
    (3, 10): (["bdi"], "Find a real local species or habitat for the conservation plan."),
    (4, 1): (["esa"], "Images and short videos for the cosmic address activity."),
    (4, 2): (["my-solar-system"], "Set up planets and watch orbits change with distance."),
    (4, 3): (["gravity-and-orbits"], "Compare gravity and orbits for different bodies."),
    (4, 4): (["gravity-and-orbits"], "Discuss what the model shows well and what it leaves out."),
    (4, 5): (["gravity-and-orbits"], "Earth–Sun–Moon system to scale and not to scale."),
    (4, 6): (["seasons"], "Short animation: tilt, not distance, causes the seasons."),
    (4, 7): (["moon"], "Phases explained with a simple diagram and activity."),
    (4, 8): (["esa"], "Current missions and classroom kits."),
    (5, 1): (["energy-forms-and-changes"], "Build systems and track energy stores and transfers."),
    (5, 2): (["pendulum-lab"], "Energy view of a swinging pendulum: total stays the same."),
    (5, 3): (["energy-skate-park-basics"], "Read energy bar charts and pie charts."),
    (5, 4): (["energy-skate-park"], "Add friction and see energy dissipated as heat."),
    (5, 5): (["energy-forms-and-changes"], "Model the device's input and output energy."),
    (5, 6): (["energy-skate-park-basics"], "Reduce friction and compare useful and wasted energy."),
    (5, 7): (["energy-forms-and-changes"], "Solar panel and other sources in one system."),
    (5, 8): (["seai"], "Irish energy data and lesson ideas."),
    (5, 9): (["circuit-construction-kit-dc"], "Build a simple circuit and follow the energy to the bulb."),
    (6, 1): (["build-an-atom"], "Protons, neutrons and electrons; charge and mass."),
    (6, 2): (["isotopes-and-atomic-mass"], "Link atomic number and mass to the Periodic Table."),
    (6, 3): (["build-a-molecule"], "Element, compound or mixture: build and sort."),
    (6, 4): (["build-a-molecule"], "Read formulae and count atoms in each molecule."),
    (6, 5): (["circuit-construction-kit-dc"], "Test which materials conduct, using the virtual tester."),
    (6, 7): (["ph-scale-basics"], "Test everyday liquids and dilute them."),
    (7, 8): (["hse"], "The six-step handwashing guide used in Irish hospitals."),
    (8, 1): (["bdi"], "Species records for the habitats you will survey."),
    (8, 3): (["natural-selection"], "Adaptation and competition in a changing environment."),
    (8, 5): (["greenhouse-effect"], "Carbon dioxide and energy in the atmosphere."),
    (8, 6): (["bdi"], "Pollinators and ecosystem benefits in Ireland."),
    (8, 7): (["greenhouse-effect"], "Add greenhouse gases and watch temperature change."),
    (8, 8): (["bdi"], "Real Irish recording schemes students can join."),
    (9, 1): (["density"], "Mass, volume and density refresher."),
    (9, 2): (["forces-and-motion-basics"], "Speed and distance–time thinking."),
    (9, 3): (["hookes-law"], "Force and extension: spot the pattern and the limit."),
    (9, 4): (["forces-and-motion-basics"], "Unbalanced force gives acceleration."),
    (9, 5): (["forces-and-motion-basics"], "Balanced and unbalanced forces, friction on and off."),
    (10, 1): (["circuit-construction-kit-dc"], "Build circuits and measure current with the ammeter."),
    (10, 2): (["circuit-construction-kit-dc"], "Use the voltmeter across components."),
    (10, 3): (["ohms-law"], "See how V, I and R are linked."),
    (10, 4): (["circuit-construction-kit-dc"], "Compare bulbs of different power."),
    (10, 5): (["circuit-construction-kit-dc"], "Series and parallel: what happens when one bulb fails?"),
    (10, 6): (["circuit-construction-kit-dc"], "Add switches and resistors to a circuit."),
    (10, 7): (["energy-forms-and-changes"], "Follow energy from source to appliance."),
    (10, 8): (["seai"], "Irish electricity and energy-saving data."),
    (11, 2): (["genes"], "What genes and chromosomes are, with short animations."),
    (11, 3): (["heredity"], "Inherited and environmental variation."),
    (11, 4): (["natural-selection"], "Run generations and watch a population change."),
    (11, 5): (["natural-selection"], "Selection pressures and diversity."),
    (12, 2): (["greenhouse-effect"], "How the greenhouse effect works."),
    (12, 3): (["noaa"], "The live Mauna Loa carbon dioxide record."),
    (12, 4): (["epa"], "Irish evidence of climate change."),
    (12, 5): (["seai"], "Irish responses: energy and retrofit data."),
    (12, 7): (["bdi"], "Biodiversity and food production in Ireland."),
}


def for_lesson(u, n):
    """List of (title, url, source, is_sim) plus the how-to line, or ([], '') when none."""
    keys, how = L.get((u, n), ([], ""))
    out = []
    for k in keys:
        if k in P:
            out.append((P[k], PHET + k, "PhET simulation", True))
        else:
            t, url, src = O[k]
            out.append((t, url, src, False))
    return out, how
