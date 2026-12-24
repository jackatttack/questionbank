"""Factors drawings: factor trees from the approved gallery (B1).

Role: present · Part of: worksheet_studio/factors · Pure

Builds a geometry_scene drawing from a question's public "factor_tree"
figure: {"kind": "factor_tree", "study": "B1", "tree": node}, where a node
is {"value": n or None, "children": [node, node]} (children optional).

Composites sit in pine rings; primes are square tiles (mint with a pine
edge, so the dark printed numbers stay readable); a value of None is a
dashed blank box that gives nothing away. Leaves take evenly spaced slots
and each parent sits above the middle of its children, so an unbalanced
tree (B5) draws as naturally as a balanced one. The gallery
(factors_gallery_lab.py) stays the design record and is never imported.
"""

from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

WIDTH = 360
SIDE = 30          # space left and right of the outermost leaves
SLOT_MAX = 72      # widest gap between neighbouring leaves
TOP = 24           # room above the root
LEVEL = 58         # vertical distance between levels of the tree
RING = 17          # composite ring radius
TILE = 15          # half the side of a prime tile or blank box
LABEL_SIZE = 15
BOTTOM = 12        # room below the lowest level


# ---- Pieces ------------------------------------------------------------

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def positions(node, depth=0, slots=None, path=()):
    """(node, x slot, depth, path) for every node; leaves take slots in order."""
    if slots is None:
        slots = [0]
    if not node.get("children"):
        slot = slots[0]
        slots[0] += 1
        return [(node, slot, depth, path)], slot
    found, xs = [], []
    for i, child in enumerate(node["children"]):
        more, x = positions(child, depth + 1, slots, path + (i,))
        found += more
        xs.append(x)
    x = sum(xs) / len(xs)
    return [(node, x, depth, path)] + found, x


def name(path):
    return "node_" + ("_".join(str(i) for i in path) or "root")


def tree_scene(fig):
    placed, _ = positions(fig["tree"])
    leaves = sum(1 for node, _, _, _ in placed if not node.get("children"))
    deepest = max(depth for _, _, depth, _ in placed)
    slot = min((WIDTH - 2 * SIDE) / leaves, SLOT_MAX)
    left = (WIDTH - slot * leaves) / 2
    where = {path: (round(left + (x + 0.5) * slot, 3), TOP + RING + depth * LEVEL)
             for _, x, depth, path in placed}

    scene = Scene("factor_tree")
    for node, _, _, path in placed:
        for i in range(len(node.get("children", ()))):
            (x1, y1), (x2, y2) = where[path], where[path + (i,)]
            scene.line("branch_%s_%d" % (name(path), i),
                       (x1, y1 + RING), (x2, y2 - RING), "construction")
    for node, _, _, path in placed:
        x, y = where[path]
        value = node.get("value")
        corner = dict(x=round(x - TILE, 3), y=round(y - TILE, 3), w=2 * TILE, h=2 * TILE)
        if value is None:
            scene.add(name(path), "block", "blank", **corner)
            continue
        if is_prime(value):
            scene.add(name(path), "block", "prime", **corner)
        else:
            scene.add(name(path), "circle", "boundary", centre=(x, y), radius=RING)
        scene.label(name(path) + "_value", (x, y), str(value), size=LABEL_SIZE)

    result = scene.result()
    result["width"] = WIDTH
    result["height"] = TOP + 2 * RING + deepest * LEVEL + BOTTOM
    return result


# ---- Prime factor Venn diagrams (gallery C2, C3, C4, C6) ---------------

VENN_LEFT, VENN_RIGHT, VENN_Y, VENN_R = 140, 220, 122, 86
REGION_X = (92, 180, 268)        # left only, shared, right only
CHIP_W, CHIP_H, CHIP_STEP = 30, 24, 28
NUMBER_SIZE = 20
CHIP_LABEL = 17
SHADES = {"hcf": "#f7dfcf", "lcm": "#d7eade"}   # peach middle, mint whole


def circle_area(cx, cy, r):
    return [("M", cx - r, cy), ("A", r, r, 0, 1, 0, cx + r, cy),
            ("A", r, r, 0, 1, 0, cx - r, cy), ("Z",)]


def lens_area():
    half = (VENN_RIGHT - VENN_LEFT) / 2
    rise = (VENN_R * VENN_R - half * half) ** 0.5
    x = VENN_LEFT + half
    return [("M", x, round(VENN_Y - rise, 3)),
            ("A", VENN_R, VENN_R, 0, 0, 1, x, round(VENN_Y + rise, 3)),
            ("A", VENN_R, VENN_R, 0, 0, 1, x, round(VENN_Y - rise, 3)), ("Z",)]


