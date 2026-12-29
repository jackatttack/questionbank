"""Bearings cards: turn clockwise from north, wherever you are standing.

Role: present · Part of: worksheet_studio/teaching_cards

A bearing b points along 90 - b, so the arcs go down from 90 as they turn
clockwise. Long turns are on the backs only.
"""
from math import atan2, cos, degrees, radians, sin

from questionbank import angle_cards as numbers

from .angle_cards import front, work
from .angle_kit import Sketch, figures, plain
from .card_ink import BLUE, GOLD, GREEN, INK, RED
from .card_kit import result
from .shape_kit import point, right_angle


def way(bearing):
    return 90 - bearing


def west_picture(canvas, answer, y):
    s, at, west = Sketch(canvas, answer), (330, y), numbers.WEST
    end = s.ray(at, 90 + west, 244)
    s.head(end, 90 + west)
    s.north(at, 206)
    s.say((at[0] + 4, y + 25), "A", 19)
    s.say(point(*end, 26, 110 + west), "B", 19)
    s.sector(at, 90, 90 + west, 78, plain(west), s.one, 30, 22)
    if answer:
        s.sector(at, 90, way(360 - west), 112, plain(360 - west), RED, 38, 23,
                 arrow=True, at=-20)


def long_turn(canvas):
    west = numbers.WEST
    west_picture(canvas, True, 376)
    canvas.text(300, 540, "Start at north and go clockwise all the way to B.", 20,
                BLUE, 500)
    work(canvas, "360° − %d° = %d°" % (west, 360 - west), 598)
    result(canvas, "Bearing %s" % figures(360 - west),
           "%d° more would bring you back to north." % west,
           "Bearings always turn clockwise.")


PLACES = (150, 70), (430, -22)          # the lighthouse, then the boat


def places(s, y, colours=None):
    """Both places with a line between them. The one with a colour of its own
    is where you stand."""
    spots = [(x, y + down) for x, down in PLACES]
    s.line(*spots)
    for spot, colour in zip(spots, colours or (s.pale, s.pale)):
        s.canvas.circle(*spot, 6, colour, colour)
    return spots


def stand_here_front(canvas):
    canvas.text(300, 262, "The bearing of the boat", 34, GOLD, 540, True)
    canvas.text(300, 308, "from the lighthouse", 34, GOLD, 540, True)
    s = Sketch(canvas, False)
    light, boat = places(s, 470)
    s.say((light[0] - 8, light[1] + 30), "Lighthouse", 21)
    s.say((boat[0] + 8, boat[1] - 28), "Boat", 21)


def stand_here(canvas):
    s = Sketch(canvas, True)
    for y, top, words, at, colour in (
            (222, 134, "the boat from the lighthouse", 0, GREEN),
            (528, 372, "the lighthouse from the boat", 1, RED)):
        canvas.text(300, top, "The bearing of " + words, 20, colour, 540, True)
        spots = places(s, y, [colour if i == at else INK for i in (0, 1)])
        here, there = spots[at], spots[1 - at]
        s.north(here, 72, colour)
        way_there = degrees(atan2(here[1] - there[1], there[0] - here[0]))
        s.sector(here, 90, way_there, 34, "", colour, arrow=True)
        light, boat = spots
        s.say((light[0] - 8, light[1] + 26), "Lighthouse", 18)
        s.say((boat[0] + (0 if at else 14), boat[1] + (56 if at else -24)),
              "Boat", 18)
        canvas.text(*((440, y + 66) if not at else (170, y - 40)),
                    "Stand at the " + ("boat" if at else "lighthouse"), 19, colour,
                    260, True)
    result(canvas, "North goes at the lighthouse",
           "Then turn clockwise until you face the boat.",
           'The word after "from" tells you where to stand.')


def return_picture(canvas, answer, a):
    s, there = Sketch(canvas, answer), numbers.RETURN
    b = point(*a, 340, way(there))
    s.north(a, 150)
    s.line(a, b)
    s.say((a[0] - 18, a[1] + 20), "A", 19)
    s.say(point(*b, 26, 20) if not answer else (b[0] - 24, b[1] - 12), "B", 19)
    s.sector(a, 90, way(there), 66, figures(there), s.one, 40, 21, arrow=True)
    if answer:
        s.north(b, 98)
        back = way(there + 180)
        s.sector(b, 90, back, 60, figures(there + 180), RED, 40, 22, arrow=True,
                 at=-20)
        s.head(point(*b, 150, back), back, RED)


