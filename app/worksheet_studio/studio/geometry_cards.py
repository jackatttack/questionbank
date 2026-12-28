"""Geometry teaching cards. The front carries only the givens.

Role: present · Part of: worksheet_studio/teaching_cards

Each answer is a separate drawing. Coordinates are in GoodInk points.
Angles are measured anticlockwise from the right, as in geometry_circle.
The first six cards are here. TOPICS has the files with the rest, and
shape_kit.py has the pieces that they share.
"""
from fractions import Fraction
from math import sqrt

from questionbank import geometry_circle
from questionbank.teaching_cards import (
    CENTRE_ANGLE, POLYGON, RIM_ANGLE, SCALE, SECTOR, SECTOR_ARC, SECTOR_AREA,
    SQUARES, interior_sum, pi_times)
from . import (
    angle_cards, bearing_cards, circle_cards, perimeter_cards, shape_cards,
    similar_cards, tangent_cards, triangle_cards, vector_cards)
from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import question_page
from .shape_kit import arc, join, lattice as grid, point


def circle_problem(c, answer):
    x, y, r = 300, (361 if answer else 392), 186
    # A and B sit the same distance either side of the bottom, facing C.
    a, b, vertex = 270 - RIM_ANGLE, 270 + RIM_ANGLE, 90
    coords = geometry_circle.place({"A": a, "B": b, "C": vertex}, r)
    pts = {name: (x + u, y - v) for name, (u, v) in coords.items()}
    start, sweep = geometry_circle.intercepted(a, vertex, b)
    edge, inside, outside = (BLUE, RED, GREEN) if answer else (PAPER, PAPER, PAPER)
    c.circle(x, y, r, edge, width=2.4)
    for name in ("A", "B"):
        c.line(*pts["C"], *pts[name], outside, 2.6)
        c.line(x, y, *pts[name], inside, 2.6)
    c.circle(x, y, 3, inside, width=4)
    c.text(x, y-21, "O", 16, edge)
    c.text(x, y-r-26, "C", 18, edge)
    for name, degrees in (("A", a), ("B", b)):
        c.text(*point(x, y, r+26, degrees), name, 18, edge)
    arc(c, x, y, 50, start, sweep, inside)
    arc(c, x, y-r, 64, 270-sweep/4, sweep/2, outside)
    c.text(x, y+79, "%d°" % sweep, 21, inside, bold=True)
    c.text(x, y-r+96, "%d°" % (sweep / 2) if answer else "?", 21, outside, bold=True)
    if answer:
        arc(c, x, y, r, start, sweep, "ce752b", 7)
        c.text(300, 600, "Both angles stand on the same orange arc.", 15, INK)


def front(c, card):
    question_page(c, card, FRONTS[card.key])


def large(words):
    """One short line, as large as it goes."""
    return lambda c: c.text(300, 404, words, 59, GOLD, bold=True)


def sector_front(c):
    c.text(300, 355, "Radius %d cm" % SECTOR[1], 39, GOLD)
    c.text(300, 461, "Angle %d°" % SECTOR[0], 39, GOLD)


def squares(c):
    a, b, hyp = SQUARES
    c.text(300, 137, "Build a square on each side of the right-angled triangle.", 14)
    grid(c, (230, 330), (-120, 0), (0, 120), 3, BLUE)
    grid(c, (230, 450), (160, 0), (0, 160), 4, GREEN)
    grid(c, (230, 330), (160, 120), (120, -160), 5, RED)
    join(c, [(230, 432), (248, 432), (248, 450)], INK)
    for x, y, value, colour in [(250, 388, a, BLUE), (306, 435, b, GREEN), (289, 408, hyp, RED)]:
        c.text(x, y, value, 19, colour, bold=True)
    c.text(169, 298, "%d cm²" % a**2, 17, BLUE)
    c.text(163, 529, "%d cm²" % b**2, 17, GREEN)
    c.text(463, 197, "%d cm²" % hyp**2, 17, RED)
    c.text(120, 582, "Each small square", 13, INK)
    c.text(120, 602, "is 10 cm by 10 cm.", 13, INK)
    c.text(300, 689, "a² + b² = c²     c is the longest side", 23, GOLD)
    c.text(300, 735, "%d² + %d² = %d + %d = %d" % (a, b, a*a, b*b, hyp*hyp), 21, PAPER)
    c.text(300, 792, "c = %d cm" % hyp, 22, GOLD, bold=True)


