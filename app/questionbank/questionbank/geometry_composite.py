"""Reusable mathematical constructions for connected geometry.

Role: clean · Part of: questionbank/geometry · Pure

Coordinates are Cartesian with positive y upwards. Input angles
are in degrees. Constructions return named mathematical points.

Use these constructions across angle reasoning, similarity,
trigonometry, geometric proof and coordinate geometry.

A mathematical construction contains no presentation choices.
Question builders control visible facts through figure specifications.
See docs/DIAGRAM_LIBRARY.txt for conventions and worked examples.
"""

import math

from . import geometry_constructions as geo


# ---- Rules (do not tune) ---------------------------------------------

EPSILON = 1e-9


def require(condition, message):
    if not condition:
        raise ValueError(message)


def acute(value):
    require(math.isfinite(value) and 0 < value < 90,
            "Expected an acute angle")


def interpolate(a, b, fraction):
    """Point at the given fraction of the directed segment AB."""
    return tuple(x + fraction * (y - x) for x, y in zip(a, b))


def transform(points, rotation=0, reflect=False):
    """Apply one rigid transformation to every named point.

    Reflect in the vertical axis before rotating anticlockwise.
    Vertex identities remain attached to their mathematical points.
    """
    require(math.isfinite(rotation), "Expected a finite rotation")
    radians = math.radians(rotation)
    cosine = math.cos(radians)
    sine = math.sin(radians)
    result = {}
    for name, (x, y) in points.items():
        if reflect:
            x = -x
        result[name] = (
            x * cosine - y * sine,
            x * sine + y * cosine,
        )
    return result


def intersection(a, b, c, d):
    """Unique intersection of infinite lines AB and CD."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    vx, vy = d[0] - c[0], d[1] - c[1]
    denominator = ux * vy - uy * vx
    scale = math.hypot(ux, uy) * math.hypot(vx, vy)
    require(scale > 0 and abs(denominator) > EPSILON * scale,
            "Lines must have one unique intersection")
    dx, dy = c[0] - a[0], c[1] - a[1]
    fraction = (dx * vy - dy * vx) / denominator
    return interpolate(a, b, fraction)


def extension(a, b, length):
    """Continue AB beyond B by a positive physical length."""
    distance = geo.distance(a, b)
    require(distance > EPSILON, "Cannot extend a zero-length side")
    require(math.isfinite(length) and length > 0,
            "Extension length must be positive")
    return interpolate(a, b, 1 + length / distance)


# ---- Triangles and parallel lines ------------------------------------

def nested_triangle(b, c, fraction=0.55):
    """Triangle ABC with D on AB, E on AC and DE parallel to BC."""
    require(0 < fraction < 1, "Crossbar must be inside the triangle")
    a_point, b_point, c_point = geo.triangle_angles(
        180 - b - c, b, c, base=10)
    return {
        "A": a_point,
        "B": b_point,
        "C": c_point,
        "D": interpolate(a_point, b_point, fraction),
        "E": interpolate(a_point, c_point, fraction),
    }


def apex_parallel(b, c, reach=6, overhang=3):
    """Triangle with a parallel through A and extended base R-B-C-T."""
    require(math.isfinite(reach) and reach > 0,
            "Apex parallel needs positive reach")
    require(math.isfinite(overhang) and overhang > 0,
            "Base extensions must be positive")
    a_point, b_point, c_point = geo.triangle_angles(
        180 - b - c, b, c, base=10)
    ax, ay = a_point
    return {
        "A": a_point,
        "B": b_point,
        "C": c_point,
        "P": (ax - reach, ay),
        "Q": (ax + reach, ay),
        "R": extension(c_point, b_point, overhang),
        "T": extension(b_point, c_point, overhang),
    }


def hourglass(u, v, upper=4, lower=4):
    """Two crossing transversals between parallel lines AB and CD.

    BAO = u and ABO = v. AD and BC intersect at O.
    Upper and lower heights may differ independently.
    """
    acute(u)
    acute(v)
    require(all(math.isfinite(h) and h > 0 for h in (upper, lower)),
            "Both triangle heights must be positive")
    left = 1 / math.tan(math.radians(u))
    right = 1 / math.tan(math.radians(v))
    a = (-upper * left, upper)
    b = (upper * right, upper)
    c = (-lower * right, -lower)
    d = (lower * left, -lower)
    return {
        "A": a,
        "B": b,
        "C": c,
        "D": d,
        "O": intersection(a, d, b, c),
    }


def diagonal_trapezium(b, c):
    """Construct ABCD with AD parallel to BC and AC equal to CD.

    Begin with triangle ABC and reflect A in the vertical through C.
    The upper and lower bases need not have the same length.
    """
    acute(b)
    acute(c)
    a, base_left, base_right = geo.triangle_angles(
        180 - b - c, b, c, base=10)
    require(base_left[0] < a[0] < base_right[0],
            "Apex must project inside the base")
    d = (2 * base_right[0] - a[0], a[1])
    return {"A": a, "B": base_left, "C": base_right, "D": d}


def missing_parallel(u, v, upper_arm=6, lower_arm=6):
    """Two oblique arms meeting between parallel lines.

    QAO = u and OBT = v. M-O-N is the optional auxiliary parallel.
    The public figure decides whether the auxiliary line is visible.
    """
    acute(u)
    acute(v)
    require(all(math.isfinite(x) and x > 0
                for x in (upper_arm, lower_arm)),
            "Both arms must have positive length")
    o = (0.0, 0.0)
    a = geo.polar(o, upper_arm, 180 - u)
    b = geo.polar(o, lower_arm, 180 + v)
    left = min(a[0], b[0]) - 3
    right = 2.5
    return {
        "A": a,
        "B": b,
        "O": o,
        "P": (left, a[1]),
        "Q": (right, a[1]),
        "R": (left, b[1]),
        "T": (right, b[1]),
        "M": (left, 0.0),
        "N": (right, 0.0),
    }


# ---- Further connected configurations --------------------------------

def shared_baseline(dbc, bdc):
    """Straight line ABC, AB = BD, with D above the baseline.

    A later question may supply BDC without changing any point.
    """
    require(0 < dbc < 180 and 0 < bdc < 180 - dbc,
            "The right-hand triangle must have positive angles")
    bcd = 180 - dbc - bdc
    a = (-1.0, 0.0)
    b = (0.0, 0.0)
    d = geo.polar(b, 1, dbc)
    length = math.sin(math.radians(bdc)) / math.sin(math.radians(bcd))
    c = (length, 0.0)
    return {"A": a, "B": b, "C": c, "D": d}


def regular_polygon(sides, rotation=90):
    """Regular convex polygon on a unit circle, in cyclic order."""
    require(type(sides) is int and 3 <= sides <= 26,
            "Named regular polygons need between 3 and 26 sides")
    require(math.isfinite(rotation), "Expected a finite rotation")
    return {
        chr(65 + index): geo.polar(
            (0, 0), 1, rotation + 360 * index / sides)
        for index in range(sides)
    }


def crossed_rectangle(bac):
    """Rectangle ABCD with both diagonals meeting at O."""
    acute(bac)
    a, b, c, d = geo.rectangle_diagonal(bac, width=10)
    return {
        "A": a,
        "B": b,
        "C": c,
        "D": d,
        "O": intersection(a, c, b, d),
    }


def inscribed_triangle(diameter=True):
    """A diameter example and a non-diameter counterexample."""
    return {
        "O": (0.0, 0.0),
        "A": (-5.0, 0.0),
        "B": (5.0, 0.0) if diameter else (4.0, -3.0),
        "C": (3.0, 4.0),
    }