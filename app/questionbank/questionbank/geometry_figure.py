"""Public mathematical figures for connected plane geometry.

Role: contracts, clean · Part of: questionbank/geometry · Pure

A construction supplies named Cartesian points, positive y upwards.
The author explicitly selects visible geometry and mathematical marks.

Only referenced points enter the public figure. Mathematical answers,
private construction parameters and unused auxiliary points stay out.

Worksheet Studio owns projection, colour, typography and layout.
"""

import math

from . import geometry_constructions as geo


# ---- Contract rules --------------------------------------------------

KIND = "composite_geometry"
VERTICES = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
VERSION = 1
EPSILON = 1e-8
ANGLE_TOLERANCE = 1e-6

ROLES = ("boundary", "construction", "highlight", "guide")
TONES = ("green", "peach", "faint")


def need(condition, message):
    if not condition:
        raise ValueError(message)


def identity(name):
    if type(name) is str and name in VERTICES:
        return name
    need(isinstance(name, str) and name.isascii()
         and name.isalpha() and name.isupper() and len(name) == 1,
         "Expected a single uppercase vertex identity")
    return name


def names(value, count=None):
    result = tuple(identity(n) for n in value)
    if count is not None:
        need(len(result) == count, "Unexpected vertex count")
    need(len(set(result)) == len(result), "Repeated vertex identity")
    return result


def visible_label(value):
    if value is None:
        return None
    need(not isinstance(value, bool)
         and isinstance(value, (str, int, float)),
         "Expected visible mathematical text")
    if isinstance(value, float):
        need(math.isfinite(value), "Non-finite label")
    value = str(value).strip()
    need(bool(value), "Use None to withhold a label")
    return value


def point(value):
    try:
        x, y = value
        x, y = float(x), float(y)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Expected a two-dimensional point")
    need(math.isfinite(x) and math.isfinite(y),
         "Expected finite coordinates")
    return [x, y]


# ---- Authoring vocabulary --------------------------------------------

def segment(ends, role="boundary", label=None, away=None):
    """One visible edge, optionally carrying a length or expression."""
    ends = names(ends, 2)
    need(role in ROLES, "Unknown segment role")
    result = {"ends": list(ends), "role": role}
    if label is not None:
        result["label"] = visible_label(label)
    if away is not None:
        need(label is not None, "An unlabelled edge needs no label guide")
        need(away not in ends, "Label guide cannot be an endpoint")
        result["away"] = identity(away)
    return result


def angle(vertices, label=None, reflex=False, accent=False, tone=None):
    """An angle specified by three points, with the vertex in the middle."""
    vertices = names(vertices, 3)
    need(type(reflex) is bool and type(accent) is bool,
         "Angle options must be boolean")
    result = {"vertices": list(vertices)}
    if label is not None:
        result["label"] = visible_label(label)
    if reflex:
        result["reflex"] = True
    if accent:
        result["accent"] = True
    if tone is not None:
        need(tone in TONES, "Unknown sector tone")
        result["tone"] = tone
    return result


def fill(vertices, tone="green"):
    vertices = names(vertices)
    need(len(vertices) >= 3, "Expected a polygon")
    need(tone in TONES, "Unknown fill tone")
    return {"vertices": list(vertices), "tone": tone}


def group(edges, count=1):
    """An equality or parallel group sharing a visible mark count."""
    edges = [list(names(edge, 2)) for edge in edges]
    need(len(edges) >= 2, "A relationship needs at least two edges")
    need(type(count) is int and count > 0,
         "Expected a positive mark count")
    need(len({tuple(sorted(e)) for e in edges}) == len(edges),
         "Repeated edge in relationship")
    return {"edges": edges, "count": count}


def arc(route, centre="O", role="highlight"):
    """Part of a drawn circle, named by its ends and a point it passes.

    ADB is the arc from A to B through D, so the route stays correct when
    the whole figure is rotated or reflected.
    """
    a, through, b = names(route, 3)
    need(role in ROLES, "Unknown arc role")
    return {"ends": [a, b], "through": through,
            "centre": identity(centre), "role": role}


# ---- Independent mathematical relationships --------------------------

def vector(points, edge):
    a, b = (points[n] for n in edge)
    return b[0] - a[0], b[1] - a[1]


def length(points, edge):
    return math.hypot(*vector(points, edge))


def parallel(points, first, second):
    ux, uy = vector(points, first)
    vx, vy = vector(points, second)
    scale = math.hypot(ux, uy) * math.hypot(vx, vy)
    return scale > 0 and abs(ux * vy - uy * vx) <= EPSILON * scale