def polygon(c):
    c.text(300, 140, "Draw every diagonal from one corner.", 14)
    n = POLYGON
    vertices = [point(300, 372, 205, 180 + i*360/n) for i in range(n)]
    join(c, vertices + vertices[:1], BLUE, 3)
    for target in vertices[2:n-1]:
        c.line(*vertices[0], *target, RED, 2.2)
    c.circle(*vertices[0], 5, RED, RED)
    for i in range(1, n-1):
        triangle = [vertices[0], vertices[i], vertices[i+1]]
        x, y = (sum(axis)/3 for axis in zip(*triangle))
        size = 17
        if n > 8 and i in (1, n-2):          # a thin triangle at each end
            size = 10
            corner = vertices[1 if i == 1 else n-1]
            x, y = x + (corner[0] - x)*.28, y + (corner[1] - y)*.28
        c.text(x, y, "180°", size, GREEN, bold=True)
    c.text(300, 604, "%d sides give %d triangles. Each adds 180°." % (n, n-2), 16, RED)
    c.text(300, 691, "Interior sum = (n − 2) × 180°", 21, GOLD)
    c.text(300, 742, "%d × 180° = %d°" % (n-2, interior_sum(n)), 20, PAPER)
    c.text(300, 794, "Regular or not, %d sides always give this total." % n, 17, GOLD)


def centre(c):
    c.text(300, 130, "The angle at the centre is twice the angle at the circumference.", 13)
    circle_problem(c, True)
    c.text(300, 695, "Angle at O = 2 × angle at C", 19, GOLD)
    c.text(300, 748, "%d° ÷ 2 = %d°" % (CENTRE_ANGLE, RIM_ANGLE), 27, PAPER, bold=True)
    c.text(300, 797, "Going the other way? Double it.", 16, GOLD)


def sector(c):
    angle, radius = SECTOR
    share = Fraction(angle, 360)
    top, bottom = share.numerator, share.denominator
    start = 90 - angle/2
    c.fraction(246, 146, "%d°" % angle, "360°", 17, RED, 62)
    c.text(303, 146, "=", 22, RED)
    c.fraction(347, 146, top, bottom, 17, RED, 26)
    x, y, r = 300, 382, 183
    c.circle(x, y, r, BLUE, width=2.4)
    for ring in range(3, r, 3):
        arc(c, x, y, ring, start, angle, "cce8dd", 3.6)
    for i in range(bottom):
        turn = start + 360*i/bottom
        inside = 0 < i < top                 # keep off the angle's label
        c.line(*point(x, y, 112 if inside else 0, turn), *point(x, y, r, turn),
               BLUE, 2.5 if i in (0, top) else 1.2)
    arc(c, x, y, r, start, angle, RED, 7)
    arc(c, x, y, 55, start, angle, GREEN)
    c.text(x, y-84, "%d°" % angle, 23, GREEN, bold=True)
    beside, along = point(x, y, 118, start - 13)
    c.text(beside, along, "%d cm" % radius, 17, BLUE, 60)
    part = {Fraction(1, 3): "A third", Fraction(3, 10): "Three tenths"}[share]
    c.text(300, 610, "%s of the disc. %s of the rim." % (part, part), 16)
    c.line(300, 670, 300, 820, "86abb9")
    for cx, name, rule, full, answer in (
            (150, "Sector area", "πr²", pi_times(radius**2), "%s cm²" % pi_times(SECTOR_AREA)),
            (450, "Arc length", "2πr", pi_times(2*radius), "%s cm" % pi_times(SECTOR_ARC))):
        c.text(cx, 681, name, 18, GOLD, bold=True)
        for y, whole in ((738, rule), (801, full)):
            x = cx if whole == rule else cx - 62
            c.text(x - 27, y, whole, 21, PAPER)
            c.text(x + 19, y, "×", 18, PAPER)
            c.fraction(x + 49, y, top, bottom, 14, GOLD, 22)
        c.text(cx + 15, 801, "=", 17, PAPER)
        c.text(cx + 83, 801, answer, 18, GOLD, 108, bold=True)


