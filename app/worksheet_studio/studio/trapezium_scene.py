"""Right trapezia with progressively withdrawn constructions.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Student diagrams use only public vertices and labels.
Worked diagrams restore the perpendicular from visible vertices.
"""

from math import atan2, degrees, hypot

from .geometry_scene import Scene, WIDTH, HEIGHT, point
from .trig_scene import outside, unit, move


MARGIN_X = 43
MARGIN_Y = 40
SIDE_SIZE = 21
ANGLE_SIZE = 17
RIGHT_SIZE = 11
ARC_SIZE = 22


def fit(vertices):
    xs = [p[0] for p in vertices]
    ys = [p[1] for p in vertices]
    w = max(xs)-min(xs)
    h = max(ys)-min(ys)

    if min(w, h) <= 0:
        raise ValueError("Degenerate trapezium")

    scale = min(
        (WIDTH-2*MARGIN_X)/w,
        (HEIGHT-2*MARGIN_Y)/h,
    )

    cx = (max(xs)+min(xs))/2
    cy = (max(ys)+min(ys))/2

    return [
        [WIDTH/2+(x-cx)*scale, HEIGHT/2+(y-cy)*scale]
        for x, y in vertices
    ]


def square(scene, name, origin, first, second):
    u = unit(origin, first)
    v = unit(origin, second)

    size = min(
        RIGHT_SIZE,
        hypot(first[0]-origin[0], first[1]-origin[1])*0.18,
        hypot(second[0]-origin[0], second[1]-origin[1])*0.18,
    )

    a = move(origin, u, size)
    b = move(a, v, size)
    c = move(origin, v, size)

    scene.line(name+"_a", a, b, "construction")
    scene.line(name+"_b", b, c, "construction")


def angle(scene, b, a, c, label):
    start = degrees(atan2(a[1]-b[1], a[0]-b[0]))
    end = degrees(atan2(c[1]-b[1], c[0]-b[0]))
    sweep = (end-start+180) % 360-180

    if not 0 < abs(sweep) < 90:
        raise ValueError("Expected an acute trapezium angle")

    run = abs(c[0]-b[0])
    radius = min(ARC_SIZE, run*0.25)

    scene.arc(
        "reference_arc", b, radius,
        start, sweep, "highlight")

    middle = start+sweep/2
    distance = min(run*0.61, 54)
    distance = max(distance, radius+17)
    position = point(b, distance, middle)

    scene.label(
        "reference_label", position, label,
        role="angle_label", size=ANGLE_SIZE)


def worked_figure(figure):
    """Reveal the construction without introducing calculated lengths."""
    if figure["kind"] != "right_trapezium":
        raise ValueError("Expected a trapezium")

    result = dict(figure)
    vertices = [list(p) for p in figure["vertices"][:4]]
    a, b, c, d = vertices
    vertices.append([c[0], a[1]])

    result["vertices"] = vertices
    result["support"] = "shown"
    result["construction"] = {"ends": [2, 4], "right": 4}
    result.pop("hint_vertex", None)

    labels = dict(figure["labels"])
    labels.setdefault("run", "d")
    labels.setdefault("height", "h")
    labels.setdefault("slope", "s")
    result["labels"] = labels

    return result


def layout(figure):
    if figure["kind"] != "right_trapezium":
        raise ValueError("Expected a right trapezium")

    support = figure["support"]
    if support not in ("shown", "hint", "hidden"):
        raise ValueError("Unknown construction support")

    points = fit(figure["vertices"])
    a, b, c, d = points[:4]
    labels = figure["labels"]
    scene = Scene("right_trapezium")

    scene.polygon(
        [a, b, c, d],
        ["base", "slope", "short", "height"])

    square(scene, "lower_right_angle", a, b, d)
    square(scene, "upper_right_angle", d, a, c)

    if support == "shown":
        if len(points) != 5:
            raise ValueError("Missing perpendicular foot")

        e = points[4]
        scene.line("perpendicular", c, e, "guide")
        square(scene, "construction_angle", e, b, c)

        if "run" in labels:
            direction = 1 if b[0] > e[0] else -1
            scene.label(
                "label_run",
                [e[0]+direction*abs(b[0]-e[0])*0.30,
                 e[1]-17],
                labels["run"],
                size=18)

    elif support == "hint":
        start = points[figure["hint_vertex"]]
        end = [start[0], start[1]+min(18, (a[1]-d[1])*0.24)]
        scene.line("perpendicular_hint", start, end, "guide")

    if figure.get("angle"):
        angle(scene, b, a, c, figure["angle"]["label"])

    positions = {
        "base": outside(a, b, c, 23),
        "short": outside(c, d, a, 22),
        "height": outside(d, a, b, 21),
        "slope": outside(b, c, a, 22),
    }

    for name, position in positions.items():
        if name in labels:
            scene.label(
                "label_"+name, position,
                labels[name], size=SIDE_SIZE)

    return scene.result()