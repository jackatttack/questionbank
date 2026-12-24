"""Drawings for probability: counters, dice, spinners, strips and samples.

Role: present · Part of: worksheet_studio/probability · Pure

Looks chosen by the teacher from probability_gallery_lab.py: A2 physical
counters, B2 unsuccessful ones faded, D1 and D2 scales, E1 to E3 and G1 to G3
strips, F2 hundred square, H1 to H3 expected numbers, I2 results as bars, J2
sample sizes, K1 to K3 three meanings. The gallery is the design record and is
never imported. Field names are described in questionbank/probability_work.py.
"""

import math

from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

WIDTH = 360
RADIUS = 21                  # a counter
STEP = 58                    # between counters
PER_ROW = 5                  # 6 in a bag of twelve, 4 in a bag of eight
EDGE = 14                    # from the counters to the edge of the tray
DIE = 46
SCALE_LEFT, SCALE_RIGHT = 26, 334
CELL = 21                    # one part of the hundred square

# Red, blue and green are used because the questions name them. Each one also
# prints a different grey.
FACES = {"R": "#c76b50", "B": "#396b89", "G": "#8cc3a5"}
RIMS = {"R": "#e3b0a0", "B": "#9db9c9", "G": "#d3e9dd"}
SHADOW, FADED = "#d3d2c4", "#eceee6"
SHADED = {"green": "#77aa91", "blue": "#396b89", "red": "#c76b50"}
# Parts of a strip are light, because the numbers on them print in dark ink.
LIGHT = {"red": "#edc4b6", "blue": "#b7ccd9", "green": "#c4e0d0",
         "orange": "#f4d9c8", "pale": "#eef4ec"}
MINT, PEACH = "#d7eade", "#f4d9c8"
STRIP_HEIGHT = 46
NARROW = 34                  # a part thinner than this has its number above it


# ---- Pieces ----------------------------------------------------------

def disc(scene, name, x, y, r, colour):
    scene.add(name, "area", "fill", colour=colour, commands=[
        ["M", x - r, y], ["A", r, r, 0, 1, 0, x + r, y],
        ["A", r, r, 0, 1, 0, x - r, y], ["Z"]])


def counter(scene, name, x, y, colour, active=True):
    if not active:
        disc(scene, name, x, y, RADIUS, FADED)
        scene.circle(name + "_edge", (x, y), RADIUS, "grid")
        return
    disc(scene, name + "_shadow", x, y + 2.5, RADIUS, SHADOW)
    disc(scene, name, x, y, RADIUS, FACES[colour])
    disc(scene, name + "_rim", x, y, RADIUS - 3.6, RIMS[colour])
    disc(scene, name + "_face", x, y, RADIUS - 4.7, FACES[colour])


def rounded(scene, x, y, w, h, r=12):
    """The outline of the tray that holds a collection."""
    right, bottom = x + w, y + h
    for name, a, b in (("top", (x + r, y), (right - r, y)),
                       ("right", (right, y + r), (right, bottom - r)),
                       ("bottom", (right - r, bottom), (x + r, bottom)),
                       ("left", (x, bottom - r), (x, y + r))):
        scene.line("tray_" + name, a, b, "guide_solid")
    for name, centre, start in (("a", (x + r, y + r), 180),
                                ("b", (right - r, y + r), 270),
                                ("c", (right - r, bottom - r), 0),
                                ("d", (x + r, bottom - r), 90)):
        scene.arc("tray_" + name, centre, r, start, 90, "guide_solid")


def finished(scene, width, height):
    result = scene.result()
    result["width"], result["height"] = width, height
    return result


# ---- Studies ---------------------------------------------------------