def scale(c):
    c.text(104, 139, "Original", 17, INK)
    c.text(486, 139, "%d times as long" % SCALE, 17, INK)
    unit = 132 / SCALE
    for x, count in ((104, 1), (486, SCALE)):
        side = unit * count
        left = x - side / 2
        for i in range(count):
            c.box(left + unit*i, 201, unit - 2, 9, BLUE)
        grid(c, (left, 353-side/2), (side, 0), (0, side), count, GREEN)
        # The same unit edge and projection on both cubes.
        depth = (side*15/42, -side*12/42)
        corner = (left-depth[0]/2, 539-(side+depth[1])/2)
        grid(c, corner, (side, 0), (0, side), count, RED)
        grid(c, corner, (side, 0), depth, count, RED)
        grid(c, (corner[0]+side, corner[1]), depth, (0, side), count, RED)
    for y, label, factor, colour in (
            (205, "Length", "× %d" % SCALE, BLUE),
            (353, "Area", "× %d² = × %d" % (SCALE, SCALE**2), GREEN),
            (539, "Volume", "× %d³ = × %d" % (SCALE, SCALE**3), RED)):
        c.text(288, y-30, label, 16, colour)
        c.text(288, y+6, factor, 21, colour, 189, bold=True)
        join(c, [(201, y+38), (375, y+38), (365, y+30)], colour)
        c.line(375, y+38, 365, y+46, colour, 2)
    c.text(300, 693, "For similar shapes", 22, GOLD)
    for x, label, rule in [(105, "Length", "× k"), (300, "Area", "× k²"), (495, "Volume", "× k³")]:
        c.text(x, 750, label, 16, PAPER)
        c.text(x, 797, rule, 25, GOLD, bold=True)


def exact(c):
    c.text(300, 139, "Cut an equilateral triangle of side 2 in half.", 16)
    top, left, right = (300, 196), (110, 196+190*sqrt(3)), (490, 196+190*sqrt(3))
    y = left[1]
    join(c, [top, left, right, top], BLUE, 3)
    c.line(*top, 300, y, GREEN, 2.4)
    join(c, [(300, y-18), (318, y-18), (318, y)], INK)
    arc(c, *top, 83, 270, 30, RED)
    arc(c, *right, 59, 120, 60, RED)
    c.text(333, 317, "30°", 15, RED)
    c.text(416, y-40, "60°", 16, RED)
    for x in (179, 421):
        c.text(x, 358, 2, 22, BLUE)
    for x in (205, 395):
        c.text(x, y+26, 1, 19, BLUE)
    c.radical(265, 414, 3, 22, 23, GREEN)
    c.text(300, 612, "Height² = 2² − 1² = 3", 17, GREEN)
    c.text(300, 688, "Sine = opposite ÷ hypotenuse", 20, GOLD)
    for x, angle in [(119, 30), (405, 60)]:
        c.text(x, 766, "sin %d° =" % angle, 21, PAPER)
    c.fraction(212, 766, 1, 2, 23, GOLD, 49)
    c.radical(512, 741, 3, 17, 18, GOLD)
    c.line(474, 766, 530, 766, GOLD)
    c.text(502, 789, 2, 22, GOLD)


BACKS = {
    "squares": ("Pythagoras in squares", squares),
    "hexagon": ("Count the triangles.", polygon),
    "centre": ("One arc, two angles.", centre),
    "sector": ("How much of the circle?", sector),
    "scale": ("Length, area, volume", scale),
    "exact": ("One triangle, two sines.", exact),
}

TOPICS = (triangle_cards, shape_cards, angle_cards, bearing_cards, circle_cards,
          tangent_cards, similar_cards, perimeter_cards, vector_cards)
SECOND = {}
FRONTS = {
    "squares": large("%d cm   %d cm" % SQUARES[:2]),
    "hexagon": large("%d sides" % POLYGON), "scale": large("× %d" % SCALE),
    "exact": large("sin 30°    sin 60°"), "sector": sector_front,
    "centre": lambda c: circle_problem(c, False),
}
for topic in TOPICS:
    BACKS.update(topic.BACKS)
    FRONTS.update(topic.FRONTS)
    SECOND.update(topic.SECOND)
