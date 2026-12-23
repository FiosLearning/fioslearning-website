"""Chapter 28 worked examples (The Electron)."""
from wedraw import *
GREY, ORANGE = "#8A96A3", "#C8742A"

def art():
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); ax.add_patch(Rectangle((0.8, 1.4), 0.5, 2.2, fc=INK)); ax.add_patch(Rectangle((8.7, 1.4), 0.5, 2.2, fc=INK)); lbl(ax, 1.05, 0.8, "cathode", 13); lbl(ax, 8.95, 0.8, "anode", 13)
    for y in (2.0, 2.5, 3.0): arrow(ax, 1.6, y, 8.4, y, col=BLUE, lw=1.6)
    lbl(ax, 5, 4.2, "2000 V", 16, NAVY, bold=True); save(f, "we28_gun.png")
    for name, txt, col in (("we28_photon.png", "f = 6.0 × 10¹⁴ Hz", GREEN), ("we28_lambda.png", "λ = 500 nm", "#2E9E4F")):
        f, ax = blank(6.4, 3.4, (0, 10), (0, 4.6)); x = np.linspace(0.6, 6.4, 300); ax.plot(x, 2.3 + 0.6 * np.sin(x * 4), color=col, lw=2.6); arrow(ax, 6.4, 2.3, 7.4, 2.3, col=col, lw=2.6)
        ax.add_patch(Rectangle((7.8, 1.0), 1.6, 2.6, fc="#C0C6CC", ec=INK)); lbl(ax, 3.5, 3.9, txt, 15, NAVY, bold=True); lbl(ax, 8.6, 0.6, "metal", 13); save(f, name)
    f, ax = blank(6.4, 3.6, (0, 10), (0, 5)); x = np.linspace(0.6, 5.2, 300); ax.plot(x, 2.0 + 0.5 * np.sin(x * 6), color="#6A3FB5", lw=2.6); ax.add_patch(Rectangle((5.6, 0.8), 1.6, 2.6, fc="#C0C6CC", ec=INK))
    arrow(ax, 7.3, 2.6, 9.2, 3.8, col=BLUE, lw=2.6); ax.plot(9.3, 3.9, "o", color=BLUE, ms=10); lbl(ax, 8.4, 4.5, "v max = ?", 14, BLUE); lbl(ax, 3, 3.5, "f = 8.0 × 10¹⁴ Hz", 14, NAVY); lbl(ax, 6.4, 0.4, "φ = 3.0 × 10⁻¹⁹ J", 13)
    save(f, "we28_einstein.png")
    f, ax = blank(6.4, 3.8, (0, 10), (0, 5.6)); ax.add_patch(FancyBboxPatch((0.8, 1.6), 8.4, 2.4, boxstyle="round,pad=0,rounding_size=1.0", fc="#EEF3FA", ec=INK, lw=2))
    ax.add_patch(Rectangle((1.4, 2.4), 0.4, 0.8, fc=INK)); ax.add_patch(Polygon([[7.6, 2.0], [8.4, 2.0], [8.4, 3.6], [7.2, 3.6]], fc="#B87333", ec=INK)); arrow(ax, 2.0, 2.8, 7.2, 2.8, col=BLUE, lw=2.4)
    arrow(ax, 7.6, 2.0, 6.6, 0.4, col="#6A3FB5", lw=2.6); lbl(ax, 4.5, 4.6, "50 kV", 16, NAVY, bold=True); lbl(ax, 5.0, 0.7, "X-rays", 14, "#6A3FB5"); save(f, "we28_xray.png")

