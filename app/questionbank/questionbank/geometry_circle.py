"""Exact circle positions, arcs and the angles that stand on them.

Role: clean · Part of: questionbank/geometry · Pure

Built to docs/CIRCLE_CONSTRUCTIONS.txt. A position is the direction of a
circumference point from the centre, in degrees anticlockwise from the
positive horizontal. Positions stay as integers or Fractions, so answers
are exact. Only place() makes drawing coordinates.
"""

import math

from . import geometry_composite as shapes
from . import geometry_constructions as geo


# ---- Settings (editable) ---------------------------------------------

RADIUS = 5
CENTRE = "O"


def need(condition, message):
    if not condition:
        raise ValueError(message)


# ---- Arcs ------------------------------------------------------------

def sweep(start, end):
    """Degrees travelled anticlockwise from start to end."""
    size = (end - start) % 360
    need(size != 0, "An arc needs two different end points")
    return size


def on_arc(p, start, end):
    """True when p is strictly inside the anticlockwise arc."""
    whole = sweep(start, end)
    return 0 < (p - start) % 360 < whole


def separation(a, b):
    """The smaller central angle between two circumference points."""
    size = sweep(a, b)
    return min(size, 360 - size)


def is_diameter(a, b):
    return separation(a, b) == 180


def intercepted(a, vertex, b):
    """The arc that angle A-vertex-B stands on, as (start, sweep).

    It joins A and B by the route that does not pass through the vertex.
    """
    need((vertex - a) % 360 != 0 and (vertex - b) % 360 != 0,
         "The vertex must differ from both end points")
    start, end = (b, a) if on_arc(vertex, a, b) else (a, b)
    return start, sweep(start, end)


# ---- Whole-diagram changes -------------------------------------------

def turned(positions, rotation=0, reflect=False):
    """Reflect in the vertical axis if asked, then rotate every point."""
    return {
        name: ((180 - p if reflect else p) + rotation) % 360
        for name, p in positions.items()
    }


def place(positions, radius=RADIUS):
    """Drawing coordinates for the centre O and every named point."""
    need(CENTRE not in positions, "O is reserved for the centre")
    need(len({p % 360 for p in positions.values()}) == len(positions),
         "Circumference points must be different")
    points = {CENTRE: (0.0, 0.0)}
    for name, p in positions.items():
        points[name] = geo.polar((0.0, 0.0), radius, float(p))
    return points


# ---- Tangents --------------------------------------------------------

def along_tangent(position, reach, radius=RADIUS):
    """A point on the tangent, reach units anticlockwise of its contact.

    A negative reach gives the other side of the contact point.
    """
    need(reach != 0, "Choose a point away from the contact")
    contact = geo.polar((0.0, 0.0), radius, float(position))
    direction = float(position) + (90 if reach > 0 else -90)
    return geo.polar(contact, abs(reach), direction)


def external_point(a, b, radius=RADIUS):
    """Where the tangents at a and b meet, outside the minor arc ab."""
    size = separation(a, b)
    need(size < 180, "Tangents at the ends of a diameter never meet")
    start = a if sweep(a, b) == size else b
    reach = radius / math.cos(math.radians(float(size) / 2))
    return geo.polar((0.0, 0.0), reach, float(start) + float(size) / 2)


# ---- Crossing chords -------------------------------------------------

def crossing_point(a, b, c, d):
    """Where segments ab and cd cross. All four are drawing coordinates.

    geometry_composite.intersection() allows infinite lines. Chords must
    meet between their ends, so anything else is refused here.
    """
    x = shapes.intersection(a, b, c, d)
    for start, end in ((a, b), (c, d)):
        to_start = start[0] - x[0], start[1] - x[1]
        to_end = end[0] - x[0], end[1] - x[1]
        need(to_start[0] * to_end[0] + to_start[1] * to_end[1] < 0,
             "The segments do not cross")
    return x
