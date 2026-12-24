"""Reusable ratio illustrations: counters, equal piles, aligned bars, tables.

Role: present · Part of: worksheet_studio/ratio · Pure

Built on fraction_scene's FractionScene and palette, so ratio drawings
share the approved fraction and geometry look and the same SVG renderer.
Supporting drawings show only the given quantities. Explanatory drawings
add the value of one pile and the answer; they never remove anything.
"""

from .fraction_scene import FractionScene, GREEN, PALE, RUST, PEACH


# ---- Drawing primitives ---------------------------------------------

class RatioScene(FractionScene):

    def counter(self, name, cx, cy, radius, colour):
        """A filled counter with the standard boundary edge."""
        self.fill(name + "_face", [
            ["M", cx - radius, cy],
            ["A", radius, radius, 0, 1, 0, cx + radius, cy],
            ["A", radius, radius, 0, 1, 0, cx - radius, cy],
            ["Z"],
        ], colour)
        self.circle(name + "_edge", (cx, cy), radius)

    def cells(self, name, x, y, unit, height, colours, labels=None):
        """Equal cells side by side, one colour each, optional values."""
        for index, colour in enumerate(colours):
            self.rectangle(
                name + "_cell_" + str(index),
                x + index * unit, y, unit, height, colour,
            )

        for index in range(1, len(colours)):
            position = x + index * unit
            self.line(
                name + "_cut_" + str(index),
                (position, y), (position, y + height),
                "construction",
            )

        self.outline(name + "_edge_", x, y, unit * len(colours), height)

        for index, value in enumerate(labels or ()):
            self.label(
                name + "_value_" + str(index),
                (x + index * unit + unit / 2, y + height / 2),
                value, size=17,
            )


# ---- Understanding ratio --------------------------------------------

def counters(explain):
    scene = RatioScene("ratio_counters", 150)

    for index in range(8):
        x = 40 + index * 40 + (14 if index >= 3 else 0)
        colour = GREEN if index < 3 else RUST
        scene.counter("counter" + str(index), x, 78, 15, colour)

    if explain:
        scene.bracket("green", 25, 135, 101, "3")
        scene.bracket("orange", 159, 349, 101, "5")

    return scene.result()


def part_whole(explain):
    scene = RatioScene("ratio_part_whole", 160)

    for index in range(7):
        colour = GREEN if index < 3 else RUST
        scene.counter("counter" + str(index), 48 + index * 44, 92, 15, colour)

    if explain:
        scene.bracket("whole", 33, 327, 69, "7", above=True)
        scene.bracket("green", 33, 151, 115, "3")

    return scene.result()


def groups(explain):
    scene = RatioScene("ratio_groups", 180)

    for group in range(3):
        left = 30 + group * 106

        for index in range(2):
            scene.counter(
                "g%d_green%d" % (group, index),
                left + 34 + index * 28, 66, 12, GREEN,
            )
        for index in range(3):
            scene.counter(
                "g%d_orange%d" % (group, index),
                left + 20 + index * 28, 100, 12, RUST,
            )

        if explain:
            scene.outline("g%d_box" % group, left + 2, 46, 92, 74, "guide")
            scene.label(
                "g%d_ratio" % group, (left + 48, 142), "2 : 3", size=16,
            )

    return scene.result()


# ---- Equal-sized piles ----------------------------------------------

def piles_bar(explain):
    scene = RatioScene("equal_piles_bar", 170)
    colours = [GREEN] * 3 + [RUST] * 4

    scene.cells("piles", 26, 62, 44, 50, colours,
                ["4"] * 7 if explain else None)
    scene.bracket("total", 26, 334, 54, "28", above=True)

    if explain:
        scene.bracket("first", 26, 158, 120, "12")
        scene.bracket("second", 158, 334, 120, "16")

    return scene.result()


