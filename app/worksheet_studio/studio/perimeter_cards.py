"""Perimeter cards: rectangles, a step, a cut-out and half a circle.

Role: present · Part of: worksheet_studio/teaching_cards

Every edge is drawn at its real size, for the x that the card finds. Green is
one kind of edge and orange is the other. A front has no colours.
"""
from questionbank import perimeter_cards as numbers
from questionbank.perimeter_givens import written

from .angle_kit import Sketch
from .card_ink import BLUE, GREEN, INK, RED
from .card_kit import Moves, moving, result
from .circle_cards import work
from .curve_kit import dashed
from .shape_kit import arc


def side(length):
    return written(*length).replace("-", "−")


def worth(length, x):
    return length[0] * x + length[1]


def edges(s, points, colours=()):
    """Each edge from one point to the next, and back to the start."""
    ends = points[1:] + points[:1]
    for i, (start, end) in enumerate(zip(points, ends)):
        colour = colours[i] if s.answer and i < len(colours) else None
        s.line(start, end, colour, 5 if colour else 3)


def corners(left, top, wide, high):
    return [(left, top), (left + wide, top), (left + wide, top + high),
            (left, top + high)]


# ---- One rectangle -----------------------------------------------------

def rectangle(canvas, answer):
    wide, high, around = numbers.BOX
    many = 2 * (wide[0] + high[0])
    more = 2 * (wide[1] + high[1])
    x = (around - more) // many
    assert many * x + more == around
    s, unit = Sketch(canvas, answer), 14 if answer else 17
    w, h = unit * worth(wide, x), unit * worth(high, x)
    left, top = 300 - w / 2, 168 if answer else 300
    edges(s, corners(left, top, w, h), (GREEN, RED, GREEN, RED))
    s.say((300, top - 25), side(wide), 24, s.one)
    s.say((left - 48, top + h / 2), side(high), 24, s.two)
    if answer:
        s.say((300, top + h + 25), side(wide), 24, s.one)
        s.say((left + w + 48, top + h / 2), side(high), 24, s.two)
    return many, more, x


def actual_width(canvas):
    many, more, x = rectangle(canvas, True)
    wide, high, around = numbers.BOX
    moves = Moves(canvas)
    canvas.text(300, 400, "2(%s) + 2(%s) = %d" % (side(wide), side(high), around),
                24, BLUE, 520, True)
    one = moves.row(454, ["%dx" % many, moving("+ %d" % more), "=", str(around)],
                    25, eq=300)
    two = moves.row(536, ["%dx" % many, "=", str(around), moving("− %d" % more)],
                    25, eq=300)
    moves.carry(one[1], two[3])
    canvas.text(300, 598, "%dx = %d, so x = %d. That is not the width yet." % (
        many, around - more, x), 22, RED, 530, True)
    w, h = worth(wide, x), worth(high, x)
    result(canvas, "Width = %d × %d + %d = %d cm" % (wide[0], x, wide[1], w),
           "%d + %d + %d + %d = %d" % (w, h, w, h, around),
           "Put x back into the side that you want.")


# ---- A step ------------------------------------------------------------

def step_picture(canvas, answer):
    whole, part = numbers.STEP
    s, unit = Sketch(canvas, answer), 21
    wide, first = (unit * worth(length, numbers.STEP_X) for length in (whole, part))
    left, top, high, down = 300 - wide / 2, 180 if answer else 282, 210, 80
    foot, cut, right = top + high, left + first, left + wide
    edges(s, [(left, top), (cut, top), (cut, top + down), (right, top + down),
              (right, foot), (left, foot)], (GREEN, None, RED))
    s.say(((left + cut) / 2, top - 25), side(part), 24, s.one)
    missing = side((whole[0] - part[0], whole[1] - part[1]))
    s.say(((cut + right) / 2, top + down - 25), missing if answer else "?", 24,
          s.asked)
    s.say((300, foot + 26), side(whole), 24)
    if answer:
        dashed(canvas, cut, top + down, cut, foot, INK, 2.2)
        s.line((left, foot), (cut, foot), GREEN, 5)
        s.line((cut, foot), (right, foot), RED, 5)
    return whole, part, missing


def whole_bracket(canvas):
    whole, part, missing = step_picture(canvas, True)
    work(canvas, ("Take the top part away from the whole width.", GREEN), y=464,
         size=22)
    canvas.text(300, 508, "(%s) − (%s)" % (side(whole), side(part)), 27, BLUE, 520,
                True)
    canvas.text(300, 554, "%s − x − %d" % (side(whole), part[1]), 27, RED, 520,
                True)
    canvas.text(300, 603, "The minus goes to both parts of the bracket.", 21, INK,
                520)
    assert part[0] == 1 and part[1] > 0
    result(canvas, "Missing length = %s" % missing,
           "%s + %s = %s" % (side(part), missing, side(whole)),
           "Take away the whole bracket.")


