"""Drawings for Similarity: cards, solids, layers, grids, shadows and a cone.

Role: present · Part of: worksheet_studio/similarity · Pure

    build(fig, width, height)  -> a scene no larger than width by height

Every scene is made at its printed size, so one unit is one point and labels
keep their size when a drawing is small. Follows plates A, E, G, H, I and J in
questionbank/docs/SIMILARITY_PLATES.typ.txt. Field names are in
questionbank/similarity_work.py. Triangles with named points are drawn by
composite_scene instead, and tables by number_notation.

Shapes in one drawing share a scale, unless the figure says "separate". A
solid is shown by one linear map, so twice the length is always drawn twice as
long.
"""

import math

from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

GREEN, TOP, SIDE = "#c5dfd0", "#d9ebe0", "#84b19e"      # faces of a solid
PEACH, PEACH_TOP, PEACH_SIDE = "#edc6ac", "#f6dfd0", "#d99877"
TEXT = 11.5                  # points
SMALL = 10.5
LETTER = 0.55                # width of a typical letter, for a size of 1
GAP = 26                     # between two shapes
DEPTH = (0.45, 0.35)         # how far one unit back moves right and up
CARD = 200                   # a rectangle is never drawn wider than this
CUBE = 150                   # a large cube is never drawn wider than this


# ---- Pieces ----------------------------------------------------------

def wide(text, size=TEXT):
    return LETTER * size * len(text)


def patch(scene, name, corners, colour):
    scene.add(name, "area", "fill", colour=colour, commands=[
        ["M", *corners[0]]] + [["L", *p] for p in corners[1:]] + [["Z"]])


def outline(scene, name, corners, role="boundary"):
    for i, (a, b) in enumerate(zip(corners, corners[1:] + corners[:1])):
        scene.line("%s_%d" % (name, i), a, b, role)


def finished(scene, width, height):
    result = scene.result()
    result["width"], result["height"] = width, height
    result["schematic"] = False
    return result


