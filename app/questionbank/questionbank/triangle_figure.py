"""Public mathematical figures for general triangle teaching.

Role: contracts, clean · Part of: questionbank/geometry · Pure

Coordinates are Cartesian with y increasing upwards.

A side is identified by its opposite vertex. Angles are identified
by their vertex within this triangle. Visible labels are supplied by
the author. No lengths or angles are automatically revealed.

The public figure is JSON-compatible and contains no answer fields.
Worksheet Studio owns positioning, colour and typography.
"""

import math

from . import geometry_constructions as geo


# ---- Rules (do not tune) ---------------------------------------------

KIND = "triangle_geometry"
VERSION = 1
FOCUS_MODES = (
    "opposite",  # Highlight the angle and its opposite side.
    "included",  # Highlight the included angle only.
    "unknown",   # Highlight the side being sought.
    "arms",      # Highlight both arms and their included angle.
    "angle",     # Identify an angle without revealing its opposite.
    "side",      # Identify a side without revealing its opposite angle.
)
ANGLE_TOLERANCE = 1e-7


# ---- Mathematical identities -----------------------------------------

def vertex_names(names):
    names = tuple(names)
    if len(names) != 3 or len(set(names)) != 3:
        raise ValueError("A triangle needs three distinct vertices")
    for name in names:
        if (not isinstance(name, str) or len(name) != 1
                or not "A" <= name <= "Z"):
            raise ValueError("Use single uppercase vertex identities")
    return names


def opposite(names, vertex):
    names = vertex_names(names)
    if vertex not in names:
        raise ValueError("Unknown opposite vertex")
    return tuple(n for n in names if n != vertex)


def arms(names, vertex):
    return tuple((vertex, n) for n in opposite(names, vertex))


def checked_point(p):
    try:
        x, y = p
        x, y = float(x), float(y)
    except (TypeError, ValueError):
        raise ValueError("Expected a two-dimensional point")
    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("Expected finite triangle coordinates")
    return (x, y)


def checked_points(vertices, names="ABC"):
    names = vertex_names(names)
    if isinstance(vertices, dict):
        if set(vertices) != set(names):
            raise ValueError("Vertex mapping does not match identities")
        points = {n: checked_point(vertices[n]) for n in names}
    else:
        vertices = tuple(vertices)
        if len(vertices) != 3:
            raise ValueError("Expected three triangle coordinates")
        points = dict(zip(names, map(checked_point, vertices)))

    a, b, c = (points[n] for n in names)
    lengths = (geo.distance(a, b), geo.distance(b, c),
               geo.distance(c, a))
    longest = max(lengths)
    if min(lengths) <= 0 or not math.isfinite(longest):
        raise ValueError("Triangle vertices must be distinct and finite")

    u = ((b[0]-a[0])/longest, (b[1]-a[1])/longest)
    v = ((c[0]-a[0])/longest, (c[1]-a[1])/longest)
    if abs(u[0]*v[1]-u[1]*v[0]) <= 1e-12:
        raise ValueError("Triangle is degenerate or numerically unstable")
    return points


def side_length(points, vertex):
    i, j = opposite(tuple(points), vertex)
    return geo.distance(points[i], points[j])


def interior_angle(points, vertex):
    i, j = opposite(tuple(points), vertex)
    return geo.angle(points[i], points[vertex], points[j])


# ---- Transformations --------------------------------------------------

def transform(vertices, names="ABC", rotation=0, reflected=False,
              centre=(0, 0)):
    """Apply reflection across a vertical axis, then anticlockwise turn."""
    points = checked_points(vertices, names)
    cx, cy = checked_point(centre)
    angle = math.radians(float(rotation))
    if not math.isfinite(angle):
        raise ValueError("Rotation must be finite")
    c, s = math.cos(angle), math.sin(angle)
    result = {}
    for n, (x, y) in points.items():
        x, y = x-cx, y-cy
        if reflected:
            x = -x
        result[n] = (cx+x*c-y*s, cy+x*s+y*c)
    return checked_points(result, names)


# ---- Visible information ---------------------------------------------

def visible_labels(values, names):
    result = {}
    for key, value in (values or {}).items():
        if key not in names:
            raise ValueError("Label refers to an unknown vertex")
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, (str, int, float)):
            raise ValueError("Expected a visible mathematical label")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Label must be finite")
        value = str(value).strip()
        if not value:
            raise ValueError("Use None to withhold an empty label")
        result[key] = value
    return result


def triangle_figure(vertices, names="ABC", sides=None, angles=None,
                    arcs=(), rights=(), focus=None, show_names=True,
                    show_fill=True):
    """Build a public geometric triangle without private solution data.

    vertices    three mathematical points, ordered or named
    names       three persistent vertex identities
    sides       opposite vertex -> visible measurement or unknown
    angles      vertex -> visible angle measurement or unknown
    arcs        additional vertices with unlabelled interior arcs
    rights      vertices with verified right-angle markers
    focus       optional (teaching relationship, vertex)
    show_names  whether vertex identities should be printed
    show_fill   whether the interior should retain its background
    """
    names = vertex_names(names)
    points = checked_points(vertices, names)
    sides = visible_labels(sides, names)
    angles = visible_labels(angles, names)
    arcs = set(arcs) | set(angles)
    rights = set(rights)

    if not (arcs | rights).issubset(names):
        raise ValueError("Unknown angle marker vertex")
    if arcs & rights:
        raise ValueError("Choose an arc or a right-angle square")
    for vertex in rights:
        if abs(interior_angle(points, vertex)-90) > ANGLE_TOLERANCE:
            raise ValueError("Right-angle square requires a true right angle")

    emphasis = None
    if focus is not None:
        try:
            mode, vertex = focus
        except (TypeError, ValueError):
            raise ValueError("Expected a focus mode and vertex")
        if mode not in FOCUS_MODES or vertex not in names:
            raise ValueError("Unknown triangle teaching focus")
        emphasis = {"mode": mode, "vertex": vertex}
        if mode in ("opposite", "included", "arms", "angle"):
            if vertex not in rights:
                arcs.add(vertex)

    if type(show_names) is not bool or type(show_fill) is not bool:
        raise ValueError("Visibility flags must be boolean")

    return {
        "kind": KIND,
        "version": VERSION,
        "vertices": list(names),
        "points": {n: list(points[n]) for n in names},
        "sides": sides,
        "angles": angles,
        "arcs": [n for n in names if n in arcs],
        "rights": [n for n in names if n in rights],
        "focus": emphasis,
        "show_names": show_names,
        "show_fill": show_fill,
    }


def comparison(figures):
    """Declare a shared Cartesian viewing frame for linked figures.

    The caller supplies figures already constructed in compatible
    coordinate systems. Coordinates are never independently normalised.
    """
    figures = list(figures)
    if len(figures) < 2:
        raise ValueError("A comparison requires at least two figures")
    for figure in figures:
        if (figure.get("kind") != KIND or
                figure.get("version") != VERSION):
            raise ValueError("Expected compatible triangle figures")
        checked_points(figure["points"], figure["vertices"])

    return {
        "kind": "triangle_comparison",
        "version": VERSION,
        "figures": figures,
        "shared_frame": True,
    }