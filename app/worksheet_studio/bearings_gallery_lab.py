"""Bearings gallery: visual teaching studies for Worksheet Studio.

Role: present · Part of: worksheet_studio/bearings · Entry

Standalone design review. Uses the existing Studio geometry renderer.
No catalogue, saved worksheets or application settings are changed.
"""

import math
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from studio.geometry_scene import Scene, point
from studio import geometry_svg as drawing


# ---- Drawing ----------------------------------------------------------

def destination(origin, bearing, distance):
    angle = math.radians(bearing)
    return (
        origin[0] + distance * math.sin(angle),
        origin[1] - distance * math.cos(angle),
    )


def arrow(scene, name, tip, bearing, role="boundary", size=7):
    for i, offset in enumerate((-25, 25)):
        tail = destination(tip, bearing + 180 + offset, size)
        scene.line(name + str(i), tail, tip, role)


def location(scene, name, centre, dx=0, dy=22):
    scene.dot("point_" + name, centre)
    scene.label(
        "name_" + name,
        (centre[0] + dx, centre[1] + dy),
        name,
        size=19,
    )


def north(scene, name, origin, height=66, quiet=False):
    tip = destination(origin, 0, height)
    role = "guide" if quiet else "construction"
    scene.line(name + "_stem", origin, tip, role)
    arrow(scene, name + "_head", tip, 0, "construction", 7)
    scene.label(
        name + "_N", (tip[0], tip[1] - 13),
        "N", size=15,
    )


def route(scene, name, a, b, directed=True):
    scene.line(name, a, b)
    if directed:
        dx, dy = b[0] - a[0], b[1] - a[1]
        bearing = math.degrees(math.atan2(dx, -dy))
        tip = (a[0] + dx * 0.64, a[1] + dy * 0.64)
        arrow(scene, name + "_arrow", tip, bearing, size=9)


def turn(scene, name, origin, angle, radius=29,
         label=None, label_radius=None, directed=True):
    if angle == 0:
        return
    scene.arc(name, origin, radius, -90, angle, "angle")
    if directed:
        tip = destination(origin, angle, radius)
        arrow(scene, name + "_arrow", tip, angle + 90, "angle", 6)
    if label:
        pos = destination(origin, angle / 2, label_radius or radius + 21)
        scene.label(
            name + "_label", pos, label,
            role="angle_label", size=17,
        )


def grid(scene, left, top, columns, rows, step):
    for i in range(columns + 1):
        x = left + step * i
        scene.line(
            "gx" + str(i), (x, top),
            (x, top + rows * step), "grid",
        )
    for i in range(rows + 1):
        y = top + step * i
        scene.line(
            "gy" + str(i), (left, y),
            (left + columns * step, y), "grid",
        )


def svg(scene):
    body = "".join(drawing.draw(node) for node in scene.nodes)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'viewBox="0 0 360 230" role="img">'
        + body + "</svg>"
    )


# ---- A: two descriptions of one journey -------------------------------

def displacement(mode):
    scene = Scene("bearing_displacement")
    a, b = (120, 179), (216, 51)
    corner = (216, 179)
    grid(scene, 56, 19, 8, 6, 32)

    if mode == 1:
        scene.line("east", a, corner, "boundary")
        scene.line("vertical", corner, b, "boundary")
        arrow(scene, "east_tip", corner, 90)
        arrow(scene, "up_tip", b, 0)
        scene.label("east_text", (168, 196), "3 km", size=16)
        scene.label("up_text", (244, 115), "4 km", size=16)
    elif mode == 2:
        scene.line("east", a, corner, "guide")
        scene.line("vertical", corner, b, "guide")
        route(scene, "journey", a, b)
        scene.label("distance", (145, 101), "5 km", size=17)
    else:
        route(scene, "journey", a, b)
        north(scene, "north", a, 106)
        turn(
            scene, "bearing", a, math.degrees(math.atan2(3, 4)),
            37, "037°", 73,
        )
        scene.label("distance", (202, 132), "5 km", size=17)

    location(scene, "A", a, -15, 13)
    location(scene, "B", b, 17, -5)
    return scene


# ---- B: basic bearing treatments --------------------------------------

def basic(mode):
    scene = Scene("bearing_basic")
    a = (95, 175)
    b = destination(a, 58, 208)

    route(scene, "journey", a, b, directed=mode != 1)
    north(scene, "north", a, 118, quiet=mode == 3)

    if mode == 1:
        turn(scene, "bearing", a, 58, 32, "058°", 68, False)
    elif mode == 2:
        turn(scene, "bearing", a, 58, 35, "058°", 72)
    else:
        turn(scene, "bearing", a, 58, 37)

    location(scene, "A", a, -15, 14)
    location(scene, "B", b, 17, -7)
    return scene


# ---- C: reflex bearings ------------------------------------------------