def counters(fig):
    items, wanted = fig["items"], fig.get("wanted")
    per_row = {8: 4, 12: 6}.get(len(items), PER_ROW)
    rows = -(-len(items) // per_row)
    pad = EDGE + RADIUS
    width = 2 * pad + (per_row - 1) * STEP + 4
    height = 2 * pad + (rows - 1) * STEP + 4
    scene = Scene("probability")
    rounded(scene, 2, 2, width - 4, height - 4)
    for i, colour in enumerate(items):
        row, column = divmod(i, per_row)
        counter(scene, "counter_%d" % i, 2 + pad + column * STEP,
                1 + pad + row * STEP, colour, wanted is None or colour in wanted)
    return finished(scene, width, height)


SPOTS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
         4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
         6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def spots(scene, name, face, x, y, size, active=True):
    for i, (dx, dy) in enumerate(SPOTS[face]):
        place = x + dx * size * 0.25, y + dy * size * 0.25
        if active:
            scene.circle("%s_spot_%d" % (name, i), place, size * 0.08, "centre")
        else:
            disc(scene, "%s_spot_%d" % (name, i), *place, size * 0.08, "#c3cec5")


def value_box(scene, name, x, y, w, value, colour=None):
    """A box under an object. An empty one is for the student."""
    if value == "":
        scene.add(name, "block", "blank", x=x - w / 2, y=y, w=w, h=34)
        return
    rectangle(scene, name, x - w / 2, y, w, 34, colour or MINT)
    scene.label(name + "_value", (x, y + 17), value, size=19)


def rectangle(scene, name, x, y, w, h, colour):
    scene.add(name, "area", "fill", colour=colour, commands=[
        ["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h],
        ["Z"]])


def dice(fig):
    """The six faces: two rows of three, or one row above boxes (H2, H3)."""
    scene = Scene("probability")
    boxes, wanted = fig.get("boxes"), fig.get("wanted")
    gap = DIE + (12 if boxes else 16)
    for face in range(1, 7):
        row, column = (0, face - 1) if boxes else divmod(face - 1, 3)
        x, y = 30 + column * gap, 28 + row * gap
        active = wanted is None or face in wanted
        name = "die_%d" % face
        scene.add(name, "block", "chip" if active else "faded", x=x - DIE / 2,
                  y=y - DIE / 2, w=DIE, h=DIE)
        spots(scene, name, face, x, y, DIE, active)
        if boxes:
            value_box(scene, "box_%d" % face, x, 62, DIE, boxes[face - 1],
                      MINT if active else FADED)
    if boxes:
        return finished(scene, 60 + 5 * gap, 100)
    return finished(scene, 60 + 2 * gap, 56 + gap)


def coins(fig):
    scene = Scene("probability")
    for i, (letter, text, fill, role) in enumerate((
            ("H", "Heads", MINT, "boundary"), ("T", "Tails", PEACH, "angle"))):
        x = 75 + i * 150
        disc(scene, "coin_" + letter, x, 30, 27, fill)
        scene.circle("edge_" + letter, (x, 30), 27, role)
        scene.label("letter_" + letter, (x, 30), letter, size=25)
        scene.label("name_" + letter, (x, 71), text, size=15)
        value_box(scene, "box_" + letter, x, 84, 130, fig["boxes"][i], fill)
    return finished(scene, 300, 122)


def spinner(fig):
    """Equal numbered sections, shaded in turn, with an arrow."""
    scene = Scene("probability")
    count, centre, radius = fig["sections"], (95, 95), 88
    step = 360 / count

    def at(degrees, distance):
        angle = math.radians(degrees - 90)
        return (round(centre[0] + distance * math.cos(angle), 3),
                round(centre[1] + distance * math.sin(angle), 3))
    disc(scene, "face", *centre, radius, "#f4f8f2")
    for i in range(0, count - count % 2, 2):
        scene.add("section_%d" % i, "area", "fill", colour=MINT, commands=[
            ["M", *centre], ["L", *at(i * step, radius)],
            ["A", radius, radius, 0, 0, 1, *at((i + 1) * step, radius)], ["Z"]])
    for i in range(count):
        scene.line("edge_%d" % i, centre, at(i * step, radius), "construction")
        scene.label("number_%d" % (i + 1), at((i + 0.5) * step, radius * 0.76),
                    str(i + 1), size=19)
    scene.circle("rim", centre, radius)
    turn = step * 0.98
    tip = at(turn, radius * 0.55)
    scene.line("arrow", at(turn + 180, 16), tip, "highlight")
    for side, lean in (("a", 148), ("b", 212)):
        angle = math.radians(turn - 90 + lean)
        scene.line("arrow_" + side, tip, (tip[0] + 13 * math.cos(angle),
                                          tip[1] + 13 * math.sin(angle)),
                   "highlight")
    scene.dot("pin", centre)
    return finished(scene, 190, 190)


def dashed(scene, name, x, y, w, h):
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    for i, (a, b) in enumerate(zip(corners, corners[1:] + corners[:1])):
        scene.line("%s_%d" % (name, i), a, b, "level")


def strip(fig):
    """One whole split in proportion, with its total on a bracket above."""
    scene = Scene("probability")
    left, width = 12, WIDTH - 24
    y = 12
    if fig["total"]:
        scene.label("total", (WIDTH / 2, 11), fig["total"], size=18)
        scene.line("bracket", (left, 28), (left + width, 28), "construction")
        for name, x in (("a", left), ("b", left + width)):
            scene.line("bracket_" + name, (x, 28), (x, 34), "construction")
        y = 42
    x, unders = left, any(piece["under"] for piece in fig["parts"])
    for i, piece in enumerate(fig["parts"]):
        w = width * piece["share"]
        name = "part_%d" % i
        if piece["look"] == "hidden":
            dashed(scene, name, x + 2, y + 1, w - 4, STRIP_HEIGHT - 2)
        else:
            rectangle(scene, name, x + 1, y, w - 2, STRIP_HEIGHT,
                      LIGHT[piece["look"]])
        middle = x + w / 2
        if piece["inside"]:
            scene.label(name + "_inside", (middle, y + STRIP_HEIGHT / 2),
                        piece["inside"], size=17 if w >= NARROW else 13)
        if piece["under"]:
            scene.label(name + "_under", (middle, y + STRIP_HEIGHT + 15),
                        piece["under"], size=16)
        x += w
    return finished(scene, WIDTH, y + STRIP_HEIGHT + (28 if unders else 4))


def bars(fig):
    """Results out of the same number of trials, on one shared scale (I2)."""
    scene = Scene("probability")
    left, width, y = 10, WIDTH - 20, 14
    for i, row in enumerate(fig["rows"]):
        scene.label("label_%d" % i, (left, y), row["label"], anchor="start",
                    size=16)
        rectangle(scene, "whole_%d" % i, left, y + 13, width, 34, LIGHT["pale"])
        rectangle(scene, "part_%d" % i, left, y + 13,
                  width * row["value"] / fig["trials"], 34, LIGHT[row["look"]])
        scene.label("value_%d" % i, (left + 10, y + 30), row["text"],
                    anchor="start", size=17)
        y += 68
    return finished(scene, WIDTH, y - 14)


def samples(fig):
    """Heads as filled dots: 10 flips above 100 flips (J2)."""
    scene = Scene("probability")
    heads = fig["tenths"]
    scene.label("title_a", (8, 11), "Coin A: 10 flips", anchor="start", size=16)
    for i in range(10):
        dot(scene, "a_%d" % i, 17 + i * 17, 34, 6.4, i < heads, "green")
    scene.label("title_b", (8, 67), "Coin B: 100 flips", anchor="start", size=16)
    for i in range(100):
        row, column = divmod(i, 20)
        dot(scene, "b_%d" % i, 17 + column * 17, 90 + row * 17, 6.4,
            i < heads * 10, "green")
    return finished(scene, 357, 170)


def dot(scene, name, x, y, r, active, colour):
    disc(scene, name, x, y, r, SHADED[colour] if active else FADED)
    if not active:
        scene.circle(name + "_edge", (x, y), r, "guide_solid")


def dots(fig):
    """Every counter in a large box, 25 to a row (K1)."""
    scene = Scene("probability")
    for i in range(fig["count"]):
        row, column = divmod(i, 25)
        dot(scene, "dot_%d" % i, 10 + column * 14, 10 + row * 14, 5.2,
            i < fig["shaded"], fig["colour"])
    return finished(scene, 356, 6 + 14 * (fig["count"] // 25) + 1)


SCALE_WORDS = ((0, "Impossible"), (2.5, "Unlikely"), (5, "Even chance"),
               (7.5, "Likely"), (10, "Certain"))


def scale(fig):
    """words=True names five places. words="ends" names only 0 and 1."""
    named = fig.get("words")
    y = 40 if named else 18
    width = SCALE_RIGHT - SCALE_LEFT
    scene = Scene("probability")
    scene.line("scale", (SCALE_LEFT, y), (SCALE_RIGHT, y))
    for i in range(0, 11, 5 if named else 1):
        x = SCALE_LEFT + width * i / 10
        long = 7 if i % 5 == 0 else 4.5
        scene.line("tick_%d" % i, (x, y - long), (x, y + long))
    for i, text in ((0, "0"), (5, "0.5"), (10, "1")):
        scene.label("number_%d" % i, (SCALE_LEFT + width * i / 10, y + 22),
                    text, size=15)
    if named:
        shown = SCALE_WORDS[::4] if named == "ends" else SCALE_WORDS
        for i, text in shown:
            scene.label("word_%s" % text,
                        (SCALE_LEFT + width * i / 10,
                         y + 22 if i in (2.5, 7.5) else y - 24),
                        text, size=13)
    if "mark" in fig:
        x = SCALE_LEFT + width * fig["mark"] / 10
        scene.line("cross_a", (x - 7, y - 7), (x + 7, y + 7), "highlight")
        scene.line("cross_b", (x - 7, y + 7), (x + 7, y - 7), "highlight")
    return finished(scene, WIDTH, y + 36)


def square(fig):
    scene = Scene("probability")
    side = 10 * CELL
    for i in range(fig["shaded"]):
        row, column = divmod(i, 10)
        x, y = 2 + column * CELL, 2 + row * CELL
        scene.add("part_%d" % i, "area", "fill", colour=SHADED[fig["colour"]],
                  commands=[["M", x, y], ["L", x + CELL, y],
                            ["L", x + CELL, y + CELL], ["L", x, y + CELL], ["Z"]])
    for i in range(11):
        role = "construction" if i in (0, 10) else "guide_solid"
        scene.line("across_%d" % i, (2, 2 + i * CELL), (2 + side, 2 + i * CELL), role)
        scene.line("down_%d" % i, (2 + i * CELL, 2), (2 + i * CELL, 2 + side), role)
    return finished(scene, side + 4, side + 4)


STUDIES = {"counters": counters, "dice": dice, "coins": coins,
           "spinner": spinner, "scale": scale, "square": square, "strip": strip,
           "bars": bars, "samples": samples, "dots": dots}


def build(fig):
    return STUDIES[fig["study"]](fig)
