"""Chapter 4 worked examples (Lenses)."""
from wedraw import *
from optics import lens_diagram

def art():
    lens_diagram("we04_real.png", 6, 2)          # u = 3f (30 cm, 10 cm scaled)
    lens_diagram("we04_virtual.png", 1.0, 2)     # u = f/2
    lens_diagram("we04_div.png", 4, -2)
    lens_diagram("we04_f2f.png", 3.0, 2)         # 15 cm with f 10 cm
    lens_diagram("we04_findf.png", 3.0, 2.0)     # u 30, v 60 -> f 20 (scaled /10, f 2)
    lens_diagram("we04_mag.png", 1.2, 2)         # u 6 cm, f 10 cm

WE = [
    dict(L=2, after="Summary: converging lens", t="Describe the image", img="we04_f2f.png",
         q="An object is placed 15 cm from a converging lens of focal length 10 cm. Without calculating, describe the image.",
         steps=["2F is at 20 cm, so the object is between F (10 cm) and 2F (20 cm)", "From the ray diagram, the rays meet on the other side of the lens beyond 2F",
                "Real rays meet, so the image is real; it is upside down and larger"], ans="Real, inverted, magnified, beyond 2F",
         yt=("An object is 25 cm from a converging lens of focal length 10 cm. Describe the image.", "Beyond 2F (20 cm): real, inverted, diminished, between F and 2F")),
    dict(L=3, rep="Real image", t="Finding the image distance", img="we04_real.png",
         q="A converging lens has a focal length of 10 cm. An object is 30 cm from the lens. Find the image distance and say whether the image is real or virtual.",
         steps=["Lens formula: 1/f = 1/u + 1/v, so 1/v = 1/f − 1/u", "1/v = 1/10 − 1/30 = 3/30 − 1/30 = 2/30", "v = 30 ÷ 2 = 15 cm", "v is positive, so the image is real"],
         ans="v = 15 cm, real",
         yt=("f = 15 cm and u = 60 cm. Find v.", "1/v = 1/15 − 1/60 = 3/60; v = 20 cm, real")),
    dict(L=3, rep="Virtual image", t="A virtual image", img="we04_virtual.png",
         q="The same lens (f = 10 cm) has an object 5 cm away. Find the image distance.",
         steps=["1/v = 1/f − 1/u = 1/10 − 1/5", "= 1/10 − 2/10 = −1/10", "v = −10 cm", "Negative v: the image is virtual, on the same side as the object"],
         ans="v = −10 cm, virtual",
         yt=("f = 20 cm and u = 10 cm. Find v and describe the image.", "1/v = 1/20 − 1/10 = −1/20; v = −20 cm: virtual, upright, magnified")),
    dict(L=4, rep="Diverging lens", t="Diverging lens", img="we04_div.png",
         q="A diverging lens has a focal length of −10 cm. An object is 20 cm away. Find the image distance.",
         steps=["For a diverging lens f is negative: f = −10 cm", "1/v = 1/f − 1/u = −1/10 − 1/20 = −3/20", "v = −20 ÷ 3 = −6.7 cm", "Negative v: the image is virtual"],
         ans="v = −6.7 cm, virtual",
         yt=("A diverging lens has f = −15 cm and u = 30 cm. Find v.", "1/v = −1/15 − 1/30 = −3/30; v = −10 cm, virtual")),
    dict(L=4, after="Diverging lens", t="Finding the focal length", img="we04_findf.png",
         q="In Experiment 15 an object 30 cm from a converging lens gives a sharp image on a screen 60 cm from the lens. Find the focal length.",
         steps=["The image is on a screen, so it is real: v = +60 cm", "1/f = 1/u + 1/v = 1/30 + 1/60", "= 2/60 + 1/60 = 3/60", "f = 60 ÷ 3"], ans="f = 20 cm",
         yt=("u = 24 cm and v = 40 cm (real). Find f.", "1/f = 1/24 + 1/40 = 5/120 + 3/120 = 8/120; f = 15 cm")),
    dict(L=4, after="Other uses of lenses", t="A magnifying glass", img="we04_mag.png",
         q="A magnifying glass has a focal length of 10 cm. A stamp is held 6 cm from it. Where is the image?",
         steps=["The stamp is inside F, so expect a virtual image", "1/v = 1/10 − 1/6 = 3/30 − 5/30 = −2/30", "v = −15 cm"], ans="15 cm from the lens on the same side as the stamp: virtual, upright, magnified",
         yt=("A magnifying glass of focal length 12 cm forms a virtual image 36 cm from the lens (v = −36 cm). How far away is the object?", "1/u = 1/f − 1/v = 1/12 + 1/36 = 4/36; u = 9 cm")),
]