# ---- A cut-out ---------------------------------------------------------

def notch_picture(canvas, answer):
    (one, gap, two), high, around = numbers.CUT_OUT
    wide = one + gap + two
    x = (around - 2 * (wide + high)) // 2
    s, unit = Sketch(canvas, answer), 17
    left, top = 300 - unit * wide / 2, 178 if answer else 276
    foot, floor = top + unit * high, top + unit * x
    a, b, right = left + unit * one, left + unit * (one + gap), left + unit * wide
    edges(s, [(left, top), (a, top), (a, floor), (b, floor), (b, top),
              (right, top), (right, foot), (left, foot)],
          (GREEN, RED, GREEN, RED, GREEN, None, GREEN))
    for start, end, long in ((left, a, one), (b, right, two)):
        s.say(((start + end) / 2, top - 24), long, 23, s.one)
    s.say((300, foot + 26), wide, 23, s.one)
    s.say((left - 28, (top + foot) / 2), high, 23)
    s.say((a + 22, (top + floor) / 2), "x", 24, s.asked)
    if answer:
        s.say((b - 22, (top + floor) / 2), "x", 24, s.asked)
        s.say((300, floor + 25), gap, 23, GREEN)
        s.say((right + 28, (top + foot) / 2), high, 23)
    return x


def notch(canvas):
    x = notch_picture(canvas, True)
    (one, gap, two), high, around = numbers.CUT_OUT
    wide = one + gap + two
    known = 2 * (wide + high)
    canvas.text(300, 468, "The gap is %d − %d − %d = %d." % (wide, one, two, gap), 22,
                GREEN, 520, True)
    canvas.text(300, 512, "%d + x + %d + x + %d + %d + %d + %d = %d" % (
        one, gap, two, high, wide, high, around), 24, BLUE, 530, True)
    canvas.text(300, 557, "%d + 2x = %d" % (known, around), 25, BLUE, 520, True)
    canvas.text(300, 603, "2x = %d − %d = %d" % (around, known, around - known), 25,
                BLUE, 520, True)
    result(canvas, "x = %d ÷ 2 = %d cm" % (around - known, x),
           "%d + %d + %d = %d" % (known, x, x, around),
           "Trace round the outside, and add every edge.")


# ---- Two rectangles ----------------------------------------------------

def equal_values():
    """(how many x, how many more) for each perimeter, and then x."""
    sums = [(2 * wide[0], 2 * (wide[1] + high)) for wide, high in numbers.EQUAL]
    (a, b), (c, d) = sums
    x = (d - b) // (a - c)
    assert a * x + b == c * x + d
    return sums, x


def equal_picture(canvas, answer):
    s, unit = Sketch(canvas, answer), 12
    _, x = equal_values()
    middle, lefts = 246 if answer else 390, (40, 350)
    for left, (wide, high), colour in zip(lefts, numbers.EQUAL, (GREEN, RED)):
        w, h = unit * worth(wide, x), unit * high
        edges(s, corners(left, middle - h / 2, w, h), [colour] * 4)
        ink = colour if answer else None
        s.say((left + w / 2, middle - h / 2 - 25), side(wide), 24, ink)
        s.say((left + w + 20, middle), high, 23, ink)


def equal_edges(canvas):
    equal_picture(canvas, True)
    ((a, b), (c, d)), x = equal_values()
    for at, (wide, high), colour in zip((154, 446), numbers.EQUAL, (GREEN, RED)):
        canvas.text(at, 354, "2(%s + %d)" % (side(wide), high), 21, colour, 240,
                    True)
    moves = Moves(canvas)
    one = moves.row(412, ["%dx" % a, moving("+ %d" % b), "=", moving("%dx" % c),
                          "+ %d" % d], 25, eq=300)
    two = moves.row(510, ["%dx" % a, moving("− %dx" % c), "=", str(d),
                          moving("− %d" % b)], 25, eq=300)
    moves.carry(one[1], two[4])
    moves.carry(one[3], two[1])
    canvas.text(300, 590, "%dx = %d, so x = %d" % (a - c, d - b, x), 26, BLUE, 520,
                True)
    total = a * x + b
    sums = ["2 × (%d + %d)" % (worth(wide, x), high)
            for wide, high in numbers.EQUAL]
    result(canvas, "x = %d,  perimeter = %d cm" % (x, total),
           "%s = %s" % tuple(sums),
           "Equal perimeters, so put = between them.")