def venn_scene(fig):
    a, b = fig["numbers"]
    shade = fig.get("shade")
    scene = Scene("factor_venn")
    if shade == "lcm":
        for i, cx in enumerate((VENN_LEFT, VENN_RIGHT)):
            scene.add("shade_%d" % i, "area", "fill",
                      commands=circle_area(cx, VENN_Y, VENN_R), colour=SHADES["lcm"])
    elif shade == "hcf":
        scene.add("shade_middle", "area", "fill", commands=lens_area(),
                  colour=SHADES["hcf"])
    for i, cx in enumerate((VENN_LEFT, VENN_RIGHT)):
        scene.add("circle_%d" % i, "circle", "boundary", centre=(cx, VENN_Y),
                  radius=VENN_R)
    scene.label("number_left", (VENN_LEFT - 46, 22), str(a), size=NUMBER_SIZE)
    scene.label("number_right", (VENN_RIGHT + 46, 22), str(b), size=NUMBER_SIZE)
    for k, (values, x) in enumerate(zip(fig.get("regions", ()), REGION_X)):
        top = VENN_Y - (len(values) - 1) * CHIP_STEP / 2
        for i, p in enumerate(values):
            y = top + i * CHIP_STEP
            scene.add("chip_%d_%d" % (k, i), "block", "chip" if shade else "prime",
                      x=round(x - CHIP_W / 2, 3), y=round(y - CHIP_H / 2, 3),
                      w=CHIP_W, h=CHIP_H)
            scene.label("chip_%d_%d_value" % (k, i), (x, y), str(p), size=CHIP_LABEL)
    result = scene.result()
    result["width"] = WIDTH
    result["height"] = VENN_Y + VENN_R + 14
    return result


# ---- Prime towers (teacher's method, gallery D2-D4 and D7) -------------

TOWER_X = (120, 240)
CHIP_HALF = 40
STEP = 30
TOWER_TOP = 20
NUMBER_GAP = 28
PRIME_ROLES = {2: "prime_2", 3: "prime_3", 5: "prime_5", 7: "prime_7"}


def prime_counts(n):
    found, p = {}, 2
    while n > 1:
        if n % p:
            p += 1
        else:
            found[p] = found.get(p, 0) + 1
            n //= p
    return found


def towers_scene(fig):
    """One solid tower per number, smallest prime at the bottom, no gaps.

    mode "hcf": for each prime the chips both numbers have stay, the rest
    fade. mode "lcm": for each prime the tower with more of it stays.
    coloured=False is the fade step: kept chips are outlined, not tinted.
    """
    a, b = fig["numbers"]
    mode, coloured = fig.get("mode", "plain"), fig.get("coloured", True)
    ca, cb = prime_counts(a), prime_counts(b)
    tallest = max(sum(ca.values()), sum(cb.values()))
    base = TOWER_TOP + tallest * STEP
    scene = Scene("factor_towers")
    heights = [0, 0]
    for p in sorted(set(ca) | set(cb)):
        here = (ca.get(p, 0), cb.get(p, 0))
        low, high = min(here), max(here)
        for side, (count, x) in enumerate(zip(here, TOWER_X)):
            for i in range(count):
                if mode == "hcf":
                    on = i < low
                elif mode == "lcm":
                    on = count == high and (side == 0 or here[0] != here[1])
                else:
                    on = True
                role = (PRIME_ROLES.get(p, "prime_other") if coloured else "kept") if on else "faded"
                y = base - (heights[side] + i + 1) * STEP
                name = "chip_%d_%d_%d" % (side, p, i)
                scene.add(name, "block", role, x=x - CHIP_HALF, y=y,
                          w=2 * CHIP_HALF, h=STEP - 3)
                scene.label(name + "_value", (x, y + (STEP - 3) / 2), str(p), size=15)
            heights[side] += count
    for side, (x, n) in enumerate(zip(TOWER_X, (a, b))):
        scene.line("base_%d" % side, (x - CHIP_HALF - 6, base),
                   (x + CHIP_HALF + 6, base), "construction")
        scene.label("number_%d" % side, (x, base + NUMBER_GAP), str(n), size=18)
    result = scene.result()
    result["width"] = WIDTH
    result["height"] = base + NUMBER_GAP + 16
    return result


def build(fig):
    """The drawing for one public factors figure."""
    if fig["kind"] == "factor_tree":
        return tree_scene(fig)
    if fig["kind"] == "factor_venn":
        return venn_scene(fig)
    if fig["kind"] == "factor_towers":
        return towers_scene(fig)
    raise ValueError("Unsupported factors figure: " + str(fig["kind"]))