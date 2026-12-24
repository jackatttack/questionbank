"""Averages drawings: unit-block towers from the approved gallery.

Role: present · Part of: worksheet_studio/averages · Pure

Builds a geometry_scene drawing from a question's public "averages_towers"
figure. The looks are the ones the teacher reviewed in
averages_gallery_lab.py; the gallery stays the design record and is
never imported.

    A1/A2   towers               B1 repeated   B2 middle   B3 gap
    C1      all four measures    D2 surplus and spaces     D4 before/after
    E1/E2   central pair, halfway
    F1/F2   equal towers, total folded into columns of FOLD (same unit)
    G1/G2   before and after a join; G2 colours the new value's blocks
    H1/H2   bars on one shared scale; key adds mean and median lines

Practice figures support a first example without printing its answer.
Blocks are drawn one unit at a time so they can be counted, and a block
keeps the same size wherever one figure shows a change.
"""

from fractions import Fraction as F

from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

WIDTH = 360
SIDE = 22             # space left and right of the towers
RESERVE = 30          # extra room on the right for a measure or line label
TOP = 34              # room above the tallest tower (the B2 arrow)
TALLEST_DRAWN = 150   # drawing units the tallest tower may use
UNIT_MAX = 15         # one block is at most this tall
TOWER_WIDTH = 34      # widest tower
LABEL_GAP = 16        # baseline to the value printed under a tower
LABEL_SIZE = 15
PANEL_GAP = 40        # space between before and after, holding the arrow
GAP = 1.3             # pale line between stacked blocks
FOLD = 10             # F2: blocks per column of the folded total
COLUMN_GAP = 2
GROUP_ROLES = ("tower", "gold", "median", "equal")   # I1/I2: one colour per value


# ---- Pieces ------------------------------------------------------------

def centres(count, reserve):
    step = (WIDTH - 2 * SIDE - reserve) / count
    width = min(TOWER_WIDTH, step * 0.72)
    return [SIDE + (i + 0.5) * step for i in range(count)], width


def tower_roles(fig, values):
    """One colour role per tower for the highlighting studies."""
    study = fig["study"]
    count = len(values)
    if study == "B1":
        return ["highlight" if v == fig["repeated"] else "quiet" for v in values]
    if study == "B2":
        return ["middle" if i + 1 in fig["middle"] else "quiet"
                for i in range(count)]
    if study == "B3":
        ends = (values.index(min(values)), values.index(max(values)))
        return ["highlight" if i in ends else "quiet" for i in range(count)]
    if study in ("E1", "E2"):
        return ["middle" if i + 1 in fig["pair"] else "quiet"
                for i in range(count)]
    if study == "C1":
        return ["median" if i + 1 in fig["middle"]
                else "highlight" if v == fig["repeated"] else "quiet"
                for i, v in enumerate(values)]
    if study in ("I1", "I2"):
        groups = sorted(set(values))
        return [GROUP_ROLES[groups.index(v) % len(GROUP_ROLES)] for v in values]
    if study == "F1":
        return ["equal"] * count
    return ["tower"] * count


def stack(scene, name, x, width, base, unit, roles):
    """Blocks from the baseline upwards, one role per block."""
    for j, role in enumerate(roles):
        scene.add("%s_%d" % (name, j), "block", role,
                  x=round(x - width / 2, 3), y=round(base - (j + 1) * unit, 3),
                  w=round(width, 3), h=round(unit - GAP, 3))


def row(scene, prefix, values, blocks_for, base, unit, reserve=0):
    """A row of towers on one baseline, each value printed underneath.

    blocks_for(i, value) gives the role of each block in tower i.
    """
    xs, width = centres(len(values), reserve)
    scene.line(prefix + "base", (SIDE - 6, base),
               (WIDTH - SIDE - reserve + 6, base), "construction")
    for i, (x, value) in enumerate(zip(xs, values)):
        stack(scene, "%stower%d" % (prefix, i), x, width, base, unit,
              blocks_for(i, value))
        scene.label("%svalue_%d" % (prefix, i), (x, base + LABEL_GAP),
                    str(value), size=LABEL_SIZE)
    return xs, width


def arrow_down(scene, name, x, top, bottom):
    scene.line(name, (x, top), (x, bottom), "angle")
    scene.line(name + "_l", (x - 4.5, bottom - 6), (x, bottom), "angle")
    scene.line(name + "_r", (x + 4.5, bottom - 6), (x, bottom), "angle")


def level_line(scene, name, height, base, unit, label, reserve,
               role="level", label_role="angle_label"):
    y = round(base - F(height) * unit, 3)
    right = WIDTH - SIDE - reserve + 8
    scene.line(name, (SIDE - 8, y), (right, y), role)
    scene.label(name + "_label", (right + 5, y), label, role=label_role,
                anchor="start", size=LABEL_SIZE)


