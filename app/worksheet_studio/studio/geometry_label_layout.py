"""Shared geometry-aware placement for mathematical labels.

Role: present · Part of: worksheet_studio/geometry · Pure

A layout pass receives a complete scene and an intended print width.
Only labelled positions may change. The source scene remains untouched.
Unresolved warnings remain available to the caller.
"""

import copy
import math

from . import geometry_clearance as clearance


# ---- Settings (editable) ---------------------------------------------

NORMAL_STEPS = (0, 2, 4, 6, 8, 10, 12, 15, 18, 22)
ANGLE_STEPS = (0, 2, 4, 6, 8, 10, 13, 16, 20, 24, 28)
SIDE_SHIFTS = (0, 4, -4, 8, -8, 12, -12, 16, -16, 20, -20)
VERTEX_STEPS = (0, 2, 4, 6, 8, 10, 12)
MAX_SIDE_FRACTION = .18
PADDING = 1.2

# Connected angle labels can occupy a sector without a closing edge.
SECTOR_STEPS = (0, 2, 4, 6, 8, 10, 12, 15, 18, 21, 24, 28, 32, 36)
SECTOR_SHIFTS = (0, 2, -2, 4, -4, 6, -6, 8, -8)
NAME_STEPS = (0, 2, 4, 6, 8, 10, 12, 15, 18)
NAME_TURNS = (0, 10, -10, 20, -20, 30, -30, 40, -40)


# ---- Mathematical constraints ----------------------------------------

def move(p, u, amount):
    return (p[0]+amount*u[0], p[1]+amount*u[1])


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def difference(a, b):
    return (a[0]-b[0], a[1]-b[1])


def inside_triangle(p, a, b, c):
    signs = [
        cross(difference(b, a), difference(p, a)),
        cross(difference(c, b), difference(p, b)),
        cross(difference(a, c), difference(p, c)),
    ]
    return min(signs) >= -1e-7 or max(signs) <= 1e-7


def rotated(direction, degrees):
    angle = math.radians(degrees)
    c, s = math.cos(angle), math.sin(angle)
    x, y = direction
    return (x*c-y*s, x*s+y*c)


def inside_sector(p, info):
    """Check one point against an explicitly signed angular sweep."""
    origin = info["origin"]
    x, y = p[0]-origin[0], p[1]-origin[1]
    if math.hypot(x, y) < 1e-8:
        return False

    direction = math.degrees(math.atan2(y, x))
    start = info["start"]
    sweep = info["sweep"]
    relative = ((direction-start) % 360 if sweep > 0
                else (start-direction) % 360)
    return relative <= abs(sweep) + 1e-7


def sector_candidates(original, info):
    direction = info["direction"]
    normal = (-direction[1], direction[0])
    origin = info["origin"]
    options = []

    for out in SECTOR_STEPS:
        centre = move(original, direction, out)
        for shift in SECTOR_SHIFTS:
            position = move(centre, normal, shift)
            radius = math.hypot(position[0]-origin[0],
                                position[1]-origin[1])
            if radius > info["limit"]:
                continue
            if not inside_sector(position, info):
                continue
            options.append((math.hypot(out, shift*1.6), position))

    if "search_to" in info:
        options.extend(whole_sector_candidates(original, info))
    return options


def whole_sector_candidates(original, info):
    """Every part of an angle that a curve, such as a circle, runs through.

    Ordinary movements are tried first, so these cost more.
    """
    origin = info["origin"]
    nearest = math.hypot(original[0]-origin[0], original[1]-origin[1])
    options = []
    reach = max(info["radius"]+8, nearest-12)
    while reach <= info["search_to"]:
        for step in range(1, 24):
            turn = info["sweep"]*step/24
            angle = math.radians(info["start"]+turn)
            position = (origin[0]+reach*math.cos(angle),
                        origin[1]+reach*math.sin(angle))
            away = abs(step/24-.5)*abs(math.radians(info["sweep"]))*reach
            options.append((40+abs(reach-nearest)+.5*away, position))
        reach += 4
    return options


def name_candidates(original, info):
    origin = info["origin"]
    direction = info["direction"]
    radius = math.hypot(original[0]-origin[0],
                        original[1]-origin[1])
    options = []

    for out in NAME_STEPS:
        for turn in NAME_TURNS:
            vector = rotated(direction, turn)
            position = move(origin, vector, radius+out)
            cost = math.hypot(out, math.radians(turn)*radius*1.3)
            options.append((cost, position))

    return options
