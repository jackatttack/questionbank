"""Angles gallery: reconstructing geometry from familiar ideas.

Role: present · Part of: worksheet_studio/angles · Entry

Standalone teaching illustrations. No production registration.
"""

import math
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from studio.geometry_scene import Scene, point
from studio import geometry_svg as drawing
from bearings_gallery_lab import CSS, svg


GREEN = "#d7eade"
PEACH = "#f7dfcf"
PINE = "#174e42"
RUST = "#ab4e32"


# ---- Drawing primitives -----------------------------------------------

def label(scene, name, x, y, text, accent=False, size=17):
    role = "angle_label" if accent else "label"
    scene.label(name, (x, y), text, role=role, size=size)


def segment(scene, name, a, b, role="boundary"):
    scene.line(name, a, b, role)


def fill(scene, name, points, colour):
    commands = [["M", *points[0]]]
    commands.extend(["L", *p] for p in points[1:])
    commands.append(["Z"])
    scene.add(name, "area", "fill", commands=commands, colour=colour)


def sector(scene, name, centre, start, sweep, radius, colour):
    points = [centre]
    for i in range(33):
        points.append(point(centre, radius, start + sweep * i / 32))
    fill(scene, name, points, colour)


def angle(scene, name, centre, start, sweep, text=None,
          radius=24, accent=True, distance=None):
    role = "angle" if accent else "construction"
    scene.arc(name, centre, radius, start, sweep, role)
    if text:
        x, y = point(centre, distance or radius + 19, start + sweep / 2)
        label(scene, name + "_text", x, y, text, accent, 16)


def arrow(scene, name, tip, direction, role="construction", size=7):
    for i, offset in enumerate((-25, 25)):
        p = point(tip, size, direction + 180 + offset)
        segment(scene, name + str(i), p, tip, role)


def parallel_mark(scene, name, x, y):
    for offset in (0, 5):
        arrow(scene, name + str(offset), (x + offset, y),
              0, "boundary", 7)


def triangle(scene, name, a, b, c, role="boundary"):
    for i, (p, q) in enumerate(((a, b), (b, c), (c, a))):
        segment(scene, name + str(i), p, q, role)


# ---- A: one crossing --------------------------------------------------

SECTORS = [(-65, 65), (0, 115), (115, 65), (180, 115)]


def crossing(mode):
    scene = Scene("angles_crossing")
    centre = (180, 115)
    count = (1, 2, 4)[mode - 1]

    for i, (start, sweep) in enumerate(SECTORS[:count]):
        sector(scene, "fill" + str(i), centre, start, sweep, 37,
               GREEN if i % 2 == 0 else PEACH)

    segment(scene, "horizontal", (34, 115), (326, 115))
    segment(scene, "inclined", point(centre, 105, 115),
            point(centre, 105, -65))

    for i, (start, sweep) in enumerate(SECTORS[:count]):
        angle(scene, "arc" + str(i), centre, start, sweep,
              ("65°", "115°")[i % 2], 32,
              accent=bool(i % 2), distance=62)

    return scene


# ---- B, C and D: parallel lines ---------------------------------------

