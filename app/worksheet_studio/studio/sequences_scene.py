"""Drawings for Sequences: growing tiles, matchsticks, dots and differences.

Role: present · Part of: worksheet_studio/sequences · Pure

Follows plate 3 in questionbank/docs/LADDER_PLATES.typ.txt. Separate tiles sit
below the columns with a clear gap, joined squares never draw a shared side
twice, and differences sit midway between the terms they compare. Field names
are in questionbank/sequences_work.py.
"""

from .geometry_scene import Scene
from .percentages_scene import box, finished, frame


# ---- Settings (editable) ---------------------------------------------

MINT, PEACH = "#d7eade", "#f4d9c8"
TILE, STEP = 24, 27          # one tile, and from one tile to the next
APART = 62                   # between two pictures
MATCH = 40
CELL, CELL_HIGH = 44, 30     # a term in a box
ACROSS, DOWN = 74, 52        # between two terms, and between two rows


# ---- Pieces ----------------------------------------------------------

def tile(scene, name, x, y, colour):
    box(scene, name, x, y, TILE, TILE, colour)
    frame(scene, name + "_edge", x, y, TILE, TILE)


def cell(scene, name, x, y, text, colour=None):
    """A term centred on (x, y). No text leaves an empty box."""
    left, top = x - CELL / 2, y - CELL_HIGH / 2
    if colour:
        box(scene, name, left, top, CELL, CELL_HIGH, colour)
    if colour or not text:
        frame(scene, name + "_edge", left, top, CELL, CELL_HIGH)
    if text:
        scene.label(name + "_text", (x, y), text, size=17)


# ---- Studies ---------------------------------------------------------

def tiles(fig):
    """Picture n has n columns, and the same separate tiles below."""
    scene = Scene("sequences")
    height, fixed = fig["height"], fig["fixed"]
    x, bottom = 24, 4 + height * STEP
    for n in fig["pictures"]:
        for column in range(n):
            for row in range(height):
                tile(scene, "tile_%d_%d_%d" % (n, column, row),
                     x + STEP * column, 4 + STEP * row, MINT)
        for i in range(fixed):
            tile(scene, "fixed_%d_%d" % (n, i), x + STEP * i, bottom + 9,
                 PEACH)
        wide = STEP * max(n, fixed)
        scene.label("name_%d" % n, (
            x + wide / 2, bottom + (STEP + 9 if fixed else 0) + 16),
            "Picture %d" % n, size=16)
        x += wide + APART
    return finished(scene, x - APART + 24,
                    bottom + (STEP + 9 if fixed else 0) + 30)


def matches(fig):
    """n joined squares: n + 1 uprights, n tops and n bottoms."""
    scene = Scene("sequences")
    x, top = 24, 8
    for n in fig["pictures"]:
        for i in range(n + 1):
            role = "angle" if fig.get("worked") and i == 0 else "boundary"
            scene.line("upright_%d_%d" % (n, i), (x + MATCH * i, top),
                       (x + MATCH * i, top + MATCH), role)
        for i in range(n):
            for name, y in (("top", top), ("bottom", top + MATCH)):
                scene.line("%s_%d_%d" % (name, n, i), (x + MATCH * i, y),
                           (x + MATCH * (i + 1), y))
        for i in range(n + 1):
            for j in (0, 1):
                scene.dot("end_%d_%d_%d" % (n, i, j),
                          (x + MATCH * i, top + MATCH * j))
        text = ("1 + %s3" % ("%d × " % n if n > 1 else "") if fig.get("worked")
                else "%d square%s" % (n, "s" if n > 1 else ""))
        scene.label("name_%d" % n, (x + MATCH * n / 2, top + MATCH + 20), text,
                    size=16)
        x += MATCH * n + APART
    return finished(scene, x - APART + 24, top + MATCH + 36)


def dots(fig):
    """Triangular numbers. The newest row is picked out."""
    scene = Scene("sequences")
    x, gap, tall = 20, 18, max(fig["rows"])
    for n in fig["rows"]:
        for row in range(n):
            for i in range(row + 1):
                cx = x + gap * i
                cy = 12 + gap * (tall - n + row)
                new = row == n - 1
                scene.circle("dot_%d_%d_%d" % (n, row, i), (cx, cy), 5.5,
                             "angle" if new else "boundary")
        scene.label("name_%d" % n, (x + gap * (n - 1) / 2, 12 + gap * tall + 6),
                    n * (n + 1) // 2, size=16)
        x += gap * n + 34
    return finished(scene, x - 20, 12 + gap * tall + 20)


def pairs(fig):
    """Each pair of terms (green) and the term it makes (peach)."""
    scene = Scene("sequences")
    texts, wide = fig["terms"], CELL + 4
    for line in range(2):
        first = len(texts) - 4 + line
        for i, text in enumerate(texts[:first + 2]):
            made = i == first + 1
            cell(scene, "term_%d_%d" % (line, i), 26 + wide * i, 20 + 44 * line,
                 text, PEACH if made else MINT if i >= first - 1 else None)
    return finished(scene, 52 + wide * (len(texts) - 1), 84)


def differences(fig):
    """Terms, then first and second differences between their neighbours."""
    scene = Scene("sequences")
    for r, row in enumerate(fig["rows"]):
        y = 20 + DOWN * r
        for i, text in enumerate(row):
            x = 30 + ACROSS * (i + r / 2)
            cell(scene, "row_%d_%d" % (r, i), x, y, text,
                 (None, MINT, PEACH)[r] if text else None)
            if r:
                for side in (-1, 1):
                    scene.line("link_%d_%d_%d" % (r, i, side),
                               (x + side * 15, y - CELL_HIGH / 2 - 2),
                               (x + side * 25, y - DOWN + CELL_HIGH / 2 + 2),
                               "guide_solid")
    return finished(scene, 60 + ACROSS * (len(fig["rows"][0]) - 1),
                    40 + DOWN * 2)


STUDIES = {"tiles": tiles, "matches": matches, "dots": dots, "pairs": pairs,
           "differences": differences}


def build(fig):
    return STUDIES[fig["study"]](fig)