def candidates(node):
    info = node.get("placement")
    original = node["position"]
    if not info:
        return [(0, original)]

    kind = info["kind"]
    direction = info["direction"]
    options = []

    if kind == "side":
        limit = info["length"]*MAX_SIDE_FRACTION
        for out in NORMAL_STEPS:
            base = move(original, direction, out)
            for shift in SIDE_SHIFTS:
                if abs(shift) > limit:
                    continue
                pos = move(base, info["tangent"], shift)
                cost = math.hypot(out, shift*1.4)
                options.append((cost, pos))

    elif kind == "angle":
        for out in ANGLE_STEPS:
            pos = move(original, direction, out)
            if inside_triangle(pos, info["origin"], *info["arms"]):
                options.append((out, pos))

    elif kind == "vertex":
        for out in VERTEX_STEPS:
            options.append((out, move(original, direction, out)))

    elif kind == "sector":
        options.extend(sector_candidates(original, info))

    elif kind == "name":
        options.extend(name_candidates(original, info))

    if not options:
        return [(0, original)]
    return sorted(options, key=lambda item: item[0])


# ---- Clearance --------------------------------------------------------

def fits(box, width, height, others, obstacles):
    x0, y0, x1, y1 = box
    if x0 < 0 or y0 < 0 or x1 > width or y1 > height:
        return False

    padded = clearance.expand(box, PADDING)
    if any(clearance.overlap(padded, other) for other in others):
        return False

    for key, half_stroke, segments in obstacles:
        target = clearance.expand(box, PADDING+half_stroke)
        if any(clearance.segment_crosses_box(a, b, target)
               for a, b in segments):
            return False
    return True


def sector_contains_box(node, box, scale):
    info = node.get("placement", {})
    if info.get("kind") not in ("angle", "sector"):
        return True
    x0, y0, x1, y1 = box
    corners = ((x0, y0), (x0, y1), (x1, y0), (x1, y1))

    if info["kind"] == "sector":
        origin = info["origin"]
        for x, y in corners:
            p = (x/scale, y/scale)
            if not inside_sector(p, info):
                return False
        # A label may not straddle its own angle marker.
        cx = max(x0/scale, min(origin[0], x1/scale))
        cy = max(y0/scale, min(origin[1], y1/scale))
        return math.hypot(cx-origin[0], cy-origin[1]) > info["radius"]
    return all(
        inside_triangle((x/scale, y/scale),
                        info["origin"], *info["arms"])
        for x, y in corners
    )


def solve(scene, width):
    """Try minimal legal movements and retain unresolved diagnostics."""
    initial = clearance.inspect_scene(scene, width, PADDING)
    result = copy.deepcopy(scene)
    scale = width/result["width"]
    height = result["height"]*scale
    obstacles = clearance.obstacles(result, scale)
    labels = [n for n in result["nodes"] if n["kind"] == "label"]
    boxes = dict(initial["boxes"])
    moves = {}

    priority = {
        "angle": 0, "sector": 0,
        "side": 1,
        "vertex": 2, "name": 2,
    }
    labels.sort(key=lambda n: (
        priority.get(n.get("placement", {}).get("kind"), 3),
        n["id"]))

    for pass_number in range(3):
        changed = False
        for node in labels:
            key = node["id"]
            if "placement" not in node:
                continue

            others = [box for name, box in boxes.items() if name != key]

            if (fits(boxes[key], width, height, others, obstacles)
                    and sector_contains_box(node, boxes[key], scale)):
                continue

            original = list(node["position"])
            for cost, position in candidates(node):
                if cost == 0:
                    continue
                trial = dict(node, position=list(position))
                box = clearance.label_box(trial, scale)

                if not sector_contains_box(trial, box, scale):
                    continue
                if not fits(box, width, height, others, obstacles):
                    continue

                node["position"] = list(position)
                boxes[key] = box
                moves[key] = {
                    "from": original,
                    "to": list(position),
                    "distance": math.hypot(
                        position[0]-original[0],
                        position[1]-original[1]),
                }
                changed = True
                break
        if not changed:
            break

    final = clearance.inspect_scene(result, width, PADDING)
    unresolved_sectors = [
        n["id"] for n in labels
        if not sector_contains_box(n, final["boxes"][n["id"]], scale)
    ]

    return {
        "scene": result,
        "before": initial["issues"],
        "after": final["issues"],
        "moves": moves,
        "sector_warnings": unresolved_sectors,
    }