def return_trip(canvas):
    there = numbers.RETURN
    return_picture(canvas, True, (126, 462))
    canvas.text(300, 532, "Stand at B. Draw north there. Turn to face A.", 21,
                BLUE, 500)
    work(canvas, "%s + 180° = %d°" % (figures(there), there + 180), 594)
    result(canvas, "A from B is %s" % figures(there + 180),
           "180° or more? Take away 180° instead.",
           "Going back is half a turn.")


def corner_picture(canvas, answer, b):
    s, (one, two) = Sketch(canvas, answer), numbers.CORNER
    a, c = point(*b, 236, way(one + 180)), point(*b, 226, way(two))
    s.line(a, b)
    s.line(b, c)
    s.north(a, 116)
    s.north(b, 132)
    s.say((a[0] - 4, a[1] + 24), "A", 19)
    s.say((c[0] + 8, c[1] + 24), "C", 19)
    s.say((b[0] - 22, b[1] - 14), "B", 19)
    s.sector(a, 90, way(one), 50, figures(one), s.one, 38, 20, arrow=True)
    s.sector(b, 90, way(two), 52, figures(two), s.one, 38, 20, arrow=True, at=52)
    back = one + 180
    s.sector(b, way(back), way(two), 40, plain(back - two) if answer else "x",
             INK if answer else s.asked, 26, 20)
    if answer:
        s.sector(b, 90, way(back), 118, figures(back), RED, 36, 21, arrow=True,
                 at=8)


def journey_corner(canvas):
    one, two = numbers.CORNER
    corner_picture(canvas, True, (290, 306))
    canvas.text(300, 506, "From B, look back at A first.", 20, BLUE, 500)
    work(canvas, "%s + 180° = %d°" % (figures(one), one + 180), 554)
    work(canvas, "%d° − %d° = %d°" % (one + 180, two, one + 180 - two), 604)
    result(canvas, "Angle ABC = %d°" % (one + 180 - two),
           "More than 180°? Take it away from 360°.",
           "Both bearings have to start at B.")


def boat_picture(canvas, answer, start):
    s, (far, bearing) = Sketch(canvas, answer), numbers.BOAT
    end = point(*start, 400, way(bearing))
    s.north(start, 232)
    s.line(start, end)
    s.head(end, way(bearing))
    s.sector(start, 90, way(bearing), 66, figures(bearing), s.one, 42, 21,
             arrow=True)
    s.say(((start[0] + end[0]) / 2 - 14, (start[1] + end[1]) / 2 - 26),
          "%d km" % far, 22)
    if answer:
        corner = end[0], start[1]
        s.line(start, corner, RED, 4)
        s.line(corner, end, GREEN, 4)
        right_angle(canvas, corner, start, end, INK)
        s.say(((start[0] + corner[0]) / 2, start[1] + 23), "East, opposite 60°",
              19, RED)
        s.say((corner[0] + 44, (start[1] + end[1]) / 2), "North", 19, GREEN, 84)


def components(canvas):
    far, bearing = numbers.BOAT
    east, north = (far * turn(radians(bearing)) for turn in (sin, cos))
    assert (int(east * 1000), round(north, 9)) == (13856, 8)
    boat_picture(canvas, True, (96, 392))
    for y, side, name, ratio, value, colour in (
            (482, "East", "sin", "opposite", "13.856...", RED),
            (572, "North", "cos", "adjacent", "8", GREEN)):
        canvas.text(300, y, "%s = %d × %s %d° = %s" % (
            side, far, name, bearing, value), 24, colour, 500, True)
        canvas.text(300, y + 34, "%s ÷ hypotenuse, so %s" % (ratio, name), 17,
                    INK, 400)
    result(canvas, "%.1f km east     %.1f km north" % (east, north),
           "192 + 64 = 256   and   16² = 256",
           "The angle is measured from north.")


FRONTS = {
    "stand_here": stand_here_front,
    "long_turn": front(west_picture, 480),
    "return_trip": front(return_picture, (126, 580)),
    "journey_corner": front(corner_picture, (290, 400)),
    "components": front(boat_picture, (96, 540)),
}
BACKS = {
    "stand_here": ("Where are you standing?", stand_here),
    "long_turn": ("Keep turning clockwise", long_turn),
    "return_trip": ("Start again at B", return_trip),
    "journey_corner": ("Look back from B first", journey_corner),
    "components": ("Split the journey into two", components),
}
SECOND = {}
