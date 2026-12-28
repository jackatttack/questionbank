"""Similar lengths cards: there and back, corners, parallel and crossing lines.

Role: present · Part of: worksheet_studio/teaching_cards

Every side is drawn at its real size, and each picture is drawn twice from the
same numbers. Sides that match have one colour on a back. A front has none.
"""
from math import atan2, degrees, dist, hypot

from questionbank import similar_cards as numbers

from .angle_kit import Sketch
from .card_ink import GREEN, INK, RED
from .card_kit import result
from .chart_kit import pointer
from .circle_cards import work
from .shape_kit import arc, right_angle


def direction(start, end):
    return degrees(atan2(start[1] - end[1], end[0] - start[0])) % 360


def swing(corner, one, two):
    """Where an arc starts, and how far it turns, from one line to another."""
    start = direction(corner, one)
    return start, (direction(corner, two) - start + 180) % 360 - 180


def plain(value):
    return "%g" % value


class Shape(Sketch):
    """Named points, and words beside the lines that join them."""

    def __init__(self, canvas, answer, **points):
        super().__init__(canvas, answer)
        self.points = points

    def side(self, names, colour=None, width=3):
        self.line(*(self.points[name] for name in names), colour, width)

    def out(self, names, inside, far):
        """The step of this length away from a line, on the side away from
        a point."""
        (x, y), (u, v) = (self.points[name] for name in names)
        long = hypot(u - x, v - y)
        step = (v - y) / long * far, -(u - x) / long * far
        middle = (x + u) / 2, (y + v) / 2
        return max((step, (-step[0], -step[1])), key=lambda way: dist(
            (middle[0] + way[0], middle[1] + way[1]), self.points[inside]))

    def beside(self, names, words, inside, far=22, colour=None, size=22):
        (x, y), (u, v) = (self.points[name] for name in names)
        a, b = self.out(names, inside, far)
        self.say(((x + u) / 2 + a, (y + v) / 2 + b), words, size, colour)

    def reach(self, names, words, inside, colour, far=46):
        """A bracket along a whole side, with its length."""
        a, b = self.out(names, inside, far)
        ends = [(x + a, y + b) for x, y in (self.points[n] for n in names)]
        self.line(*ends, colour, 2.4)
        for x, y in ends:
            self.line((x, y), (x - a * .22, y - b * .22), colour, 2.4)
        self.beside(names, words, inside, far + 18 + 6 * len(words), colour, 23)

    def letters(self, **away):
        for name, (right, down) in away.items():
            x, y = self.points[name]
            self.say((x + right, y + down), name, 19)

    def level(self, names, at=.5):
        """The arrow that says a line is parallel."""
        (x, y), (u, v) = (self.points[name] for name in names)
        self.head((x + (u - x) * at, y + (v - y) * at), 0)


# ---- Two shapes --------------------------------------------------------

def rectangles(canvas, answer):
    small, large, tall = numbers.BOXES
    factor, unit, middle = large / small, 8.6, 330 if answer else 404
    s = Sketch(canvas, answer)
    for left, wide, high, side in (
            (80, small, tall / factor, plain(tall / factor) if answer else "x"),
            (288, large, tall, plain(tall))):
        top, foot = middle - unit * high / 2, middle + unit * high / 2
        right = left + unit * wide
        for x in (left, right):
            s.line((x, top), (x, foot), s.two)
        for y in (top, foot):
            s.line((left, y), (right, y), s.one)
        s.say(((left + right) / 2, foot + 25), plain(wide), 23, s.one)
        s.say((left - 23, middle), side, 23,
              s.asked if left < 100 else s.two)
    return factor


def there_back(canvas):
    factor = rectangles(canvas, True)
    small, large, tall = numbers.BOXES
    for start, end, y, sign, colour in (
            (132, 417, 196, "×", GREEN), (417, 132, 478, "÷", RED)):
        pointer(canvas, start, y, end, y, colour)
        canvas.text(275, y - 25, "%s %s" % (sign, plain(factor)), 25, colour,
                    bold=True)
    work(canvas, ("Small to large: %d ÷ %d = %s" % (large, small, plain(factor)),
                  GREEN), "x is on the small one, so go back.", y=556, size=23)
    x = tall / factor
    result(canvas, "x = %d ÷ %s = %s cm" % (tall, plain(factor), plain(x)),
           "%s × %s = %d" % (plain(x), plain(factor), tall),
           "Multiply to go to the large one. Divide to come back.")


