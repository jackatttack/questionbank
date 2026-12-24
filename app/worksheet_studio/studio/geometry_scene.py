"""Mathematical diagram layouts for Worksheet Studio.

Role: plan · Part of: worksheet_studio/geometry · Pure

Coordinates are schematic drawing units.
The scene contains no private mathematical solutions.
Each boundary, construction and label has a stable local identifier.
"""

import math


# ---- Drawing settings -------------------------------------------------

WIDTH = 360
HEIGHT = 230

LABEL_SIZE = 21
ANGLE_SIZE = 18


def point(centre, radius, degrees):
    angle = math.radians(degrees)
    return [
        round(centre[0] + radius * math.cos(angle), 4),
        round(centre[1] + radius * math.sin(angle), 4),
    ]


class Scene:
    def __init__(self, kind):
        self.kind = kind
        self.nodes = []
        self.ids = set()

    def add(self, identity, kind, role, **values):
        if identity in self.ids:
            raise ValueError("Repeated geometry component " + identity)
        self.ids.add(identity)
        self.nodes.append(dict(
            id=identity,
            kind=kind,
            role=role,
            **values
        ))

    def line(self, identity, a, b, role="boundary"):
        self.add(identity, "line", role, a=list(a), b=list(b))

    def arc(self, identity, centre, radius, start, sweep, role="boundary"):
        if not 0 < abs(sweep) <= 360:
            raise ValueError("Invalid arc sweep")
        self.add(
            identity, "arc", role,
            centre=list(centre),
            radius=radius,
            start=start,
            sweep=sweep,
        )

    def circle(self, identity, centre, radius, role="boundary"):
        self.add(
            identity, "circle", role,
            centre=list(centre), radius=radius,
        )

    def dot(self, identity, centre):
        self.circle(identity, centre, 2.5, "centre")

    def label(self, identity, position, value, role="label",
              anchor="middle", size=LABEL_SIZE):
        self.add(
            identity, "label", role,
            position=list(position),
            text=str(value),
            anchor=anchor,
            size=size,
        )

    def area(self, identity, commands):
        self.add(identity, "area", "fill", commands=commands)

    def polygon(self, points, names):
        if len(points) != len(names):
            raise ValueError("Every edge needs a name")

        self.area(
            "interior",
            [["M", *points[0]]]
            + [["L", *p] for p in points[1:]]
            + [["Z"]],
        )

        for name, first, second in zip(
            names, points, points[1:] + points[:1]
        ):
            self.line(name, first, second)

    def result(self):
        return {
            "version": 1,
            "shape": self.kind,
            "width": WIDTH,
            "height": HEIGHT,
            "nodes": self.nodes,
            "schematic": True,
        }


def add_label(scene, labels, name, position, anchor="middle", size=LABEL_SIZE):
    if name in labels:
        scene.label(
            "label_" + name,
            position,
            labels[name],
            anchor=anchor,
            size=size,
        )


def rectilinear(figure):
    kind = figure["shape"]
    labels = figure["labels"]
    scene = Scene(kind)

    if kind == "rectangle":
        scene.polygon(
            [[80, 52], [290, 52], [290, 174], [80, 174]],
            ["top", "right", "bottom", "left"],
        )
        add_label(scene, labels, "width", [185, 31])
        add_label(scene, labels, "height", [68, 113], "end")

    elif kind == "corner":
        scene.polygon(
            [
                [85, 38], [193, 38],
                [193, 105], [295, 105],
                [295, 181], [85, 181],
            ],
            [
                "upper_horizontal", "cut_height",
                "cut_width", "right_vertical",
                "bottom", "left",
            ],
        )
        add_label(scene, labels, "width", [190, 204])
        add_label(scene, labels, "height", [73, 110], "end")
        add_label(scene, labels, "cut_width", [247, 86], size=19)
        add_label(scene, labels, "cut_height", [206, 54], "start", 19)

    elif kind == "notch":
        scene.polygon(
            [
                [84, 47], [153, 47],
                [153, 117], [244, 117],
                [244, 47], [307, 47],
                [307, 183], [84, 183],
            ],
            [
                "offset", "notch_left",
                "cut_width", "notch_right",
                "upper_right", "right",
                "bottom", "left",
            ],
        )
        add_label(scene, labels, "width", [195, 206])
        add_label(scene, labels, "height", [74, 115], "end", 19)
        add_label(scene, labels, "offset", [118, 25], size=19)
        add_label(scene, labels, "cut_width", [198, 98], size=18)
        add_label(scene, labels, "depth", [164, 62], "start", 18)

    else:
        raise ValueError("Unsupported polygon " + kind)

    return scene.result()


def circle_scene(figure):
    kind = figure["shape"]
    labels = figure["labels"]
    scene = Scene(kind)
    centre = [180, 114]
    radius = 86

    scene.circle("interior", centre, radius, "fill")
    scene.circle("circumference", centre, radius)

    if kind == "circle":
        end = point(centre, radius, -28)
        scene.line("radius", centre, end, "construction")
        add_label(scene, labels, "radius", [205, 73], size=19)

    elif kind == "circle_diameter":
        scene.line(
            "diameter",
            [94, 114], [266, 114],
            "construction",
        )
        add_label(scene, labels, "diameter", [180, 92])

    else:
        raise ValueError(kind)

    scene.dot("centre", centre)
    return scene.result()


