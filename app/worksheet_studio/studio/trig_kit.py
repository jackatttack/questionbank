"""Trigonometry pieces: triangles with their sides and angles named, for any
card or page.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws on a Canvas (card_ink.py), so it is real ink in GoodNotes and a
sharp picture in a PDF. See them all, with their names:

    RUN projects/questionbank/tools/card_kit.py

    corner                  an angle's arc, with its size where there is room
    beside                  a length beside its side, away from the triangle
    marked_triangle         right-angled, with an angle marked at either end
    two_angles              a triangle from two of its angles
    vee                     two arms, the angle between them, and the side
                            across. It can show its height
    shared_height           two right-angled triangles back to back
    same_sine               two angles that reach the same height

Every triangle is drawn to scale from its angles and lengths, never by eye.
A colour belongs to one side and keeps to it: the caller gives them in order.
dark=True is for the front of a card. shape_kit.py has the marks for right
angles and equal sides. A triangle that a ladder prints can go through
scene_ink.py instead.
"""
from math import atan, cos, degrees, hypot, radians, sin, tan

from .card_ink import BLUE, GREEN, INK, PAPER, RED
from .shape_kit import arc, closed, point, right_angle, right_triangle

THREE = (GREEN, RED, BLUE)


def corner(c, at, start, sweep, radius, words="", colour=BLUE, size=17, away=0):
    """The angle at a point, from start and turning anticlockwise. Its size is
    written past the arc, far enough along that both sides stay clear."""
    arc(c, *at, radius, start, sweep, colour, 2)
    if words:
        half, tall = c.measure(words, size) / 2, size * .5
        turn = radians(start + sweep / 2)
        reach = half * abs(cos(turn)) + tall * abs(sin(turn))
        across = half * abs(sin(turn)) + tall * abs(cos(turn))
        # Clear of the arc, and of the two sides where they are close together.
        far = away or max(radius + reach + 5, 0 if sweep >= 100 else
                          reach + (across + 4) / tan(radians(sweep / 2)))
        c.text(*point(*at, far, start + sweep / 2), words, size, colour, 90, True)


def beside(c, one, two, words, inside, colour=INK, size=20, gap=9):
    """A label for the side from one to two. inside is any point in the
    triangle, so the label goes on the other side of the line."""
    if not words:
        return
    x, y = (one[0] + two[0]) / 2, (one[1] + two[1]) / 2
    across, down = -(two[1] - one[1]), two[0] - one[0]
    length = hypot(across, down)
    across, down = across / length, down / length
    if across * (inside[0] - x) + down * (inside[1] - y) > 0:
        across, down = -across, -down
    wide, high = c.measure(str(words), size) / 2, size * .5
    far = gap + abs(across) * wide + abs(down) * high
    c.text(x + across * far, y + down * far, str(words), size, colour, bold=True)


def middle(*corners):
    return tuple(sum(part) / len(corners) for part in zip(*corners))


# ---- Right-angled ------------------------------------------------------

def marked_triangle(c, x, y, wide, high, labels, words="θ", top=False,
                    colours=(RED, GREEN, BLUE), size=20, dark=False):
    """Its right angle is at x, y, at the bottom left. labels go up, along and
    then on the longest side, and so do the colours. The marked angle is at the
    bottom right, or at the top."""
    ink = PAPER if dark else INK
    right_triangle(c, x, y, wide, high, labels,
                   (PAPER,) * 3 if dark else colours, size, ink)
    lower = degrees(atan(high / wide))
    if top:
        corner(c, (x, y - high), -90, 90 - lower, 38, words, ink, size - 3)
    else:
        corner(c, (x + wide, y), 180 - lower, lower, 40, words, ink, size - 3)


# ---- Any triangle ------------------------------------------------------

def two_angles(c, left, right, foot, wide, labels, words, colours=THREE,
               dark=False, size=21, middle_x=300):
    """left and right are the angles on the bottom side. labels are for the
    side opposite left, then the side opposite right, and each angle has the
    colour of the side that it faces. The third colour is the bottom."""
    one, two, base = (PAPER,) * 3 if dark else colours
    side = wide * sin(radians(right)) / sin(radians(left + right))
    a, b = (middle_x - wide / 2, foot), (middle_x + wide / 2, foot)
    top = point(*a, side, left)
    c.line(*a, *b, base, 3)
    c.line(*a, *top, two, 4)
    c.line(*top, *b, one, 4)
    centre = middle(a, b, top)
    beside(c, top, b, labels[0], centre, one, size)
    beside(c, a, top, labels[1], centre, two, size)
    corner(c, a, 0, left, 34, words[0], one, size - 4)
    corner(c, b, 180 - right, right, 34, words[1], two, size - 4)
    return a, b, top