def turned(canvas, answer):
    """Both have a right angle at the bottom left. The marked angle is along
    the bottom of the small one, and at the top of the large one."""
    along, up, short = numbers.TURNED
    factor, unit = up / along, 8.2
    top = 156 if answer else 232
    foot = top + unit * up
    level = top + unit * up * .62
    s = Shape(canvas, answer, A=(84, level), B=(84 + unit * along, level),
              C=(84, level - unit * short), P=(366, foot), Q=(366, top),
              R=(366 + unit * short * factor, foot))
    for names in ("BC", "QR"):
        s.side(names)
    for corner, end, other, words in (("A", "B", "C", plain(short)),
                                      ("P", "Q", "R", plain(short * factor)
                                       if answer else "x")):
        s.side(corner + end, s.one, 3.4)
        s.side(corner + other, s.two, 3.4)
        right_angle(canvas, *(s.points[n] for n in (corner, end, other)),
                    s.pale, 16)
        s.beside(corner + end, plain(along if corner == "A" else up), other, 24,
                 s.one, 23)
        s.beside(corner + other, words, end, 24,
                 s.two if corner == "A" else s.asked, 23)
        arc(canvas, *s.points[end], 46, *swing(*(
            s.points[n] for n in (end, corner, other))), s.ink, 3.4)
    return s, factor


def angle_pair(canvas):
    s, factor = turned(canvas, True)
    along, up, short = numbers.TURNED
    y = s.points["A"][1] + 98
    pointer(canvas, 96, y, 296, y, GREEN)
    canvas.text(196, y - 25, "× %s" % plain(factor), 25, GREEN, bold=True)
    work(canvas, ("%d and %d both join the right angle to the mark." % (
        along, up), GREEN), "%d ÷ %d = %s" % (up, along, plain(factor)), y=536,
        size=22)
    canvas.text(300, 612, "%d and x are the other two short sides." % short, 21,
                RED, 520, True)
    result(canvas, "x = %d × %s = %s cm" % (short, plain(factor),
                                            plain(short * factor)),
           "Turn one of them over and they line up.",
           "Sides match when they join matching corners.")


# ---- Parallel lines ----------------------------------------------------

def triangle(canvas, answer):
    """A triangle with DE across it. Two sides are to scale, from the top."""
    top, rest, right = numbers.CUT
    factor = (top + rest) / top
    unit, high = 9.6, 250
    y = 172 if answer else 236
    left = unit * (top + rest)
    far = unit * right * factor
    ax = 318
    a = (ax, y)
    b = (ax - (left ** 2 - high ** 2) ** .5, y + high)
    c = (ax + (far ** 2 - high ** 2) ** .5, y + high)
    part = lambda end: tuple(p + (q - p) / factor for p, q in zip(a, end))
    s = Shape(canvas, answer, A=a, B=b, C=c, D=part(b), E=part(c))
    for names in ("BC", "DE"):
        s.side(names)
        s.level(names, .56)
    s.side("AB", s.one, 4 if answer else 3)
    s.side("AC", s.two, 4 if answer else 3)
    s.letters(A=(0, -23), B=(-20, 12), C=(20, 12), D=(-19, 0), E=(19, -6))
    s.beside("AD", plain(top), "C", 20)
    s.beside("DB", plain(rest), "C", 24)
    s.beside("AE", plain(right), "B", 23)
    if answer:
        s.reach("AB", plain(top + rest), "C", GREEN)
        s.reach("AC", plain(right * factor), "B", RED)
    return s, factor


