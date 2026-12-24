"""Reusable fraction illustrations built from mathematical partitions.

Role: present · Part of: worksheet_studio/fractions · Pure

Use the existing geometry scene and SVG infrastructure. Quantities
are drawn to scale. Supporting drawings expose the given quantities;
explanatory drawings may additionally reveal a solution.
"""

from .geometry_scene import Scene, point
from questionbank.fraction_model import representation, measurement_division


# ---- Settings (editable) ---------------------------------------------

GREEN = "#83b9a0"
PALE = "#dcece2"
RUST = "#d88965"
PEACH = "#f4d9c9"
DEEP = "#397c65"
PAPER = "#fffef8"


# ---- Drawing primitives ---------------------------------------------

class FractionScene(Scene):
    def __init__(self, kind, height=210):
        super().__init__(kind)
        self.height = height

    def result(self):
        data = super().result()
        data["height"] = self.height
        data["schematic"] = False
        return data

    def fill(self, name, commands, colour):
        self.add(name, "area", "fill", commands=commands, colour=colour)

    def rectangle(self, name, x, y, width, height, colour):
        self.fill(name, [
            ["M", x, y],
            ["L", x + width, y],
            ["L", x + width, y + height],
            ["L", x, y + height],
            ["Z"],
        ], colour)

    def outline(self, name, x, y, width, height, role="boundary"):
        corners = [
            (x, y), (x + width, y),
            (x + width, y + height), (x, y + height),
        ]
        for index in range(4):
            self.line(
                name + str(index),
                corners[index],
                corners[(index + 1) % 4],
                role,
            )

    def bar(self, name, x, y, width, height, parts, count,
            colour=GREEN, empty=PAPER):
        if not 0 <= count <= parts or parts < 1:
            raise ValueError("Invalid bar partition")

        unit = width / parts
        self.rectangle(name + "_paper", x, y, width, height, empty)

        if count:
            self.rectangle(
                name + "_quantity", x, y, unit * count, height, colour
            )

        for index in range(1, parts):
            position = x + index * unit
            self.line(
                name + "_cut_" + str(index),
                (position, y), (position, y + height),
                "construction",
            )

        self.outline(name + "_edge_", x, y, width, height)

    def bracket(self, name, left, right, y, value, above=False):
        direction = -1 if above else 1
        end = y + direction * 7
        self.line(name + "_left", (left, y), (left, end), "angle")
        self.line(name + "_span", (left, end), (right, end), "angle")
        self.line(name + "_right", (right, end), (right, y), "angle")
        self.label(
            name + "_value", ((left + right) / 2, end + direction * 15),
            value, role="angle_label", size=18,
        )

    def fraction(self, name, x, y, numerator, denominator, size=18):
        self.label(name + "_top", (x, y - 12), numerator, size=size)
        self.line(name + "_rule", (x - 11, y), (x + 11, y), "boundary")
        self.label(name + "_bottom", (x, y + 12), denominator, size=size)

    def disc(self, name, cx, cy, radius, parts, count):
        for index in range(count):
            first = point((cx, cy), radius, -90 + 360 * index / parts)
            last = point((cx, cy), radius, -90 + 360 * (index + 1) / parts)
            self.fill(name + "_sector_" + str(index), [
                ["M", cx, cy],
                ["L", *first],
                ["A", radius, radius, 0, 0, 1, *last],
                ["Z"],
            ], GREEN)

        for index in range(parts):
            outer = point((cx, cy), radius, -90 + 360 * index / parts)
            self.line(
                name + "_radius_" + str(index),
                (cx, cy), outer, "construction",
            )

        self.circle(name + "_edge", (cx, cy), radius)


# ---- Meaning and equivalence ----------------------------------------

def equal_parts(explain):
    scene = FractionScene("equal_parts", 160)
    scene.bar("whole", 25, 48, 310, 58, 5, 3)
    if explain:
        scene.bracket("selected", 25, 211, 113, "3")
        scene.bracket("total", 25, 335, 40, "5", above=True)
    return scene.result()


