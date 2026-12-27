"""Geometry pieces: shapes, angles and solids, for any card or page.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws on a Canvas (card_ink.py), so it is real ink in GoodNotes and a
sharp picture in a PDF. Colours are given by whoever draws, so the same piece
works on a blue front and on a pale back. See them all, with their names:

    RUN projects/questionbank/tools/card_kit.py

    point, arc, join, lattice   a place on a circle, a curve, a pen line, a grid
    right_angle, ticks, parallel    the marks that a diagram uses
    right_triangle              with its three labels
    area_square                 a square that stands for a length squared
    cuboid                      gives back where each corner went
    wheel                       a full turn cut into equal turns
    on_a_line                   an inside and an outside angle that make 180°
    slice_of                    a sector, or only the segment past its chord
    triangle_rows               a triangle made of small equal ones
    regular                     the corners of a regular polygon on one side
    surd, surd_fraction         √3, 7√3 and √3/2, written as they are
    fill                        shade any shape, one movement of the pen

Angles are in degrees, anticlockwise from the right. y goes down the page.
card_kit.py has the algebra pieces, number lines and coordinate grids.
"""
from math import atan2, cos, degrees, hypot, radians, sin

from .card_ink import BLUE, GREEN, INK, RED


# ---- Lines and curves --------------------------------------------------

def point(x, y, radius, degrees):
    angle = radians(degrees)
    return x + radius*cos(angle), y - radius*sin(angle)


def arc(c, x, y, radius, start, sweep, colour, width=2):
    count = max(12, round(abs(sweep)))
    c.path([point(x, y, radius, start + sweep*i/count)
            for i in range(count + 1)], colour, width)


def join(c, points, colour, width=2):
    """Double corners to keep the pen from rounding them off."""
    c.path([pt for pt in points for _ in range(2)], colour, width)


def closed(c, points, colour, width=3):
    join(c, list(points) + [points[0]], colour, width)


def lattice(c, origin, u, v, count, colour):
    """Square lattice along two side vectors, including rotated squares."""
    def corner(i, j):
        return tuple(a + (i*b + j*d)/count for a, b, d in zip(origin, u, v))
    for i in range(count + 1):
        weight = 2.5 if i in (0, count) else 1.1
        c.line(*corner(i, 0), *corner(i, count), colour, weight)
        c.line(*corner(0, i), *corner(count, i), colour, weight)


def fill(c, top, bottom, ends, colour, step=2):
    """Shade between two heights. ends(y) gives the left and right edges."""
    points, count = [], max(1, round((bottom - top) / step))
    for i in range(count + 1):
        y = top + (bottom - top) * i / count
        left, right = ends(y)
        row = [(left, y), (right, y)]
        for end in row if i % 2 == 0 else row[::-1]:
            points += [end, end]
    c.path(points, colour, step * 1.35)


# ---- Marks -------------------------------------------------------------