def whole(canvas):
    _, factor = triangle(canvas, True)
    top, rest, right = numbers.CUT
    work(canvas, ("AB = %d + %d = %d" % (top, rest, top + rest), GREEN),
         ("%d ÷ %d = %s" % (top + rest, top, plain(factor)), GREEN), y=490)
    canvas.text(300, 570, "Not %d ÷ %d. DB is not a side of either triangle." % (rest, top),
                21, INK, 520)
    canvas.text(300, 612, "AD goes to AB, and AE goes to AC.", 22, RED, 520, True)
    result(canvas, "AC = %d × %s = %s cm" % (
        right, plain(factor), plain(right * factor)),
        "%s ÷ %d = %s as well" % (plain(right * factor), right, plain(factor)),
        "Use all of AB, and not the bottom piece.")


def leftover(canvas):
    s, factor = triangle(canvas, True)
    top, rest, right = numbers.CUT
    long = right * factor
    s.side("EC", INK, 6)
    x, y = (sum(axis) / 2 for axis in zip(s.points["E"], s.points["C"]))
    s.say((x - 32, y + 16), plain(long - right), 22, INK)
    work(canvas, ("%d ÷ %d = %s" % (top + rest, top, plain(factor)), GREEN),
         "AC = %d × %s = %s" % (right, plain(factor), plain(long)), y=500)
    canvas.text(300, 592, "EC starts at E, so take AE away.", 22, INK, 520, True)
    result(canvas, "EC = %s − %d = %s cm" % (plain(long), right,
                                             plain(long - right)),
           "%d + %s = %s" % (right, plain(long - right), plain(long)),
           "Find the whole side first. Then take away the top.")


# ---- Crossing lines ----------------------------------------------------

def crossing(canvas, answer):
    ao, od, bo = numbers.CROSSING
    factor, unit, high = od / ao, 13.6, 108
    x, y = 312, (264 if answer else 344)
    run = lambda long: ((unit * long) ** 2 - high ** 2) ** .5
    a, b = (x - run(ao), y - high), (x + run(bo), y - high)
    over = lambda p: tuple(q + (q - r) * factor for q, r in zip((x, y), p))
    s = Shape(canvas, answer, A=a, B=b, O=(x, y), C=over(b), D=over(a))
    for names in ("AB", "CD"):
        s.side(names)
        s.level(names)
    s.side("AD", s.one, 4 if answer else 3)
    s.side("BC", s.two, 4 if answer else 3)
    s.letters(A=(-20, -4), B=(20, -4), O=(31, 0), C=(-20, 6), D=(20, 6))
    s.beside("AO", plain(ao), "B", 22, s.one)
    s.beside("OD", plain(od), "C", 24, s.one)
    s.beside("BO", plain(bo), "A", 24, s.two)
    s.beside("OC", plain(bo * factor) if answer else "x", "D", 34 if answer else 26, s.asked)
    if answer:
        for one, two in ("AB", "DC"):
            arc(canvas, x, y, 28, *swing((x, y), s.points[one], s.points[two]),
                INK, 3)
    return factor


def cross(canvas):
    factor = crossing(canvas, True)
    ao, od, bo = numbers.CROSSING
    work(canvas, ("A goes through O to D. %d ÷ %d = %s" % (od, ao, plain(factor)),
                  GREEN), "B goes through O to C, so it is × %s too." %
         plain(factor), y=506, size=22)
    canvas.text(300, 592, "The angles at O are equal, and the lines are parallel.",
                20, INK, 520)
    result(canvas, "x = %d × %s = %s cm" % (bo, plain(factor), plain(bo * factor)),
           "%s ÷ %d = %s" % (plain(bo * factor), bo, plain(factor)),
           "The side that matches is on the same line.")


FRONTS = {
    "there_back": lambda c: rectangles(c, False),
    "angle_pair": lambda c: turned(c, False),
    "whole": lambda c: triangle(c, False),
    "leftover": lambda c: triangle(c, False),
    "cross": lambda c: crossing(c, False),
}
BACKS = {
    "there_back": ("Which way are you going?", there_back),
    "angle_pair": ("Match the corners first", angle_pair),
    "whole": ("Both triangles start at A", whole),
    "leftover": ("Take away the top piece", leftover),
    "cross": ("Follow each line through O", cross),
}
SECOND = {}