# ---- Half a circle -----------------------------------------------------

def cap(s, y, radius):
    """The curve, its centre and one radius going up."""
    arc(s.canvas, 300, y, radius, 0, 180, s.one, 5 if s.answer else 3)
    s.canvas.circle(300, y, 4, s.ink, s.ink)
    s.line((300, y), (300, y - radius), None, 2)
    s.say((324, y - radius * .5), "%dx" % numbers.RADIUS, 23)


def semi_picture(canvas, answer):
    s, radius, y = Sketch(canvas, answer), 150, 350 if answer else 470
    cap(s, y, radius)
    s.line((300 - radius, y), (300 + radius, y), s.two, 5 if answer else 3)
    if answer:
        k = numbers.RADIUS
        s.say((300, y - radius - 26), "%dπx" % k, 25, GREEN)
        s.say((300, y + 28), "%dx" % (2 * k), 25, RED)


def semi(canvas):
    semi_picture(canvas, True)
    k = numbers.RADIUS
    for y, words, colour in (
            (434, "Whole circle: 2 × π × %dx = %dπx" % (k, 2 * k), INK),
            (482, "Half of it: %dπx" % k, GREEN),
            (530, "Straight edge: two radii, %dx" % (2 * k), RED)):
        canvas.text(300, y, words, 24, colour, 520, True)
    canvas.text(300, 588, "Leave out the %dx and the shape is still open." % (
        2 * k), 21, INK, 520)
    result(canvas, "Perimeter = %dπx + %dx" % (k, 2 * k),
           "You can also write it as %dx(π + 2)." % k,
           "One curve and one straight edge")


def joined_picture(canvas, answer):
    straight, plain, curved = numbers.JOINED
    x = curved // numbers.RADIUS
    assert numbers.RADIUS * x == curved and 2 * (straight + curved) == plain
    s, unit = Sketch(canvas, answer), 12.4 if answer else 15
    radius, high = unit * curved, unit * straight
    y = 290 if answer else 350
    cap(s, y, radius)
    left, right, foot = 300 - radius, 300 + radius, y + high
    for start, end in (((left, y), (left, foot)), ((left, foot), (right, foot)),
                       ((right, foot), (right, y))):
        s.line(start, end, s.two, 5 if answer else 3)
    dashed(canvas, left, y, right, y, s.pale, 2.4)
    s.say((left - 27, y + high / 2), straight, 23, s.two)
    if answer:
        k = numbers.RADIUS
        s.say((right + 27, y + high / 2), straight, 23, RED)
        s.say((300, y - radius - 25), "%dπx" % k, 24, GREEN)
        s.say((300, foot - 23), "%dx" % (2 * k), 24, RED)
        s.say((300, y + 26), "inside", 19, INK)
    return x


def joined(canvas):
    x = joined_picture(canvas, True)
    straight, plain, curved = numbers.JOINED
    k = numbers.RADIUS
    for y, words, colour in (
            (470, "%dπx + %dx + %d + %d = %d + %dπ" % (
                k, 2 * k, straight, straight, plain, curved), BLUE),
            (516, "%dπx + %dx = %d + %dπ" % (
                k, 2 * k, plain - 2 * straight, curved), BLUE),
            (562, "%dx(π + 2) = %d(π + 2)" % (k, curved), RED),
            (606, "Or divide by %dπ + %d. That gives %d too." % (
                k, 2 * k, x), INK)):
        canvas.text(300, y, words, 24, colour, 520, True)
    result(canvas, "x = %d ÷ %d = %d cm" % (curved, k, x),
           "%dπ + %d + %d + %d = %d + %dπ" % (
               curved, 2 * curved, straight, straight, plain, curved),
           "Trace the outside. The dashed line is not on it.")


FRONTS = {
    "actual_width": lambda c: rectangle(c, False),
    "whole_bracket": lambda c: step_picture(c, False),
    "notch": lambda c: notch_picture(c, False),
    "equal_edges": lambda c: equal_picture(c, False),
    "semi": lambda c: semi_picture(c, False),
    "joined": lambda c: joined_picture(c, False),
}
BACKS = {
    "actual_width": ("Put x back in", actual_width),
    "whole_bracket": ("Whole width take away top", whole_bracket),
    "notch": ("Down and back up", notch),
    "equal_edges": ("One expression for each", equal_edges),
    "semi": ("The curve and the straight edge", semi),
    "joined": ("Trace the outside only", joined),
}
SECOND = {}
