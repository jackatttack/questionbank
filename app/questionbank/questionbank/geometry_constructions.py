"""Construct teaching diagrams from mathematical givens.

Role: clean · Part of: questionbank/geometry · Pure

Points are (x, y) in mathematical coordinates, with positive y upwards.
Angles are in degrees. No display rounding, layout or UI dependencies.

Construct complete geometry here. Question builders decide which facts
are visible. Studio fits and draws the resulting vertices uniformly.

See docs/DIAGRAM_STANDARD.txt for construction and verification guidance.
"""

import math


# ---- Rules (do not tune) ---------------------------------------------

EPSILON = 1e-9


def positive(value, name):
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError("%s must be finite and positive" % name)
    return value


def interior(value):
    value = positive(value, "Interior angle")
    if value >= 180:
        raise ValueError("Expected an interior angle strictly below 180 degrees")
    return value


def distance(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])


def midpoint(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def polar(origin, length, degrees):
    """Move anticlockwise from the positive x-axis."""
    length = positive(length, "Length")
    angle = math.radians(degrees)
    if not math.isfinite(angle):
        raise ValueError("Direction must be finite")
    return (origin[0] + length * math.cos(angle),
            origin[1] + length * math.sin(angle))


def angle(a, vertex, b):
    """Smaller angle AVB calculated from vectors."""
    u = a[0] - vertex[0], a[1] - vertex[1]
    v = b[0] - vertex[0], b[1] - vertex[1]
    if math.hypot(*u) == 0 or math.hypot(*v) == 0:
        raise ValueError("An angle needs two non-zero arms")
    cross = u[0] * v[1] - u[1] * v[0]
    dot = u[0] * v[0] + u[1] * v[1]
    return math.degrees(math.atan2(abs(cross), dot))


def foot(p, a, b):
    """Perpendicular foot on the infinite line AB, possibly outside AB."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    squared = dx * dx + dy * dy
    if squared == 0:
        raise ValueError("Cannot project onto coincident points")
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / squared
    return a[0] + t * dx, a[1] + t * dy


def reflect(p, a, b):
    """Reflect a point across the line AB."""
    x, y = foot(p, a, b)
    return 2 * x - p[0], 2 * y - p[1]


# ---- Triangles --------------------------------------------------------

def triangle_sas(ab, ac, angle_a):
    """ABC from the two arms at A and their included angle."""
    ab = positive(ab, "AB")
    ac = positive(ac, "AC")
    angle_a = interior(angle_a)
    a = (0.0, 0.0)
    return a, (ab, 0.0), polar(a, ac, angle_a)


def triangle_sss(ab, ac, bc):
    """ABC from three sides, with AB horizontal and C above AB."""
    ab = positive(ab, "AB")
    ac = positive(ac, "AC")
    bc = positive(bc, "BC")
    if not abs(ab - ac) < bc < ab + ac:
        raise ValueError("These lengths cannot form a non-degenerate triangle")
    x = (ab * ab + ac * ac - bc * bc) / (2 * ab)
    squared_height = ac * ac - x * x
    if squared_height <= 0:
        raise ValueError("Triangle is too close to degenerate")
    return (0.0, 0.0), (ab, 0.0), (x, math.sqrt(squared_height))


def triangle_angles(a, b, c, base=1):
    """ABC with BC horizontal and A above the base."""
    a, b, c = map(interior, (a, b, c))
    base = positive(base, "BC")
    if abs(a + b + c - 180) > EPSILON:
        raise ValueError("Triangle angles must total 180 degrees")
    ab = base * math.sin(math.radians(c)) / math.sin(math.radians(a))
    return polar((0, 0), ab, b), (0.0, 0.0), (base, 0.0)


def triangle_ssa(angle_a, ac, bc):
    """All non-degenerate ABC triangles from A, AC and BC.

    A is the origin. B lies on the positive horizontal ray.
    C is fixed by AC and angle A.

    Intersect that ray with the circle centred on C of radius BC.
    Return zero, one or two triangles, ordered by increasing AB.
    All alternatives share the same coordinate system and scale.
    """
    angle_a = interior(angle_a)
    ac = positive(ac, "AC")
    bc = positive(bc, "BC")
    a = (0.0, 0.0)
    c = polar(a, ac, angle_a)
    x, height = c
    tolerance = 1e-12 * max(ac, bc)

    if height > bc + tolerance:
        return ()

    if abs(height - bc) <= tolerance:
        candidates = (x,)
    else:
        offset = math.sqrt((bc - height) * (bc + height))
        candidates = (x - offset, x + offset)

    return tuple(
        (a, (distance_ab, 0.0), c)
        for distance_ab in candidates
        if distance_ab > tolerance
    )
# ---- Quadrilaterals and polygons --------------------------------------

def kite(angle_a, angle_c, half_width=1):
    """ABCD with vertical symmetry axis AC, AB = AD and CB = CD."""
    a, c = interior(angle_a), interior(angle_c)
    w = positive(half_width, "Half width")
    top = w / math.tan(math.radians(a / 2))
    bottom = w / math.tan(math.radians(c / 2))
    return (0.0, top), (w, 0.0), (0.0, -bottom), (-w, 0.0)


def rectangle_diagonal(bac, width=1):
    """Rectangle ABCD with horizontal AB and diagonal AC at angle BAC."""
    width = positive(width, "Width")
    bac = interior(bac)
    if bac >= 90:
        raise ValueError("BAC must be acute in a rectangle")
    height = width * math.tan(math.radians(bac))
    return (0.0, 0.0), (width, 0.0), (width, height), (0.0, height)


def convex_polygon(angles, radius=1):
    """One convex polygon with the supplied cyclic interior angles.

    Construct a polygon tangent to a circle. The two tangent lengths
    from a vertex with interior angle A each equal r / tan(A/2).
    An edge joins consecutive vertices, so its length is the sum of
    their tangent lengths. The exterior turns then close the polygon.

    Angles alone generally do not determine a unique polygon.
    No incircle or extra equality is implied in the student's problem.
    """
    angles = tuple(interior(a) for a in angles)
    count = len(angles)
    radius = positive(radius, "Radius")
    if count < 3 or abs(sum(angles) - 180 * (count - 2)) > EPSILON:
        raise ValueError("Invalid polygon angle total")
    tangents = [radius / math.tan(math.radians(a / 2)) for a in angles]
    vertices = [(0.0, 0.0)]
    direction = 0.0
    for i in range(count):
        following = (i + 1) % count
        length = tangents[i] + tangents[following]
        end = polar(vertices[-1], length, direction)
        if following == 0:
            if distance(end, vertices[0]) > EPSILON * sum(tangents):
                raise ValueError("Polygon construction did not close")
        else:
            vertices.append(end)
        direction += 180 - angles[following]
    return tuple(vertices)