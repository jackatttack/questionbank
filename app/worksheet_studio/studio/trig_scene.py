"""Right-angled triangle illustrations for the shared geometry renderer.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Geometry is supplied by QuestionBank. All positioning is derived from
the public vertices and remains independent of the private answer.
"""

from math import atan2, degrees, hypot

from .geometry_scene import Scene, WIDTH, HEIGHT, point


MARGIN_X = 48
MARGIN_Y = 38
SIDE_OFFSET = 23
RIGHT_SIZE = 15
ARC_RADIUS = 28
SIDE_SIZE = 23
NAME_GAP = 18        # from a vertex to its name (Pythagoras stage 5)
NAME_SIZE = 19


def difference(a, b):
    return (a[0]-b[0], a[1]-b[1])


def unit(a, b):
    dx, dy = difference(b, a)
    length = hypot(dx, dy)
    if length < 1e-8:
        raise ValueError("Coincident triangle vertices")
    return dx/length, dy/length


def move(a, direction, distance):
    return [
        a[0] + direction[0]*distance,
        a[1] + direction[1]*distance,
    ]


def fit(vertices):
    """Uniform scale preserves all angles and side ratios."""
    if len(vertices) != 3:
        raise ValueError("Expected three triangle vertices")

    xs = [v[0] for v in vertices]
    ys = [v[1] for v in vertices]
    w, h = max(xs)-min(xs), max(ys)-min(ys)

    if min(w, h) <= 0:
        raise ValueError("Degenerate triangle")

    scale = min((WIDTH-2*MARGIN_X)/w, (HEIGHT-2*MARGIN_Y)/h)
    cx = (max(xs)+min(xs))/2
    cy = (max(ys)+min(ys))/2

    return [
        [WIDTH/2 + (x-cx)*scale,
         HEIGHT/2 + (y-cy)*scale]
        for x, y in vertices
    ]


def outside(a, b, opposite, distance=SIDE_OFFSET):
    """Move away from the interior along the edge normal."""
    midpoint = [(a[0]+b[0])/2, (a[1]+b[1])/2]
    dx, dy = unit(a, b)
    normal = (-dy, dx)
    ox, oy = difference(opposite, midpoint)

    if ox*normal[0] + oy*normal[1] > 0:
        normal = (-normal[0], -normal[1])

    return move(midpoint, normal, distance)


def right_marker(scene, points, index):
    origin = points[index]
    others = [p for i, p in enumerate(points) if i != index]
    u, v = [unit(origin, p) for p in others]
    lengths = [hypot(*difference(p, origin)) for p in others]
    size = min(RIGHT_SIZE, min(lengths)*0.19)

    first = move(origin, u, size)
    last = move(origin, v, size)
    corner = move(first, v, size)

    scene.line("right_a", first, corner, "construction")
    scene.line("right_b", corner, last, "construction")


def angle_marker(scene, points, index, label):
    origin = points[index]
    others = [p for i, p in enumerate(points) if i != index]
    vectors = [difference(p, origin) for p in others]
    angles = [degrees(atan2(y, x)) for x, y in vectors]

    start = angles[0]
    sweep = (angles[1]-start+180) % 360-180
    shortest = min(hypot(*v) for v in vectors)
    radius = min(ARC_RADIUS, shortest*0.32)

    if not 0 < abs(sweep) < 90.0001:
        raise ValueError("Reference angle must be acute")

    scene.arc("reference_arc", origin, radius,
              start, sweep, "highlight")

    if label:
        position = point(origin, radius+23, start+sweep/2)
        scene.label("reference_label", position, label,
                    role="angle_label", size=18)


def layout(figure):
    if figure["kind"] != "right_triangle":
        raise ValueError("Expected a right triangle")

    points = fit(figure["vertices"])
    right = figure["right"]
    ref = figure.get("reference")

    if ref is not None and right == ref:
        raise ValueError("Reference cannot be the right angle")

    scene = Scene("right_triangle")
    scene.polygon(points, ["side_2", "side_0", "side_1"])

    # Pythagoras leaves the arc off (reference None) and, for a converse
    # question, the right-angle mark too (right None).
    if right is not None:
        right_marker(scene, points, right)
    if ref is not None:
        angle_marker(scene, points, ref, figure.get("angle_label"))

    for index, side in enumerate(figure["sides"]):
        label = side.get("label")
        if label is None:
            continue

        i, j = side["ends"]
        remaining = ({0, 1, 2} - {i, j}).pop()
        position = outside(points[i], points[j], points[remaining])

        scene.label("label_%d" % index, position, label,
                    size=SIDE_SIZE)

    names = figure.get("names")
    if names:
        middle = [sum(p[0] for p in points) / 3, sum(p[1] for p in points) / 3]
        for index, name in enumerate(names):
            spot = move(points[index], unit(middle, points[index]), NAME_GAP)
            scene.label("name_%d" % index, [spot[0], spot[1] + 6], name,
                        size=NAME_SIZE)

    return scene.result()