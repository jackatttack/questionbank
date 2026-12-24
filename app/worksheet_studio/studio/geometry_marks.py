"""Shared mathematical decorations for vector geometry scenes.

Role: present · Part of: worksheet_studio/geometry · Pure

All points are already fitted screen coordinates, positive y down.
Screen directions and sweeps are in degrees.

These functions append named nodes to an existing Scene.
They do not fit, transform or trim a complete illustration.
"""

import math

from .geometry_scene import point
from .geometry_layout import along, middle, unit


# ---- Settings (editable) ---------------------------------------------

ARROW_SIZE = 6.5       # length of each arrowhead arm
ARROW_ANGLE = 25       # half-opening of an arrowhead in degrees
PARALLEL_GAP = 5.0     # spacing between repeated chevrons


# ---- Directions and sectors ------------------------------------------

def direction(a, b):
    """Screen-space direction of the ray from a through b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    if dx == 0 and dy == 0:
        raise ValueError("A direction needs two distinct points")
    return math.degrees(math.atan2(dy, dx))


def sector_angles(first, vertex, second, reflex=False):
    """Return the start and signed sweep between two drawn rays.

    The default selects the smaller opening. A reflex request selects
    the complementary opening. Straight angles have no reflex choice.
    """
    start = direction(vertex, first)
    end = direction(vertex, second)
    sweep = (end - start + 180) % 360 - 180
    if abs(sweep) < 1e-9:
        raise ValueError("The angle arms point in the same direction")
    if reflex:
        if abs(abs(sweep) - 180) < 1e-9:
            raise ValueError("A straight angle has no reflex alternative")
        sweep += -360 if sweep > 0 else 360
    return start, sweep


# ---- Arrowheads and parallel marks -----------------------------------

def arrow(scene, name, tip, screen_dir, role="angle", size=ARROW_SIZE):
    for i, offset in enumerate((-ARROW_ANGLE, ARROW_ANGLE)):
        tail = point(tip, size, screen_dir + 180 + offset)
        scene.line("%s_%d" % (name, i), tail, tip, role)


def parallel_mark(scene, name, pt, direction, count=2):
    """Chevrons pointing along the supplied screen direction."""
    for idx in range(count):
        tip = point(pt, idx * PARALLEL_GAP, direction)
        arrow(scene, "%s_%d" % (name, idx), tip, direction,
              role="boundary", size=ARROW_SIZE)


# ---- Filled and outlined geometry ------------------------------------

def shade(scene, name, points, colour):
    """Fill an ordered polygon without adding a boundary."""
    points = list(points)
    if len(points) < 3:
        raise ValueError("A polygon fill needs at least three vertices")
    commands = [["M", *points[0]]] + [["L", *p] for p in points[1:]] + [["Z"]]
    scene.add(name, "area", "fill", commands=commands, colour=colour)


def outline(scene, name, points, role="boundary"):
    """Draw a closed polygon with individually identifiable edges."""
    points = list(points)
    if len(points) < 3:
        raise ValueError("A polygon outline needs at least three vertices")
    for i, p in enumerate(points):
        scene.line("%s%d" % (name, i), p, points[(i + 1) % len(points)], role)


def ticks(scene, name, a, b, count):
    """Equality ticks centred on a segment and perpendicular to it."""
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise ValueError("Expected a positive integer tick count")
    m, u = middle(a, b), unit(a, b)
    normal = (-u[1], u[0])
    for k in range(count):
        base = along(m, u, (k - (count - 1) / 2) * 5)
        scene.line("%s_%d" % (name, k), along(base, normal, -6),
                   along(base, normal, 6))


def right_segments(scene, name, corner, p, q, size):
    """Established vector-based marker for verified right angles.

    Preserves full drawing precision and existing Pythagoras node IDs.
    Use right_corner for a checked marker from arbitrary angle arms.
    """
    if not math.isfinite(size) or size <= 0:
        raise ValueError("Expected a positive right-angle marker size")
    u, v = unit(corner, p), unit(corner, q)
    first, last = along(corner, u, size), along(corner, v, size)
    bend = along(first, v, size)
    scene.line(name + "_a", first, bend, "construction")
    scene.line(name + "_b", bend, last, "construction")

def sector(scene, name, centre, s_start, s_sweep, radius, colour):
    """Fill an angular sector before drawing its boundary lines."""
    pts = [centre]
    steps = max(16, int(abs(s_sweep) / 6))
    for i in range(steps + 1):
        pts.append(point(centre, radius, s_start + s_sweep * i / steps))
    commands = [["M", *pts[0]]] + [["L", *p] for p in pts[1:]] + [["Z"]]
    scene.add(name, "area", "fill", commands=commands, colour=colour)


def right_mark(scene, name, centre, s_start, s_sweep, size):
    """Draw the established two-segment right-angle marker."""
    p1 = point(centre, size, s_start)
    p2 = point(centre, size, s_start + s_sweep)
    bend = (p1[0] + p2[0] - centre[0], p1[1] + p2[1] - centre[1])
    scene.line(name + "_a", p1, bend, "construction")
    scene.line(name + "_b", bend, p2, "construction")


# ---- Point-based mathematical marks ----------------------------------

def right_corner(scene, name, first, vertex, second, size=11):
    """Place a marker only when the supplied arms are perpendicular."""
    start, sweep = sector_angles(first, vertex, second)
    if abs(abs(sweep) - 90) > 1e-6:
        raise ValueError("Right-angle marker requires perpendicular arms")
    right_mark(scene, name, vertex, start, sweep, size)


def angle(scene, name, first, vertex, second, label=None, *,
          radius=19, distance=None, reflex=False, colour=None,
          accent=False, size=14):
    """Draw an angle using actual ray endpoints.

    The text is supplied explicitly. No measured value is automatically
    disclosed to the student. Optional colour fills the selected sector.
    """
    start, sweep = sector_angles(first, vertex, second, reflex)
    if radius <= 0:
        raise ValueError("Angle radius must be positive")
    if distance is None:
        distance = radius + 19

    if colour:
        sector(scene, name + "_fill", vertex, start, sweep,
               radius, colour)

    scene.arc(name + "_arc", vertex, radius, start, sweep,
              "angle" if accent else "construction")

    if label is not None:
        position = point(vertex, distance, start + sweep / 2)
        scene.label(name + "_label", position, label,
                    role="angle_label" if accent else "label",
                    size=size)

    return start, sweep