def toward(start, end, far):
    """The step of length far from one point towards another."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = hypot(dx, dy)
    return dx / length * far, dy / length * far


def right_angle(c, corner, one, two, colour=INK, size=14):
    """The square mark, at a corner between the ways to two other points."""
    (a, b), (u, v) = toward(corner, one, size), toward(corner, two, size)
    x, y = corner
    join(c, [(x + a, y + b), (x + a + u, y + b + v), (x + u, y + v)], colour)


def ticks(c, one, two, colour, count=1, size=11, at=.5):
    """Short lines across a side. Sides with the same number are equal."""
    along, across = toward(one, two, 1), size / 2
    x, y = (a + (b - a) * at for a, b in zip(one, two))
    for i in range(count):
        shift = (i - (count - 1) / 2) * 6
        u, v = x + along[0] * shift, y + along[1] * shift
        c.line(u - along[1] * across, v + along[0] * across,
               u + along[1] * across, v - along[0] * across, colour, 2.6)


def parallel(c, one, two, colour, size=9, at=.5):
    """The arrowhead on a side that is parallel to another."""
    a, b = toward(one, two, size)
    x, y = (p + (q - p) * at for p, q in zip(one, two))
    join(c, [(x - a - b * .8, y - b + a * .8), (x, y),
             (x - a + b * .8, y - b - a * .8)], colour, 2)


# ---- Triangles and squares ---------------------------------------------

def right_triangle(c, x, y, wide, high, labels=("", "", ""),
                   colours=(GREEN, BLUE, RED), size=18, mark=INK):
    """Its right angle is at x, y, at the bottom left. labels and colours are
    for the side going up, the side along the bottom, and the longest."""
    up, along, longest = colours
    c.line(x, y - high, x, y, up, 3)
    c.line(x, y, x + wide, y, along, 3)
    c.line(x, y - high, x + wide, y, longest, 3)
    right_angle(c, (x, y), (x, y - high), (x + wide, y), mark,
                min(14, high * .22, wide * .22))
    away = size * 1.4
    slant = hypot(wide, high)
    for text, colour, u, v in (
            (labels[0], up, x - away, y - high / 2),
            (labels[1], along, x + wide / 2, y + away),
            (labels[2], longest, x + wide / 2 + away * high / slant,
             y - high / 2 - away * wide / slant)):
        if text:
            c.text(u, v, text, size, colour, bold=True)


def area_square(c, x, y, side, colour, shade, below="", size=19, foot=None):
    """Centred on x, y. below is what it is worth, at height foot."""
    c.box(x - side / 2, y - side / 2, side, side, shade)
    closed(c, [(x - side/2, y - side/2), (x + side/2, y - side/2),
               (x + side/2, y + side/2), (x - side/2, y + side/2)], colour, 2)
    if below:
        c.text(x, foot or y + side / 2 + size * 1.7, below, size, colour,
               bold=True)


def triangle_rows(c, top, wide, high, rows, colours, line=BLUE):
    """A triangle cut into rows of small equal ones, so that they can be
    counted. Row r has 2r - 1 of them. colours has one shade for each row."""
    x, y = top
    half, tall = wide / rows / 2, high / rows
    start = 0
    for row in range(1, rows + 1):
        if row == rows or colours[row] != colours[row - 1]:
            fill(c, y + tall * start, y + tall * row,
                 lambda v: (x - (v - y) / tall * half, x + (v - y) / tall * half),
                 colours[row - 1])
            start = row
    foot = y + high
    for i in range(rows + 1):
        left, height = x - half * i, y + tall * i
        if i:
            c.line(left, height, 2 * x - left, height, line, 1.4)
        if i < rows:
            c.line(left, height, left + half * (rows - i), foot, line, 1.4)
            c.line(2 * x - left, height, 2 * x - left - half * (rows - i),
                   foot, line, 1.4)


# ---- Solids ------------------------------------------------------------

def cuboid(c, x, y, wide, high, back=(72, -58), pale=BLUE, width=2):
    """A see-through box. x, y is A, the front bottom left. The bottom is
    ABCD and E is above A. Gives back {letter: place}, to draw over it."""
    dx, dy = back
    places = {"A": (x, y), "B": (x + wide, y), "C": (x + wide + dx, y + dy),
              "D": (x + dx, y + dy)}
    for low, up in zip("ABCD", "EFGH"):
        places[up] = places[low][0], places[low][1] - high
        c.line(*places[low], *places[up], pale, width)
    for face in ("ABCD", "EFGH"):
        closed(c, [places[letter] for letter in face], pale, width)
    return places


# ---- Turns and angles --------------------------------------------------

def wheel(c, x, y, radius, turns, colour, lit, hole=0, size=0):
    """A full turn cut into equal turns, with one of them picked out."""
    step = 360 / turns
    for i in range(turns):
        c.line(*point(x, y, hole, i * step), *point(x, y, radius, i * step),
               colour, 1.4)
    for ring in (radius, hole) if hole else (radius,):
        c.circle(x, y, ring, colour, width=2)
    if hole:
        for ring in range(int(hole) + 1, int(radius) + 1, 2):
            arc(c, x, y, ring, 0, step, lit, 3)
    else:
        for i in (0, 1):
            c.line(x, y, *point(x, y, radius, i * step), lit, 4)
        arc(c, x, y, radius, 0, step, lit, 5)


def on_a_line(c, x, y, left, right, outside, colours=(BLUE, GREEN, RED),
              radii=(81, 169), sizes=(20, 15)):
    """One corner of a polygon. Its side comes in from the left, and the next
    turns up by the outside angle. The two angles make a straight line."""
    side, inner, outer = colours
    inside = 180 - outside
    c.line(x - left, y, x, y, side, 3)
    c.line(x, y, x + right, y, outer, 3)
    c.line(x, y, *point(x, y, right, outside), side, 3)
    arc(c, x, y, radii[0], outside, inside, inner, 3)
    arc(c, x, y, radii[1], 0, outside, outer, 3)
    c.text(*point(x, y, radii[0] * .46, 90 + outside / 2), "%d°" % inside,
           sizes[0], inner, bold=True)
    c.text(*point(x, y, radii[1] + 34, outside / 2), "%d°" % outside,
           sizes[1], outer, bold=True)


def slice_of(c, x, y, radius, angle, colour, shade, labels=("", ""),
             segment=False, size=17):
    """A sector that points down, centred at x, y. segment shades only the
    part past the chord. labels are for the angle and the radius."""
    start = 90 - angle / 2
    ends = [point(x, y, radius, start), point(x, y, radius, start + angle)]
    chord = ends[0][1]
    if segment:
        for i in range(1, int(chord - (y - radius)) + 1):
            half = (i * (2 * radius - i)) ** .5
            c.line(x - half, y - radius + i, x + half, y - radius + i, shade, 1.5)
        c.line(*ends[0], *ends[1], colour, 2.6)
    join(c, [ends[0], (x, y), ends[1]], colour, 2.6)
    arc(c, x, y, radius, start, angle, shade, 3 if segment else 5)
    near = radius * .34
    arc(c, x, y, near, start, angle, colour, 2)
    if labels[0]:
        c.text(x, y - near - size, labels[0], size, colour, bold=True)
    if labels[1]:
        u, v = point(x, y, radius * .6, start)
        c.text(u + size * .8 + c.measure(labels[1], size) / 2, v + 2,
               labels[1], size, colour)


def regular(one, two, sides):
    """The corners of a regular polygon on the side from one to two. It lies on
    the left as you go along, on the page."""
    x, y = two[0] - one[0], two[1] - one[1]
    heading, length = degrees(atan2(-y, x)), hypot(x, y)
    corners = [one, two]
    while len(corners) < sides:
        heading += 360 / sides
        corners.append(point(*corners[-1], length, heading))
    return corners


# ---- Roots -------------------------------------------------------------

def surd(c, x, y, text, size, colour, bold=False):
    """"√3" or "7√3", or plain words, centred on x."""
    before, root, inside = str(text).partition("√")
    if not root:
        c.text(x, y, text, size, colour, bold=bold)
        return
    front = c.measure(before, size) + size * .1 if before else 0
    wide = max(c.measure(inside, size), size * .5) + size * .24
    tick = size * .85
    left = x - (front + tick + wide) / 2
    if before:
        c.text(left + front / 2, y, before, size, colour, bold=bold)
    c.radical(left + front + tick + wide / 2, y, inside, wide, size * .92,
              colour)


def surd_fraction(c, x, y, top, bottom, size, colour, wide=0):
    """A fraction whose top or bottom may be a root."""
    wide = wide or size * 2.6
    surd(c, x, y - size * .98, top, size, colour)
    c.line(x - wide / 2, y, x + wide / 2, y, colour, max(2, size * .09))
    surd(c, x, y + size * 1.02, bottom, size, colour)
