"""Angle cards: a straight line, parallel lines, triangles and a rectangle.

Role: present · Part of: worksheet_studio/teaching_cards

Each picture is drawn twice from the same numbers, first with only what is
given and then with the reason on it. Every angle is drawn at its real size.
"""
from math import radians, tan

from questionbank import angle_cards as numbers

from .angle_kit import Sketch, across as slide, meet, plain
from .card_ink import BLUE, GREEN, INK, RED
from .card_kit import Moves, moving, over, result
from .shape_kit import point


def work(canvas, words, y=594, size=26):
    canvas.text(300, y, words, size, RED, 520, True)


# ---- One point ---------------------------------------------------------

def line_picture(canvas, answer, y):
    s, at = Sketch(canvas, answer), (300, y)
    right, left = numbers.ON_A_LINE
    s.line((56, y), (544, y))
    for direction in (right, 180 - left):
        s.ray(at, direction, 244)
    s.sector(at, 0, right, 72, plain(right), s.one, 38, 22)
    s.sector(at, 180 - left, 180, 72, plain(left), s.one, 38, 22)
    x = 180 - left - right
    s.sector(at, right, 180 - left, 72, plain(x) if answer else "x", s.asked, 32,
             24)
    return s, at


def one_total(canvas):
    s, at = line_picture(canvas, True, 424)
    s.sector(at, 180, 360, 46, "180°", INK, 26, 22)
    right, left = numbers.ON_A_LINE
    work(canvas, "180° − %d° − %d° = %d°" % (left, right, 180 - left - right))
    result(canvas, "x = %d°" % (180 - left - right),
           "%d° + %d° + %d° = 180°" % (left, 180 - left - right, right),
           "Angles on a straight line add up to 180°.")


def cross_picture(canvas, answer, y, small, labels, reach=218):
    """Two straight lines. labels are for the two small angles."""
    s, at = Sketch(canvas, answer), (300, y)
    s.line((56, y), (544, y))
    for direction in (small, small + 180):
        s.ray(at, direction, reach)
    for start, words in zip((0, 180), labels):
        s.sector(at, start, start + small, 78, words,
                 s.asked if words == "x" else s.one, 38, 22)
    return s, at


def across(canvas):
    small = numbers.CROSSING
    s, at = cross_picture(canvas, True, 356, small, [plain(small)] * 2)
    for start in (small, small + 180):
        s.sector(at, start, start + 180 - small, 48, plain(180 - small), RED, 30,
                 22)
    work(canvas, "180° − %d° = %d°" % (small, 180 - small), 552)
    work(canvas, "180° − %d° = %d°" % (180 - small, small), 600)
    result(canvas, "x = %d°" % small, "Both share the same %d° neighbour."
           % (180 - small), "Vertically opposite angles are equal.")


# ---- Parallel lines ----------------------------------------------------

def rails(canvas, answer, top, target, whole):
    """One line across two parallel lines. target is "alternate" or "inside".
    whole fills in all eight angles."""
    s, small, drop = Sketch(canvas, answer), numbers.PARALLEL, 138
    upper = 408, top
    lower = slide(upper, small, drop)
    s.parallels(top, top + drop, left=48, right=552)
    s.line(point(*upper, 112, small), point(*lower, 112, small + 180))
    wanted = 0 if target == "alternate" else small
    for corner in (upper, lower):
        for start, end in ((0, small), (small, 180), (180, 180 + small),
                           (180 + small, 360)):
            given = corner == upper and start == 180
            asked = corner == lower and start == wanted
            if not (given or asked or whole and answer):
                continue
            narrow = end - start < 90
            colour = (s.one if narrow else s.two) if answer else (
                s.asked if asked else s.one)
            words = plain(end - start) if given or answer else "x"
            s.sector(corner, start, end, 62 if narrow else 34, words, colour,
                     34 if narrow else 27, 20)
    return s


def families(canvas):
    small = numbers.PARALLEL
    rails(canvas, True, 250, "alternate", True)
    canvas.text(300, 524, "Same colour, same size", 20, BLUE, 400)
    work(canvas, "180° − %d° = %d°" % (small, 180 - small), 584)
    result(canvas, "x = %d°,   and four of each" % small,
           "Three more %d° and four %d°" % (small, 180 - small),
           "Both crossings have the same four angles.")