def gap_measure(scene, values, xs, width, base, unit, reserve):
    """Dashed guides from the shortest and tallest towers to a bracket."""
    low = values.index(min(values))
    high = values.index(max(values))
    right = WIDTH - SIDE - reserve + 14
    y_low = base - values[low] * unit
    y_high = base - values[high] * unit
    scene.line("gap_low", (xs[low] + width / 2, y_low), (right, y_low), "guide")
    scene.line("gap_high", (xs[high] + width / 2, y_high), (right, y_high), "guide")
    scene.line("gap_measure", (right, y_high), (right, y_low), "angle")
    for name, y in (("gap_tick_high", y_high), ("gap_tick_low", y_low)):
        scene.line(name, (right - 5, y), (right + 5, y), "angle")


def group_brackets(scene, values, xs, width, base):
    """I2: a bracket under each run of equal values, labelled value × count."""
    y = base + LABEL_GAP + 12
    for k, value in enumerate(sorted(set(values))):
        places = [i for i, v in enumerate(values) if v == value]
        left = xs[places[0]] - width / 2
        right = xs[places[-1]] + width / 2
        scene.line("group%d" % k, (left, y), (right, y), "construction")
        scene.line("group%d_l" % k, (left, y - 5), (left, y), "construction")
        scene.line("group%d_r" % k, (right, y - 5), (right, y), "construction")
        scene.label("group%d_label" % k, ((left + right) / 2, y + 16),
                    "%s × %d" % (value, len(places)), size=LABEL_SIZE - 1)