def vee(c, angle, arms, labels, words, foot, scale, x=300, colours=THREE,
        height="", dark=False, size=21, mark=36):
    """arms is (along the bottom, the other), to scale. labels are for those two
    and then the side across. x is the middle of the drawing. height is a label
    for the dropped height, which falls outside when the angle is obtuse."""
    arm, across, ink = (PAPER,) * 3 if dark else colours
    low = arms[1] * cos(radians(angle)) * scale
    left, right = min(0, low), max(arms[0] * scale, low)
    a = (x - (left + right) / 2, foot)
    b = (a[0] + arms[0] * scale, foot)
    top = point(*a, arms[1] * scale, angle)
    c.line(*a, *b, arm, 4)
    c.line(*a, *top, arm, 4)
    c.line(*top, *b, across, 3)
    centre = middle(a, b, top)
    for (one, two), label, colour in zip(((a, b), (a, top), (top, b)), labels,
                                         (arm, arm, across)):
        beside(c, one, two, label, centre, colour, size)
    corner(c, a, 0, angle, mark, words, ink, size - 4)
    if height:
        drop(c, top, a, b, height, colours[1], size - 3)
    return a, b, top


def drop(c, top, a, b, words, colour=RED, size=18):
    """The height from top to the line through a and b, which goes on past a
    when the height falls outside."""
    foot = (top[0], a[1])
    if foot[0] < a[0]:
        c.line(*foot, *a, BLUE, 1.2)
    c.line(*top, *foot, colour, 3)
    right_angle(c, foot, top, b, colour, 11)
    way = -1 if foot[0] < a[0] else 1
    c.text(foot[0] + way * (9 + c.measure(words, size) / 2),
           (top[1] + foot[1]) / 2, words, size, colour, bold=True)


def shared_height(c, base, longest, angle, foot, high, words, height="", x=300,
                  dark=False, size=21, equal=False):
    """Two right-angled triangles with one height between them. The left one has
    its base and its longest side, and angle is at the top of the right one.
    words are for the left base, the left slope, the right base and the angle."""
    ink, lit = (PAPER, PAPER) if dark else (BLUE, RED)
    tall = (longest ** 2 - base ** 2) ** .5
    left, right = high * base / tall, high * tan(radians(angle))
    shift = x - (right - left) / 2
    a, d, e = (shift - left, foot), (shift, foot - high), (shift + right, foot)
    b = (shift, foot)
    closed(c, [a, d, e], ink)
    c.line(*b, *d, lit, 4)
    right_angle(c, b, a, d, ink, 13)
    c.text((a[0] + b[0]) / 2, foot + size * 1.2, words[0], size, ink, bold=True)
    c.text((b[0] + e[0]) / 2, foot + size * 1.2, words[2], size, ink, bold=True)
    beside(c, a, d, words[1], b, ink, size)
    corner(c, d, -90, angle, 50, words[3], ink, size - 5)
    if height:
        c.text(shift - 9 - c.measure(height, size) / 2, foot - high * .4, height,
               size, lit, bold=True)
    return a, b, d, e


def same_sine(c, x, y, radius, angle, colours=(BLUE, GREEN, RED), size=19):
    """An angle and 180° take away that angle, on half a turn. Both reach the
    same height."""
    rim, arm, height = colours
    c.line(x - radius - 26, y, x + radius + 26, y, rim, 2)
    arc(c, x, y, radius, 0, 180, rim, 2)
    ends = [point(x, y, radius, turn) for turn in (angle, 180 - angle)]
    c.line(*ends[0], *ends[1], height, 1.4)
    for (u, v), turn in zip(ends, (angle, 180 - angle)):
        c.line(x, y, u, v, arm, 3)
        c.line(u, v, u, y, height, 3)
        c.text(*point(x, y, radius + size * 1.6, turn), "%d°" % turn, size, arm,
               bold=True)