def parallel(mode):
    scene = Scene("angles_parallel")
    slope = math.tan(math.radians(65))
    upper = (180 + 48 / slope, 67)
    lower = (180 - 48 / slope, 163)
    centres = (upper, lower)

    if mode in (2, 3):
        for row, centre in enumerate(centres):
            for i, (start, sweep) in enumerate(SECTORS):
                if mode == 2 and row == 1:
                    continue
                sector(scene, "shade%d%d" % (row, i),
                       centre, start, sweep, 27,
                       GREEN if i % 2 == 0 else PEACH)

    if mode in (4, 5, 6):
        selected = {
            4: ((0, 0), (1, 0)),
            5: ((0, 2), (1, 0)),
            6: ((0, 1), (1, 0)),
        }[mode]
        for row, i in selected:
            start, sweep = SECTORS[i]
            sector(scene, "selected%d" % row,
                   centres[row], start, sweep, 29,
                   GREEN if i % 2 == 0 else PEACH)

    for i, (_, y) in enumerate(centres):
        segment(scene, "parallel%d" % i, (30, y), (330, y))
        parallel_mark(scene, "mark%d" % i, 61, y)

    segment(scene, "transversal",
            (180 - 103 / slope, 218),
            (180 + 103 / slope, 12),
            "highlight" if mode == 1 else "boundary")

    if mode in (2, 3):
        for row, centre in enumerate(centres):
            if mode == 2 and row == 1:
                continue
            for i, (start, sweep) in enumerate(SECTORS):
                angle(scene, "value%d%d" % (row, i),
                      centre, start, sweep,
                      ("65°", "115°")[i % 2],
                      radius=23, accent=bool(i % 2), distance=43)

    if mode in (4, 5, 6):
        for row, i in selected:
            start, sweep = SECTORS[i]
            angle(scene, "focus%d" % row, centres[row],
                  start, sweep, "65°" if i % 2 == 0 else "115°",
                  radius=24, accent=True, distance=45)

        segment(scene, "spine", upper, lower, "highlight")
        if mode == 4:
            segment(scene, "extension", upper,
                    point(upper, 43, -65), "highlight")
        upper_end = (86, 67) if mode == 5 else (310, 67)
        segment(scene, "upper_arm", upper, upper_end, "highlight")
        segment(scene, "lower_arm", lower, (310, 163), "highlight")

    return scene


# ---- E: reflected halves ----------------------------------------------

def symmetry(mode):
    scene = Scene("angles_symmetry")
    a = (180, 27)
    d = (180, 190)
    half = 163 / math.tan(math.radians(55))
    b = (180 - half, 190)
    c = (180 + half, 190)

    if mode < 3:
        fill(scene, "left_half", [a, b, d], GREEN)
    if mode == 2:
        fill(scene, "right_half", [a, d, c], PEACH)

    segment(scene, "left", a, b)
    segment(scene, "base", b, c if mode > 1 else d)

    if mode > 1:
        segment(scene, "right", a, c)

    if mode < 3:
        segment(scene, "mirror", a, d,
                "guide" if mode == 2 else "boundary")
        segment(scene, "right_a", (167, 190), (167, 177),
                "construction")
        segment(scene, "right_b", (167, 177), (180, 177),
                "construction")
        label(scene, "D", 180, 210, "D", size=16)

    angle(scene, "left_base", b, -55, 55, "55°", 25,
          accent=False, distance=51)

    if mode > 1:
        angle(scene, "right_base", c, 180, 55,
              "55°" if mode == 2 else "?", 25,
              accent=True, distance=51)

        for i, (end, direction) in enumerate(((b, 35), (c, -35))):
            mid = ((a[0] + end[0]) / 2, (a[1] + end[1]) / 2)
            segment(scene, "tick%d" % i,
                    point(mid, 7, direction),
                    point(mid, 7, direction + 180))

    if mode < 3:
        angle(scene, "left_top", a, 90, 35, None, 29, False)
        label(scene, "alpha", 162, 91, "35°", size=15)
        if mode == 2:
            angle(scene, "right_top", a, 55, 35, None, 29)
            label(scene, "beta", 198, 91, "35°", True, 15)
    else:
        angle(scene, "apex", a, 55, 70, "?", 31, True, 53)

    label(scene, "A", 180, 13, "A", size=16)
    label(scene, "B", b[0] - 13, 204, "B", size=16)
    if mode > 1:
        label(scene, "C", c[0] + 13, 204, "C", size=16)
    return scene


# ---- F: the triangle sum ----------------------------------------------

def triangle_sum(mode):
    scene = Scene("angles_triangle_sum")
    a, b, c = (180, 62), (61, 181), (180 + 119 / math.sqrt(3), 181)

    sector(scene, "left_fill", b, -45, 45, 29, GREEN)
    sector(scene, "right_fill", c, 180, 60, 29, PEACH)

    if mode >= 2:
        sector(scene, "copy_left", a, 135, 45, 32, GREEN)
        sector(scene, "copy_right", a, 0, 60, 32, PEACH)
        segment(scene, "parallel", (24, 62), (336, 62),
                "construction")
        parallel_mark(scene, "top_mark", 42, 62)
        parallel_mark(scene, "base_mark", (b[0] + c[0]) / 2, b[1])

    triangle(scene, "triangle", a, b, c)

    angle(scene, "left", b, -45, 45, "45°", 23, False, 51)
    angle(scene, "right", c, 180, 60, "60°", 23, True, 47)

    if mode >= 2:
        angle(scene, "copy1", a, 135, 45, "45°", 26, False, 53)
        angle(scene, "copy2", a, 0, 60, "60°", 26, True, 51)

    angle(scene, "apex", a, 60, 75,
          "75°" if mode == 3 else "?", 25, False, 55)

    if mode == 3:
        label(scene, "sum", 180, 26, "45° + 75° + 60° = 180°",
              size=17)
    return scene