def rectangle(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


# ---- Rectangles ------------------------------------------------------

def cards(fig, width, height):
    """Rectangles on one scale, standing on one line."""
    items = fig["cards"]
    gap = GAP if width / len(items) > 90 else 7
    left = [wide(c["up"]) + 7 if c["up"] else 0 for c in items]
    names = any(c["name"] for c in items)
    below = 16 * any(c["across"] for c in items) + 17 * names + 5
    room = width - sum(left) - gap * (len(items) - 1) - 4
    unit = min(room / sum(c["size"][0] for c in items),
               CARD / max(c["size"][0] for c in items),
               (height - below - 4) / max(c["size"][1] for c in items))
    # Words centred under a small card reach past both of its sides.
    spare = [max(0, max(wide(c["name"]), wide(c["across"])) / 2
                 - c["size"][0] * unit / 2) for c in items]
    floor = 2 + unit * max(c["size"][1] for c in items)
    scene, x = Scene("similarity"), 2
    for i, (c, side, past) in enumerate(zip(items, left, spare)):
        w, h = (v * unit for v in c["size"])
        at = x + max(side, past)
        shape = rectangle(at, floor - h, w, h)
        patch(scene, "card_%d" % i, shape, TOP)
        for axis, count in enumerate(c.get("cuts", ())):
            for n in range(1, count):
                a, b = ((at + w * n / count, floor - h),
                        (at + w * n / count, floor)) if axis == 0 else (
                    (at, floor - h * n / count), (at + w, floor - h * n / count))
                scene.line("cut_%d_%d_%d" % (i, axis, n), a, b, "angle")
        outline(scene, "edge_%d" % i, shape)
        y = floor + 11
        if c["across"]:
            scene.label("across_%d" % i, (at + w / 2, y), c["across"],
                        size=TEXT)
            y += 16
        if c["up"]:
            scene.label("up_%d" % i, (at - 6, floor - h / 2), c["up"],
                        anchor="end", size=TEXT)
        if c["name"]:
            scene.label("name_%d" % i, (at + w / 2, y), c["name"], size=TEXT)
        x = at + w + past + gap
    return finished(scene, x - gap + 2, floor + below)


def overlay(fig, width, height):
    """A card on top of its copy, corner to corner, with both diagonals."""
    pairs = fig["pairs"]
    unit = min((width - GAP * (len(pairs) - 1) - 4)
               / sum(big[0] for _, big, _ in pairs),
               (height - 26) / max(big[1] for _, big, _ in pairs))
    top = 2 + unit * max(big[1] for _, big, _ in pairs)
    scene, x = Scene("similarity"), 2
    for i, (small, big, name) in enumerate(pairs):
        w, h = (v * unit for v in big)
        a, b = (v * unit for v in small)
        shape = rectangle(x, top - h, w, h)
        patch(scene, "card_%d" % i, shape, TOP)
        inner = rectangle(x, top - b, a, b)
        patch(scene, "small_%d" % i, inner, GREEN)
        scene.line("long_%d" % i, (x, top), (x + w, top - h), "angle")
        scene.line("short_%d" % i, (x, top), (x + a, top - b), "boundary")
        outline(scene, "inner_%d" % i, inner, "construction")
        outline(scene, "edge_%d" % i, shape)
        scene.label("name_%d" % i, (x + w / 2, top + 13), name, size=TEXT)
        x += max(w, wide(name)) + GAP
    return finished(scene, x - GAP + 2, top + 24)


# ---- Triangles with side labels --------------------------------------

def triangles(fig, width, height):
    """Triangles on one scale, each side labelled outside."""
    items = fig["triangles"]
    spans = [(max(p[0] for p in t["points"]), max(p[1] for p in t["points"]))
             for t in items]
    margin = 17                       # room for a label on either side
    unit = min((width - 2 * margin * len(items)) / sum(s[0] for s in spans),
               (height - 2 * margin - 18) / max(s[1] for s in spans))
    floor = margin + unit * max(s[1] for s in spans)
    scene, x = Scene("similarity"), 0
    for i, (t, span) in enumerate(zip(items, spans)):
        points = [(x + margin + unit * px, floor - unit * py)
                  for px, py in t["points"]]
        patch(scene, "fill_%d" % i, points, TOP)
        outline(scene, "side_%d" % i, points)
        for k, text in enumerate(t["labels"]):
            a, b, c = points[k], points[(k + 1) % 3], points[(k + 2) % 3]
            scene.label("length_%d_%d" % (i, k), beside(a, b, c, 10), text,
                        size=TEXT)
        scene.label("name_%d" % i, (x + margin + unit * span[0] / 2,
                                    floor + 27), t["name"], size=13)
        x += unit * span[0] + 2 * margin
    return finished(scene, x, floor + 38)


def beside(a, b, other, distance):
    """Outside the middle of ab, away from the third corner."""
    x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    nx, ny = b[1] - a[1], a[0] - b[0]
    size = math.hypot(nx, ny)
    if nx * (other[0] - x) + ny * (other[1] - y) > 0:
        nx, ny = -nx, -ny
    return x + distance * nx / size, y + distance * ny / size


# ---- Shadows ---------------------------------------------------------

def shadow(fig, width, height):
    """Upright objects on level ground, with parallel rays to their tips."""
    items = fig["objects"]
    left = [wide(o["tall"]) + 9 for o in items]
    unit = min((width - sum(left) - GAP) / sum(o["shadow"] for o in items),
               (height - 40) / max(o["height"] for o in items))
    floor = 4 + unit * max(o["height"] for o in items)
    scene, x = Scene("similarity"), 0
    for i, (o, side) in enumerate(zip(items, left)):
        foot, tip = (x + side, floor), (x + side + unit * o["shadow"], floor)
        top = (x + side, floor - unit * o["height"])
        patch(scene, "fill_%d" % i, [foot, tip, top], TOP)
        scene.line("ray_%d" % i, top, tip, "level")
        scene.line("ground_%d" % i, foot, tip, "boundary")
        scene.line("object_%d" % i, foot, top, "boundary")
        corner = min(7, unit * o["height"] / 3, unit * o["shadow"] / 3)
        scene.line("right_a_%d" % i, (foot[0] + corner, floor),
                   (foot[0] + corner, floor - corner), "construction")
        scene.line("right_b_%d" % i, (foot[0], floor - corner),
                   (foot[0] + corner, floor - corner), "construction")
        scene.label("tall_%d" % i, (foot[0] - 6, (floor + top[1]) / 2),
                    o["tall"], anchor="end", size=TEXT)
        scene.label("long_%d" % i, ((foot[0] + tip[0]) / 2, floor + 11),
                    o["long"], size=TEXT)
        scene.label("name_%d" % i, ((foot[0] + tip[0]) / 2, floor + 27),
                    o["name"], size=TEXT)
        x = tip[0] + GAP
    return finished(scene, x - GAP + 12, floor + 38)


# ---- Solids ----------------------------------------------------------

def spread(size):
    """The width and height a solid covers on the page, for a scale of 1."""
    across, back, up = size
    return across + DEPTH[0] * back, up + DEPTH[1] * back


def block(scene, name, size, cells, at, unit, colours=(GREEN, TOP, SIDE)):
    """One solid. at is the bottom left corner of its front face on the page.

    Only the front, top and right faces are drawn, with cells ruled on them.
    """
    across, back, up = size

    def spot(x, y, z):
        return (at[0] + unit * (x * across + DEPTH[0] * y * back),
                at[1] - unit * (z * up + DEPTH[1] * y * back))
    faces = {
        "front": lambda u, v: spot(u, 0, v),
        "top": lambda u, v: spot(u, v, 1),
        "right": lambda u, v: spot(1, u, v),
    }
    a, b, c = cells or (1, 1, 1)
    ruled = {"front": (a, c), "top": (a, b), "right": (b, c)}
    fine = max(a, b, c) > 5
    for (face, place), colour in zip(faces.items(), colours):
        corners = [place(*p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
        patch(scene, "%s_%s" % (name, face), corners, colour)
        role = "guide_solid" if fine else "construction"
        columns, rows = ruled[face]
        for n in range(1, columns):
            scene.line("%s_%s_u%d" % (name, face, n), place(n / columns, 0),
                       place(n / columns, 1), role)
        for n in range(1, rows):
            scene.line("%s_%s_v%d" % (name, face, n), place(0, n / rows),
                       place(1, n / rows), role)
    for face, place in faces.items():
        corners = [place(*p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
        outline(scene, "%s_%s_edge" % (name, face), corners)


def solids(fig, width, height):
    items = fig["solids"]
    spreads = [spread(s["size"]) for s in items]
    lines = max(bool(s["edge"]) + bool(s["name"]) + bool(s["note"])
                for s in items)
    below = 16 * lines + 5
    words = [max(wide(s[k]) for k in ("edge", "name", "note")) for s in items]
    room = height - below - 4
    if fig.get("separate"):
        units = [min(room / s[1], CUBE / s[0],
                     (width / len(items) - GAP) / s[0]) for s in spreads]
    else:
        unit = min(room / max(s[1] for s in spreads),
                   (width - GAP * (len(items) - 1) - 4)
                   / sum(s[0] for s in spreads),
                   CUBE / max(s[0] for s in spreads))
        units = [unit] * len(items)
    floor = 2 + max(u * s[1] for u, s in zip(units, spreads))
    scene, x = Scene("similarity"), 2
    for i, (item, unit, span, text) in enumerate(zip(items, units, spreads,
                                                     words)):
        front = unit * item["size"][0]
        slot = max(unit * span[0], front / 2 + text / 2)
        at = x + max(0, text / 2 - front / 2)
        block(scene, "solid_%d" % i, item["size"], item.get("cells"),
              (at, floor), unit)
        y = floor + 11
        for key in ("edge", "name", "note"):
            if item[key]:
                scene.label("%s_%d" % (key, i), (at + front / 2, y), item[key],
                            size=TEXT)
                y += 16
        x = at + slot + GAP * 1.6
    return finished(scene, x - GAP * 1.6 + 4, floor + below)


def layers(fig, width, height):
    """A cuboid pulled apart, with the number of cubes in each layer."""
    across, back, up = fig["size"]
    a, b, c = fig["cells"]
    note = wide(fig["note"]) + 12
    thick = up / c
    tall = up + (c - 1) * (DEPTH[1] * back + .12 * up) + DEPTH[1] * back
    unit = min((height - 6) / tall,
               (width - note - 4) / (across + DEPTH[0] * back), 90 / across)
    scene = Scene("similarity")
    floor = 3 + unit * tall
    for n in range(c):
        base = floor - n * unit * (thick + DEPTH[1] * back + .12 * up)
        top = n == c - 1
        block(scene, "layer_%d" % n, (across, back, thick), (a, b, 1),
              (2, base), unit,
              (PEACH, PEACH_TOP, PEACH_SIDE) if top else (GREEN, TOP, SIDE))
        scene.label("note_%d" % n,
                    (10 + unit * (across + DEPTH[0] * back),
                     base - unit * thick / 2), fig["note"], anchor="start",
                    size=TEXT)
    return finished(scene, unit * (across + DEPTH[0] * back) + note + 4,
                    floor + 3)


def plans(fig, width, height):
    """Each layer seen from above. Cubes with no outside face are peach."""
    n = fig["count"]
    gap = 14
    side = min((width - gap * (n - 1) - 4) / n, height - 24, 62)
    scene = Scene("similarity")
    for layer in range(n):
        x = 2 + layer * (side + gap)
        for row in range(n):
            for column in range(n):
                hidden = all(0 < v < n - 1 for v in (layer, row, column))
                cell = rectangle(x + side * column / n, 2 + side * row / n,
                                 side / n, side / n)
                patch(scene, "cell_%d_%d_%d" % (layer, row, column), cell,
                      PEACH if hidden else TOP)
        for k in range(1, n):
            at = side * k / n
            scene.line("down_%d_%d" % (layer, k), (x + at, 2),
                       (x + at, 2 + side), "construction")
            scene.line("over_%d_%d" % (layer, k), (x, 2 + at),
                       (x + side, 2 + at), "construction")
        outline(scene, "plan_%d" % layer, rectangle(x, 2, side, side))
        name = "Bottom" if layer == 0 else "Top" if layer == n - 1 else (
            "Middle" if n == 3 else "Layer %d" % (layer + 1))
        scene.label("name_%d" % layer, (x + side / 2, side + 14), name,
                    size=min(SMALL, side / (LETTER * 6.2)))
    return finished(scene, n * side + (n - 1) * gap + 4, side + 24)


# ---- Units -----------------------------------------------------------

def grids(fig, width, height):
    """A 10 cm square with its 1 cm squares, then where it fits in 1 m²."""
    side = min((width - 74) / 2, height - 24, 150)
    left, right = 2, 2 + side + 70
    scene = Scene("similarity")
    patch(scene, "small", rectangle(left, 2, side, side), TOP)
    patch(scene, "large", rectangle(right, 2, side, side), TOP)
    patch(scene, "picked", rectangle(right, 2, side / 10, side / 10), PEACH)
    for name, x in (("small", left), ("large", right)):
        for k in range(1, 10):
            at = side * k / 10
            scene.line("%s_down_%d" % (name, k), (x + at, 2), (x + at, 2 + side),
                       "guide_solid")
            scene.line("%s_over_%d" % (name, k), (x, 2 + at), (x + side, 2 + at),
                       "guide_solid")
        outline(scene, name + "_edge", rectangle(x, 2, side, side))
    scene.line("zoom_top", (left + side, 2), (right, 2), "angle")
    scene.line("zoom_low", (left + side, 2 + side), (right, 2 + side / 10),
               "angle")
    outline(scene, "picked_edge", rectangle(right, 2, side / 10, side / 10),
            "angle")
    scene.label("small_name", (left + side / 2, side + 14), "10 cm", size=TEXT)
    scene.label("large_name", (right + side / 2, side + 14), "1 m", size=TEXT)
    return finished(scene, right + side + 2, side + 24)


# ---- A cone ----------------------------------------------------------

FLAT = 0.24                  # height of an ellipse compared with its width


def half_ellipse(cx, cy, rx, upper, steps=24):
    """Points round the far (upper) or near half of a circle seen from above."""
    sign = -1 if upper else 1
    return [(cx + rx * math.cos(math.pi * k / steps),
             cy + sign * rx * FLAT * math.sin(math.pi * k / steps))
            for k in range(steps + 1)]


def curve(scene, name, points, role, dashed=False):
    for k, (a, b) in enumerate(zip(points, points[1:])):
        if not dashed or k % 3 != 2:
            scene.line("%s_%d" % (name, k), a, b, role)


def cone(fig, width, height):
    """A cone, its cut, and its two heights measured from the tip."""
    note = fig["note"]
    room = height - 12 - (22 if note else 0)
    radius, tall = fig["radius"], fig["height"]
    unit = min(room / (tall + FLAT * radius), 130 / tall)
    r, h, cut = radius * unit, tall * unit, fig["cut"] * unit
    first, second = (wide(t) + 8 for t in fig["labels"])
    middle = max(2 + first + 10 + r, wide(note) / 2 + 2)
    top, floor = 6, 6 + h
    small = r * fig["cut"] / tall
    scene = Scene("similarity")
    near = half_ellipse(middle, floor, r, False)
    patch(scene, "body", [(middle, top)] + near, TOP)
    patch(scene, "tip", [(middle, top)] + half_ellipse(
        middle, top + cut, small, False), PEACH)
    curve(scene, "base_far", half_ellipse(middle, floor, r, True),
          "construction", True)
    curve(scene, "base_near", near, "boundary")
    curve(scene, "cut_far", half_ellipse(middle, top + cut, small, True),
          "angle", True)
    curve(scene, "cut_near", half_ellipse(middle, top + cut, small, False),
          "angle")
    scene.line("left", (middle, top), (middle - r, floor), "boundary")
    scene.line("right", (middle, top), (middle + r, floor), "boundary")

    def measure(name, x, length, text, anchor):
        turn = 1 if anchor == "start" else -1
        scene.line(name, (x, top), (x, top + length), "construction")
        for end, y in (("a", top), ("b", top + length)):
            scene.line("%s_%s" % (name, end), (x - 4, y), (x + 4, y),
                       "construction")
        scene.label(name + "_text", (x + 7 * turn, top + length / 2), text,
                    anchor=anchor, size=TEXT)
    measure("whole", middle - r - 8, h, fig["labels"][0], "end")
    measure("part", middle + max(small, r * .55) + 14, cut, fig["labels"][1],
            "start")
    low = floor + FLAT * r
    if note:
        scene.label("note", (middle, low + 14), note, size=TEXT)
        low += 22
    right = max(middle + r + 6, middle + max(small, r * .55) + 14 + second + 4,
                middle + wide(note) / 2 + 2)
    return finished(scene, right, low + 4)


STUDIES = {
    "cards": cards, "overlay": overlay, "triangles": triangles,
    "shadow": shadow, "solids": solids, "layers": layers, "plans": plans,
    "grids": grids, "cone": cone,
}


def build(fig, width, height):
    """Labels keep their size, so a small drawing can come out too large the
    first time. Its shapes are then made smaller until everything fits."""
    draw, inner, tall = STUDIES[fig["study"]], width, height
    for _ in range(8):
        scene = draw(fig, inner, tall)
        over = scene["width"] - width, scene["height"] - height
        if max(over) <= 0:
            break
        inner -= max(0, over[0]) + 1
        tall -= max(0, over[1]) + 1
    return scene