def short(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else "%g" % float(value)


def grouped(fig):
    """J1 and J2: one tower per observation. Below the class is known (pale
    solid), the class itself is a dashed region of possible heights with a ?;
    J2 fills each tower to its class midpoint and labels it."""
    classes = [(int(lo), int(hi), int(f)) for lo, hi, f in fig["classes"]]
    reveal = fig["study"] == "J2"
    unit = TALLEST_DRAWN / max(hi for _, hi, _ in classes)
    base = TOP + TALLEST_DRAWN
    count = sum(f for _, _, f in classes)
    xs, width = centres(count, 0)
    scene = Scene("averages_towers")
    scene.line("base", (SIDE - 6, base), (WIDTH - SIDE + 6, base), "construction")
    index = 0
    for k, (low, high, freq) in enumerate(classes):
        middle = F(low + high, 2)
        for _ in range(freq):
            x = xs[index]
            left = round(x - width / 2, 3)
            if low:
                scene.add("known%d" % index, "block", "quiet", x=left,
                          y=round(base - low * unit, 3), w=round(width, 3),
                          h=round(low * unit, 3))
            scene.add("unknown%d" % index, "block", "unknown", x=left,
                      y=round(base - high * unit, 3), w=round(width, 3),
                      h=round((high - low) * unit, 3))
            if reveal:
                top = round(base - float(middle) * unit, 3)
                scene.add("estimate%d" % index, "block", "tower", x=left, y=top,
                          w=round(width, 3), h=round(float(middle) * unit, 3))
                scene.line("midpoint%d" % index, (x - width / 2 - 3, top),
                           (x + width / 2 + 3, top), "angle")
                scene.label("midpoint%d_label" % index, (x, base - high * unit - 9),
                            short(middle), role="angle_label", size=LABEL_SIZE - 1)
            else:
                scene.label("unknown%d_label" % index,
                            (x, base - float(middle) * unit), "?", size=LABEL_SIZE)
            index += 1
        if freq:
            first, last = xs[index - freq], xs[index - 1]
            y = base + 12
            left_end, right_end = first - width / 2, last + width / 2
            scene.line("class%d" % k, (left_end, y), (right_end, y), "construction")
            scene.line("class%d_l" % k, (left_end, y - 5), (left_end, y), "construction")
            scene.line("class%d_r" % k, (right_end, y - 5), (right_end, y), "construction")
            scene.label("class%d_label" % k, ((first + last) / 2, y + 16),
                        "%s–%s" % (low, high), size=LABEL_SIZE - 1)
    return finish(scene, base + 40)
def finish(scene, bottom):
    result = scene.result()
    result["width"] = WIDTH
    result["height"] = round(bottom, 3)
    return result


# ---- Drawings ----------------------------------------------------------

def single_row(fig):
    values = [int(v) for v in fig["values"]]
    study = fig["study"]
    level = fig.get("level")
    peak = max(values + ([level] if level else []))
    unit = min(UNIT_MAX, TALLEST_DRAWN / peak)
    base = TOP + peak * unit
    reserve = RESERVE if study in ("B3", "C1", "D2", "E2") else 0
    roles = tower_roles(fig, values)
    scene = Scene("averages_towers")

    if study == "D2":
        def blocks_for(i, value):
            return ["space" if j >= value else "surplus" if j >= level else "tower"
                    for j in range(max(value, level))]
    else:
        def blocks_for(i, value):
            return [roles[i]] * value

    xs, width = row(scene, "", values, blocks_for, base, unit, reserve)
    if study in ("D2", "C1"):
        level_line(scene, "level", level, base, unit, str(level), reserve)
    elif study == "E2":
        level_line(scene, "halfway", F(fig["halfway"]), base, unit,
                   fig["halfway"], reserve)
    if study == "B2":
        x = xs[fig["middle"][0] - 1]
        top = base - values[fig["middle"][0] - 1] * unit
        arrow_down(scene, "middle_arrow", x, top - 28, top - 6)
    if study in ("B3", "C1"):
        gap_measure(scene, values, xs, width, base, unit, reserve)
    if study == "I2":
        group_brackets(scene, values, xs, width, base)
        return finish(scene, base + LABEL_GAP + 44)
    return finish(scene, base + LABEL_GAP + 10)


def two_rows(fig):
    """D4, G1 and G2: towers before, an arrow, then the equal shares after."""
    before = [int(v) for v in fig["values"]]
    study = fig["study"]
    if "after" in fig:
        after = [int(v) for v in fig["after"]]
    else:
        after = [int(fig["level"])] * len(before)
    unit = min(UNIT_MAX, TALLEST_DRAWN / max(before + after))
    scene = Scene("averages_towers")
    base = TOP + max(before) * unit
    row(scene, "before_", before, lambda i, value: ["tower"] * value, base, unit)
    arrow_down(scene, "share", WIDTH / 2, base + LABEL_GAP + 8,
               base + LABEL_GAP + PANEL_GAP - 4)
    after_base = base + LABEL_GAP + PANEL_GAP + max(after) * unit
    kept = sum(before)

    def after_blocks(i, value):
        if study != "G2":
            return ["equal"] * value
        start = sum(after[:i])
        return ["tower" if start + j < kept else "surplus" for j in range(value)]

    row(scene, "after_", after, after_blocks, after_base, unit)
    return finish(scene, after_base + LABEL_GAP + 10)


def folded(fig):
    """F2: the total collected into one pile, folded into columns of FOLD so a
    block keeps the size it had in the equal towers. Shares alternate colour."""
    total = int(fig["values"][0])
    share = int(fig["share"])
    unit = min(UNIT_MAX, TALLEST_DRAWN / FOLD)
    heights = [FOLD] * (total // FOLD) + ([total % FOLD] if total % FOLD else [])
    base = TOP + max(heights) * unit
    span = len(heights) * (TOWER_WIDTH + COLUMN_GAP) - COLUMN_GAP
    left = WIDTH / 2 - span / 2
    scene = Scene("averages_towers")
    scene.line("base", (left - 8, base), (left + span + 8, base), "construction")
    index = 0
    for c, height in enumerate(heights):
        x = left + c * (TOWER_WIDTH + COLUMN_GAP) + TOWER_WIDTH / 2
        roles = ["equal" if ((index + j) // share) % 2 == 0 else "tower"
                 for j in range(height)]
        stack(scene, "column%d" % c, x, TOWER_WIDTH, base, unit, roles)
        index += height
    scene.label("value_0", (WIDTH / 2, base + LABEL_GAP), str(total),
                size=LABEL_SIZE)
    return finish(scene, base + LABEL_GAP + 10)


def bars(fig):
    """H1 and H2: solid bars on the shared scale fig["scale"], so A and B
    are drawn with the same unit and baseline."""
    values = [int(v) for v in fig["values"]]
    unit = TALLEST_DRAWN / fig["scale"]
    base = TOP + TALLEST_DRAWN
    xs, width = centres(len(values), RESERVE)
    scene = Scene("averages_towers")
    scene.line("base", (SIDE - 6, base), (WIDTH - SIDE - RESERVE + 6, base),
               "construction")
    for i, (x, value) in enumerate(zip(xs, values)):
        role = "highlight" if i + 1 == fig.get("changed") else "tower"
        scene.add("bar%d" % i, "block", role, x=round(x - width / 2, 3),
                  y=round(base - value * unit, 3), w=round(width, 3),
                  h=round(value * unit, 3))
        scene.label("value_%d" % i, (x, base + LABEL_GAP), str(value),
                    size=LABEL_SIZE)
    if "mean" in fig:
        level_line(scene, "mean", F(fig["mean"]), base, unit, fig["mean"], RESERVE)
    if "median" in fig:
        level_line(scene, "median", F(fig["median"]), base, unit, fig["median"],
                   RESERVE, role="median_level", label_role="label")
    return finish(scene, base + LABEL_GAP + 10)


def build(fig):
    """The drawing for one public averages_towers figure."""
    if fig["kind"] != "averages_towers":
        raise ValueError("Unsupported averages figure: " + str(fig["kind"]))
    study = fig["study"]
    if study in ("H1", "H2"):
        return bars(fig)
    if study in ("D4", "G1", "G2"):
        return two_rows(fig)
    if study == "F2":
        return folded(fig)
    if study in ("J1", "J2"):
        return grouped(fig)
    return single_row(fig)