def inside(canvas):
    small = numbers.PARALLEL
    rails(canvas, True, 250, "inside", False)
    canvas.text(300, 510, "Between the lines, on the same side", 20, BLUE, 460)
    work(canvas, "180° − %d° = %d°" % (small, 180 - small), 578)
    result(canvas, "x = %d°" % (180 - small),
           "%d° + %d° = 180°" % (small, 180 - small),
           "Co-interior angles add up to 180°.")


def tracks_picture(canvas, answer, top):
    s, drop = Sketch(canvas, answer), 190
    s.parallels(top, top + drop)
    for x, angle, colour, name in zip((224, 454), numbers.TRACKS, (s.one, s.two),
                                      "xy"):
        upper = x, top
        lower = slide(upper, angle, drop)
        s.line(point(*upper, 88, angle), point(*lower, 78, angle + 180),
               colour if answer else None, 4 if answer else 3)
        s.sector(upper, 0, angle, 46, plain(angle), colour, 36, 21)
        s.sector(lower, 0, angle, 46, plain(angle) if answer else name,
                 colour if answer else s.asked, 36, 21)


def two_tracks(canvas):
    tracks_picture(canvas, True, 246)
    one, two = numbers.TRACKS
    canvas.text(300, 556, "Follow the green line down, then the red one.", 20,
                BLUE, 500)
    work(canvas, "%d° = %d°        %d° = %d°" % (one, one, two, two), 604, 24)
    result(canvas, "x = %d°     y = %d°" % (one, two),
           "Both are acute, but they are not equal.",
           "Corresponding angles match along one line at a time.")


def together_picture(canvas, answer, top):
    """(2x + 6)° above and (3x + 24)° below, on the same side."""
    s, drop, x = Sketch(canvas, answer), 178, 30
    small, large = (times * x + more for times, more in numbers.TOGETHER)
    assert small + large == 180
    upper = 368, top
    lower = slide(upper, small, drop)
    s.parallels(top, top + drop)
    s.line(point(*upper, 70, small), point(*lower, 62, small + 180))
    for corner, start, end, size, words, colour, at in (
            (upper, 180, 180 + small, small, "( 2x + 6 )°", s.one, 199),
            (lower, small, 180, large, "( 3x + 24 )°", s.two, 158)):
        s.sector(corner, start, end, 44, plain(size) if answer else words, colour,
                 30 if answer else 82, 21, at=None if answer else at)


def sum_first(canvas):
    together_picture(canvas, True, 202)
    c = Moves(canvas, BLUE)
    c.row(462, ["2x + 6", "+", "3x + 24", "=", "180"], size=23, eq=400)
    one = c.row(512, ["5x", moving("+ 30"), "=", "180"], size=23, eq=220)
    two = c.row(600, [moving("5"), "x", "=", "180", moving("− 30")], size=23,
                eq=160, gap=.24)
    c.carry(one[1], two[4])
    c.row(588, ["x", "=", over("150", moving("5"))], size=22, x=452)
    c.label(414, 520, "Move 30 over,", 15, 130)
    c.label(414, 540, "then move the 5", 15, 130)
    result(canvas, "x = 30", "66° + 114° = 180°",
           "Co-interior angles, so they add up to 180°.")


# ---- Triangles ---------------------------------------------------------

def isosceles(canvas, answer, top):
    s, base = Sketch(canvas, answer), (180 - numbers.APEX) / 2
    half = 214
    y = top + half * tan(radians(base))
    tip, left, right = (300, top), (300 - half, y), (300 + half, y)
    for corner in (left, right):
        s.line(tip, corner)
        s.tick(tip, corner)
    s.line(left, right)
    s.sector(tip, 180 + base, 360 - base, 42, plain(numbers.APEX), s.pale, 27, 22)
    s.sector(left, 0, base, 58, plain(base) if answer else "x",
             s.one if answer else s.asked, 33, 22)
    if answer:
        s.sector(right, 180 - base, 180, 58, plain(base), s.one, 33, 22)


