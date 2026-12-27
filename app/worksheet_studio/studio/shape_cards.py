"""Polygon, circle and similar shape cards.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from teaching_cards.py. Similar shapes go through length
every time. Regular polygons go through the outside angle.
"""
from questionbank.teaching_cards import (
    ARC_BACK, INSIDE, METRES, PARTS, REGULAR, SEGMENT, VOLUME_EDGES)
from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, PEACH, RULE, Moves, arrow, moving, over, result
from .shape_kit import (
    arc, fill, join, lattice, on_a_line, parallel, regular, slice_of,
    ticks, triangle_rows, wheel)


# ---- Similar shapes ----------------------------------------------------

def ratios(c):
    edges = VOLUME_EDGES
    rows = ((156, "Volumes", 3, RED), (340, "Lengths", 1, BLUE),
            (524, "Areas", 2, GREEN))
    for y, name, power, colour in rows:
        c.text(112, y, name, 21, colour, bold=True)
        for x, edge in zip((286, 485), edges):
            c.text(x, y, edge**power, 32, colour, bold=True)
        c.text(386, y, ":", 28, colour)
    for y, words in ((248, "Cube root"), (432, "Square")):
        c.text(112, y, words, 18, INK)
        for x in (286, 485):
            arrow(c, x, y - 52, x, y + 52)
    c.text(300, 594, "Never straight from volume to area.", 18, INK)
    result(c, "%d : %d" % tuple(edge**2 for edge in edges),
           "%d³ = %d     and     %d³ = %d" % (
               edges[0], edges[0]**3, edges[1], edges[1]**3),
           "Square both lengths to get the area ratio.")


def one_factor(c):
    small, large = VOLUME_EDGES
    for y, name, letter, power, colour in (
            (186, "Volume", "k³", 3, RED), (366, "Length", "k", 1, BLUE),
            (546, "Area", "k²", 2, GREEN)):
        c.text(105, y, name, 21, colour, bold=True)
        c.text(262, y, letter + " =", 29, colour, bold=True)
        c.fraction(383, y, large**power, small**power, 26, colour, 78)
    for y, words in ((276, "Cube root"), (456, "Square")):
        arrow(c, 383, y - 30, 383, y + 30)
        c.text(488, y, words, 18, INK)
    result(c, "%d : %d" % (small**2, large**2),
           "%d × %d/%d = %d" % (small**2, large**2, small**2, large**2),
           "k is large ÷ small. Put the smaller area first.")


def shaded_front(c):
    short, long = PARTS
    top, foot, reach = 220, 548, 222
    line = top + (foot - top) * short / long
    half = lambda y: reach * (y - top) / (foot - top)
    fill(c, line, foot, lambda y: (300 - half(y), 300 + half(y)), "d08a4e")
    join(c, [(300 - reach, foot), (300, top), (300 + reach, foot)], PAPER, 3)
    for y, length, below in ((line, short, -24), (foot, long, 30)):
        left, right = (300 - half(y), y), (300 + half(y), y)
        c.line(*left, *right, PAPER, 3)
        parallel(c, left, right, PAPER, at=.72)
        c.text(300, y + below, "%d cm" % length, 25, GOLD, bold=True)


def top_triangle(c):
    short, long = PARTS
    triangle_rows(c, (300, 128), 430, 286, long,
                  [MINT] * short + [PEACH] * (long - short))
    line = 128 + 286 * short / long
    c.line(300 - 215 * short / long, line, 300 + 215 * short / long, line, RED, 3)
    c.text(300, 452, "Lengths are %d : %d, so areas are %d : %d." % (
        short, long, short**2, long**2), 19, INK)
    for x, name, sum_, colour in (
            (112, "Whole", "%d² = %d" % (long, long**2), BLUE),
            (300, "Top", "%d² = %d" % (short, short**2), GREEN),
            (488, "Shaded", "%d − %d = %d" % (
                long**2, short**2, long**2 - short**2), RED)):
        c.text(x, 520, name, 20, colour)
        c.text(x, 570, sum_, 23, colour, 180, True)
    c.text(300, 612, "The small triangles are all the same size.", 15, INK)
    c.text(300, 681, "Take away the top, and count what is left.", 18, PAPER)
    c.fraction(206, 737, long**2 - short**2, long**2, 26, GOLD, 62)
    c.text(362, 737, "of the whole", 27, GOLD, bold=True)
    c.text(300, 803, " + ".join(str(2*row - 1) for row in range(
        short + 1, long + 1)) + " = %d in the last %d rows" % (
            long**2 - short**2, long - short), 19, PAPER)