def on_line(p, a, b):
    ux, uy = b[0] - a[0], b[1] - a[1]
    vx, vy = p[0] - a[0], p[1] - a[1]
    size = math.hypot(ux, uy)
    return abs(ux * vy - uy * vx) <= (
        EPSILON * size * max(size, math.hypot(vx, vy))
    )


def covered(points, segments, edge):
    """Check actual coverage, including subdivided straight edges.

    A full line AB covers AD when D lies between A and B.
    Consecutive segments AD and DB also cover AB.
    A genuine gap is never treated as a drawn arm.
    """
    a, b = (points[n] for n in edge)
    dx, dy = b[0] - a[0], b[1] - a[1]
    squared = dx * dx + dy * dy
    need(squared > 0, "A visible arm needs distinct endpoints")

    def parameter(p):
        return ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / squared

    intervals = []
    for row in segments:
        p, q = (points[n] for n in row["ends"])
        if on_line(p, a, b) and on_line(q, a, b):
            intervals.append(sorted((parameter(p), parameter(q))))

    reached = 0.0
    for lo, hi in sorted(intervals):
        if hi < reached:
            continue
        if lo > reached + EPSILON:
            break
        reached = max(reached, hi)
        if reached >= 1 - EPSILON:
            return True
    return False


def check_relationships(points, segments, groups, relation):
    used_counts = set()
    used_edges = set()

    for row in groups:
        count = row["count"]
        need(count not in used_counts,
             "Different groups must have different mark counts")
        used_counts.add(count)
        first = row["edges"][0]

        for edge in row["edges"]:
            key = tuple(sorted(edge))
            need(key not in used_edges,
                 "An edge cannot belong to two groups of the same kind")
            used_edges.add(key)
            need(covered(points, segments, edge),
                 "A marked edge must be drawn")

            if relation == "equal":
                need(math.isclose(length(points, first),
                                  length(points, edge),
                                  rel_tol=EPSILON, abs_tol=0),
                     "Equality ticks require equal lengths")
            else:
                need(parallel(points, first, edge),
                     "Parallel marks require parallel lines")

        if relation == "parallel":
            edges = row["edges"]
            for i, edge in enumerate(edges):
                a, b = (points[n] for n in edge)
                for other in edges[i + 1:]:
                    need(not on_line(points[other[0]], a, b),
                         "Parallel lines must be distinct")


def check_angle(points, segments, vertices, right=False, reflex=False):
    a, v, b = vertices
    need(covered(points, segments, (v, a))
         and covered(points, segments, (v, b)),
         "Both angle arms must be drawn")
    opening = geo.angle(points[a], points[v], points[b])
    need(opening > ANGLE_TOLERANCE, "Degenerate angle")
    if right:
        need(abs(opening - 90) <= ANGLE_TOLERANCE,
             "A right-angle marker requires perpendicular arms")
    if reflex:
        need(opening < 180 - ANGLE_TOLERANCE,
             "A straight angle has no reflex alternative")


def check_fill(points, row):
    vertices = [points[n] for n in row["vertices"]]
    origin = vertices[0]
    relative = [(x - origin[0], y - origin[1]) for x, y in vertices]
    scale = max(math.hypot(x, y) for x, y in relative)
    twice_area = sum(
        a[0] * b[1] - a[1] * b[0]
        for a, b in zip(relative, relative[1:] + relative[:1])
    )
    need(abs(twice_area) > EPSILON * scale * scale,
         "A polygon fill requires positive area")


def check_arc(points, circles, row):
    """The arc must lie on a circle that is drawn."""
    centre = row["centre"]
    route = row["ends"] + [row["through"]]
    need(centre not in route, "An arc cannot pass through its centre")
    radii = [geo.distance(points[centre], points[n]) for n in route]
    drawn = [geo.distance(points[c], points[p])
             for c, p in circles if c == centre]
    need(any(all(math.isclose(r, size, rel_tol=EPSILON) for r in radii)
             for size in drawn),
         "A highlighted arc must lie on a drawn circle")


# ---- Public projection ------------------------------------------------

