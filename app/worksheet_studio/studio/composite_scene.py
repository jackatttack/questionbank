"""Shared rendering for connected plane geometry.

Role: present · Part of: worksheet_studio/geometry · Pure

Consumes QuestionBank's composite_geometry public contract.
Mathematical points are projected together in one frame.

No topic generator or experimental gallery is required.
"""

import math

from questionbank import geometry_figure

from .geometry_scene import Scene, point
from . import geometry_layout as layout_tools
from . import geometry_marks as marks
from . import geometry_label_layout as labels


# ---- Settings (editable) ---------------------------------------------

MARGIN_X = 59
MARGIN_Y = 38

NAME_SIZE = 14
NAME_DISTANCE = 15
ANGLE_SIZE = 14
ARC_RADIUS = 19
LABEL_DISTANCE = 39
REFLEX_PARTNER = 1.45   # reflex arc size when both angles are marked
SHALLOW = 40               # triangles too flat for a label to move far
RIGHT_SIZE = 11
SIDE_SIZE = 15
SIDE_DISTANCE = 17

# A name beside a circle points straight out from the centre when its usual
# place is further round than this many degrees.
CIRCLE_NAME_TURN = 35

TONES = {
    "green": "#d7eade",
    "peach": "#f7dfcf",
    "faint": "#f0f4ed",
}


# ---- Projection ------------------------------------------------------

def projected(figure, circle_radius=None):
    """Fit every public vertex and the full extent of each circle.

    circle_radius draws the first circle at that size in scene units, which
    gives the fixed-size labels and marks more room around them.
    """
    raw = figure["points"]
    frame_points = list(raw.values())

    for centre, through in figure.get("circles", ()):
        x, y = raw[centre]
        radius = layout_tools.distance(raw[centre], raw[through])
        frame_points.extend([
            (x - radius, y), (x + radius, y),
            (x, y - radius), (x, y + radius),
        ])

    frame = layout_tools.Frame(frame_points, MARGIN_X, MARGIN_Y)
    points = frame.named(raw)
    if circle_radius is not None:
        centre, through = figure["circles"][0]
        zoom = circle_radius / layout_tools.distance(
            points[centre], points[through])
        points = {n: (x * zoom, y * zoom) for n, (x, y) in points.items()}
    return points


def between(a, b, fraction):
    return tuple(x + fraction * (y - x) for x, y in zip(a, b))