def piles_stacks(explain):
    scene = RatioScene("equal_piles_stacks", 180)

    for pile in range(7):
        x = 40 + pile * 46 + (12 if pile >= 3 else 0)
        colour = GREEN if pile < 3 else RUST

        for level in range(4):
            scene.counter(
                "pile%d_%d" % (pile, level),
                x, 118 - level * 21, 10, colour,
            )

        if explain:
            scene.label("pile%d_count" % pile, (x, 32), "4", size=16)

    first, second = ("12", "16") if explain else ("Ana", "Ben")
    scene.bracket("first", 28, 144, 134, first)
    scene.bracket("second", 178, 340, 134, second)

    return scene.result()


def known_share(explain):
    scene = RatioScene("known_share", 190)

    scene.label("first_name", (32, 64), "Asha", size=15)
    scene.label("second_name", (32, 132), "Ben", size=15)

    scene.cells("first", 66, 44, 66, 40, [GREEN] * 3,
                ["5"] * 3 if explain else None)
    scene.cells("second", 66, 112, 66, 40, [RUST] * 4,
                ["5"] * 4 if explain else None)

    scene.bracket("given", 66, 264, 38, "15", above=True)
    scene.bracket("unknown", 66, 330, 158, "20" if explain else "?")

    return scene.result()


def difference(explain):
    scene = RatioScene("difference_shares", 190)

    scene.label("first_name", (32, 64), "Cara", size=15)
    scene.label("second_name", (32, 132), "Dev", size=15)

    scene.cells("first", 66, 44, 54, 40, [GREEN] * 2,
                ["6"] * 2 if explain else None)
    scene.cells("second", 66, 112, 54, 40, [RUST] * 5,
                ["6"] * 5 if explain else None)

    scene.line("extra_start", (174, 84), (174, 112), "guide")
    scene.bracket("difference", 174, 336, 158, "18")

    if explain:
        scene.bracket("first_total", 66, 174, 38, "12", above=True)

    return scene.result()


def three_share(explain):
    scene = RatioScene("three_part_share", 170)
    colours = [GREEN] * 2 + [RUST] * 3 + [PEACH] * 5

    scene.cells("shares", 30, 62, 30, 48, colours,
                ["6"] * 10 if explain else None)
    scene.bracket("total", 30, 330, 54, "60", above=True)

    if explain:
        scene.bracket("first", 30, 90, 118, "12")
        scene.bracket("second", 90, 180, 118, "18")
        scene.bracket("third", 180, 330, 118, "30")

    return scene.result()


# ---- Scaling --------------------------------------------------------

def ratio_table(explain):
    scene = RatioScene("ratio_table", 180)
    left, top, right, bottom, middle = 20, 52, 330, 132, 92

    scene.rectangle("headings", left, top, 70, bottom - top, PALE)
    scene.outline("table", left, top, right - left, bottom - top)
    scene.line("rule", (left, middle), (right, middle), "construction")

    for index, x in enumerate((90, 170, 250)):
        scene.line("column" + str(index), (x, top), (x, bottom),
                   "construction")

    scene.label("people", (55, 72), "People", size=14)
    scene.label("flour", (55, 112), "Flour (g)", size=14)

    scene.label("people_given", (130, 72), "4")
    scene.label("flour_given", (130, 112), "300")
    scene.label("people_target", (290, 72), "6")
    scene.label("flour_target", (290, 112), "450" if explain else "?")

    if explain:
        scene.label("people_one", (210, 72), "1")
        scene.label("flour_one", (210, 112), "75")
        scene.bracket("divide_top", 130, 210, 50, "÷ 4", above=True)
        scene.bracket("divide_bottom", 130, 210, 134, "÷ 4")
        scene.bracket("scale_top", 210, 290, 50, "× 6", above=True)
        scene.bracket("scale_bottom", 210, 290, 134, "× 6")

    return scene.result()


