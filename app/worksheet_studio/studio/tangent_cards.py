"""Tangent cards: the right angle, two tangents, and the alternate segment.

Role: present · Part of: worksheet_studio/teaching_cards

The tangent at A is always level, along the bottom, so that three cards can be
compared. Only what is given is on a front.
"""
from math import cos, radians

from questionbank import circle_cards as numbers

from .angle_kit import plain
from .card_ink import GREEN, INK, RED
from .card_kit import result
from .circle_cards import work
from .circle_kit import Circle


def on_tangent(canvas, answer, places):
    s = Circle(canvas, answer, {"A": 270, **places}, 160,
               (300, 330 if answer else 386))
    s.tangent()
    return s


def touch_picture(canvas, answer):
    given = numbers.CONTACT
    s = on_tangent(canvas, answer, {"B": 90 - 2 * given})
    s.path("OA", s.one, 3.4)
    s.path("AB")
    s.centre()
    s.angle("OAB", given, plain(given), s.one, 66, 28)
    x = 90 - given
    s.angle("BAT", x, plain(x) if answer else "x", s.asked, 58, 34, at=31)
    if answer:
        s.square("OAU")


def touch(canvas):
    touch_picture(canvas, True)
    given = numbers.CONTACT
    work(canvas, ("OA is a radius, and it meets the tangent at A.", GREEN),
         "So angle OAT is 90°.", size=22)
    result(canvas, "x = 90° − %d° = %d°" % (given, 90 - given),
           "%d° + %d° = 90°" % (given, 90 - given),
           "A radius meets a tangent at 90°.")


def two_picture(canvas, answer, side):
    """Both tangents from P. side is the angle AOP."""
    radius = 128
    far = radius / cos(radians(side))
    s = Circle(canvas, answer, {"A": side, "B": 360 - side}, radius,
               (300 - (far - radius) / 2 - 8, 336 if answer else 392))
    s.add("P", far, 0, (22, 0))
    s.path("APB")
    return s


def length_picture(canvas, answer):
    s = two_picture(canvas, answer, 58)
    given = "%d cm" % numbers.TANGENT
    s.length("AP", given, "O", s.one, 42)
    s.length("BP", given if answer else "x", "O", s.asked, 42)
    if answer:
        s.path("AOB")
        s.path("OP", INK, 2)
        s.square("OAP")
        s.square("OBP")
        s.tick("AP")
        s.tick("BP")
        s.centre((-20, 0))


def two_tangents(canvas):
    length_picture(canvas, True)
    work(canvas, ("Both start at P and touch the same circle.", GREEN),
         "OP cuts the kite into two matching triangles.", size=22)
    result(canvas, "PB = %d cm" % numbers.TANGENT, "PA = PB",
           "Two tangents from one point are the same length.")


def base_picture(canvas, answer):
    given = numbers.APEX
    x = (180 - given) // 2
    s = two_picture(canvas, answer, x)
    s.path("AB")
    s.angle("APB", given, plain(given), s.one, 50, 30)
    s.angle("PAB", x, plain(x) if answer else "x", s.asked, 44, 28)
    if answer:
        s.angle("PBA", x, plain(x), s.asked, 44, 28)
        s.tick("AP")
        s.tick("BP")


def tangent_base(canvas):
    base_picture(canvas, True)
    given = numbers.APEX
    rest = 180 - given
    work(canvas, ("PA = PB, so triangle PAB is isosceles.", GREEN),
         "180° − %d° = %d° for the two equal angles" % (given, rest), size=22)
    result(canvas, "x = %d° ÷ 2 = %d°" % (rest, rest // 2),
           "%d° + %d° + %d° = 180°" % (rest // 2, rest // 2, given),
           "Two tangents from one point make an isosceles triangle.")


# ---- The alternate segment ---------------------------------------------

def triangle_picture(canvas, answer, given, inside=False):
    s = on_tangent(canvas, answer, {"B": 2 * given - 90, "C": 136})
    s.path("ACBA")
    if inside:
        s.add("X", -.2 * s.radius, -.12 * s.radius, (-3, -21))
        s.path("AXB")
        canvas.circle(*s.points["X"], 4, s.ink, s.ink)
    if answer:
        s.path("BAT", GREEN, 4.4)
    s.angle("TAB", given, plain(given), s.one, 58, 34,
            at=max(31, given / 2))
    if answer or not inside:
        s.angle("ACB", given, plain(given) if answer else "x", s.asked, 46, 29)


def choose_vertex(canvas):
    given = numbers.INSIDE
    triangle_picture(canvas, True, given, True)
    work(canvas, ("C is on the circle, so the theorem works there.", GREEN),
         "X is inside, so it tells you nothing about AXB.", size=21)
    result(canvas, "Angle ACB = %d°" % given, "Alternate segment theorem",
           "All three corners have to be on the circle.")


def follow_ab(canvas):
    given = numbers.ALTERNATE
    triangle_picture(canvas, True, given)
    work(canvas, ("%d° is between the tangent and the side AB." % given, GREEN),
         "C is the corner opposite AB.", size=22)
    result(canvas, "x = %d°" % given, "Alternate segment theorem",
           "Go to the opposite corner of the triangle.")


def other_picture(canvas, answer):
    given = numbers.OTHER_RAY
    s = on_tangent(canvas, answer, {"B": 2 * given - 90, "E": given - 90})
    s.path("AEB")
    s.path("AB")
    s.angle("TAB", given, "", s.one, 74)
    x, y = s.points["A"]
    s.say((x + 122, y - 22), plain(given), 22, s.one)
    x = 180 - given
    s.angle("AEB", x, plain(x) if answer else "x", s.asked, 28, 28)
    if answer:
        s.path("BAU", GREEN, 4.4)
        s.angle("UAB", x, plain(x), GREEN, 44, 33)


def other_ray(canvas):
    other_picture(canvas, True)
    given = numbers.OTHER_RAY
    work(canvas, "E is on the same side as T, so go to U.",
         ("Angle UAB = 180° − %d° = %d°" % (given, 180 - given), GREEN), size=22)
    result(canvas, "x = %d°" % (180 - given), "Alternate segment theorem",
           "Use the tangent angle on the other side of the chord.")


FRONTS = {
    "touch": lambda c: touch_picture(c, False),
    "two_tangents": lambda c: length_picture(c, False),
    "tangent_base": lambda c: base_picture(c, False),
    "choose_vertex": lambda c: triangle_picture(c, False, numbers.INSIDE, True),
    "follow_ab": lambda c: triangle_picture(c, False, numbers.ALTERNATE),
    "other_ray": lambda c: other_picture(c, False),
}
BACKS = {
    "touch": ("Find the right angle", touch),
    "two_tangents": ("Two matching triangles", two_tangents),
    "tangent_base": ("Equal lengths, equal angles", tangent_base),
    "choose_vertex": ("Which corners are on the circle?", choose_vertex),
    "follow_ab": ("The opposite corner", follow_ab),
    "other_ray": ("Change to the other side", other_ray),
}
SECOND = {}
