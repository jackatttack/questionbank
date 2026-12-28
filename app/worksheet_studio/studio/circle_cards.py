"""Circle theorem and connected circle cards: angles on arcs, and radii.

Role: present · Part of: worksheet_studio/teaching_cards

Each picture is drawn twice from the same numbers, first with only what is
given and then with the reason on it. Every angle is drawn at its real size.
"""
from fractions import Fraction
from math import atan2, degrees

from questionbank import circle_cards as numbers

from .angle_kit import plain
from .card_ink import BLUE, GREEN, INK, RED
from .card_kit import result
from .circle_kit import Circle


def work(canvas, *lines, y=584, size=24):
    for i, line in enumerate(lines):
        words, colour = line if isinstance(line, tuple) else (line, RED)
        canvas.text(300, y + 37 * i, words, size, colour, 520, True)


# ---- Theorems ----------------------------------------------------------

def semicircle_picture(canvas, answer):
    given = numbers.SEMICIRCLE
    s = Circle(canvas, answer, {"A": 180, "B": 0, "C": 2 * given})
    if answer:
        s.rim("A", "B", GREEN)
    s.path("ABCA")
    s.centre((0, 23))
    s.angle("CAB", given, plain(given), s.one, 84, 31)
    x = 90 - given
    s.angle("ABC", x, plain(x) if answer else "x", s.asked, 42, 30)
    if answer:
        s.square("ACB")
        s.sector(s.at, 180, 360, 44, "180°", GREEN, 27)


def diameter_turn(canvas):
    semicircle_picture(canvas, True)
    given = numbers.SEMICIRCLE
    work(canvas, ("AOB is a straight line, so it is 180°.", GREEN),
         "The angle at C is half of that, 90°.", size=22)
    result(canvas, "x = 90° − %d° = %d°" % (given, 90 - given),
           "%d° + %d° + 90° = 180°" % (given, 90 - given),
           "An angle in a semicircle is 90°.")


def segment_picture(canvas, answer, across):
    given = numbers.SEGMENT
    s = Circle(canvas, answer, {"A": 270 - given, "B": 270 + given, "C": 148,
                                "D": 276 if across else 58})
    if answer and not across:
        s.rim("A", "B", GREEN)
    s.path("ACB")
    s.path("ADB")
    if answer:
        s.path("AB", GREEN, 4.4)
    s.angle("ACB", given, plain(given), s.one, 50, 30)
    x = 180 - given if across else given
    size = 15 if across else 50
    s.angle("ADB", x, plain(x) if answer else "x", s.asked, size,
            (54 if answer else 18) if across else 30)


def same_chord(canvas):
    segment_picture(canvas, True, False)
    work(canvas, ("Both angles stand on the chord AB.", GREEN),
         "C and D are on the same side of it.", size=22)
    result(canvas, "x = %d°" % numbers.SEGMENT,
           "Moving along that side does not change the angle.",
           "Angles in the same segment are equal.")


def across_chord(canvas):
    segment_picture(canvas, True, True)
    given = numbers.SEGMENT
    work(canvas, ("Both angles stand on the chord AB.", GREEN),
         "D is on the other side of it now.", size=22)
    result(canvas, "x = 180° − %d° = %d°" % (given, 180 - given),
           "%d° + %d° = 180°" % (given, 180 - given),
           "Opposite angles in a cyclic quadrilateral add up to 180°.")


def chord_picture(canvas, answer):
    away, half, radius = numbers.CHORD
    lean = degrees(atan2(away, half))
    s = Circle(canvas, answer, {"A": 180 + lean, "B": 360 - lean})
    s.add("M", 0, -s.radius * away / radius, (0, 24))
    s.path("AOB")
    s.path("AB")
    s.path("OM")
    s.centre()
    s.square("OMB")
    s.length("OA", radius, "M")
    s.length("OM", away, "A", away=21)
    if answer:
        s.tick("AM")
        s.tick("MB")
        for end in "AB":
            x = (s.points[end][0] + s.points["M"][0]) / 2
            s.say((x, s.points["M"][1] - 24), half, 21, RED)


def split_chord(canvas):
    chord_picture(canvas, True)
    away, half, radius = numbers.CHORD
    work(canvas, "AM² = %d² − %d² = %d" % (radius, away, half * half),
         "AM = %d" % half)
    result(canvas, "AB = 2 × %d = %d cm" % (half, 2 * half),
           "%d cm is only half of the chord." % half,
           "A line from the centre at 90° cuts the chord in half.")
    assert half ** 2 + away ** 2 == radius ** 2


# ---- Connected circles -------------------------------------------------