# ---- G: slicing polygons ----------------------------------------------

def polygon_vertices(n, radius=88, centre=(180, 115)):
    return [point(centre, radius, -90 + i * 360 / n)
            for i in range(n)]


def sliced(n):
    scene = Scene("angles_polygon_fan")
    vertices = polygon_vertices(n)

    for i in range(1, n - 1):
        tri = (vertices[0], vertices[i], vertices[i + 1])
        fill(scene, "slice%d" % i, tri,
             GREEN if i % 2 else PEACH)
        x = sum(p[0] for p in tri) / 3
        y = sum(p[1] for p in tri) / 3
        label(scene, "number%d" % i, x, y, str(i), size=16)

    for i in range(n):
        segment(scene, "edge%d" % i, vertices[i],
                vertices[(i + 1) % n])

    for i in range(2, n - 1):
        segment(scene, "diagonal%d" % i,
                vertices[0], vertices[i], "construction")

    scene.dot("origin", vertices[0])
    return scene


# ---- H: exterior turns ------------------------------------------------

def exterior(mode):
    scene = Scene("angles_exterior")
    vertices = polygon_vertices(6, 75, (169, 115))

    for i, p in enumerate(vertices):
        q = vertices[(i + 1) % 6]
        segment(scene, "edge%d" % i, p, q)

    chosen = range(6) if mode == 3 else (1,)

    for i in chosen:
        p = vertices[i]
        previous = vertices[(i - 1) % 6]
        start = math.degrees(math.atan2(
            p[1] - previous[1], p[0] - previous[0]))

        length = 31 if mode == 3 else 69
        segment(scene, "extend%d" % i, p, point(p, length, start),
                "guide")

        radius = 17 if mode == 3 else 29
        angle(scene, "outer%d" % i, p, start, 60,
              None if mode == 3 else "60°", radius,
              True, 54)

        tip = point(p, radius, start + 60)
        arrow(scene, "turn%d" % i, tip, start + 150,
              "angle", 5)

        if mode == 2:
            angle(scene, "inner", p, start + 60, 120,
                  "120°", 23, False, 47)

    if mode == 3:
        label(scene, "total", 169, 115, "360°", True, 22)

    return scene


# ---- I: connected reasoning -------------------------------------------

def pentagon(mode):
    scene = Scene("angles_pentagon")
    v = polygon_vertices(5, 98, (180, 120))
    a, b, c, d, e = v

    if mode >= 2:
        fill(scene, "triangle_fill", (a, b, c), GREEN)

    for i in range(5):
        segment(scene, "side%d" % i, v[i], v[(i + 1) % 5])

    segment(scene, "diagonal", a, c,
            "highlight" if mode == 2 else "construction")

    for i, p in enumerate(v):
        x, y = point((180, 120), 113, -90 + 72 * i)
        label(scene, "vertex%d" % i, x, y, "ABCDE"[i], size=15)

    if mode >= 2:
        for i, (p, q) in enumerate(((a, b), (b, c))):
            mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            direction = math.degrees(
                math.atan2(q[1] - p[1], q[0] - p[0]))
            segment(scene, "tick%d" % i,
                    point(mid, 6, direction + 90),
                    point(mid, 6, direction - 90))

    if mode == 3:
        for i, (origin, start, sweep, value) in enumerate((
            (a, 36, 36, "36°"),
            (b, 108, 108, "108°"),
            (c, -108, 36, "36°"),
        )):
            if i == 2:
                start = -108
            angle(scene, "known%d" % i, origin, start, sweep,
                  value, 20, True, 44)

    return scene


# ---- Study catalogue --------------------------------------------------