def unequal_parts(explain):
    scene = FractionScene("unequal_parts", 180)
    cuts = [24, 63, 102, 180, 258, 336]
    scene.rectangle("selected", 24, 51, 156, 64, GREEN)
    scene.outline("edge", 24, 51, 312, 64)

    for index, x in enumerate(cuts[1:-1]):
        scene.line("cut" + str(index), (x, 51), (x, 115), "construction")

    if explain:
        for index, x in enumerate((141, 219, 297)):
            scene.line("extra" + str(index), (x, 51), (x, 115), "guide")
        scene.bracket("left", 24, 180, 123, "4")
        scene.bracket("right", 180, 336, 123, "4")
        scene.line("half", (180, 40), (180, 123), "highlight")

    return scene.result()


def equivalent(explain):
    scene = FractionScene("equivalent_bars", 186)
    scene.bar("quarters", 20, 26, 272, 49, 4, 3)
    scene.bar("eighths", 20, 111, 272, 49, 8, 6)
    scene.fraction("top", 324, 50, 3, 4)
    scene.fraction("bottom", 324, 135, 6, 8)

    if explain:
        for index in (1, 3, 5, 7):
            x = 20 + 34 * index
            scene.line("split" + str(index), (x, 26), (x, 75), "guide")
        scene.line("alignment", (224, 15), (224, 171), "highlight")

    return scene.result()


def circles(explain):
    scene = FractionScene("fraction_circles", 200)
    scene.disc("first", 91, 83, 67, 3, 2)
    scene.disc("second", 269, 83, 67, 6, 4)

    if explain:
        for index in (1, 3, 5):
            end = point((91, 83), 67, -90 + index * 60)
            scene.line("split" + str(index), (91, 83), end, "guide")
        scene.fraction("left", 91, 175, 2, 3)
        scene.fraction("right", 269, 175, 4, 6)
        scene.label("equals", (180, 175), "=")

    return scene.result()


def improper(explain):
    scene = FractionScene("improper_fraction", 160)
    scene.bar("first", 15, 40, 158, 60, 4, 4)
    scene.bar("second", 187, 40, 158, 60, 4, 3)

    if explain:
        scene.bracket("whole", 15, 173, 108, "1")
        scene.bracket("extra", 187, 305.5, 108, "¾")

    return scene.result()


