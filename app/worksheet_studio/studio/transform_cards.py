"""Transformations cards: slides, folds, turns, enlargements and two at once.

Role: present · Part of: worksheet_studio/teaching_cards

Each picture is drawn twice from the same numbers: only what is given, then
the same grid with the reason on it. Every image is worked out from its shape
by questionbank/transform_work.py.
"""
from math import pi, sin

from questionbank import transform_cards as numbers
from questionbank import transform_work as work

from .card_ink import BLUE, GREEN, INK, RED
from .card_kit import question_page, result
from .curve_kit import minus
from .chart_kit import pointer
from .grid_kit import Grid, column, turned


def say(canvas, words, y=600, size=24, x=300, colour=RED):
    canvas.text(x, y, words, size, colour, 520, True)


def named(p):
    """(2, −1)"""
    return "(%s, %s)" % (work.num(p[0]), work.num(p[1]))


# ---- Moves -------------------------------------------------------------

def slide_picture(canvas, answer):
    g, (shape, by) = Grid(canvas, answer), numbers.SLIDE
    image = work.slide(shape, by)
    if answer:
        for p, q in zip(shape, image):
            g.journey(p, q)
        g.shape(image, "A′", g.image, (4, 22))
    g.shape(shape, "A")
    return image


def slide(canvas):
    image = slide_picture(canvas, True)
    across, up = numbers.SLIDE[1]
    say(canvas, "%d right and %d up is" % (across, up), x=262)
    column(canvas, 440, 599, across, up)
    result(canvas, "A′ = %s" % named(image[0]),
           "The bottom side is still 3 squares long.",
           "Every corner gets the same arrow.")


def hinge_picture(canvas, answer):
    g, (shape, line) = Grid(canvas, answer), numbers.HINGE
    image = work.flip(shape, line)
    g.mirror((0, -g.high), (0, g.high))
    if answer:
        g.shape(image, "A′", g.image, (20, 14))
        g.link(shape[0], image[0])
        g.right((0, shape[0][1]), (1, 0), (0, 1))
        for x in (-2.5, 2.5):
            g.say((x, -.45), "5", 21)
    g.shape(shape, "A", away=(-20, 14))
    for p, name, away in zip(shape[1:], "BC", ((18, 18), (18, -14))):
        g.dot(p, name, g.ink, away)
    return image


def hinge(canvas):
    image = hinge_picture(canvas, True)
    say(canvas, "A was 5 from the fold. A′ is 5 from it too.", size=22)
    result(canvas, "B and C do not move", "A lands at %s." % named(image[0]),
           "A point on the mirror line stays where it is.")


def fold_picture(canvas, answer):
    g, (shape, line) = Grid(canvas, answer), numbers.FOLD
    image, at = work.flip(shape, line), line[1]
    g.mirror((at, -g.high), (at, g.high), "x = %d" % at, (at + 1.35, 4.45))
    if answer:
        g.shape(image, "A′", g.image, (20, -14))
        low = shape[2][1]
        g.link(shape[2], image[2])
        g.right((at, low), (1, 0), (0, 1))
        for x in (at - 2.5, at + 2.5):
            g.say((x, low - .55), "5", 21)
    g.shape(shape, "A", away=(-18, -14))
    return image


def fold(canvas):
    image = fold_picture(canvas, True)
    say(canvas, "5 to the mirror, then 5 more", size=23)
    result(canvas, "A′ = %s" % named(image[0]),
           "− 4 and 6 are both 5 away from 1.",
           "Count from the mirror, not from the y-axis.")


def hidden_picture(canvas, answer):
    g, (a, b) = Grid(canvas, answer), numbers.HIDDEN
    if answer:
        half = work.middle(a, b)
        assert work.reflect(a, "y = x") == b
        g.mirror((-5, -5), (5, 5), "y = x", (5.3, 3.7))
        g.link(a, b)
        g.right(half, (.7, .7), (.7, -.7))
        g.dot(half, named(half), g.ink, (48, 1), 18)
    g.dot(a, "A", away=(-20, -6))
    g.dot(b, "A′", g.image, (22, 6))