def units(c):
    c.text(300, 136, "1 m = 100 cm", 21, INK)
    area, volume = (float(METRES) * 100**power for power in (2, 3))
    lattice(c, (92, 196), (132, 0), (0, 132), 1, BLUE)
    c.text(158, 176, "× 100", 17, BLUE)
    c.text(50, 262, "× 100", 17, BLUE)
    c.text(414, 200, "Area", 21, BLUE, bold=True)
    c.text(414, 250, "%s × 100 × 100" % METRES, 21, BLUE)
    c.text(414, 306, "{:,.0f} cm²".format(area), 27, BLUE, bold=True)
    c.line(42, 368, 558, 368, RULE, 2)
    for origin, one, two in (((84, 464), (120, 0), (0, 120)),
                             ((84, 464), (120, 0), (45, -38)),
                             ((204, 464), (45, -38), (0, 120))):
        lattice(c, origin, one, two, 1, GREEN)
    for x, y in ((144, 604), (46, 524), (272, 582)):
        c.text(x, y, "× 100", 17, GREEN)
    c.text(422, 424, "Volume", 21, GREEN, bold=True)
    c.text(422, 486, "%s × 100 × 100 × 100" % METRES, 19, GREEN, 260)
    c.text(422, 548, "{:,.0f} cm³".format(volume), 27, GREEN, 260, True)
    result(c, "Going back to metres?", "Divide by 100 for each direction.",
           "Two directions for area. Three for volume.")


# ---- Regular polygons --------------------------------------------------

def regular_turn(c):
    outside = 360 // REGULAR
    wheel(c, 300, 262, 129, REGULAR, BLUE, RED)
    c.text(476, 250, "%d°" % outside, 23, RED, bold=True)
    c.text(300, 438, "Exterior = 360° ÷ %d = %d°" % (REGULAR, outside), 24, RED,
           bold=True)
    c.line(52, 474, 548, 474, RULE, 2)
    on_a_line(c, 321, 604, 266, 233, outside)
    result(c, "Interior = %d°" % (180 - outside),
           "%d° + %d° = 180°" % (180 - outside, outside),
           "The two angles make a straight line.")


def sides_from_inside(c):
    outside = 180 - INSIDE
    sides = 360 // outside
    on_a_line(c, 274, 264, 231, 284, outside, radii=(106, 214), sizes=(26, 17))
    c.text(300, 326, "180° − %d° = %d°" % (INSIDE, outside), 26, RED, bold=True)
    c.line(52, 366, 548, 366, RULE, 2)
    wheel(c, 168, 500, 112, sides, BLUE, RED, hole=80)
    c.text(168, 500, "360°", 25, BLUE, bold=True)
    c.text(425, 440, "One turn for each corner", 18, INK, 230)
    c.text(425, 500, "360° ÷ %d° = %d" % (outside, sides), 25, BLUE, 230, True)
    c.text(425, 558, "%d corners, %d sides" % (sides, sides), 18, INK, 230)
    result(c, "%d sides" % sides, "%d × %d° = 360°" % (sides, outside),
           "Find the exterior angle, then share 360°.")


def neighbours(c, front=False):
    """A square and a regular pentagon on one side, as in the ladder."""
    line, bright = (PAPER, GOLD) if front else (BLUE, GREEN)
    drop = 90 if front else 0
    foot, shared = (268, 418 + drop), (268, 268 + drop)
    square = regular(shared, (118, 268 + drop), 4)
    corners = regular(shared, foot, 5)       # the square is on its other side
    for shape in (square, corners):
        join(c, shape + shape[:1], line, 2.6)
    far, near = square[1], corners[-1]
    c.line(*far, *near, bright, 3)
    arc(c, *far, 96, 0, 9, GOLD if front else RED, 3)
    # The angle is narrow, so its label sits outside with a line to it.
    c.line(206, 212 + drop, far[0] + 90, far[1] - 9, GOLD if front else RED, 1.6)
    c.text(206, 194 + drop, "x" if front else "9°", 25, GOLD if front else RED,
           bold=True)
    return far, near, shared


def shared_side_front(c):
    neighbours(c, True)
    c.text(193, 436, "Square", 19, PAPER)
    c.text(392, 432, "Regular", 19, PAPER)
    c.text(392, 458, "pentagon", 19, PAPER)


def shared_side(c):
    far, near, shared = neighbours(c)
    for end in (far, near):
        c.line(*shared, *end, RED, 3)
        ticks(c, shared, end, RED, size=20)
    arc(c, *shared, 24, 18, 162, GREEN, 3)
    c.line(284, 176, shared[0] + 3, shared[1] - 28, GREEN, 1.6)
    c.text(290, 158, "162°", 21, GREEN, bold=True)
    c.text(228, 304, "90°", 19, BLUE)
    c.text(318, 308, "108°", 19, BLUE)
    c.text(300, 492, "Pentagon:  180° − 360° ÷ 5 = 108°", 19, BLUE)
    c.text(300, 540, "360° − 90° − 108° = 162°", 25, GREEN, bold=True)
    c.text(300, 596, "The red sides both equal the shared side.", 18, RED)
    result(c, "x = 9°", "9° + 162° + 9° = 180°",
           "Two equal angles share the 18° that is left.")