STUDIES = [
    ("A", "One angle is enough", [
        ("The starting fact", "What can we find from 65°?", crossing, 1),
        ("One straight line", "The next angle must be 115°.", crossing, 2),
        ("Four from one", "Opposite angles match.", crossing, 3),
    ]),
    ("B", "Identical crossings", [
        ("The structure", "Two parallel lines and one transversal.", parallel, 1),
        ("The first crossing", "Can you complete the second crossing?", parallel, 2),
    ]),
    ("C", "Two angle families", [
        ("All eight", "Four acute angles. Four obtuse angles.", parallel, 3),
    ]),
    ("D", "Now give them names", [
        ("F · Corresponding", "Same position at each crossing.", parallel, 4),
        ("Z · Alternate", "Opposite sides of the transversal.", parallel, 5),
        ("C · Co-interior", "The interior pair totals 180°.", parallel, 6),
    ]),
    ("E", "Two copies of one triangle", [
        ("One half", "Find the remaining acute angle.", symmetry, 1),
        ("Reflect", "Everything on one side has a matching partner.", symmetry, 2),
        ("Remove the construction", "What can you reconstruct?", symmetry, 3),
    ]),
    ("F", "Why 180°?", [
        ("A familiar triangle", "Where could we put the two base angles?", triangle_sum, 1),
        ("Draw a parallel", "Alternate angles bring both corners to the top.", triangle_sum, 2),
        ("A straight line", "The three angles complete a half turn.", triangle_sum, 3),
    ]),
    ("G", "Slice from one corner", [
        ("Pentagon", "Three triangles. 540°.", sliced, 5),
        ("Hexagon", "Four triangles. 720°.", sliced, 6),
        ("Octagon", "Six triangles. 1080°.", sliced, 8),
    ]),
    ("H", "Walking around the outside", [
        ("One change of direction", "Continue the edge and measure the turn.", exterior, 1),
        ("Inside and outside", "The two angles make 180°.", exterior, 2),
        ("One complete turn", "Six identical turns of 60°.", exterior, 3),
    ]),
    ("I", "What can we find?", [
        ("Explore", "A regular pentagon and one diagonal.", pentagon, 1),
        ("Find the structure", "Which triangle has two equal sides?", pentagon, 2),
        ("Make progress", "What other angles can you now establish?", pentagon, 3),
    ]),
]


def page_html():
    parts = [
        '<!doctype html><html><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<style>" + CSS + "</style></head><body><main>",
        '<header><div class="eyebrow">QUESTIONBANK / VISUAL STUDIES</div>',
        "<h1>Angles</h1>",
        "<p>How far can we get with one idea?</p></header>",
    ]

    for code, title, entries in STUDIES:
        parts.append(
            '<section><div class="intro"><div class="eyebrow">'
            'STUDY %s</div><h2>%s</h2></div>' % (code, title)
        )
        for i, (name, caption, builder, argument) in enumerate(entries, 1):
            parts.extend([
                '<article><div class="heading">',
                '<span class="code">%s%d</span>' % (code, i),
                "<h3>" + name + "</h3></div>",
                svg(builder(argument)),
                "<p>" + caption + "</p></article>",
            ])
        parts.append("</section>")

    parts.append("<footer>Worksheet Studio · Angles review</footer>")
    parts.append("</main></body></html>")
    return "".join(parts)


def check():
    import xml.etree.ElementTree as ET

    count = 0
    for code, title, entries in STUDIES:
        for name, caption, builder, argument in entries:
            scene = builder(argument)
            ET.fromstring(svg(scene))
            assert len(scene.nodes) == len(scene.ids)
            count += 1

    assert count == 24, count
    assert sum(sweep for start, sweep in SECTORS) == 360
    for n in (5, 6, 8):
        scene = sliced(n)
        triangles = [node for node in scene.nodes
                     if node["id"].startswith("slice")]
        assert len(triangles) == n - 2

    assert page_html().count("<article>") == count
    print("PASS: 24 angle illustrations across nine studies")
    print("PASS: SVG parsing, identities and polygon slice counts")
    print("Visual review remains pending")


def main():
    import editorkit as ek

    window = ek.Window("Angles", key="studio.angles.gallery")
    window.add_page("Gallery", page_html())
    window.show()


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        main()