def hidden_fold(canvas):
    hidden_picture(canvas, True)
    say(canvas, "Join A to A′. Find halfway. Turn 90°.", size=22)
    result(canvas, "y = x", "Swap the coordinates: ( − 2, 4 ) and ( 4, − 2 )",
           "The mirror is halfway, at right angles.")


# ---- Turns -------------------------------------------------------------

def trace_picture(canvas, answer):
    g, (shape, pin) = Grid(canvas, answer), numbers.TRACE
    image = work.spin(shape, pin, 3)
    if answer:
        g.ghost([turned(p, pin, -45) for p in shape])
        g.shape(image, "A′", g.image, (-20, 10))
        for angle, colour in ((90, g.given), (45, g.grey), (0, g.image)):
            g.journey(pin, turned((1.9, 0), pin, angle), colour, 3)
        g.swing(pin, 80, -70, 47)
        g.say((.95, 2.15), "90°")
    g.shape(shape, "A", away=(20, 14))
    g.pin(pin)
    return image


def trace_arrow(canvas):
    image = trace_picture(canvas, True)
    say(canvas, "Draw an arrow up. Turn until it points right.", size=22)
    result(canvas, "A′ = %s" % named(image[0]), "A is still 4 squares from O.",
           "Hold the tracing paper still at O.")


def turn_picture(canvas, answer):
    g, (shape, pin) = Grid(canvas, answer), numbers.TURN
    image = work.spin(shape, pin, 3)
    if answer:
        g.link(pin, shape[0])
        g.link(pin, image[0])
        g.shape(image, "A′", g.image, (18, 18))
        g.swing(pin, 80, -70, 32)
        g.say((-.85, .35), "90°", 18)
    g.shape(shape, "A", away=(4, -21))
    g.pin(pin, away=(-18, 14))
    return image


def turn_pin(canvas):
    image = turn_picture(canvas, True)
    say(canvas, "4 up from O becomes 4 right of O", size=23)
    result(canvas, "A′ = %s" % named(image[0]), "A and A′ are both 4 from O.",
           "Measure from O, not from the origin.")


def joins_picture(canvas, answer):
    g = Grid(canvas, answer)
    (a, a2), (b, b2) = numbers.JOINS
    for one, two, colour in ((a, b, g.given), (a2, b2, g.image)):
        canvas.line(*g.at(one), *g.at(two), colour, 3.6)
    if answer:
        pin = (-1, 1)
        assert work.turn(a, pin, 1) == a2 and work.turn(b, pin, 1) == b2
        g.link(a, a2)
        g.link(b, b2)
        g.mirror((-7, 1), (7, 1))
        g.mirror((-1, -5), (-1, 5))
        g.right(work.middle(a, a2), (1, 0), (0, 1))
        g.right(work.middle(b, b2), (1, 0), (0, 1))
        g.pin(pin, away=(-17, 17))
    for p, name, colour, away in (
            (a, "A", g.given, (19, 6)), (a2, "A′", g.image, (22, 0)),
            (b, "B", g.given, (18, 2)), (b2, "B′", g.image, (-22, 0))):
        g.dot(p, name, colour, away)


def two_joins(canvas):
    joins_picture(canvas, True)
    say(canvas, "Halfway along each join, at 90° to it", size=22)
    result(canvas, "The centre is ( − 1, 1 )", "Both pairs turn 90° anticlockwise.",
           "O is the same distance from A and from A′.")


def half_picture(canvas, answer):
    g, (a, b) = Grid(canvas, answer), numbers.HALF
    if answer:
        g.link(a, b)
        g.pin(work.middle(a, b), away=(14, -18))
    g.dot(a, "A", away=(-18, -10))
    g.dot(b, "A′", g.image, (22, 10))
    return work.middle(a, b)