def number_line(explain):
    scene = RatioScene("double_number_line", 180)
    start, end, top, bottom = 40, 334, 70, 128
    step = (end - start) / 7
    given = {0: ("0", "0"), 2: ("10", "12"),
             7: ("35", "42" if explain else "?")}

    scene.label("pounds", (20, top), "£", size=18)
    scene.label("euros", (20, bottom), "€", size=18)
    scene.line("top_axis", (start, top), (end + 8, top))
    scene.line("bottom_axis", (start, bottom), (end + 8, bottom))

    for index in range(8):
        x = start + index * step
        major = index in given
        length = 10 if major else 6
        role = "boundary" if major else "construction"

        scene.line("top_tick%d" % index,
                   (x, top - length), (x, top + length), role)
        scene.line("bottom_tick%d" % index,
                   (x, bottom - length), (x, bottom + length), role)

        if major:
            pounds, euros = given[index]
            scene.label("top_value%d" % index, (x, top - 24), pounds, size=16)
            scene.label("bottom_value%d" % index, (x, bottom + 26), euros,
                        size=16)
        elif explain:
            scene.label("top_step%d" % index, (x, top - 24),
                        str(5 * index), size=13)
            scene.label("bottom_step%d" % index, (x, bottom + 26),
                        str(6 * index), size=13)

    if explain:
        scene.line("top_travel", (start, top), (end, top), "highlight")
        scene.line("bottom_travel", (start, bottom), (end, bottom),
                   "highlight")

    return scene.result()


# ---- Combining and changing -----------------------------------------

def before_after(explain):
    scene = RatioScene("before_after", 200)

    scene.label("before_name", (32, 64), "Before", size=14)
    scene.label("after_name", (32, 142), "After", size=14)

    scene.cells("before", 66, 44, 54, 40, [GREEN] * 3 + [RUST],
                ["5"] * 4 if explain else None)
    scene.cells("after", 66, 122, 54, 40, [GREEN] * 3 + [RUST] * 2,
                ["5"] * 5 if explain else None)

    scene.bracket("total", 66, 282, 38, "20", above=True)
    scene.line("added_edge", (282, 84), (282, 122), "guide")
    scene.bracket("added", 282, 336, 168, "+5")

    if explain:
        scene.outline("added_cell", 282, 122, 54, 40, "highlight")

    return scene.result()


def combine(explain):
    scene = RatioScene("combine_ratios", 214)
    unit = 18
    rows = (
        ("A", 22, 2, 4, GREEN),
        ("B", 62, 3, 4, RUST),
        ("B", 122, 4, 3, RUST),
        ("C", 162, 5, 3, PEACH),
    )

    for index, (name, y, parts, units_per_part, colour) in enumerate(rows):
        width = parts * units_per_part * unit
        scene.label("name%d" % index, (30, y + 15), name, size=16)
        scene.bar("row%d" % index, 50, y, width, 30, parts, parts, colour)

        if explain:
            for cut in range(1, parts * units_per_part):
                if cut % units_per_part:
                    x = 50 + cut * unit
                    scene.line("row%d_unit%d" % (index, cut),
                               (x, y), (x, y + 30), "guide")
            scene.label("row%d_count" % index, (50 + width + 20, y + 15),
                        str(parts * units_per_part), size=16)

    scene.line("separator", (20, 108), (340, 108), "construction")
    return scene.result()


# ---- Public gallery layout ------------------------------------------

BUILDERS = {
    "counters": counters,
    "part_whole": part_whole,
    "groups": groups,
    "piles_bar": piles_bar,
    "piles_stacks": piles_stacks,
    "known_share": known_share,
    "difference": difference,
    "three_share": three_share,
    "ratio_table": ratio_table,
    "number_line": number_line,
    "before_after": before_after,
    "combine": combine,
}


def layout(kind, explain=False):
    if kind not in BUILDERS:
        raise ValueError("Unknown ratio illustration: " + kind)
    return BUILDERS[kind](explain)