WE = [
    dict(L=2, rep="HL: speed of an electron", t="Speed of an electron", img="we28_gun.png", hl=True,
         q="Electrons are accelerated through 2000 V. Find their kinetic energy and speed. (m = 9.1 × 10⁻³¹ kg)",
         steps=["KE = eV = 1.6 × 10⁻¹⁹ × 2000 = 3.2 × 10⁻¹⁶ J", "½mv² = 3.2 × 10⁻¹⁶", "v = √(2 × 3.2 × 10⁻¹⁶ ÷ 9.1 × 10⁻³¹)"], ans="3.2 × 10⁻¹⁶ J; 2.65 × 10⁷ m s⁻¹",
         yt=("Express the kinetic energy in electronvolts.", "2000 eV (2 keV)")),
    dict(L=3, rep="Energy of a photon", t="Energy of a photon", img="we28_photon.png",
         q="Find the energy of a photon of frequency 6.0 × 10¹⁴ Hz in joules and in electronvolts. (h = 6.63 × 10⁻³⁴ J s)",
         steps=["E = hf = 6.63 × 10⁻³⁴ × 6.0 × 10¹⁴", "= 3.98 × 10⁻¹⁹ J", "In eV: ÷ 1.6 × 10⁻¹⁹"], ans="3.98 × 10⁻¹⁹ J (2.5 eV)",
         yt=("Find the energy of a photon of frequency 1.0 × 10¹⁵ Hz.", "6.63 × 10⁻¹⁹ J")),
    dict(L=3, after="Energy of a photon", t="Photon energy from wavelength", img="we28_lambda.png",
         q="Green light has a wavelength of 500 nm. Find the energy of one photon. (c = 3.0 × 10⁸ m s⁻¹)",
         steps=["f = c ÷ λ = 3.0 × 10⁸ ÷ 500 × 10⁻⁹ = 6.0 × 10¹⁴ Hz", "E = hf = 6.63 × 10⁻³⁴ × 6.0 × 10¹⁴"], ans="3.98 × 10⁻¹⁹ J",
         yt=("Which photon has more energy: red or blue?", "Blue (higher frequency)")),
    dict(L=3, after="Threshold frequency and work function", t="Threshold frequency", img="we28_lambda.png",
         q="The work function of a metal is 3.6 × 10⁻¹⁹ J. Find its threshold frequency. Will light of 500 nm (3.98 × 10⁻¹⁹ J per photon) release electrons?",
         steps=["At the threshold, hf₀ = φ", "f₀ = 3.6 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴ = 5.4 × 10¹⁴ Hz", "The photon energy 3.98 × 10⁻¹⁹ J is bigger than φ"], ans="5.4 × 10¹⁴ Hz; yes, electrons are emitted",
         yt=("Very bright red light does not release electrons from this metal. Why?", "Each red photon has less energy than the work function; brightness only adds more photons")),
    dict(L=4, rep="HL: maximum speed", t="Einstein's equation", img="we28_einstein.png", hl=True, m=6,
         q="φ = 3.0 × 10⁻¹⁹ J and f = 8.0 × 10¹⁴ Hz. Find the maximum speed of the emitted electrons and the threshold frequency.",
         steps=["hf = 6.63 × 10⁻³⁴ × 8.0 × 10¹⁴ = 5.30 × 10⁻¹⁹ J", "½mv² = hf − φ = 5.30 × 10⁻¹⁹ − 3.0 × 10⁻¹⁹ = 2.3 × 10⁻¹⁹ J", "v = √(2 × 2.3 × 10⁻¹⁹ ÷ 9.1 × 10⁻³¹) = 7.1 × 10⁵ m s⁻¹", "f₀ = φ ÷ h = 3.0 × 10⁻¹⁹ ÷ 6.63 × 10⁻³⁴"],
         ans="7.1 × 10⁵ m s⁻¹; 4.5 × 10¹⁴ Hz", yt=("What happens to the maximum speed if the light is made brighter?", "Nothing: more electrons, but the same maximum speed")),
    dict(L=4, after="X-rays", t="Shortest X-ray wavelength", img="we28_xray.png", hl=True,
         q="An X-ray tube works at 50 kV. Find the energy of each electron hitting the target, and the highest frequency of X-ray produced.",
         steps=["E = eV = 1.6 × 10⁻¹⁹ × 50 000 = 8.0 × 10⁻¹⁵ J", "Highest frequency: all of this energy goes into one photon", "f = E ÷ h = 8.0 × 10⁻¹⁵ ÷ 6.63 × 10⁻³⁴"], ans="8.0 × 10⁻¹⁵ J; 1.2 × 10¹⁹ Hz",
         yt=("What percentage of the electrons' energy becomes heat, roughly?", "About 99 %; under 1 % becomes X-rays, so the target must be cooled")),
]
