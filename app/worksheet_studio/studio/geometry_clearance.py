"""Estimate mathematical label clearance at the intended output width.

Role: check · Part of: worksheet_studio/geometry · Pure

Collect all drawing objects before checking labels. Results are
independent of drawing order.

Text metrics are conservative estimates. Native typesetting measurements
remain authoritative for final printed approval.

Coordinates returned by inspect_scene are in output points.
"""

import math
from itertools import combinations

from .geometry_typst import MIN_LABEL_PT, LABEL_SCALE
from .geometry_svg import STROKES


# ---- Settings (editable) ---------------------------------------------

PADDING = 1.2
ARC_STEP = 4.0


# ---- Estimated typography --------------------------------------------

def character_width(c):
    if c == " ":
        return .28
    if c in "1il.,:":
        return .30 if c != "1" else .50
    if c in "MW":
        return .92
    if c in "mw":
        return .78
    if c in "°₀₁₂₃₄₅₆₇₈₉":
        return .38
    if c.isupper():
        return .72
    if c.isdigit():
        return .54
    return .56


def label_box(node, scale):
    size = max(MIN_LABEL_PT, node["size"]*scale*LABEL_SCALE)
    width = sum(character_width(c) for c in node["text"])*size
    height = size*.98
    x, y = (v*scale for v in node["position"])
    anchor = node.get("anchor", "middle")
    left = x-{"start": 0, "middle": width/2, "end": width}[anchor]
    return left, y-height/2, left+width, y+height/2


def expand(box, amount):
    x0, y0, x1, y1 = box
    return x0-amount, y0-amount, x1+amount, y1+amount


def overlap(a, b):
    return (min(a[2], b[2]) > max(a[0], b[0]) and
            min(a[3], b[3]) > max(a[1], b[1]))


# ---- Segment and curve intersection ----------------------------------

def segment_crosses_box(a, b, box):
    """Clip a finite segment against an axis-aligned rectangle."""
    low, high = 0.0, 1.0
    for axis in (0, 1):
        start = a[axis]
        delta = b[axis]-start
        lower, upper = box[axis], box[axis+2]
        if abs(delta) < 1e-12:
            if start < lower or start > upper:
                return False
            continue
        first = (lower-start)/delta
        last = (upper-start)/delta
        low = max(low, min(first, last))
        high = min(high, max(first, last))
        if high < low:
            return False
    return True


def scaled(p, scale):
    return p[0]*scale, p[1]*scale


def curve_segments(node, scale):
    cx, cy = scaled(node["centre"], scale)
    radius = node["radius"]*scale
    start = node.get("start", 0)
    sweep = node.get("sweep", 360)
    steps = max(8, int(math.ceil(abs(sweep)/ARC_STEP)))
    points = []
    for i in range(steps+1):
        angle = math.radians(start+sweep*i/steps)
        points.append((cx+radius*math.cos(angle),
                       cy+radius*math.sin(angle)))
    return list(zip(points, points[1:]))


def obstacles(scene, scale):
    items = []
    for node in scene["nodes"]:
        kind = node["kind"]
        if kind == "line":
            segments = [(scaled(node["a"], scale),
                         scaled(node["b"], scale))]
        elif kind in ("arc", "circle"):
            segments = curve_segments(node, scale)
        else:
            continue
        thickness = STROKES.get(node["role"], ("", 0))[1]*scale
        items.append((node["id"], thickness/2, segments))
    return items


# ---- Scene inspection -------------------------------------------------

def inspect_scene(scene, width, padding=PADDING):
    if not math.isfinite(width) or width <= 0:
        raise ValueError("Expected a positive output width")
    if scene.get("shape") == "pair":
        raise ValueError("Inspect each child at its actual output width")
    scale = width/scene["width"]
    height = scene["height"]*scale
    boxes = {n["id"]: label_box(n, scale)
             for n in scene["nodes"] if n["kind"] == "label"}
    lines = obstacles(scene, scale)
    issues = []

    for identity, box in boxes.items():
        x0, y0, x1, y1 = box
        if x0 < 0 or y0 < 0 or x1 > width or y1 > height:
            issues.append(("boundary", identity, "frame"))

    for (first, a), (second, b) in combinations(boxes.items(), 2):
        if overlap(expand(a, padding/2), expand(b, padding/2)):
            issues.append(("text", first, second))

    for identity, box in boxes.items():
        for key, half_stroke, segments in lines:
            target = expand(box, padding+half_stroke)
            if any(segment_crosses_box(a, b, target)
                   for a, b in segments):
                issues.append(("stroke", identity, key))

    return {
        "width": width,
        "height": height,
        "boxes": boxes,
        "issues": sorted(issues),
    }