# ---- Circles -----------------------------------------------------------

def arc_backwards(c):
    angle, radius = ARC_BACK
    edge = 2 * radius                        # both of these are lots of π
    given = edge * angle // 360
    slice_of(c, 148, 292, 131, angle, BLUE, RED, ("x°", "%d cm" % radius))
    c.text(148, 136, "%dπ cm" % given, 18, RED, bold=True)
    c.text(416, 146, "Full circumference", 19, BLUE)
    c.text(416, 186, "2π × %d = %dπ" % (radius, edge), 22, BLUE, bold=True)
    m = Moves(c, BLUE)
    m.row(262, [over("x", "360"), "×", "%dπ" % edge, "=", "%dπ" % given],
          size=21, x=415)
    c.line(45, 326, 555, 326, RULE, 2)
    one = m.row(382, [over("x", moving("360")), "×", str(edge), "=", str(given)],
                size=21, eq=290)
    c.text(92, 372, "Cancel π", 18, RED)
    two = m.row(488, [moving(str(edge)), "x", "=", str(given), "×",
                      moving("360")], size=21, eq=290)
    m.bend(one[0].bottom[0].right, (400, 412), two[-1].above)
    c.text(472, 410, "Move 360 up", 17, RED, 140)
    three = m.row(588, ["x", "=", over("%d × 360" % given, moving(str(edge)))],
                  size=21, eq=290)
    m.drop(two[0], three[-1].bottom[0])
    c.text(104, 566, "Move %d over" % edge, 17, RED, 140)
    c.text(104, 588, "as a division", 17, RED, 140)
    result(c, "x = %d°" % angle, "%d ÷ 360 × %dπ = %dπ" % (angle, edge, given),
           "%d ÷ %d = %d" % (given * 360, edge, angle))


def segment_front(c):
    angle, radius = SEGMENT
    slice_of(c, 300, 612, 408, angle, PAPER, GOLD,
             ("%d°" % angle, "%d cm" % radius), True, 24)


def segment(c):
    angle, radius = SEGMENT
    sector = radius**2 * angle // 360
    triangle = radius**2 // 4                # half of r², and sin 30° is half
    slice_of(c, 300, 396, 258, angle, BLUE, RED, ("%d°" % angle, radius), True)
    c.text(112, 164, "Sector", 23, BLUE, bold=True)
    c.fraction(70, 236, angle, 360, 18, BLUE, 46)
    c.text(154, 236, "× π × %d²" % radius, 18, BLUE, 110)
    c.text(112, 314, "%dπ" % sector, 30, BLUE, bold=True)
    c.text(486, 164, "Triangle", 23, GREEN, bold=True)
    c.fraction(414, 236, 1, 2, 18, GREEN, 24)
    c.text(504, 236, "× %d² × sin %d°" % (radius, angle), 18, GREEN, 146)
    c.text(486, 314, triangle, 30, GREEN, bold=True)
    c.line(52, 432, 548, 432, RULE, 2)
    c.text(300, 470, "Triangle area", 21, GREEN, bold=True)
    c.fraction(196, 536, 1, 2, 22, GREEN, 30)
    c.text(330, 536, "× a × b × sin C", 26, GREEN, bold=True)
    c.text(300, 602, "C is the angle between the two radii.", 18, INK)
    result(c, "(%dπ − %d) cm²" % (sector, triangle),
           "Only the thin strip past the chord is left.",
           "Segment = sector − triangle")


FRONTS = {
    "back_to_length": ("Volumes", "%d : %d" % tuple(
        edge**3 for edge in VOLUME_EDGES)),
    "top_triangle": shaded_front,
    "square_units": ("%s m²" % METRES, "%s m³" % METRES),
    "regular_turn": ("%d sides" % REGULAR,),
    "sides_from_inside": ("Interior angle", "%d°" % INSIDE),
    "shared_side": shared_side_front,
    "arc_backwards": ("Radius %d cm" % ARC_BACK[1], "Arc length %dπ cm" % (
        2 * ARC_BACK[1] * ARC_BACK[0] // 360)),
    "segment": segment_front,
}
BACKS = {
    "back_to_length": ("Back to length first", ratios),
    "top_triangle": ("Take away the top triangle", top_triangle),
    "square_units": ("One factor for each direction", units),
    "regular_turn": ("Share one full turn", regular_turn),
    "sides_from_inside": ("Find the turn first", sides_from_inside),
    "shared_side": ("Find the gap first", shared_side),
    "arc_backwards": ("Find the angle", arc_backwards),
    "segment": ("Take the triangle away", segment),
}
SECOND = {"back_to_length": ("From small to large", one_factor)}
