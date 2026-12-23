"""Every key word has a scientific definition and a simple English meaning.

Each line below is: word | simple English | scientific definition. A blank scientific definition keeps the one
from definitions.py (or the FIOS chapter); a blank simple meaning keeps the chapter's. SENSES in definitions.py wins
over this list when a unit needs a different meaning.
"""
import re

TEXT = """
observation | What you see, hear, feel or measure. | Information collected using the senses or a measuring instrument
inference | A smart guess from what you saw. | An explanation or conclusion based on observations and what is already known
evidence | Facts that help show if an idea is right. |
hypothesis | An idea you can test. | A testable explanation or prediction that can be checked by an investigation
testable question | A question you can answer with an experiment. |
hazard | Something that could hurt you. | Anything with the potential to cause harm
risk | The chance of getting hurt. |
control measure | What you do to stay safe. |
ppe | Safety gear you wear. |
goggles | Safety glasses. | Protective eyewear worn to stop chemicals or fragments entering the eyes
spill | Something knocked over by mistake. | A liquid or solid that has accidentally escaped from its container
hazard symbol | A warning picture on a bottle. |
unit | What you measure in, like cm or g. | A standard amount used to express a measured quantity, such as the metre or gram
scale | The marks you read, or how big a model is. |
independent | The one thing you change. | Describes the variable that is deliberately changed in an investigation
dependent | The thing you measure. | Describes the variable that is measured in an investigation
controlled | The things you keep the same. | Describes the variables that are kept constant so that a test is fair
fair test | Change one thing, keep the rest the same. | An investigation in which only the independent variable is changed and all other variables are kept constant
prediction | What you think will happen. | A statement of the expected result of an investigation, based on scientific ideas
repeat | Do it again to check. | To carry out a measurement again to check that the results are reliable
mean | The average. | The sum of all the values divided by the number of values
control | The normal one you compare with. | A set-up in which the variable being tested is not applied, used for comparison
reliable | You get the same result again. |
graph | A picture of your results. | A diagram showing the relationship between two variables
axis | A number line on a graph. |
line of best fit | A smooth line through the middle of the points. |
pattern | Something that happens again and again. | A regular trend or repeated feature in data or observations
relationship | How two things are linked. |
anomaly | An odd result. | A result that does not fit the pattern of the other results
anomalous result | An odd result that does not fit. |
error | How far off a measurement is. |
improvement | A way to make it better. |
heat transfer | Heat moving from hot to cold. | The movement of thermal energy from a region of higher temperature to one of lower temperature
claim | What you say is true. |
reasoning | Explaining why, using science. |
audience | The people you are talking to. | The group of people that a piece of communication is intended for
limitation | Something that makes the results weaker. |
scientific communication | Telling others what you found out. |
method | The steps you follow. |
results | What you found. |
conclusion | What your results tell you. |
evaluation | Saying what went well and what to fix. |
particle | A tiny bit of matter. |
vibrate | Shake quickly on the spot. |
arrangement | How things are laid out. |
freezing | Liquid to solid. | The change of state from a liquid to a solid
evaporating | Liquid slowly turning to gas. | The change of state from a liquid to a gas at the surface, below the boiling point
condensing | Gas turning to liquid. | The change of state from a gas to a liquid on cooling
reversible | You can change it back. | Describes a change that can be undone to give the starting materials back
new substance | Something that was not there before. | A substance with different properties, formed in a chemical change
conservation of mass | Nothing is lost, so the mass stays the same. | In a closed system, the total mass of the reactants equals the total mass of the products
closed system | Nothing gets in or out. | A system in which no matter can enter or leave
bond | What holds atoms together. | A force of attraction that holds atoms together in a substance
dissolve | Mix into a liquid until you cannot see it. | To mix completely with a solvent to form a solution
settle | Sink to the bottom. |
magnetic separation | Using a magnet to pull out metal. |
property | What a material is like. | A characteristic that describes how a substance looks or behaves
absorbent | Soaks up liquid. | Able to take in and hold a liquid
flexible | Bends without breaking. |
magnetic | A magnet pulls it. |
waterproof | Keeps water out. | Does not allow water to pass through
durable | Lasts a long time. | Able to withstand wear, pressure or damage for a long time
reuse | Use it again. |
reduce | Use less. |
durability | How long it lasts. | The ability of a material to withstand wear, pressure or damage
waste | Things we throw away. | Unwanted material left over after a process or after use
living | Alive. | Able to carry out all the characteristics of life, such as nutrition, respiration and reproduction
non-living | Was never alive. | Has never carried out the characteristics of life
once-living | Used to be alive. |
growth | Getting bigger. | A permanent increase in size; one of the characteristics of life
sensitivity | Noticing changes and reacting. | The ability of an organism to detect and respond to changes in its surroundings
mitochondria | Where the cell releases its energy. | Organelles in which aerobic respiration takes place, releasing energy (singular: mitochondrion)
epidermis | The outer skin layer. | The outer layer of cells covering a plant or animal
organ system | Organs working as a team. |
specialised | Built for one job. | Describes a cell with a structure adapted to carry out a particular function
tally | Counting with marks. |
sampling | Checking a small part to learn about the whole. | Studying a small, representative part of a habitat to estimate what is in the whole habitat
ground cover | How much ground the plants cover. | The percentage of the ground covered by a particular type of plant
random | By chance, not chosen. | Selected by chance, so that every part is equally likely to be chosen and bias is avoided
dispersal | Seeds spreading out. | The movement of seeds or organisms away from the parent
survival | Staying alive. |
model | A simple version that helps explain something. |
wind | Moving air. | The movement of air from areas of high pressure to areas of low pressure; it disperses some seeds
predator | An animal that hunts others. |
prey | An animal that gets eaten. |
energy transfer | Energy moving from one place to another. |
biodiversity | All the different living things in a place. | The variety of species living in an area
species richness | How many kinds of living things there are. |
transect | A line you walk along and count living things. | A line across a habitat along which organisms are recorded at intervals
sample | A small part of the whole. | A small part chosen to represent the whole
pollinator | An animal that carries pollen, like a bee. |
benefit | A good thing you get from it. |
proposal | A plan you suggest. |
diameter | The distance across the middle. |
astronomical unit | The distance from the Earth to the Sun. |
composition | What it is made of. | The substances that something is made of, and their proportions
simulation | A pretend version, often on a computer. |
representation | A way to show an idea. |
rotation | Spinning round. | The spinning of an object around its own axis; the Earth rotates once every 24 hours
day | When your side faces the Sun, or 24 hours. | The time the Earth takes to rotate once on its axis (24 hours); also the period when a place faces the Sun
night | When your side faces away from the Sun. | The period when a place on the Earth faces away from the Sun
tilt | Leaning to one side. | The angle of the Earth's axis, about 23.5°, which causes the seasons
solstice | The longest or shortest day. |
equinox | Day and night are the same length. |
phase | The shape of the Moon we see. |
full moon | The whole round Moon is lit. |
shadow | A dark shape where light is blocked. |
probe | A spacecraft with no people in it. |
design | A plan for something you will make. |
impact | The effect it has. | The effect that one thing has on another
energy store | Where energy is kept. | A way in which energy is held in an object or system, such as kinetic, thermal, chemical or gravitational
transfer | Move from one place to another. | The movement of energy or matter from one place or store to another
kinetic | Movement energy. | Describes the energy an object has because it is moving
thermal | Heat energy. | Describes the energy a substance has because of the movement of its particles, linked to its temperature
gravitational potential | Energy from being high up. | Describes the energy stored in an object because of its height above a reference level
dissipated | Spread out and wasted. |
pendulum | A weight that swings on a string. |
potential | Stored energy, ready to use. | Describes stored energy that an object has because of its position or shape
dissipation | Energy spreading out and being wasted. |
height | How high up it is. | The vertical distance of an object above a reference level, measured in metres
gravitational potential energy | The energy something has from being high up. | The energy stored in an object because of its height, calculated using E = mgh
work done | Energy used to move something with a force. |
rate | How fast it happens. | How much a quantity changes in a given time
device | A machine or gadget. |
transformation | Energy changing from one kind to another. |
test | Try it out and see. |
evaluate | Decide how good it is and say why. | To judge the strengths and weaknesses of something using evidence
renewable | It will not run out. | Describes an energy source that is naturally replaced and will not run out, such as solar or wind
solar | From the Sun. | Relating to, or using energy from, the Sun
absorb | Soak it up. |
reflect | Bounce back. | To send light, heat or sound back from a surface
advantage | A good point. |
kilowatt-hour | The unit on your electricity bill. | A unit of electrical energy: the energy used by a 1 kW appliance in 1 hour
appliance | A machine that uses electricity, like a kettle. |
demand | How much people want or need. | The amount of energy that people need or use in a given time
saving | Using less, so less is wasted. |
led | A light that wastes little energy. |
filament | The thin wire that glows in an old bulb. |
alkali metal | A soft metal that reacts fast with water. |
halogen | A very reactive non-metal, like chlorine. |
noble gas | A gas that hardly ever reacts. |
pure | Only one thing in it. | Made up of only one substance, with nothing else mixed in
chemically combined | Joined so you cannot just pull them apart. |
formula | A short code for a compound. |
ratio | How much of one thing compared with another. |
valency | How many bonds an atom makes. |
subscript | The small low number in a formula. |
hardness | How hard it is to scratch. | The resistance of a material to being scratched or dented
collision | A crash between particles. |
effervescent | Fizzing. | Giving off bubbles of gas
ph | A number that shows how acidic or alkaline something is. | A scale from 0 to 14 that shows how acidic or basic a solution is; 7 is neutral
exothermic | Gives out heat. | Describes a reaction that releases heat energy to the surroundings
endothermic | Takes in heat or light energy. | Describes a reaction that takes in energy from the surroundings
energy profile | A graph of energy during a reaction. |
yeast | A tiny fungus that makes bread rise. |
fermentation | Yeast turning sugar into alcohol and gas. | Anaerobic respiration in yeast, in which glucose is converted to ethanol and carbon dioxide
carbon dioxide | The gas we breathe out and plants take in. | A gas (CO₂) produced in respiration and combustion and used in photosynthesis; it turns limewater milky
green chemistry | Making chemicals in a cleaner way. |
digestive system | The body parts that break down food. |
absorption | Food passing into the blood. | The movement of digested food from the small intestine into the blood
starch | A food store in plants, like in potatoes. |
iodine | Turns blue-black if starch is there. | A solution used to test for starch; it changes from yellow-brown to blue-black when starch is present
heart | Pumps blood around your body. |
recovery | Getting back to normal after exercise. |
bronchi | The two pipes into the lungs. |
alveoli | Tiny air bags in the lungs. |
inhale | Breathe in. | To draw air into the lungs
exhale | Breathe out. | To push air out of the lungs
breathing rate | How many breaths you take in a minute. |
oxygen | The gas we need from the air. | A gas needed for aerobic respiration and released in photosynthesis; it makes up about 21% of air
data | Facts and numbers you collect. |
correlation | Two things that change together. | A link between two variables in which one changes as the other changes; it does not prove that one causes the other
lifestyle | How you live each day. |
micro-organism | A living thing too small to see. | An organism that can be seen only with a microscope, such as a bacterium
hygiene | Keeping clean to stay healthy. |
infection | Germs getting in and growing. |
bias | Leaning to one side unfairly. | A tendency to favour one result or opinion unfairly
sample size | How many you tested. |
source | Where you got the information. |
anonymous | No names given. | Not identifying who a person is
plan | Deciding the steps before you start. |
abiotic | Not living, like light or water. | Describes a non-living factor that affects organisms in a habitat, such as light, temperature or water
light | What lets us see and plants make food. | A form of energy; an abiotic factor that plants need for photosynthesis
moisture | How wet it is. | The amount of water present in soil or air
cycle | Something that goes round and round. |
ecosystem service | Something useful nature does for us. |
pollination | Pollen moving from one flower to another. | The transfer of pollen from the male part (anther) to the female part (stigma) of a flower
spread | Move out over a bigger area. | The movement of something outwards over an area
uncertainty | How much the measurement could be off. | The range within which the true value of a measurement is likely to lie, such as ±0.5 cm
resolution | The smallest amount it can show. |
instrument | A tool for measuring. | A device used to measure a quantity
average | A middle or typical value. |
m/s | How many metres it goes each second. | Metres per second, the unit of speed and velocity
gradient | How steep the line is. | The slope of a line on a graph: the change in the vertical value divided by the change in the horizontal value
speed–time graph | A graph of how fast something goes. |
velocity change | How much its speed or direction changed. | The difference between an object's final velocity and its starting velocity
spring balance | A spring that measures force. |
normal reaction | The push back from a surface. | The force exerted by a surface on an object resting on it, at right angles to the surface
structure | Something built from parts. |
load | The weight it has to hold. |
span | The gap a bridge crosses. |
strength | How much it can take before it breaks. | The maximum force a material or structure can withstand before it breaks
cushioning | Soft material that protects from a bump. |
prototype | The first try at a design. |
equipment | The things you need. | The apparatus and materials needed for an investigation
calculate | Work it out with numbers. |
improve | Make it better. | To change something, using evidence, so that it works better
ampere | The unit for current. | The unit of electric current (symbol A)
charge | What makes electricity when it moves. | A property of particles that can be positive or negative; a flow of charge is an electric current
potential difference | The push that moves the current. | The energy transferred per unit of charge between two points in a circuit, measured in volts
volt | The unit for voltage. |
parallel | More than one path. | Describes a circuit in which the current can flow through more than one path
ohm | The unit for resistance. |
v = ir | Voltage is current times resistance. | Ohm's law: voltage (V) = current (A) × resistance (Ω)
p = vi | Power is voltage times current. | Electrical power (W) = voltage (V) × current (A)
rating | How much power it uses. |
series | One path only. | Describes a circuit in which there is only one path for the current
branch | One of the paths in a circuit. |
brightness | How much light it gives. | The amount of light given out by a source, such as a bulb
ldr | A part that senses light. |
sensor | A part that notices a change. |
input device | A part that sends a signal in. |
energy transformation | Energy changing from one kind to another. |
kwh | The unit on your electricity bill. | Kilowatt-hour: the energy used by a 1 kW appliance in 1 hour
lifecycle | The whole life of a product, from start to bin. | All the stages of a product, from extracting raw materials to making, using and disposing of it
audit | A careful check. | A systematic check, such as recording how energy is used in a building
secondary data | Data someone else collected. |
ssi | Your 3rd Year science research project. |
asexual | One parent, and the young are copies. | Reproduction involving one parent and no gametes; the offspring are genetically identical to the parent
sexual | Two parents, and the young are a mix. | Reproduction involving the joining of two gametes; the offspring show variation
offspring | The young, or babies. | The new individuals produced by reproduction
clone | An exact copy. |
propagation | Growing new plants from bits of an old one. |
allele | A version of a gene. |
probability | How likely it is. |
continuous | Any value in a range, like height. | Describes variation that can take any value within a range, such as height
discontinuous | Set groups only, like blood group. | Describes variation that falls into distinct groups, such as blood group
histogram | Bars that touch, for data like height. | A chart for continuous data in which the bars touch and show how many values fall in each range
homologous structure | Same bones, different use. |
sperm | The male sex cell. | The male gamete in animals
egg | The female sex cell. | The female gamete in animals
myth | Something people believe that is not true. |
genetic testing | Checking your genes. |
consent | Saying yes when you know what it means. |
discovery | Finding something new. | The finding of something that was not known before
store | A place where something is kept. |
albedo | How much light bounces off a surface. |
trend | The way things are heading over time. |
variability | How much it goes up and down. | How much the values in a set of data differ from each other
co₂ | A gas that traps heat. | Carbon dioxide, a greenhouse gas released by respiration and by burning fuels
dataset | A set of information. |
agriculture | Farming. | The growing of crops and keeping of animals for food and other products
insulation | Keeps heat in. | Material that slows the transfer of heat
initiative | A new plan to fix a problem. |
energy saving | Using less energy. |
recycle | Turn old things into new things. | To process used materials so that they can be made into new products
food production | Growing, making and preparing food for people. | The growing, rearing and processing of plants and animals to supply food
yield | How much you get from a crop. | The amount of a crop or product obtained
perspective | How someone sees it. |
decision | What you choose. |
next step | What to do next. |
reflection | Thinking about how it went. |
rust | The orange flakes on old iron. | Iron oxide, formed when iron reacts with oxygen and water
respiration | | The chemical process in living cells that releases energy from food (glucose)
solution | | A mixture in which a solute is completely dissolved in a solvent
metal | | An element that tends to form positive ions; most are shiny and good conductors of heat and electricity
non-metal | | An element that tends to form negative ions or share electrons; most are poor conductors
alkali | | A base that dissolves in water, giving a pH above 7
enzyme | | A protein made by living cells that speeds up chemical reactions without being used up
speed | | The distance travelled in a given time: speed = distance ÷ time
acceleration | | The rate of change of velocity: change in velocity ÷ time taken
force | | A push or a pull that can change the speed, direction or shape of an object
newton | The unit for force. | The unit of force (symbol N)
time | How long it takes. |
weight | | The force of gravity acting on an object, measured in newtons
power | | The rate at which energy is transferred, measured in watts
watt | The unit for power. | The unit of power (symbol W): 1 joule per second
joule | The unit for energy. | The unit of energy and work (symbol J)
proportional | Double one and the other doubles. | Two quantities are directly proportional when multiplying one by a number multiplies the other by the same number
current | The flow of electricity. | The flow of electric charge in a circuit, measured in amperes
voltage | | The energy transferred per unit of charge between two points in a circuit, measured in volts
resistance | How hard it is for current to flow. | A measure of how much a component opposes the flow of current, measured in ohms
recessive | It shows only with two copies. | A form of a gene whose effect shows only when two copies are present
gamete | A sperm or egg cell. | A sex cell, such as a sperm or egg, that joins with another in sexual reproduction
genotype | | The combination of genes that an organism has for a characteristic
phenotype | | The characteristics of an organism that can be observed
adaptation | | An inherited feature that helps an organism to survive in its habitat
environment | | The living and non-living surroundings of an organism
ecosystem | | A community of living things and the non-living things around them, all interacting
virus | | A microscopic particle that causes disease and can reproduce only inside living cells
bacteria | | Single-celled micro-organisms with no nucleus; some cause disease and many are helpful
star | A giant ball of hot gas that makes light. |
moon | A ball of rock that goes round a planet. |
ion | An atom with a charge. | An atom or group of atoms with an electric charge, formed by losing or gaining electrons
group | A column in the Periodic Table. |
period | A row in the Periodic Table. |
conductivity | How well it lets electricity through. | A measure of how well a substance allows electricity to pass through it
compress | |
stomata | |
chlorophyll | |
light intensity | |
photosynthesis | How green plants use light to make their own food. | The chemical process in which green plants use light energy to make glucose and oxygen from carbon dioxide and water
chlorophyll | The green colour in leaves that catches light. | The green pigment in chloroplasts that absorbs the light energy needed for photosynthesis
stomata | Tiny holes in a leaf that let gases in and out. | Tiny openings in the surface of a leaf through which carbon dioxide enters and oxygen and water vapour leave
light intensity | How bright the light is. | The amount of light energy falling on a surface each second; one of the factors that affects the rate of photosynthesis
eclipse | One object in space blocks the light reaching another. | An event in which one celestial body blocks the light from the Sun reaching another
chloroplast | The green part of a plant cell where food is made. |
producer | A living thing that makes its own food, like a green plant. |
consumer | A living thing that gets energy by eating others. |
universe | All of space and everything in it. |
energy | What makes things move, heat up, light up or change. |
new moon | When you cannot see the Moon because its lit side faces away from us. | The phase of the Moon in which its lit half faces away from the Earth
neutral | Not an acid and not an alkali. |
series circuit | A circuit with only one path. |
orbit | The path one object takes around another in space. |
precision | How small the marks on the scale are. |
"""