def radii_picture(canvas, answer):
    given = numbers.RADII
    s = Circle(canvas, answer, {"A": 270 - given, "B": 270 + given, "C": 106})
    s.path("ACB")
    s.path("AB")
    s.path("AOB", GREEN if answer else None)
    s.centre()
    s.angle("ACB", given, plain(given), s.one, 46, 29)
    x = 90 - given
    s.angle("OAB", x, plain(x) if answer else "x", s.asked, 72, 27, 21)
    if answer:
        s.angle("AOB", 2 * given, plain(2 * given), GREEN, 26, 24, 20)
        s.tick("OA", .34)
        s.tick("OB", .34)


def radii_chain(canvas):
    radii_picture(canvas, True)
    given = numbers.RADII
    work(canvas, ("At the centre it is double. 2 × %d° = %d°" % (given, 2 * given),
                  GREEN),
         "OA = OB, so triangle OAB is isosceles.", size=22)
    rest = 180 - 2 * given
    result(canvas, "x = %d° ÷ 2 = %d°" % (rest, rest // 2),
           "180° − %d° = %d° for the two equal angles" % (2 * given, rest),
           "Double first. Then use the equal radii.")


def parallel_picture(canvas, answer):
    given = numbers.PARALLEL
    s = Circle(canvas, answer, {"A": 270, "B": 2 * given - 90, "C": 270 - 2 * given},
               160, (300, 330 if answer else 386))
    s.tangent()
    s.path("ACBA")
    for name in "TB":
        x, y = s.points[name]
        s.head((s.at[0] + 92, y), 0)
    s.angle("TAB", given, plain(given), s.one, 58, 34, at=31)
    x = 180 - 2 * given
    s.angle("BAC", x, plain(x) if answer else "x", s.asked, 34, 27)
    if answer:
        s.path("BA", GREEN, 4.4)
        s.angle("ABC", given, plain(given), GREEN, 46, 31)
        s.angle("ACB", given, plain(given), INK, 46, 31)


def two_alternates(canvas):
    parallel_picture(canvas, True)
    given = numbers.PARALLEL
    work(canvas, ("B is %d°. Alternate angles, UT is parallel to CB." % given, GREEN),
         ("C is %d°. Alternate segment theorem, chord AB." % given, INK), size=20)
    result(canvas, "x = 180° − 2 × %d° = %d°" % (given, 180 - 2 * given),
           "%d° + %d° + %d° = 180°" % (given, given, 180 - 2 * given),
           "One needs parallel lines. The other needs a tangent.")


def diameter_picture(canvas, answer):
    long, short, whole = numbers.DIAMETER
    s = Circle(canvas, answer, {"A": 180, "B": 0,
                                "C": 2 * degrees(atan2(short, long))})
    s.path("ACB")
    s.centre((0, 23))
    s.length("AC", "%d cm" % long, "B")
    x, y = s.points["C"]
    s.say((x + 52, y + 34), "%d cm" % short, 21)
    if answer:
        s.path("AB", GREEN, 4.4)
        s.square("ACB")
        s.say((s.at[0], s.at[1] + 66), "AB = %d cm" % whole, 24, GREEN)


def hidden_diameter(canvas):
    diameter_picture(canvas, True)
    long, short, whole = numbers.DIAMETER
    work(canvas, "Angle ACB is 90°, so use Pythagoras.",
         "AB² = %d² + %d² = %d" % (long, short, whole * whole), size=22)
    half = Fraction(whole, 2)
    result(canvas, "%d ÷ 2 = %g cm" % (whole, float(half)),
           "The radius is half of the diameter.",
           "Draw in the diameter. It makes a right angle.")
    assert long ** 2 + short ** 2 == whole ** 2


FRONTS = {
    "diameter_turn": lambda c: semicircle_picture(c, False),
    "same_chord": lambda c: segment_picture(c, False, False),
    "across_chord": lambda c: segment_picture(c, False, True),
    "split_chord": lambda c: chord_picture(c, False),
    "radii_chain": lambda c: radii_picture(c, False),
    "two_alternates": lambda c: parallel_picture(c, False),
    "hidden_diameter": lambda c: diameter_picture(c, False),
}
BACKS = {
    "diameter_turn": ("Half of a straight line", diameter_turn),
    "same_chord": ("Follow both back to AB", same_chord),
    "across_chord": ("D is across the chord", across_chord),
    "split_chord": ("Half of the chord first", split_chord),
    "radii_chain": ("Double, then equal radii", radii_chain),
    "two_alternates": ("%d° goes to B and to C" % numbers.PARALLEL,
                       two_alternates),
    "hidden_diameter": ("Draw the diameter", hidden_diameter),
}
SECOND = {}