def share_base(canvas):
    apex = numbers.APEX
    isosceles(canvas, True, 180)
    canvas.text(300, 428, "Equal sides, so equal angles at the bottom", 20, BLUE,
                500)
    work(canvas, "180° − %d° = %d°" % (apex, 180 - apex), 500)
    canvas.text(300, 546, "is left for two equal angles", 19, INK, 400)
    work(canvas, "%d° ÷ 2 = %d°" % (180 - apex, (180 - apex) // 2), 602)
    base = (180 - apex) // 2
    result(canvas, "x = %d°" % base, "%d° + %d° + %d° = 180°" % (base, base, apex),
           "Take away the top angle, then share what is left.")


def extended(canvas, answer, foot):
    s, (far, top) = Sketch(canvas, answer), numbers.FAR
    last = 180 - far - top
    left, right = (70, foot), (384, foot)
    tip = meet(left, far, right[0] - left[0], last)
    s.line(left, tip)
    s.line(tip, right)
    s.line(left, (548, foot))
    s.sector(left, 0, far, 56, plain(far), s.one, 36, 22)
    s.sector(tip, 180 + far, 360 - last, 48, plain(top), s.one, 32, 22)
    s.sector(right, 0, 180 - last, 52, plain(far + top) if answer else "x",
             s.asked, 38, 23)
    if answer:
        s.sector(right, 180 - last, 180, 38, plain(last), INK, 31, 19)


def outside(canvas):
    """The triangle, then the line. That is how it is taught here."""
    far, top = numbers.FAR
    last = 180 - far - top
    extended(canvas, True, 452)
    for y, name, sum_ in (
            (524, "Triangle", "180° − %d° − %d° = %d°" % (far, top, last)),
            (586, "Line", "180° − %d° = %d°" % (last, 180 - last))):
        canvas.text(100, y, name, 20, BLUE, 120)
        canvas.text(340, y, sum_, 26, RED, 390, True)
    result(canvas, "x = %d°" % (far + top),
           "The two far angles make it too:   %d° + %d° = %d°" % (
               far, top, far + top),
           "180° in the triangle, then 180° on the line.")


# ---- Connected ---------------------------------------------------------

def roof(canvas, answer, foot):
    s, (one, two) = Sketch(canvas, answer), numbers.TOP
    left, right = (116, foot), (468, foot)
    tip = meet(left, one, right[0] - left[0], two)
    s.parallels(tip[1], foot)
    for corner, colour in ((left, s.one), (right, s.two)):
        s.line(tip, corner, colour if answer else None, 4 if answer else 3)
    s.sector(left, 0, one, 52, plain(one), s.one, 36, 21)
    s.sector(right, 180 - two, 180, 52, plain(two), s.two, 36, 21)
    third = 180 - one - two
    s.sector(tip, 180 + one, 360 - two, 60 if answer else 50,
             plain(third) if answer else "x", INK if answer else s.asked, 30, 21)
    if answer:
        s.sector(tip, 180, 180 + one, 46, plain(one), GREEN, 38, 21)
        s.sector(tip, 360 - two, 360, 46, plain(two), RED, 38, 21)


def top_line(canvas):
    one, two = numbers.TOP
    third = 180 - one - two
    roof(canvas, True, 486)
    canvas.text(300, 540, "Alternate angles bring both of them up here.", 20,
                BLUE, 500)
    work(canvas, "180° − %d° − %d° = %d°" % (one, two, third), 598)
    result(canvas, "%d°     x = %d°     %d°" % (one, third, two),
           "%d° + %d° + %d° = 180°" % (one, third, two),
           "All three are on one straight line.")


def bent(canvas, answer, y):
    s, (one, two) = Sketch(canvas, answer), numbers.BEND
    corner = 150, y
    upper, lower = point(*corner, 276, one), point(*corner, 258, -two)
    s.parallels(upper[1], lower[1])
    s.line(upper, corner)
    s.line(lower, corner)
    s.sector(upper, 180, 180 + one, 66, plain(one), s.one, 40, 21)
    s.sector(lower, 180 - two, 180, 66, plain(two), s.two, 40, 21)
    if answer:
        s.added(y)
        s.sector(corner, 0, one, 70, plain(one), s.one, 38, 21)
        s.sector(corner, -two, 0, 70, plain(two), s.two, 38, 21)
    else:
        s.sector(corner, -two, one, 54, "x", s.asked, 28, 24)


def bend(canvas):
    one, two = numbers.BEND
    bent(canvas, True, 330)
    canvas.text(300, 546, "Two pairs of alternate angles", 20, BLUE, 480)
    work(canvas, "%d° + %d° = %d°" % (one, two, one + two), 602)
    result(canvas, "x = %d°" % (one + two), "Reason:   alternate angles are equal",
           "Add a third parallel line through the bend.")


def crossed(canvas, answer, y):
    s, small, half = Sketch(canvas, answer), numbers.DIAGONAL, 210
    high, middle = half * tan(radians(small)), (300, y)
    a, b, c, d = ((300 - half, y - high), (300 + half, y - high),
                  (300 + half, y + high), (300 - half, y + high))
    for one, two in ((a, b), (b, c), (c, d), (d, a), (a, c), (b, d)):
        s.line(one, two)
    for at, name, side in ((a, "A", -20), (b, "B", 20), (c, "C", 20), (d, "D", -20)):
        s.say((at[0] + side, at[1]), name, 18)
    if answer:
        s.line(a, b, GREEN, 4)
        for corner in (a, b):
            s.line(corner, middle, GREEN, 4)
            s.tick(corner, middle, GREEN)
        s.sector(b, 180, 180 + small, 62, plain(small), GREEN, 38, 21)
    s.sector(a, -small, 0, 62, plain(small), s.one, 38, 21)
    s.sector(middle, small, 180 - small, 44,
             plain(180 - 2 * small) if answer else "x", s.asked, 26, 22)
    s.say((300, y + 28), "O", 18)


def half_diagonals(canvas):
    small = numbers.DIAGONAL
    crossed(canvas, True, 326)
    canvas.text(300, 528, "The diagonals are equal and cut each other in half,",
                18, BLUE, 520)
    canvas.text(300, 554, "so OA = OB and triangle AOB is isosceles.", 18, BLUE,
                520)
    work(canvas, "180° − %d° − %d° = %d°" % (small, small, 180 - 2 * small), 606)
    result(canvas, "x = %d°" % (180 - 2 * small),
           "%d° + %d° + %d° = 180°" % (small, small, 180 - 2 * small),
           "This needs a rectangle, not just any parallelogram.")


def equate(canvas):
    size = 69
    cross_picture(canvas, True, 270, size, [plain(size)] * 2, reach=136)
    c = Moves(canvas, BLUE)
    one = c.row(446, [moving("3x"), "+ 6", "=", "4x", moving("− 15")], size=25,
                eq=300)
    two = c.row(544, ["6", moving("+ 15"), "=", "4x", moving("− 3x")], size=25,
                eq=300)
    c.carry(one[0], two[4])
    c.carry(one[4], two[1])
    c.row(610, ["21", "=", "x"], size=25, eq=300)
    result(canvas, "x = 21", "3 × 21 + 6 = 69   and   4 × 21 − 15 = 69",
           "x is 21, and both angles are 69°.")


# ---- The fronts --------------------------------------------------------

def front(picture, *where):
    return lambda canvas: picture(canvas, False, *where)


def equation_front(canvas):
    s = Sketch(canvas, False)
    at, size = (300, 410), 69
    s.line((56, 410), (544, 410))
    for direction in (size, size + 180):
        s.ray(at, direction, 200)
    s.sector(at, 0, size, 60, "( 3x + 6 )°", None, 74, 22, at=30)
    s.sector(at, 180, 180 + size, 60, "( 4x − 15 )°", None, 78, 22, at=210)


FRONTS = {
    "one_total": front(line_picture, 500),
    "across": lambda canvas: cross_picture(
        canvas, False, 410, numbers.CROSSING, [plain(numbers.CROSSING), "x"]),
    "families": front(rails, 340, "alternate", False),
    "inside": front(rails, 340, "inside", False),
    "two_tracks": front(tracks_picture, 316),
    "sum_first": front(together_picture, 316),
    "share_base": front(isosceles, 300),
    "outside": front(extended, 560),
    "top_line": front(roof, 580), "bend": front(bent, 410),
    "half_diagonals": front(crossed, 410), "equate": equation_front,
}
BACKS = {
    "one_total": ("One straight line", one_total),
    "across": ("The same neighbour", across),
    "families": ("Two families of angles", families),
    "inside": ("Inside, on the same side", inside),
    "two_tracks": ("One crossing line at a time", two_tracks),
    "sum_first": ("Which rule comes first?", sum_first),
    "share_base": ("Share what is left", share_base),
    "outside": ("Triangle first, then the line", outside),
    "top_line": ("Bring both angles to the top", top_line),
    "bend": ("Draw a line through the bend", bend),
    "half_diagonals": ("Half of each diagonal", half_diagonals),
    "equate": ("Opposite angles match", equate),
}
SECOND = {}
