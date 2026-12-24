"""Bearings: journeys between places on a flat map.

Role: model · Part of: questionbank/bearings · Pure

Mathematical coordinates: east is +x, north is +y, in km. A bearing is
the clockwise turn from north, 0 <= bearing < 360. Angles stay
unrounded; only display rounds (three_figure), and a rounded 360 is 000.
North lines are parallel everywhere: no longitude or latitude here.
"""

import math


# Named directions and their bearings.
COMPASS = {
    "north": 0, "north-east": 45, "east": 90, "south-east": 135,
    "south": 180, "south-west": 225, "west": 270, "north-west": 315,
}


def bearing_of(start, end):
    """Bearing of end from start, in degrees, unrounded."""
    east, north = end[0] - start[0], end[1] - start[1]
    if east == 0 and north == 0:
        raise ValueError("A journey of zero length has no bearing")
    return math.degrees(math.atan2(east, north)) % 360


def reverse(bearing):
    """The bearing back again: half a turn round."""
    return (bearing + 180) % 360


def destination(start, bearing, distance):
    angle = math.radians(bearing)
    return (start[0] + distance * math.sin(angle),
            start[1] + distance * math.cos(angle))


def distance(start, end):
    return math.hypot(end[0] - start[0], end[1] - start[1])


def three_figure(bearing):
    """'037' for 36.87: nearest degree, leading zeros, 360 becomes 000."""
    whole = int(math.floor(bearing + 0.5)) % 360
    return "%03d" % whole


def smaller_angle(first, second):
    """The smaller angle between two directions, never blindly a difference."""
    delta = (first - second) % 360
    return min(delta, 360 - delta)