def reflex(mode):
    scene = Scene("bearing_reflex")
    a = (210, 141)
    b = destination(a, 315, 139)

    route(scene, "journey", a, b)
    north(scene, "north", a, 103)

    if mode == 1:
        turn(scene, "bearing", a, 315, 37)
        scene.label(
            "bearing_label", (260, 171), "315°",
            role="angle_label", size=18,
        )
    elif mode == 2:
        scene.arc("small", a, 35, -135, 45, "angle")
        scene.label(
            "small_label", destination(a, 337.5, 72),
            "45°", role="angle_label", size=17,
        )
    else:
        turn(scene, "bearing", a, 315, 42)
        scene.arc("small", a, 24, -135, 45, "guide")
        scene.label(
            "bearing_label", (268, 175), "315°",
            role="angle_label", size=18,
        )
        scene.label("small_label", (184, 76), "45°", size=15)

    location(scene, "A", a, -15, 15)
    location(scene, "B", b, -17, -7)
    return scene


# ---- D: changing the starting point -----------------------------------

def reverse(mode):
    scene = Scene("bearing_reverse")
    a = (85, 168)
    b = destination(a, 65, 204)

    if mode == 1:
        route(scene, "journey", a, b)
        north(scene, "at_a", a, 105)
        turn(scene, "bearing_a", a, 65, 30, "065°", 65)

    elif mode == 2:
        route(scene, "journey", b, a)
        north(scene, "at_b", b, 57)
        turn(scene, "bearing_b", b, 245, 33)
        scene.label(
            "reverse_label", (318, 109), "245°",
            role="angle_label", size=17,
        )

    else:
        route(scene, "journey", a, b, False)
        north(scene, "at_a", a, 105)
        north(scene, "at_b", b, 57)
        turn(scene, "bearing_a", a, 65, 30, "065°", 65, False)
        tip = (b[0], b[1] + 86)
        scene.line("south", b, tip, "guide")
        scene.arc("equal", b, 29, 90, 65, "angle")
        scene.label(
            "equal_label", destination(b, 212.5, 60),
            "65°", role="angle_label", size=16,
        )

    location(scene, "A", a, -15, 13)
    location(scene, "B", b, 15, -10)
    return scene


# ---- E: linked journeys ------------------------------------------------

def journey(mode):
    scene = Scene("bearing_journey")
    a = (49, 142)
    b = destination(a, 60, 132)
    c = destination(b, 140, 187)

    route(scene, "ab", a, b, mode != 3)
    route(scene, "bc", b, c, mode != 3)

    if mode == 1:
        north(scene, "na", a, 85)
        north(scene, "nb", b, 50)
        turn(scene, "first", a, 60, 25, "060°", 55)
        turn(scene, "second", b, 140, 27)
        scene.label(
            "second_label", (224, 61), "140°",
            role="angle_label", size=17,
        )

    elif mode == 2:
        north(scene, "nb", b, 50)
        turn(scene, "second", b, 140, 25)
        scene.label(
            "second_label", (223, 60), "140°",
            role="angle_label", size=17,
        )
        scene.arc("interior", b, 34, 50, 100, "angle")
        scene.label(
            "inside", destination(b, 190, 56),
            "100°", role="angle_label", size=17,
        )

    else:
        scene.line("direct", a, c, "guide")
        scene.arc("interior", b, 30, 50, 100, "angle")
        scene.label(
            "inside", destination(b, 190, 53),
            "100°", role="angle_label", size=17,
        )
        scene.label("ab_length", (91, 90), "12 km", size=16)
        scene.label("bc_length", (247, 133), "17 km", size=16)
        scene.label("unknown", (164, 197), "x", size=19)

    location(scene, "A", a, -15, 10)
    location(scene, "B", b, -16, -11)
    location(scene, "C", c, 17, -4)
    return scene


# ---- F: independent construction --------------------------------------

def independent(mode):
    scene = Scene("bearing_independent")
    a, b = (78, 177), (274, 177)
    height = 196 / (
        math.tan(math.radians(40)) + math.tan(math.radians(30))
    )
    c = (78 + height * math.tan(math.radians(40)), 177 - height)

    scene.line("baseline", a, b)
    scene.label("distance", (176, 199), "15 km", size=17)
    location(scene, "A", a, -16, 12)
    location(scene, "B", b, 16, 12)

    if mode >= 2:
        north(scene, "na", a, 124, True)
        north(scene, "nb", b, 124, True)

    if mode == 3:
        route(scene, "ac", a, c, False)
        route(scene, "bc", b, c, False)
        location(scene, "C", c, 0, -17)
        turn(scene, "first", a, 40, 32, "040°", 72)
        scene.arc("second", b, 31, -120, 30, "angle")
        scene.label(
            "angle_b", destination(b, 345, 67),
            "30°", role="angle_label", size=16,
        )

    return scene


# ---- Gallery ----------------------------------------------------------