def segment_parameter(p, a, b):
    """Return the position along AB when p lies on the segment."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    squared = dx * dx + dy * dy
    if squared <= 0:
        return None
    x, y = p[0] - a[0], p[1] - a[1]
    if abs(x * dy - y * dx) > 1e-7 * squared:
        return None
    t = (x * dx + y * dy) / squared
    if -1e-7 <= t <= 1 + 1e-7:
        return max(0.0, min(1.0, t))
    return None


# ---- Vertex names ----------------------------------------------------

def incident_directions(name, points, segments):
    """Find all visible rays, including intermediate points on lines."""
    origin = points[name]
    directions = []
    for row in segments:
        a, b = (points[n] for n in row["ends"])
        if segment_parameter(origin, a, b) is None:
            continue
        for target in (a, b):
            if layout_tools.distance(origin, target) <= 1e-7:
                continue
            value = marks.direction(origin, target) % 360
            if not any(abs((value - old + 180) % 360 - 180) < 1e-6
                       for old in directions):
                directions.append(value)
    return sorted(directions)


def turn_between(a, b):
    """Smaller turn between two directions, in degrees."""
    return abs((a - b + 180) % 360 - 180)


def circle_direction(name, points, circles):
    """Straight out from the centre, or None for a point not on a circle."""
    for centre, through in circles:
        radius = layout_tools.distance(points[centre], points[through])
        reach = layout_tools.distance(points[centre], points[name])
        if abs(reach - radius) <= 1e-6 * radius:
            return marks.direction(points[centre], points[name])
    return None


def name_direction(name, points, segments, centre, angles=(), circles=()):
    """Prefer a large free sector facing away from the figure.

    A point on a circle keeps its name outside the circle, unless a line
    such as a tangent or an extended side already uses that space.
    """
    usual = free_direction(name, points, segments, centre, angles)
    radial = circle_direction(name, points, circles)
    if radial is None or turn_between(usual, radial) <= CIRCLE_NAME_TURN:
        return usual
    rays = incident_directions(name, points, segments)
    if any(turn_between(ray, radial) < CIRCLE_NAME_TURN for ray in rays):
        return usual
    return radial


def free_direction(name, points, segments, centre, angles=()):
    """The middle of the best gap between the lines at a point."""
    origin = points[name]
    rays = incident_directions(name, points, segments)

    if layout_tools.distance(origin, centre) > 1e-7:
        outward = marks.direction(centre, origin)
    else:
        outward = 0

    if not rays:
        return outward
    if len(rays) == 1:
        return rays[0] + 180

    occupied = []
    for row in angles:
        a, v, b = row["vertices"]
        if v != name:
            continue
        start, sweep = marks.sector_angles(
            points[a], points[v], points[b], row.get("reflex", False))
        occupied.append((start, sweep))

    def inside(direction, start, sweep):
        if sweep > 0:
            return (direction - start) % 360 < sweep
        return (start - direction) % 360 < -sweep

    choices = []
    for a, b in zip(rays, rays[1:] + [rays[0] + 360]):
        opening = b - a
        middle = a + opening / 2
        alignment = math.cos(math.radians(middle - outward))
        blocked = any(inside(middle, start, sweep)
                      for start, sweep in occupied)
        score = opening + 35 * alignment - (360 if blocked else 0)
        choices.append((score, middle))

    return max(choices)[1]


# ---- Highlighted arcs ------------------------------------------------

def draw_arcs(scene, figure, points):
    """Draw each named route over its circle, on top of the outline."""
    for row in figure.get("arcs", ()):
        first, last = row["ends"]
        centre = points[row["centre"]]
        start, end, passing = (
            marks.direction(centre, points[n])
            for n in (first, last, row["through"]))
        sweep = (end - start) % 360
        if (passing - start) % 360 > sweep:
            sweep -= 360
        scene.arc("arc_" + first + row["through"] + last, centre,
                  layout_tools.distance(centre, points[first]),
                  start, sweep, row["role"])


# ---- Mathematical relationships -------------------------------------

def parallel_position(edge, points, count):
    """Find space for chevrons away from intermediate vertices."""
    a, b = (points[n] for n in edge)
    size = layout_tools.distance(a, b)
    occupied = [0.0, 1.0]

    for p in points.values():
        t = segment_parameter(p, a, b)
        if t is not None:
            occupied.append(t)

    locations = sorted(set(occupied))
    candidates = []
    for left, right in zip(locations, locations[1:]):
        if right - left < 1e-7:
            continue
        centre = (left + right) / 2
        clearance = (right - left) * size / 2
        candidates.append((clearance, -abs(centre - .5), centre))

    if not candidates:
        raise ValueError("No room for a parallel mark")

    return max(candidates)[2]


def draw_relationships(scene, figure, points):
    for row in figure.get("parallels", ()):
        edges = row["edges"]
        count = row["count"]
        a, b = (points[n] for n in edges[0])
        reference = layout_tools.unit(a, b)

        for edge in edges:
            a, b = (points[n] for n in edge)
            direction = layout_tools.unit(a, b)
            if sum(x * y for x, y in zip(direction, reference)) < 0:
                a, b = b, a
                oriented = edge[::-1]
            else:
                oriented = edge

            fraction = parallel_position(oriented, points, count)
            centre = between(a, b, fraction)
            shift = -(count - 1) * marks.PARALLEL_GAP / 2
            centre = layout_tools.along(centre, reference, shift)
            marks.parallel_mark(
                scene, "parallel_" + "".join(edge),
                centre, marks.direction(a, b), count)

    for row in figure.get("ticks", ()):
        for edge in row["edges"]:
            a, b = (points[n] for n in edge)
            marks.ticks(scene, "tick_" + "".join(edge),
                        a, b, row["count"])

    for vertices in figure.get("rights", ()):
        first, vertex, second = (points[n] for n in vertices)
        shortest = min(layout_tools.distance(vertex, first),
                       layout_tools.distance(vertex, second))
        marks.right_corner(
            scene, "right_" + "".join(vertices),
            first, vertex, second, min(RIGHT_SIZE, shortest * .23))


# ---- Angle annotations -----------------------------------------------

def angle_size(row, points):
    """Choose a radius and label distance from the visible geometry."""
    a, v, b = (points[n] for n in row["vertices"])
    shortest = min(layout_tools.distance(v, a),
                   layout_tools.distance(v, b))
    start, sweep = marks.sector_angles(
        a, v, b, row.get("reflex", False))
    opening = abs(sweep)

    radius = min(ARC_RADIUS, shortest * .20)
    radius = max(min(9, shortest * .16), radius)

    label = row.get("label", "")
    if not label:
        return radius, LABEL_DISTANCE

    width = sum(.3 if c == " " else .4 if c == "°" else .55
                for c in label) * ANGLE_SIZE
    half_angle = math.radians(min(180, opening) / 2)
    needed = (width / 2 + 3) / max(.1, math.sin(half_angle))

    distance = max(radius + 13, needed)
    preferred = min(LABEL_DISTANCE, shortest * .45)
    distance = max(distance, preferred)
    return radius, distance


def closing_edge(row, figure, points):
    """Distance along the bisector to a drawn line joining both arm ends."""
    a, v, b = row["vertices"]
    if row.get("reflex") or not any(
            {a, b} == set(edge["ends"]) for edge in figure["segments"]):
        return None
    start, sweep = marks.sector_angles(points[a], points[v], points[b])
    ahead = point((0, 0), 1, start + sweep / 2)
    along = layout_tools.unit(points[a], points[b])
    normal = -along[1], along[0]
    reach = [points[a][i] - points[v][i] for i in (0, 1)]
    return abs((reach[0] * normal[0] + reach[1] * normal[1])
               / (ahead[0] * normal[0] + ahead[1] * normal[1]))


def open_direction(row, points, segments, start, sweep):
    """Middle of the widest gap when another line splits a marked angle."""
    vertex = row["vertices"][1]
    inside = []
    for ray in incident_directions(vertex, points, segments):
        turn = (ray - start) % 360 if sweep > 0 else (start - ray) % 360
        if 1 < turn < abs(sweep) - 1:
            inside.append(turn)
    if not inside:
        return None
    edges = [0.0] + sorted(inside) + [abs(sweep)]
    low, high = max(zip(edges, edges[1:]), key=lambda gap: gap[1] - gap[0])
    middle = (low + high) / 2
    return start + (middle if sweep > 0 else -middle)


def curve_through(row, figure, points):
    """Radius of a circle whose curve runs through this marked angle.

    That happens where one arm is a tangent: the curve itself sets off
    between the two arms. Other angles return None.
    """
    a, v, b = row["vertices"]
    for centre, through in figure.get("circles", ()):
        radius = layout_tools.distance(points[centre], points[through])
        outward = circle_direction(v, points, [(centre, through)])
        if outward is None:
            continue
        for arm in (a, b):
            ray = marks.direction(points[v], points[arm])
            if abs(turn_between(ray, outward) - 90) < 1e-4:
                return radius
    return None


def has_smaller_partner(row, rows):
    """True for a reflex angle whose smaller angle is also marked."""
    return bool(row.get("reflex")) and any(
        not other.get("reflex")
        and other["vertices"][1] == row["vertices"][1]
        and set(other["vertices"]) == set(row["vertices"])
        for other in rows)


def draw_angles(scene, figure, points):
    rows = figure.get("angles", ())
    for row in rows:
        vertices = row["vertices"]
        first, vertex, second = (points[n] for n in vertices)
        radius, distance = angle_size(row, points)
        edge = (closing_edge(row, figure, points)
                if figure.get("circles") and "label" in row else None)
        if edge is not None and distance > 0.62 * edge:
            # Keep the label inside a thin triangle in a circle.
            radius = min(radius, 0.3 * edge)
            distance = max(radius + 11, 0.62 * edge)
        if has_smaller_partner(row, rows):
            # Two different arcs, not one that looks like a whole circle.
            radius *= REFLEX_PARTNER
            distance = max(distance, radius + 13)
        key = "angle_" + "".join(vertices)
        if row.get("reflex"):
            key += "_reflex"

        start, sweep = marks.angle(
            scene, key, first, vertex, second,
            label=row.get("label"),
            radius=radius,
            distance=distance,
            reflex=row.get("reflex", False),
            colour=TONES.get(row.get("tone")),
            accent=row.get("accent", False),
            size=ANGLE_SIZE,
        )

        if row.get("label") is not None:
            node = scene.nodes[-1]
            split = (open_direction(row, points, figure["segments"],
                                    start, sweep)
                     if figure.get("circles") else None)
            if split is not None:
                node["position"] = list(point(vertex, distance, split))
            shortest = min(layout_tools.distance(vertex, first),
                           layout_tools.distance(vertex, second))
            node["placement"] = {
                "kind": "sector",
                "origin": list(vertex),
                "direction": list(layout_tools.unit(vertex, node["position"])),
                "start": start,
                "sweep": sweep,
                "radius": radius,
                "limit": max(distance + 6, min(distance + 36,
                                                shortest * .80)),
                "sector": list(vertices),
            }
            if edge is not None and edge < SHALLOW:
                # Never move the label out through the far side.
                node["placement"]["limit"] = min(
                    node["placement"]["limit"], 0.9 * edge)
            curve = curve_through(row, figure, points)
            if curve is not None:
                node["placement"]["search_to"] = min(
                    0.95 * curve, 0.85 * shortest)


# ---- Public renderer -------------------------------------------------

def raw_scene(figure, circle_radius=None):
    """Construct the complete drawing before physical-width positioning."""
    geometry_figure.validate(figure)
    points = projected(figure, circle_radius)
    scene = Scene(geometry_figure.KIND)
    segments = figure["segments"]
    centre = layout_tools.centre_of(points.values())

    for index, row in enumerate(figure.get("fills", ())):
        marks.shade(
            scene, "fill_%d" % index,
            [points[n] for n in row["vertices"]],
            TONES[row["tone"]])

    for index, (centre_name, through) in enumerate(
            figure.get("circles", ())):
        origin = points[centre_name]
        radius = layout_tools.distance(origin, points[through])
        scene.circle("circle_%d" % index, origin, radius)
    draw_arcs(scene, figure, points)

    for row in segments:
        a, b = row["ends"]
        scene.line("edge_" + a + b, points[a], points[b], row["role"])

    draw_relationships(scene, figure, points)
    draw_angles(scene, figure, points)

    for name in figure.get("dots", ()):
        scene.dot("dot_" + name, points[name])

    for row in segments:
        if "label" not in row:
            continue
        a, b = row["ends"]
        away = points[row["away"]] if "away" in row else centre
        distance = SIDE_DISTANCE
        if figure.get("circles") and len(row["label"]) > 7:
            # A long expression beside a steep line needs to stand clear.
            slope = layout_tools.unit(points[a], points[b])
            distance += abs(slope[1]) * len(row["label"]) * SIDE_SIZE * .22
        position = layout_tools.outside(
            points[a], points[b], away, distance)
        scene.label("length_" + a + b, position, row["label"],
                    size=SIDE_SIZE)
        midpoint = layout_tools.middle(points[a], points[b])
        scene.nodes[-1]["placement"] = {
            "kind": "side",
            "direction": list(layout_tools.unit(midpoint, position)),
            "tangent": list(layout_tools.unit(points[a], points[b])),
            "length": layout_tools.distance(points[a], points[b]),
        }

    for name in figure.get("names", ()):
        direction = name_direction(
            name, points, segments, centre, figure.get("angles", ()),
            figure.get("circles", ()))
        scene.label("name_" + name,
                    point(points[name], NAME_DISTANCE, direction),
                    name, size=NAME_SIZE)
        node = scene.nodes[-1]
        node["placement"] = {
            "kind": "name",
            "origin": list(points[name]),
            "direction": list(layout_tools.unit(
                points[name], node["position"])),
        }

    result = layout_tools.trim(scene.result())
    result["schematic"] = False
    return result


def inspect_layout(figure, width=204):
    """Position labels at the intended width and retain diagnostics."""
    result = labels.solve(raw_scene(figure), width)
    result["issues"] = result["after"]
    return result


def layout(figure, width=204):
    """Return a positioned public scene at the actual output width."""
    return inspect_layout(figure, width)["scene"]


def fitted(figure, max_width, max_height, circle_radius=None):
    """Calculate print size before solving label clearance."""
    scene = raw_scene(figure, circle_radius)
    width = min(max_width,
                max_height * scene["width"] / scene["height"])
    result = labels.solve(scene, width)
    result["width"] = width
    result["issues"] = result["after"]
    return result