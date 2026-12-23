"""Chapter 2 worked examples (Reflection of Light)."""
from wedraw import *
from optics import ray, angle_arc, mirror
import math

def art():
    f, ax = blank(7, 3.4, (0, 10), (0, 5))
    ax.add_patch(Circle((1.2, 2.5), 0.9, fc=GOLD, ec="#C07A00", lw=2)); lbl(ax, 1.2, 1.1, "Sun", 16)
    ax.add_patch(Circle((8.8, 2.5), 0.45, fc="#3F7FBF", ec=NAVY, lw=2)); lbl(ax, 8.8, 1.5, "Earth", 16)
    dim(ax, 2.2, 3.7, 8.4, 3.7, "1.5 × 10¹¹ m", off=(0, 0.45)); ray(ax, 2.2, 2.5, 8.3, 2.5, col=GOLD)
    save(f, "we02_sun.png")
    f, ax = blank(7, 3.4, (0, 10), (0, 5))
    ax.add_patch(Circle((1.2, 2.5), 0.6, fc="#3F7FBF", ec=NAVY, lw=2)); lbl(ax, 1.2, 1.4, "Earth", 16)
    ax.add_patch(Circle((8.8, 2.5), 0.3, fc="#BBBBBB", ec=INK, lw=2)); lbl(ax, 8.8, 1.6, "Moon", 16)
    ray(ax, 1.9, 2.8, 8.4, 2.8, col=RED); ray(ax, 8.4, 2.2, 1.9, 2.2, col=RED); lbl(ax, 5, 3.6, "laser pulse there and back: 2.56 s", 15, RED)
    save(f, "we02_moon.png")
    f, ax = blank(6, 4.6, (-4, 4), (-0.8, 5.2))
    mirror(ax, -3.5, 3.5, 0); ax.plot([0, 0], [0, 4.6], color=MUTE, ls="--", lw=1.6); lbl(ax, 0.1, 4.9, "normal", 14, MUTE)
    a = math.radians(60); ray(ax, -4 * math.sin(a), 4 * math.cos(a), 0, 0); ray(ax, 0, 0, 4 * math.sin(a), 4 * math.cos(a))
    angle_arc(ax, 0, 0, 90, 150, 1.2, "i", size=18); angle_arc(ax, 0, 0, 30, 90, 1.2, "r", size=18); angle_arc(ax, 0, 0, 150, 180, 2.0, "30°", col=BLUE, size=15, lr=1.25)
    save(f, "we02_law.png")
    f, ax = blank(6, 4.6, (-4, 4), (-0.8, 5.2))
    mirror(ax, -3.5, 3.5, 0); ax.plot([0, 0], [0, 4.6], color=MUTE, ls="--", lw=1.6)
    a = math.radians(35); ray(ax, -4 * math.sin(a), 4 * math.cos(a), 0, 0); ray(ax, 0, 0, 4 * math.sin(a), 4 * math.cos(a))
    angle_arc(ax, 0, 0, 55, 125, 1.3, "?", col=GREEN, size=20)
    lbl(ax, -2.6, 3.9, "i = 35°", 16, RED, bold=True)
    save(f, "we02_angle.png")
    f, ax = blank(7, 3.8, (0, 10), (0, 5.4))
    ax.plot([5, 5], [0.5, 5.0], color=NAVY, lw=5); lbl(ax, 5, 5.2, "mirror", 14, NAVY)
    for x, c, t in ((2.0, BLUE, "you"), (8.0, "#9DB7D8", "image")):
        ax.add_patch(Circle((x, 3.6), 0.4, fc=c, ec=NAVY)); ax.plot([x, x], [1.0, 3.2], color=NAVY if c == BLUE else "#9DB7D8", lw=5, ls="-" if c == BLUE else "--"); lbl(ax, x, 0.55, t, 15)
    dim(ax, 2.0, 2.2, 5.0, 2.2, "1.5 m", off=(0, 0.35)); dim(ax, 5.0, 2.2, 8.0, 2.2, "1.5 m", off=(0, 0.35))
    save(f, "we02_image.png")
    f, ax = blank(6, 5, (0, 8), (0, 7))
    ax.plot([5.6, 5.6], [3.2, 6.25], color=NAVY, lw=6); ax.plot([1.5, 1.5], [0.5, 6.5], color=BLUE, lw=6); ax.add_patch(Circle((1.5, 6.15), 0.3, fc="#3F7FBF", ec=NAVY))
    ray(ax, 1.5, 6.05, 5.6, 6.27, col=GOLD, mid=False); ray(ax, 5.6, 3.27, 1.5, 6.05, col=GOLD, mid=False); ray(ax, 1.5, 0.5, 5.6, 3.27, col=GOLD, mid=False)
    dim(ax, 0.6, 0.5, 0.6, 6.05, "1.70 m to eyes", off=(-0.15, 0)); ax.texts[-1].set_rotation(90)
    dim(ax, 6.6, 3.27, 6.6, 6.25, "?", off=(0.35, 0)); lbl(ax, 5.6, 2.7, "mirror", 14, NAVY)
    save(f, "we02_tall.png")