GROUPS = [
    ("A", "One journey, two descriptions",
     "The points stay still. Only the way we describe the journey changes.",
     displacement, [
         ("Across and up", "Travel 3 km east and 4 km north."),
         ("Direct distance", "The same destination is 5 km away."),
         ("Distance and direction", "Travel 5 km on a bearing of approximately 037°."),
     ]),
    ("B", "How much ink?",
     "Compare the same bearing with different levels of direction and support.",
     basic, [
         ("Quiet", "A simple line and an angle arc."),
         ("Directed", "Show both the journey and the clockwise turn."),
         ("Your turn", "Leave the angle for the student to find."),
     ]),
    ("C", "Going the long way round",
     "How should we communicate a reflex bearing?",
     reflex, [
         ("Full turn", "Show the complete clockwise bearing."),
         ("Small angle", "Work out the bearing from the remaining 45°."),
         ("Both together", "Compare the small angle with the clockwise journey."),
     ]),
    ("D", "Where am I standing?",
     "Begin with the physical turn, then explain it using parallel north lines.",
     reverse, [
         ("From A", "Look from A towards B."),
         ("From B", "Turn around. North now belongs at B."),
         ("Why 180°?", "Use the parallel north lines and the equal angle at B."),
     ]),
    ("E", "One journey, three steps",
     "Remove information as soon as it has served its purpose.",
     journey, [
         ("The route", "Read the two bearings."),
         ("Inside the triangle", "Recover the 100° angle at B."),
         ("Ready to solve", "Use the V to find the direct distance."),
     ]),
    ("F", "How much help?",
     "B is east of A. C is on bearings 040° from A and 330° from B.",
     independent, [
         ("Independent", "Construct the diagram yourself."),
         ("North supplied", "Start with the two parallel north lines."),
         ("Worked construction", "See where the two directions meet."),
     ]),
]


CSS = """
* {box-sizing:border-box}
body {
    margin:0;
    background:#f5f2e9;
    color:#193b34;
    font-family:-apple-system,sans-serif;
    -webkit-text-size-adjust:100%;
}
main {max-width:760px;margin:auto;padding:20px 14px 60px}
header {padding:12px 5px 22px}
.eyebrow {
    color:#ab4e32;
    font-size:10px;
    font-weight:700;
    letter-spacing:2px;
}
h1,h2,h3 {font-family:Georgia,serif;font-weight:normal}
h1 {font-size:34px;margin:9px 0}
h2 {font-size:24px;margin:8px 0}
h3 {font-size:20px;margin:0}
p {font-size:14px;line-height:1.5;color:#586f64;margin:7px 0}
section {margin:10px 0 36px}
.intro {padding:0 5px 8px}
article {
    background:#fffdf7;
    border:1px solid #e1dfd3;
    border-radius:14px;
    margin:10px 0;
    overflow:hidden;
}
.heading {
    display:flex;
    align-items:center;
    gap:12px;
    padding:15px 16px 0;
}
.code {
    font-size:12px;
    font-weight:700;
    color:#ab4e32;
    background:#f6e9df;
    border-radius:7px;
    padding:5px 8px;
}
svg {
    display:block;
    width:100%;
    max-width:450px;
    margin:0 auto;
}
article p {
    border-top:1px solid #ede9df;
    padding:12px 16px;
    margin:0;
    font-size:13px;
}
footer {padding:10px;color:#75877d;font-size:12px}
"""


def page_html():
    parts = [
        '<!doctype html><html><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<style>" + CSS + "</style></head><body><main>",
        '<header><div class="eyebrow">QUESTIONBANK / VISUAL STUDIES</div>',
        "<h1>Bearings</h1>",
        "<p>Where am I? Where am I going?</p>",
        "<p>Six studies in direction, distance and the information "
        "a student needs at each step.</p></header>",
    ]
    for code, title, note, builder, options in GROUPS:
        parts.extend([
            '<section><div class="intro">',
            '<div class="eyebrow">STUDY ' + code + "</div>",
            "<h2>" + title + "</h2><p>" + note + "</p></div>",
        ])
        for i, (name, caption) in enumerate(options, 1):
            figure = svg(builder(i))
            parts.extend([
                '<article><div class="heading">',
                '<span class="code">%s%d</span>' % (code, i),
                "<h3>" + name + "</h3></div>",
                figure,
                "<p>" + caption + "</p></article>",
            ])
        parts.append("</section>")
    parts.append(
        "<footer>Worksheet Studio · Bearings design review"
        "</footer></main></body></html>"
    )
    return "".join(parts)


def check():
    import xml.etree.ElementTree as ET

    count = 0
    for code, title, note, builder, options in GROUPS:
        for i in range(1, len(options) + 1):
            scene = builder(i)
            data = svg(scene)
            ET.fromstring(data)
            assert len(scene.ids) == len(scene.nodes)
            count += 1
    assert count == 18
    assert page_html().count("<article>") == count
    print("PASS: 18 bearings scenes built and SVG parsed")
    print("Gallery HTML:", len(page_html()), "characters")


def main():
    import editorkit as ek

    window = ek.Window("Bearings", key="studio.bearings.gallery")
    window.add_page("Gallery", page_html())
    window.show()


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        main()