WORDS = {}
for _line in TEXT.strip().split("\n"):
    _w, _simple, _full = (x.strip() for x in _line.split(" | ", 2)) if _line.count(" | ") >= 2 else (_line.split("|") + ["", ""])[:3]
    WORDS[_w.strip().lower()] = (_full.strip(), _simple.strip())


def _forms(w):
    return [w] + [x for x in (w.rstrip("s"), w + "s", w.rstrip("es")) if x and x != w]


def meaning(word, unit, chapters):
    """(scientific definition, simple English) for a key word in a unit."""
    from definitions import DEFS, SENSES
    w = word.lower().strip()
    if (unit, w) in SENSES:
        return SENSES[(unit, w)]
    full, simple = WORDS.get(w) or ("", "")
    if (None, w) in SENSES:
        return SENSES[(None, w)]
    for f in _forms(w):
        if full and simple:
            break
        for c in chapters.values():
            k = next((k for k in c["kw"] if k[0].lower().strip() == f), None)
            if k:
                full, simple = full or k[1], simple or (k[2] if len(k) > 2 else "")
                break
    full = full or {k.lower(): v for k, v in DEFS.items()}.get(w, "")
    if not (full and simple):
        raise SystemExit("Key word without both meanings: %s (Unit %s)" % (word, unit))
    return full, simple


def entries(words, unit, chapters):
    return [(w,) + tuple(meaning(w, unit, chapters)) for w in words]


def split(text):
    return [w.strip() for w in text.split(",") if w.strip()]


def unit_words(u):
    seen, out = set(), []
    for l in u["lessons"]:
        for w in split(l["card"].get("Key words", "")):
            if w.lower() not in seen:
                seen.add(w.lower())
                out.append(w)
    return out


HEAD = ("Key word", "Scientific definition", "Simple English")


def table(rows, cls="kwt", attrs=""):
    """The three-part key word table used on every page and printed sheet."""
    from html import escape as e
    return '<table class="%s"%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        cls, attrs, "".join("<th>%s</th>" % h for h in HEAD), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % e(x) for x in r) for r in rows))