WE = [
    dict(L=1, rep="Light from the Sun", t="Light from the Sun", img="we02_sun.png",
         q="Sunlight travels 1.5 × 10¹¹ m to reach the Earth. How long does it take? (c = 3.0 × 10⁸ m s⁻¹)",
         steps=["speed = distance ÷ time, so time = distance ÷ speed", "t = 1.5 × 10¹¹ ÷ 3.0 × 10⁸", "t = 500 s", "500 ÷ 60 = 8.3 minutes"],
         ans="500 s (about 8 minutes 20 seconds)",
         yt=("Light from the Moon takes 1.28 s to reach the Earth. How far away is the Moon?", "distance = speed × time = 3.0 × 10⁸ × 1.28 = 3.84 × 10⁸ m")),
    dict(L=2, after="The laws of reflection", t="Using the law of reflection", img="we02_law.png",
         q="A ray strikes a plane mirror making an angle of 30° with the mirror surface. Find the angle of incidence, the angle of reflection and the angle between the two rays.",
         steps=["Angles are measured from the normal, which is at 90° to the mirror", "Angle of incidence i = 90° − 30° = 60°", "Law of reflection: r = i = 60°",
                "Angle between the rays = i + r = 60° + 60° = 120°"], ans="i = 60°, r = 60°, 120° between the rays",
         yt=("A ray makes an angle of 50° with a mirror surface. Find the angle of reflection.", "i = 90° − 50° = 40°, so r = 40°")),
    dict(L=2, after="Using the law of reflection", t="Laser ranging to the Moon", img="we02_moon.png",
         q="A laser pulse is sent to a mirror left on the Moon and the reflection returns 2.56 s later. How far away is the Moon?",
         steps=["The light goes to the Moon and back, so one way takes 2.56 ÷ 2 = 1.28 s", "distance = speed × time", "= 3.0 × 10⁸ × 1.28"], ans="3.84 × 10⁸ m",
         yt=("A radar pulse reflects off an aircraft and returns after 2.0 × 10⁻⁴ s. How far away is the aircraft?", "one way 1.0 × 10⁻⁴ s; 3.0 × 10⁸ × 1.0 × 10⁻⁴ = 3.0 × 10⁴ m (30 km)")),
    dict(L=2, after="Laser ranging to the Moon", t="Incident and reflected rays", img="we02_angle.png",
         q="The angle of incidence on a plane mirror is 35°. What is the angle between the incident ray and the reflected ray? What angle does the reflected ray make with the mirror?",
         steps=["Law of reflection: r = i = 35°", "Angle between the rays = 35° + 35° = 70°", "Angle with the mirror = 90° − 35° = 55°"], ans="70°; 55°",
         yt=("The angle between the incident and reflected rays is 100°. Find the angle of incidence.", "i = r and i + r = 100°, so i = 50°")),
    dict(L=3, after="Properties of the image in a plane mirror", t="Where is the image?", img="we02_image.png",
         q="You stand 1.5 m in front of a plane mirror. How far is your image from you? You then walk 0.5 m towards the mirror. How far is your image from you now?",
         steps=["The image is as far behind the mirror as the object is in front", "Image is 1.5 m behind the mirror, so 1.5 + 1.5 = 3.0 m from you",
                "Now you are 1.0 m from the mirror, so the image is 1.0 m behind it", "Distance to image = 1.0 + 1.0 = 2.0 m"], ans="3.0 m; then 2.0 m",
         yt=("A candle is 40 cm in front of a plane mirror. It is moved 10 cm further away. How far is the candle from its image now?", "50 cm in front, image 50 cm behind: 100 cm (1.0 m)")),
    dict(L=3, after="Where is the image?", t="How long must a mirror be?", img="we02_tall.png", hl=True,
         q="A person's eyes are 1.70 m above the floor. What is the shortest plane mirror on a wall in which they can see their whole body, from feet to eyes?",
         steps=["Light from the feet reflects off the mirror to the eyes; by the law of reflection it reflects halfway up, at 1.70 ÷ 2 = 0.85 m",
                "So the mirror needs to reach down only to 0.85 m and up to the height of the eyes (plus a little for the top of the head)",
                "Length needed from feet to eyes = 1.70 ÷ 2"], ans="0.85 m: half the height, whatever the distance from the mirror",
         yt=("A child's eyes are 1.20 m above the floor. How long must a mirror be for them to see from feet to eyes?", "1.20 ÷ 2 = 0.60 m"),
         note="An extension: the distance from the mirror does not matter. Students can test this at home with a bathroom mirror."),
]