def figure(points, segments, *, names_visible=(), angles=(),
           rights=(), ticks=(), parallels=(), fills=(),
           circles=(), arcs=(), dots=(), shared=False):
    """Construct a JSON-compatible student-facing geometric figure.

    String edges such as AB are shorthand for ordinary boundary segments.
    Angle triples such as ABC always identify B as the vertex.

    Only points needed by explicitly selected components are retained.
    """
    need(isinstance(points, dict), "Expected named mathematical points")
    need(type(shared) is bool, "Expected a boolean shared flag")

    edges = [
        segment(**row) if isinstance(row, dict) else segment(row)
        for row in segments
    ]
    angle_rows = [
        angle(**row) if isinstance(row, dict) else angle(row)
        for row in angles
    ]
    right_rows = [list(names(row, 3)) for row in rights]
    equal_rows = [group(**row) for row in ticks]
    parallel_rows = [group(**row) for row in parallels]
    fill_rows = [
        fill(**row) if isinstance(row, dict) else fill(row)
        for row in fills
    ]
    circle_rows = [list(names(row, 2)) for row in circles]
    arc_rows = [
        arc((row["ends"][0], row["through"], row["ends"][1]),
            row["centre"], row["role"])
        for row in arcs
    ]
    visible = list(names(names_visible))
    dot_names = list(names(dots))

    need(edges or circle_rows, "Expected visible geometric components")

    required = set(visible + dot_names)
    edge_keys = set()
    for row in edges:
        key = tuple(sorted(row["ends"]))
        need(key not in edge_keys, "Repeated segment")
        edge_keys.add(key)
        required.update(row["ends"])
        if "away" in row:
            required.add(row["away"])

    for row in angle_rows + fill_rows:
        required.update(row["vertices"])
    for row in arc_rows:
        required.update(row["ends"] + [row["through"], row["centre"]])
    for row in right_rows + circle_rows:
        required.update(row)
    for row in equal_rows + parallel_rows:
        for edge in row["edges"]:
            required.update(edge)

    need(required <= set(points), "Unknown mathematical vertex")
    public = {n: point(points[n]) for n in sorted(required)}
    need(len({tuple(p) for p in public.values()}) == len(public),
         "Distinct public vertices must have distinct positions")

    for row in edges:
        size = length(public, row["ends"])
        need(math.isfinite(size) and size > 0, "Invalid segment length")

    for centre, through in circle_rows:
        radius = geo.distance(public[centre], public[through])
        need(math.isfinite(radius) and radius > 0, "Invalid circle")

    seen_arcs = set()
    for row in arc_rows:
        key = (row["centre"], tuple(sorted(row["ends"])), row["through"])
        need(key not in seen_arcs, "Repeated arc")
        seen_arcs.add(key)
        check_arc(public, circle_rows, row)

    seen_angles = set()
    for row in angle_rows:
        a, v, b = row["vertices"]
        reflex = row.get("reflex", False)
        key = (v, tuple(sorted((a, b))), reflex)
        need(key not in seen_angles, "Repeated angle")
        seen_angles.add(key)
        check_angle(public, edges, row["vertices"], reflex=reflex)

    for row in right_rows:
        a, v, b = row
        key = (v, tuple(sorted((a, b))), False)
        need(key not in seen_angles, "Repeated angle annotation")
        seen_angles.add(key)
        check_angle(public, edges, row, right=True)

    check_relationships(public, edges, equal_rows, "equal")
    check_relationships(public, edges, parallel_rows, "parallel")
    for row in fill_rows:
        check_fill(public, row)

    result = {
        "kind": KIND,
        "version": VERSION,
        "points": public,
        "segments": edges,
    }
    options = (
        ("names", visible),
        ("angles", angle_rows),
        ("rights", right_rows),
        ("ticks", equal_rows),
        ("parallels", parallel_rows),
        ("fills", fill_rows),
        ("circles", circle_rows),
        ("arcs", arc_rows),
        ("dots", dot_names),
        ("shared", shared),
    )
    for key, value in options:
        if value:
            result[key] = value
    return result


def validate(public):
    """Rebuild and validate a stored public figure without its model."""
    need(isinstance(public, dict), "Expected a public figure")
    need(public.get("kind") == KIND, "Unknown composite geometry kind")
    need(type(public.get("version")) is int
         and public["version"] == VERSION,
         "Unsupported composite geometry version")
    need("points" in public and "segments" in public,
         "Incomplete composite figure")

    try:
        rebuilt = figure(
            public["points"], public["segments"],
            names_visible=public.get("names", ()),
            angles=public.get("angles", ()),
            rights=public.get("rights", ()),
            ticks=public.get("ticks", ()),
            parallels=public.get("parallels", ()),
            fills=public.get("fills", ()),
            circles=public.get("circles", ()),
            arcs=public.get("arcs", ()),
            dots=public.get("dots", ()),
            shared=public.get("shared", False),
        )
    except (TypeError, KeyError, IndexError, OverflowError) as exc:
        raise ValueError("Malformed composite geometry") from exc
    need(rebuilt == public, "Unexpected fields or unused public data")
    return True