def half_pin(canvas):
    centre = half_picture(canvas, True)
    say(canvas, "9 right and 5 down. Halve both.", 582, 23)
    say(canvas, "4.5 right and 2.5 down from A", 620, 21, colour=BLUE)
    result(canvas, "The centre is %s" % named(centre),
           "It is allowed to be between the grid lines.",
           "After a half turn, O is exactly halfway.")


# ---- Enlargements ------------------------------------------------------

def scale_picture(canvas, answer, factor):
    g, (shape, pin) = Grid(canvas, answer, 8, 31), numbers.SCALE
    image = work.grow(shape, pin, factor)
    if answer:
        for p, q in zip(shape[1:], image[1:]):
            g.link(pin if factor > 0 else p, q)
        g.shape(image, "A′", g.image,
                (-20, -10) if factor > 0 else (-20, 12))
        g.journey(pin, image[0], g.image)
        g.journey(pin, shape[0], g.given, 3.4)
    g.shape(shape, "A", away=(17, -12))
    # The same on every front, so that it does not say which way to go.
    g.pin(pin, away=(4, 21) if answer and factor < 0 else (-4, -20))
    return image


def twice(canvas):
    image = scale_picture(canvas, True, 2)
    say(canvas, "O to A is 2 right and 2 up. Double it.", 582, 22)
    say(canvas, "4 right and 4 up, starting from O", 620, 21, colour=BLUE)
    result(canvas, "A′ = %s" % named(image[0]), "The height was 4. Now it is 8.",
           "Start at O every time.")


def reverse_ray(canvas):
    image = scale_picture(canvas, True, -2)
    say(canvas, "2 right and 2 up, times − 2", 582, 22)
    say(canvas, "4 left and 4 down, starting from O", 620, 21, colour=BLUE)
    result(canvas, "A′ = %s" % named(image[0]), "The height was 4. Now it is 8.",
           "The minus sends it to the other side of O.")


def reverse_half(canvas):
    image = scale_picture(canvas, True, numbers.FACTORS[2])
    say(canvas, "2 right and 2 up, times − 1/2", 582, 22)
    say(canvas, "1 left and 1 down, starting from O", 620, 21, colour=BLUE)
    result(canvas, "A′ = %s" % named(image[0]), "The height was 4. Now it is 2.",
           "The other side of O, and half as far")


def extend_picture(canvas, answer):
    g, (shape, pin, factor) = Grid(canvas, answer, 8, 31), numbers.EXTEND
    image = work.grow(shape, pin, factor)
    if answer:
        for q in image[:2]:
            g.link(pin, q, g.glass, 2.6)
        g.pin(pin, away=(-4, -20))
    for corners, colour, dash in ((shape, g.given, ""), (image, g.image, "′")):
        g.shape(corners, "A" + dash, colour, (0, -21))
        g.dot(corners[1], "B" + dash, colour, (0, 22))
    return image


def extend(canvas):
    extend_picture(canvas, True)
    say(canvas, "A′ back through A, and B′ back through B", 582, 22)
    say(canvas, "AB is 2, A′B′ is 6, and 6 ÷ 2 = 3", 620, 21, colour=BLUE)
    result(canvas, "Centre ( − 6, 0 ),  scale factor 3",
           "O to A: 3 right, 1 up.   O to A′: 9 right, 3 up.",
           "The lines meet at the centre.")


# ---- Two at once -------------------------------------------------------

def order_front(canvas):
    Grid(canvas, False).dot(numbers.ORDER[0], "P")