def number_line(explain):
    scene = FractionScene("fraction_number_line", 154)
    scene.line("axis", (20, 78), (340, 78))

    for index in range(9):
        x = 20 + 40 * index
        major = index % 4 == 0
        length = 12 if major else 7

        scene.line(
            "tick" + str(index), (x, 78 - length), (x, 78 + length),
            "boundary" if major else "construction",
        )

        if major:
            scene.label("label" + str(index), (x, 111), index // 4)

    if explain:
        scene.line("travel", (20, 78), (300, 78), "highlight")
        scene.circle("target", (300, 78), 5, "centre")
        scene.fraction("answer", 300, 37, 7, 4)

    return scene.result()


# ---- Operations -----------------------------------------------------

def addition(explain):
    scene = FractionScene("common_denominators", 224)
    scene.bar("half", 25, 18, 264, 40, 2, 1)
    scene.bar("third", 25, 81, 264, 40, 3, 1, RUST)
    scene.fraction("first", 322, 38, 1, 2)
    scene.fraction("second", 322, 101, 1, 3)

    if explain:
        for index in range(1, 6):
            x = 25 + index * 44
            if index != 3:
                scene.line("a" + str(index), (x, 18), (x, 58), "guide")
            if index % 2:
                scene.line("b" + str(index), (x, 81), (x, 121), "guide")

        scene.rectangle("sum_green", 25, 164, 132, 40, GREEN)
        scene.rectangle("sum_rust", 157, 164, 88, 40, RUST)
        scene.outline("sum_edge", 25, 164, 264, 40)

        for index in range(1, 6):
            x = 25 + index * 44
            scene.line("sum" + str(index), (x, 164), (x, 204), "construction")

        scene.fraction("answer", 322, 184, 5, 6)

    return scene.result()


def multiplication(explain):
    scene = FractionScene("area_multiplication", 230)
    x, y = 52, 48
    width, height = 256, 156

    scene.rectangle("three_quarters", x, y, 192, height, GREEN)

    if explain:
        scene.rectangle("overlap", x, y, 192, 104, RUST)

    scene.outline("grid", x, y, width, height)

    for index in range(1, 4):
        position = x + 64 * index
        scene.line(
            "column" + str(index),
            (position, y), (position, y + height),
            "construction",
        )

    for index in range(1, 3):
        position = y + 52 * index
        scene.line(
            "row" + str(index),
            (x, position), (x + width, position),
            "construction",
        )

    scene.bracket("width", 52, 244, 40, "¾", above=True)
    scene.line("side", (38, 48), (38, 152), "angle")
    scene.line("side_a", (38, 48), (45, 48), "angle")
    scene.line("side_b", (38, 152), (45, 152), "angle")
    scene.fraction("height", 18, 100, 2, 3, 16)

    if explain:
        scene.outline("selected", x, y, 192, 104, "highlight")

    return scene.result()


def division(explain, denominator):
    model = measurement_division(
        representation(3, 4), representation(1, denominator)
    )
    scene = FractionScene("measurement_division", 210)
    units = model["units_per_whole"]
    available = model["available_units"]
    size = model["units_per_portion"]
    unit = 304 / units

    scene.bar("amount", 28, 44, 304, 45, units, available)
    scene.bracket("given", 28, 28 + available * unit, 36, "¾", above=True)

    portion_width = size * unit
    scene.bar("portion", 28, 136, portion_width, 37, size, size, PEACH)

    if not explain:
        scene.bracket(
            "one_portion", 28, 28 + portion_width, 180,
            "⅛" if denominator == 8 else "½",
        )
    else:
        complete = model["complete_portions"]
        remaining = model["remaining_units"]

        for index in range(complete):
            left = 28 + index * portion_width
            if index:
                scene.bar(
                    "group" + str(index), left, 136,
                    portion_width, 37, size, size,
                    PEACH if index % 2 == 0 else RUST,
                )
            scene.label(
                "count" + str(index),
                (left + portion_width / 2, 154),
                index + 1, size=17,
            )

        if remaining:
            left = 28 + complete * portion_width
            scene.bar(
                "partial", left, 136, portion_width, 37,
                size, remaining, RUST,
            )
            scene.label(
                "half_group", (left + remaining * unit / 2, 154),
                "½", size=19,
            )
            scene.bracket(
                "remainder", left, left + remaining * unit, 96, "¼"
            )

        end = 28 + available * unit
        scene.line("limit", (end, 89), (end, 178), "guide")

    return scene.result()


# ---- Applications ---------------------------------------------------

def reverse(explain):
    scene = FractionScene("reverse_fraction", 190)
    scene.bar("amount", 25, 57, 310, 57, 5, 3)
    scene.bracket("part", 25, 211, 48, "24", above=True)
    scene.bracket("whole", 25, 335, 123, "40" if explain else "?")

    if explain:
        for index in range(5):
            scene.label("unit" + str(index), (56 + index * 62, 85), "8")

    return scene.result()


def successive(explain):
    scene = FractionScene("successive_fractions", 222)

    scene.bar("original", 20, 44, 320, 46, 3, 1, PEACH, GREEN)
    remaining = 320 * 2 / 3
    start = 340 - remaining

    scene.bracket("first", 20, start, 36, "⅓", above=True)
    scene.line("guide_left", (start, 90), (start, 140), "guide")
    scene.line("guide_right", (340, 90), (340, 140), "guide")
    scene.bar(
        "remainder", start, 140, remaining, 45,
        4, 1 if explain else 0, RUST, PALE,
    )

    if explain:
        scene.bracket("second", start, start + remaining / 4, 193, "⅙")
        scene.bracket("left", start + remaining / 4, 340, 193, "½")

    return scene.result()


# ---- Public gallery layout ------------------------------------------

BUILDERS = {
    "equal": equal_parts,
    "unequal": unequal_parts,
    "equivalent": equivalent,
    "circles": circles,
    "improper": improper,
    "line": number_line,
    "add": addition,
    "multiply": multiplication,
    "eighths": lambda explain: division(explain, 8),
    "halves": lambda explain: division(explain, 2),
    "reverse": reverse,
    "successive": successive,
}


def layout(kind, explain=False):
    if kind not in BUILDERS:
        raise ValueError("Unknown fraction illustration: " + kind)
    return BUILDERS[kind](explain)