def semicircle_scene(figure):
    scene = Scene("semicircle")
    centre = [180, 155]
    radius = 112
    left = [68, 155]
    right = [292, 155]

    scene.area("interior", [
        ["M", *left],
        ["A", radius, radius, 0, 0, 1, *right],
        ["Z"],
    ])
    scene.arc("curved_edge", centre, radius, 180, 180)
    scene.line("diameter", left, right)

    end = point(centre, radius, -60)
    scene.line("radius", centre, end, "construction")
    scene.dot("centre", centre)
    add_label(scene, figure["labels"], "radius", [226, 112])

    return scene.result()


def sector_scene(figure):
    kind = figure["shape"]
    angle = figure["angle"]
    if type(angle) is not int or not 0 < angle < 360:
        raise ValueError("Invalid sector angle")

    scene = Scene(kind)
    major = angle > 180

    centre = [180, 115] if major else [132, 115]
    radius = 91 if major else 100

    start = -angle / 2
    end = angle / 2

    first = point(centre, radius, start)
    second = point(centre, radius, end)

    if kind == "sector":
        scene.area("interior", [
            ["M", *centre],
            ["L", *first],
            ["A", radius, radius, 0, int(major), 1, *second],
            ["Z"],
        ])

    radial_role = "guide" if kind == "arc_only" else "boundary"

    scene.line("radius_first", centre, first, radial_role)
    scene.line("radius_second", centre, second, radial_role)
    scene.arc(
        "curved_edge", centre, radius, start, angle,
        "highlight" if kind == "arc_only" else "boundary",
    )

    scene.arc("angle_mark", centre, 23, start, angle, "angle")
    scene.dot("centre", centre)

    scene.label(
        "label_angle",
        [centre[0] + 49, centre[1]],
        "%d°" % angle,
        role="angle_label",
        size=ANGLE_SIZE,
    )

    middle = point(centre, radius * 0.64, start)
    theta = math.radians(start)

    position = [
        middle[0] + 19 * math.sin(theta),
        middle[1] - 19 * math.cos(theta),
    ]
    add_label(scene, figure["labels"], "radius", position)

    return scene.result()


def cap_scene(figure):
    kind = figure["shape"]
    labels = figure["labels"]
    scene = Scene(kind)

    left = 102 if kind == "stadium" else 65
    right = 250
    top = 55
    bottom = 175
    radius = 60
    mid = 115

    commands = [
        ["M", left, top],
        ["L", right, top],
        ["A", radius, radius, 0, 0, 1, right, bottom],
        ["L", left, bottom],
    ]

    if kind == "stadium":
        commands.append(
            ["A", radius, radius, 0, 0, 1, left, top]
        )

    commands.append(["Z"])
    scene.area("interior", commands)

    scene.line("top", [left, top], [right, top])
    scene.line("bottom", [left, bottom], [right, bottom])
    scene.arc("right_cap", [right, mid], radius, -90, 180)

    if kind == "stadium":
        scene.arc("left_cap", [left, mid], radius, 90, 180)
        scene.line(
            "left_diameter",
            [left, top], [left, bottom],
            "guide",
        )
        scene.dot("left_centre", [left, mid])
    else:
        scene.line("left_end", [left, top], [left, bottom])

    scene.line(
        "right_diameter",
        [right, top], [right, bottom],
        "guide",
    )
    scene.line(
        "radius", [right, mid], [right + radius, mid],
        "construction",
    )
    scene.dot("right_centre", [right, mid])

    add_label(
        scene, labels, "straight_length",
        [(left + right) / 2, 32],
    )
    add_label(scene, labels, "radius", [278, 97], size=18)

    return scene.result()


def layout(figure):
    """Construct a drawing solely from the public figure contract."""
    if figure["kind"] == "composite_geometry":
        from . import composite_scene
        return composite_scene.layout(figure)
    if figure["kind"] == "triangle_geometry":
        from . import triangle_scene
        return triangle_scene.layout(figure)
    if figure["kind"] == "right_triangle":
        from . import trig_scene
        return trig_scene.layout(figure)

    if figure["kind"] == "right_trapezium":
        from . import trapezium_scene
        return trapezium_scene.layout(figure)

    if figure["kind"] == "perimeter_pair":
        return {
            "version": 1,
            "shape": "pair",
            "schematic": True,
            "children": [layout(child) for child in figure["shapes"]],
        }

    kind = figure["shape"]

    if kind in ("rectangle", "corner", "notch"):
        return rectilinear(figure)

    if kind in ("circle", "circle_diameter"):
        return circle_scene(figure)

    if kind == "semicircle":
        return semicircle_scene(figure)

    if kind in ("arc_only", "sector"):
        return sector_scene(figure)

    if kind in ("single_cap", "stadium"):
        return cap_scene(figure)

    raise ValueError("Unknown geometry family " + kind)