def order(canvas):
    (x, _), (by, _) = numbers.ORDER
    for y, name, first, last, words in (
            (270, "Move, then reflect", x + by, -(x + by),
             ("+ 3", "reflect")),
            (490, "Reflect, then move", -x, -x + by, ("reflect", "+ 3"))):
        at = lambda value, y=y: (300 + value * 38, y)
        canvas.text(300, y - 118, name, 22, BLUE, 400, True)
        canvas.line(*at(-6.4), *at(6.4), BLUE, 2.4)
        for value in range(-6, 7):
            here, high = at(value)
            tall = 11 if value == 0 else 6
            canvas.line(here, high - tall, here, high + tall, BLUE, 2)
            if value not in (x, first, last):
                canvas.text(here, high + 27, minus(value), 15, INK, 30)
        for start, end, word, colour in (
                (x, first, words[0], "5f7681"),
                (first, last, words[1], RED)):
            lift = 26 if abs(end - start) == 3 else 60
            path = [(at(start + (end - start) * i / 60)[0],
                     y - 12 - lift * sin(pi * i / 60)) for i in range(61)]
            canvas.path(path[:-5], colour, 3)
            pointer(canvas, *path[-6], *path[-1], colour, 3)
            middle = at((start + end) / 2)[0]
            canvas.text(middle, y - 27 - lift, word, 17, colour, 100, True)
        for value, colour in ((x, GREEN), (first, "5f7681"), (last, RED)):
            canvas.circle(*at(value), 6, colour, colour)
            canvas.text(at(value)[0], y + 28, minus(value), 21, colour, 40, True)
    canvas.text(300, 594, "Only x changes. y is 2 all the way through.", 20, INK,
                500)
    result(canvas, "Yes.   ( − 5, 2 )   or   ( 1, 2 )",
           "Follow the first instruction first.",
           "The same two moves end in two places.")


def gap_picture(canvas, answer):
    g, (a, left, right) = Grid(canvas, answer), numbers.GAP
    for x in (left, right):
        g.mirror((x, -g.high), (x, g.high), "x = %d" % x, (x + 1.35, 4.45))
    b = work.reflect(a, ("x", left))
    c = work.reflect(b, ("x", right))
    if answer:
        g.journey(a, b)
        g.journey(b, c, g.image)
        g.dot(b, "A′", g.grey, (2, -21))
        g.dot(c, "A″", g.image, (4, -21))
        g.journey((left, -1.5), (right, -1.5), g.glass, 3)
        g.say((-1.45, -2.1), "%d apart" % (right - left), 19, g.glass)
        g.journey((a[0], -3.4), (c[0], -3.4), g.image, 3)
        g.say((-1.45, -4.05), "%d right" % (c[0] - a[0]), 20)
    g.dot(a, "A")
    return c[0] - a[0], right - left


def mirror_gap(canvas):
    by, gap = gap_picture(canvas, True)
    assert by == 2 * gap
    say(canvas, "2 × %d = %d" % (gap, by), size=25)
    result(canvas, "Translation %d right" % by, "x goes from − 5 to − 1 to 5.",
           "Twice the gap, from the first mirror to the second")


def meet_picture(canvas, answer):
    g, (a, x, y) = Grid(canvas, answer), numbers.MEET
    g.mirror((x, -g.high), (x, g.high), "x = %d" % x, (x - 1.4, -4.45))
    g.mirror((-g.span, y), (g.span, y), "y = %d" % y, (5.9, y + .55))
    b = work.reflect(a, ("x", x))
    c = work.reflect(b, ("y", y))
    if answer:
        assert work.turn(a, (x, y), 2) == c
        g.journey(a, b)
        g.journey(b, c)
        g.link(a, c, g.image, 2.6)
        g.right((x, y), (1, 0), (0, 1))
        g.dot(b, "A′", g.grey, (20, -14))
        g.dot(c, "A″", g.image, (22, 12))
        g.pin((x, y), away=(-17, 18))
    g.dot(a, "A", away=(-17, -12))


def meet(canvas):
    meet_picture(canvas, True)
    say(canvas, "A and A″ are opposite each other across O.", size=22)
    result(canvas, "Rotation of 180° about ( − 3, 1 )",
           "Halfway from ( − 5, 3 ) to ( − 1, − 1 )",
           "These mirrors meet at 90°.")


def undo_picture(canvas, answer):
    g, (start, by, factor) = Grid(canvas, answer), numbers.UNDO
    between = work.add(start, by)
    end = work.stretch(between, (0, 0), factor)
    if answer:
        g.link((0, 0), between)
        g.journey(end, between, g.image, 3)
        g.journey(between, start, g.given, 3)
        g.say((5.6, 2.7), "halve", 19)
        g.say((1.4, 2.55), "5 left", 19, g.given)
        g.dot(between, "P′", g.grey, (16, 18))
        g.dot(start, "P", away=(-4, -21))
    g.dot(end, "P″", g.ink if not answer else g.image, (2, -20))


def last_first(canvas):
    undo_picture(canvas, True)
    say(canvas, "Halve ( 6, 4 ) to get ( 3, 2 ).", 582, 22)
    say(canvas, "Then 5 left to get ( − 2, 2 ).", 620, 22, colour=GREEN)
    result(canvas, "P = ( − 2, 2 )",
           "Check: 5 right is ( 3, 2 ), and doubled is ( 6, 4 ).",
           "Undo the last move first.")


def pass_picture(canvas, answer):
    g, (shape, pin, by) = Grid(canvas, answer), numbers.PASS
    middle = work.spin(shape, pin, 3)
    end = work.slide(middle, by)
    if answer:
        g.ghost(middle)
        g.dot(middle[0], "A′", g.grey, (-19, -8))
        start = g.direction(pin, shape[0])
        g.swing(pin, start - 6, -78, 74, colour=g.grey)
        g.journey(middle[0], end[0], g.image, 3)
        g.shape(end, "A″", g.image, (-22, 10))
    g.shape(shape, "A")
    g.pin(pin)
    return middle, end


def pass_on(canvas):
    middle, end = pass_picture(canvas, True)
    say(canvas, "Turn first:  A′ = %s" % named(middle[0]), 582, 22, colour=BLUE)
    say(canvas, "Then 2 right and 6 down from there", 620, 22)
    result(canvas, "A″ = %s" % named(end[0]),
           "The other corners are %s and %s." % tuple(map(named, end[1:])),
           "The second move starts from the dashed triangle.")


# ---- The fronts --------------------------------------------------------

def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])


def given(picture, *rest):
    return lambda canvas: picture(canvas, False, *rest)


FRONTS = {
    "slide": given(slide_picture), "hinge": given(hinge_picture),
    "fold": given(fold_picture), "hidden_fold": given(hidden_picture),
    "trace_arrow": given(trace_picture), "turn_pin": given(turn_picture),
    "two_joins": given(joins_picture), "half_pin": given(half_picture),
    "extend": given(extend_picture), "order": order_front,
    "mirror_gap": given(gap_picture), "mirrors_meet": given(meet_picture),
    "last_first": given(undo_picture), "pass_on": given(pass_picture),
    **{key: given(scale_picture, factor) for key, factor in zip(
        ("twice", "reverse_ray", "reverse_half"), numbers.FACTORS)},
}
BACKS = {
    "slide": ("The same arrow three times", slide),
    "hinge": ("Fold along BC", hinge),
    "fold": ("Count from the mirror", fold),
    "hidden_fold": ("Halfway, at right angles", hidden_fold),
    "trace_arrow": ("Trace an arrow as well", trace_arrow),
    "turn_pin": ("Keep the pin at O", turn_pin),
    "two_joins": ("Where two lines meet", two_joins),
    "half_pin": ("Exactly halfway", half_pin),
    "twice": ("Start at O every time", twice),
    "extend": ("Follow the lines back", extend),
    "reverse_ray": ("Out of the other side", reverse_ray),
    "reverse_half": ("Other side, half as far", reverse_half),
    "order": ("Watch the x-coordinate", order),
    "mirror_gap": ("Twice the gap", mirror_gap),
    "mirrors_meet": ("The mirrors meet at the pin", meet),
    "last_first": ("Undo the last one first", last_first),
    "pass_on": ("Move the dashed one next", pass_on),
}
SECOND = {}
